# Token log — the ULM run of Kunlun

**Why this file exists** (developer, 2026-11-18): *"During each step and or phase, keep track of how many tokens actually get used. Keep those
numbers recorded in a log file, and then we'll use that as a reference to measure how much resources each step, each phase of the ULM
actually requires. We'll do this for both Kunlun and Ariun Nuur so that we can get a rough, approximate average of how much resources the
ULM actually needs in order to be able to run on any one particular given city, from beginning to end, start to finish."*

## How to record (the orchestrator, during the run)
- **Every agent's tokens come from its task notification:** the `subagent_tokens` figure, with `tool_uses` and `duration_ms`.
- **The figure is cumulative per agent.** A reader resumed for Round 3, a repair or an addendum reports its running total each time. Record
  each notification as it arrives, and compute the **delta** (this notification minus that agent's previous one). The unit's cost is the sum of
  every agent's **last** figure.
- **One row per notification**, in the table below, written when the notification arrives (not reconstructed later).
- **A unit's total line** when the unit is recorded: readers, Round 3, repairs and addenda, the merge writer, and any helper agent.
- **The orchestrator's own tokens are not reported per unit** by any tool. They are captured by the **allotment-meter readings** the developer
  gives: at the start, at the end, and (if the developer is present) at each morning close. Record each reading with its time.
- **Web calls** per unit, from the readers' own counts and from `Tools/web_quota_count.py` (which reads higher).

## Allotment-meter readings (the developer's)
| Date and time | Reading | Note |
|---|---|---|
| 2026-11-29 05:02 | 0% | Start. Stated by the developer in advance, 2026-11-28 (fresh weekly meter, nothing else running). |
| 2026-11-29 09:55 | 10% | Developer's reading, mid-morning of day 1. Done by then: readiness check, Steps −1 to 2, the quick-reference back-check, pick research K01–K04 both rounds and K05 Round 1 (27 of 93 rows with at least Round 1). |
| 2026-11-29 13:13 | 14% | Developer's reading at the start of session 3, just after its first four pick unit-rounds were dispatched (13:11; they had used ~10 searches). Done by then: K01–K08 both rounds and K09 Round 1 (54 of 93 rows with at least Round 1). Subagent tokens to that point ≈ 17.3 M (session 1 ≈ 12.7 M, session 2 4,586,512). |
| 2026-11-29 14:35 | 17% | Developer's reading at the close of day 1 (session 3's window closed 14:28; nothing running). Done by then: K01–K10 and K12 both rounds, K11 Round 1 (66 of 93 rows both rounds). Session 3's subagent tokens 3,482,241 (6 pick unit-rounds); run's subagent tokens ≈ 20.8 M. |
| 2026-11-29 17:09 | 17% | Developer's reading during session 4, evening (a decision session outside the window; no agent dispatched; no pick unit-round run since the 14:35 reading). Session 4's work so far is orchestrator-only: reading Steps −1 to 2 and the back-check for the developer, the repair of 59 cut-off questions, rulings `DR-147` to `DR-149`, and the research-log background entry. Unchanged from 14:35 at the meter's resolution. |
| 2026-11-30 14:00 | 46% | Developer's reading at the close of day 2 (session 4's window; nothing running). Done by then: the whole pick list researched (17 units, two rounds each; K11 gap-fill R3 and three supplied-documents files); the Step 2 amendment written (Stage A 17 profiles, B1 6 groups, B2 the amendment). Day 2 included the 5-hour limit stop (about 09:05–10:00). Logged agent tokens to this point about 63.1 M (day 1 about 20.8 M, day 2 about 42.3 M); +29 points since the 17:09 reading of 2026-11-29 for about 42.3 M logged agent tokens, about 1.46 M per point on day 2 (orchestrator not included). |
| 2026-12-01 12:31 | 66% | Developer's reading at the close of day 3 (session 5's window closed early at 12:2x; nothing running). Done by then: Step 3 (seven bundles, 659 searches, and `03_Research.md`) and Step 4 Phases 2–9, each a full T8 unit. Day 3 used 20 points (46% → 66%). |
| 2026-12-01 13:25 | 76% | Developer's reading after the day-3 second close (nothing running). Since 66%: Phase 10 Stage 10A, nine catalog units (27 readers, Round 3, 9 merges). Day 3 used 30 points in all (46% → 76%). |

