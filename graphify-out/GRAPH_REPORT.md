# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 52 files · ~137,664 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .tflite 4, (none) 2, .woff2 2)

## Summary
- 970 nodes · 2562 edges · 59 communities (43 shown, 16 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `44e0358f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- room_detail
- lifespan
- gen_campus.py
- mqtt_feed.py
- booking.py
- tunnel.py
- test_api.py
- main.py
- fixture
- plan2d.js
- Launcher
- ApiError
- api.js
- datetime
- display_state
- count
- Request
- db.py
- vision.py
- test_voice.py
- display.py
- display_selfie
- room_light.py
- datetime
- demo_data.py
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- test_vision.py
- t
- ApiError
- vosk_model
- room_problem
- toast
- main
- assistant.py
- now
- openRoom
- room_info.py
- renderForm
- connect
- wireSheet
- mapIsFull
- Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36)
- suggest
- ghost_deadline
- save_reading

## God Nodes (most connected - your core abstractions)
1. `user()` - 65 edges
2. `t()` - 60 edges
3. `book()` - 51 edges
4. `room()` - 45 edges
5. `now()` - 32 edges
6. `main()` - 31 edges
7. `esc()` - 27 edges
8. `ApiError` - 26 edges
9. `reading()` - 23 edges
10. `room_state()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `claude-3 (Website UI)` --references--> `aboutRoom()`  [INFERRED]
  docs/LOG.md → web/js/app.js
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `arshia (Room display page)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `claude-3 (Website UI)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `The board: XIAO ESP32S3 Sense in Velxio` --references--> `backup_count()`  [INFERRED]
  README.md → app/main.py

## Import Cycles
- None detected.

## Communities (59 total, 16 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.33
Nodes (5): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.11
Nodes (29): agoText(), bookingCard(), checkAlerts(), coarse, dateKey(), downloadIcs(), hoursText(), loadNotes() (+21 more)

### Community 4 - "room_detail"
Cohesion: 0.15
Nodes (10): can_rate(), favorite_ids(), free_hours(), get_room(), likes(), my_rating(), set_favorite(), room_detail() (+2 more)

### Community 5 - "lifespan"
Cohesion: 0.50
Nodes (4): lifespan(), frame_key(), start(), test_key_is_read_from_the_firmware_header()

### Community 6 - "gen_campus.py"
Cohesion: 0.06
Nodes (31): test_every_bookable_room_has_a_step_free_route(), test_step_free_routes_change_floors_only_in_lifts(), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+23 more)

### Community 8 - "booking.py"
Cohesion: 0.16
Nodes (11): listed_rooms(), loudest(), noise_class(), _norm(), room_state(), search(), search_rank(), simulated() (+3 more)

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (84): camera_frame(), test_board_room_temperature(), test_generated_descriptions_are_rebuilt(), test_quiet_suggestions_for_later_ignore_the_noise_now(), test_simulated_temperature_is_plausible(), app_env(), book(), reading() (+76 more)

### Community 13 - "main.py"
Cohesion: 0.13
Nodes (15): BookingRequest, BreakRequest, create_booking(), Credentials, display_break(), display_sound(), login(), logout() (+7 more)

### Community 14 - "fixture"
Cohesion: 0.17
Nodes (23): ApiError, ask(), availability(), book(), calendar(), cancel(), favorites(), like() (+15 more)

### Community 15 - "plan2d.js"
Cohesion: 0.36
Nodes (7): createPlan(), render(), roomSvg(), schedule(), esc(), OUTER, YARD

