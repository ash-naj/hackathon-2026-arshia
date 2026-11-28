# Graph Report - hackathon-2026  (2026-11-28)

## Corpus Check
- 44 files · ~118,672 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .tflite 4, (none) 2, .example 1)

## Summary
- 833 nodes · 2197 edges · 39 communities (29 shown, 10 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 39 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9e03f124`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- vision.py
- mock-data.js
- building3d.js
- building3d.js
- re
- test_api.py
- now
- voice_command
- api.js
- createView
- inference_task.c
- date
- createPicker
- booking.py
- webcam.py
- LOG: one section per agent
- ApiError
- display.py
- main.py
- test_voice.py
- ApiError
- voice.py
- user
- test_display.py
- Voice
- assistant.py
- Room
- NoCacheStatic
- campus_sim.py
- Speech

## God Nodes (most connected - your core abstractions)
1. `t()` - 55 edges
2. `user()` - 49 edges
3. `book()` - 42 edges
4. `room()` - 33 edges
5. `main()` - 29 edges
6. `now()` - 29 edges
7. `ApiError` - 28 edges
8. `esc()` - 23 edges
9. `openRoom()` - 21 edges
10. `createPicker()` - 21 edges

## Surprising Connections (you probably didn't know these)
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `my_rating()`  [INFERRED]
  docs/PLAN.md → app/booking.py
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `likes()`  [INFERRED]
  docs/PLAN.md → app/booking.py
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `clearRoute()`  [INFERRED]
  docs/PLAN.md → web/map3d/building3d.js
- `API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)` --references--> `free_hours()`  [INFERRED]
  docs/PLAN.md → app/booking.py

## Import Cycles
- None detected.

## Communities (39 total, 10 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.05
Nodes (127): agoText(), applyMapRoute(), applyRoute(), ask(), boardCard(), bookingCard(), buildView(), busySlot() (+119 more)

### Community 5 - "vision.py"
Cohesion: 0.10
Nodes (10): count(), decrypt(), frame_key(), letterbox(), nms(), start(), Vision, test_count_keeps_one_box_per_object_and_only_near_items() (+2 more)

### Community 6 - "mock-data.js"
Cohesion: 0.05
Nodes (40): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Lost items, PLAN: Smart Campus Room Booking (Infineon challenge), building V, Product (+32 more)

### Community 7 - "building3d.js"
Cohesion: 0.15
Nodes (4): lifespan(), start(), LaptopMic, start()

### Community 8 - "building3d.js"
Cohesion: 0.19
Nodes (9): createBuilding(), clearRoute(), moveRouteDot(), showRoute(), HIDDEN_BY_DEFAULT, HOVER_COLOR, mountControls(), STATUS_COLOR (+1 more)

### Community 11 - "test_api.py"
Cohesion: 0.11
Nodes (26): reading(), room(), sensor_until(), test_board_disconnect_and_recovery_during_demo(), test_board_left_items(), test_board_room_presence_and_live(), test_booked_vs_present(), test_ghost_booking_released_after_10_min() (+18 more)

### Community 12 - "now"
Cohesion: 0.13
Nodes (25): favorite_ids(), get_room(), likes(), set_favorite(), now(), add_favorite(), ask_assistant(), booking_link() (+17 more)

### Community 13 - "voice_command"
Cohesion: 0.25
Nodes (4): public_url(), in_transaction(), vision_reading(), voice_command()

### Community 14 - "api.js"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "createView"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "inference_task.c"
Cohesion: 0.22
Nodes (3): Launcher, quiet_for(), start()

### Community 18 - "createPicker"
Cohesion: 0.18
Nodes (25): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+17 more)

### Community 19 - "booking.py"
Cohesion: 0.14
Nodes (27): availability(), booking_out(), calendar(), create_booking(), current_bookings(), end_break(), fmt(), ghost_deadline() (+19 more)

### Community 20 - "webcam.py"
Cohesion: 0.10
Nodes (15): heard(), live_frame(), board_speech(), check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items() (+7 more)

### Community 23 - "LOG: one section per agent"
Cohesion: 0.25
Nodes (7): arshia (Room display page), claude-2 (3D model), claude-3 (Website UI), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

### Community 24 - "ApiError"
Cohesion: 0.15
Nodes (7): ApiError, can_rate(), free_hours(), rate_room(), api_error(), validation_error(), API (gleb-claude; implemented in `app/`, tested in `tests/test_api.py`)

### Community 25 - "display.py"
Cohesion: 0.11
Nodes (11): check_password(), hash_password(), new_token(), valid_email(), columns(), connect(), db_path(), init() (+3 more)

### Community 26 - "main.py"
Cohesion: 0.08
Nodes (27): set_sound(), BookingRequest, BreakRequest, Credentials, display_break(), display_break_end(), display_camera(), display_emergency() (+19 more)

### Community 27 - "test_voice.py"
Cohesion: 0.09
Nodes (22): sound(), parse(), app_env(), test_recording_grace_and_release(), time_now(), test_assistant_api_suggests_bookable_rooms(), test_requests_are_understood(), test_camera_count_overrules_board_presence() (+14 more)

### Community 28 - "ApiError"
Cohesion: 0.15
Nodes (8): load_token(), qr_svg(), room_noise(), selfie(), take_selfie(), Room display + speaker (gleb-claude backend `app/display.py`, page `web/display.html` by Arshia), Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia), test_display_link_for_other_devices()

### Community 29 - "voice.py"
Cohesion: 0.10
Nodes (12): command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), speaking_time(), state() (+4 more)

### Community 30 - "user"
Cohesion: 0.13
Nodes (26): book(), test_availability_slots(), test_bad_input_gives_400_with_error(), test_calendar_has_every_room_in_one_call(), test_cancel_only_own(), test_cancelled_hours_are_given_back(), test_concurrent_bookings_never_overbook(), go() (+18 more)

### Community 31 - "test_display.py"
Cohesion: 0.20
Nodes (12): camera_frame(), act(), clean_display(), test_actions_need_the_display_token(), test_break_can_end_early(), test_break_keeps_the_booking_while_the_room_is_empty(), test_emergency_calls_police(), test_selfie_from_the_board_camera() (+4 more)

### Community 32 - "Voice"
Cohesion: 0.18
Nodes (4): Voice, without_gaps(), test_audio_chunks_become_one_utterance(), test_velxio_gaps_are_cut_out()

### Community 33 - "assistant.py"
Cohesion: 0.21
Nodes (7): answer(), number(), parse(), slot_start(), validate_times(), suggest(), test_building_filter_and_nonsense()

### Community 37 - "campus_sim.py"
Cohesion: 0.27
Nodes (5): add_booking(), target(), tick(), user_id(), get_conn()

### Community 38 - "Speech"
Cohesion: 0.22
Nodes (4): online(), resample(), Speech, test_speech_is_cut_out_like_on_the_board()

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `3D campus map (tom-claude; built and working, standalone for now)` connect `mock-data.js` to `building3d.js`?**
  _High betweenness centrality (0.359) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05422647527910686 - nodes in this community are weakly interconnected._
- **Why does `clearRoute()` connect `building3d.js` to `mock-data.js`?**
  _High betweenness centrality (0.353) - this node is a cross-community bridge._
- **Should `vision.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10461538461538461 - nodes in this community are weakly interconnected._
- **Should `mock-data.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05009009009009009 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11428571428571428 - nodes in this community are weakly interconnected._
- **Should `now` be split into smaller, more focused modules?**
  _Cohesion score 0.13174603174603175 - nodes in this community are weakly interconnected._