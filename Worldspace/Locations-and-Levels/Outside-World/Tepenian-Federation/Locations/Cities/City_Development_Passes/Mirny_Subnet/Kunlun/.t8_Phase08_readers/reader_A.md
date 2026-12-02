# Kunlun — ULM Step 4, Phase 8 (making) — T8 Round 1, reader A

## 0 · Reading log

- Brief read in full (T8_brief_04_Phase_08.md). Output file created.
- List file read: 24 entries, matches the brief's count and spans.
- wc -l run on all 24 files.
- Entry 1 Phase_8.md read whole (18 lines). first "# Kunlun — Datasheet · Phase 8"; mid L9 "| Category | Value |"; last L18 "these categories; this phase will need".
- Entry 2 Robot_Physiology_Quick_Reference.md read whole (183). first "# Tier U Reference"; mid L92 "aren't produced sexually. Genuine internal" (corrected after the sed check); last L183 "- ⏸️ **Not decided (research):**".
- Entry 3 00_RUNBOOK.md 2662-2752 read (91). first "# Step 4 — Write the phases"; mid L2707 "> | | |"; last L2752 "> go check whether it was correctly refused".
- Entry 4 03_The_Phase_Spine.md 82-272 (191) + 955-1022 (68) = 259. first "# 0. Why eleven"; mid (130th) L211 "| **1** Constraint & Capability"; last L1022 "as decoration without them."
- Note on counts: the Read display shows one phantom blank final line on several whole files; sed -n '$=' agrees with wc -l in every case, so wc counts are used.
- Entry 5 Robot_Physiology_and_Cultural_Practices.md whole (507). first "# Robot Physiology and Cultural Practices"; mid L254 "> actually be, worked from what a robot"; last L507 "> write that a robot left in the cold".
- Entry 6 00b whole (261). first "> # ⚠ ULM COPY"; mid L131 blank; last L261 "baseline stated beside it."
- Entry 7 00d whole (222). first "> # ⚠ ULM COPY"; mid L111 "> **A district operates on its own"; last L222 "*secretly awful*, the proportion".
- Entry 8 Robot_Cold_Physiology.md whole (184). first "# ROBOT COLD PHYSIOLOGY"; mid L92 "> ***Stopping is the dangerous act.***"; last L184 "*Full research record including".
- Entry 9 Siligel_Composition_Research.md whole (518). first "# SILIGEL — COMPOSITION RESEARCH"; mid L259 "> ***Feeding is the process"; last L518 "> not acquire, anything further."
- Entry 10 (the robot-biology language file) whole (74). first L1, the file's title line (carries a forbidden name, see its EXEMPT PROOF block); mid L37 "Real-world religious precedent"; last L74 "- Whether the [a lab's acronym, forbidden name] acronym itself".
- Entry 11 Weapons_and_Tools_Philosophy.md whole (73). first "# Weapons & Tools Philosophy"; mid L37 "**Bladed Melee** — tools of craft"; last L73 "- Now that the final season".
- Entry 12 DEVELOPER_RULINGS_LOG.md 2029, 2034, 2095-2121 (1+1+27 = 29), three Reads. first L2029 "## `DR-140` · ✅ **[a location's name, forbidden]" (EXEMPT block); mid (15th) L2107 blank; last L2121 "| **Files** | `Cities/Research_Logs/".
- Entry 13 00.1 contract 1-21, 172-451, 497-576 (21+280+80 = 381), three Reads. first L1 "# Kunlun — ULM Step −1: the input contract"; mid (191st) L341 "| L116–L116 | EXCLUDED"; last L576 "- **Q-23 — Blank lines inside excluded".
- Entry 14 00_Frame.md 1-20, 84-363, 380-556, 582-687 (20+280+177+106 = 583), four Reads. first L1 "# Kunlun — ULM Step 0: the frame"; mid (292nd) L355 "| G0-43 | `06` L55–56"; last L687 "  characterizes no place, and carries nothing" (corrected after a sed check; first log entry had named L686).
- Entry 15 01_Inherited.md 1-20, 62-202, 240-406 (20+141+167 = 328), three Reads. first L1 "# Kunlun — ULM Step 1: the audit"; mid (164th) L242 "### Reserved findings (RF): found, not adopted here"; last L406 "  (row 78), Q-8 (row 67), Q-9 (row 68)".
- Entry 16 02_Spine.md 1-23, 95-660 (23+566 = 589). Span 2 too large for one Read: read in three consecutive chunks inside the span (95-294, 295-474, 475-660). first L1 "# Kunlun — ULM Step 2: the spine"; mid (295th) L366 blank; last L660 blank (checked with sed). Handed row L494 checked with sed: it is the Phase 10 row ("only once Phases 1–9 exist"); the text "Phase 8" does not occur on it.
- Entry 17 02.2_Step2_Amendment.md 1-21, 262-414, 435-479 (21+153+45 = 219), three Reads. first L1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; mid (110th) L350 "| 176 | Workforce | 148,497"; last L479 (blank, to check with sed).
- Entry 18 03_Research.md 1-21, 66-326, 440-471 (21+261+32 = 314), three Reads. first L1 "# Kunlun — ULM Step 3: Research"; mid (157th) L201 "| 94 | Huts that close for winter"; last L471 "B7 HF-1 to HF-5. (C)".
- Entry 19 04_Phase_02 1-20, 142-333 (20+192 = 212), two Reads. first L1 "# Kunlun — ULM Step 4, Phase 2"; mid (106th) L227 "| 83 | **The Acts** |"; last L333 "| 126 | **After the run** |". Handed row L239 is row 88 (Borrowed Form not run; "Phases 3–10 unwritten").
- Entry 20 04_Phase_03 1-26, 96, 149-397 (26+1+249 = 276), three Reads. first L1 "# Kunlun — ULM Step 4, Phase 3"; mid (138th) L259 "| 107 | **Everything outside is still.**"; last L397 "| 181 | **After the run** |". L96 is Phase 3's sweep row 15 answering Phase 2 L239 (Borrowed Form).
- Entry 21 04_Phase_04 1-26, 179-414 (26+236 = 262). Span 2 too large for one Read: two consecutive chunks inside it (179-298, 299-414). first L1 "# Kunlun — ULM Step 4, Phase 4"; mid (131st) L283 "| 137 | *The faith-and-pilgrimage sector"; last L414 "| 209 | **After the run** |".
- Entry 22 04_Phase_05 1-14, 126-381 (14+256 = 270). Span 2 too large: two consecutive chunks (126-255, 256-381). first L1 "# Kunlun — ULM Step 4, Phase 5"; mid (135th) L246 "| 58 | **The founding wave** (once)"; last L381 "- **The terminal differentiation check:**". Handed row L372 is row 133, Phase 8.
- Entry 23 04_Phase_06 1-22, 90, 97, 104, 157-403, 528, 533 (22+1+1+1+247+1+1 = 274); seven spans, the 247-line span read in two consecutive chunks (157-281, 282-403). first L1 "# Kunlun — ULM Step 4, Phase 6: meaning"; mid (137th) L268 "| 77 | **(d) A robot run down outdoors"; last L533 "| 52 | Phase 8 hand-forward: the initialed log".
- Entry 24 04_Phase_07 1-22, 100, 155, 159, 220-455 (22+1+1+1+236 = 261); the 236-line span read in two consecutive chunks (220-339, 340-455). first L1 "# Kunlun — ULM Step 4, Phase 7: order"; mid (131st) L325 "| 69 | **Its forms here:**"; last L455 "| 140 | After the run |".
- Every positional line above re-checked read-only with sed -n against its source (entries 1-24), and every handed row of the brief's sweep list checked with sed at its line.
- Sheet validation: the sources the sheet cites for the lines used here are entry 5 (general robot file) and entry 8 (cold file), both read whole on this list, so no extra opening was needed; the rulings lines the sheet cites (L2003, L2014, L2034, L2036) were not opened for the check (L2034 is on this list as entry 12, but it is a multi-city rulings row); the decisions file (DEC-616) has no path in the sheet: not opened.
- Positional lines carrying a forbidden name: entry 10 (first, middle and last), entry 12 (first), entry 19 (middle). Their PROOF blocks are placed first, each followed by its EXEMPT line.
- Read 24 of 24 entries. No file outside the list was opened. No grep or awk was run. The graph tool was not used (DR-145 item 2).

---

## Canon opened

**List entries (24, as the list file gives them; the list and the brief agree on count and spans).** ✅ = OPENED and read at its admitted span.

