"""Demo data so the site looks used: ratings, booking history, the coming week, favourites.

Usage (run the backend once first, so the database exists):
    python tools/demo_data.py           fill (again: the previous demo data is removed first)
    python tools/demo_data.py --clear   remove everything this script added

What it adds (DB_PATH or campus.db):
- 40 rater accounts nobody can log in to ("demo.student<N>@edu.aau.at"), 3-28 star ratings per bookable room;
- for student1-4: past bookings over the last 14 days (some rated, one cancelled), 1-2 upcoming ones, 1-3 favourites;
- bookings by other students over the next 7 days (busier on weekdays), never in the board room.
Bookings follow the booking rules (room_problem, validate_times; past ones skip only the "in the past" check).
Every added row is listed in the table demo_rows, so --clear removes exactly that and nothing else.
"""

import random
import sys
from datetime import datetime, time, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import booking, clock, db  # noqa: E402
from app.booking import ApiError, fmt  # noqa: E402

RATERS = 40
RATER_EMAIL = "demo.student{}@edu.aau.at"
STUDENTS = [email for email, _ in db.DEMO_USERS]
PURPOSES = ["quiet_study", "group_study", "group_study", "meeting", "board_games", "gaming"]
TRACK = "CREATE TABLE IF NOT EXISTS demo_rows (tbl TEXT NOT NULL, key TEXT NOT NULL)"


def track(conn, tbl: str, key) -> None:
    conn.execute("INSERT INTO demo_rows (tbl, key) VALUES (?, ?)", (tbl, str(key)))


def clear(conn) -> int:
    conn.execute(TRACK)
    rows = conn.execute("SELECT tbl, key FROM demo_rows").fetchall()
    for r in rows:
        if r["tbl"] == "bookings":
            conn.execute("DELETE FROM bookings WHERE id = ?", (int(r["key"]),))
        elif r["tbl"] in ("ratings", "favorites"):
            uid, room = r["key"].split("|", 1)
            conn.execute(f"DELETE FROM {r['tbl']} WHERE user_id = ? AND room_id = ?", (int(uid), room))
    raters = [u["id"] for u in conn.execute("SELECT id FROM users WHERE email LIKE 'demo.student%@edu.aau.at'")]
    for uid in raters:
        for tbl in ("bookings", "ratings", "favorites", "sessions"):
            conn.execute(f"DELETE FROM {tbl} WHERE user_id = ?", (uid,))
        conn.execute("DELETE FROM users WHERE id = ?", (uid,))
    conn.execute("DELETE FROM demo_rows")
    return len(rows) + len(raters)


