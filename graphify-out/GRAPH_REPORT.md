# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 45 files · ~122,850 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 862 nodes · 2292 edges · 43 communities (32 shown, 11 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 42 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5d63ca4c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- json
- gen_campus.py
- display_room
- Launcher
- re
- test_api.py
- Conn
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
- test_voice.py
- display.py
- voice_command
- count
- vision.py
- display_room
- building3d.js
- Conn
- post
- NoCacheStatic
- heard
- test_vision.py
- test_display.py
- LOG: one section per agent
- now

## God Nodes (most connected - your core abstractions)
1. `t()` - 58 edges
2. `user()` - 51 edges
3. `book()` - 44 edges
4. `room()` - 34 edges
5. `now()` - 30 edges
6. `main()` - 30 edges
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
- `claude-3 (Website UI)` --references--> `furniture_of()`  [INFERRED]
  docs/LOG.md → app/assistant.py
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `can_rate()`  [INFERRED]
  docs/PLAN.md → app/booking.py

## Import Cycles
- None detected.

## Communities (43 total, 11 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (132): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+124 more)

### Community 5 - "json"
Cohesion: 0.26
Nodes (6): fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights()

### Community 6 - "gen_campus.py"
Cohesion: 0.14
Nodes (18): block_union(), coords(), final_clip(), floor_outlines(), is_box(), is_courtyard(), main(), outside_doors() (+10 more)

### Community 8 - "Launcher"
Cohesion: 0.17
Nodes (5): find_browser(), Launcher, online(), quiet_for(), start()

### Community 11 - "test_api.py"
Cohesion: 0.09
Nodes (47): book(), reading(), room(), test_availability_slots(), test_bad_input_gives_400_with_error(), test_board_disconnect_and_recovery_during_demo(), test_board_left_items(), test_board_room_presence_and_live() (+39 more)

### Community 12 - "Conn"
Cohesion: 0.18
Nodes (10): add_favorite(), BreakRequest, cancel_booking(), display_break(), display_break_end(), display_camera(), display_emergency_end(), display_room() (+2 more)

### Community 13 - "main.py"
Cohesion: 0.13
Nodes (11): BookingRequest, create_booking(), me(), mqtt_reading(), post_reading(), rate_room(), RatingRequest, Reading (+3 more)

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
Cohesion: 0.06
Nodes (60): answer(), furnished(), furniture_list(), furniture_of(), number(), parse(), ApiError, availability() (+52 more)

### Community 20 - "building3d.js"
Cohesion: 0.15
Nodes (13): live_frame(), board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object() (+5 more)

### Community 23 - "LOG: one section per agent"
Cohesion: 0.09
Nodes (12): on_message(), command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), state() (+4 more)

### Community 24 - "Request"
Cohesion: 0.15
Nodes (9): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), display_selfie(), rooms(), session_user() (+1 more)

### Community 25 - "display.py"
Cohesion: 0.13
Nodes (10): check_password(), hash_password(), valid_email(), columns(), connect(), db_path(), init(), load_rooms() (+2 more)

### Community 26 - "gen_routes.py"
Cohesion: 0.16
Nodes (4): main(), poly(), simplify(), walkable_space()

### Community 27 - "test_voice.py"
Cohesion: 0.14
Nodes (20): sound(), parse(), clean(), say(), shown(), test_board_reading_is_the_trigger(), test_book_by_voice(), test_clear_answers_for_the_shared_voice_account() (+12 more)

### Community 28 - "display.py"
Cohesion: 0.15
Nodes (8): load_token(), qr_svg(), room_noise(), selfie(), set_sound(), Room display + speaker (gleb-claude backend `app/display.py`, page `web/display.html` by Arshia), Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia), test_display_link_for_other_devices()

### Community 29 - "voice_command"
Cohesion: 0.33
Nodes (3): in_transaction(), vision_reading(), voice_command()

### Community 30 - "count"
Cohesion: 0.10
Nodes (11): lifespan(), count(), decrypt(), frame_key(), letterbox(), nms(), start(), Vision (+3 more)

### Community 31 - "vision.py"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "display_room"
Cohesion: 0.28
Nodes (5): display_emergency(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 33 - "building3d.js"
Cohesion: 0.09
Nodes (21): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product (+13 more)

### Community 34 - "Conn"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "post"
Cohesion: 0.24
Nodes (8): new_token(), take_selfie(), Credentials, login(), logout(), register(), Registration, start_session()

### Community 39 - "test_vision.py"
Cohesion: 0.16
Nodes (11): app_env(), time_now(), test_assistant_api_suggests_bookable_rooms(), test_assistant_picks_a_free_room_with_the_furniture(), favorites(), test_favorite_flags_on_room_endpoints(), test_favorites_are_per_account_and_kept_after_logout(), test_favorites_dont_change_booking() (+3 more)

### Community 40 - "test_display.py"
Cohesion: 0.19
Nodes (12): camera_frame(), sensor_until(), act(), clean_display(), test_actions_need_the_display_token(), test_break_can_end_early(), test_break_keeps_the_booking_while_the_room_is_empty(), test_emergency_calls_police() (+4 more)

### Community 41 - "LOG: one section per agent"
Cohesion: 0.29
Nodes (6): arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

### Community 42 - "now"
Cohesion: 0.27
Nodes (8): now(), ask_assistant(), calendar(), get_selfie(), my_bookings(), my_favorites(), room_availability(), search()

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `3D campus map (tom-claude; built and working, standalone for now)` connect `building3d.js` to `json`, `gen_campus.py`?**
  _High betweenness centrality (0.361) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05247011530730985 - nodes in this community are weakly interconnected._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14022988505747128 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09461152882205513 - nodes in this community are weakly interconnected._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13043478260869565 - nodes in this community are weakly interconnected._
- **Should `booking.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0566880217433508 - nodes in this community are weakly interconnected._
- **Should `building3d.js` be split into smaller, more focused modules?**
  _Cohesion score 0.1477832512315271 - nodes in this community are weakly interconnected._