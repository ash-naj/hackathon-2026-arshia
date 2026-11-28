# Graph Report - hackathon-2026  (2026-11-29)

## Corpus Check
- 52 files · ~136,149 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .tflite 4, (none) 2, .woff2 2)

## Summary
- 928 nodes · 2505 edges · 46 communities (39 shown, 7 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9cca6a67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- hackathon-2026
- AGENTS.md
- app.js
- user
- t
- gen_campus.py
- test_room_light.py
- main
- tunnel.py
- test_api.py
- now
- main.py
- fixture
- plan2d.js
- Launcher
- suggest
- api.js
- webcam.py
- numpy
- count
- Request
- db.py
- openRoom
- test_voice.py
- display.py
- save_reading
- vision.py
- datetime
- display_room
- PLAN: Smart Campus Room Booking (Infineon challenge), building V
- test_display.py
- test_favorites.py
- ApiError
- i18n.js
- ApiError
- LOG: one section per agent
- wireSheet
- display_state
- mapIsFull
- Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36)
- wireNotes
- parse

## God Nodes (most connected - your core abstractions)
1. `user()` - 65 edges
2. `t()` - 57 edges
3. `book()` - 51 edges
4. `room()` - 43 edges
5. `main()` - 33 edges
6. `now()` - 31 edges
7. `ApiError` - 30 edges
8. `esc()` - 26 edges
9. `reading()` - 23 edges
10. `room_state()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `claude-3 (Website UI)` --references--> `aboutRoom()`  [INFERRED]
  docs/LOG.md → web/js/app.js
- `Voice commands ("Okay Gleb, ...", gleb-claude: `app/voice.py`, board sketch; display part: Arshia)` --references--> `sound()`  [INFERRED]
  docs/PLAN.md → app/display.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `room_doors()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/fetch_plan.py
- `3D campus map (tom-claude; built and working, standalone for now)` --references--> `pillars()`  [INFERRED]
  docs/PLAN.md → tools/campus3d/gen_campus.py
- `claude-3 (Website UI)` --references--> `room_problem()`  [INFERRED]
  docs/LOG.md → app/booking.py

## Import Cycles
- None detected.

## Communities (46 total, 7 thin omitted)

### Community 1 - "hackathon-2026"
Cohesion: 0.29
Nodes (6): Board limits (the brief for choosing models), Graphify (code knowledge graph, saves AI tokens), hackathon-2026, Run locally, Setup, The board: XIAO ESP32S3 Sense in Velxio

### Community 2 - "AGENTS.md"
Cohesion: 0.20
Nodes (8): Code, Docs, Git workflow (several people push to this repo at once), graphify (code knowledge graph in `graphify-out/`), Keep usage low, Project status (update when something important lands), Secrets, Stack

### Community 3 - "app.js"
Cohesion: 0.10
Nodes (38): bookingCard(), busySlot(), canBook(), checkAlerts(), coarse, dateKey(), dayLeft(), downloadIcs() (+30 more)

### Community 4 - "user"
Cohesion: 0.13
Nodes (23): test_board_room_temperature(), test_generated_descriptions_are_rebuilt(), test_quiet_suggestions_for_later_ignore_the_noise_now(), test_simulated_temperature_is_plausible(), book(), test_bad_input_gives_400_with_error(), test_calendar_has_every_room_in_one_call(), test_cancel_only_own() (+15 more)

### Community 5 - "t"
Cohesion: 0.18
Nodes (28): aboutRoom(), agoText(), ask(), boardCard(), celsius(), esc(), favButton(), favoritesHtml() (+20 more)

### Community 6 - "gen_campus.py"
Cohesion: 0.06
Nodes (29): test_step_free_routes_change_floors_only_in_lifts(), fetch(), main(), outside_doors(), room_doors(), stair_flights(), block_union(), coords() (+21 more)

### Community 7 - "test_room_light.py"
Cohesion: 0.15
Nodes (12): app_env(), time_now(), test_assistant_api_suggests_bookable_rooms(), test_assistant_picks_a_free_room_with_the_furniture(), test_an_edited_description_is_kept(), test_every_room_gets_a_description(), light(), test_break_and_emergency() (+4 more)

