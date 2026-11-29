# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 45 files · ~122,900 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 862 nodes · 2285 edges · 46 communities (31 shown, 15 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 44 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `62c89259`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- Launcher
- gen_campus.py
- vision.py
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- re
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
- ApiError
- test_voice.py
- display.py
- test_assistant.py
- test_display.py
- Voice
- display_room
- building3d.js
- gen_routes.py
- NoCacheStatic
- fixture
- qr_svg
- lifespan
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- LaptopMic
- voice.py
- find_browser

## God Nodes (most connected - your core abstractions)
1. `t()` - 56 edges
2. `user()` - 51 edges
3. `book()` - 44 edges
4. `room()` - 35 edges
5. `now()` - 30 edges
6. `main()` - 30 edges
7. `esc()` - 25 edges
8. `ApiError` - 24 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `The board: XIAO ESP32S3 Sense in Velxio` --references--> `people()`  [INFERRED]
  README.md → web/js/i18n.js
- `gleb-claude (Backend + integration)` --references--> `people()`  [INFERRED]
  docs/LOG.md → web/js/i18n.js
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `selfie()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `clearRoute()`  [INFERRED]
  docs/PLAN.md → web/map3d/building3d.js

## Import Cycles
- None detected.

## Communities (46 total, 15 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (129): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+121 more)

### Community 5 - "Launcher"
Cohesion: 0.22
Nodes (4): Launcher, online(), quiet_for(), start()

### Community 6 - "gen_campus.py"
Cohesion: 0.06
Nodes (30): on_message(), 3D campus map (tom-claude; built and working, standalone for now), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+22 more)

### Community 8 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.20
Nodes (9): answer(), furnished(), furniture_of(), number(), parse(), slot_start(), test_building_filter_and_nonsense(), test_furniture_wishes_are_understood() (+1 more)

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (85): camera_frame(), sound(), app_env(), book(), reading(), room(), sensor_until(), test_availability_slots() (+77 more)

### Community 12 - "now"
Cohesion: 0.17
Nodes (14): now(), add_favorite(), ask_assistant(), calendar(), cancel_booking(), display_break_end(), display_camera(), display_emergency_end() (+6 more)

### Community 13 - "main.py"
Cohesion: 0.12
Nodes (12): BookingRequest, BreakRequest, create_booking(), Credentials, display_break(), display_sound(), get_conn(), rate_room() (+4 more)

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "plan2d.js"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "count"
Cohesion: 0.17
Nodes (7): microphone(), resample(), Speech, without_gaps(), test_constant_chatter_becomes_background(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

### Community 18 - "createPicker"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "booking.py"
Cohesion: 0.07
Nodes (54): availability(), booking_out(), calendar(), can_rate(), create_booking(), current_bookings(), end_break(), favorite_ids() (+46 more)

### Community 20 - "webcam.py"
Cohesion: 0.12
Nodes (15): heard(), live_frame(), board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items() (+7 more)

### Community 23 - "voice.py"
Cohesion: 0.19
Nodes (6): command(), handle(), minutes_in(), next_slot(), parse_time(), state()

### Community 24 - "ApiError"
Cohesion: 0.15
Nodes (9): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), display_selfie(), rooms(), session_user() (+1 more)

### Community 25 - "db.py"
Cohesion: 0.18
Nodes (7): columns(), connect(), db_path(), init(), load_rooms(), upgrade(), test_search_finds_map_labels()

### Community 26 - "ApiError"
Cohesion: 0.31
Nodes (6): ApiError, get_selfie(), login(), logout(), register(), start_session()

### Community 27 - "test_voice.py"
Cohesion: 0.20
Nodes (7): parse(), wake_parts(), test_many_ways_to_say_it(), test_parse(), test_second_wake_word_misheard_in_one_breath(), test_several_commands_in_one_breath(), test_vosk_turn_of_the_sound_means_off()

### Community 28 - "display.py"
Cohesion: 0.14
Nodes (7): new_token(), load_token(), room_noise(), selfie(), set_sound(), take_selfie(), test_display_link_for_other_devices()

### Community 29 - "test_assistant.py"
Cohesion: 0.16
Nodes (8): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading(), vision_reading(), voice_command(), test_every_camera_count_is_confirmed_to_the_board()

### Community 30 - "test_display.py"
Cohesion: 0.16
Nodes (5): count(), letterbox(), nms(), Vision, test_count_keeps_one_box_per_object_and_only_near_items()

### Community 32 - "display_room"
Cohesion: 0.25
Nodes (6): display_emergency(), display_room(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 33 - "building3d.js"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

### Community 34 - "gen_routes.py"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "NoCacheStatic"
Cohesion: 0.39
Nodes (3): check_password(), hash_password(), valid_email()

### Community 38 - "qr_svg"
Cohesion: 0.22
Nodes (7): qr_svg(), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, Room display + speaker (gleb-claude backend `app/display.py`, page `web/display.html` by Arshia), Rooms: `web/map3d/campus.json` is the single source (tom-claude; read by the backend, the map and the UI), Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)

### Community 39 - "lifespan"
Cohesion: 0.29
Nodes (5): lifespan(), start(), frame_key(), start(), test_key_is_read_from_the_firmware_header()

### Community 40 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.25
Nodes (7): Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product, Roles, Rules for every agent, Timeline (today, Fri 27 Nov)

### Community 42 - "voice.py"
Cohesion: 0.15
Nodes (6): decrypt(), merge_numbers(), voice_user(), vosk_model(), words_of(), test_frame_decrypts_like_the_board_encrypts()

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `people()` connect `app.js` to `hackathon-2026`, `createPicker`, `booking.py`?**
  _High betweenness centrality (0.340) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05373134328358209 - nodes in this community are weakly interconnected._
- **Why does `gleb-claude (Backend + integration)` connect `booking.py` to `app.js`?**
  _High betweenness centrality (0.340) - this node is a cross-community bridge._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.061955965181771634 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05094185094185094 - nodes in this community are weakly interconnected._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06703146374829001 - nodes in this community are weakly interconnected._