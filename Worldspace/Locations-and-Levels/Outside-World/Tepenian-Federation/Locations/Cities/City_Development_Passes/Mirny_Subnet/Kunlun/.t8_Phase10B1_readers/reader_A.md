# Kunlun ULM, Phase 10, Stage 10B-1 (catalog consolidation): T8 Round 1, reader A

*Reader A's numbers run from 1 in every series. Unit items are cited as "u3:47" (catalog unit 3, its item 47; unit 5 keeps its own
"CC-n"). Pick rows are cited "#n". Pass rows: "sp" = spine (entry 5), "P3, P4, P7, P8" = the pass's Phases 3, 4, 7, 8 as the 10A files cite
them, "r" = row. No pick is named by its real-world name anywhere in this file (the narrowest convention of the nine files; conflict 17).
Every recommended answer is PROVISIONAL. Nothing here is declared complete.*

## 0 · Reading log
- Output file created first (Write). Brief read in full. List file read: 14 entries; it agrees with the brief's §1 item 3 in files, spans
  and order.
- Line counts by `wc -l`: entry 1 = 24; runbook 3226 (admitted 2662-2758 = 97); phase spine 1201 (admitted 191 + 88 = 279); 00b = 261;
  02_Spine 762 (admitted 23 + 1 + 406 = 430); units 1-9 = 366, 375, 383, 397, 386, 344, 353, 320, 358.
- Entry 1 read whole, first. first "# Kunlun — Datasheet"; middle (L12) a character row (see the EXEMPT note at the PROOF blocks); last
  (L24) "established character, border-adjacency texture". Placeholder person names in its rows are not reproduced here.
- Entry 2 read at 2662-2758, one Read. first "# Step 4 — Write the phases"; middle (L2710) "> | ⭐ **`T8_Standing_Brief_Lines.md`**"; last
  (L2758) "> re-litigating the question."
- Entry 3 read at 82-272 and 1101-1188, one Read per span. first "# 0. Why eleven"; middle (item 140 = L221) blank (sed checked); last
  (L1188) blank (sed checked).
- Entry 4 read whole. first "> # ⚠ ULM COPY"; middle (L131) blank (sed checked); last (L261) "baseline stated beside it."
- Entry 5 read at 1-23, 89, 95-500, one Read per span. first "# Kunlun — ULM Step 2: the spine"; middle (item 215 = L285) "  thing that
  can be cut without anything breaking"; last (L500) blank (sed checked). Named axis at row 64.
- Entries 6-14 (units 1-9) each read whole in two consecutive Reads. For units 2-9 the Read display numbers one line higher than `wc`
  near the end of the file; `sed -n` governs every positional line. Positional lines checked by `sed -n 'Np'`:
  - u1: first "# Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 1"; middle L183 "| # | Rows · headings"; last L366 "| 18 | EXEMPT lines".
  - u2: middle L188 "| 86 | #13, #7, #21"; last L375 "| 18 | Unstated bases of two figures".
  - u3: middle L192 "|--:|---|---|---|---|"; last L383 "| Depth posts vs lifted poles".
  - u4: middle L199 "| 115 | all picks: order"; last L397 "| 19 | Figures cited without a stated basis".
  - u5: middle L193 "| # | Row and heading | Reason"; last L386 "| SP-21 | Heading of the sweep".
  - u6: middle L172 blank; last L344 "| 172 | Reason for the painted-rocks null".
  - u7: middle L177 "| 95 | **Lending across the trades"; last L353 "| 145 | Lending across a line".
  - u8: middle L160 blank; last L320 "| 167 | Real-world pick names".
  - u9: middle L179 "| 80 | 69, cold-side door"; last L358 "| SP-13 | #80's generators".
- Unit contents noted while reading (items, questions, holds): u1 picks #1-#6, #22-#24, #29, items 11-69, nulls 70-103, HF 104-114, Q-1..19;
  u2 picks #7, #8, #13-#15, #21, #26-#28, #30, #94, #95, items 13-78, nulls 79-117, HF 118-128, Q-1..24; u3 picks #9-#12, #16-#20, #50, #51,
  #78, items 13-73, holds 74-83, nulls 84-107, HF 108-123, Q-1..21; u4 picks #25, #31-#41, items 34-99, nulls 100-123, HF 124-133, Q-1..22;
  u5 picks #42-#49, #61, #62, #75, #76, CC-1..74, N-1..23, HF-1..8, Q-1..21; u6 picks #52-#57, #63-#66, #68, #69, convergence 13-19, items
  20-78, nulls 79-104, HF 105-113, Q-1..19; u7 picks #58-#60, #67, #96, #97, items 30-95, nulls 96-118, HF 120-129, Q-1..19; u8 picks #70-#74,
  #79, #81-#85, #91, items 35-92, nulls 93-122, HF 124-133, Q-1..28; u9 picks #77, #80, #86-#90, #92, #93, items 10-76, chains 77-82, nulls
  83-94, HF 95-107, Q-1..18.
- Every PROOF field below was compared read-only against `sed -n` output of the source before hand-back.
- **Deviation, recorded (self-correction):** midway through writing I ran one `wc -l` on this output file (it returned 599), which
  §0/the dispatch forbid. Nothing was changed by it; no other command was run on this file, and the line count in my receipt is a hand
  count from that point on.

## Canon opened

| Entry | File | Span | Result |
|--:|---|---|---|
| 1 | `Kunlun/Datasheets/Phase_10.md` | FULL (24) | ✅ OPENED, read first; where it differs from a live source the live source governs (RF-3) |
| 2 | `00_RUNBOOK.md` | 2662-2758 (97) | ✅ OPENED (Step 4: a null is a result; push to an expression; T8 merge rule) |
| 3 | `03_The_Phase_Spine.md` | 82-272, 1101-1188 (279) | ✅ OPENED (general part; Phase 10, its four headings, process B, Band 5-6 delegation unavailable) |
| 4 | `Disciplines/00b_General_Population_Discipline.md` | FULL (261) | ✅ OPENED (object rule L181-243: widen the sector before its signature instance) |
| 5 | `Kunlun/02_Spine.md` | 1-23, 89, 95-500 (430) | ✅ OPENED (generators, shape, named axis row 64) |
| 6-14 | `Kunlun/04.10A_Catalog_Unit_1.md` to `_9.md` | FULL each (366, 375, 383, 397, 386, 344, 353, 320, 358) | ✅ OPENED, each read whole |

Not opened (not on the list): the MUST OPEN canon of Phase 10, the symbol files (`DR-8`), the spec, the candidate list, any phase file, any
research file. Process B2 and B3 are Stage 10B-2's. No search or web call was made.

## Pick-row coverage

*Headings: P places, T things, R roles, S settings. "uN rM" = the unit's own Rows-table row. Every row was researched; tiers set prominence only.*

| Row | Unit | Result |
|---|---|---|
| #1 | u1 r6 | P T R S: workshop, handoff hour, crews who rarely meet, handover, reading room |
| #2 | u1 r7 | P R S: long-serving keeper, crews who rarely meet; one root with #1 and #5 |
| #3 | u1 r2 | P T R S: workshop, fault call, long-serving hand, log, two seasons |
| #4 | u1 r3 | mostly null (the pick's own note excludes the university setting); tenure; one instrument, two records |
| #5 | u1 r4 | P T R S: commons, half-warm stop, logs, sweep, rescue carry, glove rack, quiet notice |
| #6 | u1 r8 | P T S: commons, robot-care rooms, reading room, quiet notice, covers |
| #7 | u2 r6 | P T R S: rest building by clock, night room, optics shop, reading room, covers, hand-light, safe state |
| #8 | u2 r1 | P T R S: road's end, night room, hand-light, rest keeper |
| #9 | u3 r9 | P T R S: workshop, inherited record room, dispatch point, hand-reader, last departure, clean hour |
| #10 | u3 r10 | P T S: snow pit, disturbance log, receiver, last departure |
| #11 | u3 r3 | P T R: discard place in the ice, marker poles, gauge post, raised door, crossings keeper |
| #12 | u3 r4 | P T R S: tallest mast, frost tool, log, haul line |
| #13 | u2 r2 | P T R S: one building of instrument and relay rooms, log, free-share watcher, haul crew, relay's pass |
| #14 | u2 r11 | P T R S: workshop, keys held by few, on-call mender, the night shifts that rarely meet |
| #15 | u2 r7 | P T R S: rest building by clock, warmth board, tagged spare, night keeper |
| #16 | u3 r11 | P T R S: ring's edge, lamps, sky-glow meter, channel, quiet-keeper, lights-in hour |
| #17 | u3 r5 | T R S: lamps, quiet-keeper, seeing one's own light, the visit with a reading |
| #18 | u3 r12 | P T R S: link point, shielded enclosures, wired lines, interference finder, power-down |
| #19 | u3 r6 | P T R: workshop, channel, traveling mender |
| #20 | u3 r1 | P T: ring's edge, lamps, covers, record room (UNVERIFIED part) |
| #21 | u2 r8 | P T R S: data room, cold post, log, lost night |
| #22 | u1 r9 | P T R S: plant room, oldest plant, stakes, set-out exposures, glint |
| #23 | u1 r10 | P T R S: refuge, level marks, sections shipped, road guide, overfull rooms |
| #24 | u1 r5 | P T R S: workshop, upkeep hand, log, shown hour; stepped stations a divergence |
| #25 | u4 r22 | P R: inherited record room, record re-tested, free-time hand |
| #26 | u2 r12 | T R S: gleaner, haul-sorter, the closure (care note: living at the limit only) |
| #27 | u2 r9 | P S: public clock; things null (none found) |
| #28 | u2 r3 | P T R S: workshop, store and reserve, gleaner, routes out, news on the way in |
| #29 | u1 r1 | weak comparable only: no candidate rests on it alone (DEC-1464) |
| #30 | u2 r4 | P T R: snow and ice structure (held), lit-only-in-light hall, kit store, retired parts |
| #31 | u4 r31 | P T R S: routes, yard, raised buildings, sled, log, tender for absent owners |
| #32 | u4 r32 | P T R S: under-snow stores, buried layer, poles, locator, driller, line room |
| #33 | u4 r27 | P T R S: buffer room, core store, core tubes, line season, warm-up bout |
| #34 | u4 r33 | P T R S: holding halls, reception, numbering, portal, boxes, receiver, deposit day |
| #35 | u4 r28 | T R S: reading guide, long-tenure keeper, record fetched from the cold |
| #36 | u4 r29 | P T R S: duty room, door seal, duty keeper, keeping nobody orders |
| #37 | u4 r23 | R: free-time hand, custody pair (held) |
| #38 | u4 r24 | T R: test container, long-tenure keeper, re-test from the record |
| #39 | u4 r25 | R S: long-tenure keeper, keeping nobody orders |
| #40 | u4 r30 | T S: master copy without the supply, record set into the snow (held) |
| #41 | u4 r26 | T: reading guide, mechanisms built dry, inherited record room |
| #42 | u5 r10 | P T R S: vault, master log, signed cover, margins, standard part, re-reader |
| #43 | u5 r11 | P T R S: log room, error figure, second reader, two-season worker, paired reading |
| #44 | u5 r12 | P T R S: workshop, below-ground store, air log, margins, salvage |
| #45 | u5 r6 | P T R S: workshop, older tools, inherited papers, learner reads back |
| #46 | u5 r1 | R S: parts-maker, reconstructor, salvage |
| #47 | u5 r7 | T R S: hour signal, hour's crew, too few hands (structure only) |
| #48 | u5 r2 | P T R S: hour signal, master clock, pass table, carried clock (held) |
| #49 | u5 r3 | P T S: vault, never-opened instrument, kept beside let go |
| #50 | u3 r7 | P T R S: workshop, record room, reserve, called night |
| #51 | u3 r8 | P T R S: second store of the record, survey mark, watch sheet, called night |
| #52 | u6 r9 | P T S: gauge room, board, kit pool, upkeep season, muster |
| #53 | u6 r1 | R: the guide-partner only; the rest null (art held) |
| #54 | u6 r10 | P R: always-warm room, reading room, machinist |
| #55 | u6 r11 | P T R S: kept paths, steering by masts, surface keeper, meeting at the door |
| #56 | u6 r6 | P T R: many-use hall, gauge, long-serving upkeep hand, fetcher |
| #57 | u6 r2 | P R: practice mount; the watcher (held) |
| #58 | u7 r29 | P T R S: hub, hall, workshop, lines, quiet ground, refuges, lifting, unlocked doors (the largest carry) |
| #59 | u7 r24 | P T R S: workshop, lone specialist, on-call trainer, the day the road shuts |
| #60 | u7 r28 | T R S: corroboration only; no candidate rests on it alone under P, T or R |
| #61 | u5 r4 | T R: no place or setting (DEC-1550); second reader, re-reader |
| #62 | u5 r8 | P T R S: dim room (held), out-board (held), certifier, planner, handover |
| #63 | u6 r12 | P T R S: arrivals' lodging, manual drive (held), restorer, rehearsal |
| #64 | u6 r7 | P T R S: crew room, presence marker, walk-round and mast tenders, night keeper |
| #65 | u6 r3 | P T S: ring's edge, lifting gear, retired instrument, great lift |
| #66 | u6 r8 | P T S: reuse store, haul-out place, nothing left at the ring, first light (held) |
| #67 | u7 r25 | P T S: muster room, refuges, kit, poles, make-do room, room let go |
| #68 | u6 r4 | P S: retired instrument let go under; volunteer restoration |
| #69 | u6 r5 | P T: retired instrument kept running; air-supported cover (held) |
| #70 | u8 r26 | P T R: wire's landing, line's landing, oldest machine, finishing keeper |
| #71 | u8 r23 | P T R S: reading room, discards yard, loader, fault before morning |
| #72 | u8 r27 | P T R: workshop, store gauge, wire mender, stretch keeper (held) |
| #73 | u8 r24 | P T R S: relay night room, log, spares at posts, clocks, pairing (held) |
| #74 | u8 r28 | P T R S: watch room, reference clock, wired call, duty keeper |
| #75 | u5 r9 | P T R S: vault, master clock, golden copy, inspector, slow failure |
| #76 | u5 r5 | P T R S: overhaul hall, lock, lifting gear and crews, one always in the hall |
| #77 | u9 r5 | P T R S: warm observing room, warming room, workshop, method notes, composite instruments |
| #78 | u3 r2 | P T S: ring's edge, lamps, lights-in hour |
| #79 | u8 r33 | P T R S: reading room, record rooms, older record found, archive reader |
| #80 | u9 r6 | P T R S: road's end, two clocks, gauge board, teacher of the hour, fetcher |
| #81 | u8 r29 | P T R S: arrival room, poles, observation book, marker-lifter, lean end |
| #82 | u8 r30 | P S: discards yard, fetch; lottery and register forms held |
| #83 | u8 r34 | R: fetch only; places and the rest held as faith (`DR-140`) |
| #84 | u8 r25 | P T S: arrival room, log, lean end |
| #85 | u8 r31 | T R S: poles, relay night room, robot made here, call at the hour |
| #86 | u9 r1 | P R S: outer room of the keeping, road receiver, private warm room, quiet edge |
| #87 | u9 r7 | T S: covers, light-tight hour, walker taken to warmth |
| #88 | u9 r2 | T S: tally, first open day, lengthening sittings, count at the closure |
| #89 | u9 r9 | P T S: warming room, boreholes, outdoor ledger, waste carried back, night round |
| #90 | u9 r3 | P T R: unattended instruments, long-reach tools, visiting tender |
| #91 | u8 r32 | P T S: stretch marker, outpost floor (relation), signed outpost record, manuals |
| #92 | u9 r8 | P T R S: crossing room, rehearsal room, relay room, lessons record, sliding shift |
| #93 | u9 r4 | P T R: workshop on firn, composite instrument, masts, engineer stays with her build |
| #94 | u2 r5 | P T R S: reading room, signal set, conciliator, lean day, door that cannot be used |
| #95 | u2 r10 | P T R S: cold yard, haul-sorter, sorting the haul, lean day |
| #96 | u7 r26 | P T: arrivals' house, board (the thinnest carry); free-time observer reserved |
| #97 | u7 r27 | P T S: lines, quiet ground, salvage store, the find at the lifting |

**Rows missing: none. Rows found twice: none** (u1 10, u2 12, u3 12, u4 12, u5 12, u6 12, u7 6, u8 12, u9 9 rows = 97).

## Process-B catalog

*General breadth first in every heading (`00b` L228-232): warm rooms, upkeep, the store and the road before the instrument and archive
trades, which stay scoped specializations. Nothing is named, sited or sized (`DR-4`: Band 4 delegation unavailable; no layout exists).
"Roots" carries each 10A file's own count as it stands ("1" = one pick; "—" = no count given). DEC numbers are the developer questions
already filed. u9's second-order chains (u9:77-82) travel with their rows (38, 118, 321, 394, 10/390, 112/209).*

### (1) Named places and landmarks