| # | Entry | Span read | Result |
|--:|---|---|---|
| 1 | Datasheet `Phase_8.md` | whole (18) | ✅ read first; Tier C, citation-only; differences below (DD-1 to DD-6) |
| 2 | `Robot_Physiology_Quick_Reference.md` | whole (183) | ✅ read first; validated below (SV-1 to SV-19) |
| 3 | `00_RUNBOOK.md` | 2662–2752 (91) | ✅ Step 4 |
| 4 | `03_The_Phase_Spine.md` | 82–272, 955–1022 (259) | ✅ general part; Phase 8 and its MUST OPEN block |
| 5 | general robot file | whole (507) | ✅ read before the cold file (phase spine L192–193) |
| 6 | `00b` | whole (261) | ✅ |
| 7 | `00d` | whole (222) | ✅ |
| 8 | cold file | whole (184) | ✅ |
| 9 | siligel composition file | whole (518) | ✅ |
| 10 | the robot-biology language file | whole (74) | ✅ |
| 11 | `Weapons_and_Tools_Philosophy.md` | whole (73) | ✅ no line names the city |
| 12 | `DEVELOPER_RULINGS_LOG.md` | 2029, 2034, 2095–2121 (29) | ✅ `DR-140`; `DR-147` to `DR-149` |
| 13 | contract (Step −1) | 1–21, 172–451, 497–576 (381) | ✅ |
| 14 | frame (Step 0) | 1–20, 84–363, 380–556, 582–687 (583) | ✅ |
| 15 | Step 1 | 1–20, 62–202, 240–406 (328) | ✅ |
| 16 | spine (Step 2) | 1–23, 95–660 (589) | ✅ |
| 17 | Step 2 amendment | 1–21, 262–414, 435–479 (219) | ✅ |
| 18 | Step 3 | 1–21, 66–326, 440–471 (314) | ✅ |
| 19 | Phase 2 | 1–20, 142–333 (212) | ✅ |
| 20 | Phase 3 | 1–26, 96, 149–397 (276) | ✅ |
| 21 | Phase 4 | 1–26, 179–414 (262) | ✅ |
| 22 | Phase 5 | 1–14, 126–381 (270) | ✅ |
| 23 | Phase 6 | 1–22, 90, 97, 104, 157–403, 528, 533 (274) | ✅ |
| 24 | Phase 7 | 1–22, 100, 155, 159, 220–455 (261) | ✅ |

**The phase's MUST OPEN rows** (phase spine L959–967):
- ✅ **OPENED — the robot biology folder,** before any siligel, coolant or glitch-coolant claim: the general file (entry 5), the cold file (entry 8), siligel composition (entry 9), the language file (entry 10).
- ✅ **OPENED — the weapons and tools philosophy** (entry 11). **Opened-and-empty for the city:** no line names it; used as national canon on what tools are for (row 31; Q-4).
- ⚠ **n/a — gear catalogs:** no file on this list. The weapons file names an item catalog (L3) that is not on the list (REQ-1); no item is named here.
- ⚠ **n/a — slang:** no file; slang waits for the cultural synthesis (`DR-140` item 2, L2034). Written so (row 60).

**Generators used:** G2, physical and environmental (contract row L245: the cold, calm, dark, dry dome; no exposed rock); G3, function (L246: records, the relay, the ice cores, the archive, the outpost's chambers); G4, founding (L247: plant and record crossed, no practice; traditions only from the city's founding); G5, network (L248: one seasonal road, the shared outpost, imports); G8, composition (L251: 24 rows as starting stock only); G7 (L250) only as Step 3's comparables, never a Kunlun fact. G6 absent (L249: none is sited here); G1 deferred (L244; `DR-8`): not used.

**The handoff sweep** (every row the orchestrator listed; each line read at source and checked with `sed`):

| # | File | Line | Row | How this phase takes it up |
|--:|---|---|---|---|
| S-1 | spine (16) | L494 | Row 77: G1 deferred to Phase 10, "only once Phases 1–9 exist" | **Guard only.** The line's target is Phase 10; the text "Phase 8" does not occur on it. Nothing here is written toward a symbol (`DR-8`) |
| S-2 | Phase 2 (19) | L239 | Row 88: Borrowed Form not run; "Phases 3–10 unwritten" | **Taken up:** this phase's empty categories are empty by ruling (`DR-140` items 2–3), not because the place came up empty, so Borrowed Form does not run; nothing is borrowed (row 7). Phase 2's predicted gap (b), forming practitioners without a school, is met by the mentor institution at the work (row 33) |
| S-3 | Phase 3 (20) | L96 | Row 15: Phase 2 row 88 answered two ways (the human half none sited; the smell gap physical) | **Taken up:** consistent; the human half of every pairing practice has no co-present form here (row 6 (2)); nothing borrowed |
| S-4 | Phase 5 (22) | L372 | Row 133: what leaves as made things (chambers, the joint engineering, records, contact); what it imports | **Taken up in full:** rows 20, 24–25 (out); rows 10, 23, 25, 29 (in) |
| S-5 | Phase 6 (23) | L90 | Sweep row 3: spine L494 names "Phases 1–9" | **Guard only,** as S-1 |
| S-6 | Phase 6 (23) | L97 | Sweep row 10: Phase 3's L96 | **Guard only;** consistent with S-2, S-3 |
| S-7 | Phase 6 (23) | L104 | Sweep row 17: "the uncompared record and the outpost's attempt carry no meaning on admitted lines (Phase 8, relation)" | **Taken up in part:** the outpost's attempt as making (row 24); the uncompared record as a made record with an unread pair (row 26). The other place is not used |
| S-8 | Phase 6 (23) | L284 | Row 86: whether the log records its own gaps, a candidate for Phases 7–8 | **Taken up:** the log as a candidate made thing (row 22); not adopted |
| S-9 | Phase 6 (23) | L388 | Row 138: the record as the made thing and its gaps; an initialed or signed log; "nothing thrown away for being unused"; nothing made for the dead | **Taken up in full:** rows 21, 22, 23, 36 |
| S-10 | Phase 6 (23) | L528 | Single-reader table row 47: spine L494 targets Phase 10 | **Guard only,** as S-1 |
| S-11 | Phase 6 (23) | L533 | Single-reader table row 52: the Phase 8 hand-forward (the initialed log; "nothing thrown away") | **Taken up,** as S-9 (rows 22–23) |
| S-12 | Phase 7 (24) | L100 | Sweep S-4: spine L494 | **Guard only** |
| S-13 | Phase 7 (24) | L155 | Sweep S-59: Phase 6 L90 | **Guard only** |
| S-14 | Phase 7 (24) | L159 | Sweep S-63: Phase 6 L284 handed to Phase 8 | **Taken up,** as S-8 (row 22) |
| S-15 | Phase 7 (24) | L327 | Row 71: no qualification is written; the signed log handed to Phase 8 as a candidate made thing | **Taken up:** no test, rank or certificate is made (row 22); the log stays a candidate |
| S-16 | Phase 7 (24) | L444 | Row 134: chambers (the non-thematic export), the record, contact, cores and catalog as made things; the signed log; imports | **Taken up in full:** rows 20–25 |

### Sheet validation (`Robot_Physiology_Quick_Reference.md`, as it stands today)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| SV-1 | L4: the general file is 507 lines; the cold file 184 | general file (entry 5); cold file (entry 8); `wc -l` | MATCHES (507; 184) |
| SV-2 | L18–19: dressed or not dressed, never gated by her body | general L47–51 | MATCHES |
| SV-3 | L23–24: altitude costs nothing; cold costs a great deal | cold L12–13 | MATCHES |
| SV-4 | L26–32: plating; the death spiral; warmed charging shelters | cold L23–51 | MATCHES |
| SV-5 | L37–39: embrittlement; lubricants below ~−40 °C; coolant leaks | cold L79–83 | MATCHES |
| SV-6 | L40–43: safer moving than resting | cold L87–104 | MATCHES |
| SV-7 | L44–46: open items (siligel at extreme cold; coolant in deep cold) | cold L129–140; general L495–507 | MATCHES |
| SV-8 | L50–51: siligel energy first, repair second; composition TBD | general L240–252 | MATCHES |
| SV-9 | L52–54: coolant as drink; robot coffee | general L275–277 | MATCHES |
| SV-10 | L54–57: the glitch-coolant variety/potency axis | general L279–285 | MATCHES for the axis. The general file's example cities are other locations' lines: read as national canon only |
| SV-11 | L58: a city's place on that axis is the CST's | rulings L2034 (`DR-140` item 2) | NOT CHECKABLE: multi-city rulings row, checked by the orchestrator. **DIFFERS in its other source:** the general file (L285) still says cities "can be placed anywhere along it … as needed" and carries no such rule; the sheet records that lag itself (L172). Recorded, not corrected |
| SV-12 | L59–65: smoking; hands and fire, the fire moving inward | general L289–325 | MATCHES |
| SV-13 | L71: the ULM writes the day's structure; dishes, music, dress styles, games and slang wait | rulings L2003, L2034 | NOT CHECKABLE: L2003 is not on this list; L2034 is a multi-city rulings row, checked by the orchestrator. The part "robots do not work 100% of the time" MATCHES general L331–342 |
| SV-14 | L83–86: human-forbidden locations, a safety measure | general L379 | MATCHES (the other named location: national canon only) |
| SV-15 | L118–121: personality, build and language set at fabrication | general L420–426 | MATCHES |
| SV-16 | L143–147: senses lean to place, a tendency | general L446–448 | MATCHES |
| SV-17 | L152–156: siligel mined, then synthesized; warmth costs siligel | general L469–491 | MATCHES |
| SV-18 | L172: the general file does not yet carry `DR-138`/`DR-140` | general L442–507 (its last section is the 2026-11-15 rulings) | MATCHES: the lag persists today |
| SV-19 | L179–183: everyday life waits; no national music form; `DEC-616` not decided | rulings L2034, L2036; the decisions file | NOT CHECKABLE: L2034 multi-city (checked by the orchestrator); L2036 not on this list; `DEC-616` has no path in the sheet |

### Datasheet differences (`Datasheets/Phase_8.md`, against live sources; the live source governs)