## Per notification
| Date and time | Unit | Role (reader A/B/C · Round 3 · repair · addendum · merge · helper) | Agent ID | subagent_tokens (cumulative) | Delta | Tool uses | Duration (min) |
|---|---|---|---|--:|--:|--:|--:|
| 2026-11-29 05:10 | Readiness check (memory classification) | reader B | abb2cedb34b64e73a | 266,261 | 266,261 | 51 | 2.8 |
| 2026-11-29 05:10 | Readiness check (memory classification) | reader C | a67f8f73e7bf6584d | 267,380 | 267,380 | 51 | 2.9 |
| 2026-11-29 05:12 | Readiness check (memory classification) | reader A | ad0ad9f34554bf7f1 | 273,039 | 273,039 | 69 | 3.3 |
| 2026-11-29 05:26 | Step −1 | reader B | a8576d6895d8e6e24 | 216,284 | 216,284 | 45 | 10.7 |
| 2026-11-29 05:27 | Step −1 | reader A | a62e2d56f739bf17a | 205,826 | 205,826 | 40 | 11.5 |
| 2026-11-29 05:27 | Step −1 | reader C | a7758b45a5e421b39 | 227,497 | 227,497 | 36 | 11.7 |
| 2026-11-29 05:31 | Step −1 | Round 3, reader C | a7758b45a5e421b39 | 297,554 | 70,057 | 4 | 2.6 |
| 2026-11-29 05:31 | Step −1 | Round 3, reader B | a8576d6895d8e6e24 | 287,045 | 70,761 | 4 | 2.8 |
| 2026-11-29 05:31 | Step −1 | Round 3, reader A | a62e2d56f739bf17a | 276,421 | 70,595 | 5 | 2.9 |
| 2026-11-29 05:49 | Step −1 | merge | a228daf90eae210c6 | 276,478 | 276,478 | 32 | 13.6 |
| 2026-11-29 05:51 | Kunlun_K03 R1 (pick research) | researcher | a16c5301d6c11b49f | 483,351 | 483,351 | 288 | 38.5 |
| 2026-11-29 05:53 | Kunlun_K01 R1 (pick research) | researcher | a0988b9e752f6a8c4 | 527,010 | 527,010 | 292 | 40.4 |
| 2026-11-29 05:58 | Kunlun_K02 R1 (pick research) | researcher | ae18b6a56d78cc04a | 644,149 | 644,149 | 316 | 45.8 |
| 2026-11-29 05:59 | Step 0 | reader B | ab4373a3af8205679 | 286,091 | 286,091 | 52 | 9.7 |
| 2026-11-29 06:00 | Step 0 | reader C | ae4008689e7208632 | 317,057 | 317,057 | 56 | 10.7 |
| 2026-11-29 06:01 | Step 0 | reader A | a445c5130dfe8a1e4 | 319,948 | 319,948 | 57 | 11.1 |
| 2026-11-29 06:03 | Step 0 | Round 3, reader A | a445c5130dfe8a1e4 | 379,974 | 60,026 | 3 | 1.5 |
| 2026-11-29 06:03 | Step 0 | Round 3, reader C | ae4008689e7208632 | 377,770 | 60,713 | 2 | 1.7 |
| 2026-11-29 06:03 | Step 0 | Round 3, reader B | ab4373a3af8205679 | 350,279 | 64,188 | 3 | 1.9 |
| 2026-11-29 06:20 | Step 0 | merge | a0e1db869c91568bf | 267,905 | 267,905 | 62 | 13.7 |
| 2026-11-29 06:28 | Step 1 | reader A | a622bb0d87e4e3823 | 235,342 | 235,342 | 33 | 7.6 |
| 2026-11-29 06:30 | Step 1 | reader C | a7a21f1f732e4c964 | 247,566 | 247,566 | 41 | 9.4 |
| 2026-11-29 06:30 | Step 1 | reader B | a96713a0c53dea099 | 250,723 | 250,723 | 34 | 10.1 |
| 2026-11-29 06:32 | Step 1 | Round 3, reader C | a7a21f1f732e4c964 | 302,694 | 55,128 | 3 | 1.7 |
| 2026-11-29 06:33 | Step 1 | Round 3, reader B | a96713a0c53dea099 | 308,484 | 57,761 | 37 | 2.4 |
| 2026-11-29 06:33 | Step 1 | Round 3, reader A | a622bb0d87e4e3823 | 297,443 | 62,101 | 3 | 2.2 |
| 2026-11-29 06:42 | Step 1 | merge | aa9cc6d46d73f1e28 | 230,300 | 230,300 | 22 | 7.9 |
| 2026-11-29 06:44 | Kunlun_K03 R2 (pick research) | researcher | a0f920c314bd9c68d | 496,895 | 496,895 | 273 | 52.1 |
| 2026-11-29 06:49 | Kunlun_K01 R2 (pick research) | researcher | a5817016f2813098a | 539,087 | 539,087 | 288 | 50.2 |
| 2026-11-29 06:54 | Step 2 | reader C | a1ef7e4a402c04fab | 314,184 | 314,184 | 40 | 11.3 |
| 2026-11-29 06:56 | Step 2 | reader B | a1e02a85a60b8fb34 | 327,611 | 327,611 | 34 | 13.5 |
| 2026-11-29 06:56 | Step 2 | reader A | ac5da182a958f8b65 | 334,004 | 334,004 | 37 | 13.8 |
| 2026-11-29 06:59 | Step 2 | Round 3, reader A | ac5da182a958f8b65 | 403,830 | 69,826 | 5 | 2.6 |
| 2026-11-29 06:59 | Step 2 | Round 3, reader B | a1e02a85a60b8fb34 | 397,019 | 69,408 | 5 | 2.2 |
| 2026-11-29 06:59 | Step 2 | Round 3, reader C | a1ef7e4a402c04fab | 387,385 | 73,201 | 5 | 2.4 |
| 2026-11-29 07:14 | Step 2 | merge | a43f9a8b577fbc6c2 | 268,228 | 268,228 | 29 | 13.0 |
| 2026-11-29 07:38 | Kunlun_K02 R2 (pick research) | researcher | a9afa51f5b8db5d30 | 747,034 | 747,034 | 348 | 48.8 |
| 2026-11-29 07:59 | Sheet back-check (Steps −1 to 2) | reader C | a612893d292504471 | 402,732 | 402,732 | 61 | 14.7 |
| 2026-11-29 08:00 | Sheet back-check (Steps −1 to 2) | reader B | a276781c9e111eb37 | 405,684 | 405,684 | 74 | 16.2 |
| 2026-11-29 08:02 | Sheet back-check (Steps −1 to 2) | reader A | a81f567cfc49afba8 | 439,260 | 439,260 | 69 | 18.4 |
| 2026-11-29 08:05 | Sheet back-check | Round 3, reader B | a276781c9e111eb37 | 471,696 | 66,012 | 5 | 1.9 |
| 2026-11-29 08:05 | Sheet back-check | Round 3, reader C | a612893d292504471 | 472,266 | 69,534 | 5 | 2.0 |
| 2026-11-29 08:05 | Sheet back-check | Round 3, reader A | a81f567cfc49afba8 | 507,738 | 68,478 | 5 | 2.2 |
| 2026-11-29 08:19 | Sheet back-check | merge | a3d4c44a3e99ea5cb | 273,826 | 273,826 | 28 | 12.0 |
| 2026-11-29 08:19 | Kunlun_K04 R1 (pick research) | researcher | ab7ae4545fcf96b92 | 542,266 | 542,266 | 303 | 40.0 |
| 2026-11-29 08:56 | Kunlun_K04 R2 (pick research) | researcher | a0eb4731e78a7a91a | 467,743 | 467,743 | 236 | 36.3 |
| 2026-11-29 09:41 | Kunlun_K05 R1 (pick research) | researcher | ae03c7fbd2531ebe2 | 638,091 | 638,091 | 349 | 45.4 |
| 2026-11-29 10:28 | Kunlun_K07 R1 (pick research) | researcher | a5ffc2c7be9ea6850 | 468,354 | 468,354 | 247 | 26.7 |
| 2026-11-29 10:32 | Kunlun_K05 R2 (pick research) | researcher | ad57c6ad373ea4f8c | 558,808 | 558,808 | 257 | 30.7 |
| 2026-11-29 10:37 | Kunlun_K06 R1 (pick research) | researcher | aeae05da9fd0e62fd | 514,654 | 514,654 | 287 | 35.5 |
| 2026-11-29 11:06 | Kunlun_K07 R2 (pick research) | researcher | a715356f39bdd416a | 662,664 | 662,664 | 332 | 37.3 |
| 2026-11-29 11:12 | Kunlun_K06 R2 (pick research) | researcher | a1e2920abf0e43379 | 574,290 | 574,290 | 298 | 34.9 |
| 2026-11-29 11:50 | Kunlun_K08 R1 (pick research) | researcher | ad6873edeb331daf2 | 572,316 | 572,316 | 303 | 37.2 |
| 2026-11-29 12:11 | Kunlun_K09 R1 (pick research) | researcher | a377c7cd290169253 | 491,569 | 491,569 | 283 | 30.4 |
| 2026-11-29 13:06 | Kunlun_K08 R2 (pick research) | researcher | ab6348acdd0ccf2cc | 743,857 | 743,857 | 392 | 55.1 |
| 2026-11-29 13:41 | Kunlun_K10 R1 (pick research) | researcher | a54a9926e69cedb39 | 531,815 | 531,815 | 300 | 29.5 |
| 2026-11-29 13:45 | Kunlun_K09 R2 (pick research) | researcher | a6b394c5b8676751b | 545,047 | 545,047 | 270 | 32.6 |
| 2026-11-29 13:46 | Kunlun_K12 R1 (pick research) | researcher | a22f602b1437fb1db | 637,941 | 637,941 | 337 | 33.1 |
| 2026-11-29 13:46 | Kunlun_K11 R1 (pick research) | researcher | ad3f99d77aa3bddab | 554,605 | 554,605 | 293 | 34.1 |
| 2026-11-29 14:23 | Kunlun_K10 R2 (pick research) | researcher | abd9e4728c10a17d2 | 618,083 | 618,083 | 331 | 39.9 |
| 2026-11-29 14:27 | Kunlun_K12 R2 (pick research) | researcher | acf34261e2a9ee61f | 594,750 | 594,750 | 309 | 40.4 |
| 2026-11-30 05:39 | Kunlun_K15 R1 (pick research) | researcher | acb9bb987016ac7eb | 630,535 | 630,535 | 340 | 37.1 |
| 2026-11-30 05:41 | Kunlun_K14 R1 (pick research) | researcher | a67abdb1933228ed2 | 577,558 | 577,558 | 300 | 38.9 |
| 2026-11-30 05:44 | Kunlun_K11 R2 (pick research) | researcher | aa4fa8d6b5d85849d | 526,455 | 526,455 | 281 | 42.1 |
| 2026-11-30 05:48 | Kunlun_K13 R1 (pick research) | researcher | a9c3ecc55c6ae89b4 | 605,994 | 605,994 | 345 | 45.4 |
| 2026-11-30 06:06 | Step 2 amendment Stage A, Kunlun (official) R1 | reader C | a5464f400251ac62b | 277,030 | 277,030 | 35 | 11.9 |
| 2026-11-30 06:06 | Step 2 amendment Stage A, Kunlun_K01 R1 | reader B | abeeb2e920f09c369 | 299,587 | 299,587 | 25 | 12.6 |
| 2026-11-30 06:07 | Step 2 amendment Stage A, Kunlun (official) R1 | reader A | a58730d63ab1bc42b | 284,200 | 284,200 | 34 | 13.0 |
| 2026-11-30 06:07 | Step 2 amendment Stage A, Kunlun_K01 R1 | reader C | aca9ce1e94648e262 | 307,558 | 307,558 | 34 | 13.4 |
| 2026-11-30 06:08 | Step 2 amendment Stage A, Kunlun_K01 R1 | reader A | a5121404c5dd40aa5 | 317,484 | 317,484 | 62 | 14.5 |
| 2026-11-30 06:08 | Step 2 amendment Stage A, Kunlun (official) R1 | reader B | aa673dac0afe39f0a | 287,768 | 287,768 | 27 | 14.6 |
| 2026-11-30 06:11 | Step 2 amendment Stage A, Kunlun (official) R3 | reader A | a58730d63ab1bc42b | 342,620 | 58,420 | 2 | 1.9 |
| 2026-11-30 06:12 | Stage A, Kunlun (official) R3 | reader B | aa673dac0afe39f0a | 346,908 | 59,140 | 2 | 2.1 |
| 2026-11-30 06:12 | Stage A, Kunlun (official) R3 | reader C | a5464f400251ac62b | 338,482 | 61,452 | 2 | 2.0 |
| 2026-11-30 06:12 | Stage A, Kunlun_K01 R3 | reader A | a5121404c5dd40aa5 | 380,470 | 62,986 | 2 | 2.0 |
| 2026-11-30 06:12 | Stage A, Kunlun_K01 R3 | reader C | aca9ce1e94648e262 | 374,530 | 66,972 | 3 | 2.1 |
| 2026-11-30 06:12 | Stage A, Kunlun_K01 R3 | reader B | abeeb2e920f09c369 | 366,130 | 66,543 | 3 | 2.2 |
| 2026-11-30 06:22 | Stage A, Kunlun_K02 R1 | reader B | ad2441b2f32f4a205 | 333,144 | 333,144 | 44 | 11.4 |
| 2026-11-30 06:22 | Stage A, Kunlun_K03 R1 | reader B | a647f5310dde0b2d7 | 298,118 | 298,118 | 35 | 12.3 |
| 2026-11-30 06:23 | Stage A, Kunlun (official) merge | merge writer | a13e89cb3ce34c57b | 234,492 | 234,492 | 37 | 10.8 |
| 2026-11-30 06:24 | Stage A, Kunlun_K03 R1 | reader A | ae74a06b9e9c858ba | 307,198 | 307,198 | 32 | 13.5 |
| 2026-11-30 06:24 | Stage A, Kunlun_K03 R1 | reader C | a5a43db192681f32a | 307,318 | 307,318 | 40 | 13.5 |
| 2026-11-30 06:25 | Stage A, Kunlun_K02 R1 | reader A | a16c93f026c2c4c0e | 341,601 | 341,601 | 42 | 14.0 |
| 2026-11-30 06:25 | Stage A, Kunlun_K02 R1 | reader C | a13a9c1f7103f4a18 | 335,302 | 335,302 | 40 | 14.4 |
| 2026-11-30 06:27 | Stage A, Kunlun_K03 R3 | reader C | a5a43db192681f32a | 370,012 | 62,694 | 4 | 1.6 |
| 2026-11-30 06:27 | Stage A, Kunlun_K03 R3 | reader A | ae74a06b9e9c858ba | 368,298 | 61,100 | 3 | 1.8 |
| 2026-11-30 06:27 | Stage A, Kunlun_K02 R3 | reader C | a13a9c1f7103f4a18 | 397,440 | 62,138 | 3 | 1.8 |
| 2026-11-30 06:27 | Stage A, Kunlun_K02 R3 | reader A | a16c93f026c2c4c0e | 407,248 | 65,647 | 4 | 1.8 |
| 2026-11-30 06:28 | Stage A, Kunlun_K03 R3 | reader B | a647f5310dde0b2d7 | 363,309 | 65,191 | 4 | 2.0 |
| 2026-11-30 06:28 | Stage A, Kunlun_K02 R3 | reader B | ad2441b2f32f4a205 | 403,493 | 70,349 | 4 | 2.3 |
| 2026-11-30 06:30 | Stage A, Kunlun_K01 merge | merge writer | a3cb43c8a6015e827 | 281,480 | 281,480 | 21 | 16.6 |
| 2026-11-30 06:31 | Kunlun_K14 R2 (pick research) | researcher | a959cb17924d27b06 | 629,773 | 629,773 | 293 | 43.3 |
| 2026-11-30 06:36 | Kunlun_K15 R2 (pick research) | researcher | a743c5541de96ebef | 669,803 | 669,803 | 320 | 55.1 |
| 2026-11-30 06:39 | Stage A, Kunlun_K04 R1 | reader A | a32ee2e2c08be413a | 281,275 | 281,275 | 30 | 12.5 |
| 2026-11-30 06:40 | Stage A, Kunlun_K04 R1 | reader C | ae79120df88f57d1d | 286,270 | 286,270 | 25 | 13.2 |
| 2026-11-30 06:40 | Stage A, Kunlun_K04 R1 | reader B | ab182743e70bec168 | 287,864 | 287,864 | 32 | 13.3 |
| 2026-11-30 06:40 | Stage A, Kunlun_K05 R1 | reader C | a0403021d6f5ac439 | 308,314 | 308,314 | 38 | 13.6 |
| 2026-11-30 06:41 | Stage A, Kunlun_K05 R1 | reader A | a3a964dc48eb5d72a | 315,499 | 315,499 | 42 | 14.2 |
| 2026-11-30 06:41 | Stage A, Kunlun_K03 merge | merge writer | a7046cd4b6edd0fd7 | 258,636 | 258,636 | 26 | 12.6 |
| 2026-11-30 06:41 | Stage A, Kunlun_K02 merge | merge writer | a319fe207fcc6fe7d | 264,903 | 264,903 | 30 | 13.1 |
| 2026-11-30 06:42 | Stage A, Kunlun_K06 R1 | reader B | a7546febb997daeb0 | 296,056 | 296,056 | 39 | 11.7 |
| 2026-11-30 06:42 | Stage A, Kunlun_K04 R3 | reader C | ae79120df88f57d1d | 352,386 | 66,116 | 4 | 2.4 |
| 2026-11-30 06:42 | Stage A, Kunlun_K04 R3 | reader B | ab182743e70bec168 | 354,499 | 66,635 | 4 | 2.4 |
| 2026-11-30 06:42 | Stage A, Kunlun_K04 R3 | reader A | a32ee2e2c08be413a | 353,636 | 72,361 | 5 | 2.4 |
| 2026-11-30 06:43 | Stage A, Kunlun_K05 R1 | reader B | ab6f8bb1040fb8a0a | 334,961 | 334,961 | 40 | 16.6 |
| 2026-11-30 06:44 | Stage A, Kunlun_K06 R1 | reader C | a6adc98bc46bf09c8 | 334,076 | 334,076 | 41 | 13.9 |
| 2026-11-30 06:45 | Stage A, Kunlun_K05 R3 | reader C | a0403021d6f5ac439 | 377,027 | 68,713 | 5 | 1.5 |
| 2026-11-30 06:46 | Stage A, Kunlun_K06 R1 | reader A | aed278166020b376f | 323,035 | 323,035 | 39 | 15.2 |
| 2026-11-30 06:46 | Stage A, Kunlun_K05 R3 | reader B | ab6f8bb1040fb8a0a | 403,968 | 69,007 | 5 | 2.0 |
| 2026-11-30 06:46 | Stage A, Kunlun_K05 R3 | reader A | a3a964dc48eb5d72a | 386,855 | 71,356 | 5 | 2.0 |
| 2026-11-30 06:47 | Stage A, Kunlun_K06 R3 | reader A | aed278166020b376f | 385,455 | 62,420 | 4 | 2.0 |
| 2026-11-30 06:48 | Stage A, Kunlun_K06 R3 | reader B | a7546febb997daeb0 | 365,039 | 68,983 | 5 | 2.0 |
| 2026-11-30 06:48 | Stage A, Kunlun_K06 R3 | reader C | a6adc98bc46bf09c8 | 402,996 | 68,920 | 5 | 2.4 |
| 2026-11-30 06:55 | Stage A, Kunlun_K07 R1 | reader A | a772a5c701cece0eb | 316,373 | 316,373 | 29 | 11.9 |
| 2026-11-30 06:56 | Stage A, Kunlun_K07 R1 | reader C | a894abeff78997151 | 319,695 | 319,695 | 39 | 12.9 |
| 2026-11-30 06:57 | Stage A, Kunlun_K04 merge | merge writer | a5d2223d0bfd82461 | 259,137 | 259,137 | 21 | 13.7 |
| 2026-11-30 06:57 | Stage A, Kunlun_K07 R1 | reader B | ac650410a89dc87aa | 324,451 | 324,451 | 36 | 13.7 |
| 2026-11-30 06:57 | Stage A, Kunlun_K08 R1 | reader B | afaf38282f741e1d0 | 367,712 | 367,712 | 42 | 14.1 |
| 2026-11-30 06:58 | Stage A, Kunlun_K08 R1 | reader A | a7a1ad9c41763be7c | 346,627 | 346,627 | 34 | 14.4 |
| 2026-11-30 06:58 | Stage A, Kunlun_K08 R1 | reader C | a909ff2e3ef9c4e09 | 350,987 | 350,987 | 41 | 15.1 |
| 2026-11-30 07:00 | Stage A, Kunlun_K07 R3 | reader A | a772a5c701cece0eb | 383,969 | 67,596 | 4 | 2.0 |
| 2026-11-30 07:00 | Stage A, Kunlun_K07 R3 | reader B | ac650410a89dc87aa | 390,090 | 65,639 | 4 | 2.1 |
| 2026-11-30 07:00 | Stage A, Kunlun_K10 R1 | reader C | a5b481af510de5b0a | 302,693 | 302,693 | 27 | 11.2 |
| 2026-11-30 07:00 | Stage A, Kunlun_K07 R3 | reader C | a894abeff78997151 | 386,330 | 66,635 | 3 | 2.6 |
| 2026-11-30 07:00 | Stage A, Kunlun_K08 R3 | reader B | afaf38282f741e1d0 | 434,721 | 67,009 | 4 | 1.8 |
| 2026-11-30 07:00 | Stage A, Kunlun_K08 R3 | reader A | a7a1ad9c41763be7c | 412,488 | 65,861 | 4 | 1.8 |
| 2026-11-30 07:01 | Stage A, Kunlun_K10 R1 | reader A | a0a9f82a9112e77e1 | 308,031 | 308,031 | 29 | 12.4 |
| 2026-11-30 07:02 | Stage A, Kunlun_K08 R3 | reader C | a909ff2e3ef9c4e09 | 420,009 | 69,022 | 3 | 3.7 |
| 2026-11-30 07:02 | Stage A, Kunlun_K09 R1 | reader B | a96ad611880fc716c | 309,286 | 309,286 | 33 | 13.3 |
| 2026-11-30 07:02 | Stage A, Kunlun_K06 merge | merge writer | ab2d481e916bf7035 | 288,112 | 288,112 | 23 | 14.0 |
| 2026-11-30 07:03 | Stage A, Kunlun_K05 merge | merge writer | ade87276f9e7c5f67 | 301,588 | 301,588 | 20 | 16.8 |
| 2026-11-30 07:04 | Stage A, Kunlun_K10 R1 | reader B | a6a3232a8f0643064 | 326,531 | 326,531 | 39 | 14.5 |
| 2026-11-30 07:04 | Stage A, Kunlun_K09 R1 | reader C | a39e7a0e301185eb9 | 326,364 | 326,364 | 32 | 15.6 |
| 2026-11-30 07:05 | Stage A, Kunlun_K09 R1 | reader A | ab5f6b47146e280a8 | 333,947 | 333,947 | 48 | 16.4 |
| 2026-11-30 07:06 | Stage A, Kunlun_K10 R3 | reader A | a0a9f82a9112e77e1 | 370,122 | 62,091 | 3 | 2.0 |
| 2026-11-30 07:06 | Stage A, Kunlun_K10 R3 | reader C | a5b481af510de5b0a | 366,346 | 63,653 | 3 | 2.2 |
| 2026-11-30 07:06 | Stage A, Kunlun_K10 R3 | reader B | a6a3232a8f0643064 | 393,046 | 66,515 | 3 | 2.5 |
| 2026-11-30 07:07 | Stage A, Kunlun_K09 R3 | reader C | a39e7a0e301185eb9 | 391,927 | 65,563 | 4 | 1.8 |
| 2026-11-30 07:07 | Stage A, Kunlun_K09 R3 | reader A | ab5f6b47146e280a8 | 398,503 | 64,556 | 3 | 2.2 |
| 2026-11-30 07:08 | Stage A, Kunlun_K09 R3 | reader B | a96ad611880fc716c | 377,914 | 68,628 | 4 | 2.1 |
| 2026-11-30 07:11 | Kunlun_K16 R1 (pick research) | researcher | a47d9081ac50d3380 | 419,335 | 419,335 | 225 | 34.2 |
| 2026-11-30 07:14 | Stage A, Kunlun_K07 merge | merge writer | a98694b9421209edb | 287,436 | 287,436 | 35 | 13.8 |
| 2026-11-30 07:18 | Stage A, Kunlun_K08 merge | merge writer | af1845b1a4eaa7ca1 | 284,471 | 284,471 | 56 | 15.2 |
| 2026-11-30 07:18 | Stage A, Kunlun_K14 R1 | reader B | aad83520d84768b58 | 319,076 | 319,076 | 35 | 12.5 |
| 2026-11-30 07:18 | Stage A, Kunlun_K14 R1 | reader A | aa94a13ef57b8ce94 | 340,796 | 340,796 | 63 | 12.6 |
| 2026-11-30 07:19 | Stage A, Kunlun_K14 R1 | reader C | a63b0b4f6274910a6 | 323,276 | 323,276 | 24 | 14.3 |
| 2026-11-30 07:19 | Stage A, Kunlun_K12 R1 | reader A | a6caae081f4084769 | 315,119 | 315,119 | 29 | 14.3 |
| 2026-11-30 07:19 | Stage A, Kunlun_K12 R1 | reader B | a839d3052ea388144 | 317,972 | 317,972 | 43 | 14.5 |
| 2026-11-30 07:21 | Stage A, Kunlun_K12 R1 | reader C | abe116fe9ae633269 | 353,936 | 353,936 | 32 | 16.2 |
| 2026-11-30 07:21 | Stage A, Kunlun_K14 R3 | reader A | aa94a13ef57b8ce94 | 402,651 | 61,855 | 3 | 1.7 |
| 2026-11-30 07:21 | Stage A, Kunlun_K14 R3 | reader B | aad83520d84768b58 | 382,443 | 63,367 | 3 | 2.0 |
| 2026-11-30 07:21 | Stage A, Kunlun_K10 merge | merge writer | a29582a0da4e489f6 | 277,433 | 277,433 | 17 | 14.5 |
| 2026-11-30 07:22 | Stage A, Kunlun_K14 R3 | reader C | a63b0b4f6274910a6 | 387,997 | 64,721 | 3 | 2.3 |
| 2026-11-30 07:22 | Stage A, Kunlun_K15 R1 | reader C | afc87268ad10cd3ae | 313,363 | 313,363 | 30 | 13.0 |
| 2026-11-30 07:22 | Stage A, Kunlun_K15 R1 | reader B | a4b220987be29328e | 313,763 | 313,763 | 37 | 13.0 |
| 2026-11-30 07:23 | Stage A, Kunlun_K12 R3 | reader B | a839d3052ea388144 | 385,381 | 67,409 | 5 | 1.8 |
| 2026-11-30 07:23 | Stage A, Kunlun_K12 R3 | reader C | abe116fe9ae633269 | 421,880 | 67,944 | 5 | 1.9 |
| 2026-11-30 07:23 | Stage A, Kunlun_K12 R3 | reader A | a6caae081f4084769 | 384,898 | 69,779 | 5 | 2.0 |
| 2026-11-30 07:24 | Stage A, Kunlun_K15 R1 | reader A | a6050c7e4f42a662e | 365,783 | 365,783 | 80 | 16.0 |
| 2026-11-30 07:26 | Stage A, Kunlun_K09 merge | merge writer | a57367709315c2ab6 | 313,777 | 313,777 | 45 | 17.8 |
| 2026-11-30 07:26 | Stage A, Kunlun_K15 R3 | reader B | a4b220987be29328e | 376,358 | 62,595 | 4 | 1.6 |
| 2026-11-30 07:26 | Stage A, Kunlun_K15 R3 | reader A | a6050c7e4f42a662e | 428,228 | 62,445 | 4 | 2.1 |
| 2026-11-30 07:27 | Stage A, Kunlun_K15 R3 | reader C | afc87268ad10cd3ae | 382,026 | 68,663 | 3 | 2.8 |
| 2026-11-30 07:36 | Stage A, Kunlun_K14 merge | merge writer | a7a655c2fa5dfb101 | 282,228 | 282,228 | 20 | 13.5 |
| 2026-11-30 07:37 | Stage A, Kunlun_K12 merge | merge writer | a3a9d68dedc942f8a | 257,286 | 257,286 | 32 | 13.3 |
| 2026-11-30 07:40 | Stage B1, group 3 R1 | reader A | a733a1b8f4a7a38b9 | 307,172 | 307,172 | 55 | 9.8 |
| 2026-11-30 07:40 | Stage B1, group 3 R1 | reader C | a94b214b6ddfb67bc | 315,670 | 315,670 | 34 | 10.6 |
| 2026-11-30 07:40 | Stage A, Kunlun_K15 merge | merge writer | af5049833da15d872 | 260,663 | 260,663 | 43 | 13.0 |
| 2026-11-30 07:41 | Stage B1, group 2 R1 | reader B | a483e0d4a1cbdb2b9 | 327,298 | 327,298 | 36 | 10.7 |
| 2026-11-30 07:41 | Stage B1, group 2 R1 | reader A | ac15c6d9448c71d2f | 330,572 | 330,572 | 32 | 11.1 |
| 2026-11-30 07:41 | Stage B1, group 3 R1 | reader B | ab72622bbf820db3f | 319,021 | 319,021 | 33 | 11.2 |
| 2026-11-30 07:42 | Stage B1, group 1 R1 | reader B | ad3606c201daa28e1 | 311,795 | 311,795 | 35 | 11.6 |
| 2026-11-30 07:42 | Stage B1, group 1 R1 | reader C | ad5317640409d3fb0 | 318,627 | 318,627 | 36 | 11.9 |
| 2026-11-30 07:42 | Stage B1, group 3 R2 repair | reader C | a94b214b6ddfb67bc | 318,110 | 2,440 | 3 | 0.3 |
| 2026-11-30 07:43 | Stage B1, group 1 R1 | reader A | a485a1af5532a6446 | 327,245 | 327,245 | 36 | 13.0 |
| 2026-11-30 07:43 | Stage B1, group 2 R1 | reader C | a336ec1e2c3bf1c68 | 347,216 | 347,216 | 43 | 13.3 |
| 2026-11-30 07:43 | Stage B1, group 3 R3 | reader A | a733a1b8f4a7a38b9 | 353,395 | 46,223 | 5 | 1.1 |
| 2026-11-30 07:44 | Stage B1, group 3 R3 | reader C | a94b214b6ddfb67bc | 386,931 | 68,821 | 9 | 2.1 |
| 2026-11-30 07:44 | Stage B1, group 3 R3 | reader B | ab72622bbf820db3f | 391,617 | 72,596 | 5 | 1.7 |
| 2026-11-30 07:44 | Stage B1, group 1 R3 | reader A | a485a1af5532a6446 | 397,160 | 69,915 | 5 | 1.6 |
| 2026-11-30 07:45 | Stage B1, group 1 R3 | reader C | ad5317640409d3fb0 | 395,660 | 77,033 | 5 | 1.7 |
| 2026-11-30 07:45 | Stage B1, group 3 R3 completion | reader A | a733a1b8f4a7a38b9 | 383,928 | 30,533 | 11 | 2.6 |
| 2026-11-30 07:45 | Stage B1, group 2 R3 | reader A | ac15c6d9448c71d2f | 403,322 | 72,750 | 6 | 1.9 |
| 2026-11-30 07:45 | Stage B1, group 2 R3 | reader C | a336ec1e2c3bf1c68 | 421,160 | 73,944 | 48 | 15.5 |
| 2026-11-30 07:46 | Stage B1, group 2 R3 | reader B | a483e0d4a1cbdb2b9 | 404,439 | 77,141 | 5 | 2.0 |
| 2026-11-30 07:46 | Stage B1, group 1 R3 | reader B | ad3606c201daa28e1 | 386,933 | 75,138 | 5 | 2.4 |
| 2026-11-30 07:51 | Pick research K16 R2 | researcher | a3cabbe30928a74f0 | 453,586 | 453,586 | 221 | 36.3 |
| 2026-11-30 07:54 | Stage B1, group 1 merge | merge writer | af35daf2619e5da5c | 233,346 | 233,346 | 25 | 8.2 |
| 2026-11-30 07:58 | Stage B1, group 2 merge | merge writer | ac68ce544032c3536 | 244,761 | 244,761 | 30 | 10.4 |
| 2026-11-30 07:58 | Stage B1, group 3 merge | merge writer | a9c9faeb54add828b | 254,795 | 254,795 | 41 | 10.6 |
| 2026-11-30 08:02 | Stage A, Kunlun_K16 R1 | reader A | a380eaf825669c318 | 268,189 | 268,189 | 26 | 10.1 |
| 2026-11-30 08:04 | Stage A, Kunlun_K16 R1 | reader C | a20110df607b75c48 | 281,933 | 281,933 | 29 | 12.0 |
| 2026-11-30 08:06 | Stage A, Kunlun_K16 R1 | reader B | a4a35057235410a5b | 303,550 | 303,550 | 37 | 13.4 |
| 2026-11-30 08:08 | Stage A, Kunlun_K16 R3 | reader B | a4a35057235410a5b | 362,983 | 59,433 | 3 | 1.9 |
| 2026-11-30 08:08 | Stage A, Kunlun_K16 R3 | reader C | a20110df607b75c48 | 339,478 | 57,545 | 3 | 1.7 |
| 2026-11-30 08:08 | Stage A, Kunlun_K16 R3 | reader A | a380eaf825669c318 | 327,806 | 59,617 | 3 | 1.7 |
| 2026-11-30 08:22 | Stage A, Kunlun_K16 merge | merge writer | af33077ba3843a0f9 | 324,380 | 324,380 | 45 | 13.7 |
| 2026-11-30 08:32 | Stage B1, group 6 R1 | reader A | a98ff93bbf7c7b636 | 271,139 | 271,139 | 29 | 9.4 |
| 2026-11-30 08:33 | Stage B1, group 6 R1 | reader B | a7ecc018003ebc526 | 274,875 | 274,875 | 28 | 10.0 |
| 2026-11-30 08:33 | Stage B1, group 6 R1 | reader C | af14a41fc5fe06734 | 278,092 | 278,092 | 32 | 10.1 |
| 2026-11-30 08:35 | Stage B1, group 6 R3 | reader B | a7ecc018003ebc526 | 342,353 | 67,478 | 13 | 2.5 |
| 2026-11-30 08:35 | Stage B1, group 6 R3 | reader C | af14a41fc5fe06734 | 346,241 | 68,149 | 13 | 2.5 |
| 2026-11-30 08:35 | Stage B1, group 6 R3 | reader A | a98ff93bbf7c7b636 | 343,025 | 71,886 | 15 | 2.2 |
| 2026-11-30 08:44 | Stage B1, group 6 merge | merge writer | a71238f6d33a7eb9a | 217,525 | 217,525 | 22 | 8.1 |
| 2026-11-30 08:51 | Pick research K13 R2 | researcher | a2465477f34fc6d0a | 683,466 | 683,466 | 345 | 44.2 |
| 2026-11-30 10:01 | Stage A, Kunlun_K13 R1 | reader A | a085ae8a0940e3a7f | 318,928 | 318,928 | 30 | 11.9 |
| 2026-11-30 10:01 | Stage A, Kunlun_K13 R1 | reader C | a2d462d7cc67a322a | 326,961 | 326,961 | 35 | 13.3 |
| 2026-11-30 10:02 | Stage A, Kunlun_K13 R1 | reader B | ae3fde8db74c97f67 | 332,681 | 332,681 | 1+ | (stopped by limit 09:05; resumed 10:01) |
| 2026-11-30 10:04 | Stage A, Kunlun_K13 R3 | reader A | a085ae8a0940e3a7f | 382,146 | 63,218 | 4 | 1.6 |
| 2026-11-30 10:04 | Stage A, Kunlun_K13 R3 | reader C | a2d462d7cc67a322a | 388,474 | 61,513 | 4 | 1.8 |
| 2026-11-30 10:04 | Stage A, Kunlun_K13 R3 | reader B | ae3fde8db74c97f67 | 394,573 | 61,892 | 4 | 2.6 |
| 2026-11-30 10:21 | Stage A, Kunlun_K13 merge | merge writer | af432276c679aaf3a | 271,560 | 271,560 | 27 | 15.9 |
| 2026-11-30 10:33 | Stage B1, group 5 R1 | reader A | a7a354d4a412161b3 | 327,071 | 327,071 | 36 | 11.3 |
| 2026-11-30 10:34 | Stage B1, group 5 R1 | reader C | ae68ab10d4d4c8f67 | 337,133 | 337,133 | 44 | 12.4 |
| 2026-11-30 10:35 | Stage B1, group 5 R1 | reader B | a24a61b59c50dc221 | 358,407 | 358,407 | 80 | 13.1 |
| 2026-11-30 10:38 | Stage B1, group 5 R3 | reader C | ae68ab10d4d4c8f67 | 410,938 | 73,805 | 13 | 2.0 |
| 2026-11-30 10:38 | Stage B1, group 5 R3 | reader A | a7a354d4a412161b3 | 403,459 | 76,388 | 13 | 2.1 |
| 2026-11-30 10:38 | Stage B1, group 5 R3 | reader B | a24a61b59c50dc221 | 433,938 | 75,531 | 13 | 2.2 |
| 2026-11-30 10:47 | Stage B1, group 5 merge | merge writer | ad54e0e60dd4af919 | 249,898 | 249,898 | 24 | 8.7 |
| 2026-11-30 11:59 | K11 supplied documents S1 | reader | aa70ac81c4a837ef2 | 296,545 | 296,545 | 31 | 5.3 |
| 2026-11-30 11:59 | K11 supplied documents S2 | reader | aa23ba2f55c30f8a6 | 433,721 | 433,721 | 38 | 5.8 |
| 2026-11-30 12:00 | K11 supplied documents S3 | reader | a4c066cf97f542287 | 455,545 | 455,545 | 55 | 6.6 |
| 2026-11-30 12:10 | Pick research K11 R3 (gap-fill) | researcher | a3d50fb827b0ac665 | 559,600 | 559,600 | 268 | 42.4 |
| 2026-11-30 12:25 | Stage A, Kunlun_K11 R1 | reader C | a81a1c7e52c6e186f | 398,559 | 398,559 | 49 | 14.1 |
| 2026-11-30 12:25 | Stage A, Kunlun_K11 R1 | reader A | aa3f94cb8341136b1 | 402,144 | 402,144 | 39 | 14.3 |
| 2026-11-30 12:26 | Stage A, Kunlun_K11 R1 | reader B | aff984512e4543e88 | 408,567 | 408,567 | 45 | 15.5 |
| 2026-11-30 12:29 | Stage A, Kunlun_K11 R3 | reader A | aa3f94cb8341136b1 | 476,708 | 74,564 | 12 | 2.4 |
| 2026-11-30 12:29 | Stage A, Kunlun_K11 R3 | reader C | a81a1c7e52c6e186f | 474,800 | 76,241 | 14 | 2.6 |
| 2026-11-30 12:29 | Stage A, Kunlun_K11 R3 | reader B | aff984512e4543e88 | 483,136 | 74,569 | 15 | 2.9 |
| 2026-11-30 12:44 | Stage A, Kunlun_K11 merge | merge writer | a40eac2c754724233 | 290,695 | 290,695 | 59 | 13.5 |
| 2026-11-30 12:55 | Stage B1, group 4 R1 | reader C | a5ffb596871a09417 | 330,429 | 330,429 | 37 | 11.0 |
| 2026-11-30 12:55 | Stage B1, group 4 R1 | reader B | a9911938f8689833b | 332,007 | 332,007 | 34 | 11.1 |
| 2026-11-30 12:56 | Stage B1, group 4 R1 | reader A | ab229838020850b74 | 339,502 | 339,502 | 34 | 11.8 |
| 2026-11-30 12:59 | Stage B1, group 4 R3 | reader A | ab229838020850b74 | 422,124 | 82,622 | 17 | 3.0 |
| 2026-11-30 12:59 | Stage B1, group 4 R3 | reader C | a5ffb596871a09417 | 415,699 | 85,270 | 17 | 2.7 |
| 2026-11-30 12:59 | Stage B1, group 4 R3 | reader B | a9911938f8689833b | 419,687 | 87,680 | 15 | 2.9 |
| 2026-11-30 13:09 | Stage B1, group 4 merge | merge writer | a6771eac92732df4d | 247,543 | 247,543 | 34 | 8.9 |
| 2026-11-30 13:28 | Stage B2 R1 | reader B | a71a23bd9215e767e | 491,474 | 491,474 | 71 | 18.4 |
| 2026-11-30 13:32 | Stage B2 R1 | reader C | ad24df5c2bfb64110 | 535,367 | 535,367 | 83 | 23.2 |
| 2026-11-30 13:35 | Stage B2 R1 | reader A | adfb60a11cd824282 | 578,068 | 578,068 | 183 | 25.4 |
| 2026-11-30 13:37 | Stage B2 R3 | reader A | adfb60a11cd824282 | 687,936 | 109,868 | 19 | 2.6 |
| 2026-11-30 13:37 | Stage B2 R3 | reader C | ad24df5c2bfb64110 | 637,677 | 102,310 | 21 | 2.5 |
| 2026-11-30 13:38 | Stage B2 R3 | reader B | a71a23bd9215e767e | 609,583 | 118,109 | 21 | 3.1 |
| 2026-11-30 13:56 | Stage B2 merge | merge writer | ad8391c251c24a9ad | 347,629 | 347,629 | 35 | 17.1 |
| 2026-12-01 05:26 | Step 3 bundle 2 R1 | reader C | adad88139c287f2a0 | 313,401 | 313,401 | 97 | 16.0 |
| 2026-12-01 05:27 | Step 3 bundle 2 R1 | reader B | ac6ea70303f6702cb | 315,651 | 315,651 | 105 | 17.0 |
| 2026-12-01 05:28 | Step 3 bundle 1 R1 | reader B | a6563439cd6469106 | 359,523 | 359,523 | 104 | 18.0 |
| 2026-12-01 05:29 | Step 3 bundle 2 R1 | reader A | a63ab88b34f4d2ceb | 334,529 | 334,529 | 134 | 18.7 |
| 2026-12-01 05:32 | Step 3 bundle 2 R3 | reader A | a63ab88b34f4d2ceb | 392,881 | 58,352 | 13 | 2.1 |
| 2026-12-01 05:32 | Step 3 bundle 2 R3 | reader B | ac6ea70303f6702cb | 376,110 | 60,459 | 13 | 2.1 |
| 2026-12-01 05:32 | Step 3 bundle 2 R3 | reader C | adad88139c287f2a0 | 376,993 | 63,592 | 14 | 2.5 |
| 2026-12-01 05:33 | Step 3 bundle 1 R1 | reader C | a08c6bed56a7a8cdb | 336,160 | 336,160 | 109 | 22.8 |
| 2026-12-01 05:34 | Step 3 bundle 1 R1 | reader A | a1af7bdd063f1cf84 | 373,447 | 373,447 | 118 | 23.6 |
| 2026-12-01 05:38 | Step 3 bundle 1 R3 | reader C | a08c6bed56a7a8cdb | 406,165 | 70,005 | 14 | 2.9 |
| 2026-12-01 05:38 | Step 3 bundle 1 R3 | reader B | a6563439cd6469106 | 432,791 | 73,268 | 15 | 3.0 |
| 2026-12-01 05:38 | Step 3 bundle 1 R3 | reader A | a1af7bdd063f1cf84 | 443,820 | 70,373 | 14 | 3.1 |
| 2026-12-01 05:44 | Step 3 bundle 3 R1 | reader B | a3deff907c5790211 | 330,054 | 330,054 | 97 | 15.8 |
| 2026-12-01 05:45 | Step 3 bundle 3 R1 | reader C | a03f5312d883b0e69 | 351,680 | 351,680 | 119 | 17.3 |
| 2026-12-01 05:48 | Step 3 bundle 3 R1 | reader A | a59a1569a39bc1965 | 339,194 | 339,194 | 104 | 19.9 |
| 2026-12-01 05:48 | Step 3 bundle 2 merge | merge writer | ad5748bac85024830 | 260,496 | 260,496 | 25 | 15.6 |
| 2026-12-01 05:51 | Step 3 bundle 1 merge | merge writer | a7a465a1362bb658e | 242,734 | 242,734 | 26 | 12.5 |
| 2026-12-01 05:51 | Step 3 bundle 3 R3 | reader A | a59a1569a39bc1965 | 406,762 | 67,568 | 15 | 2.7 |
| 2026-12-01 05:51 | Step 3 bundle 3 R3 | reader C | a03f5312d883b0e69 | 422,032 | 70,352 | 17 | 2.9 |
| 2026-12-01 05:51 | Step 3 bundle 3 R3 | reader B | a3deff907c5790211 | 400,198 | 70,144 | 16 | 3.0 |
| 2026-12-01 05:54 | Step 3 bundle 4 R1 | reader B | accf3fbbe3f30f3f6 | 328,904 | 328,904 | 103 | 18.4 |
| 2026-12-01 05:59 | Step 3 bundle 4 R1 | reader C | a9b67d98d2cd75b77 | 352,834 | 352,834 | 120 | 24.1 |
| 2026-12-01 06:00 | Step 3 bundle 4 R1 | reader A | a583540e8c085ad78 | 336,591 | 336,591 | 121 | 24.9 |
| 2026-12-01 06:01 | Step 3 bundle 4 repair | reader B | accf3fbbe3f30f3f6 | 332,077 | 3,173 | 4 | 0.4 |
| 2026-12-01 06:04 | Step 3 bundle 4 R3 | reader B | accf3fbbe3f30f3f6 | 404,278 | 72,201 | 17 | 2.9 |
| 2026-12-01 06:04 | Step 3 bundle 4 R3 | reader A | a583540e8c085ad78 | 401,868 | 65,277 | 13 | 3.0 |
| 2026-12-01 06:05 | Step 3 bundle 4 R3 | reader C | a9b67d98d2cd75b77 | 424,154 | 71,320 | 15 | 3.3 |
| 2026-12-01 06:06 | Step 3 bundle 3 merge | merge writer | afdcd13f6f4c8c737 | 245,033 | 245,033 | 35 | 13.2 |
| 2026-12-01 06:09 | Step 3 bundle 5 R1 | reader A | a0ec87d1191fbca81 | 326,313 | 326,313 | 113 | 15.1 |
| 2026-12-01 06:09 | Step 3 bundle 5 R1 | reader B | aeb7aab8e911d4c71 | 316,586 | 316,586 | 104 | 15.4 |
| 2026-12-01 06:11 | Step 3 bundle 5 R1 | reader C | ab3c8123174343d2c | 331,398 | 331,398 | 105 | 16.8 |
| 2026-12-01 06:13 | Step 3 bundle 5 R3 | reader A | a0ec87d1191fbca81 | 381,772 | 55,459 | 13 | 2.1 |
| 2026-12-01 06:14 | Step 3 bundle 5 R3 | reader B | aeb7aab8e911d4c71 | 380,860 | 64,274 | 16 | 2.5 |
| 2026-12-01 06:14 | Step 3 bundle 5 R3 | reader C | ab3c8123174343d2c | 394,861 | 63,463 | 16 | 2.7 |
| 2026-12-01 06:19 | Step 3 bundle 4 merge | merge writer | acf83eb3e0439b7cb | 252,583 | 252,583 | 29 | 12.5 |
| 2026-12-01 06:25 | Step 3 bundle 6 R1 | reader A | a7fae6aeff16e6331 | 459,829 | 459,829 | 89 | 16.1 |
| 2026-12-01 06:28 | Step 3 bundle 6 R1 | reader C | ac413634c94649e78 | 444,616 | 444,616 | 104 | 18.8 |
| 2026-12-01 06:28 | Step 3 bundle 6 R1 | reader B | ae2ee28634d93a494 | 485,220 | 485,220 | 99 | 18.8 |
| 2026-12-01 06:29 | Step 3 bundle 5 merge | merge writer | a1b78cf87565da67c | 246,565 | 246,565 | 29 | 14.3 |
| 2026-12-01 06:31 | Step 3 bundle 6 R3 | reader A | a7fae6aeff16e6331 | 519,394 | 59,565 | 15 | 2.0 |
| 2026-12-01 06:31 | Step 3 bundle 6 R3 | reader C | ac413634c94649e78 | 500,883 | 56,267 | 12 | 2.1 |
| 2026-12-01 06:31 | Step 3 bundle 6 R3 | reader B | ae2ee28634d93a494 | 544,823 | 59,603 | 13 | 2.3 |
| 2026-12-01 06:46 | Step 3 bundle 6 merge | merge writer | a3fd432647504bc3a | 250,255 | 250,255 | 35 | 13.3 |
| 2026-12-01 06:46 | Step 3 bundle 7 R1 | reader C | a70665d445a041d62 | 347,950 | 347,950 | 113 | 17.4 |
| 2026-12-01 06:48 | Step 3 bundle 7 R1 | reader A | a4a1d22236ce8a16e | 328,061 | 328,061 | 103 | 19.2 |
| 2026-12-01 06:50 | Step 3 bundle 7 R1 | reader B | a8a0eec1180a32253 | 341,229 | 341,229 | 109 | 21.5 |
| 2026-12-01 06:53 | Step 3 bundle 7 R3 | reader A | a4a1d22236ce8a16e | 395,028 | 66,967 | 16 | 2.5 |
| 2026-12-01 06:54 | Step 3 bundle 7 R3 | reader C | a70665d445a041d62 | 412,387 | 64,437 | 15 | 2.9 |
| 2026-12-01 06:54 | Step 3 bundle 7 R3 | reader B | a8a0eec1180a32253 | 406,555 | 65,326 | 15 | 2.9 |
| 2026-12-01 07:09 | Step 3 bundle 7 merge | merge writer | ad09d1bdee82f1c8e | 257,401 | 257,401 | 35 | 14.4 |
| 2026-12-01 07:21 | Step 3B R1 | reader A | a883ca189ceb1b047 | 450,167 | 450,167 | 48 | 11.3 |
| 2026-12-01 07:22 | Step 3B R1 | reader C | adf8323942f70163d | 454,686 | 454,686 | 44 | 12.2 |
| 2026-12-01 07:24 | Step 3B R1 | reader B | ae8ea21dfa451f1b1 | 474,642 | 474,642 | 65 | 13.3 |
| 2026-12-01 07:26 | Step 3B R3 | reader A | a883ca189ceb1b047 | 539,820 | 89,653 | 13 | 2.7 |
| 2026-12-01 07:27 | Step 3B R3 | reader C | adf8323942f70163d | 544,903 | 90,217 | 15 | 3.0 |
| 2026-12-01 07:27 | Step 3B R3 | reader B | ae8ea21dfa451f1b1 | 559,970 | 85,328 | 14 | 3.1 |
| 2026-12-01 07:42 | Step 3B merge | merge writer | acde740e72abfcdfd | 293,759 | 293,759 | 31 | 14.3 |
| 2026-12-01 08:01 | Phase 2 R1 | reader A | ac3aad24703bf2fe7 | 524,243 | 524,243 | 78 | 14.8 |
| 2026-12-01 08:03 | Phase 2 R1 | reader C | a0a38c9895adc85fe | 534,831 | 534,831 | 75 | 17.3 |
| 2026-12-01 08:04 | Phase 2 R1 | reader B | ac4c8155f817553cf | 552,855 | 552,855 | 74 | 18.0 |
| 2026-12-01 08:05 | Phase 2 repair | reader C | a0a38c9895adc85fe | 536,980 | 2,149 | 3 | 0.3 |
| 2026-12-01 08:07 | Phase 2 R3 | reader C | a0a38c9895adc85fe | 585,580 | 48,600 | 8 | 1.4 |
| 2026-12-01 08:08 | Phase 2 R3 | reader B | ac4c8155f817553cf | 626,748 | 73,893 | 14 | 2.2 |
| 2026-12-01 08:08 | Phase 2 R3 | reader A | ac3aad24703bf2fe7 | 599,538 | 75,295 | 14 | 2.4 |
| 2026-12-01 08:17 | Phase 2 merge | merge writer | a183daa74f7cc049d | 200,021 | 200,021 | 20 | 8.0 |
| 2026-12-01 08:30 | Phase 3 R1 | reader A | a878dd572e445fad2 | 494,976 | 494,976 | 58 | 11.3 |
| 2026-12-01 08:32 | Phase 3 R1 | reader C | a69c40a587829e447 | 521,757 | 521,757 | 57 | 13.6 |
| 2026-12-01 08:33 | Phase 3 R1 | reader B | a833b4d981515fea0 | 517,291 | 517,291 | 61 | 14.7 |
| 2026-12-01 08:36 | Phase 3 R3 | reader A | a878dd572e445fad2 | 572,182 | 77,206 | 13 | 2.3 |
| 2026-12-01 08:36 | Phase 3 R3 | reader C | a69c40a587829e447 | 595,078 | 73,321 | 13 | 2.4 |
| 2026-12-01 08:36 | Phase 3 R3 | reader B | a833b4d981515fea0 | 591,811 | 74,520 | 12 | 2.4 |
| 2026-12-01 08:50 | Phase 3 merge | merge writer | a024bdbd5ca0a30aa | 252,242 | 252,242 | 29 | 12.6 |
| 2026-12-01 09:06 | Phase 4 R1 | reader B | a094eff8c1a3691ce | 527,561 | 527,561 | 76 | 14.0 |
| 2026-12-01 09:07 | Phase 4 R1 | reader C | a390bf8af2c670cd8 | 534,143 | 534,143 | 78 | 15.1 |
| 2026-12-01 09:09 | Phase 4 R1 | reader A | a9805b7546efd8dae | 563,976 | 563,976 | 131 | 17.1 |
| 2026-12-01 09:11 | Phase 4 R3 | reader A | a9805b7546efd8dae | 627,831 | 63,855 | 10 | 1.6 |
| 2026-12-01 09:12 | Phase 4 R3 | reader C | a390bf8af2c670cd8 | 611,713 | 77,570 | 12 | 2.1 |
| 2026-12-01 09:12 | Phase 4 R3 | reader B | a094eff8c1a3691ce | 609,093 | 81,532 | 13 | 2.3 |
| 2026-12-01 09:25 | Phase 4 merge | merge writer | a5ee1354ff9adebc3 | 268,294 | 268,294 | 55 | 12.2 |
| 2026-12-01 09:43 | Phase 5 R1 | reader C | a97a0fad0a012f537 | 551,055 | 551,055 | 91 | 15.5 |
| 2026-12-01 09:46 | Phase 5 R1 | reader A | a9bb6d03477c99b69 | 576,408 | 576,408 | 119 | 19.2 |
| 2026-12-01 09:48 | Phase 5 R1 | reader B | ab1b3affde70b5a4f | 618,252 | 618,252 | 131 | 20.3 |
| 2026-12-01 09:51 | Phase 5 R3 | reader A | a9bb6d03477c99b69 | 639,058 | 62,650 | 12 | 2.0 |
| 2026-12-01 09:51 | Phase 5 R3 | reader C | a97a0fad0a012f537 | 614,699 | 63,644 | 12 | 2.1 |
| 2026-12-01 09:51 | Phase 5 R3 | reader B | ab1b3affde70b5a4f | 684,130 | 65,878 | 11 | 2.1 |
| 2026-12-01 10:03 | Phase 5 merge | merge writer | a761b6bbfdf71fe4c | 239,930 | 239,930 | 28 | 10.4 |
| 2026-12-01 10:21 | Phase 6 R1 | reader B | acbc71f391d9c09f9 | 585,136 | 585,136 | 101 | 17.5 |
| 2026-12-01 10:22 | Phase 6 R1 | reader C | aa82a5a560437d732 | 595,185 | 595,185 | 105 | 18.3 |
| 2026-12-01 10:23 | Phase 6 R1 | reader A | a6fa911db22c13832 | 616,747 | 616,747 | 118 | 19.0 |
| 2026-12-01 10:25 | Phase 6 R3 | reader B | acbc71f391d9c09f9 | 650,333 | 65,197 | 11 | 1.8 |
| 2026-12-01 10:25 | Phase 6 R3 | reader A | a6fa911db22c13832 | 683,201 | 66,454 | 12 | 2.1 |
| 2026-12-01 10:25 | Phase 6 R3 | reader C | aa82a5a560437d732 | 663,342 | 68,157 | 13 | 1.9 |
| 2026-12-01 10:36 | Phase 6 merge | merge writer | a23459e5c1160fec8 | 235,102 | 235,102 | 22 | 10.3 |
| 2026-12-01 10:55 | Phase 7 R1 | reader B | aa8cf920f1b465b16 | 619,113 | 619,113 | 141 | 17.8 |
| 2026-12-01 10:56 | Phase 7 R1 | reader C | a802dbcfdeac4c2a7 | 629,170 | 629,170 | 152 | 19.1 |
| 2026-12-01 10:57 | Phase 7 R1 | reader A | a6ececdcdbb59c6c5 | 637,302 | 637,302 | 137 | 19.4 |
| 2026-12-01 10:59 | Phase 7 R3 | reader B | aa8cf920f1b465b16 | 687,452 | 68,339 | 11 | 2.2 |
| 2026-12-01 10:59 | Phase 7 R3 | reader C | a802dbcfdeac4c2a7 | 724,532 | 95,362 | 17 | 2.2 |
| 2026-12-01 10:59 | Phase 7 R3 | reader A | a6ececdcdbb59c6c5 | 735,776 | 98,474 | 19 | 2.6 |
| 2026-12-01 11:14 | Phase 7 merge | merge writer | af3126becda2d2103 | 292,202 | 292,202 | 31 | 13.7 |
| 2026-12-01 11:29 | Phase 8 R1 | reader C | a432d2afc0fa9c9ab | 596,396 | 596,396 | 92 | 14.0 |
| 2026-12-01 11:31 | Phase 8 R1 | reader B | a4e9baebe77816560 | 616,863 | 616,863 | 116 | 15.8 |
| 2026-12-01 11:33 | Phase 8 R1 | reader A | ac3073217e9dad663 | 621,822 | 621,822 | 97 | 17.9 |
| 2026-12-01 11:35 | Phase 8 R3 | reader B | a4e9baebe77816560 | 680,301 | 63,438 | 11 | 1.7 |
| 2026-12-01 11:35 | Phase 8 R3 | reader C | a432d2afc0fa9c9ab | 682,072 | 85,676 | 13 | 1.9 |
| 2026-12-01 11:35 | Phase 8 R3 | reader A | ac3073217e9dad663 | 690,508 | 68,686 | 12 | 1.9 |
| 2026-12-01 11:46 | Phase 8 merge | merge writer | a6fafbad257e0cc5b | 242,512 | 242,512 | 29 | 10.3 |
| 2026-12-01 12:01 | Phase 9 R1 | reader B | a5b60365877e294c5 | 612,293 | 612,293 | 112 | 14.4 |
| 2026-12-01 12:01 | Phase 9 R1 | reader A | abdbed207cc3b4b72 | 629,475 | 629,475 | 108 | 14.4 |
| 2026-12-01 12:02 | Phase 9 R1 | reader C | afa7b80c5017b98b9 | 616,847 | 616,847 | 111 | 15.2 |
| 2026-12-01 12:03 | Phase 9 R2 repair | reader A | abdbed207cc3b4b72 | 631,086 | 1,611 | 2 | 0.3 |
| 2026-12-01 12:04 | Phase 9 R3 | reader A | abdbed207cc3b4b72 | 689,550 | 58,464 | 10 | 1.9 |
| 2026-12-01 12:05 | Phase 9 R3 | reader B | a5b60365877e294c5 | 696,416 | 84,123 | 17 | 1.8 |
| 2026-12-01 12:05 | Phase 9 R3 | reader C | afa7b80c5017b98b9 | 701,298 | 84,451 | 16 | 2.1 |
| 2026-12-01 12:17 | Phase 9 merge | merge writer | a697bfeb976b1bcdc | 252,173 | 252,173 | 51 | 10.4 |
| 2026-12-01 12:48 | 10A u1 R1 | reader A | adf5c5fbabae7399d | 474,416 | 474,416 | 58 | 11.1 |
| 2026-12-01 12:49 | 10A u3 R1 | reader C | a276a58335ce410d9 | 484,027 | 484,027 | 78 | 11.3 |
| 2026-12-01 12:49 | 10A u1 R1 | reader B | ae804427cc87d67e3 | 486,273 | 486,273 | 64 | 11.6 |
| 2026-12-01 12:49 | 10A u3 R1 | reader B | a35063ec69e8e9601 | 493,763 | 493,763 | 68 | 11.7 |
| 2026-12-01 12:50 | 10A u6 R1 | reader B | a10a7e020da689e52 | 517,836 | 517,836 | 82 | 11.8 |
| 2026-12-01 12:50 | 10A u1 R1 | reader C | a5ac96d55c0dbb8ae | 482,292 | 482,292 | 63 | 12.8 |
| 2026-12-01 12:50 | 10A u5 R1 | reader A | ae5be333d5ac7c9b1 | 570,213 | 570,213 | 89 | 12.0 |
| 2026-12-01 12:50 | 10A u6 R1 | reader A | aae4df5d17447571a | 522,781 | 522,781 | 70 | 12.0 |
| 2026-12-01 12:50 | 10A u6 R1 | reader C | a3cc9feb4356c98ca | 514,766 | 514,766 | 71 | 12.2 |
| 2026-12-01 12:51 | 10A u4 R1 | reader C | ac564f91acee822d7 | 519,025 | 519,025 | 74 | 12.6 |
| 2026-12-01 12:51 | 10A u3 R1 | reader A | a7f69b87cac630236 | 513,431 | 513,431 | 96 | 13.4 |
| 2026-12-01 12:51 | 10A u2 R1 | reader C | aa2b68d8c722c23c9 | 556,356 | 556,356 | 90 | 13.5 |
| 2026-12-01 12:51 | 10A u1 R2 repair | reader C | a5ac96d55c0dbb8ae | 483,403 | 1,111 | 2 | 0.2 |
| 2026-12-01 12:51 | 10A u2 R1 | reader B | a25213b05ac0506ed | 531,494 | 531,494 | 90 | 13.5 |
| 2026-12-01 12:52 | 10A u3 R2 repair | reader B | a35063ec69e8e9601 | 494,808 | 1,045 | 2 | 0.2 |
| 2026-12-01 12:52 | 10A u4 R1 | reader B | a362f01d61ef3f4fa | 532,852 | 532,852 | 74 | 13.5 |
| 2026-12-01 12:52 | 10A u7 R1 | reader A | a1174f87114b13989 | 502,724 | 502,724 | 65 | 12.9 |
| 2026-12-01 12:52 | 10A u4 R1 | reader A | af32515222da3fd57 | 525,764 | 525,764 | 62 | 13.7 |
| 2026-12-01 12:52 | 10A u5 R1 | reader B | a7083705007916633 | 556,448 | 556,448 | 77 | 13.8 |
| 2026-12-01 12:52 | 10A u6 R3 | reader B | a10a7e020da689e52 | 563,095 | 45,259 | 7 | 1.4 |
| 2026-12-01 12:52 | 10A u4 R2 repair | reader C | ac564f91acee822d7 | 519,946 | 921 | 2 | 0.1 |
| 2026-12-01 12:53 | 10A u6 R3 | reader C | a3cc9feb4356c98ca | 566,344 | 51,578 | 10 | 1.9 |
| 2026-12-01 12:53 | 10A u6 R3 | reader A | aae4df5d17447571a | 576,912 | 54,131 | 9 | 1.7 |
| 2026-12-01 12:53 | 10A u2 R1 | reader A | ad0f54be721d65766 | 547,352 | 547,352 | 84 | 15.2 |
| 2026-12-01 12:53 | 10A u7 R1 | reader B | adebb6a562825fce8 | 526,278 | 526,278 | 105 | 13.8 |
| 2026-12-01 12:54 | 10A u5 R1 | reader C | a6750156eb41714fa | 562,866 | 562,866 | 72 | 15.0 |
| 2026-12-01 12:54 | 10A u1 R3 | reader B | ae804427cc87d67e3 | 539,223 | 52,950 | 8 | 1.9 |
| 2026-12-01 12:54 | 10A u1 R3 | reader A | adf5c5fbabae7399d | 529,902 | 55,486 | 9 | 1.9 |
| 2026-12-01 12:54 | 10A u1 R3 | reader C | a5ac96d55c0dbb8ae | 532,160 | 48,757 | 8 | 1.6 |
| 2026-12-01 12:54 | 10A u3 R3 | reader B | a35063ec69e8e9601 | 544,084 | 49,276 | 9 | 2.1 |
| 2026-12-01 12:54 | 10A u3 R3 | reader C | a276a58335ce410d9 | 534,039 | 50,012 | 7 | 1.7 |
| 2026-12-01 12:54 | 10A u3 R3 | reader A | a7f69b87cac630236 | 566,827 | 53,396 | 9 | 2.0 |
| 2026-12-01 12:55 | 10A u5 R2 repair | reader C | a6750156eb41714fa | 563,893 | 1,027 | 2 | 0.2 |
| 2026-12-01 12:55 | 10A u2 R3 | reader B | a25213b05ac0506ed | 592,720 | 61,226 | 8 | 1.5 |
| 2026-12-01 12:55 | 10A u4 R3 | reader B | a362f01d61ef3f4fa | 579,776 | 46,924 | 7 | 1.6 |
| 2026-12-01 12:55 | 10A u4 R3 | reader C | ac564f91acee822d7 | 575,242 | 55,296 | 11 | 1.7 |
| 2026-12-01 12:56 | 10A u2 R3 | reader C | aa2b68d8c722c23c9 | 630,565 | 74,209 | 9 | 2.0 |
| 2026-12-01 12:56 | 10A u2 R3 | reader A | ad0f54be721d65766 | 614,739 | 67,387 | 9 | 2.0 |
| 2026-12-01 12:56 | 10A u4 R3 | reader A | af32515222da3fd57 | 578,877 | 53,113 | 9 | 2.0 |
| 2026-12-01 12:56 | 10A u5 R3 | reader C | a6750156eb41714fa | 629,022 | 65,129 | 10 | 1.8 |
| 2026-12-01 12:57 | 10A u5 R3 | reader A | ae5be333d5ac7c9b1 | 635,398 | 65,185 | 8 | 1.6 |
| 2026-12-01 12:57 | 10A u5 R3 | reader B | a7083705007916633 | 622,622 | 66,174 | 8 | 1.6 |
| 2026-12-01 12:58 | 10A u8 R1 | reader A | a1a1ed23e51533c22 | 513,210 | 513,210 | 64 | 9.4 |
| 2026-12-01 13:01 | 10A u8 R1 | reader C | aa39eae15b421d920 | 529,321 | 529,321 | 71 | 11.8 |
| 2026-12-01 13:02 | 10A u7 R1 | reader C | aa7e6cbe34b0314ad | 501,399 | 501,399 | 71 | 13.0 |
| 2026-12-01 13:02 | 10A u9 R1 | reader A | aaa1abb744cde884b | 499,002 | 499,002 | 75 | 11.9 |
| 2026-12-01 13:02 | 10A u9 R1 | reader B | a18eab24df53cf411 | 502,389 | 502,389 | 64 | 11.7 |
| 2026-12-01 13:02 | 10A u8 R1 | reader B | a28ac2ed9ca4a70f8 | 562,421 | 562,421 | 89 | 13.0 |
| 2026-12-01 13:03 | 10A u9 R1 | reader C | a40764ee4fa445fe9 | 512,155 | 512,155 | 73 | 12.2 |
| 2026-12-01 13:03 | 10A u7 R3 | reader C | aa7e6cbe34b0314ad | 558,502 | 57,103 | 8 | 2.0 |
| 2026-12-01 13:03 | 10A u6 merge | merge writer | aa84e8d3c98426d77 | 208,107 | 208,107 | 26 | 9.8 |
| 2026-12-01 13:05 | 10A u7 R3 | reader B | adebb6a562825fce8 | 582,268 | 55,990 | 9 | 1.6 |
| 2026-12-01 13:05 | 10A u7 R3 | reader A | a1174f87114b13989 | 566,549 | 63,825 | 9 | 2.2 |
| 2026-12-01 13:05 | 10A u8 R3 | reader C | aa39eae15b421d920 | 581,636 | 52,315 | 9 | 1.6 |
| 2026-12-01 13:05 | 10A u8 R3 | reader A | a1a1ed23e51533c22 | 566,904 | 53,694 | 10 | 1.6 |
| 2026-12-01 13:05 | 10A u8 R3 | reader B | a28ac2ed9ca4a70f8 | 606,153 | 43,732 | 8 | 1.5 |
| 2026-12-01 13:05 | 10A u3 merge | merge writer | a75fc3800eaa707b7 | 207,054 | 207,054 | 21 | 9.3 |
| 2026-12-01 13:05 | 10A u9 R3 | reader A | aaa1abb744cde884b | 550,208 | 51,206 | 9 | 1.4 |
| 2026-12-01 13:05 | 10A u9 R3 | reader B | a18eab24df53cf411 | 551,574 | 49,185 | 13 | 1.7 |
| 2026-12-01 13:05 | 10A u9 R3 | reader C | a40764ee4fa445fe9 | 555,989 | 43,834 | 7 | 1.6 |
| 2026-12-01 13:05 | 10A u1 merge | merge writer | ad883fff32d6e8981 | 220,624 | 220,624 | 49 | 9.9 |
| 2026-12-01 13:05 | 10A u5 merge | merge writer | a7eb1b6b5e8e57b8c | 215,563 | 215,563 | 22 | 7.9 |
| 2026-12-01 13:05 | 10A u2 merge | merge writer | a077dc70474901da7 | 230,111 | 230,111 | 25 | 8.7 |
| 2026-12-01 13:07 | 10A u4 merge | merge writer | ab3638101a437662c | 204,574 | 204,574 | 26 | 9.1 |
| 2026-12-01 13:14 | 10A u8 merge | merge writer | a6bd144f262408e22 | 202,001 | 202,001 | 34 | 8.5 |
| 2026-12-01 13:14 | 10A u7 merge | merge writer | ac4637519a8a4277d | 212,372 | 212,372 | 26 | 9.1 |
| 2026-12-01 13:14 | 10A u9 merge | merge writer | a19a1d317896169f6 | 193,532 | 193,532 | 20 | 8.7 |
| 2026-12-02 05:21 | 10B-A R1 | reader A | a029ffcced311bcab | 393,176 | 393,176 | 70 | 11.3 |
| 2026-12-02 05:21 | 10B-A R1 | reader B | ac44ba588ebecc298 | 403,356 | 403,356 | 81 | 11.9 |
| 2026-12-02 05:23 | 10B-A R1 | reader C | a3046a3255c7e3fd5 | 408,694 | 408,694 | 83 | 13.2 |
| 2026-12-02 05:24 | 10B-A R3 | reader C | a3046a3255c7e3fd5 | 471,371 | 62,677 | 11 | 1.8 |
| 2026-12-02 05:25 | 10B-A R3 | reader A | a029ffcced311bcab | 460,654 | 67,478 | 14 | 1.7 |
| 2026-12-02 05:25 | 10B-A R3 | reader B | ac44ba588ebecc298 | 465,003 | 61,647 | 10 | 1.9 |
| 2026-12-02 05:33 | 10B-1 R1 | reader C | aafd401b80d0324ee | 583,460 | 583,460 | 55 | 25.9 |
| 2026-12-02 05:33 | 10B-1 R1 | reader A | af478a8c135ab5cdd | 582,728 | 582,728 | 53 | 25.9 |
| 2026-12-02 05:36 | 10B-A merge | merge writer | a1b897539efacdcbf | 224,888 | 224,888 | 31 | 9.4 |
| 2026-12-02 05:37 | 10B-1 R1 | reader B | a5dce63d858782012 | 619,713 | 619,713 | 60 | 29.4 |
| 2026-12-02 05:40 | 10B-1 R3 | reader C | aafd401b80d0324ee | 722,006 | 138,546 | 21 | 3.1 |
| 2026-12-02 05:40 | 10B-1 R3 | reader A | af478a8c135ab5cdd | 732,217 | 149,489 | 25 | 3.3 |
| 2026-12-02 05:41 | 10B-1 R3 | reader B | a5dce63d858782012 | 772,079 | 152,366 | 26 | 3.9 |
| 2026-12-02 06:01 | 10B-1 merge | merge writer | af9a9cabdf8662659 | 413,360 | 413,360 | 36 | 18.9 |
| 2026-12-02 06:19 | Phase 10 (10B-2) R1 | reader B | a8c7a1747b420c0b8 | 478,111 | 478,111 | 125 | 17.3 |
| 2026-12-02 06:23 | Phase 10 (10B-2) R1 | reader A | a3d55c25920caac54 | 508,451 | 508,451 | 159 | 21.0 |
| 2026-12-02 06:24 | Phase 10 (10B-2) R1 | reader C | aa509cd9d4b1dee72 | 512,995 | 512,995 | 120 | 21.8 |
| 2026-12-02 06:25 | Phase 10 (10B-2) R2 repair | reader C | aa509cd9d4b1dee72 | 516,021 | 3,026 | 3 | 0.7 |
| 2026-12-02 06:27 | Phase 10 (10B-2) R3 | reader A | a3d55c25920caac54 | 596,225 | 87,774 | 16 | 2.2 |
| 2026-12-02 06:27 | Phase 10 (10B-2) R3 | reader C | aa509cd9d4b1dee72 | 596,047 | 80,026 | 16 | 2.6 |
| 2026-12-02 06:28 | Phase 10 (10B-2) R3 | reader B | a8c7a1747b420c0b8 | 593,865 | 115,754 | 24 | 2.9 |
| 2026-12-02 06:59 | Phase 10 merge | merge writer | a2958316f36dd587d | 307,322 | 307,322 | 41 | 30.5 |
| 2026-12-02 07:11 | Step 5 A3 R1 | reader A | a0632a85c6f0a4faa | 331,288 | 331,288 | 57 | 10.2 |
| 2026-12-02 07:11 | Step 5 A2 R1 | reader C | ae4165d45b6062526 | 314,844 | 314,844 | 47 | 10.6 |
| 2026-12-02 07:12 | Step 5 A3 R1 | reader B | aa77f7dc5a458374c | 331,538 | 331,538 | 61 | 10.8 |
| 2026-12-02 07:12 | Step 5 A1 R1 | reader B | a929a66b653b3a39b | 369,819 | 369,819 | 61 | 11.3 |
| 2026-12-02 07:12 | Step 5 A1 R1 | reader C | a61f78610132bc984 | 373,425 | 373,425 | 55 | 11.4 |
| 2026-12-02 07:13 | Step 5 A2 R1 | reader A | a405ca1b95e3a906f | 328,365 | 328,365 | 56 | 12.2 |
| 2026-12-02 07:13 | Step 5 A2 R1 | reader B | a37a5d098df8d58ab | 325,167 | 325,167 | 49 | 12.2 |
| 2026-12-02 07:13 | Step 5 A1 R1 | reader A | abf50081242b70ac9 | 386,402 | 386,402 | 65 | 12.4 |
| 2026-12-02 07:14 | Step 5 A3 R1 | reader C | ad1e2c4cfeb6c4c4a | 355,480 | 355,480 | 61 | 13.2 |
| 2026-12-02 07:15 | Step 5 A2 R3 | reader B | a37a5d098df8d58ab | 379,992 | 54,825 | 7 | 2.0 |
| 2026-12-02 07:15 | Step 5 A2 R3 | reader A | a405ca1b95e3a906f | 398,873 | 70,508 | 13 | 2.3 |
| 2026-12-02 07:16 | Step 5 A2 R3 | reader C | ae4165d45b6062526 | 388,528 | 73,684 | 12 | 2.0 |
| 2026-12-02 07:16 | Step 5 A1 R3 | reader A | abf50081242b70ac9 | 453,527 | 67,125 | 15 | 2.4 |
| 2026-12-02 07:16 | Step 5 A1 R3 | reader C | a61f78610132bc984 | 440,990 | 67,565 | 11 | 2.1 |
| 2026-12-02 07:16 | Step 5 A1 R3 | reader B | a929a66b653b3a39b | 439,153 | 69,334 | 12 | 2.2 |
| 2026-12-02 07:17 | Step 5 A3 R3 | reader A | a0632a85c6f0a4faa | 388,831 | 57,543 | 9 | 1.9 |
| 2026-12-02 07:17 | Step 5 A3 R3 | reader B | aa77f7dc5a458374c | 394,758 | 63,220 | 13 | 2.0 |
| 2026-12-02 07:17 | Step 5 A3 R3 | reader C | ad1e2c4cfeb6c4c4a | 410,289 | 54,809 | 9 | 2.2 |
| 2026-12-02 07:29 | Step 5 A2 merge | merge writer | a3c1d61d8784dbfe0 | 225,127 | 225,127 | 22 | 10.0 |
| 2026-12-02 07:29 | Step 5 A3 merge | merge writer | a811a9c00487c4b56 | 208,471 | 208,471 | 20 | 9.2 |
| 2026-12-02 07:29 | Step 5 A1 merge | merge writer | a6737e36dbf38eb31 | 227,166 | 227,166 | 27 | 10.2 |
| 2026-12-02 07:46 | Step 5 A4 R1 | reader C | a3f6d737478624144 | 391,822 | 391,822 | 106 | 16.4 |
| 2026-12-02 07:47 | Step 5 A4 R1 | reader A | a345aa7e05f558a1f | 402,154 | 402,154 | 101 | 17.7 |
| 2026-12-02 07:48 | Step 5 A4 R1 | reader B | af7fe7476a724af68 | 396,350 | 396,350 | 110 | 18.0 |
| 2026-12-02 07:50 | Step 5 A4 R3 | reader B | af7fe7476a724af68 | 474,152 | 77,802 | 14 | 2.3 |
| 2026-12-02 07:50 | Step 5 A4 R3 | reader C | a3f6d737478624144 | 474,658 | 82,836 | 13 | 2.3 |
| 2026-12-02 07:50 | Step 5 A4 R3 | reader A | a345aa7e05f558a1f | 486,335 | 84,181 | 14 | 2.4 |
| 2026-12-02 08:01 | Step 5 A4 merge | merge writer | a449e3a49e1b02760 | 247,611 | 247,611 | 26 | 9.4 |
| 2026-12-02 08:20 | Step 5 B R1 | reader A | afa243075fbf71e90 | 342,876 | 342,876 | 104 | 18.1 |
| 2026-12-02 08:21 | Step 5 B R1 | reader C | aef51711ed4009ba6 | 348,460 | 348,460 | 93 | 19.2 |
| 2026-12-02 08:23 | Step 5 B R1 | reader B | ad53fb367b664dd34 | 392,378 | 392,378 | 179 | 21.3 |
| 2026-12-02 08:26 | Step 5 B R2 repair + R3 | reader A | afa243075fbf71e90 | 407,414 | 64,538 | 14 | 2.5 |
| 2026-12-02 08:26 | Step 5 B R3 | reader B | ad53fb367b664dd34 | 466,766 | 74,388 | 12 | 1.9 |
| 2026-12-02 08:27 | Step 5 B R3 | reader C | aef51711ed4009ba6 | 424,423 | 75,963 | 12 | 2.6 |
| 2026-12-02 08:39 | Step 5 B merge | merge writer | af45a0cbc3152e269 | 241,294 | 241,294 | 45 | 11.5 |
| 2026-12-02 08:51 | Step 6 R1 | reader C | afb2294d0600a4f79 | 421,591 | 421,591 | 116 | 11.3 |
| 2026-12-02 08:52 | Step 6 R1 | reader A | a7919c486535b4ad1 | 427,221 | 427,221 | 109 | 12.2 |
| 2026-12-02 08:52 | Step 6 R1 | reader B | a148add9e032a7e1d | 432,778 | 432,778 | 113 | 12.4 |
| 2026-12-02 08:54 | Step 6 R3 | reader C | afb2294d0600a4f79 | 471,465 | 49,874 | 12 | 1.4 |
| 2026-12-02 08:54 | Step 6 R3 | reader A | a7919c486535b4ad1 | 469,107 | 41,886 | 9 | 1.6 |
| 2026-12-02 08:54 | Step 6 R3 | reader B | a148add9e032a7e1d | 491,769 | 58,991 | 11 | 2.1 |
| 2026-12-02 09:06 | Step 6 merge | merge writer | ad13884b5ac755073 | 209,381 | 209,381 | 52 | 10.0 |
| 2026-12-02 09:22 | Step 7 Q2 R1 | reader B | afbefab93243c3953 | 457,220 | 457,220 | 52 | 13.3 |
| 2026-12-02 09:23 | Step 7 Q1 R1 | reader B | a7a2c7bf2320603da | 512,690 | 512,690 | 61 | 14.3 |
| 2026-12-02 09:23 | Step 7 Q2 R1 | reader C | a2e015a6eeaaed784 | 461,826 | 461,826 | 60 | 14.4 |
| 2026-12-02 09:23 | Step 7 Q2 R1 | reader A | a5c490c2ce4e27dde | 452,968 | 452,968 | 60 | 15.0 |
| 2026-12-02 09:24 | Step 7 Q1 R1 | reader A | adc3f6a058d499151 | 522,407 | 522,407 | 61 | 15.1 |
| 2026-12-02 09:24 | Step 7 Q3 R1 | reader A | a399e32e022fed728 | 510,930 | 510,930 | 60 | 15.3 |
| 2026-12-02 09:24 | Step 7 Q3 R1 | reader B | a6b323d4dedf8f2fe | 521,017 | 521,017 | 61 | 15.9 |
| 2026-12-02 09:25 | Step 7 Q3 R1 | reader C | af4df136f90c5314a | 526,713 | 526,713 | 60 | 16.6 |
| 2026-12-02 09:25 | Step 7 Q1 R1 | reader C | a86d678ffe59a554e | 537,183 | 537,183 | 58 | 17.0 |
| 2026-12-02 09:26 | Step 7 Q2 R2 repair + R3 | reader B | afbefab93243c3953 | 514,040 | 55,412 | 15 | 2.7 |
| 2026-12-02 09:26 | Step 7 Q2 R3 | reader A | a5c490c2ce4e27dde | 515,750 | 62,782 | 12 | 2.1 |
| 2026-12-02 09:27 | Step 7 Q2 R3 | reader C | a2e015a6eeaaed784 | 522,007 | 60,181 | 14 | 2.1 |
| 2026-12-02 09:28 | Step 7 Q3 R2 repair + R3 | reader C | af4df136f90c5314a | 578,892 | 52,179 | 12 | 2.7 |
| 2026-12-02 09:28 | Step 7 Q1 R3 | reader C | a86d678ffe59a554e | 612,694 | 75,511 | 16 | 2.5 |
| 2026-12-02 09:28 | Step 7 Q3 R3 | reader B | a6b323d4dedf8f2fe | 587,823 | 66,806 | 15 | 2.0 |
| 2026-12-02 09:28 | Step 7 Q3 R3 | reader A | a399e32e022fed728 | 572,049 | 61,119 | 13 | 2.2 |
| 2026-12-02 09:29 | Step 7 Q1 R3 | reader A | adc3f6a058d499151 | 602,657 | 80,250 | 16 | 2.5 |
| 2026-12-02 09:29 | Step 7 Q1 R3 | reader B | a7a2c7bf2320603da | 580,450 | 67,760 | 14 | 2.7 |
| 2026-12-02 09:35 | Step 7 Q2 merge | merge writer | a96024f8b40e3ca8c | 209,112 | 209,112 | 29 | 7.3 |
| 2026-12-02 09:40 | Step 7 Q1 merge | merge writer | a6daea4d03aa8dac8 | 243,112 | 243,112 | 38 | 9.9 |
| 2026-12-02 09:40 | Step 7 Q3 merge | merge writer | a395fca729456c7c5 | 237,199 | 237,199 | 23 | 11.1 |
| 2026-12-02 09:47 | Step 7 Q4 R1 | reader C | a2e17cb6329309907 | 347,870 | 347,870 | 30 | 6.4 |
| 2026-12-02 09:50 | Step 7 Q4 R1 | reader B | a0cb33cdaa915885f | 368,010 | 368,010 | 49 | 9.1 |
| 2026-12-02 09:50 | Step 7 Q4 R1 | reader A | af5b0facf890994cf | 362,242 | 362,242 | 39 | 9.5 |
| 2026-12-02 09:53 | Step 7 Q4 R3 | reader A | af5b0facf890994cf | 416,585 | 54,343 | 8 | 2.2 |
| 2026-12-02 09:53 | Step 7 Q4 R3 | reader B | a0cb33cdaa915885f | 423,406 | 55,396 | 9 | 1.9 |
| 2026-12-02 09:53 | Step 7 Q4 R3 | reader C | a2e17cb6329309907 | 404,883 | 57,013 | 9 | 1.9 |
| 2026-12-02 10:05 | Step 7 Q4 merge | merge writer | a261a94b1f0d79bf7 | 235,051 | 235,051 | 47 | 10.8 |
| 2026-12-02 10:18 | Step 8 R2 R1 | reader A | acc717131c7f21cfa | 343,346 | 343,346 | 43 | 9.7 |
| 2026-12-02 10:18 | Step 8 R2 R1 | reader B | a73b2f3748f188660 | 343,575 | 343,575 | 39 | 9.9 |
| 2026-12-02 10:18 | Step 8 R1 R1 | reader B | a4a8cabc3464dd38f | 331,730 | 331,730 | 44 | 10.0 |
| 2026-12-02 10:19 | Step 8 R3 R1 | reader C | a24194cbb7465110c | 398,166 | 398,166 | 47 | 10.7 |
| 2026-12-02 10:19 | Step 8 R3 R1 | reader B | af2318fc19da685fe | 389,729 | 389,729 | 41 | 10.8 |
| 2026-12-02 10:19 | Step 8 R1 R1 | reader C | a39694df7a0087c30 | 334,489 | 334,489 | 40 | 11.0 |
| 2026-12-02 10:20 | Step 8 R3 R1 | reader A | a4f4ef230a8622e48 | 405,460 | 405,460 | 43 | 12.3 |
| 2026-12-02 10:21 | Step 8 R1 R1 | reader A | aa0dbdec9d2f9c329 | 342,567 | 342,567 | 41 | 12.7 |
| 2026-12-02 10:21 | Step 8 R1 R2 repair | reader A | aa0dbdec9d2f9c329 | 344,289 | 1,722 | 2 | 0.5 |
| 2026-12-02 10:22 | Step 8 R2 R1 | reader C | ac95fc1f8c4cd9804 | 369,847 | 369,847 | 47 | 14.0 |
| 2026-12-02 10:22 | Step 8 R3 R3 | reader B | af2318fc19da685fe | 444,468 | 54,739 | 10 | 1.7 |
| 2026-12-02 10:22 | Step 8 R3 R3 | reader C | a24194cbb7465110c | 454,034 | 55,868 | 12 | 2.1 |
| 2026-12-02 10:22 | Step 8 R3 R3 | reader A | a4f4ef230a8622e48 | 464,572 | 59,112 | 12 | 2.5 |
| 2026-12-02 10:23 | Step 8 R1 R3 | reader A | aa0dbdec9d2f9c329 | 393,461 | 49,172 | 12 | 1.8 |
| 2026-12-02 10:23 | Step 8 R1 R3 | reader B | a4a8cabc3464dd38f | 389,035 | 57,305 | 15 | 1.8 |
| 2026-12-02 10:24 | Step 8 R1 R3 | reader C | a39694df7a0087c30 | 394,291 | 59,802 | 12 | 2.0 |
| 2026-12-02 10:24 | Step 8 R2 R3 | reader C | ac95fc1f8c4cd9804 | 424,481 | 54,634 | 10 | 2.5 |
| 2026-12-02 10:24 | Step 8 R2 R3 | reader A | acc717131c7f21cfa | 398,818 | 55,472 | 8 | 2.3 |
| 2026-12-02 10:25 | Step 8 R2 R3 | reader B | a73b2f3748f188660 | 405,042 | 61,467 | 10 | 2.4 |
| 2026-12-02 10:31 | Step 8 R1 merge | merge writer | a5a0950765cbe8512 | 192,267 | 192,267 | 25 | 7.7 |
| 2026-12-02 10:33 | Step 8 R3 merge | merge writer | ad70f0eb0d3853a47 | 218,427 | 218,427 | 46 | 9.5 |
| 2026-12-02 10:33 | Step 8 R2 merge | merge writer | af992f23d5e89b9f6 | 211,900 | 211,900 | 24 | 8.5 |
| 2026-12-02 10:44 | Step 8 R4 R1 | reader A | a9a17d37588e3a836 | 290,141 | 290,141 | 37 | 9.5 |
| 2026-12-02 10:44 | Step 8 R4 R1 | reader B | a0756934f1f59481a | 291,122 | 291,122 | 34 | 9.7 |
| 2026-12-02 10:47 | Step 8 R4 R1 | reader C | a8436e40ed85ffdd4 | 315,209 | 315,209 | 38 | 12.5 |
| 2026-12-02 10:49 | Step 8 R4 R3 | reader C | a8436e40ed85ffdd4 | 380,200 | 64,991 | 11 | 2.5 |
| 2026-12-02 10:50 | Step 8 R4 R3 | reader A | a9a17d37588e3a836 | 368,932 | 78,791 | 12 | 2.3 |
| 2026-12-02 10:50 | Step 8 R4 R3 | reader B | a0756934f1f59481a | 372,944 | 81,822 | 13 | 2.3 |
| 2026-12-02 11:02 | Step 8 R4 merge | merge writer | a9957d1eb2db8e63d | 256,672 | 256,672 | 24 | 11.8 |

