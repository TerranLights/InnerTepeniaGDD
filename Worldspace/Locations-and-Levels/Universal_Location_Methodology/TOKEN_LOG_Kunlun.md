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
