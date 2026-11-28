"""What each room is like: a few words on what it's good for and its tags (features), in English and German.

Only what we know or what every room of that type has, nothing made up per room (no views, no sofas):
- From the campus plan (web/map3d/campus.json, built from campusplan.aau.at): the walk from the main entrance (or
  the nearest door, tag "walk:<minutes>:<main|door>"), whether there is a step-free way in (corridors and lifts only, see
  tools/campus3d/gen_routes.py "step_free_routes") and whether the floor has an accessible toilet ("accessible_wc").
- By room type: the usual equipment (seminar rooms a projector and whiteboard, computer rooms PCs, lecture halls
  a microphone and tiered seating). That is typical for AAU rooms, not checked room by room.

Stored in the `room_info` table (app/db.py builds it on every start). Rows with generated = 1 are rebuilt each time;
to give a room a hand-written description, edit its row and set generated = 0, then it is kept.
GET /api/rooms/{id} returns it as "about".
"""

import sqlite3

# key: (icon, English, German)
FEATURES = {
    "whiteboard": ("🧑‍🏫", "Whiteboard", "Whiteboard"),
    "projector": ("📽️", "Projector", "Beamer"),
    "screen": ("🖥️", "Big screen with HDMI", "Großer Bildschirm mit HDMI"),
    "sockets": ("🔌", "Power sockets", "Steckdosen"),
    "pcs": ("💻", "PCs", "PCs"),
    "microphone": ("🎤", "Microphone and speakers", "Mikrofon und Lautsprecher"),
    "tiered": ("🏟️", "Tiered seating", "Ansteigende Sitzreihen"),
    "step_free": ("♿", "Step-free access", "Stufenlos erreichbar"),
    "step_free_lift": ("♿", "Step-free by lift", "Stufenlos mit Lift"),
    "stairs_only": ("🪜", "Stairs only", "Nur über Treppen"),
    "accessible_wc": ("🚻", "Accessible toilet on this floor", "Barrierefreies WC auf der Etage"),
}

# the usual equipment of each room type
BY_TYPE = {
    "Seminar room": ["projector", "whiteboard"],
    "Computer room": ["pcs", "projector"],
    "Lecture hall": ["projector", "microphone", "tiered"],
    "Group work room": ["whiteboard", "screen"],
    "Student work room": ["sockets"],
}
GOOD_FOR = {   # (English, German): what the room is good for, in a few words
    "pcs": ("Coding and lab work", "Programmieren und PC-Übungen"),
    "talks": ("Lectures and talks", "Vorlesungen und Vorträge"),
    "small": ("Small groups, quiet study", "Kleine Gruppen, ruhiges Lernen"),
    "between": ("Studying between classes", "Lernen zwischen Lehrveranstaltungen"),
    "group": ("Group work", "Gruppenarbeit"),
    "seminar": ("Seminars, group work, presentations", "Seminare, Gruppenarbeit, Präsentationen"),
    "big": ("Seminars and presentations", "Seminare und Präsentationen"),
}
WALK_M_PER_MIN = 72   # 1.2 m/s, the same as the website's "Show the way"


def good_for(name: str, capacity: int) -> str:
    if name == "Computer room":
        return "pcs"
    if name == "Lecture hall":
        return "talks"
    if name == "Student work room":
        return "between"
    if name == "Group work room":
        return "group"
    if capacity <= 8:
        return "small"
    return "seminar" if capacity <= 30 else "big"


def generate(room: sqlite3.Row | dict, campus: dict | None = None) -> dict:
    """What one room is good for and its tags, from its type and seats and, with the map data, the campus plan."""
    campus = campus or {}
    name, capacity, rid = room["name"], room["capacity"], room["id"]
    floor = room["floor"] if "floor" in room.keys() else None
    building = next((b for b in campus.get("buildings", []) if b["id"] == rid.split(".")[0]), None)
    tags = []
    route = campus.get("routes", {}).get(rid)
    if route:
        tags.append(f"walk:{max(1, round(route['length'] / WALK_M_PER_MIN))}:{route['from']}")
    if "step_free_routes" in campus and route:
        step_free = campus["step_free_routes"].get(rid)
        if step_free is None:
            tags.append("stairs_only")
        elif len({p[2] for p in step_free["points"]}) > 1:
            tags.append("step_free_lift")
        else:
            tags.append("step_free")
    if building and floor in campus.get("accessible_wc", {}).get(building["id"], []):
        tags.append("accessible_wc")
    tags += BY_TYPE.get(name, BY_TYPE["Seminar room"])
    en, de = GOOD_FOR[good_for(name, capacity)]
    return {"room_id": rid, "description_en": en, "description_de": de, "features": ",".join(tags)}


def tag(key: str) -> dict | None:
    """A tag for the API: {key, icon, en, de}; "walk:<minutes>:<main|door>" is the walk from the entrance."""
    if key.startswith("walk:"):
        _, minutes, start = key.split(":")
        if start == "main":
            return {"key": "walk", "icon": "🚶", "en": f"{minutes} min from the main entrance",
                    "de": f"{minutes} Min. vom Haupteingang"}
        return {"key": "walk", "icon": "🚶", "en": f"{minutes} min from the nearest entrance",
                "de": f"{minutes} Min. vom nächsten Eingang"}
    if key in FEATURES:
        return {"key": key, "icon": FEATURES[key][0], "en": FEATURES[key][1], "de": FEATURES[key][2]}
    return None


def seed(conn: sqlite3.Connection, campus: dict | None = None) -> None:
    """Rebuilds the generated descriptions (hand-written rows, generated = 0, are kept)."""
    conn.execute("DELETE FROM room_info WHERE generated = 1")
    rooms = conn.execute("SELECT id, name, capacity, floor FROM rooms "
                         "WHERE id NOT IN (SELECT room_id FROM room_info)").fetchall()
    conn.executemany("INSERT INTO room_info (room_id, description_en, description_de, features, generated) "
                     "VALUES (:room_id, :description_en, :description_de, :features, 1)",
                     [generate(r, campus) for r in rooms])


def about(conn: sqlite3.Connection, room_id: str) -> dict | None:
    row = conn.execute("SELECT * FROM room_info WHERE room_id = ?", (room_id,)).fetchone()
    if not row:
        return None
    features = [t for k in row["features"].split(",") if (t := tag(k))]
    return {"description": {"en": row["description_en"], "de": row["description_de"]}, "features": features}