## Per unit (filled when each unit is recorded)
| Unit | Readers | Round 3, repairs, addenda | Merge | Helpers | Unit total | Web calls |
|---|--:|--:|--:|--:|--:|--:|
| Readiness check (a check, not a T8 unit) | 806,680 | 0 | 0 | 0 | 806,680 | 0 |
| Step −1 (input contract) | 649,607 | 210,412 | 276,478 | 0 | 1,137,498 | 0 |
| Step 0 (frame) | 923,096 | 184,927 | 267,905 | 0 | 1,375,928 | 0 |
| Step 1 (inherited) | 733,631 | 174,990 | 230,300 | 0 | 1,138,921 | 0 |
| Step 2 (spine) | 975,799 | 212,435 | 268,228 | 0 | 1,456,462 | 0 |
| Quick-reference back-check (Steps −1 to 2) | 1,247,676 | 203,850 | 273,826 | 0 | 1,725,526 | 0 |

## The run's totals (filled at Step 10)
| Measure | Value |
|---|---|
| Subagent tokens, all units | |
| Allotment at start · at end · used | |
| Orchestrator share (meter used minus subagent sum, approximate) | |
| Web calls (readers' counts · the tool's count) | |

**Meter reading, 2026-11-30 14:00 (developer):** weekly allotment 46% (run began at 0%). Logged agent tokens to this point about 63.1 M, so about 1.37 M per 1% (orchestrator not included).