def insert_booking(conn, uid: int, room, start: datetime, hours: float, now: datetime, rnd: random.Random,
                   past: bool = False, status: str = "active") -> bool:
    end = start + timedelta(hours=hours)
    if not past:
        try:
            booking.validate_times(start, hours, now)
        except ApiError:
            return False
    full = rnd.random() < 0.3
    mode = "full" if full else "partial"
    purpose = rnd.choice(PURPOSES)
    seats = rnd.randint(2, max(2, min(room["capacity"], 8))) if full else rnd.randint(1, max(1, min(5, room["capacity"] // 3)))
    if booking.room_problem(conn, room, start, end, mode, seats, purpose, now):
        return False
    own = conn.execute("SELECT start, end FROM bookings WHERE user_id = ? AND status = 'active' AND substr(start, 1, 10) = ?",
                       (uid, start.date().isoformat())).fetchall()
    used = sum((booking.parse(b["end"]) - booking.parse(b["start"])).total_seconds() / 3600 for b in own)
    if any(b["start"] < fmt(end) and b["end"] > fmt(start) for b in own) or used + hours > booking.MAX_HOURS_PER_DAY:
        return False
    created = min(now, start - timedelta(days=rnd.randint(0, 3), hours=rnd.randint(1, 12)))
    cur = conn.execute(
        "INSERT INTO bookings (user_id, room_id, start, end, mode, seats, purpose, status, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (uid, room["id"], fmt(start), fmt(end), mode, seats, purpose, status, created.isoformat()))
    track(conn, "bookings", cur.lastrowid)
    return True


def daytime(day, rnd: random.Random) -> datetime:
    return datetime.combine(day, time(8)) + booking.SLOT * rnd.randint(0, 22)   # 08:00-19:00


def fill(conn, now: datetime, rnd: random.Random) -> dict:
    rooms = [r for r in booking.listed_rooms(conn) if not r["closed"] and r["capacity"] < booking.BOOKABLE_BELOW]
    others = [r for r in rooms if r["id"] != booking.BOARD_ROOM]
    count = {"ratings": 0, "history": 0, "upcoming": 0, "week": 0, "favorites": 0}

    raters = []
    for i in range(1, RATERS + 1):   # "!" is no valid password hash: nobody can log in as these
        raters.append(conn.execute("INSERT INTO users (email, name, pw_hash) VALUES (?, ?, '!')",
                                   (RATER_EMAIL.format(i), f"Student {100 + i}")).lastrowid)

    # 1. ratings: each room its own typical score
    for room in rooms:
        mean = rnd.uniform(3.4, 4.7)
        for uid in rnd.sample(raters, rnd.randint(3, 28)):
            stars = max(1, min(5, round(rnd.gauss(mean, 0.8))))
            conn.execute("INSERT INTO ratings (user_id, room_id, stars, updated_at) VALUES (?, ?, ?, ?)",
                         (uid, room["id"], stars, fmt(now - timedelta(days=rnd.randint(1, 30)))))
            count["ratings"] += 1

    # 2. student1-4: history, a few own ratings, upcoming bookings, favourites
    for email in STUDENTS:
        user = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if not user:
            continue
        uid = user["id"]
        had = []
        for _ in range(rnd.randint(5, 8)):
            day = now.date() - timedelta(days=rnd.randint(1, 14))
            room = rnd.choice(others)
            status = "cancelled" if rnd.random() < 0.12 else "active"
            if insert_booking(conn, uid, room, daytime(day, rnd), rnd.choice([1, 1.5, 2, 2]), now, rnd, True, status):
                count["history"] += 1
                if status == "active":
                    had.append(room["id"])
        for room_id in set(had):
            if rnd.random() < 0.6 and not conn.execute("SELECT 1 FROM ratings WHERE user_id = ? AND room_id = ?",
                                                       (uid, room_id)).fetchone():
                conn.execute("INSERT INTO ratings (user_id, room_id, stars, updated_at) VALUES (?, ?, ?, ?)",
                             (uid, room_id, rnd.choice([3, 4, 4, 5, 5]), fmt(now - timedelta(days=1))))
                track(conn, "ratings", f"{uid}|{room_id}")
        for _ in range(rnd.randint(1, 2)):
            day = now.date() + timedelta(days=rnd.randint(1, 5))
            for _try in range(10):
                if insert_booking(conn, uid, rnd.choice(others), daytime(day, rnd), rnd.choice([1, 2]), now, rnd):
                    count["upcoming"] += 1
                    break
        have = conn.execute("SELECT COUNT(*) AS n FROM favorites WHERE user_id = ?", (uid,)).fetchone()["n"]
        for room_id in rnd.sample([r["id"] for r in others], max(0, rnd.randint(1, 3) - have)):
            if conn.execute("SELECT 1 FROM favorites WHERE user_id = ? AND room_id = ?", (uid, room_id)).fetchone():
                continue
            conn.execute("INSERT INTO favorites (user_id, room_id, created_at) VALUES (?, ?, ?)",
                         (uid, room_id, now.isoformat()))
            track(conn, "favorites", f"{uid}|{room_id}")
            count["favorites"] += 1

    # 3. the coming week: other students book rooms, more on weekdays
    for d in range(1, 8):
        day = now.date() + timedelta(days=d)
        chance = 0.6 if day.weekday() < 5 else 0.2
        for room in others:
            for _ in range(rnd.randint(1, 3) if rnd.random() < chance else 0):
                if insert_booking(conn, rnd.choice(raters), room, daytime(day, rnd), rnd.choice([1, 1.5, 2, 2, 3]),
                                  now, rnd):
                    count["week"] += 1
    return count


def main() -> None:
    db.init()
    conn = db.connect()
    try:
        with db.WRITE_LOCK:
            conn.execute("BEGIN IMMEDIATE")
            conn.execute(TRACK)
            removed = clear(conn)
            if "--clear" in sys.argv:
                conn.execute("COMMIT")
                print(f"Removed the demo data ({removed} rows and accounts).")
                return
            count = fill(conn, clock.now(), random.Random())
            conn.execute("COMMIT")
    except BaseException:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise
    finally:
        conn.close()
    print("Demo data added: " + ", ".join(f"{n} {k}" for k, n in count.items()))


if __name__ == "__main__":
    main()
