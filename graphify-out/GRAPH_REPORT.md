# Graph Report - hackathon-2026  (2026-11-28)

## Corpus Check
- 44 files · ~119,253 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 841 nodes · 2207 edges · 40 communities (26 shown, 14 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 54 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c869d1d2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- vision.py
- gen_campus.py
- mqtt_feed.py
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- assistant.py
- test_api.py
- now
- main.py
- api.js
- plan2d.js
- count
- suggest
- createPicker
- booking.py
- webcam.py
- voice.py
- ApiError
- db.py
- Conn
- test_voice.py
- display.py
- test_assistant.py
- test_display.py
- Voice
- display_room
- building3d.js
- gen_routes.py
- NoCacheStatic

## God Nodes (most connected - your core abstractions)
1. `t()` - 54 edges
2. `user()` - 50 edges
3. `book()` - 43 edges
4. `room()` - 33 edges
5. `main()` - 29 edges
6. `now()` - 29 edges
7. `ApiError` - 28 edges
8. `esc()` - 22 edges
9. `createPicker()` - 21 edges
10. `openRoom()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Roles` --references--> `people()`  [INFERRED]
  docs/PLAN.md → web/js/i18n.js
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `building()`  [INFERRED]
  docs/PLAN.md → web/js/api.js
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `selfie()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `gleb-claude (Backend + integration)` --references--> `people()`  [INFERRED]
  docs/LOG.md → web/js/i18n.js

## Import Cycles
- None detected.

## Communities (40 total, 14 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (129): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+121 more)

### Community 5 - "vision.py"
Cohesion: 0.12
Nodes (8): lifespan(), decrypt(), frame_key(), letterbox(), start(), Vision, test_frame_decrypts_like_the_board_encrypts(), test_key_is_read_from_the_firmware_header()

### Community 6 - "gen_campus.py"
Cohesion: 0.06
Nodes (30): on_message(), 3D campus map (tom-claude; built and working, standalone for now), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+22 more)

### Community 8 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.12
Nodes (14): qr_svg(), Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product (+6 more)

### Community 11 - "test_api.py"
Cohesion: 0.10
Nodes (46): book(), reading(), room(), test_availability_slots(), test_bad_input_gives_400_with_error(), test_board_disconnect_and_recovery_during_demo(), test_board_left_items(), test_board_room_presence_and_live() (+38 more)

### Community 12 - "now"
Cohesion: 0.16
Nodes (13): now(), add_favorite(), ask_assistant(), calendar(), cancel_booking(), get_conn(), get_selfie(), me() (+5 more)

### Community 13 - "main.py"
Cohesion: 0.11
Nodes (12): BookingRequest, Credentials, in_transaction(), mqtt_reading(), post_reading(), RatingRequest, Reading, Registration (+4 more)

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (24): ApiError, ask(), availability(), book(), building(), calendar(), cancel(), favorites() (+16 more)

### Community 15 - "plan2d.js"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "count"
Cohesion: 0.12
Nodes (9): online(), count(), nms(), resample(), Speech, without_gaps(), test_count_keeps_one_box_per_object_and_only_near_items(), test_speech_is_cut_out_like_on_the_board() (+1 more)

### Community 18 - "createPicker"
Cohesion: 0.19
Nodes (22): createPicker(), cardHtml(), choose(), defaultStart(), drawCalendar(), drawKinds(), fitTime(), loadSlots() (+14 more)

### Community 19 - "booking.py"
Cohesion: 0.06
Nodes (57): answer(), furnished(), furniture_of(), number(), parse(), availability(), booking_out(), calendar() (+49 more)

### Community 20 - "webcam.py"
Cohesion: 0.10
Nodes (15): heard(), live_frame(), board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items() (+7 more)

### Community 23 - "voice.py"
Cohesion: 0.10
Nodes (12): command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), speaking_time(), state() (+4 more)

### Community 24 - "ApiError"
Cohesion: 0.13
Nodes (11): ApiError, public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), display_selfie(), rooms() (+3 more)

### Community 25 - "db.py"
Cohesion: 0.10
Nodes (11): check_password(), hash_password(), new_token(), valid_email(), columns(), connect(), db_path(), init() (+3 more)

### Community 26 - "Conn"
Cohesion: 0.40
Nodes (7): create_booking(), display_sound(), login(), logout(), rate_room(), register(), start_session()

### Community 27 - "test_voice.py"
Cohesion: 0.16
Nodes (17): sound(), parse(), clean(), say(), shown(), test_board_reading_is_the_trigger(), test_book_by_voice(), test_command_after_a_pause() (+9 more)

### Community 28 - "display.py"
Cohesion: 0.11
Nodes (9): Launcher, load_token(), quiet_for(), room_noise(), selfie(), set_sound(), start(), take_selfie() (+1 more)

### Community 29 - "test_assistant.py"
Cohesion: 0.16
Nodes (11): app_env(), time_now(), test_assistant_api_suggests_bookable_rooms(), test_assistant_picks_a_free_room_with_the_furniture(), favorites(), test_favorite_flags_on_room_endpoints(), test_favorites_are_per_account_and_kept_after_logout(), test_favorites_dont_change_booking() (+3 more)

### Community 30 - "test_display.py"
Cohesion: 0.19
Nodes (12): camera_frame(), sensor_until(), act(), clean_display(), test_actions_need_the_display_token(), test_break_can_end_early(), test_break_keeps_the_booking_while_the_room_is_empty(), test_emergency_calls_police() (+4 more)

### Community 31 - "Voice"
Cohesion: 0.18
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "display_room"
Cohesion: 0.14
Nodes (11): BreakRequest, display_break(), display_break_end(), display_camera(), display_emergency(), display_emergency_end(), display_room(), display_state() (+3 more)

### Community 33 - "building3d.js"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `people()` connect `app.js` to `PLAN: Smart Campus Room Booking (Infineon challenge), building V`, `createPicker`, `booking.py`?**
  _High betweenness centrality (0.296) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05229408512990603 - nodes in this community are weakly interconnected._
- **Why does `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` connect `booking.py` to `PLAN: Smart Campus Room Booking (Infineon challenge), building V`, `app.js`, `api.js`?**
  _High betweenness centrality (0.288) - this node is a cross-community bridge._
- **Should `vision.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11688311688311688 - nodes in this community are weakly interconnected._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.061955965181771634 - nodes in this community are weakly interconnected._
- **Should `PLAN: Smart Campus Room Booking (Infineon challenge), building V` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09675324675324676 - nodes in this community are weakly interconnected._