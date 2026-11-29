import threading
from datetime import timedelta

from fastapi.testclient import TestClient

from app import display, main, room_light
from tests.test_api import NOW, app_env, book, reading, room, time_now, user  # noqa: F401

BOARD = "V.1.07a"   # the board room in the tests (app_env)
TOKEN = {"X-Display-Token": display.TOKEN}


def light(c):
    return room(c, BOARD)["light"]


def test_only_the_board_room_has_a_light(app_env):
    a = user(1)
    assert light(a) == "free" and room(a, "V.1.03")["light"] is None


def test_light_follows_the_bookings(app_env, time_now):
    a = user(1)
    assert book(a, room=BOARD, start="2026-11-27T10:30", hours=1, mode="full").status_code == 201
    time_now["t"] = NOW.replace(minute=10)          # 20 min before: still plain free
    assert light(a) == "free"
    time_now["t"] = NOW.replace(minute=20)          # 10 min before
    assert light(a) == "soon"
    time_now["t"] = NOW.replace(minute=30)
    reading(a, BOARD, people=2)
    assert light(a) == "busy"
    for _ in range(14):                             # everyone left; the board reports every 5 s
        time_now["t"] += timedelta(seconds=5)
        reading(a, BOARD, people=0)
    assert light(a) == "ghost"                      # after the 1 min grace: releasing soon


def test_shared_booking_is_yellow(app_env):
    a = user(1)
    assert book(a, room=BOARD, start="2026-11-27T10:00", hours=1, mode="partial", seats=2).status_code == 201
    reading(a, BOARD, people=2)
    assert light(a) == "shared"


def test_break_and_emergency(app_env):
    a = user(1)
    c = TestClient(main.app)
    assert book(a, room=BOARD, start="2026-11-27T10:00", hours=1, mode="full").status_code == 201
    reading(a, BOARD, people=1)
    assert c.post(f"/api/display/{BOARD}/break", headers=TOKEN, json={"minutes": 10}).status_code == 200
    assert light(a) == "break" and c.get(f"/api/display/{BOARD}").json()["light"] == "break"
    assert c.post(f"/api/display/{BOARD}/emergency", headers=TOKEN, json={"confirm": True}).status_code == 200
    assert light(a) == "sos"


def test_publisher_sends_changes_and_heartbeats(app_env, monkeypatch):
    monkeypatch.setattr(room_light, "TICK", 0.01)
    monkeypatch.setattr(room_light, "HEARTBEAT", 0.05)
    got, done = [], threading.Event()

    def publish(topic, word):
        got.append((topic, word))
        if len(got) >= 3:
            done.set()

    stop = threading.Event()
    room_light.start(publish, BOARD, stop)
    assert done.wait(2)
    stop.set()
    assert got[0] == (f"aau-hack26/rooms/{BOARD}/light", "free") and all(w == "free" for _, w in got)
