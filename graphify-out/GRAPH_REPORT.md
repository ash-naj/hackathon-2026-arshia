# Graph Report - hackathon-2026  (2026-11-28)

## Corpus Check
- 45 files · ~122,403 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 857 nodes · 2273 edges · 41 communities (30 shown, 11 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 41 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `457e8a42`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- json
- gen_campus.py
- display_room
- assistant.py
- re
- test_api.py
- now
- main.py
- api.js
- createView
- Speech
- numpy
- createPicker
- booking.py
- building3d.js
- LOG: one section per agent
- Request
- display.py
- gen_routes.py
- parse
- display.py
- lifespan
- count
- vision.py
- Conn
- building3d.js
- Conn
- os
- NoCacheStatic
- Vision
- LOG: one section per agent
- vosk_model

## God Nodes (most connected - your core abstractions)
1. `t()` - 56 edges
2. `user()` - 51 edges
3. `book()` - 44 edges
4. `room()` - 34 edges
5. `main()` - 30 edges
6. `now()` - 30 edges
7. `esc()` - 25 edges
8. `ApiError` - 24 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `room_doors()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/fetch_plan.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `pillars()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/gen_campus.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `qr_svg()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `selfie()`  [INFERRED]
  docs/PLAN.md → app/display.py

## Import Cycles
- None detected.

## Communities (41 total, 11 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (129): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+121 more)

### Community 5 - "json"
Cohesion: 0.14
Nodes (9): on_message(), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights(), outside_doors() (+1 more)

### Community 6 - "gen_campus.py"
Cohesion: 0.17
Nodes (16): block_union(), coords(), final_clip(), floor_outlines(), is_box(), is_courtyard(), main(), pillars() (+8 more)

### Community 8 - "assistant.py"
Cohesion: 0.20
Nodes (8): answer(), furnished(), furniture_of(), number(), parse(), test_building_filter_and_nonsense(), test_furniture_wishes_are_understood(), test_requests_are_understood()

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (84): camera_frame(), sound(), app_env(), book(), reading(), room(), sensor_until(), test_availability_slots() (+76 more)

### Community 12 - "now"
Cohesion: 0.18
Nodes (11): now(), add_favorite(), ask_assistant(), calendar(), get_conn(), get_selfie(), me(), my_bookings() (+3 more)

### Community 13 - "main.py"
Cohesion: 0.13
Nodes (14): new_token(), BookingRequest, create_booking(), Credentials, EmergencyRequest, login(), logout(), rate_room() (+6 more)

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "createView"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "Speech"
Cohesion: 0.17
Nodes (7): microphone(), resample(), Speech, without_gaps(), test_constant_chatter_becomes_background(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

### Community 18 - "createPicker"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "booking.py"
Cohesion: 0.07
Nodes (50): ApiError, availability(), booking_out(), calendar(), can_rate(), create_booking(), current_bookings(), end_break() (+42 more)

### Community 20 - "building3d.js"
Cohesion: 0.17
Nodes (12): board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object(), load_labels() (+4 more)

### Community 23 - "LOG: one section per agent"
Cohesion: 0.17
Nodes (6): command(), minutes_in(), next_slot(), parse_time(), state(), voice_user()

### Community 24 - "Request"
Cohesion: 0.14
Nodes (10): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), display_selfie(), display_state(), rooms() (+2 more)

### Community 25 - "display.py"
Cohesion: 0.18
Nodes (7): columns(), connect(), db_path(), init(), load_rooms(), upgrade(), test_search_finds_map_labels()

### Community 26 - "gen_routes.py"
Cohesion: 0.19
Nodes (4): main(), poly(), simplify(), walkable_space()

### Community 27 - "parse"
Cohesion: 0.14
Nodes (10): handle(), merge_numbers(), parse(), wake_parts(), words_of(), test_many_ways_to_say_it(), test_parse(), test_second_wake_word_misheard_in_one_breath() (+2 more)

### Community 28 - "display.py"
Cohesion: 0.07
Nodes (17): find_browser(), heard(), Launcher, live_frame(), load_token(), online(), qr_svg(), quiet_for() (+9 more)

### Community 29 - "lifespan"
Cohesion: 0.15
Nodes (11): in_transaction(), lifespan(), mqtt_reading(), post_reading(), Reading, save_reading(), vision_reading(), voice_command() (+3 more)

### Community 30 - "count"
Cohesion: 0.16
Nodes (4): count(), letterbox(), nms(), test_count_keeps_one_box_per_object_and_only_near_items()

### Community 31 - "vision.py"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "Conn"
Cohesion: 0.16
Nodes (12): BreakRequest, cancel_booking(), display_break(), display_break_end(), display_camera(), display_emergency(), display_emergency_end(), display_room() (+4 more)

### Community 33 - "building3d.js"
Cohesion: 0.09
Nodes (21): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product (+13 more)

### Community 34 - "Conn"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "os"
Cohesion: 0.39
Nodes (3): check_password(), hash_password(), valid_email()

### Community 40 - "Vision"
Cohesion: 0.29
Nodes (3): decrypt(), Vision, test_frame_decrypts_like_the_board_encrypts()

### Community 41 - "LOG: one section per agent"
Cohesion: 0.29
Nodes (6): arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `3D campus map (tom-claude; built and working, standalone for now)` connect `building3d.js` to `json`, `gen_campus.py`?**
  _High betweenness centrality (0.359) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05373134328358209 - nodes in this community are weakly interconnected._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.1422924901185771 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05094185094185094 - nodes in this community are weakly interconnected._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13105413105413105 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07464002350866882 - nodes in this community are weakly interconnected._
- **Should `Request` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._