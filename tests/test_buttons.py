from datetime import timedelta
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app import buttons, display, main, mqtt_feed, voice
from tests.test_api import NOW, app_env, book, reading, room, time_now, user  # noqa: F401

BOARD = "V.1.07a"   # the board room in the tests (app_env)
TOKEN = {"X-Display-Token": display.TOKEN}


@pytest.fixture(autouse=True)
def clean():
    for state in (display.fire_muted, buttons.selfie_requests, voice.last):
        state.clear()


def light(c):
    return room(c, BOARD)["light"]


def screen():
    return TestClient(main.app).get(f"/api/display/{BOARD}").json()


def said():
    return (screen()["voice"]["last"] or {}).get("message")


def test_sos_button_opens_one_emergency(app_env):
    a = user(1)
    assert main.board_button(BOARD, "sos")
    assert main.board_button(BOARD, "sos")              # the board repeats it until the light says "sos"
    state = screen()
    assert state["emergency"] and light(a) == "sos" and "police" in said()
    TestClient(main.app).delete(f"/api/display/{BOARD}/emergency", headers=TOKEN)
    assert light(a) == "free"
    assert main.board_button(BOARD, "sos") and screen()["emergency"]["id"] != state["emergency"]["id"]


def test_cancel_mutes_the_fire_alarm_for_two_minutes(app_env, time_now):
    assert screen()["fire_muted_until"] is None
    assert main.board_button(BOARD, "fire_off")
    assert screen()["fire_muted_until"] == (NOW + timedelta(minutes=2)).isoformat(timespec="seconds")
    time_now["t"] = NOW + timedelta(minutes=2, seconds=1)
    assert screen()["fire_muted_until"] is None          # listening again: a real alarm comes back


def test_cancel_does_not_end_an_emergency(app_env):
    a = user(1)
    main.board_button(BOARD, "sos")
    main.board_button(BOARD, "fire_off")
    assert light(a) == "sos" and screen()["emergency"]


def test_room_button_books_a_free_room(app_env):
    a = user(1)
    assert light(a) == "free"
    assert main.board_button(BOARD, "book")
    assert light(a) == "shared"                          # a walk-in for one person: others can still join
    assert said() == "Booked V.1.07a until 11:00. Enjoy!"   # 10:00 slot (it's 10:05), one hour


def test_walk_in_takes_half_an_hour_before_the_next_booking(app_env):
    a = user(1)
    assert book(a, room=BOARD, start="2026-11-27T10:30", hours=1, mode="full").status_code == 201
    assert light(a) == "free"                            # 25 min before: plain free
    assert main.board_button(BOARD, "book")
    assert said() == "Booked V.1.07a until 10:30. Enjoy!"


def test_walk_in_fails_when_the_room_is_taken(app_env):
    a = user(1)
    assert book(a, room=BOARD, start="2026-11-27T10:00", hours=1, mode="full").status_code == 201
    assert not main.board_button(BOARD, "book")
    assert said().startswith("Couldn't book")


def test_still_here_restarts_the_ghost_timer(app_env, time_now):
    a = user(1)
    assert book(a, room=BOARD, start="2026-11-27T10:00", hours=2, mode="full").status_code == 201
    reading(a, BOARD, people=1)
    for _ in range(14):                                  # everyone seems gone: ghost after the grace minute
        time_now["t"] += timedelta(seconds=5)
        reading(a, BOARD, people=0)
    assert light(a) == "ghost"
    assert main.board_button(BOARD, "here")
    reading(a, BOARD, people=0)
    assert light(a) == "busy"                            # the empty timer starts over
    assert said() == "Thanks, the room stays yours"


def test_still_here_needs_a_booking(app_env):
    assert not main.board_button(BOARD, "here")


def test_room_button_ends_a_break(app_env):
    a = user(1)
    c = TestClient(main.app)
    assert book(a, room=BOARD, start="2026-11-27T10:00", hours=1, mode="full").status_code == 201
    assert not main.board_button(BOARD, "back")          # no break running
    assert c.post(f"/api/display/{BOARD}/break", headers=TOKEN, json={"minutes": 10}).status_code == 200
    assert light(a) == "break"
    assert main.board_button(BOARD, "back")
    reading(a, BOARD, people=1)
    assert light(a) == "busy"


def test_held_room_button_asks_the_display_for_a_selfie(app_env):
    assert screen()["selfie_request"] is None
    assert main.board_button(BOARD, "selfie") and main.board_button(BOARD, "selfie")
    assert screen()["selfie_request"]["id"] == 2
    assert screen()["voice"]["last"] is None              # the countdown is the feedback, no card over the camera


def test_unknown_words_and_rooms_are_refused(app_env):
    assert not main.board_button(BOARD, "launch")
    assert not main.board_button("X.9.99", "sos")


def test_mqtt_button_is_answered_on_the_reply_topic(monkeypatch):
    client = SimpleNamespace(published=[])
    client.publish = lambda topic, payload: client.published.append((topic, payload))
    got = []

    class FakeClient:
        def __init__(self, *_a, **_k):
            pass

        def connect_async(self, *_a, **_k):
            pass

        def loop_start(self):
            pass

    monkeypatch.setattr(mqtt_feed.mqtt, "Client", FakeClient)
    c = mqtt_feed.start(lambda _: None, button=lambda r, w: got.append((r, w)) or w == "book")
    for word in ("book", "nope"):
        msg = SimpleNamespace(topic=f"aau-hack26/rooms/{BOARD}/button", payload=word.encode(), retain=False)
        c.on_message(client, None, msg)
    assert got == [(BOARD, "book"), (BOARD, "nope")]
    assert client.published == [(f"aau-hack26/rooms/{BOARD}/button/reply", "ok"),
                                (f"aau-hack26/rooms/{BOARD}/button/reply", "no")]
