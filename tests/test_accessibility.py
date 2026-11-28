import json
import math
from pathlib import Path

from fastapi.testclient import TestClient

from app import booking, db, main, room_info
from tests.test_api import app_env, book, reading, room, time_now, user  # noqa: F401

ROOT = Path(__file__).resolve().parent.parent


# --- step-free routes (tools/campus3d/gen_routes.py) ---

def test_every_bookable_room_has_a_step_free_route():
    campus = json.loads((ROOT / "web/map3d/campus.json").read_text(encoding="utf-8"))
    bookable = {r["id"] for b in campus["buildings"] for r in b["rooms"] if r.get("bookable")}
    assert bookable <= set(campus["step_free_routes"])


def test_step_free_routes_change_floors_only_in_lifts():
    campus = json.loads((ROOT / "web/map3d/campus.json").read_text(encoding="utf-8"))
    plan = json.loads((ROOT / "tools/campus3d/aau_plan.json").read_text(encoding="utf-8"))
    lifts = [(s["f"], sum(p[0] for p in s["poly"]) / len(s["poly"]), sum(p[1] for p in s["poly"]) / len(s["poly"]))
             for s in plan["spaces"] if s["type"] == 33 or s["code"] == "O.0.D"]
    changes = 0
    for route in campus["step_free_routes"].values():
        for a, b in zip(route["points"], route["points"][1:]):
            if a[2] != b[2]:
                changes += 1
                assert min(math.dist(a[:2], (x, z)) for f, x, z in lifts if f == a[2]) < 3   # at a lift, not a stair
    assert changes > 0


# --- room descriptions: facts only ---

def test_descriptions_say_only_facts():
    campus = {"buildings": [{"id": "Z", "name": "Zentralgebäude"}],
              "routes": {"Z.2.10": {"from": "main", "length": 60.0, "points": [[0, 0, 1], [0, 0, 2]]}},
              "step_free_routes": {"Z.2.10": {"from": "main", "length": 85.0, "points": [[0, 0, 1], [0, 0, 2]]}},
              "accessible_wc": {"Z": [1, 2, 3]}}
    g = room_info.generate({"id": "Z.2.10", "name": "Seminar room", "capacity": 20, "floor": 2}, campus)
    assert g["features"].split(",") == ["projector", "whiteboard", "step_free_lift", "accessible_wc"]
    assert g["description_en"] == ("Seminar room for up to 20 people, floor 2, Zentralgebäude (Z). "
                                   "Good for seminars, group work and presentations. "
                                   "About 1 min walk from the main entrance.")
    no_lift = {**campus, "step_free_routes": {}}
    assert "stairs_only" in room_info.generate({"id": "Z.2.10", "name": "Seminar room", "capacity": 20, "floor": 2},
                                               no_lift)["features"]
    assert not {"lake_view", "mountain_view", "sofa", "beanbags"} & set(room_info.FEATURES)


def test_generated_descriptions_are_rebuilt(app_env):
    conn = db.connect()
    rid = conn.execute("SELECT id FROM rooms LIMIT 1").fetchone()["id"]
    conn.execute("UPDATE room_info SET description_en = 'Lakeside view', features = 'lake_view' WHERE room_id = ?",
                 (rid,))
    conn.close()
    db.init()                                                   # an old made-up row is replaced on the next start
    about = room(user(1), rid)["about"]
    assert "Lakeside" not in about["description"]["en"] and about["features"]


# --- room temperature ---

def test_board_room_temperature(app_env):
    a = user(1)
    board = booking.BOARD_ROOM
    assert room(a, board)["temp_c"] is None                     # no thermometer: nothing made up
    assert a.post("/api/readings", json={"room_id": board, "temp_c": 22.46}).status_code == 200
    assert room(a, board)["temp_c"] == 22.5
    assert a.post("/api/readings", json={"room_id": board, "temp_c": 300}).status_code == 400


def test_simulated_temperature_is_plausible(app_env, monkeypatch):
    monkeypatch.setenv("SIMULATE", "1")
    temps = [r["temp_c"] for r in user(1).get("/api/rooms").json() if r["id"] != booking.BOARD_ROOM]
    assert temps and all(20 <= t <= 24.5 for t in temps)


# --- finding a quiet room ---

def test_quiet_suggestions_for_later_ignore_the_noise_now(app_env):
    a, b = user(1), user(2)
    reading(a, "V.1.02", people=4, noise_db=70)                 # loud right now, free at 12:00
    book(b, room="V.1.12", purpose="quiet_study", seats=2)      # someone studies quietly there at 12:00
    rooms = a.get("/api/suggest", params={"hours": 1, "mode": "partial", "seats": 1, "purpose": "quiet_study",
                                          "start": "2026-11-27T12:00"}).json()
    by_id = {r["id"]: r for r in rooms}
    assert by_id["V.1.02"]["noise_then"] == "quiet" and by_id["V.1.12"]["sharers"] == 2
    assert all(r["noise_then"] == "quiet" for r in rooms)
    assert [r["id"] for r in rooms].index("V.1.02") < [r["id"] for r in rooms].index("V.1.12")   # empty first


def test_assistant_says_whether_the_noise_is_now(app_env):
    c = TestClient(main.app)
    later = c.get("/api/assistant", params={"q": "quiet room for 2 tomorrow at 15:00"}).json()
    assert later["now"] is False and all(r["noise_then"] == "quiet" for r in later["rooms"])
    assert c.get("/api/assistant", params={"q": "quiet room now for 1"}).json()["now"] is True