| # | Datasheet line | Live source | Result |
|--:|---|---|---|
| DD-1 | L7: MUST-OPEN coverage "2 of 2" addresses | phase spine L962–965 | MATCHES: two addresses; the second also names gear catalogs and slang, which have no address of their own |
| DD-2 | L11: the weapons file, zero hits for the city, 73 lines | entry 11, read whole; `wc -l` 73 | MATCHES, by reading (no search run) |
| DD-3 | L12: the spec checked against "the full 250-line file" | contract L255, L448 (the spec is 261 lines, covered L1–261) | DIFFERS in the count; the spec is not on this list, so the contract governs here |
| DD-4 | L13: the robot facts point to the Tier U sheet | entry 2 | MATCHES as a pointer; dated: the sheet now also carries `DR-140`'s lines (L169–183), which the row does not mention |
| DD-5 | L14: spec L207's engineering particular quoted as background lore | contract L201 (row 24), L405: DEMOTED pending provenance (contract Q-4) | DIFFERS in standing; not used here |
| DD-6 | L16–18: "this phase will need genuinely new synthesis" | rulings L2034 (`DR-140` item 2) | DIFFERS (dated before the ruling): dishes, music, dress styles, games and slang wait; this phase writes function only |

---

## 1 · A — The native layer first, the transplanted second, kept separate

**Formalized first** (phase spine L137–139): the city's making is already written, scattered: its products (spine rows 14–15; Phase 7
rows 10–13), its material handling (Phase 3 rows 65–66, 97–99; Phase 4 rows 81, 94–95), its sustenance (Phase 4 rows 87–88, 97), its
downtime's structure (Phase 4 rows 117–127) and its speech (Phase 4 row 193; Phase 7 row 65). The spec supplies nothing on food, art or
slang (contract row 30, L207; DS L12). **The ordinary condition first** (phase spine L196–198): every resident is a robot, clothed,
sheltered and mobile; altitude costs her nothing; cold costs charge, output and structural integrity (sheet L23–24; cold L12–14); no
living human is present (physiology L379). Nothing below is written against a bare body.

| # | Layer | Finding | Grounds | Standing |
|--:|---|---|---|---|
| 1 | **Native: what the place made of its own conditions** | (a) Its products are records and links, kept or sent, never consumed, and none is something it runs on (spine rows 14–15). (b) Its material discipline is the crossing: dressed at every door, the glove per task, a carried thing set down to wait, nothing knocked carelessly outdoors (Phase 4 rows 81, 94–95; Phase 7 row 65). (c) Its sustenance comes from outside and is drawn down through the dark (Phase 4 rows 88, 100). (d) Its traditions can only begin with the city (Step 1 row 29); the observing program is its own (Step 1 RF-5) | as cited | canon; Proposed; provisional (c) |
| 2 | **Native, but not its own making: the inherited plant** | The station's plant, records, research, equipment and techniques were taken up as the city's own, never as a continuous heritage (Step 1 row 27; brief §4 item 5); the plant crossed, the practice did not (am. row 138); its methods were relearned from its records, the founders' own era's skills never barred (am. row 139). **So the oldest made things in the city were made by a practice the city never saw done** (spine row 21, narrowed) | Step 1 row 27; am. rows 138–139 | canon; Proposed |
| 3 | **Transplanted: the 24 origin rows, starting stock only** | Stock reaches a robot here only through the community, never through her own origin (Phase 2 rows 76–77; physiology L216); no row is a majority, so no stock's making can stand in for the city's (Phase 2 row 49). **Its practices are not written yet, by ruling, not by refusal** (Phase 2 row 80). The top-tier stock's lore is deliberately underdeveloped (Step 1 row 48) | Phase 2 rows 49, 76–80 | canon; Proposed |
| 4 | **The national layer, inherited and inflected** (frame AS-9, AS-10) | Siligel as food (physiology L238–247); coolant as drink (L275); robot coffee, glitch-coolant and vapor products as national institutions with local variation (L277–325); clothing ordinary, functional and fashionable (L38–51); the national language (brief §4 item 6); leisure owed to nobody (L356–358); mentor/mentee bonds (L418); tools before weapons (weapons file L13–17). **Determined nationally; the local form waits** wherever `DR-140` holds it | as cited | canon (national) |
| 5 | **How the layers meet: the conditions filter the stock before any taste does** | A practice either stock brings survives here only in a form that can be done (1) indoors or moving, because stillness outdoors costs reserve (cold L87–104; spine row 12); (2) among robots only (frame RF-12); (3) without soil, rock, plants or food labor (Phase 3 rows 73, 85; Phase 4 row 168); (4) with warmth paid for, from the supply or her own siligel (physiology L484–491; Phase 4 row 90); (5) with materials laid in while the road is open (Phase 4 rows 96, 102). **Third order:** (1) the stock supplies starting forms; (2) the conditions strip every form that cannot be done warm, indoors and among robots; (3) so what the cultural synthesis will find here is a stock already filtered by warmth | as cited | inference from canon; candidate |
| 6 | **What has no co-present form here** | (1) Anything that needs a living human: the human half of every pairing practice (Phase 2 row 89 (a); frame RF-12). (2) Anything grown or cooked: none is sited here (row 13). "None is sited here", never "none is possible here" | Phase 2 row 89; frame RF-12 | result |
| 7 | **No Borrowed Form** | The categories empty here are empty by ruling (`DR-140` items 2–3), not because the capability reading predicted a gap (Phase 2 row 88; Phase 3 row 15). Nothing is borrowed | Phase 2 L239; Phase 3 L96 | result |

---

## 2 · B — Function before aesthetics, component by component

### 2.1 Cuisine, for every population present

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 8 | **One population to feed: 148,497 robots.** No living human is present (physiology L379), so **no human dish, meal or food labor is sited here** (Phase 4 rows 87, 168; am. L440: "robots charge, and eat on no admitted line", read as no human eating). The early humans' sustenance is history (`DR-16`) | Phase 2 row 41; Phase 4 rows 87, 168 | canon; result |
| 9 | **What the body requires.** Siligel, energy first and repair second (physiology L240–247); coolant for thermal regulation (L275). Two developer statements on siligel are binding: energy first, and its form, set like flan, dark gray-green-blue-gray (siligel file L12–14). Its composition and classes are not ruled (physiology L249–252; siligel file L7–10): **no class, ingredient, taste or grade is written** (Q-6) | physiology L240–275; siligel file L7–14 | canon (national) |
| 10 | **Demand (1): supply from outside, through a store.** No exposed rock is on the city's lines (frame RF-17), so siligel arrives by shipment (frame AS-4, provisional; physiology L469–482), laid in during the open season and drawn down through the dark (Step 3 row 3; Phase 4 row 100). Its handling is the baseline's sustenance term, about 483 workers (3.25 per 1,000, a flat national rate; Phase 4 row 97; Phase 7 row 3). **So the city's kitchen is a store and a handling trade, not a cooking trade.** Whether the store must be kept warm is unwritten: siligel's behavior at extreme cold and coolant's in deep cold are open nationally (cold L131–140; sheet L44–46) (Q-1; REQ-2) | as cited | provisional |
| 11 | **Demand (2): eating is warming.** Processing siligel is exothermic, so keeping oneself or another warm burns more of it (physiology L484–491). (1) The coldest months draw most. (2) The coldest month and the leanest store come together in late August (Phase 3 row 130, provisional). (3) **So the draw is heaviest where the store is lowest:** sustenance here is a reckoning against the dark's end, not a menu. No rate or quantity written. **Seen (candidate):** the store's falling level read as the gauge of the dark (Phase 3 row 142) | physiology L484–491; Phase 3 rows 130, 142 | canon; provisional |
| 12 | **Demand (3): sustenance is shared by economy.** Warmth shared is warmth spent once (Phase 4 row 90). (1) Keeping warm alone costs her own siligel. (2) So the economical place to be fed and warm is the shared warm room. (3) So intake and rest gather in the same rooms, by economy rather than custom. *When* siligel is taken is unwritten (Phase 4 row 87); **no meal, occasion or shared table is written** | Phase 4 rows 87, 90, 118 | canon; inference |
| 13 | **Ruled out by the conditions.** No growing (no soil, plants or rock: Phase 3 rows 73, 85); no food labor (Phase 4 row 168); no cooking fire (no combustion is written at the city: Phase 3 row 76); no smell of food (Phase 3 row 88). None is sited here | as cited | result |
| 14 | **Robot coffee, glitch-coolant, vapor products: national; their local form held.** Robots consume for pleasure, not only maintenance (physiology L277); **the city's place on the glitch-coolant axis is the cultural synthesis's** (sheet L58; `DR-140` item 2, L2034); smoking is genuine and its experience deliberately ambiguous (L289–325), its local prevalence held with the drinking scene (Q-5). **Conditions only:** recreational consumption gathers where downtime gathers, in the warm rooms (Phase 4 row 118); visible vapor is a resident's own choice (Phase 3 row 108); outdoors under the lid any vapor stays in the layer the instruments look through, if the dark-and-quiet discipline holds (Phase 3 row 149; conditional) | as cited | held; conditions written |
| 15 | **The after-work coolant habit, open.** Nationally it is the equivalent of water after exertion (physiology L275); in deep cold a robot must keep heat, not shed it, and coolant's deep-cold behavior is unestablished (cold L139–140). Whether the habit carries here stays open (Phase 4 row 123) | physiology L275; cold L139–140 | open |
| 16 | **The hearth's function (candidate).** National canon: smoking unites the hand and fire, and for a robot the fire moves inward, to her own energy processing (physiology L305–321). Here no open flame is written and every warm room's heat comes from a supply no line names (spine row 44). **So the hearth's function, gathering at a source of warmth, is served by the warm room and by each robot's own processing.** A reading of function, not a practice (RF-1) | physiology L305–321; spine row 44 | candidate |