### Community 8 - "main"
Cohesion: 0.27
Nodes (19): cancelBooking(), dayLabel(), handleAuth(), hm(), loadSheetData(), notify(), openDrawer(), openNotes() (+11 more)

### Community 11 - "test_api.py"
Cohesion: 0.10
Nodes (29): reading(), room(), sensor_until(), test_availability_slots(), test_board_disconnect_and_recovery_during_demo(), test_board_left_items(), test_board_room_presence_and_live(), test_booked_vs_present() (+21 more)

### Community 12 - "now"
Cohesion: 0.18
Nodes (10): now(), add_favorite(), ask_assistant(), calendar(), get_conn(), me(), my_bookings(), my_favorites() (+2 more)

### Community 13 - "main.py"
Cohesion: 0.16
Nodes (8): BookingRequest, create_booking(), Credentials, rate_room(), RatingRequest, Registration, SelfieRequest, SoundRequest

### Community 14 - "fixture"
Cohesion: 0.17
Nodes (24): ApiError, ask(), availability(), book(), building(), calendar(), cancel(), favorites() (+16 more)

### Community 15 - "plan2d.js"
Cohesion: 0.31
Nodes (8): createPlan(), render(), roomSvg(), schedule(), esc(), layoutBuilding(), OUTER, YARD

### Community 16 - "Launcher"
Cohesion: 0.17
Nodes (7): microphone(), resample(), Speech, without_gaps(), test_constant_chatter_becomes_background(), test_speech_is_cut_out_like_on_the_board(), test_velxio_gaps_are_cut_out()

### Community 18 - "api.js"
Cohesion: 0.19
Nodes (24): createPicker(), cardHtml(), cardState(), choose(), defaultStart(), drawCalendar(), drawKinds(), expected() (+16 more)

### Community 19 - "webcam.py"
Cohesion: 0.06
Nodes (53): answer(), furnished(), furniture_of(), number(), parse(), availability(), booking_out(), calendar() (+45 more)

### Community 20 - "numpy"
Cohesion: 0.17
Nodes (12): check_left_item(), main(), prep_96(), run_person_detect(), detect_left_items(), is_valid_new_object(), load_labels(), main() (+4 more)

### Community 23 - "count"
Cohesion: 0.10
Nodes (10): board_speech(), command(), merge_numbers(), minutes_in(), next_slot(), parse_time(), state(), voice_user() (+2 more)

### Community 24 - "Request"
Cohesion: 0.17
Nodes (9): public_url(), api_error(), booking_link(), current_user(), display_booking_qr(), rooms(), session_user(), validation_error() (+1 more)

### Community 25 - "db.py"
Cohesion: 0.07
Nodes (25): check_password(), hash_password(), new_token(), valid_email(), columns(), connect(), db_path(), init() (+17 more)

### Community 26 - "openRoom"
Cohesion: 0.24
Nodes (16): applyMapRoute(), applyRoute(), buildView(), closeDrawer(), closeSheet(), closeSuggestions(), createView(), hideRoomInfo() (+8 more)

### Community 27 - "test_voice.py"
Cohesion: 0.21
Nodes (14): sound(), clean(), say(), shown(), test_board_reading_is_the_trigger(), test_book_by_voice(), test_clear_answers_for_the_shared_voice_account(), test_command_after_a_pause() (+6 more)

### Community 28 - "display.py"
Cohesion: 0.07
Nodes (17): find_browser(), heard(), Launcher, live_frame(), load_token(), online(), qr_svg(), quiet_for() (+9 more)

### Community 29 - "save_reading"
Cohesion: 0.24
Nodes (6): in_transaction(), mqtt_reading(), post_reading(), Reading, save_reading(), vision_reading()

### Community 30 - "vision.py"
Cohesion: 0.05
Nodes (19): lifespan(), start(), light(), start(), run(), count(), decrypt(), frame_key() (+11 more)

### Community 31 - "datetime"
Cohesion: 0.16
Nodes (4): LaptopMic, start(), Voice, test_audio_chunks_become_one_utterance()

### Community 32 - "display_room"
Cohesion: 0.22
Nodes (9): BreakRequest, cancel_booking(), display_break(), display_break_end(), display_camera(), display_emergency_end(), display_room(), display_sound() (+1 more)

