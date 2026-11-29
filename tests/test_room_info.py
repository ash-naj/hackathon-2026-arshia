from app import room_info
from tests.test_api import app_env, room, time_now, user  # noqa: F401


def test_every_room_gets_a_description(app_env):
    a = user(1)
    for r in a.get("/api/rooms").json():
        about = room(a, r["id"])["about"]
        assert about["description"]["en"] and about["description"]["de"]
        assert about["features"] and all(f["icon"] and f["en"] and f["de"] for f in about["features"])


def test_descriptions_are_fixed_and_fit_the_room_type():
    pc = {"id": "Z.0.18", "name": "Computer room", "capacity": 30}
    assert room_info.generate(pc) == room_info.generate(pc)                 # same on every laptop and restart
    assert "pcs" in room_info.generate(pc)["features"].split(",")
    hall = room_info.generate({"id": "HS 1", "name": "Lecture hall", "capacity": 300})
    assert {"microphone", "tiered"} <= set(hall["features"].split(","))
    assert hall["description_en"] == "Lectures and talks" and hall["description_de"] == "Vorlesungen und Vorträge"


def test_an_edited_description_is_kept(app_env):
    from app import db
    conn = db.connect()
    rid = conn.execute("SELECT id FROM rooms LIMIT 1").fetchone()["id"]
    conn.execute("UPDATE room_info SET description_en = 'Our favourite room', features = 'whiteboard', generated = 0 "
                 "WHERE room_id = ?", (rid,))
    conn.close()
    db.init()                                                               # a restart doesn't overwrite it
    about = room(user(1), rid)["about"]
    assert about["description"]["en"] == "Our favourite room" and [f["key"] for f in about["features"]] == ["whiteboard"]