### 2.2 Music

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 17 | **Held by ruling.** There is no national music form, robots' included; music is regional, by subnet, and derived after the DCI (`DR-140` item 3, L2034; sheet L181–182). **No form, instrument, occasion or performer is written** (Q-2) | rulings L2034 | held |
| 18 | **What the conditions allow and rule out for any sound-making.** (a) Outdoors there is no weather sound, so every sound has a maker and a fault announces itself as a new sound (Phase 3 row 74). (b) Making sound outdoors means stopping, and stopping is the dangerous act (cold L87–97): it is paid from her own reserve. (c) Near the instruments, sound and emission are kept low if the dark-and-quiet discipline holds (Phase 3 row 78; conditional). (d) The city falls quiet together at the hour the clock sets (Phase 3 row 77). **So sound-making, whatever its form, lives in the warm rooms, outside the made night's hour, away from the instruments' ring** | as cited | conditions; candidate |
| 19 | **Hearing, held.** Robots hear a wider range of sound and vibration (physiology L187); which way this city's residents lean is its own later finding (L448; Phase 3 RF-1; Phase 9). Anything made to sound and kept outdoors meets the cold's material effects (cold L79–83), equipment only | physiology L187, L448; cold L79–83 | held |

### 2.3 Arts, craft and material culture

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 20 | **What the city makes: records and links.** The sky record, the ice-core record, the seed catalog (Step 1 rows 33–38); contact with orbital structures, a flat capability (Step 1 row 35); engineering (Phase 7 row 10). Half of astronomy and half of ice-core science are booked as national need; the relay and the archive are booked nowhere (am. rows 132, 147, 178). **Every one is kept or passed on, never consumed** (spine row 14) | as cited | canon; Proposed |
| 21 | **The record is the chief made thing, and its flaws are absences.** A night not observed cannot be observed later (spine row 17); nothing fills a missed night, and nothing written marks a gap as a gap (Phase 6 row 86). **So the city's chief made thing is a series, flawed only by what is missing.** **Hooked:** a gap in a log, found later by whoever reads it (spine row 54) | spine rows 17, 54; Phase 6 rows 86, 138 | Proposed |
| 22 | **The log at each instrument (candidate).** An initialed or signed log is a real comparable (Step 3 row 66); whether a log records its own gaps is a candidate (Phase 6 row 86; Phase 7 rows 71, 77). **Not adopted:** no Kunlun line writes one. If written, it would be the one made thing that shows who kept the series and who lapsed. **No qualification, test or certificate is made** (Phase 7 row 71) | Step 3 row 66; Phase 6 row 86; Phase 7 rows 71, 77 | candidate; result |
| 23 | **"Nothing thrown away for being unused" (Phase 6 row 39), and its material ground.** (1) Only snow and ice are local; every hard thing came in by road (Phase 3 row 73, provisional). (2) In the dark a failed part waits for the road (Phase 4 row 102). (3) **So a spare discarded in the light is the one missing in the dark:** keeping what is not yet used has a supply reason beside any regard for records. What does leave goes out on the haul's return or into the ice (Step 3 row 54; Phase 4 row 96) (RF-7) | as cited | candidate |
| 24 | **Chambers, the non-thematic made thing, at the height.** The city's scientists and engineers, with the launch neighbor, established and staffed the chamber outpost at Mountain Pass Airport; chambers went to cities across the region; no robots were made there (spec L203 via contract L401; Phase 5 rows 2, 21). The airport file's own account: an attempt to give the plateau cities a capability of their own instead of waiting on shipments (Phase 5 row 82). It ran on the grid's residual overflow, last in line (Step 1 RF-8). **Made at a shared place on the road, not inside the city's edge** (Phase 7 row 12). Pre-war clauses only (Q-8) | as cited | canon (pre-war clauses); provisional |
| 25 | **What leaves and what comes in, as made things** (Phase 5 row 133). **Out:** records, contact, chambers, engineering and staff time (Phase 7 row 11). **In:** warmth and charge from an unnamed supply, siligel, bulk, hard materials, parts and spares (Phase 5 rows 79–85; Phase 7 row 13). **Everything the city consumes is made elsewhere; everything it makes is kept or sent** | as cited | canon; provisional (in) |
| 26 | **The uncompared record** (Phase 6 L104). The ice-core record has never been cross-referenced with a second, independently made record (Phase 5 row 27; the other place: not used). A made record with an unread pair; relation only | Phase 5 row 27 | canon (tie); relation |
| 27 | **Material culture outdoors: everything made is judged by whether it survives the cold.** A knock that dents at −10 °C cracks at −50 °C; lubricants are near-solid below about −40 °C, and ten of twelve monthly means lie below it (spine §1.1); seals fail and coolant leaks; seizure is real (cold L79–83; sheet L37–39). Instruments need heat to work, frost is cleared daily, and designs drop moving parts (Step 3 row 42, comparable). **So a made thing for outdoors is chosen first for surviving the cold and the crossing;** what cannot is kept in or tended daily. Equipment only | cold L79–83; spine §1.1; Step 3 row 42 | canon; comparable |
| 28 | **Material culture indoors: static and the crossing.** Dry warmed rooms build static that destroys electronics, and ice gives no earth (Phase 3 row 97); whatever crosses into warmth waits out condensation (Phase 4 row 94). **Handled:** a carried thing set down to wait; earthing as a handling discipline. Equipment only | Phase 3 row 97; Phase 4 row 94 | comparable |
| 29 | **The only local materials are snow, ice and the cold below them.** No exposed rock (frame RF-17); a seasonless cold of about −58 °C at 10 m (Phase 3 row 62, ONE SOURCE); natural cold as free storage is a real practice (Step 3 row 55, comparable); stores below ground are a candidate (Step 3 row 267). Whether the city builds with snow or ice is not written | as cited | canon; comparable; candidate |
| 30 | **What is set down outdoors is kept, then buried in order.** About 6–8 cm of snow a year lands and stays (Phase 3 row 60); anything not lifted sinks level and goes under within years (Phase 3 row 127, inference). So any made thing left outdoors joins a buried ledger unless someone lifts it; who decides is unwritten (Phase 7 row 27) | Phase 3 rows 60, 127 | candidate (carried) |
| 31 | **The tools the work calls for, by the national philosophy's categories** (weapons file; no line names the city; categories only, no item names; Q-4). See the sub-table below | weapons file L13–57 | canon (national); Proposed (fit) |
| 32 | **Tools stay tools.** Almost everything in the taxonomy is, at root, not a weapon (weapons file L15); nothing on the city's lines turns a tool to harm. The intimate categories, coolant-tending and diagnostic tending (L45, L55), run robot to robot only here: their human half has no co-present form (frame RF-12) | weapons file L15, L45, L55 | canon; result |
| 33 | **How craft passes: beside a keeper, at the work.** Mentor/mentee bonds are a genuine robot institution (physiology L418); no school is sited and none is needed (Phase 7 row 60); formation goes through low-risk tasks first (Step 3 row 27, comparable); with no senescence, no death forces a handover (Phase 7 row 64). **Done:** the crossing and the glove learned before the instrument (Phase 7 row 72) | as cited | canon (institution); candidate (form) |
| 34 | **Arts: conditions only, held for the cultural synthesis.** No art form, object or occasion is written (contract row 30: no art admitted; `DR-140` item 2). Outdoors, anything set down stays and sinks (row 30), and light near the instruments is kept in if the discipline holds (Phase 3 row 110; conditional); downtime gathers in the warm rooms (Phase 4 row 118). **So any made thing meant to be looked at for itself has an indoor home by economy, and an outdoor one only at the price of lifting** | as cited | held; conditions |
| 35 | **The chamber room and the robot made here (provisional, frame AS-5).** If the city holds a chamber, it is the one interior where something is made rather than kept (Phase 3 row 123); a build is initiated by a local community for a local need (physiology L422–424) and takes a real waiting period (L434). **A robot is the one thing the city may make that stays and is neither record nor link** | physiology L422–434; Phase 3 row 123 | provisional |
| 36 | **Nothing made for the dead is written.** The early humans' post-mortem apparatus, any monument and how these robots handle death wait for the DCI's full completion (`DR-148` items 1–2; `DR-149`, L2120). National canon: ossuary metal is sacred and never reclaimed (physiology L122–133); no ossuary is sited here | rulings L2110–2111, L2119–2120 | held by ruling |

**Row 31's sub-table: the weapons file's categories, in their civilian identity, against the city's own lines**

