# Graph Report - hackathon-2026  (2026-11-28)

## Corpus Check
- 45 files · ~122,038 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 855 nodes · 2267 edges · 43 communities (31 shown, 12 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 50 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b381940c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- vision.py
- mock-data.js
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
- main.py
- parse
- display.py
- save_reading
- count
- vision.py
- Voice
- display_selfie
- Conn
- os
- display_selfie
- Vision
- LOG: one section per agent
- vosk_model

## God Nodes (most connected - your core abstractions)
1. `t()` - 56 edges
2. `user()` - 51 edges
3. `book()` - 44 edges
4. `room()` - 33 edges
5. `main()` - 30 edges
6. `now()` - 30 edges
7. `ApiError` - 27 edges
8. `esc()` - 25 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `clearRoute()`  [INFERRED]
  docs/PLAN.md → web/map3d/building3d.js
- `claude-3 (Website UI)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `claude-3 (Website UI)` --references--> `validate_times()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `can_rate()`  [INFERRED]
  docs/PLAN.md → app/booking.py

## Import Cycles
- None detected.

## Communities (43 total, 12 thin omitted)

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
Cohesion: 0.24
Nodes (4): lifespan(), frame_key(), start(), test_key_is_read_from_the_firmware_header()

### Community 6 - "mock-data.js"
Cohesion: 0.06
Nodes (30): on_message(), 3D campus map (tom-claude; built and working, standalone for now), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+22 more)

### Community 8 - "assistant.py"
Cohesion: 0.20
Nodes (8): answer(), furnished(), furniture_of(), number(), parse(), test_building_filter_and_nonsense(), test_furniture_wishes_are_understood(), test_requests_are_understood()

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (83): camera_frame(), sound(), app_env(), book(), reading(), room(), sensor_until(), test_availability_slots() (+75 more)

### Community 12 - "now"
Cohesion: 0.16
Nodes (15): now(), add_favorite(), ask_assistant(), calendar(), cancel_booking(), display_break_end(), display_camera(), display_emergency_end() (+7 more)

### Community 13 - "main.py"
Cohesion: 0.11
Nodes (10): BookingRequest, BreakRequest, create_booking(), display_sound(), get_conn(), NoCacheStatic, rate_room(), RatingRequest (+2 more)

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "createView"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "Speech"
Cohesion: 0.19
Nodes (6): online(), resample(), Speech, without_gaps(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

### Community 18 - "createPicker"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "booking.py"
Cohesion: 0.07
Nodes (50): ApiError, availability(), booking_out(), calendar(), can_rate(), create_booking(), current_bookings(), end_break() (+42 more)

### Community 20 - "building3d.js"
Cohesion: 0.13
Nodes (12): board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object(), load_labels() (+4 more)

### Community 23 - "LOG: one section per agent"
Cohesion: 0.14
Nodes (9): command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), state(), voice_user() (+1 more)

### Community 24 - "Request"
Cohesion: 0.17
Nodes (9): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), rooms(), session_user(), validation_error() (+1 more)

### Community 25 - "display.py"
Cohesion: 0.17
Nodes (7): columns(), connect(), db_path(), init(), load_rooms(), upgrade(), test_search_finds_map_labels()

### Community 26 - "main.py"
Cohesion: 0.31
Nodes (7): Credentials, display_break(), login(), logout(), register(), Registration, start_session()

### Community 27 - "parse"
Cohesion: 0.20
Nodes (7): parse(), wake_parts(), test_many_ways_to_say_it(), test_parse(), test_second_wake_word_misheard_in_one_breath(), test_several_commands_in_one_breath(), test_vosk_turn_of_the_sound_means_off()

### Community 28 - "display.py"
Cohesion: 0.05
Nodes (26): find_browser(), heard(), Launcher, live_frame(), load_token(), qr_svg(), quiet_for(), room_noise() (+18 more)

### Community 29 - "save_reading"
Cohesion: 0.24
Nodes (6): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading(), vision_reading()

### Community 30 - "count"
Cohesion: 0.24
Nodes (4): count(), letterbox(), nms(), test_count_keeps_one_box_per_object_and_only_near_items()

### Community 31 - "vision.py"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "Voice"
Cohesion: 0.25
Nodes (6): display_emergency(), display_room(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 33 - "display_selfie"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

### Community 34 - "Conn"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "os"
Cohesion: 0.39
Nodes (3): check_password(), hash_password(), valid_email()

### Community 36 - "display_selfie"
Cohesion: 0.29
Nodes (3): new_token(), take_selfie(), display_selfie()

### Community 40 - "Vision"
Cohesion: 0.29
Nodes (3): decrypt(), Vision, test_frame_decrypts_like_the_board_encrypts()

### Community 41 - "LOG: one section per agent"
Cohesion: 0.29
Nodes (6): arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `3D campus map (tom-claude; built and working, standalone for now)` connect `mock-data.js` to `display_selfie`, `display.py`?**
  _High betweenness centrality (0.358) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05373134328358209 - nodes in this community are weakly interconnected._
- **Why does `clearRoute()` connect `display_selfie` to `mock-data.js`?**
  _High betweenness centrality (0.352) - this node is a cross-community bridge._
- **Should `mock-data.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05874125874125874 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05154295246038365 - nodes in this community are weakly interconnected._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10869565217391304 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07343660355708548 - nodes in this community are weakly interconnected._