### Community 16 - "Launcher"
Cohesion: 0.17
Nodes (7): microphone(), resample(), Speech, without_gaps(), test_constant_chatter_becomes_background(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

### Community 17 - "ApiError"
Cohesion: 0.23
Nodes (5): ApiError, add_booking(), target(), tick(), user_id()

### Community 18 - "api.js"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "datetime"
Cohesion: 0.18
Nodes (14): availability(), booking_out(), calendar(), create_booking(), current_bookings(), end_break(), fmt(), overlapping() (+6 more)

### Community 20 - "display_state"
Cohesion: 0.25
Nodes (6): display_emergency(), display_room(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 23 - "count"
Cohesion: 0.11
Nodes (11): board_speech(), command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), state() (+3 more)

### Community 24 - "Request"
Cohesion: 0.29
Nodes (5): api_error(), current_user(), rooms(), session_user(), validation_error()

### Community 25 - "db.py"
Cohesion: 0.19
Nodes (6): check_password(), hash_password(), valid_email(), init(), load_campus(), load_rooms()

### Community 26 - "vision.py"
Cohesion: 0.11
Nodes (7): count(), decrypt(), letterbox(), nms(), Vision, test_count_keeps_one_box_per_object_and_only_near_items(), test_frame_decrypts_like_the_board_encrypts()

### Community 27 - "test_voice.py"
Cohesion: 0.13
Nodes (20): room_noise(), sound(), parse(), clean(), say(), shown(), test_board_reading_is_the_trigger(), test_book_by_voice() (+12 more)

### Community 28 - "display.py"
Cohesion: 0.06
Nodes (28): new_token(), find_browser(), heard(), Launcher, live_frame(), load_token(), online(), qr_svg() (+20 more)

### Community 29 - "display_selfie"
Cohesion: 0.25
Nodes (4): public_url(), booking_link(), display_selfie(), voice_command()

### Community 30 - "room_light.py"
Cohesion: 0.22
Nodes (3): start(), run(), test_publisher_sends_changes_and_heartbeats()

### Community 31 - "datetime"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "demo_data.py"
Cohesion: 0.45
Nodes (6): clear(), daytime(), fill(), insert_booking(), main(), track()

### Community 33 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.07
Nodes (28): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board recording: the scenario to film (≈1 min), Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Jury rubric, where we stand, pitch notes, Lost items (+20 more)

### Community 34 - "test_vision.py"
Cohesion: 0.21
Nodes (8): vision_reading(), Room, test_backup_count_is_shown_only_while_it_is_used(), test_board_count_is_used_when_the_camera_detector_is_quiet(), test_camera_count_overrules_board_presence(), test_every_camera_count_is_confirmed_to_the_board(), test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "t"
Cohesion: 0.16
Nodes (32): aboutRoom(), ask(), boardCard(), celsius(), esc(), favButton(), favoritesHtml(), favRooms() (+24 more)

### Community 38 - "room_problem"
Cohesion: 0.20
Nodes (7): room_problem(), arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

### Community 39 - "toast"
Cohesion: 0.27
Nodes (19): cancelBooking(), dayLabel(), handleAuth(), hm(), loadSheetData(), notify(), openDrawer(), openNotes() (+11 more)

### Community 40 - "main"
Cohesion: 0.15
Nodes (15): main(), wireCursorGlow(), wireHelp(), wireTopbarScroll(), AAU_LINKS, renderFooter(), TEAM, applyStatic() (+7 more)

### Community 41 - "assistant.py"
Cohesion: 0.20
Nodes (10): answer(), furnished(), furniture_list(), furniture_of(), number(), parse(), slot_start(), validate_times() (+2 more)

### Community 42 - "now"
Cohesion: 0.13
Nodes (18): now(), add_favorite(), ask_assistant(), backup_count(), calendar(), cancel_booking(), display_booking_qr(), display_break_end() (+10 more)

### Community 44 - "openRoom"
Cohesion: 0.23
Nodes (16): applyMapRoute(), applyRoute(), buildView(), closeDrawer(), closeSheet(), closeSuggestions(), createView(), hideRoomInfo() (+8 more)

### Community 45 - "room_info.py"
Cohesion: 0.20
Nodes (7): about(), generate(), good_for(), seed(), tag(), test_descriptions_say_only_facts(), test_descriptions_are_fixed_and_fit_the_room_type()

### Community 46 - "renderForm"
Cohesion: 0.29
Nodes (13): busySlot(), canBook(), dayLeft(), fixSelection(), maxHours(), onSlot(), purposeBlocked(), renderForm() (+5 more)

### Community 47 - "connect"
Cohesion: 0.18
Nodes (5): columns(), connect(), db_path(), upgrade(), test_search_finds_map_labels()

### Community 49 - "wireSheet"
Cohesion: 0.29
Nodes (10): a11y(), apply(), prefs, setA11y(), copyRoomLink(), setStepFree(), showWay(), syncA11y() (+2 more)

### Community 50 - "mapIsFull"
Cohesion: 0.57
Nodes (8): mapCard(), mapIsFull(), setMapFull(), syncMapFull(), syncMapTouch(), twoFingers(), wireMapFull(), wireMapTouch()

### Community 51 - "Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36)"
Cohesion: 0.33
Nodes (5): Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36), Still to do, Verdict, Website log, What happened, step by step

### Community 55 - "ghost_deadline"
Cohesion: 0.25
Nodes (3): ghost_deadline(), release_ghosts(), get_conn()

### Community 56 - "save_reading"
Cohesion: 0.32
Nodes (5): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `claude-3 (Website UI)` connect `assistant.py` to `t`, `room_problem`?**
  _High betweenness centrality (0.318) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.10887096774193548 - nodes in this community are weakly interconnected._
- **Why does `aboutRoom()` connect `t` to `assistant.py`, `app.js`?**
  _High betweenness centrality (0.310) - this node is a cross-community bridge._
- **Should `room_detail` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._
- **Why does `validate_times()` connect `assistant.py` to `demo_data.py`, `booking.py`, `ApiError`, `datetime`, `suggest`?**
  _High betweenness centrality (0.148) - this node is a cross-community bridge._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06105834464043419 - nodes in this community are weakly interconnected._
- **Should `tunnel.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13725490196078433 - nodes in this community are weakly interconnected._