| # | Category (weapons file) | Its civilian identity | At Kunlun |
|--:|---|---|---|
| 31a | Blunt melee (L35) | ice axes, crowbars, sledgehammers; every household and crew | Present by the work: clearing what lands, re-leveling and lifting (Phase 4 rows 103, 106) |
| 31b | Bladed (L37) | ice-core drills, flensing knives, saws; tools of craft and provision | Present: the ice-core drill site and core cutting (Step 1 row 38; Phase 7 row 5) |
| 31c | Thermal, coolant-tending (L45) | tending a robot's coolant, or self-maintenance; tenderness, not utility | Present among robots only: robot care, about 1,856 maintenance workers at the flat rate (Phase 4 row 97) |
| 31d | Drain, diagnostic tending (L55) | an act of trust, one looking after the other's ability to function | Present by the need (robot care, Phase 4 row 109); no form written |
| 31e | Arc and Signal (L47, L57) | electrical and network maintenance; diagnostics and network administration | Present: the relay and the hub link (Phase 5 rows 25, 34) |
| 31f | Cell-fed (L49) | vehicle and chamber maintenance | Chamber upkeep, provisional (frame AS-5); vehicles: none admitted (Phase 4 row 138) |
| 31g | Structural ordnance (L53) | glacier management; keeping a settlement standing | Re-leveling and lifting on firn that moves about 10 cm a year (Step 3 row 48, comparable); no venting written |
| 31h | Thrown/explosives (L39) | controlled destruction to prevent a larger disaster | **None is sited here:** a flat summit with 2.7 m of relief (Phase 3 row 59) |
| 31i | Small and long guns (L17, L31) | institutional, rare, outward-facing | **None is sited here:** the human ban needs no running enforcement (Phase 7 row 52) |
| 31j | Heavy (L33) | convoy escort and demolition, collective | Not written for the city's stretch of Hwy 37 |

### 2.4 Dress and appearance

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 37 | **The general answer: coat, gloves and layers, for every resident, all year.** Clothing is ordinary, near-universal, functional and fashionable (physiology L38–51); dressed or not dressed, never gated by her body (sheet L18–19). Every monthly mean is below −34 °C (spine §1.1), so the cold-weather register is a year-round need. **Dress styles wait** (`DR-140` item 2) | physiology L38–51; sheet L18–19 | canon |
| 38 | **The work requires garments that go on and off often.** Dressing is the day's first act and comes again at every crossing (Phase 4 row 81); outdoors is crossed, not stayed in (Phase 4 row 91). A requirement of function, not a style | Phase 4 rows 81, 91 | Proposed |
| 39 | **The work requires the glove chosen per task.** Insulation trades against dexterity (physiology L53–57): fine instrument work takes thin gloves for short stretches; heavy upkeep can take heavier ones (Phase 3 row 90). **So gloves vary by trade and task, not by fashion;** one day's work may need several (candidate) | physiology L53–57; Phase 3 row 90 | canon; candidate |
| 40 | **The coat worn indoors at work.** The archive, the cores and the instruments are kept cold, and the keepers dress to go *in* (Phase 3 rows 116–117, 120; Phase 4 row 105). (1) The coat comes off at rest in the warm rooms. (2) So for the keepers the coat marks duty and its absence marks rest: "Warmth marks rest, and cold marks duty" (Phase 3 L273), carried onto the body. (3) **Seen:** a keeper in her coat indoors is at work. Scoped to the institution trades, a share no line gives | Phase 3 rows 116–120, L273 | Proposed |
| 41 | **The keeper's warmth kept off the holdings (candidate).** The keepers' own warmth is the holdings' one warming hazard (am. row 145); a coat that holds her warmth in serves the holdings as well as her charge (RF-2) | am. row 145 | inference, held |
| 42 | **What the dome does not ask for.** No wind, drift or whiteout under a clear sky (spec L114 via Step 1 row 42): the hazard is cold, not moving air (Phase 3 row 93). Gear for wind and drift is dead weight here (Phase 3 row 162, from cold L123–125). Nothing is worn for breath (physiology L9). **Done:** the newcomer kitted for wind is the one carrying what she does not need | as cited | canon |
| 43 | **The coldest air is at the snow.** In winter the air at 1 m can be up to about 10 °C colder than at 2 m (Step 3 rows 39, 184), so kneeling to tend anything low puts the lower body in the coldest layer (Phase 3 row 94). Written for air and equipment; no temperature for a robot's body | Step 3 rows 39, 184 | comparable |
| 44 | **Static and garments (candidate).** A garment that builds static in the dry warm rooms is a hazard to the electronics its wearer handles (Phase 3 row 97). Equipment only (RF-3) | Phase 3 row 97 | inference, held |
| 45 | **Appearance.** Human-looking, with realistic skin at hands, face and ears over visible synthetic structure (physiology L27–36); a street in −60 °C air raises no breath clouds (Phase 3 row 108). Builds and senses lean to the needs of the community that began the build, a tendency, never an identity marker (L424, L448); which way they lean here is Phase 9's (Phase 3 row 177). Arrivals' and the made-here's builds mix, seen, not declared (Phase 2 row 86, provisional) | as cited | canon; held |
| 46 | **The specialist garment is not the city's dress** (`00b` L132–146). The vivid uniform would be the kept-cold rooms' work dress; the general answer is the upkeep worker's and the warm room's (about 58 in 100 residents are not in astronomy; about 30 in 100 keep the city running: Phase 4 row 77) | `00b`; Phase 4 row 77 | Proposed |

### 2.5 Play, sports, humor and leisure

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 47 | **The structure only.** What people do in free time is the cultural synthesis's (sheet L71; `DR-140` item 2). Leisure is owed to nobody, the material proof that leaving worked (physiology L356–362); here it is shared in person only with robots (Phase 4 row 117) | as cited | canon |
| 48 | **Play falls in the warm rooms, by economy.** Downtime costs warmth and gathers where warmth is (Phase 4 row 118); warmth exists only where it is built and paid for (Phase 3 row 89). **Inference:** a pastime that needs a large warm volume costs warmth per head; one that fits the shared room costs nothing extra (RF-4). No game written | Phase 3 row 89; Phase 4 rows 90, 118 | inference |
| 49 | **Outdoors, motion is cheap and stillness is dear.** A robot is safer moving than resting (cold L87–104; sheet L40–43): an outdoor activity that keeps her moving pays with the heat its motion makes; one that holds her still pays from her reserve. Weather never stops it (spec L103, L114 via Step 1 row 42). **A condition for the synthesis: an outdoor pastime here is done moving, or as a short, paid stop** (RF-5). No sport written | cold L87–104; sheet L40–43 | canon; candidate |
| 50 | **The free escapes already written:** the nightly dream, free because the charge is taken warm anyway (Phase 4 row 119); the unrequired watch of the sky, paid from her own reserve (Phase 4 row 120); flight mode as a cheap stillness (candidate, Phase 4 row 124). The dream is not carried as meaning (Phase 6 row 66) | Phase 4 rows 119–124 | Proposed; candidate |
| 51 | **Two seasons of leisure.** The light months: the road open, the upkeep and haul season. The dark: the same company on the store for about 131 days, with no newcomer (Phase 4 rows 127, 143; provisional) | Phase 4 rows 127, 143 | provisional |
| 52 | **Humor: the situations the conditions repeat, not the jokes.** The newcomer keeping the wrong hour, unpunished (Phase 2 row 68); the newcomer carrying wind gear (row 42); the keeper putting on her coat to go in (row 40). Their humor, if any, is held with games and slang (Q-3) | as cited | candidate situations; content held |
| 53 | **Sports and contests: none written.** The free share counts heads, not hours (Phase 4 row 166), so no line gives time for a contest; any form waits | Phase 4 row 166 | result |

### 2.6 Language and speech markers

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 54 | **The national language is dominant** (brief §4 item 6; frame AS-1). The supporting tier is not computed and no group is named (Phase 2 row 60; REQ-3), so code-switching cannot yet be written | brief §4 item 6; Phase 2 row 60 | canon; open |
| 55 | **Language is kept by building, not by households.** A robot's vernacular tracks the dominant local culture and the community who had her built (physiology L426); with no households and no human half, any language beyond the national one survives only while a building community keeps it (Phase 2 row 85). **A made-here robot's vernacular is the city's** (Phase 2 row 79; provisional, frame AS-5) | physiology L426; Phase 2 rows 79, 85 | canon; provisional |
| 56 | **What marks someone as from here (function only, no slang).** (a) **The hour:** for about 264 days the night is the clock's, not the sky's (spine row 10), so a resident's time words point to the agreement; a newcomer keeps the wrong hour (Phase 2 row 68). (b) **The reserve:** time outdoors reckoned as what is left, not as hours (Phase 4 row 193; Phase 7 row 72). (c) **The year:** told by the road's opening and closing, laid in and drawn down (Phase 4 row 143), since no month is mild (Phase 3 row 137). (d) **The vernacular:** an arrival's speech tracks the community that built her elsewhere, the native's the city's (Phase 2 row 86): heard, a tendency, never an identity marker | as cited | candidates on canon costs |
| 57 | **What the conditions do to speech outdoors.** No breath, so speech raises no vapor (physiology L9); no weather sound to talk over (Phase 3 row 74). But stopping to talk costs reserve (cold L87–97). **So outdoor talk is brief and on the move, and conversation gathers in the warm rooms** (inference). How far a voice carries under the lid and in thin air is held (Phase 3 row 82; REQ-5) | as cited | inference; held |
| 58 | **Every word exchanged with a human crosses the edge as signal.** No human may be present (physiology L379); humans reach the city only as accounts and data (Phase 5 rows 10, 99); the relay's users are wholly away (Phase 5 row 34). **So the city never speaks face to face with a human.** **Hooked:** a resident who has talked with humans only through the relay | as cited | canon; Proposed |
| 59 | **The dead liturgical language: none is sited here.** The language file makes it a register for memory-keeper-vocation robots, never a vernacular (language file L31–39; physiology L426), and leaves open which robots and where (L71); no line names the city. The city's keeping and that vocation share a shape: **shape is never ground for siting it here** (Phase 6 row 67's guard; RF-6; Q-9). Faith-adjacent, so any use waits | language file L31–39, L71 | result; guard |
| 60 | **Slang: held for the cultural synthesis** (`DR-140` item 2); no word is written | rulings L2034 | held |

