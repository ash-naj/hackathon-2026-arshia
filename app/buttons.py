"""The board room's hardware buttons (firmware/xiao_sense/sketch.ino), so the room works without the touch display.

The board decides what a press means (it knows the light's colour) and publishes one word to
aau-hack26/rooms/<room>/button. This module carries it out and answers "ok" or "no" on .../button/reply: the board
flashes green twice or red three times. The display shows and says what happened, on the same card as the voice
commands (app/voice.py).

  sos       red button, 5 presses within 4 s: opens an emergency like the display's SOS (simulated police call).
            The board shows SOS itself at once and repeats the word until the light says "sos", so this is idempotent.
  fire_off  cancel button held 2 s: a falsely detected fire alarm on the display goes away. The display ignores alarm
            beeps for FIRE_MUTE, then listens again, so a real alarm that keeps beeping comes back.
            (It deliberately can't end an emergency: that stays on the display.)
  book      big button while the light is green: books the room from this half hour, for WALK_IN_HOURS (or 30 min if
            that doesn't fit), through the "Door button" account
  here      big button while the room is taken: someone is here, so the empty (ghost) timer starts over
  back      big button during a break: the break ends
  selfie    big button held 1.5 s: the display takes a group selfie after its 3 s countdown
"""

import logging
import sqlite3
import threading
from datetime import datetime, timedelta

from app import booking, display, voice
from app.booking import ApiError

log = logging.getLogger(__name__)

WORDS = ("sos", "fire_off", "book", "here", "back", "selfie")
WALK_IN_HOURS = (1.0, 0.5)   # tried in this order
FIRE_MUTE = timedelta(minutes=2)
DOOR_EMAIL = "door-button@system.local"
LABELS = {"sos": "SOS button", "fire_off": "Cancel button", "book": "Room button", "here": "Room button",
          "back": "Room button", "selfie": "Room button (held)"}

lock = threading.Lock()
selfie_requests: dict[str, dict] = {}   # room_id -> {"id": n, "at": iso}; the display takes the photo


def door_user(conn: sqlite3.Connection) -> int:
    row = conn.execute("SELECT id FROM users WHERE email = ?", (DOOR_EMAIL,)).fetchone()
    if row:
        return row["id"]
    # "!" is no valid password hash, so nobody can log in as this user
    return conn.execute("INSERT INTO users (email, name, pw_hash) VALUES (?, 'Door button', '!')",
                        (DOOR_EMAIL,)).lastrowid


def open_emergency(conn: sqlite3.Connection, room_id: str, now: datetime) -> sqlite3.Row:
    """The room's open emergency, opened now if there is none (display SOS and SOS button share this)."""
    row = conn.execute("SELECT * FROM emergencies WHERE room_id = ? AND resolved_at IS NULL ORDER BY id DESC",
                       (room_id,)).fetchone()
    if row is None:
        cur = conn.execute("INSERT INTO emergencies (room_id, created_at) VALUES (?, ?)",
                           (room_id, now.isoformat(timespec="seconds")))
        row = conn.execute("SELECT * FROM emergencies WHERE id = ?", (cur.lastrowid,)).fetchone()
        display.log.warning("EMERGENCY in %s: police (133) called (simulated)", room_id)
    return row


def walk_in(conn: sqlite3.Connection, room_id: str, now: datetime) -> tuple[bool, str]:
    start = booking.slot_start(now)
    problem = "The room can't be booked right now"
    for hours in WALK_IN_HOURS:
        req = {"room_id": room_id, "start": start, "hours": hours, "mode": "partial", "seats": 1,
               "purpose": "custom", "custom_purpose": "Booked at the door"}
        try:
            b = booking.create_booking(conn, door_user(conn), req, now)
        except ApiError as exc:
            problem = exc.message
            continue
        return True, f"Booked {room_id} until {b['end'][11:16]}. Enjoy!"
    return False, f"Couldn't book: {problem}"


def run(conn: sqlite3.Connection, room_id: str, word: str, now: datetime) -> tuple[bool, str]:
    """Does what the button asked; returns (ok, message for the display)."""
    if word == "sos":
        open_emergency(conn, room_id, now)
        return True, "Emergency: police called (SOS button)"
    if word == "fire_off":
        display.mute_fire(room_id, now + FIRE_MUTE)
        return True, "Fire alarm dismissed. Listening again in 2 minutes"
    if word == "book":
        return walk_in(conn, room_id, now)
    if word == "here":
        if not booking.current_bookings(conn, room_id, now):
            return False, "Nobody has booked this room right now"
        # counts as someone seen in the room: the empty timer starts over with the next empty reading
        booking.record_reading(conn, room_id, None, 1, now, counted=False)
        return True, "Thanks, the room stays yours"
    if word == "back":
        if not any(b["break_until"] and booking.parse(b["break_until"]) > now
                   for b in booking.current_bookings(conn, room_id, now)):
            return False, "There is no break to end"
        booking.end_break(conn, room_id, now)
        return True, "Welcome back, break ended"
    if word == "selfie":   # the display takes it (board camera or its own webcam) and says if it can't
        with lock:
            n = selfie_requests.get(room_id, {}).get("id", 0) + 1
            selfie_requests[room_id] = {"id": n, "at": now.isoformat(timespec="seconds")}
        return True, "Selfie in 3 seconds: smile!"
    return False, "Unknown button"


def handle(conn: sqlite3.Connection, room_id: str, word: str, now: datetime) -> bool:
    """One button word from the board: runs it, shows the outcome on the display. Returns whether it worked."""
    booking.get_room(conn, room_id)
    try:
        ok, message = run(conn, room_id, word, now)
    except ApiError as exc:
        ok, message = False, exc.message
    if word != "selfie" or not ok:   # the selfie's own countdown is the feedback; a card would cover the camera
        voice.announce(room_id, now, LABELS.get(word, "Button"), word, ok, message)
    log.warning("BUTTON %s: %s -> %s", room_id, word, message)
    return ok


def selfie_request(room_id: str) -> dict | None:
    with lock:
        return selfie_requests.get(room_id)
