# Ranking: how the jury scores us, where we stand, and how we sell it

The jury's rubric is in this folder: `docs/Evaluation_Rubric_Smart_Campus_Room_Assistant.pdf` (Infineon challenge 01,
"Smart Campus Room Assistant"). Deliverables: **Sun 29 Nov, 10:00 CET**: a 5-minute presentation, a board recording
and access to this repository.

## The rubric in short

Three judges score six parts, 0 (not shown) to 5 (outstanding), so 30 points at most; the final score is the average of
the three judges. **On a tie, the higher "quality of the interaction" score wins.** XIAO ESP32-S3 Sense teams in Velxio
are scored on the same scale as the PSOC Edge E84 teams. Simulated signals, cloud services and LLM APIs are allowed,
but **the presentation must say what is simulated and what runs on external services. They score what we
demonstrate.**

| # | Part | 1 basic | 3 solid | 5 outstanding |
|---|---|---|---|---|
| 01 | Problem: a real problem with shared rooms, who has it, why it matters | vague or assumed | clear, familiar framing | specific users and a well-argued need |
| 02 | Idea: how original the solution is | close to the brief's examples | familiar idea with its own twist | an approach they did not expect |
| 03 | Ease of use: a room user gets what they need without instructions | needs explanation | clear on the main path | intuitive, quick, clear feedback, handles mistakes |
| 04 | Working scenario: one practical scenario from start to finish | slides or mock-up | works, with gaps or manual steps | runs end to end on the board |
| 05 | Capabilities: board capabilities chosen with purpose | board mainly shows output | two or three used with purpose | several working together, each with a clear role |
| 06 | On-board logic: how much the board senses, decides and responds by itself | logic on the laptop or cloud | part of the logic on the board | board senses and decides, on-device AI where it helps |

## Where we stand (review of 28 Nov)

| # | Part | Before | Now | Why |
|---|---|---|---|---|
| 01 | Problem | 3 | 3-4 | Ghost bookings and "is there a quiet free room?" are real. Gets to 4+ only if the pitch names the users and gives numbers (see the pitch below). |
| 02 | Idea | 4 | 4 | The real AAU campus in 3D, walking routes, left-item detection, voice ("Okay Gleb"), fire-alarm alert for deaf students, the door light. |
| 03 | Ease of use | 4 | 4-5 | Bilingual, search as you type, suggestions when a slot is taken, a room's state visible from the corridor (door light) and what the room is like (description and features) without opening anything. Accessibility (29 Nov): step-free routes by lift, a dyslexia-friendly font, step-free and accessible-toilet tags per room. |
| 04 | Working scenario | 4 | 4-5 | Book, sit in, leave, the room turns ghost and is released, and the LED on the board follows every step. Must be shown in the board recording. |
| 05 | Capabilities | 3 | 4 | Camera (people, left items), microphone (noise, voice trigger), Wi-Fi/MQTT, RGB LED (room state), temperature sensor (room temperature), each with its own job. The display and speaker are a laptop window standing in for them: say so. |
| 06 | On-board logic | 1-2 | 2-3 | The heavy recognition (YOLO, speech) runs on the laptop. **The jury told us this is OK** ("the board is kinda stupid": calculate on the laptop and send results to the board), so we won't be punished hard, but don't claim the board decides. Without the frame key, the board runs its own person model (TFLite Micro). Mention that. |

**Prediction: about 22-24 of 30** (before the door light: about 19-21). All six parts score above 0. The weakest are
06 (by design, agreed with the jury) and 01 (fixable in the pitch).

## What is simulated, what runs where (say this in the presentation)

- **Board:** XIAO ESP32S3 Sense **simulated in Velxio**. The camera is the laptop's webcam and the mic the laptop's
  microphone, fed through Velxio. The same sketch runs on a real board.
- **On the board:** camera capture, JPEG encoding, AES-128 encryption of every frame, microphone level (dB) and the
  speech trigger, MQTT, the door LED and the room temperature (NTC sensor, converted to °C on the board). In fallback
  (no key): its own 96x96 person model on the board.