---

## 3 · C — The general-population discipline, hardest here

| # | Component | The general answer, written first | The scoped minority on top |
|--:|---|---|---|
| 61 | Cuisine | siligel and coolant from the one store, taken where warmth is shared (rows 10–12) | none vivid is written; the sustenance handlers, about 483 (row 10) |
| 62 | Music | held; any sound-making in the warm rooms (row 18) | none |
| 63 | Craft and material | upkeep craft: clearing, lifting, re-leveling, spares, running parts, the crossing disciplines (rows 23, 27–28, 31a, 31g) | the sky and ice records, the relay, and the chambers at the outpost (rows 20–24): the institution trades and the shared outpost's staff |
| 64 | Dress | coat, gloves and layers; dressed at every door; the glove per task (rows 37–39) | the keepers' coat worn indoors in the kept-cold rooms (row 40), a share no line gives |
| 65 | Play and leisure | warm-room downtime; the nightly dream (rows 48, 50) | the unrequired watch outdoors, paid (row 50) |
| 66 | Language | the national language; the clock's hour and the reserve in speech (rows 54, 56) | the relay keepers' contact upward (row 58) |

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 67 | **The arithmetic** (`00b` L195–196): astronomy about 62,213 (41.9%); ice-core science about 15,553 (10.5%); the baseline 44,809 (30.2%); faith 15,553 (10.5%); the held sector 10,369 (7.0%) (Phase 4 row 190). **About 58 in 100 residents are not in astronomy;** the astronomy sector is read broadly. *Basis:* §22's own counts and raw shares on flat national working values; the baseline's 42,470 remainder carries D = 2.70 on Phase 4 row 160's reading, disputed by am. row 177 (Phase 7 row 3) [DoI derivation]. Each source scoped: §22 counts workers; spec L179 describes specialists; the weapons file describes categories, not shares | Phase 4 rows 77, 160, 190; Phase 7 row 3 | Proposed |
| 68 | **Refused as the general answer:** the observing night, the relay, the chambers, the kept-cold dress, the faiths' practice (held), the national drinking axis (held). Each stays scoped or held | rows 14, 20–24, 40 | Proposed |
| 69 | **Shadow proportion (`00d`): candidates, each a byproduct, unintended, unnoticed in-world, discoverable, no villain.** (a) The chief made thing is a series whose flaws are absences, and nothing written marks a gap (row 21): ask who reads the log for what is missing. (b) The spare kept against the dark reads as thrift or regard (row 23): ask why nothing is thrown away. (c) The keeper's coat at work reads as her job, while it guards the holdings as much as her (rows 40–41): ask who spends her working hours dressed. (d) Taking warmth alone costs siligel, so company is the economical choice and solitude the dear one (row 12; Phase 7 row 80): ask who rests alone. **Proportion:** the surface is true: a working robot city that keeps its records, mends with what it laid in, dresses for the cold, and rests and is fed warm together | as cited | candidates |

---

## 4 · D — The axis

**70 · This place's making is organized around: KEPT OR SENT, NEVER CONSUMED HERE.** *(PROVISIONAL; Q-7.)* Everything the city makes is a
record kept, a link held or a thing sent out along its road; everything it consumes (siligel, coolant, warmth, charge, hard materials,
parts) is made elsewhere and laid in. Its material culture follows: what it makes for outdoors is chosen for surviving the cold and the
crossing, and what it consumes is rationed against the dark. *Written to Kunlun's own column of the differentiation instrument,
write-only; no other row read.*

**71 · Peer-free test: could this be true anywhere?** In parts, yes: research stations make data, and remote places import what they eat.
**What could not be true just anywhere is the conjunction this place's own lines give:** a robot-only city with no food labor at all
(Phase 4 row 168), whose sustenance is processed in the body as heat, so that eating is warming (physiology L484–491); no exposed rock, so
every hard thing came in along one road that shuts in the deep dark (Phase 3 row 73; Phase 5 row 16); a cold that keeps every set-down
thing for nothing, so its making is for keeping (spine row 1, CF-1); products that are records and links, half booked by the nation and half
by no one (am. rows 132, 147); and chambers made at a shared place on its own road (Phase 5 row 21). Delete every other place's name from
each sentence and the claim stands.

---

## 5 · Band variance

| # | Finding | Grounds |
|--:|---|---|
| 72 | **Band 4** (148,497; Census I governs, `DR-4`). Phase 8 is mandatory for a Settlement (phase spine L125). The sub-location decomposition and the Band-5 analysis are deferred by ruling, and this pass says so (frame line 3; contract row 39): the city is written whole, at its height | phase spine L125; contract L216 |
| 73 | **The pattern of variation:** by trade (upkeep, the institution keepers, the relay keepers, the sustenance handlers: gloves, the coat at work, tools); by clock (the out-of-step take warmth and sustenance at other hours, Phase 4 row 113); by making (made here or arrived: speech and build, a tendency, Phase 2 row 86); by season (the light's open road and hauls; the dark's closed company on the store) | as cited |
| 74 | **The few genuinely shared items:** coat, gloves and layers changed at every door; siligel and coolant from the one store; the national language; the clock's hour in speech; rest, intake and downtime in the warm rooms; the crossing disciplines; no human food; no human voice inside the edge | rows 10–12, 37–39, 54–58 |

---

## 6 · Checked backward against Phases 1 to 7 only

| # | Earlier finding | Result |
|--:|---|---|
| 75 | Spine rows 1, 14–15, 17, 21, CF-1 | **Consistent;** the axis stands on rows 14–15 |
| 76 | Phase 2 rows 49, 76–80, 85–86, 88–89 | **Consistent:** the transplanted layer has no practices written, by ruling |
| 77 | Phase 3 rows 73, 76, 85, 88, 97–98, 108, 120, 127, 162 | **Consistent** |
| 78 | Phase 4 rows 81, 87–90, 97, 117–124, 166, 168, 193 | **Consistent:** no meal and no food labor; downtime written as structure only; the coolant habit kept open (row 15) |
| 79 | Phase 5 rows 2, 21, 27, 79–85, 133 | **Consistent;** taken up (S-4) |
| 80 | Phase 6 rows 39, 66, 67, 86, 138 | **Consistent;** the dream not carried as meaning; the shape guard applied (row 59) |
| 81 | Phase 7 rows 3, 10–13, 52, 60, 64–65, 71–72, 77, 134; its Q-9 | **Consistent;** the baseline's two bases noted (row 67); the chambers' standing follows Phase 7 Q-9 (row 24) |
| 82 | Contract rows 30, 36; frame RF-7 | **Consistent:** food, art and slang none admitted; dishes, music, dress, games, slang and the drinking scene held |

### What this phase holds back by ruling

| # | Component | What waits | Ruling |
|--:|---|---|---|
| 83 | Cuisine | dishes; any meal, shared table or occasion | `DR-140` item 2 (L2034) |
| 84 | Cuisine | the drinking scene; the city's place on the glitch-coolant axis; smoking's local prevalence (Q-5) | `DR-140` item 2 (`DEC-618` (a)) |
| 85 | Cuisine | siligel's composition and classes | not ruled (physiology L249–252) |
| 86 | Music | every form | `DR-140` item 3: no national form; regional, after the DCI |
| 87 | Dress | dress styles | `DR-140` item 2 |
| 88 | Play | games and sports' forms; humor's content (Q-3) | `DR-140` item 2 |
| 89 | Language | slang | `DR-140` item 2 |
| 90 | Arts | faith objects, holidays and rites | `DR-140` item 2 (the stage after the cultural synthesis) |
| 91 | Arts | anything made for the dead; any monument | `DR-148` items 1–2; `DR-149` |
| 92 | All | names of people and things; the symbol; prices and wages | contract row 32; `DR-8`; `DR-3` (via Phase 7 row 113) |
| 93 | All | the Band 4 decomposition | `DR-4` |
| 94 | Craft | spec L207's engineering particular | contract row 24 (DEMOTED; contract Q-4) |

**T4 - SHED:** the composition's tiers, per-nation rows and founders' stocks beyond "starting stock"; the climate table, the sky's bands, aurora and orbital geometry; the road's geometry beyond its closure; the store's fuel, technology and quantity; the relay's form; the archive's custody form and the seed archive's reason; the observatory's record; §22's decimals beyond who is in which trade; the early humans' history and the burial ground's form; the faiths' content; the national holiday lists; siligel's proposed classes, chemistry and toxicology; the weapons file's television-series notes and its war-era readings; every ranking.

---

## T3 position coverage

*The nine positions are the brief's; the coverage ledger's definitions are not on this list (REQ-4). A blank is a true gap.*

