"""What each room is like: a short description and its features, in English and German.

Only what we know or what every room of that type has, nothing made up per room (no views, no sofas):
- From the campus plan (web/map3d/campus.json, built from campusplan.aau.at): building, floor, seats, the walk from
  the main entrance (or the nearest door), whether there is a step-free way in (corridors and lifts only, see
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
    "step_free_lift": ("♿", "Step-free access by lift", "Stufenlos mit dem Lift"),
    "stairs_only": ("🪜", "Stairs only: no lift in the campus plan", "Nur über Stiegen: kein Lift im Campusplan"),
    "accessible_wc": ("🚻", "Accessible toilet on this floor", "Barrierefreies WC auf dieser Etage"),
}

# the usual equipment of each room type
BY_TYPE = {
    "Seminar room": ["projector", "whiteboard"],
    "Computer room": ["pcs", "projector"],
    "Lecture hall": ["projector", "microphone", "tiered"],
    "Group work room": ["whiteboard", "screen"],
    "Student work room": ["sockets"],
}
TYPE_DE = {"Seminar room": "Seminarraum", "Computer room": "Computerraum", "Group work room": "Gruppenarbeitsraum",
           "Student work room": "Studierendenarbeitsraum", "Lecture hall": "Hörsaal"}
GOOD_FOR = {   # (English, German)
    "pcs": ("Good for coding and lab work.", "Gut zum Programmieren und für Übungen am PC."),
    "talks": ("Built for lectures and talks.", "Für Vorlesungen und Vorträge gebaut."),
    "small": ("Good for small groups and quiet study.", "Gut für kleine Gruppen und ruhiges Lernen."),
    "between": ("Good for studying between classes.", "Gut zum Lernen zwischen den Lehrveranstaltungen."),
    "group": ("Good for group work.", "Gut für Gruppenarbeit."),
    "seminar": ("Good for seminars, group work and presentations.",
                "Gut für Seminare, Gruppenarbeit und Präsentationen."),
    "big": ("Good for seminars and presentations.", "Gut für Seminare und Präsentationen."),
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
    """The description of one room from its type and seats and, with the map data, the campus plan's facts."""
    campus = campus or {}
    name, capacity, rid = room["name"], room["capacity"], room["id"]
    floor = room["floor"] if "floor" in room.keys() else None
    features = list(BY_TYPE.get(name, BY_TYPE["Seminar room"]))
    type_de = TYPE_DE.get(name, name)
    en = [f"{name} for up to {capacity} people"]
    de = [f"{type_de} für bis zu {capacity} Personen"]
    building = next((b for b in campus.get("buildings", []) if b["id"] == rid.split(".")[0]), None)
    if building and floor is not None:
        named = f"{building['name']} ({building['id']})" if building.get("name") else None
        en[0] += f", floor {floor}, {named or 'building ' + building['id']}"
        de[0] += f", Etage {floor}, {named or 'Gebäude ' + building['id']}"
    en[0] += "."
    de[0] += "."
    key = good_for(name, capacity)
    en.append(GOOD_FOR[key][0])
    de.append(GOOD_FOR[key][1])
    route = campus.get("routes", {}).get(rid)
    if route:
        minutes = max(1, round(route["length"] / WALK_M_PER_MIN))
        if route["from"] == "main":
            en.append(f"About {minutes} min walk from the main entrance.")
            de.append(f"Etwa {minutes} Min. zu Fuß vom Haupteingang.")
        else:
            en.append(f"About {minutes} min walk from the nearest entrance.")
            de.append(f"Etwa {minutes} Min. zu Fuß vom nächsten Eingang.")
    if "step_free_routes" in campus and route:
        step_free = campus["step_free_routes"].get(rid)
        if step_free is None:
            features.append("stairs_only")
        elif len({p[2] for p in step_free["points"]}) > 1:
            features.append("step_free_lift")
        else:
            features.append("step_free")
    if building and floor in campus.get("accessible_wc", {}).get(building["id"], []):
        features.append("accessible_wc")
    return {"room_id": rid, "description_en": " ".join(en), "description_de": " ".join(de),
            "features": ",".join(features)}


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
    features = [{"key": k, "icon": FEATURES[k][0], "en": FEATURES[k][1], "de": FEATURES[k][2]}
                for k in row["features"].split(",") if k in FEATURES]
    return {"description": {"en": row["description_en"], "de": row["description_de"]}, "features": features}