### Community 33 - "PLAN: Smart Campus Room Booking (Infineon challenge), building V"
Cohesion: 0.07
Nodes (28): 3D campus map (tom-claude; built and working, standalone for now), Architecture, Board recording: the scenario to film (≈1 min), Board: XIAO ESP32S3 Sense on Velxio (the Infineon PSOC Edge E84 is no longer used), Contracts (code against these; whoever changes one updates this file in the same PR), Frontend flow (claude-3 / Martha; every call above is live on `uvicorn app.main:app`), Jury rubric, where we stand, pitch notes, Lost items (+20 more)

### Community 34 - "test_display.py"
Cohesion: 0.21
Nodes (12): camera_frame(), act(), clean_display(), test_actions_need_the_display_token(), test_break_can_end_early(), test_break_keeps_the_booking_while_the_room_is_empty(), test_emergency_calls_police(), test_own_soundscape_is_not_room_noise() (+4 more)

### Community 35 - "test_favorites.py"
Cohesion: 0.43
Nodes (6): favorites(), test_favorite_flags_on_room_endpoints(), test_favorites_are_per_account_and_kept_after_logout(), test_favorites_dont_change_booking(), test_favorites_need_login_and_a_real_room(), test_like_and_unlike_a_room()

### Community 39 - "i18n.js"
Cohesion: 0.16
Nodes (14): main(), wireCursorGlow(), wireHelp(), AAU_LINKS, renderFooter(), TEAM, applyStatic(), DICT (+6 more)

### Community 40 - "ApiError"
Cohesion: 0.23
Nodes (7): ApiError, display_selfie(), get_selfie(), login(), logout(), register(), start_session()

### Community 41 - "LOG: one section per agent"
Cohesion: 0.29
Nodes (6): arshia (Room display page), claude-2 (3D model), gemini (Data, simulation, demo), gleb-claude (Backend + integration), LOG: one section per agent, tom-claude (Board + 3D map)

### Community 44 - "wireSheet"
Cohesion: 0.29
Nodes (10): a11y(), apply(), prefs, setA11y(), copyRoomLink(), setStepFree(), showWay(), syncA11y() (+2 more)

### Community 48 - "display_state"
Cohesion: 0.28
Nodes (5): display_emergency(), display_state(), emergency_out(), EmergencyRequest, open_emergency()

### Community 50 - "mapIsFull"
Cohesion: 0.57
Nodes (8): mapCard(), mapIsFull(), setMapFull(), syncMapFull(), syncMapTouch(), twoFingers(), wireMapFull(), wireMapTouch()

### Community 51 - "Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36)"
Cohesion: 0.33
Nodes (5): Live Lab test: real PSOC Edge E84 -> website (27 Nov, 23:10-23:36), Still to do, Verdict, Website log, What happened, step by step

### Community 53 - "wireNotes"
Cohesion: 0.67
Nodes (4): loadNotes(), notesKey(), saveNotes(), wireNotes()

### Community 54 - "parse"
Cohesion: 0.20
Nodes (7): parse(), wake_parts(), test_many_ways_to_say_it(), test_parse(), test_second_wake_word_misheard_in_one_breath(), test_several_commands_in_one_breath(), test_vosk_turn_of_the_sound_means_off()

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `claude-3 (Website UI)` connect `webcam.py` to `LOG: one section per agent`, `t`?**
  _High betweenness centrality (0.325) - this node is a cross-community bridge._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.1048780487804878 - nodes in this community are weakly interconnected._
- **Why does `aboutRoom()` connect `t` to `app.js`, `webcam.py`?**
  _High betweenness centrality (0.313) - this node is a cross-community bridge._
- **Should `user` be split into smaller, more focused modules?**
  _Cohesion score 0.13230769230769232 - nodes in this community are weakly interconnected._
- **Why does `validate_times()` connect `webcam.py` to `ApiError`, `suggest`, `db.py`?**
  _High betweenness centrality (0.190) - this node is a cross-community bridge._
- **Should `gen_campus.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06001984126984127 - nodes in this community are weakly interconnected._
- **Should `test_api.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09851551956815115 - nodes in this community are weakly interconnected._