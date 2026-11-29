"""The board room's status light: the backend works out the room's state and tells the board which colour to show.

The board (firmware/xiao_sense/sketch.ino) has an RGB LED (WS2812) at the door. Deciding the state needs the
bookings, so it happens here; the board subscribes to aau-hack26/rooms/<room>/light and only drives the LED.
Payload: one word, retained (a board that (re)connects gets the current state at once), re-sent every
HEARTBEAT seconds so the board knows the backend is alive (it shows "offline" after ~15 s without one).

  free    green           nobody booked it, walk in or book it
  soon    green, blinking  free now, but a booking starts within SOON_MINUTES
  shared  yellow          booked as shared: there are seats left, join it
  busy    red             booked privately or full
  ghost   violet, blinking booked but nobody is there: it will be released soon
  break   blue            the group is on a break (room display), the room stays theirs
  sos     red, fast blink  an emergency call from the room display is open
  closed  off             not bookable today
"""

import logging
import os
import sqlite3
import threading
import time
from collections.abc import Callable
from datetime import datetime, timedelta

from app import booking, clock, db

log = logging.getLogger(__name__)

SOON_MINUTES = 15
HEARTBEAT = 5          # seconds between repeats of an unchanged state
TICK = 1.0             # seconds between checks
TOPIC = "aau-hack26/rooms/{room}/light"
LIGHTS = ("free", "soon", "shared", "busy", "ghost", "break", "sos", "closed")


def light(conn: sqlite3.Connection, room_id: str, now: datetime) -> str:
    """The colour word for the room right now."""
    room = booking.get_room(conn, room_id)
    state = booking.room_state(conn, room, now)
    if conn.execute("SELECT 1 FROM emergencies WHERE room_id = ? AND resolved_at IS NULL",
                    (room_id,)).fetchone():
        return "sos"
    if state["status"] in ("closed", "unbookable"):
        return "closed"
    if state["status"] == "ghost":
        return "ghost"
    if state["break_until"]:
        return "break"
    if state["status"] == "full":
        return "busy"
    if state["bookings_now"]:
        return "shared"
    soon = booking.overlapping(conn, room_id, now, now + timedelta(minutes=SOON_MINUTES))
    return "soon" if soon else "free"


def start(publish: Callable[[str, str], object], room_id: str = booking.BOARD_ROOM,
          stop: threading.Event | None = None) -> threading.Thread | None:
    """Publishes the room's light whenever it changes (and every HEARTBEAT s) with publish(topic, word), until stop
    is set (never by default)."""
    if os.environ.get("ROOM_LIGHT", "1") == "0":
        return None
    topic = TOPIC.format(room=room_id)
    stop = stop or threading.Event()

    def run():
        last, sent_at = None, 0.0
        while not stop.is_set():
            try:
                conn = db.connect()
                try:
                    word = light(conn, room_id, clock.now())
                finally:
                    conn.close()
                if word != last or time.monotonic() - sent_at >= HEARTBEAT:
                    publish(topic, word)
                    if word != last:
                        log.warning("room light: %s -> %s", room_id, word)
                    last, sent_at = word, time.monotonic()
            except Exception:  # a hiccup (e.g. the room is missing) must never stop the light
                log.exception("room light for %s failed", room_id)
            stop.wait(TICK)

    if not log.handlers:   # uvicorn doesn't show app loggers
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s %(message)s", "%H:%M:%S"))
        log.addHandler(handler)
    thread = threading.Thread(target=run, name="room-light", daemon=True)
    thread.start()
    return thread
