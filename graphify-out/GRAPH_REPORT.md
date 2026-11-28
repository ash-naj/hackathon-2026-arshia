# Graph Report - hackathon-2026  (2026-11-28)

## Corpus Check
- 45 files · ~120,306 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 842 nodes · 2246 edges · 39 communities (28 shown, 11 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 42 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `12f3d721`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- mqtt_feed.py
- mock-data.js
- display_room
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- re
- test_api.py
- now
- math
- api.js
- createView
- display.py
- numpy
- createPicker
- booking.py
- building3d.js
- LOG: one section per agent
- Request
- display.py
- main.py
- gen_routes.py
- save_reading
- voice.py
- suggest
- vision.py
- Voice
- display_selfie
- Conn
- NoCacheStatic
- Room
- Speech

## God Nodes (most connected - your core abstractions)
1. `t()` - 56 edges
2. `user()` - 49 edges
3. `book()` - 42 edges
4. `room()` - 33 edges
5. `main()` - 30 edges
6. `now()` - 30 edges
7. `ApiError` - 29 edges
8. `esc()` - 25 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `clearRoute()`  [INFERRED]
  docs/PLAN.md → web/map3d/building3d.js
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `pillars()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/gen_campus.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `room_doors()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/fetch_plan.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `qr_svg()`  [INFERRED]
  docs/PLAN.md → app/display.py

## Import Cycles
- None detected.

## Communities (39 total, 11 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (129): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+121 more)

### Community 6 - "mock-data.js"
Cohesion: 0.17
Nodes (16): block_union(), coords(), final_clip(), floor_outlines(), is_box(), is_courtyard(), main(), pillars() (+8 more)

### Community 7 - "display_room"
Cohesion: 0.18
Nodes (8): display_break_end(), display_camera(), display_emergency(), display_emergency_end(), display_room(), display_state(), emergency_out(), open_emergency()

### Community 8 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.17
Nodes (11): Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product, Roles (+3 more)

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (84): camera_frame(), sound(), app_env(), book(), reading(), room(), sensor_until(), test_availability_slots() (+76 more)

### Community 12 - "now"
Cohesion: 0.21
Nodes (12): now(), add_favorite(), ask_assistant(), calendar(), create_booking(), display_booking_qr(), me(), my_bookings() (+4 more)

### Community 13 - "math"
Cohesion: 0.14
Nodes (9): 3D campus map (tom-claude; built and working, standalone for now), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights(), outside_doors() (+1 more)

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "createView"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "display.py"
Cohesion: 0.06
Nodes (18): new_token(), find_browser(), heard(), Launcher, live_frame(), load_token(), online(), qr_svg() (+10 more)

### Community 17 - "numpy"
Cohesion: 0.17
Nodes (12): board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object(), load_labels() (+4 more)

### Community 18 - "createPicker"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "booking.py"
Cohesion: 0.06
Nodes (57): answer(), number(), parse(), ApiError, availability(), booking_out(), calendar(), can_rate() (+49 more)

### Community 20 - "building3d.js"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

### Community 23 - "LOG: one section per agent"
Cohesion: 0.29
Nodes (6): arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

### Community 24 - "Request"
Cohesion: 0.36
Nodes (4): api_error(), current_user(), session_user(), validation_error()

### Community 25 - "display.py"
Cohesion: 0.13
Nodes (10): check_password(), hash_password(), valid_email(), columns(), connect(), db_path(), init(), load_rooms() (+2 more)

### Community 26 - "main.py"
Cohesion: 0.12
Nodes (9): set_sound(), BookingRequest, BreakRequest, display_break(), display_sound(), EmergencyRequest, get_conn(), RatingRequest (+1 more)

### Community 27 - "gen_routes.py"
Cohesion: 0.19
Nodes (4): main(), poly(), simplify(), walkable_space()

### Community 28 - "save_reading"
Cohesion: 0.24
Nodes (6): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading(), vision_reading()

### Community 29 - "voice.py"
Cohesion: 0.10
Nodes (14): command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse(), parse_time(), speaking_time() (+6 more)

### Community 31 - "vision.py"
Cohesion: 0.11
Nodes (8): lifespan(), decrypt(), frame_key(), letterbox(), start(), Vision, test_frame_decrypts_like_the_board_encrypts(), test_key_is_read_from_the_firmware_header()

### Community 32 - "Voice"
Cohesion: 0.18
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 33 - "display_selfie"
Cohesion: 0.22
Nodes (5): public_url(), booking_link(), display_selfie(), SelfieRequest, voice_command()

### Community 34 - "Conn"
Cohesion: 0.43
Nodes (6): Credentials, login(), logout(), register(), Registration, start_session()

### Community 38 - "Speech"
Cohesion: 0.13
Nodes (8): count(), nms(), resample(), Speech, without_gaps(), test_count_keeps_one_box_per_object_and_only_near_items(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `3D campus map (tom-claude; built and working, standalone for now)` connect `math` to `PLAN: Smart Campus Room Booking (Infineon challenge), building V`, `building3d.js`, `mock-data.js`?**
  _High betweenness centrality (0.362) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05373134328358209 - nodes in this community are weakly interconnected._
- **Why does `clearRoute()` connect `building3d.js` to `math`?**
  _High betweenness centrality (0.357) - this node is a cross-community bridge._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05004170141784821 - nodes in this community are weakly interconnected._
- **Should `math` be split into smaller, more focused modules?**
  _Cohesion score 0.1422924901185771 - nodes in this community are weakly interconnected._
- **Should `display.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05990338164251208 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06293393057110862 - nodes in this community are weakly interconnected._