| # | Position | The row of this phase that covers it |
|--:|---|---|
| 95 | The Child | **Row 55:** a robot made here, whose vernacular is the city's (PROVISIONAL, frame AS-5) |
| 96 | The Lover, as a position | **Blank** |
| 97 | The Parent | **Blank** (the community that begins a build is not a parent, physiology L418) |
| 98 | The Ruler | **Blank** |
| 99 | The Elder | **Blank** |
| 100 | The Mentor | **Row 33:** the keeper beside whom craft is learned (canon institution; form a candidate) |
| 101 | The Passer-Through | **Rows 42, 56 (a):** the newcomer carrying wind gear, and keeping the wrong hour |
| 102 | The Neighbor | **Row 24:** the launch neighbor at the shared outpost, where chambers were made jointly (relation only) |
| 103 | The Lover faculty | **Blank** (the unrequired watch, row 50, is held, not counted, as earlier phases held it) |

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 104 | **Phase 9** | Which way builds and senses lean, as a tendency (rows 19, 45); the made-here's and arrivals' speech (rows 55–56); the sustenance handlers (about 483) and robot-care workers (about 1,856) as trades (rows 10, 31c); the keepers who dress to go in (row 40) | rows 10, 19, 31, 40, 45, 55–56 |
| 105 | **Phase 10** | Places and things to name, no names written: the store; the warm rooms where intake and downtime gather; the kept-cold rooms; the chamber outpost at Mountain Pass Airport; the log at each instrument (candidate) | rows 10–12, 22, 24, 40, 48 |
| 106 | **Step 5** | Check against the city's own culture material, last and as a check only: does it give dishes, a music, dress styles, games, slang, a drinking scene or an art this phase held, or give the city local food or hard material? | rows 8–60 |
| 107 | **Step 7** | **Gate 3:** no later phase writes a dish, a music form, a dress style, a game, a slang word, a drinking custom or smoking's prevalence; no human food or food labor; no local hard material; siligel by shipment stays provisional; no siligel class, composition or taste. **Gate 9:** the store's drawing-down (whom it decides against: the late arrival at the leanest store; the out-of-step) | rows 8–16, 23, 29, 54–60 |