**Meter reading, 2026-12-01 12:31 (developer):** weekly allotment 66%. Logged agent tokens to this point about 93.2 M (sum of the delta column), so about 1.41 M per 1% over the run (orchestrator not included); day 3 alone about 30.1 M for 20 points, about 1.5 M per 1%.

**Meter reading, 2026-12-01 13:25 (developer):** weekly allotment 76%. Logged agent tokens to this point about 110.6 M (sum of the delta column), so about 1.46 M per 1% over the run (orchestrator not included). Stage 10A alone (66% → 76%): about 17.4 M for 10 points.

**Meter reading, 2026-12-02 11:05 (developer):** weekly allotment 93%. Logged agent tokens to this point about 139.2 M (sum of the delta column of the per-notification table; corrected 2026-12-02 from a first figure of 146.9 M that also summed the per-unit table), so about 1.50 M per 1% over the run (orchestrator not included). Day 4 alone: 76% → 93%, 17 points for about 28.6 M logged agent tokens, about 1.68 M per 1%. Steps 9 and 10 remain; held until 2026-12-06 05:02 at the developer's direction.

**Planned, developer (2026-12-02):** the weekly meter resets Saturday night and will read **0% on Sunday 2026-12-06 before 05:02**, with nothing else run between the reset and Steps 9 and 10. So Steps 9 and 10 are measured on their own: ask for a reading when Step 10 is recorded.
