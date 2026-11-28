"""What each room is like: a short description and its features ("good lighting", "sofa", ...), in English and German.

Made up for the demo: every room gets a random but fixed set (seeded with its id, so it's the same on every laptop and
after every restart), picked to fit its type (computer rooms have PCs, lecture halls a microphone, small group rooms
often a sofa). Stored in the `room_info` table (app/db.py fills it for rooms that have none yet); edit a row there to
give a room its real description. GET /api/rooms/{id} returns it as "about".
"""

import random
import sqlite3

# key: (icon, English, German)
FEATURES = {
    "daylight": ("☀️", "Good natural light", "Viel Tageslicht"),
    "bright": ("💡", "Bright, even lighting", "Helle, gleichmäßige Beleuchtung"),
    "sofa": ("🛋️", "Sofa", "Sofa"),
    "beanbags": ("🫘", "Beanbags", "Sitzsäcke"),
    "whiteboard": ("🧑‍🏫", "Whiteboard", "Whiteboard"),
    "flipchart": ("📝", "Flipchart", "Flipchart"),
    "projector": ("📽️", "Projector", "Beamer"),
    "screen": ("🖥️", "Big screen with HDMI", "Großer Bildschirm mit HDMI"),
    "video": ("🎥", "Video-call camera", "Kamera für Videocalls"),
    "sockets": ("🔌", "Power at every seat", "Strom an jedem Platz"),
    "lake_view": ("🏞️", "View of the lake", "Blick auf den See"),
    "mountain_view": ("⛰️", "Mountain view", "Bergblick"),
    "windows": ("🪟", "Windows that open", "Fenster zum Öffnen"),
    "aircon": ("❄️", "Air conditioning", "Klimaanlage"),
    "blinds": ("🌑", "Blackout blinds", "Verdunkelung"),
    "plants": ("🪴", "Plants", "Pflanzen"),
    "round_tables": ("⭕", "Round tables for groups", "Runde Gruppentische"),
    "standing_desk": ("🧍", "Standing desk", "Stehtisch"),
    "quiet": ("🤫", "Away from the corridor, quiet", "Abseits vom Gang, ruhig"),
    "coffee": ("☕", "Coffee machine nearby", "Kaffeeautomat in der Nähe"),
    "accessible": ("♿", "Step-free access", "Barrierefrei"),
    "lockers": ("🔐", "Lockers outside", "Spinde vor dem Raum"),
    "pcs": ("💻", "PCs with Windows and Linux", "PCs mit Windows und Linux"),
    "dual_monitors": ("🖥️", "Two monitors per PC", "Zwei Monitore pro PC"),
    "printer": ("🖨️", "Printer next door", "Drucker nebenan"),
    "microphone": ("🎤", "Microphone and speakers", "Mikrofon und Lautsprecher"),
    "tiered": ("🪜", "Tiered seating", "Ansteigende Sitzreihen"),
}

# features each room type always has, and the ones it may get
BY_TYPE = {
    "Computer room": (["pcs", "projector", "sockets"], ["dual_monitors", "printer", "aircon", "blinds", "bright", "accessible"]),
    "Lecture hall": (["projector", "microphone", "tiered"], ["blinds", "video", "accessible", "aircon", "sockets", "bright"]),
    "Group work room": (["whiteboard", "screen"], ["sofa", "beanbags", "round_tables", "plants", "daylight", "coffee",
                                                 "windows", "standing_desk", "video"]),
    "Student work room": (["sockets"], ["sofa", "beanbags", "plants", "daylight", "coffee", "lockers", "quiet", "windows"]),
}
SEMINAR = (["whiteboard"], ["projector", "screen", "daylight", "bright", "sofa", "sockets", "lake_view", "mountain_view",
                            "windows", "plants", "round_tables", "quiet", "coffee", "accessible", "flipchart", "video",
                            "aircon", "blinds", "standing_desk"])

MOOD = [("Bright", "Heller"), ("Calm", "Ruhiger"), ("Cozy", "Gemütlicher"), ("Spacious", "Geräumiger"),
        ("Friendly", "Freundlicher"), ("Modern", "Moderner")]
TYPE_DE = {"Seminar room": "Seminarraum", "Computer room": "Computerraum", "Group work room": "Gruppenarbeitsraum",
           "Student work room": "Studierendenarbeitsraum", "Lecture hall": "Hörsaal"}
BEST_FOR = {   # (English, German) by what the features suggest
    "group": ("Good for group work and meetings.", "Gut für Gruppenarbeit und Besprechungen."),
    "quiet": ("Good for quiet study.", "Gut zum ruhigen Lernen."),
    "talks": ("Good for talks and presentations.", "Gut für Vorträge und Präsentationen."),
    "pcs": ("Good for coding and lab work.", "Gut zum Programmieren und für Übungen am PC."),
}


def generate(room: sqlite3.Row | dict) -> dict:
    """A random but fixed description for one room (the same every time for the same id)."""
    rng = random.Random(room["id"])
    always, maybe = BY_TYPE.get(room["name"], SEMINAR)
    picked = always + rng.sample(maybe, k=min(len(maybe), rng.randint(2, 4)))
    for a, b in (("lake_view", "mountain_view"), ("beanbags", "sofa"), ("projector", "screen")):
        if a in picked and b in picked and b not in always:
            picked.remove(b)
    mood_en, mood_de = rng.choice(MOOD)
    type_de = TYPE_DE.get(room["name"], room["name"])
    if "pcs" in picked:
        best = "pcs"
    elif "tiered" in picked or ("projector" in picked and room["capacity"] >= 30):
        best = "talks"
    elif "quiet" in picked or room["capacity"] <= 4:
        best = "quiet"
    else:
        best = "group"
    top = picked[len(always):][:2] or picked[:2]   # the room's own extras first
    en = (f"{mood_en} {room['name'].lower()} for up to {room['capacity']} people. {BEST_FOR[best][0]} "
          f"Highlights: {' and '.join(FEATURES[k][1][0].lower() + FEATURES[k][1][1:] for k in top)}.")
    de = (f"{mood_de} {type_de} für bis zu {room['capacity']} Personen. {BEST_FOR[best][1]} "
          f"Highlights: {' und '.join(FEATURES[k][2] for k in top)}.")
    return {"room_id": room["id"], "description_en": en, "description_de": de, "features": ",".join(picked)}


def seed(conn: sqlite3.Connection) -> None:
    """Gives every room without a row in room_info its made-up description."""
    rooms = conn.execute("SELECT id, name, capacity FROM rooms WHERE id NOT IN (SELECT room_id FROM room_info)").fetchall()
    conn.executemany("INSERT INTO room_info (room_id, description_en, description_de, features) "
                     "VALUES (:room_id, :description_en, :description_de, :features)",
                     [generate(r) for r in rooms])


def about(conn: sqlite3.Connection, room_id: str) -> dict | None:
    row = conn.execute("SELECT * FROM room_info WHERE room_id = ?", (room_id,)).fetchone()
    if not row:
        return None
    features = [{"key": k, "icon": FEATURES[k][0], "en": FEATURES[k][1], "de": FEATURES[k][2]}
                for k in row["features"].split(",") if k in FEATURES]
    return {"description": {"en": row["description_en"], "de": row["description_de"]}, "features": features}
