# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 52 files · ~137,564 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .tflite 4, (none) 2, .woff2 2)

## Summary
- 969 nodes · 2561 edges · 55 communities (39 shown, 16 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5ca3cc7a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- calendar
- lifespan
- gen_campus.py
- mqtt_feed.py
- main
- tunnel.py
- test_api.py
- main.py
- fixture
- plan2d.js
- Launcher
- ApiError
- api.js
- webcam.py
- numpy
- count
- Request
- db.py
- vision.py
- test_voice.py
- display.py
- voice_command
- room_light.py
- datetime
- time
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- test_display.py
- t
- ApiError
- vosk_model
- heard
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
- `The board: XIAO ESP32S3 Sense in Velxio` --references--> `backup_count()`  [INFERRED]
  README.md → app/main.py
- `arshia (Room display page)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `claude-3 (Website UI)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `claude-3 (Website UI)` --references--> `validate_times()`  [INFERRED]
  docs/LOG.md → app/booking.py
- `claude-3 (Website UI)` --references--> `aboutRoom()`  [INFERRED]
  docs/LOG.md → web/js/app.js

## Import Cycles
- None detected.

## Communities (55 total, 16 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.11
Nodes (29): agoText(), bookingCard(), checkAlerts(), coarse, dateKey(), downloadIcs(), hoursText(), loadNotes() (+21 more)

### Community 5 - "lifespan"
Cohesion: 0.50
Nodes (4): lifespan(), frame_key(), start(), test_key_is_read_from_the_firmware_header()

### Community 6 - "gen_campus.py"
Cohesion: 0.06
Nodes (31): test_every_bookable_room_has_a_step_free_route(), test_step_free_routes_change_floors_only_in_lifts(), fetch(), main(), frame(), outside_doors(), room_doors(), stair_flights() (+23 more)

### Community 8 - "main"
Cohesion: 0.18
Nodes (4): find_browser(), Launcher, quiet_for(), start()

### Community 11 - "test_api.py"
Cohesion: 0.05
Nodes (87): camera_frame(), vision_reading(), test_board_room_temperature(), test_generated_descriptions_are_rebuilt(), test_quiet_suggestions_for_later_ignore_the_noise_now(), test_simulated_temperature_is_plausible(), app_env(), book() (+79 more)

### Community 13 - "main.py"
Cohesion: 0.08
Nodes (30): set_sound(), BookingRequest, BreakRequest, create_booking(), Credentials, display_break(), display_break_end(), display_camera() (+22 more)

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
Cohesion: 0.14
Nodes (10): ApiError, slot_start(), validate_times(), add_booking(), target(), tick(), user_id(), get_conn() (+2 more)

### Community 18 - "api.js"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "webcam.py"
Cohesion: 0.10
Nodes (31): availability(), booking_out(), can_rate(), create_booking(), current_bookings(), end_break(), favorite_ids(), fmt() (+23 more)

### Community 20 - "numpy"
Cohesion: 0.30
Nodes (7): detect_left_items(), is_valid_new_object(), load_labels(), main(), prep_baseline_data(), resolve_output_indices(), run_detector()

### Community 23 - "count"
Cohesion: 0.12
Nodes (10): command(), handle(), merge_numbers(), minutes_in(), next_slot(), parse_time(), state(), voice_user() (+2 more)

### Community 24 - "Request"
Cohesion: 0.13
Nodes (12): listed_rooms(), _norm(), search(), search_rank(), api_error(), booking_link(), current_user(), display_booking_qr() (+4 more)

### Community 25 - "db.py"
Cohesion: 0.19
Nodes (6): check_password(), hash_password(), valid_email(), init(), load_campus(), load_rooms()

### Community 26 - "vision.py"
Cohesion: 0.11
Nodes (7): count(), decrypt(), letterbox(), nms(), Vision, test_count_keeps_one_box_per_object_and_only_near_items(), test_frame_decrypts_like_the_board_encrypts()

### Community 27 - "test_voice.py"
Cohesion: 0.15
Nodes (19): sound(), parse(), clean(), say(), shown(), test_board_reading_is_the_trigger(), test_book_by_voice(), test_clear_answers_for_the_shared_voice_account() (+11 more)

### Community 28 - "display.py"
Cohesion: 0.14
Nodes (9): new_token(), load_token(), qr_svg(), room_noise(), selfie(), take_selfie(), Room display + speaker (gleb-claude backend `app/display.py`, page `web/display.html` by Arshia), Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia) (+1 more)

### Community 29 - "voice_command"
Cohesion: 0.33
Nodes (3): public_url(), in_transaction(), voice_command()

### Community 30 - "room_light.py"
Cohesion: 0.19
Nodes (4): light(), start(), run(), test_publisher_sends_changes_and_heartbeats()

### Community 31 - "datetime"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "time"
Cohesion: 0.18
Nodes (7): live_frame(), online(), board_speech(), check_left_item(), main(), prep_96(), run_person_detect()

### Community 33 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.07
Nodes (28): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board recording: the scenario to film (≈1 min), Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Jury rubric, where we stand, pitch notes, Lost items (+20 more)

### Community 34 - "test_display.py"
Cohesion: 0.47
Nodes (3): Room, test_flickering_item_still_counts(), test_smoothing_does_not_flicker()

### Community 35 - "t"
Cohesion: 0.16
Nodes (32): aboutRoom(), ask(), boardCard(), celsius(), esc(), favButton(), favoritesHtml(), favRooms() (+24 more)

### Community 39 - "toast"
Cohesion: 0.27
Nodes (19): cancelBooking(), dayLabel(), handleAuth(), hm(), loadSheetData(), notify(), openDrawer(), openNotes() (+11 more)

### Community 40 - "main"
Cohesion: 0.15
Nodes (15): main(), wireCursorGlow(), wireHelp(), wireTopbarScroll(), AAU_LINKS, renderFooter(), TEAM, applyStatic() (+7 more)

### Community 41 - "assistant.py"
Cohesion: 0.08
Nodes (23): answer(), furnished(), furniture_list(), furniture_of(), number(), parse(), to_local(), arshia (Room display page) (+15 more)

### Community 42 - "now"
Cohesion: 0.17
Nodes (11): now(), add_favorite(), ask_assistant(), backup_count(), calendar(), cancel_booking(), me(), my_bookings() (+3 more)

### Community 44 - "openRoom"
Cohesion: 0.23
Nodes (16): applyMapRoute(), applyRoute(), buildView(), closeDrawer(), closeSheet(), closeSuggestions(), createView(), hideRoomInfo() (+8 more)

### Community 45 - "room_info.py"
Cohesion: 0.18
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

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `claude-3 (Website UI)` connect `assistant.py` to `ApiError`, `webcam.py`, `t`?**
  _High betweenness centrality (0.319) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.10887096774193548 - nodes in this community are weakly interconnected._
- **Why does `aboutRoom()` connect `t` to `assistant.py`, `app.js`?**
  _High betweenness centrality (0.311) - this node is a cross-community bridge._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.057971014492753624 - nodes in this community are weakly interconnected._
- **Why does `validate_times()` connect `ApiError` to `assistant.py`, `webcam.py`?**
  _High betweenness centrality (0.148) - this node is a cross-community bridge._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051574212893553226 - nodes in this community are weakly interconnected._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08181818181818182 - nodes in this community are weakly interconnected._