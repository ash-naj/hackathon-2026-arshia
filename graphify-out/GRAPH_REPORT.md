# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 45 files · ~123,151 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 865 nodes · 2294 edges · 49 communities (32 shown, 17 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 45 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b2115c1a`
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
- json
- test_voice.py
- display.py
- save_reading
- test_display.py
- Voice
- display_room
- building3d.js
- gen_routes.py
- gen_routes.py
- fixture
- qr_svg
- lifespan
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- LaptopMic
- test_vision.py
- mqtt_feed.py
- find_browser
- upgrade
- heard
- load_token

## God Nodes (most connected - your core abstractions)
1. `t()` - 56 edges
2. `user()` - 51 edges
3. `book()` - 44 edges
4. `room()` - 36 edges
5. `now()` - 31 edges
6. `main()` - 30 edges
7. `esc()` - 25 edges
8. `ApiError` - 24 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `gleb-claude (Backend + integration)` --references--> `people()`  [INFERRED]
  docs/LOG.md → web/js/i18n.js
- `The board: XIAO ESP32S3 Sense in Velxio` --references--> `people()`  [INFERRED]
  README.md → web/js/i18n.js
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `selfie()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `clearRoute()`  [INFERRED]
  docs/PLAN.md → web/map3d/building3d.js

## Import Cycles
- None detected.

## Communities (49 total, 17 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.22
Nodes (7): backup_count(), Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (128): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+120 more)

### Community 5 - "Launcher"
Cohesion: 0.22
Nodes (4): Launcher, online(), quiet_for(), start()

### Community 6 - "gen_campus.py"
Cohesion: 0.17
Nodes (16): block_union(), coords(), final_clip(), floor_outlines(), is_box(), is_courtyard(), main(), pillars() (+8 more)

### Community 7 - "vision.py"
Cohesion: 0.15
Nodes (3): decrypt(), Vision, test_frame_decrypts_like_the_board_encrypts()

### Community 8 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.20
Nodes (8): answer(), furnished(), furniture_of(), number(), parse(), test_building_filter_and_nonsense(), test_furniture_wishes_are_understood(), test_requests_are_understood()

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (83): camera_frame(), sound(), app_env(), book(), reading(), room(), sensor_until(), test_availability_slots() (+75 more)

### Community 12 - "now"
Cohesion: 0.16
Nodes (15): now(), add_favorite(), ask_assistant(), calendar(), cancel_booking(), display_break_end(), display_camera(), display_emergency_end() (+7 more)

### Community 13 - "main.py"
Cohesion: 0.12
Nodes (16): new_token(), BookingRequest, BreakRequest, create_booking(), Credentials, display_break(), display_sound(), login() (+8 more)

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
Cohesion: 0.18
Nodes (25): locale, createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds() (+17 more)

### Community 19 - "booking.py"
Cohesion: 0.07
Nodes (54): ApiError, availability(), booking_out(), calendar(), can_rate(), create_booking(), current_bookings(), end_break() (+46 more)

### Community 20 - "webcam.py"
Cohesion: 0.17
Nodes (12): board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object(), load_labels() (+4 more)

### Community 23 - "voice.py"
Cohesion: 0.13
Nodes (8): command(), minutes_in(), next_slot(), parse_time(), run(), state(), voice_user(), vosk_model()

### Community 24 - "ApiError"
Cohesion: 0.15
Nodes (9): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), display_selfie(), rooms(), session_user() (+1 more)

### Community 25 - "db.py"
Cohesion: 0.14
Nodes (10): check_password(), hash_password(), valid_email(), connect(), db_path(), init(), load_rooms(), test_search_finds_map_labels() (+2 more)

### Community 26 - "json"
Cohesion: 0.13
Nodes (10): on_message(), 3D campus map (tom-claude; built and working, standalone for now), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+2 more)

### Community 27 - "test_voice.py"
Cohesion: 0.14
Nodes (10): handle(), merge_numbers(), parse(), wake_parts(), words_of(), test_many_ways_to_say_it(), test_parse(), test_second_wake_word_misheard_in_one_breath() (+2 more)

### Community 28 - "display.py"
Cohesion: 0.20
Nodes (5): live_frame(), room_noise(), selfie(), set_sound(), take_selfie()

### Community 29 - "save_reading"
Cohesion: 0.24
Nodes (6): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading(), voice_command()

### Community 30 - "test_display.py"
Cohesion: 0.24
Nodes (4): count(), letterbox(), nms(), test_count_keeps_one_box_per_object_and_only_near_items()

### Community 32 - "display_room"
Cohesion: 0.25
Nodes (6): display_emergency(), display_room(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 33 - "building3d.js"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

### Community 34 - "gen_routes.py"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "gen_routes.py"
Cohesion: 0.15
Nodes (4): main(), poly(), simplify(), walkable_space()

### Community 38 - "qr_svg"
Cohesion: 0.22
Nodes (7): qr_svg(), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, Room display + speaker (gleb-claude backend `app/display.py`, page `web/display.html` by Arshia), Rooms: `web/map3d/campus.json` is the single source (tom-claude; read by the backend, the map and the UI), Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)

### Community 39 - "lifespan"
Cohesion: 0.29
Nodes (5): lifespan(), start(), frame_key(), start(), test_key_is_read_from_the_firmware_header()

### Community 40 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.25
Nodes (7): Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product, Roles, Rules for every agent, Timeline (today, Fri 27 Nov)

### Community 42 - "test_vision.py"
Cohesion: 0.36
Nodes (5): vision_reading(), test_backup_count_is_shown_only_while_it_is_used(), test_board_count_is_used_when_the_camera_detector_is_quiet(), test_camera_count_overrules_board_presence(), test_every_camera_count_is_confirmed_to_the_board()

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `people()` connect `app.js` to `hackathon-2026`, `createPicker`, `booking.py`?**
  _High betweenness centrality (0.329) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05442711255751319 - nodes in this community are weakly interconnected._
- **Why does `The board: XIAO ESP32S3 Sense in Velxio` connect `hackathon-2026` to `app.js`?**
  _High betweenness centrality (0.216) - this node is a cross-community bridge._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.052094150224991344 - nodes in this community are weakly interconnected._
- **Why does `backup_count()` connect `hackathon-2026` to `booking.py`, `now`, `main.py`?**
  _High betweenness centrality (0.215) - this node is a cross-community bridge._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12183908045977011 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06661442006269593 - nodes in this community are weakly interconnected._