| # | Kunlun form | From (unit:item, pick row) | Attaches to (pass row) | Roots | Standing |
|--:|---|---|---|---|---|
| 1 | The warm rooms as commons: many, each the commons of those near it | u1:11 (#5,#6,#1,#22,#23) | P4 r89, r118; P3 r115, r178 | five (u1 RF-5) | candidate (divergence from one room written) |
| 2 | The one largest warm hall: rest, intake, talk and free hours under one roof; no meal or table | u2:26 (#7,#8,#15) · u6:23 (#66,#56,#55,#64,#54) · u7:31 (#58,#59) | P3 r115; P4 r89-90, r118, r143; P8 r30, r65 | three (u6 r13, narrowest) | candidate; its warmth economics unsettled (conflict 19; Q-1) |
| 3 | A warm room for shared sound or a shared screen before the made night's hour; the room only | u2:27 (#7,#21,#14) | P8 r30, r65 | — | candidate; every activity held (DEC-1487) |
| 4 | The gauge room: a warm rest room where trades mix, the instruments' state and the store's level on its wall | u6:21 (#52,#56) | P3 r115, r142; P4 r89, r100 | — | candidate |
| 5 | The warm workshop where the missing part is made or mended from road-brought stock; upkeep's breadth first, instruments scoped inside; never local material | u1:12 (#1,#3,#24) · u2:18 (#28,#14,#94,#7,#21,#30) · u3:13 (#9,#19,#50) · u5:CC-1 (#45,#44,#43,#76,#75) · u6:32 (#56,#55,#66) · u8:44 (#72,#73) | P8 r3, r38, r41-43, r92, r130; P7 r3, r13; P4 r102 | u1 3; u2 5; u3 3; u5 5; u6 3; u8 1 (see RF-2) | candidate |
| 6 | The optics shop inside the workshop sector: instruments taken down, cleaned, re-coated, realigned | u2:19 (#7) | P7 r4; P3 r117 | 1 | candidate (conditional: warm or kept cold open) |
| 7 | The overhaul hall: instruments in by turns, one always out; a slow warm-up bay at its door; warmth held at a set level | u5:CC-2 (#76) | P3 r98, r117, r121; P4 r94-95, r106; P8 r41, r43 | 1 | candidate (temperature reading an inference) |
| 8 | The shared warm workshop open in free hours: mending, adapting, making instruments; bench, test bench, coating gear | u7:34 (#59,#58) · u9:16 (#77,#92) | P8 r38, r42, r69, r92; P4 r106, r118, r126; P7 r4 | u7 2; u9 2 | candidate; what is made there held (`DR-140` item 2) |
| 9 | The workshop on firn: nothing fixed down, so the floor can be re-leveled | u9:17 (#93) | P3 r60, r95, r127; P4 r103; P8 r42, r45 | 1 | candidate (inference) |
| 10 | The rehearsal room: a duplicate of an outdoor part where a repair is worked through warm | u9:18 (#92) | P4 r91-92, r102; P8 r41, r50 | 1 | candidate (inference) |
| 11 | The practice mount: an indoor mock-up where handling is learned beside a keeper; not a school | u6:34 (#57) | P7 r60, r72; P8 r50 | 1 | candidate |
| 12 | The salvage, spares and reuse store: retired and used parts, tools and kit for a second use; residents only; no price | u6:31 (#66,#55) · u7:41 (#58,#97) · u9:13 (#92,#93) | P8 r38, r42, r130; P4 r102 | u7 2 (DEC-1616) | candidate |
| 13 | The store and its separate reserve, apart and read; the reserve kept warm if what it holds must be, never drawn; no figure | u1:13 (#5,#6,#23) · u2:23 (#28,#95,#13,#14) · u3:26 (#50,#10,#11) | P3 r136, r141-142, r178; P4 r100; P7 r23; P8 r21 | u2 4 practices; u3 3 | candidate (conditional: no fuel, technology or quantity written) |
| 14 | The muster room: the one warm room everyone goes to if warmth fails, beside the reserve | u7:39 (#67,#58) | P3 r141-142; sp r8 | — | candidate (conditional: the reserve's form) |
| 15 | The half-warm stop at the ring: low, shielded, warm enough to pause with coats on; a pause, not a charge | u1:14 (#5,#2) | P3 r117, r120-121, r149; P4 r79, r105, r139; P8 r59 | 1 (#2/#5 one root) | candidate (conditional: the dark-and-quiet discipline; Q-2) |
| 16 | The warm room at the ring's edge: workers warm and charge between bouts, set carried things down, pass word; keepers dress to go in; a shelf of logs | u2:20 (#28,#8) · u8:36 (#81,#84) · u9:11 (#77,#89) | P3 r98, r117, r121, r178; P4 r92, r94, r105, r139; P8 r35, r43, r130 | u9 2 | candidate (Q-2) |
| 17 | The one warm room at the instruments that holds a whole crew, also where the work is taught | u6:22 (#64,#66) | P3 r117, r121, r178; P4 r89, r94; P7 r60, r63; P8 r50 | — | candidate (Q-2) |
| 18 | The room kept warm at every hour for the out-of-step trades: small, dim, self-served, near the instruments and relay; no meal | u2:14 (#7,#8,#15) · u3:23 (#16,#12,#78) · u5:CC-10 (#62) · u6:29 (#54,#66) · u7:33 (#59,#67) | P3 r144-146, r156; P4 r113, r145; P7 r75; P8 r95 | u2 3 | held (P4 Q-2; DEC-1506, DEC-1554, DEC-1575; conflict 1) |
| 19 | The rest building split by clock: a city-night side and an other-clock side | u2:13 (#15,#7,#14) | P3 r115, r144-146; P4 r83, r89, r113, r145 | 3 | candidate (conditional: one night or several; DEC-1482) |
| 20 | The draw point at the store: siligel and coolant taken self-served | u2:15 (#8,#7) | P8 r19-20, r130; P4 r88 | — | candidate; no hour or occasion (DEC-1483) |
| 21 | The warm reading room: copies of the cold-kept sky and ice records read so the holdings stay cold | u1:16 (#1,#5,#6,#23) · u2:25 (#7,#8,#15,#94) · u6:35 (#54,#55) · u8:40 (#71,#79) | P3 r116, r120; P8 r35; P7 r26 | u2 3 | candidate (conditional: the archive's outflow; seed archive excluded; DEC-1577, DEC-1588; conflict 3) |
| 22 | The warm data or log room: records worked, read, reduced and written; tending stays cold | u2:16 (#21) · u5:CC-4 (#43,#47,#42) | P7 r4; P3 r97, r116-117, r120-121; P8 r35-36 | — | candidate (DEC-1484, DEC-1552) |
| 23 | The kept-cold record vault: sky record, cores and holdings in the free cold; its work is keeping warmth out | u5:CC-3 (#42,#49,#75) | sp r1, CF-1; P3 r116, r120; P8 r35, r130 | — | candidate |
| 24 | The record rooms of the inherited records: kept cold, entries older than the city beside its own; read to relearn methods; never heritage or monument | u3:14 (#9,#50,#12,#20) · u4:46 (#41,#40,#25) · u8:41 (#79) | sp r20-21; P3 r116, r128; P7 r63; P8 r4, r33-35 | u3 RF-2 | candidate (conditional: paper or data unwritten) |
| 25 | The second copy of the record (sky and ice; the seed catalog), held apart from the first | u3:15 (#51) · u4:50 (#34) | sp r17; P8 r33-35 | 1 each | candidate; opening or withdrawal is P7 r26's, held |
| 26 | The seed archive's holding halls: plain, shelved, behind a passage; sealed numbered deposits kept by the site's cold; entered at openings | u4:34 (#34,#35,#36,#38) | sp r1, r13-14, CF-1; P3 r64, r116, r178; P7 r9 | — | candidate (custody form open, DEC-1527; season DEC-1528) |
| 27 | The warm reception room set apart from the cold halls: deliveries checked and logged | u4:35 (#34,#33) | P3 r116, r121; P8 r35, r130 | — | candidate (deposit side only) |
| 28 | The numbering threshold at the passage's end | u4:37 (#34) | P7 r26; P4 r96 | 1 | candidate |
| 29 | The archive's portal: the only part above the snow; unlit if the discipline holds | u4:48 (#34) | P3 r78, r104-105, r110 | 1 | candidate; no art |
| 30 | The keepers' warm duty room on the cold floor, holding the line out and the log | u4:38 (#36,#33,#31,#32) | P3 r117, r120-122, r153; P4 r87, r105 | — | candidate |
| 31 | The crossing room at each warm-cold door: a two-sided bench space where carried things are unwrapped, wiped, earthed and wait out condensation; at the kept-cold doors the buffer where coats go on; stepping for things, not bodies | u1:22 (#6,#5,#2,#24) · u4:36 (#33,#34) · u9:12 (#92,#89) | P3 r98, r116, r121, r178; P4 r94, r105; P8 r43, r130 | u4 RF-1 3; u9 2 | candidate |
| 32 | The ice-core line room; its temperature and position unwritten | u4:39 (#32,#33) | P7 r5; P3 r116-117 | — | candidate (DEC-1529) |
| 33 | The ice-core store below the snow, in the seasonless firn cold | u4:40 (#33,#32) | P3 r62, r106, r116; P7 r5; P8 r44 | — | candidate (depth unwritten; DEC-1530) |
| 34 | Under-snow stores and passages cut into the firn; ceilings close and are re-cut or floors lowered; re-leveled | u3:25 (#9) · u4:41 (#32,#31) · u5:CC-5 (#44) | P3 r60, r62, r127; P8 r44 | — | candidate (conditional: below-surface rooms, DEC-1531, DEC-1508) |
| 35 | The buried layer: older structures not lifted, intact beneath | u4:42 (#32) | P3 r127, r154, r178 | 1 | candidate; no depth, rate or date |
| 36 | The cold yard: open ground where holdings lie kept by the cold, lifted against the deposit; never siligel | u2:24 (#95) | sp r1, CF-1; P3 r62, r116, r127; P8 r44-45 | 1 | candidate |
| 37 | The cold post at an instrument: an unwarmed cabin at outside temperature where a keeper stands and pays | u2:17 (#21,#13,#7) | sp r12, CF-3; P3 r117; P4 r110 | — | candidate; no temperature |
| 38 | The warm observing room: keeper warm, instrument outside, warm side sealed from the optical path | u9:10 (#77) | sp r12, CF-3; P3 r105, r116-117, r120; P4 r110, r120, r157 | 1 | candidate (scarce, scoped to instruments built for it; DEC-1636; conflict 15) |
| 39 | The road's end at the city on its stretch of Hwy 37 (a relation): hauls unloaded and discards loaded; deliveries set down to wait; the last haul leaves, the first arrives; a post that sinks unless lifted; whoever is inside at the closure counted; never a gate or check | u1:19 (#5,#6,#1) · u2:22 (#7,#8,#21) · u3:16 (#10,#12,#9) · u4:45 (#34,#31) · u7:43 (#59,#58) · u8:37 (#72,#81) · u9:15 (#80,#87) | P3 r71, r79, r104-105, r127, r178; P4 r94, r96, r131; P7 r31, r33, r36, r41, r136; P8 r61 | u2 3 operators | candidate (conditional: the road season); no admission, check or record rule (DEC-1486); post custom held (DEC-1619) |
| 40 | The road's-end yard: haul and laid-in spares stood on the snow, drawn down, raised yearly | u4:44 (#31) | P3 r107, r127, r136, r178; P4 r96; P8 r41, r44 | 1 | candidate (conditional: the road season) |
| 41 | The discards yard by the road's end: what leaves waits sorted through the dark, itself sinking | u6:33 (#66) · u7:40 (#58,#97) · u8:46 (#82,#71) | P3 r127, r143; P4 r96; P7 r12; P8 r38 | — | candidate (conditional: closure length) |
| 42 | The discard place in the ice: what the return haul does not take goes into the ice | u3:18 (#11) | P3 r143; P4 r96 | 1 | candidate |
| 43 | The arrivals' warm house: a newcomer by road warmed and charged first, taught the clock, rests her first weeks; a passer-through becomes a member if the road shuts behind her | u6:26 (#63,#64) · u7:32 (#96,#59,#67,#60) · u8:35 (#81,#84) | P3 r103-104, r121, r178; P4 r115, r131; P7 r33, r36, r50, r66; P8 r130 | not counted (DEC-1616) | candidate (conditional: the arrival season) |
| 44 | The hub warm building: arrivals report; the board, care room, set-down room, spares desk, kit racks, siligel and coolant counter, discards readied; no meal hall | u7:30 (#58,#59) | P8 r20, r42-43, r130; P4 r89, r94, r96-97, r109; P3 r115, r121 | — | candidate |
| 45 | The robot-care rooms, worked by the baseline's care workers; not the held altitude-medical sector | u1:17 (#6,#5,#29) | P4 r97, r107, r109, r150; P7 r16 | — | candidate |
| 46 | The plant room where warmth and charge are made | u1:18 (#22) | P3 r76, r141 | 1 | candidate (low; supply form unwritten; DEC-1467) |
| 47 | The oldest plant still in use, older than the city, still lifted; plant, never heritage | u1:20 (#5,#22,#24) | P3 r64, r125-127; P8 r4 | — | candidate; unsited |
| 48 | An inherited station structure turned to a new use (a warm commons or other), as plant | u5:CC-8 (#43) · u6:24 (#56,#55,#66) | P3 r64, r125-127; P8 r4; P7 r9 | — | candidate (conditional: which founding-era structures stand; DEC-1574) |
| 49 | The handover point on the road where help coming up meets a resident carried down | u1:21 (#5) | P7 r31, r48, r136; P4 r153; P3 r136 | 1 | candidate; weigh with P7 r136 (DEC-1468) |
| 50 | The marker where the city's stretch of Hwy 37 begins, where the go/no-go call passes | u8:48 (#91) | P7 r31, r48, r136 | 1 | candidate; relation; where it begins unwritten |
| 51 | The shared outpost at Mountain Pass Airport as the one floor where two parties' staff meet (relation) | u8:47 (#91) | P7 r12, r42, r136; P8 r39 | 1 | candidate (relation only; no ceremony or date) |
| 52 | The instruments' ring: work only, nobody rests or charges there; kept clear of building; light and transmitters held back; noisy and emitting work set outside; graded zones by posts and signs | u1:23 (#6,#5,#22,#23) · u5:CC-9 (#49) · u7:36 (#58,#67,#97) · u9:23 (#92,#77,#86) | P3 r78, r105, r139, r150, r178; P7 r29, r57, r136 | u1 RF-7 4; u9 RF-5 2; u7 narrowed | candidate (conditional: what the city observes by); its rule held (`DR-137` item 11) |
| 53 | The ring's edge: a visible line where emitters stand down, light goes out or low, the ring entered on foot | u3:24 (#20,#78,#16,#17) · u6:28 (#65,#63,#64,#66) | P3 r78, r105, r110, r150, r157; P7 r29, r136 | u3 once (DEC-1507); u6 2 | candidate (conditional: the discipline); rule held |
| 54 | The unwalked field: a stretch nobody crosses, so what lands stays a clean record | u7:37 (#58) | sp r1; P7 r5 | 1 | candidate; its rule held |
| 55 | The routes out to the instruments: marked lines crossed moving, walked, where the late are first missed; a line exists only while someone lifts its poles | u2:21 (#7,#28) · u4:43 (#31) · u7:35 (#97,#67,#58) | P3 r59-60, r104-105, r127, r178; P4 r139; P7 r27, r29, r30; P8 r45 | — | candidate; no route or distance; keeping-to rule held |
| 56 | The kept paths between warm places, cleared where residents walk; unwalked tracks go under | u6:27 (#55) | P3 r107; P4 r103, r139 | 1 | candidate |
| 57 | A warmed refuge on the routes or at the far edge: small, unstaffed, warmed charging place linked to the core, mostly unused; no watching hut | u1:15 (#23,#22,#24) · u2:32 (#28,#30) · u3:77 · u7:38 (#58,#67,#97) · u8:45 (#73,#81) | P4 r92, r107, r139, r146-147; P3 r65, r105, r142, r149; P7 r30, r50; sp r8, r12, CF-3 | u1 3; u7 narrowed | held (DEC-1466, DEC-1491, DEC-1517, DEC-1590, DEC-1617, DEC-1618; conflict 2) |
| 58 | The relay room: every contact with orbit passes through it; awake only when something breaks; reserve power to run through a supply failure | u7:42 (#58,#59) · u9:14 (#92) | sp r18, r55; P3 r118, r178; P4 r130; P7 r25 | — | candidate (canon place; reserve power conditional on the supply's form) |
| 59 | The relay's night room or seat: one warm place within call of the relay | u6:30 (#64,#65,#63) · u8:38 (#73,#74,#85) | sp r18; P3 r118; P4 r113, r130; P7 r44 | u8 3; u6 1 | candidate (conditional: night hands at the relay; DEC-1576, DEC-1587) |
| 60 | The watch room: one warm room where every outlying instrument's state is read and the trade called | u5:CC-6 (#76,#42) · u8:39 (#74) | P3 r117-118, r120; P7 r29, r30, r43 | — | candidate |
| 61 | One building holding instrument rooms and relay rooms | u2:31 (#13) | P3 r119 | 1 | candidate; no layout (DEC-1490) |
| 62 | The trip point in the warm core where an outgoing crossing is told to someone | u3:21 (#16) | P4 r107; P7 r30, r43 | 1 | candidate as a place; practice held (DEC-1505) |
| 63 | The link point for a resident's outward messages through the relay | u3:22 (#18) | P8 r77; P3 r118 | 1 | candidate (low) |
| 64 | The wire's way in from the subnet's hub; one line or more unwritten | u6:36 (#66) · u8:42 (#70) | P7 r13, r28, r40; P8 r46e | — | candidate (weak; DEC-1589) |
| 65 | The line's landing as a landmark: where the city's line upward begins | u8:43 (#70) | P3 r105, r178 | 1 | candidate; relay form unwritten |
| 66 | Each instrument as an individual landmark, a number in the record; no name or naming custom | u6:20 (#64,#65,#68,#52) | P3 r105; P8 r33 | 3 (u6 r19) | candidate (DEC-1572) |
| 67 | The tallest mast above the lid, climbed in short bouts to clear frost | u3:28 (#12) | P3 r105; P4 r99 | 1 | candidate |
| 68 | The snow pit where the year's deposit is read | u3:27 (#10) | sp r1; P3 r60, r143, r154 | 1 | candidate |
| 69 | Unattended instruments on the round, visited in short bouts | u9:20 (#90,#89) | P3 r105, r118; P4 r85, r139 | — | candidate |
| 70 | A retired instrument kept running in the free share; never a memorial | u6:25 (#65,#69,#63,#68) | P4 r126; P7 r60, r72, r77; P8 r38, r69 | 2 (u6 r16) | candidate (DEC-1570) |
| 71 | A retired instrument left standing, no longer lifted, going under (or cleared away); never a monument | u6:75 (#68) · u9:21 (#92,#89) | P3 r127, r154; P7 r27 | — | candidate (conditional: the lifting practice; DEC-1638) |
| 72 | The old boreholes at the drill site, kept and read for the ice's temperature | u9:22 (#89) | P3 r62, r64; P7 r5 | 1 | candidate |
| 73 | The outer room of the keeping, where arrivals meet the kept-cold institutions' work while the kept rooms stay closed | u9:19 (#86) | P3 r116-120; P4 r105; P7 r11 | 1 | candidate (no monument, display or closure model; DEC-1637) |
| 74 | The upkeep yard where clearing, lifting and re-leveling gear is kept | u3:19 (#18,#9) | P4 r103, r106; P8 r46a | — | candidate |
| 75 | The warm hall used for talks to residents outside the instrument trades; not a school | u3:20 (#50,#18,#20,#78) | P4 r89, r125-126; P7 r60 | — | candidate; talk content held |
| 76 | A large hall warmed only while the store is full | u2:30 (#30) | P8 r65; P4 r96 | 1 | candidate |
| 77 | The residents' self-kept warm room, built and kept by its users; structure only | u5:CC-7 (#48) | P4 r89, r118, r126, r177; P8 r65 | 1 | candidate |
| 78 | The desk where keys to kept-cold rooms and shared kit are issued and returned | u2:33 (#14) | P8 r4 | 1 | candidate (narrowed; DEC-1492) |
| 79 | Raised buildings (general): jacked above the deposit; what is not raised goes under | u4:47 (#31) | P3 r127; P7 r27 | 1 | candidate |
| 80 | A structure of the site's own snow and ice | u2:29 (#30) | P8 r3, r44-45; P3 r127 | — | held (DEC-1489; DEC-1633) |
| 81 | The dispatch point where cores, samples and records that leave as matter are packed, marked and sent on the return haul | u3:17 (#9,#51) | P3 r143; P7 r11; P8 r40 | — | candidate (conditional: paper or data) |
| 82 | A warm-side instrument where a resident looks at the sky without standing still outside, and its lending keeper | u3:74 | P4 r157; sp CF-3 | — | held (DEC-1515; conflict 15) |
| 83 | The archive's reading door, where anyone may ask for a copy | u3:83 | P7 r26 | — | held (u3 RF-3; the outflow unwritten) |

### (2) Physical things

| # | Kunlun form | From (unit:item, pick row) | Attaches to (pass row) | Roots | Standing |
|--:|---|---|---|---|---|
| 84 | The signed log at each instrument: entries and sign-off at handover, every tending and repair by trade and date, walk-round readings; who kept the series and when it lapsed; never an entitlement or rule | u1:24 (#3,#5,#24,#1) · u2:38 (#21,#13,#94,#7) · u3:31 (#11,#12,#50) · u4:53 (#31,#41,#36) · u6:40 (#64) · u7:51 (#58,#59) · u8:49 (#73,#72,#71,#84) | P8 r34, r36, r92; P7 r71, r77; P3 r128 | u1 3; u8 2 (telegraph family once) | candidate (P8 r36 not adopted); whether it records its own gaps open (DEC-1592; conflict 4) |
| 85 | The handwritten log in the warm room: every movement in the ring and every alarm | u4:54 (#31,#36) | P7 r29, r71, r77; P8 r36 | — | candidate (conditional: the ring discipline) |
| 86 | The disturbance log beside each record: every act of the city that could affect a measurement | u3:30 (#10,#9,#12,#11) | P3 r149, r155; P8 r34, r36 | — | candidate |
| 87 | The air log: what the city put into the lid, the calm, frost on optics, what landed | u5:CC-20 (#44,#47) | sp r1, r11; P3 r60-63, r143, r147-150, r155; P8 r33-36 | 2 | candidate |
| 88 | The daily observation book of the cold and the deposit, sent out as an unbroken series | u8:56 (#81) | sp r1, r11, r17; P3 r60 | 1 | candidate |
| 89 | The signed cover of the instrument log: whoever cracks a part or lapses a record signs for it | u5:CC-16 (#42) | P3 r99; P7 r71, r77; P8 r36, r41 | 1 | candidate; no rule |
| 90 | The keeper's error figure, carried in the series beside her readings | u5:CC-17 (#43) | P3 r128; P7 r63; P8 r33-36 | 1 | candidate |
| 91 | The master log and the container label: the bound log settles any disagreement | u5:CC-18 (#42) | P8 r33-35 | 1 | candidate |
| 92 | The log's margins: the only personal record of daily life; re-copying the inherited records would erase the old marks | u5:CC-19 (#44,#42) | P3 r131; P7 r63; P8 r4, r34, r36; sp r21 | 2 (u5 RF-10) | candidate |
| 93 | The golden copy: the master kept cold on site; copies go out by the relay | u5:CC-21 (#75) | sp r14, r32; P8 r40 | 1 | candidate |
| 94 | A master copy of the catalog readable without the supply; function only, no medium chosen | u4:67 (#40,#41,#36) | sp r44, r55 | 3 (u4 RF-4) | candidate (conditional; DEC-1534) |
| 95 | The reading guide kept with every record series, for a keeper who never saw the work done | u4:52 (#35,#40,#41) | sp r21, r59; P4 r112; P7 r63 | 2 (u4 RF-2) | candidate (DEC-1532) |
| 96 | The keepers' running book of method notes and working guides, added to over decades; a record alone does not keep a practice alive | u5:CC-25 (#62,#75) · u9:28 (#77,#92,#93) | sp r21, r59; P7 r60, r63-65; P8 r34-36 | u9 3 | candidate (DEC-1642) |
| 97 | The lessons record: what failed and what changed; not a law, test or qualification | u9:29 (#92) | P7 r63; P8 r34, r36 | 1 | candidate |
| 98 | The station's working manuals among the inherited records, read at the work | u8:59 (#91) | P7 r63; P8 r4 | 1 | candidate |
| 99 | The sealed, numbered deposit box, never opened by the keepers | u4:49 (#34,#36) | sp r13-14, r17, r40; P7 r9; P8 r33 | — | candidate (DEC-1527) |
| 100 | The box-position index and its labels: a holding found without opening | u4:51 (#34,#38,#39) | sp r17; P7 r9; P8 r35 | — | candidate |
| 101 | The shelf photograph returned as receipt by the wire | u4:66 (#34) | P8 r33-36; P7 r40 | 1 | candidate (conditional: who deposits) |
| 102 | The century test container, opened at long intervals | u4:61 (#34,#38) | sp r14, r17; P4 r134 | 2 (u4 RF-3) | candidate (conditional; no interval) |
| 103 | One-meter core tubes on rolling racks | u4:62 (#33) | P7 r5; P3 r116 | 1 | candidate (comparable) |
| 104 | A seal on each cold-hall door showing whether it was opened | u4:69 (#36) | P3 r116; P7 r26 | 1 | candidate; entry rule held (DEC-1535) |
| 105 | The store's level gauge, read by hand and readable from outside: the winter made visible | u2:45 (#94,#28) · u6:38 (#56,#55) · u8:53 (#81,#72) | P3 r141-142; P4 r100; P8 r18 | u8 2 | candidate; the store's form unwritten |
| 106 | The posted board in the hub: the hour, the store's level, road open or shut, the relay's passes, field-safety news; no week | u2:35 (#7,#15,#14) · u7:44 (#58,#97,#96) · u9:26 (#80) | P3 r142; P4 r100; P7 r22-23, r40, r66; P8 r75 | u7 waits (DEC-1616) | candidate; who posts it held (DEC-1620) |
| 107 | The instrument-state board in the warm hall | u6:39 (#52,#53) | P8 r34; sp r55 | 1 (#52/#53 once) | candidate |
| 108 | The warmth board where the out-of-step post the hour they will rest | u2:34 (#15) | P3 r146; P4 r83, r113, r145; P7 r22 | 1 | candidate (conditional: one night or several; DEC-1482) |
| 109 | The shown hour: the clock's hour in every warm room and on a clock face at the hub; an hour, never a rota | u1:36 (#24,#6) · u2:28 (#27,#7) · u3:29 (#50,#51,#18) · u7:53 (#58,#60,#67) | sp r10; P4 r84-85; P7 r22, r66; P8 r75 | — | candidate; keeper unwritten (DEC-1471, DEC-1488) |
| 110 | The master clock the made night is kept by, and the post clocks kept to it; slow to restart; among the last loads cut | u5:CC-13 (#75,#48) · u8:55 (#74,#73) | sp r10, r44; P3 r141-142; P4 r85, r100; P7 r22, r66 | u8 2 | candidate; keeper unwritten (DEC-1559, DEC-1598) |
| 111 | The hour signal: indoors only, if at all; form not chosen; never in the ring | u5:CC-12 (#48,#47,#43) · u9:25 (#80,#87,#88) | sp r10; P3 r74, r77-78; P4 r84-85; P7 r22 | u5 2; u9 3 | held (low; DEC-1556, DEC-1557, DEC-1641; conflict 5) |
| 112 | Two clocks on one wall in the out-of-step rooms: the made night's and the relay's | u9:24 (#80,#92) | sp r10; P3 r118; P4 r85; P7 r22; P8 r75 | 2 (u9 RF-6) | candidate (form only; DEC-1640) |
| 113 | The relay's pass table or board: next contact windows, computed ahead, beside the city's clock | u5:CC-15 (#48,#47) · u7:52 (#67,#60) | P3 r118; P4 r85, r130; P8 r75 | — | candidate |
| 114 | The fault call that wakes a relay keeper or mender before morning | u1:26 (#3) | P3 r118; P4 r85, r113, r130 | 1 | candidate |
| 115 | The draw log at the store, written by the drawing trade | u1:25 (#5,#2) | P3 r141-142; P7 r23 | 1 | candidate; reading and allocating held |
| 116 | The laying-in tally, read against the falling store | u9:40 (#88,#80) | P3 r142; P4 r100; P7 r23 | — | candidate |
| 117 | The arrivals log or season's manifest at the road's end | u3:82 (#9) · u4:65 (#32) | P7 r33, r50; sp r44 | — | held (DEC-1521; u2 null 116; conflict 8) |
| 118 | The outdoor ledger or lifting register: what is set down, where, each building's level, when last lifted | u7:59 (#58) · u9:39 (#89) | sp r1; P3 r127, r143, r154; P4 r103; P7 r27; P8 r36, r45 | — | candidate |
| 119 | Accumulation stakes | u1:27 (#22) | sp r11; P3 r60 | 1 | candidate (source line UNVERIFIED) |
| 120 | Level marks on every building and instrument, read before lifting | u1:28 (#23) | P3 r60, r95, r127; P4 r103; P7 r27 | 1 | candidate |
| 121 | The survey mark re-taken yearly: how far the city has moved on its ice | u1:29 (#23) · u3:32 (#51) | P3 r60, r95; P4 r103 | — | candidate |
| 122 | Sky-fixed reference marks | u5:CC-31 (#43) | P3 r60, r95, r127 | — | candidate (inference, unresearched) |
| 123 | Marker poles on the crossings and the quiet ground's edge, lifted each light season (~6-8 cm a year, Phase 3 row 60's basis); distance back to warmth, never anyone's reserve | u3:33 (#11) · u4:55 (#32) · u7:60 (#67,#58) · u8:50 (#81,#85) | P3 r59-60, r105, r107, r127; P4 r92, r103, r139; P7 r27, r29, r43; P8 r45 | u8 2 | candidate (conditional: layout; DEC-1594-1596) |
| 124 | The gauge post left unlifted, whose sinking reads the years | u3:34 (#11) | P3 r107, r127 | 1 | candidate |
| 125 | The raised door | u3:35 (#11) | P3 r127; P4 r103 | 1 | candidate (conditional: the lifting practice) |
| 126 | Lifting gear and raised footings: props, jacks, shims, columns; a yearly check | u5:CC-30 (#76) · u6:44 (#65) · u7:58 (#58,#67) | P3 r127; P4 r103, r106; P8 r45, r46a | — | candidate |
| 127 | Liftable legs, platforms, masts and bases | u4:68 (#31) · u9:33 (#93,#89) | P3 r105, r127; P4 r103, r106; P8 r41, r45 | — | candidate (DEC-1643) |
| 128 | Works built to be lifted out whole, without trace | u9:34 (#89) | P3 r143; P8 r45 | 1 | candidate |
| 129 | Laid walkways lifted each year | u5:CC-29 (#42) | P3 r60, r107, r127; P4 r103 | 1 | candidate |
| 130 | Buildings shipped in sections in the light months, anchored for firn | u1:35 (#23) | P3 r73, r127; P4 r96; P8 r3 | 1 | candidate |
| 131 | The rescue carry at each warm door: an insulated wrap and a hand-drawn frame; no heating technology | u1:30 (#5) · u7:55 (#59,#58) | P4 r107, r138, r146; P7 r30 | — | candidate (DEC-1469, DEC-1623) |
| 132 | The hand sled for loads moved on foot | u4:59 (#31,#36) · u7:54 (#67,#58) | P4 r91, r103, r138; P3 r59 | — | candidate (DEC-1533, DEC-1623) |
| 133 | Threshold gear at every warm door: glove racks of several weights, coat racks, boot bar, set-down shelf | u1:31 (#5) · u6:41 (#66) · u7:47 (#58,#67,#59) | P3 r121; P4 r81, r94; P8 r43, r55-56, r59, r130 | — | candidate (function only) |
| 134 | The shared kit store or pool: gloves, coats, spares lent, called in before the road shuts | u2:40 (#30,#94,#14,#8) · u6:42 (#52) · u7:46 (#67,#58,#59) | P4 r81, r96, r131; P8 r38, r41, r54-56, r59, r61 | u7 once | candidate |
| 135 | The coat at the cold door; small warmed boxes for electronics in the cold rooms | u4:57 (#33,#38) | P3 r117; P8 r59 | — | candidate (corroborates) |
| 136 | Static handled at doors: earthed handles, earthing points, bleeding floors, mats, wipe-down; equipment only | u7:48 (#59) · u9:27 (#92) | P3 r97-98, r121; P4 r104; P8 r35, r43 | — | candidate |
| 137 | Light-keeping covers and shutters on warm-room windows, drawn at the clock's hour | u1:33 (#5,#6) · u2:36 (#7,#13,#21,#8) · u3:42 (#20) · u5:CC-28 (#62,#76) · u9:37 (#87,#77) | P3 r78, r110, r134, r155, r157; P7 r29 | u1 2; u2 3 | candidate (conditional: the discipline and what the city observes by) |
| 138 | Shutters darkening rest rooms under the midnight sun (the made-night half) | u7:50 (#59) · u1 RF-9 (#5,#6) | P3 r78, r134 | — | held (DEC-1470, DEC-1622) |
| 139 | Hooded low lamps of a narrow warm color on the few lit paths | u1:38 (#1,#2) · u3:36 (#16,#17,#20,#78) · u6:43 (#66) | P3 r78, r110, r157; P7 r29 | u1 3; u3 once | candidate (conditional) |
| 140 | A low hand-light pointed at the ground near the instruments | u2:37 (#7,#8,#15,#21) · u3:37 (#16,#78) | P3 r78, r110; P7 r29 | — | candidate (conditional) |
| 141 | The "someone is charging" notice | u1:34 (#5,#6) | P3 r78, r144; P4 r83, r85, r113 | 1 | candidate (conditional: several nights) |
| 142 | The presence marker or worker's lock on an instrument's controls while someone is on it | u5:CC-26 (#76) · u6:37 (#64) | P3 r65, r109, r117; P4 r92, r95, r107; P7 r43, r57; P8 r41 | — | candidate as a thing; rule held (DEC-1578) |
| 143 | The out-and-back board or slate | u5:CC-27 (#62,#47,#48,#76) · u7:45 (#58,#67,#97) · u8:60 (#82,#73) | P7 r43, r57; P4 r92, r107, r146 | — | held (DEC-1560, DEC-1621, DEC-1600; conflict 7) |
| 144 | The quiet or switch-off notice at the ring's edge | u7:56 (#58,#97) · u8:61 (#74) | P3 r78; P7 r29, r57 | — | held (DEC-1601, DEC-1602, DEC-1624; conflict 6) |
| 145 | A carried signal set for every outdoor bout | u2:44 (#7,#94) | P4 r92, r107; P7 r30 | — | candidate |
| 146 | A locator carried on outdoor bouts | u4:58 (#32,#31) | P4 r107, r146; P7 r30, r57 | — | candidate; practice held |
| 147 | Reflective marking on outdoor kit and posts | u7:49 (#58) | P3 r110, r157; P4 r146; P7 r30 | 1 | candidate (function only) |
| 148 | A kit at every outlying instrument for whoever is caught there | u4:64 (#31,#32) | P4 r107; P7 r30, r57 | — | held (Phase 7 form; contents wait) |
| 149 | Spares kept at each outlying instrument | u8:51 (#73,#81) | P4 r102; P8 r38, r42 | — | candidate |
| 150 | The dark's spares shelf, laid in during the light months | u2:42 (#7) | P8 r38; P4 r102 | 1 | candidate |
| 151 | The tagged spare: who set it there and when | u2:43 (#15) | P8 r38 | 1 | candidate |
| 152 | Retired instruments and parts kept to learn on and strip | u2:41 (#30) | P8 r38 | 1 | candidate (source line UNVERIFIED) |
| 153 | The discard pile at the road's end, read for parts before haul-out | u2:47 (#28,#26) | P4 r96; P8 r38 | once | candidate (light months only; DEC-1493) |
| 154 | Equipment and instruments assembled from kept spares: the composite instrument | u6:45 (#56,#55) · u9:30 (#93,#77) | P3 r73; P8 r3, r38, r42 | u9 2 | candidate |
| 155 | Home-built instruments made in free hours | u9:31 (#77) | P4 r126; P8 r3, r38, r69 | 1 | candidate |
| 156 | The test bench in the warm workshop | u9:32 (#77) | P7 r4; P8 r42 | 1 | candidate |
| 157 | The warm twin: an indoor spare on which a fix is tried first | u9:38 (#92) | sp r12, CF-3; P4 r102; P8 r38, r41 | 1 | candidate (inference) |
| 158 | Floors with nothing fixed, in rooms on firn | u9:42 (#93) | P3 r60, r95 | 1 | candidate (inference) |
| 159 | Tools older than the city, still in use | u5:CC-23 (#45) | P3 r126; P8 r4, r38 | 1 | candidate |
| 160 | The city's oldest running machine, older than its keeper's tenure; plant, never heritage | u3:41 (#16,#19,#9) · u8:54 (#70) | P3 r126; P8 r4, r38, r42, r92 | u3 RF-1 | candidate |
| 161 | The repair that became the standard part; no name or mark | u5:CC-24 (#42) | P8 r42 | 1 | candidate |
| 162 | The never-opened instrument, kept running until it breaks; the seam runs through it | u5:CC-14 (#49,#76) | P3 r60, r126, r128; P8 r34 | — | candidate |
| 163 | A recovery tool made on site for a stuck part | u4:60 (#32) | P4 r102; P8 r42 | 1 | candidate |
| 164 | A non-striking frost tool | u3:44 (#12) | P3 r99; P4 r95, r99; P8 r41, r46a | 1 | candidate |
| 165 | Long-reach tools for low work | u9:41 (#90) | P4 r93; P8 r46a, r57 | 1 | candidate (inference) |
| 166 | Outdoor mechanisms built dry, few moving parts | u4:56 (#41) | P8 r41; P3 r65 | 1 | candidate |
| 167 | Thermometers that do not freeze | u4:63 (#31) | P8 r41; P4 r95 | 1 | candidate |
| 168 | Test gear in a site version | u2:48 (#30) | P3 r100 | 1 | candidate |
| 169 | The inspection crawler riding a mast or line | u5:CC-22 (#75) | sp CF-3; P8 r41 | 1 | candidate (physical fit unresearched) |
| 170 | The sky-glow meter at the ring | u3:38 (#16,#17) | P3 r149, r155 | — | candidate |
| 171 | Emission and interference monitors at the ring; a posted air reading after the warm hours | u7:61 (#58,#96) | P3 r149-150, r155 | — | held (reserved; DEC-1626) |
| 172 | The portable interference finder | u3:45 (#18,#16) | P3 r74, r78; P7 r29 | — | candidate (conditional) |
| 173 | Shielded enclosures for emitting appliances and carried devices; never a robot's body | u3:39 (#18) | P3 r78; P7 r29 | 1 | candidate (conditional; DEC-1509) |
| 174 | The city's own channel, a band the instruments do not watch | u3:40 (#16,#18,#19) | P7 r25, r30; P8 r75 | 3 (u3 RF-9) | candidate (conditional; DEC-1510) |
| 175 | Wired lines inside the ring in place of wireless | u3:46 (#18) | P8 r46e | 1 | candidate (conditional: bands) |
| 176 | A wired call line from each outlying instrument to the warm core | u8:52 (#81,#74) | P3 r78; P4 r107, r146; P7 r30 | 2 | candidate as infrastructure; practice held (DEC-1597) |
| 177 | Keys to the kept-cold rooms held by few | u2:46 (#14) | P3 r116-117 | 1 | candidate |
| 178 | A small instrument for residents' own looking, booked by nobody | u2:39 (#7) | P4 r120, r126; P7 r77; P8 r69 | 1 | candidate; the stillness cost stands |
| 179 | The watch sheet, for chosen-science watchers only | u3:43 (#51,#50) | P4 r120, r126; P7 r77 | — | candidate (narrowed; DEC-1511) |
| 180 | What is never switched off: the charging warmth | u2:49 (#94) | P4 r101; P7 r23 | 1 | candidate (source line UNVERIFIED in part) |
| 181 | Sealed goods that arrive swollen | u1:32 (#24) | P8 r20; P3 r98 | 1 | candidate (low; inference) |
| 182 | The haul timetable posted at the road's end for the light months | u1:37 (#1) | P4 r96, r143; P7 r41 | 1 | candidate (conditional: the road) |
| 183 | The sealed-season task list, the list only | u9:35 (#92) | P3 r136; P4 r143; P7 r23, r33 | 1 | candidate |
| 184 | Every piece of outdoor waste carried back in | u9:36 (#89,#77) | P3 r143; P4 r96 | — | candidate |
| 185 | Set-out exposures left on the dome for long spans | u1:39 (#22) | sp r1; P3 r107 | 1 | candidate |
| 186 | Warm doors without locks | u7:62 (#58) | P7 r80, r85-86; P4 r146 | 1 | candidate |
| 187 | Rest halls without inner doors | u7:63 (#58) | P4 r90; P7 r80 | 1 | held (DEC-1627) |
| 188 | A manual drive on each instrument mount | u6:46 (#63) | P3 r65, r141-142; P4 r95; P8 r41, r58 | 1 | held (DEC-1579) |
| 189 | An air-supported cover | u6:49 (#69) | sp r55 | 1 | held (not adopted; unresearched in this cold) |
| 190 | The handling glove for cold optics | u5:CC-32 (#76) | P3 r52, r90, r97; P8 r56 | 1 | held (reason open; DEC-1561) |
| 191 | The carried reference clock | u5:CC-33 (#48) | P4 r85, r113, r145 | 1 | held (DEC-1562) |
| 192 | A sealed record laid into the cold, or set into the snow on purpose to be read by digging | u4:97 (#40) · u5:CC-34 (#42) | sp r1; P3 r127, r154 | — | held (monument hold, `DR-148`; DEC-1541, DEC-1563) |
| 193 | An older record found beneath a later one | u8:58 (#79) | P3 r127-128, r154 | 1 | candidate (inference; DEC-1599) |
| 194 | A record signed by both parties' staff at the shared outpost (relation) | u8:57 (#91) | P7 r12, r42 | 1 | candidate (relation only) |
| 195 | A lone-worker alarm carried on outdoor bouts | u3:76 | P7 r43, r57 | — | held (DEC-1516) |

### (3) People as role-archetypes (roles only; no name anywhere)

| # | Kunlun form | From (unit:item, pick row) | Attaches to (pass row) | Roots | Standing |
|--:|---|---|---|---|---|
| 196 | The cross-trained, many-handed upkeep hand: clears, lifts, re-levels, runs parts, mends, covers other trades through the dark; the commonest figure | u1:40 (#5,#24) · u7:67 (#58,#59) | P4 r106, r128, r143; P7 r3, r9; P8 r42 | u1 convergent | candidate (the general answer) |
| 197 | The upkeep worker who walks the haul out to the yard | u4:84 (#31) | P4 r128 | 1 | candidate |
| 198 | The long-serving upkeep hand who has outlasted every program | u6:54 (#56) | P4 r106, r128; P8 r42 | 1 | candidate |
| 199 | The two-season worker: outdoor upkeep in the light, repair and record work through the dark | u5:CC-39 (#43,#44,#76) | P3 r134, r139; P4 r106, r128, r143 | 3 | candidate |
| 200 | The keeper who holds the unwritten layer of an instrument, plant or set of structures; her rounds the only early warning of slow failure; no death forces a handover | u1:41 (#3,#2,#5,#4) · u5:CC-36 (#75) | P3 r65, r99; P4 r95; P7 r64 | u1 4 | candidate; not the Elder position |
| 201 | The keeper who has held one series for her whole working life | u3:54 (#51,#9) · u4:75 (#39,#38,#35) | P4 r111, r134; P7 r64, r78, r129 | — | candidate; not the Elder |
| 202 | The keeper of the spares and tool store, who starts a newcomer on cleaning and sorting | u1:42 (#3,#24) · u9:49 (#92,#93) | P4 r102; P7 r60, r72; P8 r38, r50 | — | candidate |
| 203 | The maker of the missing part: mender, parts-maker, machinist shaping road-brought stock; makes the tool to free a stuck part | u1:43 (#1,#3,#24) · u3:49 (#9,#19,#50) · u4:78 (#32) · u5:CC-47 (#76,#44,#46) · u6:56 (#54,#56,#55) | P4 r102; P7 r4; P8 r3, r42, r88 | u3 RF-1 3 | candidate |
| 204 | The veteran mender whose fixes became the standard part | u5:CC-46 (#42,#75) | P4 r106; P7 r64; P8 r42 | 2 | candidate |
| 205 | The mender at the salvage shelves in free hours | u6:57 (#56,#55,#66) | P8 r42, r88 | 3 (u6 r15) | candidate |
| 206 | The plant's keeper or plant watch, through every dark hour | u1:44 (#22) · u7:68 (#58,#59) | P3 r76, r141; P4 r111, r113, r145, r149; P7 r45; sp r44 | — | candidate (low; conditional: the supply's form; DEC-1467) |
| 207 | The fault-mender on call at any hour for instrument, running-part and relay faults | u1:45 (#3) · u2:54 (#14,#7,#21) | sp r18; P3 r118, r156; P4 r106, r113, r130; P8 r42 | — | candidate |
| 208 | The lone night keeper at the relay, resting within call | u6:50 (#64,#65) · u8:66 (#73,#74,#85) | sp r18; P4 r113, r130, r145; P7 r44, r75 | u8 3 | candidate (conditional; DEC-1576, DEC-1587) |
| 209 | The keeper on the orbit's clock, whose shift starts later each day | u9:48 (#92) | sp r18; P3 r118, r146; P4 r85, r130; P7 r75 | 1 | candidate (conditional) |
| 210 | The one awake through the made night, at a warm room or on the round, who passes a fault or an overdue call on | u1:47 (#5,#24) · u3:75 · u4:81 (#32,#36,#31) · u5:CC-45 (#62) · u9:46 (#87,#92,#80) | P3 r118; P4 r113, r130, r146; P7 r30, r50, r75, r139 | u9 3 | held (DEC-1472, DEC-1505, DEC-1539, DEC-1645; conflict 10) |
| 211 | The fetcher: goes out for the overdue or one run low; never a guard; role only | u2:52 (#14,#7,#26,#27,#28,#30) · u3:59 (#10,#18) · u6:59 (#56,#66,#63,#68,#52) · u7:75 (#67,#59,#58) · u8:76 (#83,#81,#82,#72) · u9:45 (#80,#92,#89,#88,#87) | P4 r107, r146; P7 r30, r43, r57, r139; P8 r105 | u2 2 (+1 region); u6 4; u8 4; u9 4 | held (DEC-1495, DEC-1604, DEC-1628, DEC-1644; conflict 9) |
| 212 | The pairing role: the inside partner, the accompanying watcher, a pair on an outlying instrument | u6:63 (#57,#64) · u7:76 (#60,#58) · u8:79 (#73) | sp CF-3; P7 r43, r57; P4 r110 | u7 RF-9 2 | held (DEC-1582, DEC-1606) |
| 213 | The haul crew of the light months | u1:46 (#5,#6) · u2:62 (#13) | P4 r96; P3 r79 | — | candidate (conditional: the road) |
| 214 | The seasonal hauler who comes up with the fill and leaves before the road shuts | u7:73 (#59) | P7 r33, r76; P4 r131 | 1 | candidate |
| 215 | The loader of the return haul | u8:75 (#71) | P3 r143 | 1 | candidate |
| 216 | The haul-sorter; the first post a newcomer is given | u2:56 (#26,#95) | P4 r96, r115, r125; P7 r60, r67; P8 r38 | — | candidate |
| 217 | The gleaner of the discard pile | u2:55 (#28,#26) | P8 r38; P4 r96 | once | candidate (DEC-1493) |
| 218 | The receiver at the road's end for the kept-cold rooms: greets arrivals, checks deliveries, numbers boxes, fits what comes into the cold rooms; who deposits unwritten | u3:50 (#10,#12) · u4:70 (#34) · u9:56 (#86) | sp r13; P3 r79, r136; P4 r96, r128; P7 r31, r35-36; P8 r42 | — | candidate (DEC-1536) |
| 219 | The outgoing keeper at a handover and the incoming one at her shoulder | u1:48 (#1) | P7 r60; P8 r50; P4 r125 | 1 | candidate |
| 220 | The day hand who readies the instruments for a night she will not see | u1:51 (#1) | P4 r128-129 | 1 | candidate |
| 221 | The morning certifier who reads what was recorded while the city rested and marks the gaps | u5:CC-44 (#62) | P3 r109, r146; P4 r79, r83-85; P8 r34, r36 | 1 | candidate |
| 222 | The night planner who builds each observing night's plan | u5:CC-40 (#62) | P3 r133; P4 r79, r129; P7 r4 | 1 | candidate |
| 223 | The hour's crew, who give the hour out and never set it | u5:CC-41 (#47,#48) | P3 r77; P7 r22 | 2 (u5 RF-8) | candidate; setter unwritten |
| 224 | The teacher of the hour: receives newcomers, walks them to the charging place at the clock's hour, the safe half first | u1:54 (#29,#5) · u2:57 (#13,#30,#26) · u6:61 (#52,#54) · u9:47 (#80) | P7 r60, r66-67; P4 r115, r125 | — | candidate (never an office) |
| 225 | The guide-partner a newcomer meets weekly through her first light months | u6:60 (#53) | P7 r60; P8 r50 | 1 | candidate |
| 226 | The seasoned keeper and her learner | u9:50 (#92,#80,#93,#77) | P4 r125; P7 r60; P8 r50 | 3 (u9 RF-10) | candidate (corroborates P7 r60) |
| 227 | The on-call keeper who trains her successor at the bench | u7:66 (#59) | P7 r60, r64; P4 r125, r129-130; P8 r50 | 1 | candidate |
| 228 | The keeper who finishes a newcomer on the city's own instruments | u8:68 (#70) | P7 r60, r62; P4 r125 | 1 | candidate |
| 229 | A robot made here who learns a working house's upkeep beside a keeper | u8:69 (#85) | P7 r60-61; P4 r125; P8 r50 | 1 | candidate (conditional: a chamber here) |
| 230 | The placed learner with one project | u1:52 (#29) | P7 r60; P4 r125 | 1 | candidate (DEC-1464) |
| 231 | The newcomer who copies the inherited logs as her first task | u3:56 (#11,#12) | sp r21, r59; P4 r125-126; P7 r60, r63 | — | candidate |
| 232 | The newcomer who gives a talk to the company | u7:74 (#58) | P7 r66; P4 r115 | 1 | candidate |
| 233 | The one who finds a warm place for a traveler caught by the closure: care, not admission | u1:53 (#24,#23) | P7 r33, r50 | — | candidate |
| 234 | The traveler or passer caught by the closing road | u7:72 (#60) · u9:58 (#87) | P7 r33, r50, r88, r131 | — | candidate (corroborates) |
| 235 | The keeper of the arrival room | u8:74 (#81,#84) | P4 r115, r131 | — | candidate |
| 236 | The room-roll keeper; never the holder of who is carried | u7:71 (#59) | P7 r33, r120 | 1 | candidate |
| 237 | The keeper of the rest building; never the allocator of warmth | u2:50 (#15,#8,#7) | P7 r3; P3 r115, r146; P4 r83, r89 | — | candidate (role only; DEC-1494) |
| 238 | The one who goes ahead to warm the room | u9:43 (#77) | P3 r89, r145-146; P4 r89-90, r118 | 1 | candidate |
| 239 | The free-time watcher: takes unbooked instrument time, logs it, joins the record, opens an instrument for others | u2:53 (#13,#15,#14) · u3:55 (#51,#17) · u7:77 (#96,#97) · u8:72 (#74) | P4 r120, r126; P7 r77; P8 r69 | u2 2+1 | held (reserved; DEC-1629; conflict 11) |
| 240 | The keeper who shows the sky to residents outside astronomy | u1:49 (#5) | P4 r80, r120, r126 | 1 | candidate |
| 241 | The keeper who shows the warm rooms what the instruments saw | u3:57 (#50) | P4 r80 | 1 | candidate |
| 242 | The free-share restorer of a retired instrument, who teaches on it | u6:58 (#69,#63,#65) | P4 r120, r126; P7 r77 | — | candidate |
| 243 | The free-hours instrument maker | u9:51 (#77) | P4 r126; P7 r64, r77; P8 r69 | 1 | candidate |
| 244 | The re-reader of old records in her own time | u5:CC-38 (#42,#61) | P3 r128; P4 r126; P7 r77; P8 r69 | — | candidate |
| 245 | The free-time hand who cleans, counts, sorts or catalogs holdings | u4:79 (#37,#25) | P4 r126, r162; P7 r77 | — | candidate |
| 246 | The volunteer keeper of a shared store; no club form | u7:69 (#58) | P4 r126; P7 r14 | 1 | candidate |
| 247 | The keeper of the inherited papers: sorts them into the archive, consulted on what they say; never an Elder or bearer of tradition | u2:59 (#14) · u5:CC-51 (#45,#42,#47) | sp r17, r21; P7 r63, r129; P8 r4, r33 | — | candidate (DEC-1496) |
| 248 | The keeper who goes back to the record to test a reading or settle a method | u4:77 (#25,#38) | P7 r63; sp r21 | — | candidate; who settles unwritten |
| 249 | The reconstructor of a lost method from the records | u5:CC-48 (#46) | sp r59; P7 r63 | 1 | candidate |
| 250 | The archive reader who looks for what later entries covered | u8:71 (#79) | P3 r128; P8 r35 | 1 | candidate |
| 251 | The record supervisor | u5:CC-42 (#43) | P7 r63; P8 r36 | 1 | candidate |
| 252 | The second reader who checks readings she did not make | u5:CC-35 (#44,#47,#43,#48,#61) | sp r12, CF-3; P7 r43, r57, r63; P8 r36 | 3 (u5 RF-11) | candidate; any pairing rule held (DEC-1564, DEC-1565) |
| 253 | The transcriber of the instrument logs | u4:76 (#31) | P8 r34, r36, r90 | 1 | candidate |
| 254 | The one who writes down what was decided and why | u9:55 (#92) | P7 r63; P8 r36 | 1 | candidate |
| 255 | The keeper who writes the crossing guide | u5:CC-37 (#62) | P7 r64-65 | 1 | candidate |
| 256 | The hand-reader: goes out at set hours to read by eye what the instruments also record | u2:63 (#13,#14) · u3:47 (#9,#10,#11,#12) | P4 r79; sp r12, r17, CF-3 | u3 RF-11 | candidate |
| 257 | The daily observer of the dome's own air and deposit | u8:65 (#81) | sp r1, r11; P7 r4; P3 r56; P4 r106 | 1 | candidate |
| 258 | The keeper of house and instruments both | u3:48 (#9) | P4 r106, r128-129; sp r17 | 1 | candidate; store part held (row 261) |
| 259 | The morning reader of gauges, voice of conditions: instruments, road and store, posted or spoken | u3:81 · u9:44 (#80) | P3 r142; P4 r100; P7 r23, r31; P8 r75 | — | held (DEC-1520; conflict 12) |
| 260 | The store reader who reads the gauge and weighs out the day's draw | u2:61 (#94) | P7 r23 | 1 | held (DEC-1497; DEC-1512; conflict 13) |
| 261 | The keeper of the store's laying-in list and order | u3:80 | P7 r23 | — | held (DEC-1512) |
| 262 | The store-and-handout keeper of siligel and coolant: hands out, never reads or decides | u3:53 (#12) | P8 r20, r80; P7 r23 | 1 | candidate |
| 263 | The keeper of the crossings and marker-lifter | u3:51 (#11) · u8:67 (#81) | P4 r103, r106; P3 r109, r127 | — | candidate |
| 264 | The quiet-keeper: traces a new light or emission and visits its owner with the reading and a part; no enforcement | u3:52 (#18,#17,#16) | P3 r74, r78; P7 r29, r55, r88, r90 | — | candidate (conditional) |
| 265 | The traveling or visiting tender of outlying instruments that run alone | u3:58 (#19) · u9:52 (#90) | P4 r79, r139; P3 r117-118 | — | candidate |
| 266 | The walk-round tender who walks an instrument before each run | u6:52 (#64) | P3 r94, r117; P4 r79, r93 | 1 | candidate |
| 267 | The mast tender who climbs above the lid | u6:53 (#64) | P3 r94, r105; P4 r93 | 1 | candidate |
| 268 | The keeper who answers for her own set of instruments; the assigner held | u8:63 (#79,#73) | P4 r129; P7 r4 | — | candidate |
| 269 | The duty keeper who watches every instrument from one place and calls the trade | u8:64 (#74) | P3 r117, r120; P7 r4 | 1 | candidate |
| 270 | The duty keeper of the warm room who keeps the log of rounds into the cold | u4:82 (#36) | P3 r120 | 1 | candidate |
| 271 | The vault keeper at the crossing who hands items out of the cold | u5:CC-43 (#42) | P3 r116, r121 | 1 | candidate |
| 272 | The keyholder of the cold halls, a role only | u4:72 (#34,#36,#38) | P7 r26 | — | candidate; access held (DEC-1537) |
| 273 | Two keepers by custody form (custodian; working-bank keeper) | u4:71 (#34,#38,#37) | P7 r26; sp r40 | — | held (DEC-1527) |
| 274 | The line keeper at the ice-core line; the core logger | u4:73 (#32,#33) | P7 r5 | — | candidate |
| 275 | The driller who keeps the drill's hours | u4:74 (#32) | P4 r113; P7 r75; P8 r46b, r88 | 1 | candidate (conditional; DEC-1538) |
| 276 | The tender of instruments for absent owners | u4:80 (#31) | P7 r4, r24; P4 r129 | 1 | candidate |
| 277 | The keeper who has stepped back and still comes for the morning news | u4:83 (#35) | P4 r118, r133; P7 r64 | 1 | candidate |
| 278 | The only one of her trade inside the closure, helped only over the wire | u7:64 (#59,#58) | P7 r40; P4 r102 | 2 | candidate |
| 279 | The lone keeper of an outlying instrument or refuge through the dark core | u7:65 (#58,#67) | P4 r113, r129-130, r145; P7 r75 | — | candidate |
| 280 | The carer everyone turns to in the dark; the trade canon, the form not | u7:70 (#58) | P7 r16; P4 r109, r151 | 1 | candidate |
| 281 | The conciliator of a work team, never of the city | u2:58 (#94) | P4 r143; P7 r79, r90 | — | candidate (role only; crew scale) |
| 282 | The light-months surface crew | u5:CC-49 (#76) | P3 r134; P4 r106 | 1 | candidate (coatings unresearched) |
| 283 | The lifting crew | u5:CC-50 (#76) | P3 r127; P4 r106 | 1 | candidate |
| 284 | The light-months work crew of upkeep hands | u9:57 (#77,#80) | P3 r109, r134; P4 r106, r128 | — | candidate |
| 285 | The surface keeper who counts what is set down and what has gone under | u6:62 (#55) | P3 r127, r143; P7 r27 | 1 | candidate (counting only; DEC-1581) |
| 286 | The wire mender of the city's own stretch of line | u8:70 (#72) | P8 r46e; P7 r28 | 1 | candidate |
| 287 | The keeper of the oldest running machine | u8:73 (#70) | P3 r126; P8 r4 | 1 | candidate |
| 288 | The veteran link keeper | u6:55 (#64) | sp r14; P4 r130 | 1 | candidate |
| 289 | The long-serving night keeper | u2:51 (#7,#15) | P4 r113, r129-130; P7 r75-76 | — | candidate |
| 290 | The engineer who stays with her build through test | u9:53 (#93) | P8 r39; P7 r12 | 1 | candidate |
| 291 | The keeper who mends what she watches with | u9:54 (#93,#77) | P7 r4; P8 r42, r92 | — | candidate |
| 292 | The voice at the far end of the relay, met only as signal (relation) | u6:51 (#64) | P8 r77 | 1 | candidate (relation only) |
| 293 | The road-wise guide of the city's stretch in the open season | u1:50 (#23,#22) | P7 r31, r48; P4 r131 | — | candidate (conditional; DEC-1473) |
| 294 | The keeper of the city's stretch of road | u2:60 (#8) · u8:80 (#72,#73) | P7 r31, r48, r139 | — | held (DEC-1607; conflict 14) |
| 295 | The keeper who does not read what crosses the line | u8:78 (#73) | P7 r25 | 1 | held (DEC-1605) |
| 296 | The clock-carrier | u5:CC-52 (#48) | P4 r85, r113, r130 | 1 | held (DEC-1562) |

### (4) Settings

| # | Kunlun form | From (unit:item, pick row) | Attaches to (pass row) | Roots | Standing |
|--:|---|---|---|---|---|
| 297 | The handover at the clock's hour: upkeep leaves the ring as the instruments' night begins, unfinished outdoor work taken down; both keepers present; the certifier takes the instruments back | u1:55 (#1) · u5:CC-55 (#62) · u8:86 (#73) | sp r10, r18; P3 r77, r109, r146; P4 r79, r83-85, r95, r103; P7 r22 | — | candidate (conditional: the discipline); no rule |
| 298 | The day crew and the watch who rarely meet; the shared hour wearing thin | u1:56 (#1,#2) · u2:70 (#14,#15) | P4 r85, r113, r128-129, r135, r145; P3 r156 | — | candidate |
| 299 | Quiet at all hours around the charging rooms; one trade's night another's working hour | u1:57 (#5,#6) · u7:82 (#67,#97) | P4 r83, r85, r113; P3 r144 | — | candidate (conditional: several nights) |
| 300 | The over-the-shoulder handover | u1:58 (#1) | P7 r60, r63; P8 r50 | 1 | candidate |
| 301 | The sweep for dropped hard things before they sink; no interval | u1:59 (#5) · u5:CC-74 (#62) | sp r1; P3 r73, r107, r127, r143; P4 r102; P8 r38, r42, r45 | — | candidate |
| 302 | The clearing after an outdoor job; disturbed ground reused first | u7:85 (#97,#58) | P3 r127, r143; P7 r27 | — | candidate |
| 303 | Nothing left at the ring | u6:74 (#66) | P3 r143; P8 r45 | 1 | candidate |
| 304 | Two seasons of work: the dark core running, the light months upkeep and building; the upkeep crews own the ring | u1:60 (#3) · u6:67 (#52) | P3 r133-134, r139; P4 r96, r106 | — | candidate (corroborates) |
| 305 | The light-months repair season: free-share hands help lift the oldest structures; never a holiday | u5:CC-57 (#44,#76) | sp r59; P3 r127, r134; P4 r106, r126; P7 r27 | — | candidate |
| 306 | The light-season repair quota | u5:CC-56 (#76) | P3 r134; P4 r106 | 1 | candidate |
| 307 | The keeper in her coat at the half-warm stop | u1:61 (#5) | P3 r120 | 1 | candidate |
| 308 | An instrument moved out of a building's glint | u1:62 (#22) | P3 r61, r78, r149, r155 | 1 | candidate (conditional) |
| 309 | The standing gathering in a warm room: keepers tell what the record showed; a newcomer tells her work | u1:63 (#1,#3) · u7:83 (#58) | P3 r120-122; P4 r80, r89, r115, r118; P7 r60, r66; P8 r33 | — | candidate; no cycle, no drink |
| 310 | The warm hour before the made night when trades mix | u6:69 (#52) | P4 r118, r177 | 1 | candidate |
| 311 | Dark-season evenings in the hall, open to all | u6:70 (#69,#56,#54,#55) | P4 r118, r127, r143; P8 r30 | — | candidate; content held |
| 312 | The day the ring or the kept-cold rooms open to residents | u1:64 (#24,#4,#5) · u3:78 | P4 r80, r126; P7 r29 | u1 3 | held (DEC-1474, DEC-1518) |
| 313 | The overfull charging rooms at the closure | u1:65 (#23,#22) | P7 r33, r50 | — | candidate (conditional) |
| 314 | The crowded warm rooms of the light-month overlap | u7:81 (#60,#59,#67) | P7 r33, r50; P4 r127, r131, r143 | — | candidate (conditional) |
| 315 | The city resting in full daylight | u1:66 (#5,#1) | P3 r134 | — | candidate (comparable) |
| 316 | The first haul in after the dark: the eve, the store refilled, the sealed company opened, upkeep served first; no news, the wire never shut; never an observance | u1:67 (#23) · u2:65 (#13,#15) · u7:79 (#58,#59) · u9:59 (#88,#87,#77) | P3 r79, r134, r136, r142; P4 r96, r100, r102, r115, r143; P7 r40 | — | candidate (conditional: the closure; DEC-1646) |
| 317 | The road's last open day: the last haul out, the leavers gone, spares counted, the company fixed and counted for the dark, then quiet | u2:64 (#26,#8,#7,#13,#94) · u3:60 (#9,#10) · u7:78 (#59,#58) · u8:84 (#72,#81) · u9:60 (#87,#88,#80) · u9:64 (#88) | P3 r134, r136, r139; P4 r96, r143; P7 r32-33, r41, r50, r74, r76 | — | candidate (conditional: closure length) |
| 318 | The muster before the road shuts: loans back, spares counted | u6:68 (#52) | P4 r96, r102; P3 r136 | 1 | candidate (conditional) |
| 319 | The whole-crew work day before the closure | u9:76 (#77) | P3 r134; P8 r45 | 1 | candidate |
| 320 | The traveler caught by the closure and carried through the dark; the night a visitor becomes a member; inward only | u3:69 (#9) · u5:CC-58 (#75,#76) · u6:77 (#64) · u7:80 (#59) | P4 r89, r143; P7 r33, r40, r50, r92, r131 | — | candidate; any custom held (DEC-1619) |
| 321 | Drawing in for the dark: outlying rooms shut, the company in fewer warm rooms | u4:94 (#31) · u9:66 (#77) | P3 r136; P4 r90, r118, r143 | — | candidate (conditional; inference) |
| 322 | The lean end of the dark: everything but the charging warmth shed, the instruments' night first, work rooms cold so rest stays warm, shared life in the fewest warm rooms | u2:67 (#94,#95) · u5:CC-53 (#75) · u8:81 (#81,#84) | P3 r89, r130, r142, r144-145; P4 r89-90, r100-101, r118; P7 r19, r23, r49 | u8 once (DEC-1608) | candidate (warmth-cost reading an inference) |
| 323 | The lean winter when the archive needs nothing | u4:98 (#35,#36) | sp CF-1, r55; P4 r101 | — | candidate |
| 324 | Instruments put in a safe state; the population stays | u2:76 (#7) | P4 r101; P7 r49; P3 r139 | 1 | candidate (narrowed; DEC-1499) |
| 325 | Alone in a full warm room: privacy made by not listening | u2:68 (#94) | P7 r80; P3 r74, r81; P4 r90, r119 | 1 | candidate |
| 326 | The private warm room, rare and dear | u9:65 (#86) | P7 r80; P4 r90 | 1 | candidate (DEC-1647) |
| 327 | Sorting the haul on arrival into drawn, reserved and spare | u2:69 (#95,#7) | P3 r79, r141; P4 r96; P8 r38 | — | candidate |
| 328 | The line of hands passing stores in and discards out | u3:61 (#12) | P3 r79; P4 r96 | 1 | candidate |
| 329 | The hour a haul is in at the road's end | u9:73 (#80) | P3 r79; P4 r127 | 1 | candidate |
| 330 | The door that cannot be used through the sealed dark | u2:71 (#94) | P4 r143; P7 r87 | 1 | candidate |
| 331 | News on the way in; the returning asked who is still out | u2:72 (#28) | P4 r107, r139; P7 r30, r43 | 1 | candidate |
| 332 | The shoulder-season sunset at the ring's platform: a brief, paid stop; no gathering | u2:73 (#7,#8) | P3 r135; sp r12; P4 r120 | 2 | candidate (texture only; DEC-1498) |
| 333 | The relay's pass: the hour contact opens, the dark season's mail; at the made night's edge the relay passed on | u2:74 (#13,#94) · u3:68 (#50) · u6:64 (#64,#65) | P3 r118; P4 r85, r155; P7 r40; P8 r77 | — | candidate; night hand-off conditional (DEC-1576) |
| 334 | The newcomer's induction in the warm commons: clock and crossing first | u2:75 (#7,#13,#30) | P7 r60, r66; P4 r125 | — | candidate |
| 335 | The newcomer beside a keeper, the safe half first | u3:70 (#19,#18) | P7 r60; P4 r125 | — | candidate (corroborates) |
| 336 | A newcomer's first bouts outdoors, kept short and lengthened | u1:68 (#6) | P7 r60, r67; P4 r125 | 1 | candidate |
| 337 | The learner reads the method back | u5:CC-69 (#45) | P4 r125; P7 r60 | 1 | candidate |
| 338 | Taken in when one's warm room fails; lending across the trades | u2:77 (#26,#14) · u7:95 (#60) | sp r8; P4 r83, r90; P7 r86 | — | candidate (DEC-1630) |
| 339 | Lending across the line at the shared outpost (relation) | u7:94 (#60) | P7 r42; P8 r39 | 1 | candidate (relation only; DEC-1630) |
| 340 | The lost night: a clear night lost to a broken part or the supply, most often the city's own doing | u2:78 (#21) · u5:CC-54 (#62,#48) | sp r17, r54; P3 r61; P4 r102 | — | candidate |
| 341 | The called night: an alert from the relay's far end calls every keeper out; event-driven, never a calendar | u3:62 (#51,#50) | sp r17, r54; P4 r85, r113; P7 r22, r25, r44 | — | candidate (form Phase 7's; DEC-1513) |
| 342 | The quiet called on a clear night | u4:92 (#31) | P3 r78; P7 r29 | 1 | candidate (conditional) |
| 343 | The quiet window at the ring | u7:89 (#67,#58) | P3 r78, r157; P7 r29 | — | candidate (conditional) |
| 344 | The made night's power-down | u3:63 (#18) | P3 r146; P4 r84 | 1 | candidate (conditional) |
| 345 | The lights-in hour: the city dims at the clock's hour, curtains drawn first | u3:64 (#16,#17,#78) · u9:61 (#87,#77) | P3 r77, r110, r146, r157; P4 r84; P7 r29 | u3 once; u9 once | candidate (conditional: discipline and one night; DEC-1514) |
| 346 | The city dark from outside, its outdoors emptied | u9:70 (#77,#87) | P3 r110, r146, r157; P4 r146; P7 r29 | — | candidate (conditional; corroborates) |
| 347 | A full warm room spilling light onto the snow | u3:65 (#16,#20) | P3 r155 | — | candidate |
| 348 | Seeing one's own light from the ring | u3:66 (#17) | P3 r155; P7 r55 | 1 | candidate (a practice, no rule) |
| 349 | The visit with a reading; not a sanction | u3:67 (#17,#18) | P7 r88, r90 | — | candidate (conditional) |
| 350 | The clean hour while the city rests | u3:71 (#9,#10) | P3 r108, r146, r149, r155 | — | candidate (conditional) |
| 351 | The watchers' line, each paying in reserve | u3:72 (#51) | P4 r120; P7 r77; sp r12 | 1 | candidate (DEC-1511) |
| 352 | A task that needs every hand at once in the dark | u3:73 (#50,#51) | P7 r40 | — | candidate |
| 353 | Too few hands in the coldest weeks | u5:CC-63 (#47) | sp CF-2; P3 r133, r139; P4 r101, r111, r113; P7 r49 | 1 | candidate |
| 354 | The dark core's nights as the scarce thing; no price | u5:CC-68 (#62) | P3 r133; P7 r15 | 1 | candidate; allocation held |
| 355 | The observing core's sittings lengthening, the fourth hour the hardest | u9:63 (#88) | P3 r133; P4 r111 | 1 | candidate (function only; DEC-1646) |
| 356 | The sliding shift of the relay keeper | u9:67 (#92) | P4 r85, r113 | 1 | candidate |
| 357 | The rare closed-sky night | u8:82 (#73) | P3 r58, r61, r133 | 1 | candidate |
| 358 | An instrument stood still for upkeep in the light months | u8:83 (#74) | P3 r134; P4 r106 | 1 | candidate |
| 359 | One always in the hall | u5:CC-60 (#76) | sp r9; P4 r106 | 1 | candidate |
| 360 | The night after a lift | u5:CC-72 (#76) | P3 r60; P4 r106 | 1 | candidate |
| 361 | The great lift of a large instrument | u6:71 (#65) | P3 r127; P4 r103 | 1 | candidate |
| 362 | A building raised out of the snow while its residents rest elsewhere | u7:87 (#58,#67) | P3 r127 | — | candidate |
| 363 | The dig that finds what was set down long ago, reported and kept, never heritage | u4:90 (#32) · u7:88 (#97,#67) · u8:87 (#79) | P3 r127, r154 | u7 once (DEC-1616) | candidate (u8 part inference; DEC-1599) |
| 364 | What is let go under: a room or structure no one lifts, beside others kept raised | u5:CC-67 (#49) · u7:92 (#67) | P3 r127; P7 r27 | — | candidate |
| 365 | The under-snow room closing in, the floor lowered | u4:89 (#32) | P3 r60, r127; P8 r44 | 1 | candidate (conditional; DEC-1531) |
| 366 | Days of a slow failure foreseen in a log nobody acted on | u5:CC-59 (#75) | sp r54-55, CF-4; P4 r102; P7 r45; P8 r34 | 1 | candidate |
| 367 | The fault that waits for the open season | u9:74 (#89,#88,#80) | sp r30; P3 r136; P4 r102 | 3 (u9 RF-12) | candidate (comparable; conditional) |
| 368 | The make-do room until the road opens | u7:91 (#67) | P4 r102; P8 r105 | 1 | candidate |
| 369 | Salvage as a standing practice | u5:CC-73 (#44,#45,#46) | P3 r127; P7 r27; P8 r3, r38, r42 | 2 (u5 RF-16) | candidate |
| 370 | Cleaning that takes old marks off | u5:CC-66 (#42) | P3 r126; P4 r99 | 1 | candidate |
| 371 | A series only this dome can continue | u5:CC-65 (#49,#75) | sp r17, r55; P8 r33 | — | candidate |
| 372 | The clearing order: warm doors first, then the paths out | u5:CC-64 (#62) · u7:86 (#59) | P4 r103; P3 r109; P7 r27 | — | candidate; who decides Phase 7's |
| 373 | The warm room as the call room for upkeep hands | u5:CC-70 (#45) | P4 r89, r106, r118 | 1 | candidate (narrow; DEC-1555) |
| 374 | The warning interval before the made night | u5:CC-71 (#48,#47) | P4 r84, r92, r146 | — | candidate |
| 375 | The archive's deposit day in the light months: work, not a rite | u4:85 (#34,#35) | P3 r116, r134, r136; P4 r91, r96 | — | candidate (conditional; DEC-1528) |
| 376 | Carrying in, kept warm by moving | u4:86 (#34) | P3 r92; P4 r91; sp r12 | 1 | candidate |
| 377 | The line season at the ice-core line | u4:87 (#33,#32) | P7 r5; P4 r91 | — | candidate; no meal |
| 378 | The warm-up bout in cold-room work | u4:88 (#33) | P3 r120-122; P4 r105 | 1 | candidate |
| 379 | The closed door: most residents know the archive by its door | u4:93 (#34) | P7 r26 | 1 | candidate |
| 380 | The record carried in from the cold, set down to wait before it is read | u4:95 (#35,#33) · u8:91 (#79,#71) | P3 r98, r116; P8 r35 | — | candidate |
| 381 | The oldest ice, a working object seen only in the cold | u4:96 (#25,#33) | P3 r116, r120 | — | candidate (inference; DEC-1540) |
| 382 | The keeping nobody orders | u4:91 (#36,#39) | sp CF-4; P4 r111 | 2 (u4 RF-6) | candidate (corroboration only) |
| 383 | Walking the flagged route through the ring with a sled | u4:99 (#31) | P3 r105 | 1 | candidate |
| 384 | The day's first job: the morning round of the outlying instruments | u7:84 (#58,#59) | P4 r99, r106 | — | candidate |
| 385 | Every tending ending at the log | u8:88 (#73) | P8 r36 | — | candidate |
| 386 | A call from an outlying post at the made night's hour | u8:89 (#81,#85) | P4 r146 | — | candidate |
| 387 | The marker-raising round | u8:90 (#81) | P3 r109, r134 | 1 | candidate |
| 388 | A fault before morning: the relay or plant room the one lit room | u7:90 (#58) · u8:85 (#71) | P3 r118; P4 r113; P7 r44 | — | candidate (conditional: one night or several) |
| 389 | The rehearsal before the dark | u6:65 (#63) | P3 r133; P4 r143 | 1 | candidate |
| 390 | Rehearsed warm, done cold | u9:68 (#92) | P4 r91-92; P8 r41 | 1 | candidate |
| 391 | Steering by the masts; a newcomer goes with someone the first time | u6:66 (#55) | P3 r104-105, r110; P4 r139; P7 r72 | 1 | candidate (conditional: what is lit; DEC-1583) |
| 392 | Meeting at the door | u6:72 (#55) | P4 r81, r91; P8 r55 | 1 | candidate |
| 393 | The door shut behind each crossing | u6:73 (#55) | P3 r98; P4 r90; P7 r80 | 1 | candidate (inference; DEC-1584) |
| 394 | The cold-side door: the contaminant here is warmth | u9:69 (#89) | P3 r120; P8 r59-60 | 1 | candidate (DEC-1648) |
| 395 | Snow in the dish bowls | u6:76 (#64) | P3 r109; P4 r106 | 1 | candidate (conditional; DEC-1585) |
| 396 | Trade rooms kept unwarmed for rest | u7:93 (#58) | P4 r89-90; P7 r80 | 1 | candidate |
| 397 | The walker found at the wrong hour, taken to a warm place | u9:62 (#87) | P7 r88; P4 r115 | 1 | candidate |
| 398 | The night round of the emptied outdoors | u9:71 (#89) | P4 r146; P7 r30, r43 | 1 | candidate; form held |
| 399 | The quiet edge: markers asking quiet, no enforcement | u9:72 (#86) | P3 r105; P7 r29 | — | candidate (conditional; form held) |
| 400 | The one warm room after the last crossing, with a shelf of reading | u9:75 (#93,#77) | P4 r117-118; P8 r65 | — | candidate |
| 401 | One instrument keeping two records | u1:69 (#4) | P7 r1, r4; P4 r129 | 1 | candidate |
| 402 | First light on the highest mast | u6:78 (#66) | P3 r59, r131, r135 | 1 | held (inference; DEC-1586) |
| 403 | Nobody rests on the road | u8:92 (#91) | sp r8; P7 r87 | — | held (the cost stays canon; DEC-1609) |
| 404 | The paired reading at the record | u5:CC-61 (#43,#44) | P8 r33-36 | 2 | candidate |
| 405 | The pair at the cold-room door | u5:CC-62 (#43,#44) | P3 r116, r121; P7 r43, r57 | — | held (DEC-1560) |
| 406 | The dim warm room at the made night's other hour, where the out-of-step trades rest | u2:66 (#8,#15) | P4 r113, r145; P3 r146 | — | held (with row 18; conflict 1) |
| 407 | The workshop as the dark-season gathering place | u3:79 | P8 r88; `DR-140` | — | held (DEC-1519) |

**Rows by heading** (hand count): places 1-83 (83 rows: 78 candidate, 5 held); things 84-195 (112 rows: 98 candidate, 14 held); roles
196-296 (101 rows: 90 candidate, 11 held); settings 297-407 (111 rows: 105 candidate, 6 held). 407 rows in all: 371 candidate, 36 held.
"Candidate" includes `candidate (conditional: …)`; no row stands as `question (DEC-n)` alone, because every DEC cited above attaches to a
row that also carries a 10A standing.

## Merged across units

| Row | Unit items merged | Why one form |
|--:|---|---|
| 2 | u2:26 · u6:23 · u7:31 | the one largest warm room, several shared uses under one roof |
| 5 | u1:12 · u2:18 · u3:13 · u5:CC-1 · u6:32 · u8:44 | the warm workroom where road-brought parts are mended, adapted or made from stock |
| 8 | u7:34 · u9:16 | a shared warm workshop used in free hours |
| 12 | u6:31 · u7:41 · u9:13 | a store where used and retired parts, tools and kit wait for reuse |
| 13 | u1:13 · u2:23 · u3:26 | the laid-in store, with a reserve kept apart, read as the gauge of the dark |
| 16 | u2:20 · u8:36 · u9:11 | the warm room nearest the ring where those coming in stop, set things down, dress to go in |
| 18 | u2:14 · u3:23 · u5:CC-10 · u6:29 · u7:33 | a room kept warm at every hour for those whose night is not the city's |
| 21 | u1:16 · u2:25 · u6:35 · u8:40 | a warm room where the cold-kept record is read so the holdings stay cold |
| 22 | u2:16 · u5:CC-4 | a warm room where records are worked and written, tending staying cold |
| 24 | u3:14 · u4:46 · u8:41 | the kept-cold rooms of the inherited records |
| 25 | u3:15 · u4:50 | a second copy of the record kept apart |
| 31 | u1:22 · u4:36 · u9:12 | the graded space at a warm-cold door where carried things wait out condensation |
| 34 | u3:25 · u4:41 · u5:CC-5 | cold stores cut below the surface into the seasonless firn |
| 39 | u1:19 · u2:22 · u3:16 · u4:45 · u7:43 · u8:37 · u9:15 | the end of Hwy 37 at the city, where hauls and arrivals come and go |
| 41 | u6:33 · u7:40 · u8:46 | where discards wait for the return haul |
| 43 | u6:26 · u7:32 · u8:35 | the first warm place a robot arriving by road enters and rests in |
| 48 | u5:CC-8 · u6:24 | an inherited station structure put to a use it was not built for |
| 52 | u1:23 · u5:CC-9 · u7:36 · u9:23 | the ring around the instruments, a place of work kept quiet and clear |
| 53 | u3:24 · u6:28 | the visible line at the ring's edge where emitters and light stand down |
| 55 | u2:21 · u4:43 · u7:35 | the marked routes from the warm core out to the instruments |
| 57 | u1:15 · u2:32 · u3:77 · u7:38 · u8:45 | a small warmed place away from the core where a resident running low can stop |
| 58 | u7:42 · u9:14 | the room every contact with orbit passes through |
| 59 | u6:30 · u8:38 | one warm place within call of the relay through the made night |
| 60 | u5:CC-6 · u8:39 | one room where every outlying instrument's state is watched |
| 64 | u6:36 · u8:42 | the point where the wire from the subnet's hub enters |
| 71 | u6:75 · u9:21 | a retired instrument no longer lifted, going under (u6 a setting, u9 a place; carried once, as a place) |
| 84 | u1:24 · u2:38 · u3:31 · u4:53 · u6:40 · u7:51 · u8:49 | the log kept at each instrument, signed by whoever tended it |
| 96 | u5:CC-25 · u9:28 | the keepers' own written method notes, added to over time |
| 105 | u2:45 · u6:38 · u8:53 | the gauge that shows the store's level |
| 106 | u2:35 · u7:44 · u9:26 | the posted board of the hour, the store, the road and the relay |
| 109 | u1:36 · u2:28 · u3:29 · u7:53 | the city's hour shown where everyone passes (u2's landmark read as a thing; conflict 21) |
| 110 | u5:CC-13 · u8:55 | the physical clock the made night is kept by |
| 111 | u5:CC-12 · u9:25 | the signal marking the made night's hour |
| 113 | u5:CC-15 · u7:52 | the posted windows of the relay's passes beside the city's clock |
| 117 | u3:82 · u4:65 | a written record of who and what came and went by road |
| 118 | u7:59 · u9:39 | a record of what is set down outdoors and when it was last lifted |
| 121 | u1:29 · u3:32 | a fixed mark re-taken yearly as the ice moves |
| 123 | u3:33 · u4:55 · u7:60 · u8:50 | poles marking the crossings, lifted against the deposit |
| 126 | u5:CC-30 · u6:44 · u7:58 | the gear by which structures are raised out of the deposit |
| 127 | u4:68 · u9:33 | legs, masts and bases made to be lifted |
| 131 | u1:30 · u7:55 | the hand-drawn carry that brings a robot run low back to warmth |
| 132 | u4:59 · u7:54 | a sled pulled by hand |
| 133 | u1:31 · u6:41 · u7:47 | racks and shelves at every warm door: gloves, coats, set-down |
| 134 | u2:40 · u6:42 · u7:46 | a shared stock of outdoor kit, lent and returned |
| 136 | u7:48 · u9:27 | static handled at doors for carried equipment |
| 137 | u1:33 · u2:36 · u3:42 · u5:CC-28 · u9:37 | covers keeping the warm rooms' light in for the instruments |
| 138 | u7:50 · u1 RF-9 | the made-night half of the shutters, which u1 reserved and u7 held |
| 139 | u1:38 · u3:36 · u6:43 | shielded low outdoor lamps |
| 140 | u2:37 · u3:37 | a dimmed hand-light carried near the instruments |
| 142 | u5:CC-26 · u6:37 | a tag or lock on an instrument while someone is on it |
| 143 | u5:CC-27 · u7:45 · u8:60 | a board where whoever goes out marks herself out and back |
| 144 | u7:56 · u8:61 | the notice at the ring's edge |
| 154 | u6:45 · u9:30 | an instrument or fitting assembled from older ones' parts |
| 160 | u3:41 · u8:54 | the inherited machine still running |
| 192 | u4:97 · u5:CC-34 | a record laid into the cold on purpose for later keepers (u4 a setting, u5 a thing; carried once, as a thing) |
| 196 | u1:40 · u7:67 | the general upkeep hand |
| 200 | u1:41 · u5:CC-36 | the veteran who holds the unwritten layer of what she keeps |
| 201 | u3:54 · u4:75 | the keeper of one series across a whole working life |
| 202 | u1:42 · u9:49 | the keeper of the spares and tool store |
| 203 | u1:43 · u3:49 · u4:78 · u5:CC-47 · u6:56 | the one who makes the part the road will not bring |
| 206 | u1:44 · u7:68 | the keeper of the plant that makes warmth and charge |
| 207 | u1:45 · u2:54 | the mender called to a fault at any hour |
| 208 | u6:50 · u8:66 | the relay's keeper through the made night |
| 210 | u1:47 · u3:75 · u4:81 · u5:CC-45 · u9:46 | the one awake through the made night who passes a call on |
| 211 | u2:52 · u3:59 · u6:59 · u7:75 · u8:76 · u9:45 | the one who goes out for the overdue |
| 212 | u6:63 · u7:76 · u8:79 | the second person paired with a keeper at a still or far task |
| 213 | u1:46 · u2:62 | the light-month haul crew |
| 218 | u3:50 · u4:70 · u9:56 | the receiver of hauls and deliveries for the kept-cold rooms |
| 224 | u1:54 · u2:57 · u6:61 · u9:47 | the one who teaches a newcomer the hour |
| 234 | u7:72 · u9:58 | the passer caught by the closing road |
| 239 | u2:53 · u3:55 · u7:77 · u8:72 | the free-time watcher using and logging unbooked instrument time |
| 247 | u2:59 · u5:CC-51 | the keeper of the inherited papers |
| 256 | u2:63 · u3:47 | the keeper who takes a reading by hand at set hours |
| 259 | u3:81 · u9:44 | the one who reads out or posts the day's conditions |
| 263 | u3:51 · u8:67 | the keeper who marks the crossings and lifts their markers |
| 265 | u3:58 · u9:52 | the tender who visits instruments that run alone |
| 294 | u2:60 · u8:80 | the keeper of the city's stretch of the road |
| 297 | u1:55 · u5:CC-55 · u8:86 | the handover of the instruments at the clock's hour |
| 298 | u1:56 · u2:70 | two crews on one clock who seldom meet |
| 299 | u1:57 · u7:82 | quiet kept for those resting on another clock |
| 301 | u1:59 · u5:CC-74 | the periodic sweep for dropped hard things |
| 304 | u1:60 · u6:67 | the year split into a running season and an upkeep season |
| 309 | u1:63 · u7:83 | keepers telling the warm room what the record showed |
| 312 | u1:64 · u3:78 | a set occasion when the kept rooms open to residents |
| 316 | u1:67 · u2:65 · u7:79 · u9:59 | the first haul in after the dark |
| 317 | u2:64 · u3:60 · u7:78 · u8:84 · u9:60 · u9:64 | the road's last open day and the count of the company (u8:84 also names the first haul in; it is credited once, here) |
| 320 | u3:69 · u5:CC-58 · u6:77 · u7:80 | the traveler the closure catches, carried inward through the dark |
| 321 | u4:94 · u9:66 | the city drawing into fewer warm rooms for the dark |
| 322 | u2:67 · u5:CC-53 · u8:81 | the lean end, when all but the charging warmth is shed |
| 333 | u2:74 · u3:68 · u6:64 | the window when the relay's contact opens |
| 338 | u2:77 · u7:95 | being taken into another's warm room when one's own fails |
| 340 | u2:78 · u5:CC-54 | a clear night lost to the city's own fault |
| 345 | u3:64 · u9:61 | the hour the city dims and draws its covers |
| 363 | u4:90 · u7:88 · u8:87 | a dig that finds what was set down long ago |
| 364 | u5:CC-67 · u7:92 | a structure no one lifts going under beside others kept raised |
| 372 | u5:CC-64 · u7:86 | the clearing done in a known order |
| 380 | u4:95 · u8:91 | a record brought in from the cold and left to wait before reading |
| 388 | u7:90 · u8:85 | the relay or plant room awake alone before morning |

*98 merges. Forms that only resemble each other stay separate rows (for example 1 and 2; 15, 16 and 17; 84 and 86; 109 and 112; 196
and 197; 293 and 294).*

## Conflicts settled

| # | Rows | Conflict between units | Reading kept | Why |
|--:|---|---|---|---|
| 1 | 18, 406 | u2:14, u6:29, u7:33 carry the out-of-step room; u3:23 and u5:CC-10 hold it until one night or several is ruled | held, conditional on P4 Q-2 | it rests on the contested premise in every unit; the hold claims least (DEC-1506, DEC-1554, DEC-1575) |
| 2 | 57 | u1 and u7 carry a refuge (u7 conditional); u2 does not recommend it; u3 and u8 hold it | held | it would change the private outdoor limit (sp r12; P7 r43); all six DECs cited |
| 3 | 21 | u1, u2, u8 carry the reading room; u6 questions the copy practice it implies; u8 scopes it to sky and ice records | candidate, conditional on the archive's outflow; sky and ice only | P7 r26 leaves the outflow unwritten (DEC-1577, DEC-1588) |
| 4 | 84 | u1, u2 and u4 write that the log shows a gap as a gap; u8 checked at source that one comparable alone supports it | left open | u8's source check (its split 152) is the narrowest; P8 r36 leaves it open (DEC-1592) |
| 5 | 111 | u5:CC-12 a candidate, form and site open; u9:25 indoors only, held low | indoors only, held | the narrower; fits P3 r74, r78 (DEC-1641) |
| 6 | 144 | u7:56 a conditional candidate; u8:61 held with the ring's rule | held | the notice cannot yet be parted from its held rule (DEC-1601) |
| 7 | 143 | u7:45 a conditional candidate; u5:CC-27 and u8:60 held | held | P7 r57 holds check-in forms; u8's proposing reader withdrew |
| 8 | 117 | u4:65 carries the manifest; u3:82 holds the arrivals log; u2 holds the crossing log as a form (its null 116) | held | P7 r50, r57 (DEC-1521) |
| 9 | 211 | u2, u3, u6, u9 carry the fetcher as a role; u7 and u8 hold it | held | who fetches is P7 r139's (DEC-1604, DEC-1628) |
| 10 | 210 | u4, u5, u9 carry the night hand; u1 and u3 hold it | held | P4 r146's inference and P7 r30 stay held (DEC-1472, DEC-1505) |
| 11 | 239 | u2, u3, u8 carry the free-time watcher; u7 reserves it | held (reserved) | any group form waits (DEC-1629) |
| 12 | 259 | u9:44 a candidate; u3:81 held | held | P7 r23 writes no reader of the store (DEC-1520) |
| 13 | 260 | u2:61 carries a store reader as a role; u3 holds any reader of the store (its 80, 81) | held | P7 r23 (DEC-1497, DEC-1512) |
| 14 | 294 | u2:60 a candidate; u8:80 not cataloged (it names a held holder) | held | P7 r31, r48, r139 (DEC-1607) |
| 15 | 38, 82 | u9:10 carries a scoped warm observing room; u3:74 holds a warm way for residents to watch | kept separate: 38 a scoped candidate, 82 held | different users; for any resident use the hold governs (DEC-1515, DEC-1636) |
| 16 | — | the datasheet's L12 engineering stage: consistent (u6, u8), a tension (u2), not settled (u1, u7), read as the outpost (u4, u5, u9) | not settled; neither fit nor conflict asserted | claims least; already filed (DEC-1462, DEC-1480, DEC-1525, DEC-1548, DEC-1615, DEC-1634) |
| 17 | — | pick names: named once in Rows (u3, u8) or number and description only (u4) | no pick named in this file | u4's claims least (DEC-1523, DEC-1526, DEC-1614) |
| 18 | — | EXEMPT lines: none for real-world place names (u3) or mark language adjectives EXEMPT (u1, u5, u9) | both kept: different objects | already filed (DEC-1463, DEC-1524, DEC-1549, DEC-1651) |
| 19 | 2 | u6:23: the largest hall serves many uses because warmth paid once is cheapest; u7:31: it is the dearest room per hour, warm only at gathering hours | both kept | neither is narrower: each rests on a pass row (P3 r144-145; P8 r65), and P3 r144 is itself contested (Q-1) |
| 20 | 15-18, 52, 59 | u1:23 writes no charging place inside the ring; u2:14, u6:22, u9:11 put warm charging rooms at or by the instruments | both kept | no layout says whether "at the instruments" is inside the ring (Q-2) |
| 21 | 109 | u2:28 writes the public clock as a landmark; the others as a thing | a thing | a thing claims no site (the ground of u5's SP-3) |

**Roots across units (merge rule 3).** Each file's counts are carried as they stand. Two places where units may have counted one root
twice between them: (a) u6 (#64/#65, one network) and u9 (#92) both describe the same network handover practice (u6 row 7; u9 row 8 and
RF-14); no merged row joins them, but any later count that does must count it once (RF-1). (b) u1's three-root count for the workshop
(row 5) includes #1 and #3, which the spine notes carry the same authority note (entry 5, §1.4 (g)); not settled on this list (RF-2).

## Held and withdrawn

**Held (carried in the catalog with that standing)**

| Row | Form | Unit:item | Ruling or row that holds it |
|--:|---|---|---|
| 18 | out-of-step room | u2:14 · u3:23 · u5:CC-10 · u6:29 · u7:33 | P4 Q-2; DEC-1506, DEC-1554 |
| 57 | warmed refuge | u1:15 · u2:32 · u3:77 · u7:38 · u8:45 | P4 r146; DEC-1517, DEC-1590 |
| 80 | snow and ice structure | u2:29 | P8 r44; DEC-1489 |
| 82 | warm-side instrument | u3:74 | P4 r157; DEC-1515 |
| 83 | archive's reading door | u3:83 | P7 r26 |
| 111 | hour signal | u5:CC-12 · u9:25 | P7 r22; DEC-1641 |
| 117 | arrivals log or manifest | u3:82 · u4:65 | P7 r50, r57; DEC-1521 |
| 138 | made-night shutters | u7:50 · u1 RF-9 | DEC-1470, DEC-1622 |
| 143 | out-and-back board | u5:CC-27 · u7:45 · u8:60 | P7 r57; DEC-1560, DEC-1600 |
| 144 | ring-edge notice | u7:56 · u8:61 | P7 r57; DEC-1601 |
| 148 | kit at outlying instruments | u4:64 | P7 r57 |
| 171 | emission monitors | u7:61 | P3 r78; DEC-1626 |
| 187 | rest halls without inner doors | u7:63 | DEC-1627 |
| 188 | manual drive | u6:46 | DEC-1579 |
| 189 | air-supported cover | u6:49 | unresearched in this cold (u6 REQ-8) |
| 190 | handling glove | u5:CC-32 | DEC-1561 |
| 191 | carried reference clock | u5:CC-33 | P7 r40; DEC-1562 |
| 192 | sealed record laid in the cold | u4:97 · u5:CC-34 | `DR-148`; DEC-1541, DEC-1563 |
| 195 | lone-worker alarm | u3:76 | P7 r43; DEC-1516 |
| 210 | night hand | u1:47 · u3:75 · u4:81 · u5:CC-45 · u9:46 | P7 r30, r139; DEC-1472, DEC-1505 |
| 211 | fetcher | u2:52 · u3:59 · u6:59 · u7:75 · u8:76 · u9:45 | P7 r139; DEC-1604, DEC-1628 |
| 212 | pairing role | u6:63 · u7:76 · u8:79 | P7 r57; DEC-1582, DEC-1606 |
| 239 | free-time watcher | u2:53 · u3:55 · u7:77 · u8:72 | DEC-1629 |
| 259 | morning reader of conditions | u3:81 · u9:44 | P7 r23; DEC-1520 |
| 260 | store reader | u2:61 | P7 r23; DEC-1497 |
| 261 | keeper of the laying-in list | u3:80 | P7 r23; DEC-1512 |
| 273 | keepers by custody form | u4:71 | DEC-1527 |
| 294 | keeper of the city's stretch of road | u2:60 · u8:80 | P7 r139; DEC-1607 |
| 295 | keeper who does not read the line | u8:78 | P7 r25; DEC-1605 |
| 296 | clock-carrier | u5:CC-52 | DEC-1562 |
| 312 | open day of the kept rooms | u1:64 · u3:78 | `DR-140` item 2; DEC-1474, DEC-1518 |
| 402 | first light on the highest mast | u6:78 | DEC-1586 |
| 403 | nobody rests on the road | u8:92 | sp r8; DEC-1609 |
| 405 | pair at the cold-room door | u5:CC-62 | P7 r57; DEC-1560 |
| 406 | dim room at the other hour | u2:66 | P4 Q-2 (with 18) |
| 407 | workshop as gathering place | u3:79 | `DR-140`; DEC-1519 |

**Withdrawn (never in the catalog)**

| # | Form | Unit:item | Reason |
|--:|---|---|---|
| 1 | a local table of "normal" values | u1:71 | its reader withdrew; contents would be rates or temperatures (`DR-140` item 4); reserved (u1 RF-12) |
| 2 | the out-of-hours warmth slip | u1:73 | its reader withdrew; an allocation form (DEC-1475) |
| 3 | staggered warm-break slots | u1:74 | its reader withdrew; an allocation rule |
| 4 | a trade that clears its own way | u2:84 | its reader withdrew; small staffs only (DEC-1502) |
| 5 | a dummy load sent up the road | u2:109 | its reader withdrew (DEC-1503) |
| 6 | the relay that never closes | u2:114 | contradicts P3 r118 and P4 r130 |
| 7 | a waiting room at the shared outpost | u2:115 | one UNVERIFIED line; outside the city |
| 8 | covered passages between warm and cold rooms | u3:84 | its reader withdrew (DEC-1522) |
| 9 | term days and set nights | u3:85 | two readers conceded; no cycle longer than the night (DEC-1513) |
| 10 | the daily postmark of position | u3:107 | narrowed to the survey mark (row 121) |
| 11 | letting holdings go for want of space | u4:105 | its reader withdrew; space does not bind (DEC-1545) |
| 12 | a warm gallery onto the cold work | u4:100 | its reader withdrew (DEC-1542) |
| 13 | a carrier sent by the depositing bank | u4 (row 70's split) | its reader withdrew (DEC-1536) |
| 14 | a hiring room for the resident outside every sector | u5:CC-11 | its reader withdrew; not adopted; the slot stays open (DEC-1555) |
| 15 | an instrument line cut into the firn | u5:N-3 | its reader withdrew (DEC-1566) |
| 16 | the surviving part of a stopped instrument | u5:N-16 | its reader withdrew; monument-adjacent (DEC-1567) |
| 17 | newcomer turnover | u5:N-21 | its reader withdrew; no qualification written |
| 18 | the day-sleepers' quiet | u5:N-8 | dropped; human apparatus refused |
| 19 | the instruments' consumables | u6:47 | its reader withdrew; a request only (DEC-1580) |
| 20 | layered standby | u6:48 | a comparable only; the supply's form unwritten |
| 21 | the always-docked lifeboat | u7:57 | no new item; a comparable for the reserve (DEC-1625) |
| 22 | an outdoor warning sound | u7:108 | not carried; sound kept low near the instruments (DEC-1631) |
| 23 | a reserve turned over in sections | u8:62 | its reader withdrew; would write the supply's form (DEC-1603) |
| 24 | the far-end reader as a resident | u8:77 | not written; sp r17 puts the noticing outside the city |

## Nulls

*Each a result: "none is sited here", never "none is possible here". Grouped by reason, with the 10A rows that record it.*

| # | Reason | Rows (unit:item) |
|--:|---|---|
| 1 | No human body or altitude cost: oxygen, clinics, acclimatization, breathing | u1:70 · u2:91 · u3:87 · u4:102, 117 · u5:N-8 · u6:101 · u9:88 (part) |
| 2 | No meal, kitchen or food labor | u1:72 · u2:81, 103 · u3:86 · u4:112 · u5:N-7 · u6:82 · u7:97 · u8:100 · u9:83, 84 (part) |
| 3 | Faith, holidays and rites wait (`DR-140` item 2) | u1:76 · u2:88 · u3:92 · u4:104, 108, 110, 113 · u5:N-10 · u6:80, 81, 103 · u7:96 · u8:110 · u9:84, 88, 89 |
| 4 | Music, games, drink, art, dress wait (`DR-140` items 2-3); no national music form | u1:75, 79 · u2:107 · u3:93 · u5:N-10 · u6:79 · u8:96 · u9:87, 90, 92 |
| 5 | Death, monuments, memorials, museums (`DR-148`, `DR-149`; `DR-25`, `DR-28`) | u1:88, 89 · u3:92 · u4:107, 114 · u6:83, 84 · u7:98, 99 · u8:111, 117 |
| 6 | Government, law, enforcement, permits wait for the DCI (`DR-137` item 11) | u1:77, 78 · u2:89, 92, 106 · u3:94 · u4:115 · u5:N-11 · u6:88, 90 · u7:102 · u8:97, 99, 109 · u9:85, 86, 88, 89 |
| 7 | No price, fee, wage or market (`DR-3`) | u1:80 · u2:102, 113 · u5:N-12 · u6:89 · u7:103 · u8:113, 118 · u9:86 |
| 8 | No vehicle, combustion or air transport | u1:83 · u2:82 · u3:89 · u4:120 · u5:N-5, N-6 · u6:92, 102 · u7:104 |
| 9 | Physics absent here: wind, drift, storms, fire, exposed rock, slopes, melt | u2:85, 100 · u3:88 · u4:106, 110, 119 · u5:N-4, N-18, N-19 · u6:94, 95, 96 · u8:93, 94, 119 · u9:85 |
| 10 | No admitted water need (sp r6) | u1:82 · u2:97 · u3:98 · u4:112 · u8:115 |
| 11 | Nothing living, grown or grazed on the dome | u1:90, 95 · u3:91 · u4:101, 103 · u5:N-23 · u6:93 · u7:105 · u8:107 · u9:85 |
| 12 | No visitor economy; another place's civic life not transplanted | u1:84 · u2:86 · u3:90 · u4:100, 111, 116, 118 · u6:91 · u7:113 · u8:95 |
| 13 | No school, children, households, rotation or leave | u1:85, 86 · u2:104 · u3:97, 104, 105 · u5:N-8, N-21 · u6:85, 97 · u7:109, 116 · u8:101, 105, 108, 116, 118 |
| 14 | Histories, earlier states and real operators wait (`DR-16`, `DR-19`, `DR-136` item 6) | u1:87 · u2:80, 101, 111, 117 · u3:99, 100 · u4:123 · u5:N-17 · u6:86 · u7:101, 114, 118 · u8:102, 103 · u9:93 |
| 15 | No division by origin or rank (`DR-12`) | u2:99 · u5:N-13, N-15 · u6:87 · u7:100, 112 · u8:114 |
| 16 | No sub-location, layout or enclosed route (`DR-4`) | u1:91, 92, 103 · u2:79, 83 · u3:84, 95 · u6:98 · u7:110 · u9:94 |
| 17 | No symbol or proper name (`DR-8`; no invented names) | u1:102 · u3:101 · u5:N-2, N-22 · u6:104 · u9:87 |
| 18 | Refused on Kunlun's own lines (each with its reason in its unit) | u1:81, 93, 94, 96-100 · u2:87, 90, 93-96, 98, 105, 108, 110, 112 · u3:96, 102, 103, 106 · u4:104, 105, 109, 121, 122 · u5:N-1, N-9, N-14, N-20 · u6:99, 100 · u7:106, 107, 111, 115, 117 · u8:98, 104, 106, 112, 120-122 · u9:83, 90, 91 |
| 19 | Border texture (process D): no pick offers it; the only neighbor relation is the shared outpost | u1:101 (rows 51, 194, 339 carry the outpost from the pass's own lines) |

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 1 | **Phase 10** | Stage 10B-2: weigh rows 1-407 with their standings, general breadth first; none adopted; no names (the developer names places, things and people) | u1:104 · u2:118 · u3:108 · u4:124, 125 · u5:HF-1 · u6:105, 109 · u7:120 · u8:124 · u9:95, 97 |
| 2 | **Phase 10** | Carry the nulls (§ Nulls) as results, so no held category is filled from a pick | u4:129 · u6:106 · u7:122 · u8:126 · u9:95 |
| 3 | **Phase 10** | Use the convergence counts as weight, each root once; none adopted by convergence alone | u1:105 · u2:119 · u3:116 · u5:HF-2 · u6:107 · u7:125 · u8:125 · u9:96 |
| 4 | **Phase 10** | Run process A over Phases 3 to 8 and merge its implied places with this catalog before anything is invented; the pass's own hand-forwards (P3 r178, P7 r136, P8 r130) are not re-added | u1:106, 110 · u3:109, 110 · u5:HF-1 · u8:124 |
| 5 | **Phase 10** | Open the MUST OPEN canon (character canon, character index, the zodiac attributes file) and the spec's Notable Locations and Figures lines before adopting any place | u1:107, 109 · u3:114 · u4:128 · u5:HF-3 · u6:108 · u9:98, 99 |
| 6 | **Phase 10** | The datasheet's L20 medical place is not cataloged; its L17 zodiac address is reconciled to the spine's file; its L12 engineering stage stays open until the character file is read | u1:107 · u2:121, 122 · u3:115 · u4:127 · u6:108, 110 · u7:126 · u8:127 · u9:98, 99 |
| 7 | **Phase 10** | Confirm the pick numbers and tiers against the candidate list | u1:108 |
| 8 | **Phase 10** | Answer the filed questions before adopting the items they touch | u2:123 · u3:117 · u7:121 · u9:98 |
| 9 | **Phase 10** | Conditional items wait on what the city observes by, whether the relay transmits and needs night hands, and one night or several | u3:111, 112 · u8:128 |
| 10 | **Phase 10** | Keep held items out of the adopted catalog | u5:HF-5 · u6:105 · u7:123 |
| 11 | **Phase 10** | Rule the archive's custody form before writing its rooms; until then the deposit side only | u4:126 |
| 12 | **Phase 10** | Process B2 and B3 were not run in 10A; nothing here is written toward a symbol | u2:121 · u5:HF-4 · u6:110 |
| 13 | **Phase 10** | Process D: no pick gives border texture; catalog the shared outpost from the pass's rows | u1:111 |
| 14 | **Phase 10** | Built-form candidates only (a thick-walled building with rooms on a corridor; connectable units) | u2:120 |
| 15 | **Phase 10** | Significant local events: the road's closing (row 317) is the one event-shaped finding; the open day (312) held | u3:113 |
| 16 | **Phase 10** | No warm watching hut while refuges are held; the stillness shadow stands | u7:124 |
| 17 | **Phase 10** | The hook at rows 92 and 370: re-copying or cleaning the inherited records erases the old marks | u5:HF-6 |
| 18 | **Phase 10** | Read Phases 5, 6 and 9 before placing the relay room, the road's end, the haul settings, the fetcher and the engineer | u9:100 |
| 19 | **Step 5** | Check every row against the city's own culture material, last and as a check only | u1:112 · u3:118 · u4:132 · u5:HF-7 · u6:111 · u7:127 · u8:129 |
| 20 | **Step 5** | Check the role rows against Phase 9's populations by trade; person-shaped results amend Phase 9 | u2:127 · u3:118 · u5:HF-7 · u6:112 · u9:103 |
| 21 | **Step 5** | One night or several: rows 18, 19, 108, 141, 299, 406 and the comparables for staggered rest | u2:124 · u8:130 |
| 22 | **Step 5** | Phase 7 row 57's held forms gain comparables (check-in, pairing, lottery turns, staffing by need, clearing order, tenure marks); forms only, after the DCI | u2:125, 126 · u3:119 · u4:131 · u8:132 |
| 23 | **Step 5** | If adopted, the workshop and its mender amend P8 r38, r42; the reading guide and method notes are weighed for sp r59's capacity half | u3:120 · u4:130 · u9:103 |
| 24 | **Step 5** | P8 r36's open question (does the log record its gaps): one comparable only | u8:131 |
| 25 | **Step 5** | If adopted, the warm observing room (38) and the night post (210) are checked against sp CF-3 and P4 r146; P7 r52's ground against the closure picks; the abolished time clock against sp CF-4 | u6:112 · u9:101, 102, 104 |
| 26 | **Step 7** | Gate 3: no later file writes a rule, law, price, school, week, vehicle, meal, faith form, monument, name or sub-location from these rows, nor adopts a refused or held item as present practice | u1:114 · u3:121 · u4:133 · u5:HF-8 · u7:128 · u9:105 |
| 27 | **Step 7** | Gate 9's second run on: the refuge, the reserve and the muster room; the draw log, the warmth board and the store; the fetch, the night hand and the out-board; the presence marker; the markers and the call line; the log; the kit stock; the lifting register; the overfull rooms and the count at the closure; acoustic privacy; the called night; the lean end and the drawing-in; the task list; the ring's quiet | u1:113 · u2:128 · u3:122, 123 · u4:133 · u5:HF-8 · u6:113 · u7:129 · u8:133 · u9:106, 107 |
| 28 | **Phase 10** | *(reader A's combination)* Weigh the warmth rows as one gradient from the core outward: commons and hall (1, 2), crossing rooms (31), ring-edge rooms (15-17), the out-of-step room (18), the refuge (57); the spine's stillness shadow (sp CF-3) sits where the gradient ends | rows 1, 2, 15-18, 31, 37, 38, 57 |
| 29 | **Phase 10** | *(reader A's combination)* Weigh the record rows as one chain, instrument to archive: log (84), disturbance and air logs (86, 87), master log (91), margins (92), second copy (25), golden copy (93), master copy without the supply (94), reading room (21), inherited record rooms (24) | rows 21, 24, 25, 84-94 |
| 30 | **Phase 10** | *(reader A's combination)* Weigh the lifting rows as one practice: gear (126, 127), marks (120, 121), poles (123), register (118), buried layer (35), dig (363), let-go (71, 364), raised buildings (79) | rows 35, 71, 79, 118-127, 363, 364 |
| 31 | **Phase 10** | *(reader A's combination)* Weigh the road rows as one complex: road's end (39), yard (40), discards (41, 42), arrivals' house (43), timetable (182), sorting (327), first and last hauls (316, 317) | rows 39-43, 182, 316, 317, 327 |
| 32 | **Phase 10** | *(reader A's combination)* Weigh the clock rows together: shown hour (109), master clock (110), hour signal (111, held), two clocks (112), pass table (113), the hour's crew (223), the teacher of the hour (224), the sliding shift (356) | rows 109-113, 223, 224, 356 |
| 33 | **Phase 10** | *(reader A's combination)* The held items touching P7 r43 and r57 form one cluster (143, 144, 195, 210, 211, 212, 405): adopting any one makes a private reserve visible to others | rows 143, 144, 195, 210-212, 405 |

## Questions for the developer

| # | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-1 | The largest warm hall (row 2): is it kept warm at all hours, because warmth paid once is cheapest (u6:23), or only at gathering hours, because it is the dearest room per hour (u7:31)? | Write neither as settled; let it close first in the lean end (row 322), which both readings allow |
| Q-2 | Do warm charging rooms stand inside the instruments' ring (rows 16-18, 59) or only at its edge and beyond (row 52)? | At its edge or beyond, so the ring stays a place where nobody rests; placed only once a layout exists |

**Reserved findings**

| # | Finding |
|---|---|
| RF-1 | u6 (#64/#65 network) and u9 (#92) describe the same network handover practice; any count joining them counts it once |
| RF-2 | u1's three-root count for the workshop (row 5) includes #1 and #3, which carry the same authority note (entry 5, §1.4 (g)); whether they share a root is not settled on this list; carried as u1 states it |
| RF-3 | The datasheet's L20 difference (a held medical place; the archive and relay left out) was found in all nine units: one finding, nine times; the live pass governs |
| RF-4 | At least four units held or scoped warmth items for one reason, that they would soften the stillness shadow (sp CF-3): rows 38, 57, 82, 143, 195, 212 |
| RF-5 | Several filed questions repeat across units (see REQ-1); a single answer per cluster settles every unit's row |

**Requests**

| # | Request |
|---|---|
| REQ-1 | Answer once per cluster: names of places (DEC-1465, 1504, 1551, 1571, 1635); the L12 stage (1462, 1480, 1525, 1548, 1615, 1634); the L20 medical place (1481, 1547, 1569); enclosed routes (1501, 1522, 1632); the sled as a vehicle (1469, 1533, 1623); snow and ice building (1489, 1633); one night or several (1482, 1506, 1514, 1554, 1575); a robot body's emissions (1509, 1602, 1624); dark for rest (1470, 1622); the open day (1474, 1518); the refuge (1466, 1491, 1517, 1590, 1617, 1618); a week (1513, 1620); pick names (1523, 1526, 1614); EXEMPT lines (1463, 1524, 1549, 1651); night hands at the relay (1576, 1587); shared roots (1485, 1495, 1507, 1558, 1565, 1570, 1593, 1608, 1616, 1639) |
| REQ-2 | Stage 10B-2's list should carry what the nine units asked for: the layout request, Phases 5, 6 and 9, the MUST OPEN canon and the spec's L213-216 |

*PROOF blocks follow. Note: the block for entry 1 is placed first, because its middle line is a canon character's row and carries a
name; it is followed by an EXEMPT line, so that nothing follows the final QUOTE line of entry 14.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_10.md
LRANGE: FULL
LINES: 24
L1: # Kunlun — Datasheet · Phase 10 (Catalog)
LMID: | Calethina — the narrow, admissible fact | Her fabrication-synthesis chamber's build chain names **"engineering at Kunlun (Mirny subnet)"** as one of nine stages across eight locations and six subnets. This single stage is Second-Interwar-era (her construction happened during the Second Interwar) | `Characters/Dolls/Calethina/README.md` L58 |
LLAST: established character, border-adjacency texture — this phase's actual content.
QUOTE: RESERVED, permanently — role-archetypes only.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2758
LINES: 97
L1: # Step 4 — Write the phases
LMID: > | ⭐ **`T8_Standing_Brief_Lines.md`** *(2026-10-21)* | **The standing lines every three-reader brief and its record must carry** (lines 1–9 since 2026-10-21: PROOF fields by hand, admitted spans, the one graphify ground, source pointers, forbidden names in positional lines, excerpted-output labels, generated entry ranges, DOUBLE-CHECK last, saved Round 3 replies; lines 10–20 added 2026-11-04), plus the post-write check commands as the tools now work |
LLAST: > re-litigating the question.
QUOTE: **A null is a result**, but distinguish *covered in substance, absent in form* from *absent and unexplained*.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 82-272,1101-1188
LINES: 279
L1: # 0. Why eleven, and why these
LMID: 
LLAST: 
QUOTE: Organize under the four headings; **name places and things specifically, leave people as roles.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00b_General_Population_Discipline.md
LRANGE: FULL
LINES: 261
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: 
LLAST: baseline stated beside it.
QUOTE: **Widen the definition; do not shrink the sector.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_1.md
LRANGE: FULL
LINES: 366
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 1 (research units `Kunlun` and `Kunlun_K01`)
LMID: | # | Rows · headings | What is offered | Why it is not carried (a result, not a gap) | Readers |
LLAST: | 18 | EXEMPT lines in positional PROOF fields | entry 10's middle line only | entries 10 and 11 | none (agreed with B in R3) | PROOF blocks not copied here | A method point, not catalog content. (c) from A and B: Q-3 |
QUOTE: Every candidate is a candidate; Stage 10B decides.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_2.md
LRANGE: FULL
LINES: 375
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 2 (research units Kunlun_K02, Kunlun_K03)
LMID: | 86 | #13, #7, #21, #14, #30, #8 | visitor tours, overnight guests, hotels, visitor centers, paid summit nights | no visitor economy (Phase 3 row 160); humans barred (Phase 7 row 52) | A60 · B N-111 · C258 |
LLAST: | 18 | Unstated bases of two figures | 44,809 and 6-8 cm without a basis, then states both | finding: basis unstated | basis taken as stated by the cited rows | both bases written (RF-11; Q-10) | Round 3 item 6 requires a stated basis |
QUOTE: Every catalog item is a **candidate**; Stage 10B decides.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_3.md
LRANGE: FULL
LINES: 383
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 3 (research units Kunlun_K04, Kunlun_K05)
LMID: |--:|---|---|---|---|
LLAST: | Depth posts vs lifted poles | posts that sink and read the years | poles lifted each season | both | two adaptations (33, 34) | no contradiction: different posts, different uses |
QUOTE: Written: counted once until Q-4 is ruled

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_4.md
LRANGE: FULL
LINES: 397
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A: catalog unit 4 (research units Kunlun_K06, Kunlun_K07)
LMID: | 115 | all picks: order | a field leader, permits, codes of conduct, a union, voting rules; polar-bear rules, rifles, sirens | government, law and justice wait for the DCI (`DR-137` item 11); no predator on Kunlun's lines; a siren for supply failure is not needed, because the imposed half announces its own failure at once (spine row 55; Phase 3 row 76) | B N-111 · C256 |
LLAST: | 19 | Figures cited without a stated basis (10.5%; 41.9%; 30.2%) | own figure unbased; found B's | own figures unbased; found A's | found both | **basis stated** in the catalog's opening note | Round 3 section 6: every figure states its basis |
QUOTE: **Rule it before 10B writes the archive's rooms.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_5.md
LRANGE: FULL
LINES: 386
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A: catalog unit 5 (research units Kunlun_K08, Kunlun_K09)
LMID: | # | Row and heading | Reason | Source items |
LLAST: | SP-21 | Heading of the sweep | Not written | Thing (T-116) | Setting (235) | Setting (CC-74) | A recurring practice, not an object |
QUOTE: #45 and #46 share a root (K08R1 L391, L450), so #46 is not counted.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_6.md
LRANGE: FULL
LINES: 344
L1: # Kunlun — ULM Phase 10, Stage 10A, catalog unit 6 (research units `Kunlun_K10`, `Kunlun_K12`): what the picks offer the catalog
LMID: 
LLAST: | 172 | Reason for the painted-rocks null | (no exposed rock) | symbol material (`DR-8`) | no exposed rock; Round 3 (b): `DR-8` concerns the city's own symbol pair | no exposed rock; what is set down sinks (row 96) | the narrower ground that needs no reading of `DR-8` |
QUOTE: Root judgments differ between readers; the narrowest count is written, the others named (RF-2; Q-3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_7.md
LRANGE: FULL
LINES: 353
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 7 (research unit `Kunlun_K11`): what the picks offer the catalog
LMID: | 95 | **Lending across the trades when one fails:** a trade whose warm room or charging place fails rests in another's | #60 R3 L223 | Spine row 8; Phase 4 row 83 | candidate (Q-16) | C268 |
LLAST: | 145 | Lending across a line | not carried | at the shared outpost (154) | across the trades (268) | **both written as candidates** (items 94, 95; Q-16) | Different adaptations, not contradictory; Stage 10B decides |
QUOTE: Count once wherever a shared root is possible; no candidate rests on convergence alone.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_8.md
LRANGE: FULL
LINES: 320
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A, catalog unit 8: what picks #71, #73, #84, #70, #72, #74, #81, #82, #85, #91, #79 and #83 offer the catalog
LMID: 
LLAST: | 167 | Real-world pick names | untagged | tagged (real-world) | descriptors only | the name once in Rows, tagged; descriptors elsewhere (Q-28) | form only; the convention that claims least while staying traceable |
QUOTE: The telegraph family (#70, #71, #72, #73) is one root wherever it agrees (Q-7).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04.10A_Catalog_Unit_9.md
LRANGE: FULL
LINES: 358
L1: # Kunlun — ULM Step 4, Phase 10, Stage 10A: catalog unit 9 (research units Kunlun_K15, Kunlun_K16)
LMID: | 80 | 69, cold-side door | A keeper's warmth is the hazard at the door | The warmest residents are the least welcome in the kept rooms | The keepers' gear is judged by how well it keeps their warmth in, serving the holdings as much as the wearer (P8 row 60) | A holding damaged by a careless warm visit | B139 |
LLAST: | SP-13 | #80's generators (item 88) | — | Kunlun has one supply | the supply is unwritten | Both | No contradiction: one supply (P4 row 175), its source and margin unwritten (spine row 44); the pick is comparable only |
QUOTE: **Never a guard:** the source's guards keep people in; this role goes out for someone.