- **On the laptop:** people count and left items (YOLO11s), speech-to-text (Whisper/Vosk), bookings and ghost release,
  the door-light state, the room display window (the XIAO has no screen or speaker).
- **External services:** the public MQTT broker (broker.hivemq.com) and a Cloudflare tunnel for the public website.
  No LLM API.
- **Simulated data:** every room except Z.1.04 (noise, temperature, walk-ins, other students' bookings). Room
  descriptions are facts from the campus plan plus the usual equipment per room type (`app/room_info.py`); the
  assistant's furniture (sofa, big table) is demo data. The Bluetooth radio isn't used: Velxio only shows that BLE
  starts (no scanning or connecting), so nothing could receive it.

## Board recording: the scenario to film (≈1 min)

1. Z.1.04 free: the board's LED is **green**, the website says Free.
2. Book Z.1.04 for "now" on the phone: the LED turns **red** (private) or **yellow** (shared) within a second.
3. Walk out of the camera: after the grace time the LED **blinks violet** (ghost) and the website shows "released at
   HH:MM". Come back: it turns red again. Stay away: it's released and turns **green**.
4. Leave a bottle or bag in view: "something left behind" on the website.
5. On the display: "take a break" turns the LED **blue**. SOS: **red flashing**.

Start the backend with short timers for this (`GHOST_GRACE_SECONDS=5`, `GHOST_RELEASE_SECONDS=15`). Run only **one**
backend while the board runs (each backend publishes the light to the same topic).

## The pitch: why AAU should buy these boards

**Who has the problem.** Students who need a room for group work or quiet study, especially at exam time, when the
booking system says "full" while half the booked rooms stand empty (ghost bookings). And the facility team, who
can't see which rooms are actually used.

**Why it matters (to check before the pitch: AAU's own numbers if we can get them; otherwise say these are
assumptions).** If even 1 in 5 bookings is a no-show, a campus with ~50 bookable rooms loses hundreds of room-hours a
week that students could have used. That's space the university pays for (heating, cleaning, lighting) and nobody
uses.

**Why a board in every room is worth buying:**
1. **Cheap:** a XIAO ESP32S3 Sense is a ~15 USD board, plus an LED and a case. That's per room, once, far less
   than commercial room-booking panels or occupancy sensors.
2. **It gives rooms back:** ghost bookings are released automatically, and the door light tells people passing by
   that a room is free.
3. **It saves energy:** the same occupancy signal can switch lights, heating and ventilation off in empty rooms.
4. **Privacy by design:** the board encrypts every frame before it leaves the room; the laptop reads it in memory,
   counts and throws it away (nothing is written to disk), and the booking system only ever sees counts and noise
   levels. On a real board (10-20x faster than Velxio) the person model can run on the board itself, so images
   wouldn't have to leave the room at all.
5. **It helps people:** lost-and-found ("you left your bag in Z.1.04"), a quiet-room guarantee (noise sensor, and
   quiet study only shares with quiet study), a fire-alarm alert for deaf students, SOS.
6. **It's accessible:** wheelchair users get a step-free route by lift to every bookable room, and each room says if
   it has step-free access and an accessible toilet on its floor; voice commands ("Okay Gleb") work the room display
   for people who can't reach or touch it; a dyslexia-friendly font for the whole site.
7. **It scales:** one MQTT topic per room, the same firmware everywhere, Wi-Fi only (eduroam on a real board).

## To do before 10:00

- [ ] Velxio (TODAREISTODO): add a NeoPixel, wire DIN to **D1**, VDD to 3V3 and VSS to GND. Paste the new
      `firmware/xiao_sense/sketch.ino`, Run, and check the serial monitor shows `light: free` (or similar).
- [ ] Velxio: add an NTC Temperature Sensor, wire VCC to **3V3**, GND to GND and OUT to **D0**; move its slider and
      check the serial monitor's readings show `"temp_c":...`.
- [ ] Film the scenario above with the LED in view.
- [ ] Pitch slides: problem with users and numbers, demo, the "what runs where" list, why AAU should buy it.
- [ ] One rehearsal under 5 minutes.