**Held beyond the pass** (not a Phase or Step target; listed so nothing is lost):
- **The cultural synthesis:** the function constraints of rows 5, 10–16, 18, 34, 37–44, 47–53 and 56–57 as its inputs; dishes; dress styles; games; slang; humor; the drinking scene, the glitch-coolant axis and smoking.
- **After the DCI:** music, regional, by subnet (`DR-140` item 3). **After the DCI is fully complete:** anything made for the dead (`DR-149`).
- **After the run:** DD-3, DD-5 and DD-6 (datasheet corrections); SV-11 (the general file's lag on the glitch-coolant rule).

---

## Questions for the developer

**Every recommended answer is PROVISIONAL until the developer rules.**

- **Q-1 — Must the siligel and coolant stores be kept warm?** Siligel's behavior at extreme cold and coolant's in deep cold are open (cold
  L131–140). **Recommended (PROVISIONAL):** leave open; write only that a store exists and is drawn down; research both before any phase
  places or warms it (REQ-2).
- **Q-2 — Is music written "held for after the DCI" here?** **Recommended (PROVISIONAL):** yes: `DR-140` item 3 puts music after the DCI,
  regional by subnet; this phase writes only the conditions on any sound-making.
- **Q-3 — Is humor held with games and slang?** `DR-140` item 2 names games and slang, not humor. **Recommended (PROVISIONAL):** yes;
  write only the situations the conditions repeat (row 52).
- **Q-4 — May the weapons-and-tools philosophy be applied to a city's tools by category?** It is cross-media philosophy and names no city.
  **Recommended (PROVISIONAL):** yes, as national canon on what tools are for, by category only; item names wait for the item catalog
  (REQ-1).
- **Q-5 — Is smoking's local prevalence held with the drinking scene?** **Recommended (PROVISIONAL):** yes, as frame RF-7 grouped
  smoking, coolant and glitch-coolant; write existence and conditions only.
- **Q-6 — May siligel's form (set like flan, dark gray-green-blue-gray) be cited as canon?** The siligel file calls it a binding
  developer statement (L12–14), while the general file leaves composition open (L252–271). **Recommended (PROVISIONAL):** yes, the form
  only; never a class, composition or taste.
- **Q-7 — The axis wording.** **Recommended (PROVISIONAL):** "Kept or sent, never consumed here". Alternative, narrower: "Made to
  survive the crossing", for material culture alone.
- **Q-8 — Does the outpost's chamber-making count as the city's making?** **Recommended (PROVISIONAL):** yes, as relation, at the height,
  pre-war clauses only, never as made inside the city's edge (Phase 7 Q-9 governs its standing).
- **Q-9 — The dead liturgical language at Kunlun.** **Recommended (PROVISIONAL):** none is sited here; never site it by the shape it
  shares with the city's keeping.

### Reserved findings (RF)

- **RF-1 — The hearth's function served by the warm room** (row 16). *Would decide:* where gathering at warmth lives. **Not adopted.**
- **RF-2 — The keeper's coat keeps her warmth off the holdings** (row 41). **Not adopted;** an inference from am. row 145.
- **RF-3 — Garments and static** (row 44). **Not adopted;** equipment only.
- **RF-4 — A pastime's warm volume costs warmth per head** (row 48). **Not adopted.**
- **RF-5 — Outdoor activity favors motion** (row 49). *Would decide:* any outdoor pastime's form at the synthesis. **Not adopted.**
- **RF-6 — The liturgical language's shape shared with the keeping** (row 59). **Not adopted;** a guard.
- **RF-7 — The spare kept against the dark** (row 23). *Would decide:* whether "nothing thrown away" has a supply ground. **Not adopted.**
- **RF-8 — The datasheet's L207 particular** (DD-5). **Not used;** it stays with contract Q-4.

### Requests (REQ)

- **REQ-1 — The item catalog the weapons file names** (L3), for item-level tools. *Holds back:* row 31's items. *Sensitivity:* low.
- **REQ-2 — Siligel's and coolant's behavior at extreme cold** (cold L131–140). *Holds back:* rows 10, 15; Q-1. *Sensitivity:* high for a
  robot-only city on a store.
- **REQ-3 — The language supporting tier** (carried; Phase 2 REQ-1). *Holds back:* code-switching (row 54). *Sensitivity:* moderate.
- **REQ-4 — The coverage ledger's position definitions.** *Holds back:* the T3 table's readings. *Sensitivity:* low.
- **REQ-5 — Sound under the lid and in thin air** (carried; Phase 3 REQ-8). *Holds back:* rows 18, 57. *Sensitivity:* low.

---

## PROOF blocks

*Note on order: the three blocks whose positional lines carry a name this brief forbids (entries 10, 12 and 19) come first, each followed
by its EXEMPT line, so that nothing follows the final QUOTE line. The other 21 blocks follow in list order. Paths are given as the list
gives them.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Sumerian_Language_in_Robot_Culture.md
LRANGE: FULL
LINES: 74
L1: # Sumerian Language in Robot Culture
LMID: Real-world religious precedent for this exact shape is abundant and well-documented: Latin in the Catholic Mass, Sanskrit in Buddhist and Hindu liturgy, Ge'ez in Ethiopian Orthodox rites, Classical Arabic in Quranic recitation, Biblical Hebrew in Jewish liturgy. In every one of these cases, a dead or archaic language is reserved for sacred, formal, or ceremonial use — invocations, scripture, specific rites — without any adherent claiming it as their daily spoken language. Fluency in the liturgical register and fluency in daily life are understood as two entirely separate things, even by devoted practitioners.
LLAST: - Whether the U.R.U.K. acronym itself should be treated as an intentional in-world reference (i.e., someone who named the lab specifically had this in mind) or as a resonance a curious player/character discovers without it being an authored deliberate choice within the fiction — these have different narrative weights and are worth choosing deliberately rather than leaving ambiguous.
QUOTE: Fluency in the liturgical register and fluency in daily life are understood as two entirely separate things, even by devoted practitioners.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2029,2034,2095-2121
LINES: 29
L1: ## `DR-140` · ✅ **RELUNG PANEN'S WALK-THROUGH (`DEC-598` TO `DEC-623`): THE ELEMENT IS WATER (EARTH + WATER); FAITH, HOLIDAYS, FOOD, MUSIC AND EVERYDAY LIFE WAIT FOR THE CULTURAL SYNTHESIS IN EVERY CITY; THERE IS NO NATIONAL MUSIC FORM, MUSIC IS REGIONAL AND DERIVED AFTER THE DCI; THE LIT GROWING ROOMS ARE GLAZED; THE OUTDOOR BELT IS RE-SIZED AT THIS OASIS; A TEPENIAN-BORN HUMAN MAY BE RECOGNIZED AS HUMAN BUT NOT AS A PERSON** *(2026-11-17)*
LMID: 
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: its dishes, music, dress styles, games and slang wait for the cultural synthesis, the pass writing only what the place's conditions require and allow, function first
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-20,142-333
LINES: 212
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 83 | **The Acts** | The default frame spans both Acts and is mostly Act 2 (L2261–2263). At the height, written as an overall average (brief §4 item 10), the city sits in Act 2: residents are of the Federation, origin is ancestry, not identity (L2259; frame AS-8, **provisional**; frame Q-3). The boundary is a consolidation with a decisive moment, the national tower's completion (~2688), never a line crossed and never the creation of unity (L2280–2291). The orbital exit at ~2688 is national context, never a differentiator (L2293–2299; frame AS-11). **Form of words** (demonym-free; L2313–2316): *a city of the Federation, founded by robots of the Sinian Federation's learned origin and of the founding stock launched from its highway neighbor (Künnarantaiga and Mongolia). Stock: those, with 24 heritage rows. People: of the Federation, in name and identity. Local culture: its own.* Never a city "of" any origin nation | runbook L2256–2316; frame AS-8, AS-11 | A-26, B-185, C-233 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: So the transplanted layer is **a stock with no practices written yet, by ruling, not by refusal.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_8.md
LRANGE: FULL
LINES: 18
L1: # Kunlun — Datasheet · Phase 8 (Making)
LMID: | Category | Value | Citation |
LLAST: these categories; this phase will need genuinely new synthesis, not assembly.
QUOTE: Siligel/coolant/smoking canon, hands-and-fire theory, thermal-cost mechanics — mandatory before any siligel/coolant claim

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: FULL
LINES: 183
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: aren't produced sexually. Genuine internal pleasure-receptor network, not purely symbolic. Courtship customs
LLAST: - ⏸️ **Not decided (research):** robot sustenance at cities that do not process siligel (`DEC-616`).
QUOTE: **A city's place on that axis is the CST's, not the ULM's** — a ULM pass does not write it.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2752
LINES: 91
L1: # Step 4 — Write the phases
LMID: > | | |
LLAST: > to go check whether it was correctly refused or simply missed. **A pass may not proceed to Step 5 with a
QUOTE: **Push every finding to a physical or behavioral expression.** The violation is usually the gameplay.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 82-272,955-1022
LINES: 259
L1: # 0. Why eleven, and why these
LMID: | **1** Constraint & Capability | shared location facts · specs, climate data, infrastructure, and any energy/utility failure canon |
LLAST: as decoration without them.
QUOTE: **Practical rule: write the general answer FIRST, before the interesting one exists to be reached for.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md
LRANGE: FULL
LINES: 507
L1: # Robot Physiology and Cultural Practices
LMID: > actually be, worked from what a robot is physically made of, with published sources.
LLAST: > write that a robot left in the cold **can** die, never how or below what temperature.
QUOTE: A robot drinking coolant after hard work is the functional and cultural equivalent of a human drinking water after exertion.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00b_General_Population_Discipline.md
LRANGE: FULL
LINES: 261
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: 
LLAST: baseline stated beside it.
QUOTE: A city's most *famous* work is almost never its *biggest* work.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00d_Shadow_Proportion_Discipline.md
LRANGE: FULL
LINES: 222
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: > **A district operates on its own sincere conception of what "doing good" means and what a proper community
LLAST: *secretly awful*, the proportion is wrong — regardless of how well-sourced each individual finding is.
QUOTE: The Shadow is a **byproduct**, never the operating principle.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: **A cold robot cannot lift, sprint or strike as hard as a warm one at identical charge.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Siligel_Composition_Research.md
LRANGE: FULL
LINES: 518
L1: # SILIGEL — COMPOSITION RESEARCH
LMID: > ***Feeding is the process by which dark matter becomes luminous structure.*** **A robot eats something the
LLAST: > not acquire, anything further.
QUOTE: **(2) its physical form is flan-set, dark gray-green-blue-gray** *(§3b)*.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Weapons_and_Tools_Philosophy.md
LRANGE: FULL
LINES: 73
L1: # Weapons & Tools Philosophy
LMID: **Bladed Melee** — tools of craft and provision: ice-core drills, flensing knives, industrial saws. These exist because someone needs to cut, harvest, or build something, not because someone needs to hurt someone. A show scene built around one of these is a scene about *work*.
LLAST: - Now that the final season is confirmed to depict the war directly, worth deciding (once the show's actual outline exists) how many episodes that gets, and whether the transition from peacetime tool to wartime weapon happens gradually across the season or as a single sharp break tied to a specific inciting event.
QUOTE: That means almost everything in the taxonomy is, at its root, **not a weapon.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-21,172-451,497-576
LINES: 381
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L116–L116 | EXCLUDED | — | A pointer to a multi-city comparison file (one-location law). Not on the list, not opened. |
LLAST: - **Q-23 — Blank lines inside excluded sections: INERT line by line, or folded into the EXCLUDED span?** **Recommended answer (PROVISIONAL):** INERT line by line, as §5 writes them. The brief keeps INERT for blank lines, rules and separators, and the line-level form is the one in which the L222–226 slip was visible. *Readers: B (R3); A and C folded some blanks.*
QUOTE: Dishes, music, dress, games, slang, the drinking scene | wait for the cultural synthesis

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-20,84-363,380-556,582-687
LINES: 583
L1: # Kunlun — ULM Step 0: the frame
LMID: | G0-43 | `06` L55–56 | Add your worked examples to the manifest in the same commit | The `06` manifest | **No section for this subject exists;** the obligation applies at Step 10 only if this pass writes a worked example into a rule file. | B 122 |
LLAST:   characterizes no place, and carries nothing about another location into the pass. *(Round 3 (c) from A.)*
QUOTE: **RF-7 — Dishes, music, dress, games, slang and the drinking scene.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-20,62-202,240-406
LINES: 328
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: ### Reserved findings (RF): found, not adopted here
LLAST:   (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18 (row 61), and on frame Q-4 (not run), Q-5 (row 58) and Q-6 (row 81).
QUOTE: This is the only route by which the city has traditions at all

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,95-660
LINES: 589
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID: 
LLAST: 
QUOTE: **every product of its work is a record or a link** (data, cores, a catalog, contact, chambers that leave), something kept or passed on, never consumed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-21,262-414,435-479
LINES: 219
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 176 | Workforce | 148,497 | 148,497 | Census I, raw (`DR-4`), the whole population counted as workforce; §22's three tiers sum to it by hand | A · B · C343 |
LLAST: 
QUOTE: Kunlun has no host town and no prior population; robots charge, and eat on no admitted line

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-21,66-326,440-471
LINES: 314
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 94 | Huts that close for winter | Kunlun cannot close (am. 34) | B3 F38 | A40 · B185 · C256 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: The food half does not carry; robots eat on no admitted line (am. 211)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-26,96,149-397
LINES: 276
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: | 107 | **Everything outside is still.** Anything hung or stood outdoors stays as it was set. Nothing has drifted against a wall; instead, things have sunk a little, level, into the snow. Tracks go under within years (Step 3 row 47, an UNVERIFIED inference). **The snow looks newer than the city:** a smooth, young surface over an old town. Whether the city's own structures make drift is a reserved Step 3 finding (Step 3 RF-7) | spec L103, L114; Step 3 rows 47, 223 | canon (stillness); inference (tracks) | A34, B179, C310 |
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: So only snow and ice are local.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-26,179-414
LINES: 262
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 137 | *The faith-and-pilgrimage sector (15%) and the altitude-legacy medical and facility maintenance sector (10%)* | **Not written as days:** the first's content waits (`DR-140`); the second is held from in-run use, a share only (am. row 195) | §22 L2264, L2314–2317 | held | A (unnumbered row after its 107) |
LLAST: | 209 | **After the run** | Datasheet Phase_4 corrections (rows 64–65, 67, 72–73; Q-8); the robot sheet's long-life-tier and ancestry source (row 52; Q-4); README L70–71's wording against rel. sheet L40 (row 55); §22 L2318 and L2283 (row 75); am. row 177 against 09 L50 (row 160; Q-7) | rows 52, 55, 64–65, 67, 72–73, 75, 160 | A165 · B245 |
QUOTE: Dress styles wait for the cultural synthesis; only that she is dressed is written

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md
LRANGE: 1-14,126-381
LINES: 270
L1: # Kunlun — ULM Step 4, Phase 5: relation and geometry
LMID: | 58 | **The founding wave** (once) | Launched from the launch neighbor along Hwy 37 (Register L64 via Phase 2 row 62) | Not written (by what means and with what, Phase 2 REQ-2) | canon (launch) | C 312 |
LLAST: - **The terminal differentiation check:** the measures dropped here: "only two 100%-robot cities", "two loneliest", "highest station", "hardest route ... by a wide margin", "one of the only facilities" (RF-8, RF-9). *(A 79.)*
QUOTE: What leaves the city as made things: chambers through the shared outpost, the engineering it did jointly, records and contact (rows 2, 21, 34, 82); what it imports (heat, charge, siligel, spares) (rows 79–85)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
LRANGE: 1-22,90,97,104,157-403,528,533
LINES: 274
L1: # Kunlun — ULM Step 4, Phase 6: meaning
LMID: | 77 | **(d) A robot run down outdoors at the hour of rest** | Nothing marks her absence until morning (Phase 4 row 146): an inference, held. **(e) A robot who dies here: reserved** (`DR-149`) | Phase 4 row 146; `DR-149` | A31 (d), B136 (c) |
LLAST: | 52 | Phase 8 hand-forward: the initialed log and "nothing thrown away" | row 138 | C280 | — |
QUOTE: The record as the city's made thing and its gaps (rows 33, 86)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 1-22,100,155,159,220-455
LINES: 261
L1: # Kunlun — ULM Step 4, Phase 7: order
LMID: | 69 | **Its forms here:** a robot made for a need she does not take to (Phase 4 row 114, provisional); a newcomer keeping the wrong hour (Phase 4 row 115); a trainee who does not come back (Phase 4 row 155). None is excluded; none is placed | Phase 4 rows 114–115, 155 | provisional; candidate | B226 |
LLAST: | 140 | After the run | Datasheet corrections (DD-2, DD-3, DD-5, DD-6, DD-13); `16` L2318's stale halves; the README L70–71 lag (SV-3); the roster sheet's L16 era and the `Megacorps` README's L1, L3, L5 (SV-15); the roster sheet's L97 against span lists (SV-24); `08` L1's pointer in the roster index (SV-19) | B288 · C311 |
QUOTE: What the city makes and sends: chambers through the shared outpost, the non-thematic export (row 12)