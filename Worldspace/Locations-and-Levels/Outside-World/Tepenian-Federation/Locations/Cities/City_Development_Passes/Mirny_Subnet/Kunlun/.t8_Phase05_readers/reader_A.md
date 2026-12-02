# T8 Round 1, reader A: Kunlun, ULM Step 4, Phase 5 (relation and geometry)

## 0 · Reading log

- (started 2026-12-01) Brief read in full. List file read with Read: 27 entries, matching the brief's count and spans.
- Read's display shows one phantom blank final line on whole files; true counts taken with `wc -l` and `sed -n '$='`.
- Entry 1 `Datasheets/Phase_5.md` FULL, 40 lines. First "# Kunlun — Datasheet · Phase 5"; middle (20) "| Arcanet subnet | Mirny |"; last (40) "who-knows-it analysis — this phase's".
- Entry 2 `No_National_Stereotypes_Quick_Reference.md` FULL, 109 lines. First "# Tier U Reference — No National"; middle (55) blank; last (109) "  and is derived after the DCI."
- Entry 3 `Founders_and_Renames_Quick_Reference.md` FULL, 129 lines. First "# Founders and Renames — Quick"; middle (65) "**Read this first if a file still"; last (129) "> *(`DEVELOPER_RULINGS_LOG.md` L1165)*".
- Entry 4 `Second_Interwar_Period_Quick_Reference.md` FULL, 57 lines. First "# Tier U Reference — The Second"; middle (29) "3. ⛔ **NOT the Tower's only effect**"; last (57) "   `DEVELOPER_RULINGS_LOG.md` L1994;".
- Sheet sources: the dispatch message forbids opening any file off the list, "not even a sheet's cited source"; the brief §3 allows opening them. The narrower dispatch instruction is followed: no cited source opened; checks marked NOT CHECKABLE.
- Entry 5 `00_RUNBOOK.md` 2662-2752, 91 lines, one Read. First "# Step 4 — Write the phases"; middle (46th, L2707) "> | | |"; last (L2752) "> to go check whether it was correctly refused".
- Entry 6 `03_The_Phase_Spine.md` 82-272 (191) + 615-750 (136) = 327 lines, two Reads. First "# 0. Why eleven, and why these"; middle (164th, L245) blank; last (L750) "---".
- Entry 7 `Robot_Physiology_and_Cultural_Practices.md` FULL, 507 lines, two consecutive Reads (1-260, 261-507). First "# Robot Physiology and Cultural Practices"; middle (254) "> actually be, worked from what a robot" (corrected on the read-only re-check: L253 is the file-name line); last (507) "> write that a robot left in the cold **can** die". Kunlun named at L379 (humans forbidden, safety), L408, L409 (a historical joint chamber-manufacturing outpost).
- Entry 8 `00b_General_Population_Discipline.md` FULL, 261 lines. First "> # ⚠ ULM COPY"; middle (131) blank; last (261) "baseline stated beside it."
- Entry 9 `00d_Shadow_Proportion_Discipline.md` FULL, 222 lines. First "> # ⚠ ULM COPY"; middle (111) "> **A district operates on its own sincere"; last (222) "*secretly awful*, the proportion is wrong".
- Entry 10 `00_RUNBOOK.md` 491-583, 93 lines, one Read. First "## ✅ AND THE DISTINCTION IS NOW SETTLED"; middle (47th, L537) "> ⭐ **`M-156` diagnosed the comparison"; last (L583) blank (checked with sed).
- Entry 11 universe `Worldspace/Locations/README.md` FULL, 31 lines. First "# Locations"; middle (16) blank; last (31) "- **Standing rule for any future location file:**". Kunlun named once, L20 (the subnet's city list).
- Entry 12 `Highways.md` 1-72 (72) + 154-182 (29) + 285-303 (19) + 354-397 (44) = 164 lines, four Reads. First "# Tepenian Highway Network"; middle (82nd, L163) "- **Added 2026-07-06 — Mountain Pass Airport:**" (carries forbidden names: EXEMPT); last (L397) "hitchhiking works on these particular routes...". Kunlun at L156, L162, L163, L170, L296.
- Entry 13 `Airports.md` 1-59, 59 lines, one Read. First "# Tepenia Airport Network"; middle (30) "\"highway-only\" is misleading.**" (carries another location's name: EXEMPT); last (59) blank (checked with sed). Kunlun at L18 (waypoint airfield row) and L51, L55 (no-air-access list).
- Entry 14 `Ports.md` 1-36 (36) + 478-490 (13) + 725-746 (22) + 806-881 (76) = 147 lines, four Reads. First "# Tepenian Maritime Ports"; middle (74th, L808) "1. ⭐ **Ask what the port COSTS"; last (L881) "- **SANAE IV distance to coast" (a real station's name: EXEMPT). Kunlun at L482 (landlocked, deep interior/plateau) and L740 (LANDLOCKED tier).
- Entry 15 `Geothermal_Heating.md` FULL, 217 lines. First "# Geothermal Heating — the six volcanic cities"; middle (109) "---"; last (217) "> **Related:** the national grid file" (carries a location-bearing file name: EXEMPT). ⚠ NOT EMPTY: L215 names Kunlun once, in an unapplied option (C) of the 2026-11-02 flag. The brief's "no line names the city" and the datasheet's "zero hits (198-line file)" both differ from the live file (217 lines).
- Entry 16 `City_Cross_Subnet_Relationships.md` 1-133, 133 lines, one Read. First "# Cross-Subnet City Relationships"; middle (67) "  cross-subnet contact never fully died even after"; last (133) "---". Kunlun at L47, L78, L97, L113-115 (its own Part 2 entry: robot-only pair, a faith tie, Hwy 37).
- Entry 17 `City_Relationship_Database.md` 1-60 (60) + 276-287 (12) = 72 lines, two Reads. First "# Tepenian City Relationship Database"; middle (36) "**Hitchhiking, established 2026-07-05:**" (carries location names: EXEMPT); last (L287) blank (sed). Kunlun at L26 (Hwy 37 row), L49 (subnet members), L276-284 (own entry; L280 "Status" is post-war: not an input).
- Entry 18 `City_National_Connections.md` 1-33 (33) + 266-267 (2) + 317-330 (14) = 49 lines, three Reads. First "# City-to-City National Connections (Post-Tower)"; middle (25) "**Method:** each city's own Full Extrapolation"; last (L330) "  engineering consultation from Tower-era planners". ⚠ The admitted span ends mid-sentence inside the city's own section (the sixth tie, L329-330); its end, and whether more ties follow L330, is NOT CHECKABLE.
- Entry 19 `00.1_Step_MINUS-1_Input_Contract.md` 1-21 (21) + 40-475 (436) + 497-576 (80) = 537 lines; span 2 read in three consecutive chunks (40-189, 190-332, 333-475) because one Read exceeded the tool's size limit. First "# Kunlun — ULM Step −1: the input contract"; middle (269th, L287) "| L27–L27 | DEMOTED | — | A DLC field"; last (L576) "- **Q-23 — Blank lines inside excluded sections". Generator rows: §4 L244 (G1) to L251 (G8). Q-1 (L554): the highway neighbor is not named in the pass.
- Entry 20 `00_Frame.md` 1-20 (20) + 84-556 (473) + 582-687 (106) = 599 lines; span 2 in three consecutive chunks (84-243, 244-403, 404-556). First "# Kunlun — ULM Step 0: the frame"; middle (300th, L363) blank (sed); last (L687) "  characterizes no place, and carries nothing about another location". Parent provisional assumptions AS-1 to AS-12 (L505-549); Q-12 (L684) allows the treaty's title.
- Entry 21 `01_Inherited.md` 1-20 (20) + 62-202 (141) + 240-406 (167) = 328 lines, three Reads. First "# Kunlun — ULM Step 1: the audit"; middle (164th, L242) "### Reserved findings (RF): found, not adopted here"; last (L406) "  (row 78), Q-8 (row 67), Q-9 (row 68)".
- Entry 22 `02_Spine.md` 1-23 (23) + 95-660 (566) = 589 lines; span 2 in four consecutive chunks (95-244, 245-384, 385-524, 525-660). First "# Kunlun — ULM Step 2: the spine"; middle (295th, L366) blank (sed); last (L660) blank (sed). Handed row L489 = spine row 72 (Phase 5); L494 = spine row 77 (Phase 10).
- Entry 23 `02.2_Step2_Amendment.md` 1-21 (21) + 262-414 (153) + 435-479 (45) = 219 lines, three Reads. First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (110th, L350) "| 176 | Workforce | 148,497 | 148,497 |"; last (L479) blank (sed). Handed rows L286 (am. 136, relay handover a Phase 5 relation), L471 (am. 235, Phase 5).
- Entry 24 `03_Research.md` 1-21 (21) + 66-471 (406) = 427 lines; span 2 in three consecutive chunks (66-205, 206-340, 341-471). First "# Kunlun — ULM Step 3: Research"; middle (214th, L258) blank (sed); last (L471) "B7 HF-1 to HF-5. (C)". Handed row L461 = research row 269 (Phase 5). Row 92: canon closes Hwy 37 through the deep polar night.
- Entry 25 `04_Phase_02_Composition_and_Arrival.md` 1-20 (20) + 142-333 (192) + 362 (1) + 393 (1) = 214 lines, four Reads. First "# Kunlun — ULM Step 4, Phase 2"; middle (107th, L228) "| 84 | **When as much as where (robots)**"; last (L393) "| REQ-7 | **Hwy 37's closure, its season and length**". Handed rows L239, L251, L312, L325, L362, L393 read.
- Entry 26 `04_Phase_03_Surface_and_Texture.md` 1-26 (26) + 87 (1) + 96 (1) + 149-397 (249) = 277 lines; span 4 in two consecutive chunks (149-273, 274-397). First "# Kunlun — ULM Step 4, Phase 3"; middle (139th, L259) "| 107 | **Everything outside is still.**"; last (L397) "| 181 | **After the run** | Reconcile against". Handed rows L87, L96, L362, L390 read.
- Entry 27 `04_Phase_04_Ordinary_Life.md` 1-26 (26) + 104 (1) + 179-414 (236) + 432 (1) = 264 lines; span 3 in two consecutive chunks (179-298, 299-414). First "# Kunlun — ULM Step 4, Phase 4"; middle (132nd, L283) "| 137 | *The faith-and-pilgrimage sector"; last (L432) "| Q-10 | **(R3 c)** Are Kunlun's ~1,856". Handed rows L104, L401, L408, L432 read.
- All 27 entries read. Every positional line was re-checked read-only with `sed -n` before the PROOF blocks were written by hand.
- Pass files counted with `wc -l`: 00.1 660, 00_Frame 770, 01 490, 02 762, 02.2 641, 03 665, P02 482, P03 545, P04 538.

**Process notes.** (a) The brief and the list agree on all 27 entries and their spans. (b) Several spans were too large for one Read and
were read in consecutive chunks inside the admitted range (logged above); no line outside a span was opened. (c) No `grep`, `awk` or
other command was run on any file; `wc -l` and `sed -n` only, on listed files, inside admitted ranges. (d) The graph hook fired on
every Read and was disregarded on `DR-145` item 2. (e) **Naming:** this file names no other location. The brief's Phase 5 carve-out
(§3) permits naming a counterparty from Kunlun's own lines; the pass has kept every neighbor unnamed while contract Q-1 is open, so every
counterparty here is written by its role (Q-1). The airport (Mountain Pass Airport), the subnet (the Mirny subnet) and highway numbers
are named. The national tower and the station at the geographic pole are written by role.

---

## Canon opened

### The list, entry by entry

| Entry | File (span) | Opened |
|--:|---|---|
| 1 | `Datasheets/Phase_5.md` (FULL) | ✅ OPENED, first; citation-only; differences below (DD) |
| 2 | `No_National_Stereotypes_Quick_Reference.md` (FULL) | ✅ OPENED; validated below |
| 3 | `Founders_and_Renames_Quick_Reference.md` (FULL) | ✅ OPENED; validated below |
| 4 | `Second_Interwar_Period_Quick_Reference.md` (FULL) | ✅ OPENED; validated below |
| 5 | `00_RUNBOOK.md` 2662-2752 | ✅ OPENED |
| 6 | `03_The_Phase_Spine.md` 82-272, 615-750 | ✅ OPENED (Phase 5 and its MUST OPEN block at L620-647) |
| 7 | `Robot_Physiology_and_Cultural_Practices.md` (FULL) | ✅ OPENED |
| 8 | `00b_General_Population_Discipline.md` (FULL) | ✅ OPENED |
| 9 | `00d_Shadow_Proportion_Discipline.md` (FULL) | ✅ OPENED |
| 10 | `00_RUNBOOK.md` 491-583 | ✅ OPENED |
| 11 | universe `Worldspace/Locations/README.md` (FULL) | ✅ OPENED |
| 12 | `Highways.md` 1-72, 154-182, 285-303, 354-397 | ✅ OPENED |
| 13 | `Airports.md` 1-59 | ✅ OPENED |
| 14 | `Ports.md` 1-36, 478-490, 725-746, 806-881 | ✅ OPENED |
| 15 | `Geothermal_Heating.md` (FULL) | ✅ OPENED |
| 16 | `City_Cross_Subnet_Relationships.md` 1-133 | ✅ OPENED |
| 17 | `City_Relationship_Database.md` 1-60, 276-287 | ✅ OPENED |
| 18 | `City_National_Connections.md` 1-33, 266-267, 317-330 | ✅ OPENED (span ends mid-sentence, REQ-1) |
| 19-27 | the pass's own files, at their admitted spans | ✅ OPENED, each logged above |

### The phase's MUST OPEN rows (entry 6 L623-634)

| Row | Result |
|---|---|
| **U** Location canon (entry 11) | **OPENED.** One line names the city (L20): it is a city of the Mirny subnet. Nothing else; the folder's other three files were not on this list (the orchestrator's enumeration: they do not name the city). Opened-and-empty for relations beyond subnet membership. |
| **P** `Highways.md` (entry 12) | **OPENED; the richest source.** Route order (L156), the two direct directions on Hwy 37, the dual-junction with Hwy 22 between the city and its northeast neighbor (L156, L296), the waypoint airfield (L163), hitchhiking as a single-point proposition (L167-175), **"seasonal closure through the deep polar night"** (L174), the maintenance authority (L11-45). |
| **P** `Airports.md` (entry 13) | **OPENED.** The city hosts no airport and stands on the no-air-access list, "Access is via the highway network only" (L50-57); the waypoint airfield is "reasonably accessible" to it and carried the joint chamber outpost (L18). The two readings are in tension (Q-4). |
| **P** `Ports.md` (entry 14) | **OPENED.** LANDLOCKED, deep interior / plateau (L482, L740). No port question; the negative is named. |
| **P** `Geothermal_Heating.md` (entry 15) | **OPENED. NOT empty, against the brief and the datasheet.** L215 names the city once, inside option (C) of the 2026-11-02 flag (deep-drilled plateau geothermal, not applied; the file recommends A). And L38, L91-99 state, of every non-geothermal city, that its heat "is a national service, delivered, and interruptible" (DD-1; RF-6; Q-3). |
| **P** `City_Cross_Subnet_Relationships.md` (entry 16) | **OPENED.** The city appears at L47, L78, L97 (Hwy 37 geometry, the waypoint airfield, a direct link across a subnet boundary) and in its own Part 2 entry, L113-115 (a robot-only pair, a faith tie, linked by Hwy 37). |
| **P** `City_Relationship_Database.md` (entry 17) | **OPENED.** Its own entry, L276-284; the Hwy 37 row (L26); subnet membership (L49); the subnets as network regions named after their hubs (L42), organized geographically (L284). L280's `Status:` is post-war and not an input. |
| **P** `City_National_Connections.md` (entry 18) | **OPENED.** Its own section, L317-330: six ties, the sixth cut off by the span's end (REQ-1). The file's own note (L12-16) applied: no tie is taken on a real station, operator, namesake or the vignettes. |

**Refused:** none. **n/a:** none.

**Generators used:** G5 (network position; contract §4 L248) as the primary generator of this phase, now with its MUST OPEN files under it;
G3 (function; L246) for what the parent needs; G4 (founding; L247) for the launch along Hwy 37; G2 (physical; L245) for the dark-season
closure and the landlocked site; G8 (L251): none new, carried from Phase 2 (the founding stock reached the city by the launching neighbor).
G7: not drawn on (Step 3 rows are cited as comparables only). G1 deferred (`DR-8`). G6 absent ("none is sited here").

### Datasheet differences (entry 1 against the live sources)

| # | Datasheet line | Live source | Result |
|--:|---|---|---|
| 1 | L22: `Geothermal_Heating.md` "zero hits for Kunlun by name (198-line file)" | entry 15: 217 lines; L215 names the city | **DIFFERS.** The live source governs. The brief's "no line names the city" differs in the same way |
| 2 | L16: port status LANDLOCKED | Ports L482, L740 | MATCHES |
| 3 | L18-19, L21: region, altitude, subnet-assignment mechanism | CRD L278-279, L284 | MATCHES ("highest station" is a ranking, held for the terminal check) |
| 4 | L28-29: universe README, one file names the city, at L20 | entry 11 L20 | MATCHES; the folder count is NOT CHECKABLE (enumeration not on this list) |
| 5 | L33: the national connections file lists "several outward relations" | NC L317-330 | MATCHES in shape: six visible, the sixth truncated |
| 6 | L34: the cross-subnet file holds "an explicitly comparative pairing", routed to the terminal check | CSR L113-115 | **DIFFERS in reading.** Run through the one-sentence test, on the refusal too (entry 10 L512-539), the pairing is a relation (a shared trait, a faith tie, a road link); only its "only two" measure is comparative and is dropped. The tie stays |
| 7 | L35-36: two rows in a per-city industry file | not on this list | NOT CHECKABLE |
| 8 | L9: MUST OPEN coverage "6 of 6" addresses | entry 6 L623-634: six address bullets (three files under one folder bullet) | MATCHES |

### Sheet validation (the shared quick-reference sheets, as they stand today)

*The brief (§3) asks each check to open the cited source at its cited lines. The dispatch message forbids opening any file not on the list,
"not even a sheet's cited source". The narrower instruction was followed: no cited source was opened, and each check is NOT CHECKABLE for
that reason unless noted.*

| # | Sheet and line used here | Cited source and line | Result |
|--:|---|---|---|
| 1 | NNS sheet L8-13 (the station-builder is a GPS coordinate only; founders only from the Register, `DR-19`) | `No_National_Stereotypes.md` (Timeline repo), no line given | NOT CHECKABLE (dispatch: no off-list file opened; no line given) |
| 2 | NNS sheet L70-72 (checklist item 1: a bare infrastructure fact, `DR-24`; a namesake a naming fact, `DR-28`) | same file, L160 | NOT CHECKABLE (dispatch) |
| 3 | NNS sheet L104-107 (`DR-140` item 2: faith and holidays wait for the stage after the cultural synthesis) | `DEVELOPER_RULINGS_LOG.md` L2034 | NOT CHECKABLE (dispatch; a rulings row) |
| 4 | Founders sheet L19-21 (Register rule 2: geography and access, never the station) | `Founding_Register.md` L1-L30 | NOT CHECKABLE (dispatch) |
| 5 | Founders sheet L45-48 (§B: founders only from the Register; a spec's founding-population line naming the operator is not evidence) | project `CLAUDE.md` L109-129 | **Text MATCHES** the project `CLAUDE.md` as loaded into this session's context (not opened by Read); the line numbers are NOT CHECKABLE |
| 6 | SI sheet L24-31 (the consolidating mechanism; four qualifications) | Timeline era README, no line given | NOT CHECKABLE (dispatch) |
| 7 | SI sheet L38-42 (the orbital exit at ~2688 is national context, never a differentiator) | same README | NOT CHECKABLE (dispatch) |
| 8 | SI sheet L53-57 (a pass captures a place at its height; overall average) | rulings L1994, L2003 | NOT CHECKABLE (dispatch; multi-city rulings rows) |

### The handoff sweep (every row the orchestrator found, answered)

| File | Line | Row | How this phase takes it up |
|---|---|---|---|
| 00.1 contract | L535 | REQ-6: the infrastructure and relationship files, holding back Phase 5 | **Taken up.** All are on this list and opened (MUST OPEN table). The route order it feared would change "which neighbor each relation finding names" is now read: two direct neighbors, one each way (rows 3, 7, 8) |
| 00.1 contract | L540 | REQ-11: the meaning of "Access type: ON" | **In part.** Still no listed line defines ON. The subnet is a network region named after its hub (CRD L42), organized by geography (L284), and the city's tie to it runs through relay hardware at the hub (NC L324, Strong). ON is likely network status; not adopted (Q-5) |
| 00.1 contract | L541 | REQ-12: network volume | **In part.** No volume on any listed line. Written instead: two road directions, one stopping place, a closure in the deep polar night, no host airport, no port (rows 3, 4, 40, 42). Volume stays open (REQ-3) |
| 02 spine | L489 | Row 72: direction (up and along, never down); the line along Hwy 37; the outpost; the parent-need divergence; human contact only outside | **Taken up, with one narrowing:** "never down" holds for Hwy 37 itself, but a road reaches the subnet's coast by transfer (row 19). The divergence is re-read on §22 (row 17). Human contact outside the city (rows 24, 28, 34) |
| 02 spine | L494 | Row 77: G1 stays deferred to Phase 10 | **Not addressed to this phase by number.** Taken up as compliance only: no symbol opened, cited or written |
| 02.2 am. | L286 | Row 136: a relay handover to another node is a Phase 5 relation, no node named | **In part.** No orbital-side node exists on admitted lines (spec L258, via Step 3 row 236). For the onward ground link, the hub's relay hardware (NC L324) and the national inter-subnet relay (CRD L57) are written as a candidate only (row 14) |
| 02.2 am. | L471 | Row 235: one gate; the outpost's form; the relay's onward link; users away; an independent record of the same sky; human contact outside; the account given outside | **Taken up, narrowed:** "one gate" becomes two road directions (row 3); the outpost (rows 6-8); the onward link (row 14); users away (row 15); no independent record **of the sky** is admitted, but an independent climate record elsewhere is (row 12); human contact (rows 24, 28, 34); the outside account (row 16) |
| 03 Step 3 | L461 | Row 269: up to polar orbits by pass; outages at the far end; onward carriers; a seasonal road; discards out; copies elsewhere; the journey | **In part.** Upward contact by pass, comparable (row 15); the seasonal road now canon in its season (row 4); discards out by the road (row 41); copies of the archive kept elsewhere: no admitted line for this city, none sited (row 45). Carriers stay candidates (row 14) |
| P02 | L239 | Row 88: Borrowed Form not run | **Answered as Phase 3 answered it (P03 L96):** this phase meets predicted gap (a), the human half of every pairing practice. None is sited here; nothing is borrowed (row 34) |
| P02 | L251 | Row 93: human workers passing through, to Phase 5 | **Taken up:** none may rest or be present; and because Hwy 37 runs **through** the city as written, the road is cut for humans at its edge (row 28; Q-2) |
| P02 | L312 | Row 116: what a visitor sees and hears | **Taken up** (rows 26, 29) |
| P02 | L325 | Row 118: who the visitor is; the gate; arrivals by season; the founding launch; the Sinian Federation's route; a traveler held by the closure; the burial ground; the treaty channel | **Taken up:** rows 24-34. The Sinian Federation's founding share still has no written route (row 5) |
| P02 | L362 | Q-22: a mixed party parting before the city | **In part.** Candidate place: Mountain Pass Airport on the southwest approach, the corridor's only stopping place; on the northeast approach the dual-junction is "a bare crossing with nothing at it" (Highways L171). Not adopted; game design stays the developer's (row 34; REQ-5) |
| P02 | L393 | REQ-7: Hwy 37's closure, season and length | **In part.** The highway file gives the season: "seasonal closure through the deep polar night" (L174), canon. The length is not given (REQ-3) |
| P03 | L87 | Row 6: contract REQ-12 | As L541 above |
| P03 | L96 | Row 15: Borrowed Form answered | As L239 above |
| P03 | L362 | T4 SHED: the geomagnetic figures and the orbital geometry go to Phase 5 | **In part.** Orbital geometry as direction only: up, by pass (row 15). Geomagnetic degrees refused (Step 3 rows 87, 145: the pole wanders; no degrees in the city's description) |
| P03 | L390 | Row 174: first impressions for the robot visitor | **Taken up** (rows 26, 29); "arrival through the one neighbor" narrowed to two directions (row 3) |
| P04 | L104 | Row 21: the mixed party parting, to Phase 5 | As L362 above |
| P04 | L401 | The Neighbor position: the highway neighbor is Phase 5's | **Taken up** (rows 3, 7, 8; T3 coverage) |
| P04 | L408 | Row 203: visits only in the light months; the road closed in the dark; a part that waits; help on a closed road; care training far away; the seasonal haul; the mixed party | **Taken up:** rows 4, 26, 31, 32, 34, 43, 47 |
| P04 | L432 | Q-10: are robot-care trainees the city's own, and do they come home? | **In part.** No listed line says so either way; written as an open two-way crossing (row 31); left open |

---

## 1 · The core move: every relation as a mechanism (both directions)

*Phase spine L655-657: "what does each side refuse to develop, and who supplies it instead?" A relation is written as a feedback loop, never
a rivalry. "The place's own lines" are its own files and entries plus lines about shared things it is named in (brief §4 item 9).*

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 1 | **What the city does not develop, and who supplies it.** On its own lines the city develops no host airport (Airports L50-57), no port (Ports L482), no stopping place on its own road (Highways L169-171: the cities on the route are not roadside nodes), no heat of its own in the dark (spine row 7; Step 3 rows 1-2), no chamber-making alone (the outpost was joint, L203), no robot-care school (Phase 4 row 109), and no route into the national network except through its subnet's hub (NC L324). **Supplied instead by:** the waypoint airfield on Hwy 37; others' harbors, unnamed; the nation's road and grid; the launching neighbor, as co-founder of the outpost; a national institute far away; the hub's relay hardware. **What it supplies outward:** a watch upward (the national orbital infrastructure, NC L325-326; near-Earth space, §22 via am. row 132), a relay to orbit (spec L173), records (the cores, the archive), engineering at the shared outpost (L203), and one end of a faith tie (NC L318-320). **(1)** Everything it takes runs along the ground or along a wire. **(2)** Everything it gives goes up, or out along that same ground. **(3)** So its relations are a loop: the ground feeds a city whose product is mostly upward and on paper, and the ground can only be paid back in records, contact and chambers | rows 2-45 below | canon; Proposed |
| 2 | **Both directions, kept separate.** What the city's own lines say it is to others (a working partner, a faith pole, a node on the subnet's network, an observation post for a national structure, an uncompared climate record, a source of chambers) is one finding. **What others think of it cannot be read in-run:** every counterparty's own entry is another location's line (one-location law). The national connections file writes each tie in full at both ends (NC L27-29), so the other ends exist; they are not read. **One tie is visibly one-sided from this side alone:** the climate-record tie is "worth a first-time cross-reference" (NC L327-328), so neither side has acted on it (row 12) | NC L27-29, L327-328 | canon (the ties); result (the unread side) |

---

## 2 · 5a — Peers: the counterparties Kunlun's own lines name

*Optional for an isolated location (entry 6 L670), but the city's own lines name six counterparties, two of them on its road, so it is
written. Each counterparty is given by role (Q-1). Faith content waits (`DR-140` item 2): a faith tie is written as existing, with route,
direction and strength only.*

### 2.1 The geometry on the road

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 3 | **Two road directions, not one gate.** Hwy 37 runs northeast to southwest: the three-way junction at its northeast end, then the neighbor in the northeast direction, then the dual-junction with Hwy 22, **then Kunlun**, then Mountain Pass Airport, then the launching neighbor, then the route's southwestern terminus, a three-highway junction (Highways L156, L61). The city's own database entry names both: one neighbor "one direction, Hwy 37", the other "other direction, Hwy 37, via the Mountain Pass Airport waypoint" (CRD L283). **So the pass's "one way in, through the one neighbor" (spine row 32; Phase 2 row 75; Phase 3 row 71; Phase 4 row 142) narrows:** it holds for the approach spec L258 describes, and it holds for the southwest; from the northeast, a traveler reaches the city through the Hwy 22 dual-junction without passing the launching neighbor (Q-11) | Highways L61, L156, L162, L296; CRD L283 | canon |
| 4 | **The road closes in the deep dark; one stopping place; nobody lives along it.** Hwy 37's interior has exactly one stopping place, Mountain Pass Airport; the cities on the route are not roadside nodes, and the dual-junction "is a bare crossing with nothing at it". The corridor has "no resident population along its length, an elevation profile that never returns below ~3,200 m after its first quarter, and seasonal closure through the deep polar night" (Highways L167-175). **Step 3 row 92's reading is now canon at its season;** its length stays unwritten (REQ-3). The file's "hardest route ... by a wide margin" is a ranking; the measure is dropped and the facts kept (RF-8) | Highways L167-175 | canon |
| 5 | **The road reaches a sea coast, but not the city's own subnet's coast directly.** Hwy 37 "connects the ... ocean coast (via the [northeast] Junction) to the inland stations" (Highways L166, its own section). The coast it reaches is the one beyond its northeast terminus, in another subnet's ground (CSR L45-52). Spec L24 keeps the subnet's own nearest coastal city ~1,200 km+ off and unreached by Hwy 37 (contract L284). **The Sinian Federation's founding share, on the Register "the coast the city faces" (Step 1 row 16), still has no written route in** (Phase 2 row 75): the highway file names no coast as that one (REQ-4) | Highways L166; CSR L45-52; contract L284 | canon; open |
| 6 | **The waypoint airfield between the city and its launching neighbor.** Mountain Pass Airport "a waypoint between [the city] and [the launching neighbor], not a city of its own", "a shared regional airfield for the whole Hwy 37 interior corridor", reasonably accessible to the city, to the northeast neighbor, to the national relay station at the geographic pole "via the nearby Hwy 22 dual-junction", and to the southwest terminus "to an extent" (Highways L163; Airports L18). **What it is to the city:** the corridor's one warm stopping place, its one airstrip, and the site of the work the city did jointly. It sits on the city's southwest side | Highways L163; Airports L18 | canon |

### 2.2 The tie table

| # | Counterparty (by role) | Line | What flows, and which way | Standing (as the line gives it) | One-sentence test |
|--:|---|---|---|---|---|
| 7 | **The launching neighbor** (southwest on Hwy 37, past the airfield; of the Mirny subnet, CRD L49) | Register L64 via Step 1 rows 15-16; spec L203; Airports L18; Highways L163; NC L321-323 | **To the city:** the founding launch, and with it the founding stock of Künnarantaiga and Mongolia (Phase 2 row 77). **Both ways:** scientists and engineers who jointly established and staffed the chamber outpost at the airfield; equipment and reagent requests; cold-adaptation modeling. **Out of both:** chambers, shipped across the region | Strong, Scientific/Social (NC); developer-confirmed for the outpost (L203) | **Survives:** "Kunlun was launched along Hwy 37 and co-staffed an outpost with a partner" is a claim about Kunlun. NC's "Tepenia's two loneliest extreme-isolation outposts" is a ranking: the measure is dropped, the tie kept |
| 8 | **The neighbor in the northeast direction** (on Hwy 37, past the Hwy 22 dual-junction; in another subnet, CSR L97) | CSR L113-115; NC L318-320; physiology L379, L408 | **Both ways along Hwy 37:** a faith tie, Strong, with devotees "making the journey between both over a long devotional life". **Not flowing:** humans, into either (both forbid human presence, physiology L379, L408). Faith content, rites and the city's standing in the faith wait (`DR-140` item 2; RF-16 of the contract) | Strong, Religious/Infrastructure (NC) | **Survives** with its measure dropped: "Kunlun is a robot-only city joined by Hwy 37 to the other end of a faith tie." CSR's "only two 100%-robot cities" is the measure; shared is not comparative (entry 10 L533) |
| 9 | **The subnet's hub** (by role; the Mirny subnet is named after it, CRD L42) | NC L324; CRD L42, L49, L284 | **Both ways, by wire:** the city's network traffic, "connected through [the hub's] own Relay Hardware Vaults". No road links them directly (row 5) | Strong, Infrastructure | **Survives:** "Kunlun reaches its subnet's network through relay hardware at the hub" |
| 10 | **The national inter-subnet relay station at the geographic pole** (by role) | NC L325-326; CRD L57 | **Up and over:** the city's observatory "positioned to have tracked [the national tower's] own orbital infrastructure directly"; nationally, all inter-subnet traffic routed through that station (CRD L57) | Medium, Scientific | **Survives** with "one of the only facilities" dropped as a measure |
| 11 | **The national tower's grid** (by role) | spec L205 via contract L403; Airports L18; Highways L163; Geothermal L90-99 | **To the outpost:** "residual overflow" from the continent-wide regulated grid, so the outpost stood last in line (Step 1 RF-8). **To the city:** on the geothermal file's national statement, heat as a national delivered service (row 37; PROVISIONAL; Q-3) | canon for the outpost (pre-war clause); flagged for the city | **Survives** (the grid named by role) |
| 12 | **A coastal city of the subnet with a lake-sediment record** (by role) | NC L327-328 | **Nothing yet:** two independently developed long-term climate records (the city's ice cores; the other's lake sediment) "worth a first-time cross-reference". The tie is a potential flow neither side has taken up. The word "traditions" is read as the city's own record, begun with the city (Step 1 row 29), never a tradition from the station | Medium, Scientific | **Survives:** "Kunlun's ice-core record has never been cross-referenced with a second record" |
| 13 | **An island city of another subnet** (by role) | NC L329-330 | **Not readable:** the span ends mid-sentence at "the same reliability discipline Kunlun's own engineering". Its direction and content are NOT CHECKABLE (REQ-1) | Medium, Technical | Not run (truncated) |
| 14 | **The relay's onward ground link** (candidate) | NC L324; CRD L57; am. row 136; Step 3 rows 33, 105 | **Candidate only:** the city's orbital contact needs an onward line on the ground; the only admitted network tie is the hub's relay hardware, and nationally all inter-subnet traffic ran through the pole station. So the relay's ground side most likely runs through the hub. **Not adopted;** no admitted line joins the relay (spec L173) to the network tie (Q-6) | candidate | Survives (no other place named) |
| 15 | **The relay's far end: orbital structures and their users** | spec L173, L258 via contract L377, L443; Step 3 rows 16, 34 | **Up, in passes set by orbit** (comparable, Step 3 row 16); no city node takes a handover on the orbital side (Step 3 row 236). The users are wholly away; a lapse is noticed at their end (spine row 17, narrowed by Step 3 row 235). **Human space workers cannot rest at the city** (brief §4 item 2) | canon (capability); comparable (passes) | Survives |
| 16 | **The account of the city given outside it** | NC, CSR, CRD as read | Every outward tie above is written in national files the city's people do not author; the city appears in them as a faith pole, a working partner, a network endpoint, a watch-post and an uncompared record. **None calls it a supplier of anything material** | canon (as text) | Survives |

**Through-traffic (reserved).** By Kunlun's own route line (L156), anything moving along Hwy 37 between the airfield and the Hwy 22
dual-junction passes the city. Whether anything does move that way is written only in another location's lines, so it is not carried (RF-1).

---

## 3 · 5b — The three-way set: **a null, with its reason**

**5b is recorded as a null** (an unnumbered result, so the row series is unbroken). A pass derives the place at its height, as an overall
average where there are several peaks (`DR-136` item 6; brief §4 item 10); the own-eras form (founding, crisis, now) runs after the pass,
with the histories and the terminal check, and the sibling form is withdrawn from every ULM pass (entry 6 L693-725; `DR-137` item 10;
`DR-142` item 2). Nothing is written toward it here.

---

## 4 · 5c — The parent (primary): what the subnet and the nation require, what they supply, and where those disagree

*The parent is unwritten on admitted lines; the frame's provisional assumptions apply, each tagged (frame AS-1 to AS-12, L505-549). A
finding resting on one carries its tag. Law waits for the DCI.*

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 17 | **What the nation requires.** §22 books half of astronomy and half of ice-core science as work the country needs, 38,883 workers, 26.2% (am. rows 132, 178), on a parent need it argues (watching near-Earth space for a large orbital population; focus TENTATIVE). The city's own outward ties carry the same need from the other side: its observatory watched the national tower's orbital infrastructure (NC L325-326; row 10). The relay and the archive are admitted national needs (contract L246) and booked on no admitted line (am. rows 147, 184). **Who orders the booked half, and who could withdraw it, is on no admitted line** | am. rows 132, 147, 178, 184; NC L325-326 | Proposed; canon |
| 18 | **What the nation supplies.** (a) **The road**, administered as a national system, "mostly, generally centralized", with distributed and localized elements (Highways L13-24). (b) **Heat**, if the geothermal file's national statement holds for the city (row 37; PROVISIONAL). (c) **The outpost's power**, the grid's residual overflow (L205). (d) **Robot-care training**, at a national institute about 5,000 km away, on seasonal transport windows (Phase 4 rows 109, 144). (e) The national language (brief §4 item 6) and, by assumption, currency and calendar (frame AS-2). (f) Siligel by shipment (frame AS-4, provisional). (g) The inter-subnet network, through the pole station (CRD L57) | Highways L13-24; spec L205; Phase 4 rows 109, 144; frame AS-2, AS-4 | canon; provisional where tagged |
| 19 | **What the subnet supplies: a network, not a road.** The subnets are "named after [their] hub city" (CRD L42) and "organized geographically, not nationally" (CRD L284). The city's tie to its subnet is Strong and infrastructural, through relay hardware at the hub (NC L324). **So spine row 29's "membership without the subnet's road" (and RF-9 of Step 1) narrows: the membership is carried by wire, by design.** And a road does reach the subnet's coast, by transfer: Hwy 37's southwest end is a tri-junction with the coastal highway's endpoint (Highways L61), which runs the subnet's coast (CRD L28, the highway's own row); and the Hwy 22 dual-junction joins the cross-continent highway, which runs on to a tri-junction on the subnet's coast (CRD L25; Highways L296). **Not directly by Hwy 37; by transfer, yes** (Q-8). What the subnet requires of the city: no admitted line (frame AS-7: network position only) | CRD L25, L28, L42, L284; Highways L61, L296; NC L324; frame AS-7 | canon; frame AS-7 (provisional) |
| 20 | **Where the parent's two halves disagree (1): the work it needs and the work it books.** The nation needs the relay and the archive (contract L246) and books neither; it books half the observing and half the ice-core science. The city ranks astronomy first (spine row 13). So **the parent pays for half of the city's first work and for none of the two needs it names first** (CF-4 as narrowed, am. row 147). Third order: the relay and the archive are kept by disposition alone, and nothing written would carry them if that failed (Step 3 row 29) | contract L246; am. rows 147, 184; Step 3 row 29 | Proposed |
| 21 | **Where they disagree (2): a road the parent runs but cannot operate in the moment.** The highway authority is central, but "distance attenuates it": on Hwy 37, with no resident population along its length, "the localized tier is what actually operates day to day ... **A go/no-go decision in a whiteout is made by whoever is there.**" (Highways L26-30; the earlier "no authority" reading revised to "authority exists, at a distance that makes it inoperative in the moment", L40). **(1)** The parent supplies the road; **(2)** at the city's stretch it cannot make a timely call; **(3)** so the call on the city's own road falls to whoever is there, and the city, the only population on that stretch besides the travelers, is the likeliest "whoever". Who that is, and by what right, is law (Phase 7; DCI) (RF-7). The whiteout clause is the file's general case; at the city no whiteout comes under a clear sky (spec L114) | Highways L18-45 | canon; Phase 7 (who) |
| 22 | **Where they disagree (3): the parent's network meets the city at the hub; its road meets it at both ends of Hwy 37.** The subnet (a network) and the nation's road give the city two different geographies of belonging: by wire it belongs to the Mirny subnet's hub; by road its nearest neighbors lie one in its own subnet and one in another (CSR L97; CRD L49). Its working ties run along the road and up to orbit (spine row 28); its membership runs along the wire | CSR L97; CRD L49; NC L324 | canon; Proposed |
| 23 | **What the city believes about its parent, and whether it is accurate.** **No admitted line states any belief the city holds about its subnet or the nation: that is a finding, not a blank.** One reading the structure invites, held as a candidate: a city that does its work "by disposition, not by order" (spine CF-4) may take its first work to be its own and unasked. **On §22 that belief would be half inaccurate:** half of the observing is booked as national need (am. row 182). And the half that is truly unbooked (the relay, the archive) is exactly what the nation's admitted needs name (row 20). Not adopted (Q-7) | spine CF-4; am. rows 132, 182 | candidate |

---

## 5 · 5d — The edge and the crossing (mandatory)

### 5.1 What "outsider" means here

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 24 | **For a human, the edge is absolute and physical.** Any human is an outsider who cannot cross at all: altitude and cold together would kill her; presence is forbidden as a safety measure, "the way people keep each other out of a minefield, not the way a closed club keeps people out" (physiology L379); the early deaths stand behind the ban (am. row 194). **There is no route back by physics** (Step 1 row 57). | physiology L379, L408; am. row 194 | canon |
| 25 | **For a robot, "outsider" is a matter of clock and warmth, not of origin.** The city has no prior population (Phase 2 row 70); every resident arrived or was made (Phase 2 row 74); no origin row is a majority (Phase 2 row 49). So a robot outsider is **one not yet on the city's clock and not yet counted against its warmth** (Phase 2 row 68; Phase 4 row 83). Origin marks no one as outside (`DR-12`; Phase 2 row 54) | Phase 2 rows 49, 54, 68, 70, 74; Phase 4 row 83 | Proposed |

### 5.2 The arrival types, enumerated (Phase 2's populations, Phase 3's first impressions, Phase 4's days)

| # | Arrival type | Route and season | What she meets first | Standing |
|--:|---|---|---|---|
| 26 | **The newcomer drawn by the function** (Phase 2 row 64) | Hwy 37, from either direction (row 3); in the light months, since the road closes in the deep dark (Highways L174) | A town on a rise too slight to see, a skyline of instruments, robots in coats with no breath clouds (Phase 3 rows 104-108); upkeep before observing (Phase 3 row 109); a clock that is not the sky's (Phase 2 row 68) | canon (season); Proposed |
| 27 | **The partner from the launching neighbor** | Along Hwy 37 from the southwest, through the airfield | **Most likely the outpost, not the city:** the joint work was done at the airfield (L203), which is where both cities' staff met. Whether partners come on into the city is not written | canon (outpost); open |
| 28 | **The human traveler on Hwy 37** | Either direction | **The city's edge itself.** Hwy 37 runs **through** the city as written ("→ Kunlun →", L156; "cities on the route", L170), and no human may be present there. **(1)** A human cannot pass along Hwy 37 between the airfield and the Hwy 22 dual-junction. **(2)** So the city cuts the national road in two for every human body. **(3)** A human crossing the corridor must leave Hwy 37 short of the city, on either side; on the northeast side the only junction is a bare crossing. Whether a bypass exists is not written (Q-2) | canon (route; ban); inference (the cut) |
| 29 | **The robot visitor who passes through** | Hwy 37, light months | Phase 3's first impressions, unchanged (row 26). **Stopped-while-passing** (Phase 2 row 72, empty) becomes possible in kind on the highway file: the city is a stop on a through route; the only roadside node is the airfield, where hitchhikers "wait ... and take what stops there" (L172). Volume unwritten (REQ-3) | canon (route); open (volume) |
| 30 | **The devotee on the faith tie** | Hwy 37, both directions, "over a long devotional life" (NC L319-320) | **Written only that she exists, by route, direction and strength;** what she comes for, any rite and the city's standing wait (`DR-140` item 2). §22's faith-and-pilgrimage sector (15% of the distinctive tier) is kept in the free tier as chosen time (Phase 4 row 121). Robots only, both ends forbidding humans | canon (existence) |
| 31 | **The returning robot-care trainee** | From the national institute about 5,000 km away, on the seasonal windows (Phase 4 rows 109, 144, 155) | Home, if she returns: **whether trainees return is not written** (Phase 4 Q-10). A vacancy that opens in the dark waits for the road (Phase 4 row 151) | canon (national); open |
| 32 | **The hauler and the haul** | The open season, along the one road from either end; bulk in, discards out (Step 3 rows 3, 47, 54, 240; Phase 4 row 96) | The loud season (Phase 3 row 79). **Who drives the haul, residents or others, is not written** | comparable; provisional |
| 33 | **The robot made here** | No route: she crosses no edge inward | The warm room first; the road only if she leaves (Phase 3 row 113). PROVISIONAL on frame AS-5 | provisional |
| 34 | **The human dead, the early humans** | None at the height: a past arrival, buried at what became the city (am. rows 187, 193) | **The one human presence inside the edge is a burial ground no living human may visit** (Phase 2 row 91). Form reserved (`DR-149`). A mixed party parts before the city; **candidate:** on the southwest at the airfield, the corridor's only warm stopping place; on the northeast nothing stands at the junction. Whether the airfield is survivable for a human is not written (REQ-5); not adopted (Phase 2 Q-22) | canon (place); candidate |

### 5.3 What converts a visitor into a member: a mechanism, not a ceremony

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 35 | **The road's closure converts.** Hwy 37 closes through the deep polar night (Highways L174). **(1)** Whoever is inside when it closes is inside until it opens: the population that meets the polar night is the one present when the road closed, plus any robot made here (Phase 2 row 67; Phase 3 row 139; Phase 4 row 143). **(2)** From that day her rest, her charge and her siligel are drawn from the same warmth and the same store as everyone's, and the store's level is the gauge they all read (Phase 3 row 142; Phase 4 row 100). **(3)** So **a visitor becomes a member when the road shuts behind her**: no one announces it, no one may notice it, and the economy that does it is warmth, the one thing the city must account for (spine row 7). A visitor who leaves before the closure stays a visitor, however long she stayed. **A second, quieter mechanism under it:** she is in when she rests at the hour the agreement sets, in the city's warm charging places (Phase 2 row 68; Phase 4 row 83). PROVISIONAL on the closure's length and on the store reading (REQ-3; Q-3; Q-9) | Highways L174; Phase 2 rows 67-68; Phase 3 rows 139, 142; Phase 4 rows 83, 100, 143 | canon (closure); Proposed; provisional |
| 36 | **For a human, no mechanism converts.** The gate keeps no exception on any admitted line; its legal form waits for the DCI (am. row 237). The treaty's open human channel ends at the city's edge by physics, not law (Phase 2 row 104) | Step 1 row 57; Phase 2 row 104 | canon |

---

## 6 · 5e — Dependency (primary): what the city needs from elsewhere, and who knows it

*"A dependency nobody has named is a shadow; a dependency everyone has named is politics" (entry 6 L736-737).*

| # | Needed from elsewhere | Who supplies it | Who has named it | Reading |
|--:|---|---|---|---|
| 37 | **Heat and charge through ~131 sunless days** | **On the geothermal file's national statement:** every non-geothermal city's heat "is a national service, delivered, and interruptible", dependent on the grid the national tower ran (Geothermal L38, L90-99). Option (C) of its own 2026-11-02 flag would give plateau cities, this one named, deep-drilled heat instead; not applied (L215). The pass's own reading is a store laid in by road (Phase 3 row 141, candidate). **Two forms, not reconciled here** (Q-3) | **Named nationally, as a category; never for the city.** The city's own lines name no supplier (spine row 44: "a hole where its payer should be"). | **A shadow at the city's scale, politics at the nation's.** The ordinary resident sees warmth in the charging places, never where it comes from (spine row 8) |
| 38 | **Siligel** | Mined, then synthesized at processing cities, then shipped (physiology L469-482); no exposed rock on the city's lines (frame RF-17) | The national chain is named; the city's place in it is not (frame AS-4, provisional) | Shadow at city scale |
| 39 | **Chambers, and the capacity to make them** | At the height, the joint outpost at the airfield, with the launching neighbor (L203). The airport file states what it answered: an attempt "to give the plateau cities their own capability instead of waiting on shipments from the coast" (Airports L18; the post-war clause around it is not used) | **Named, in the shared thing's own line:** the plateau's dependence on the coast for capability is written. **But the answer had its own dependency:** the outpost ran on the grid's residual overflow, last in line (Step 1 RF-8) | Politics, then a second dependency under the answer: **the attempt to end one dependency stood on another** |
| 40 | **Anything that comes by sea** | Others' harbors, unnamed; the city is landlocked (Ports L482, L740) | The negative is named ("no port question"); the harbor it depends on is not | **"This city has no shore and depends on a harbor held by others"** (entry 10 L499), exactly, with the harbor unwritten (REQ-4) |
| 41 | **Removal** | The supply line's return trip; what is not hauled goes into the ice (Step 3 rows 47, 54; Phase 3 row 143) | Comparable only | Shadow (unnamed at the city) |
| 42 | **Air access** | The waypoint airfield, at most in summer (Step 3 row 239) | **Contested in one file:** "reasonably accessible" (Airports L18) against the city's place on the no-air-access list, "highway network only" (L50-57); the served-not-host list (L27-36) does not include it | Q-4 |
| 43 | **Robot-care training** | A national institute about 5,000 km away (Phase 4 rows 109, 144) | Named nationally (the medical file); whether trainees return is not (Phase 4 Q-10) | Politics nationally; open locally |
| 44 | **Network routing** | The hub's relay hardware (NC L324); the pole station for inter-subnet traffic (CRD L57) | Named in national canon | Politics |
| 45 | **The archive's copies elsewhere** | No admitted line for this city (Step 3 row 40 is a comparable) | — | **None is sited here** |
| 46 | **Road decisions in the moment** | Whoever is there (Highways L30) | The file names the devolution, not the decider | Half-named (row 21) |
| 47 | **Third order across the table.** **(1)** Every material dependency runs along one seasonal road; every informational one along the wire. **(2)** The road shuts in the deep dark; the wire does not, on any admitted line. **(3)** So in the dark the city's ties to elsewhere become **all signal and no matter**: it can talk to its subnet and to orbit, and receive nothing it can hold, until the road opens. PROVISIONAL on the heat question (Q-3): if heat comes by the grid, warmth is the one material thing that keeps arriving in the dark | rows 4, 9, 37-44 | inference from canon |

---

## 7 · The differentiation axis

| # | Finding |
|--:|---|
| 48 | **The axis: "fed by road, joined by wire, facing up".** *(PROVISIONAL; Q-10.)* What the city takes comes along one seasonal road from two directions; what joins it to its subnet and its nation is a wire through the hub; what it gives goes up, to orbit and to the national structure it watches, or out as records and chambers. **And the road it is fed by is one it cuts for every human body.** *Written to Kunlun's own column of the differentiation instrument, write-only; no other row read.* |
| 49 | **Peer-free test: could this be true anywhere?** Road supply, network membership and an upward function each could be. **What could not be true just anywhere is the conjunction this place's own lines give:** a stop on a national through-road that closes through the deep polar night (Highways L174), with one warm stopping place on its whole interior (L169); a site that kills a human while the altitude costs a resident nothing (physiology L379), so that the city severs that road for humans (row 28); a subnet tie carried by relay hardware rather than by its own road (NC L324); a booked and an unbooked half of the work the nation needs (§22); and a dependency on others' harbors with none named (Ports L482). Delete every other place's name from the sentence and the claim stands: relation, not comparison. |

---

## 8 · Checked backward against Phases 1 to 4 only; expressions; the two disciplines

| # | Check or finding | Result |
|--:|---|---|
| 50 | Spine rows 28-32 (up and along, never down; one road; the outpost last in line) | **Narrowed:** two road directions (row 3); a road to the subnet's coast by transfer (row 19); the outpost row stands, now with the airport file's own account (row 39) |
| 51 | Spine row 44 (the supply a silence) | **Narrowed, not closed:** a national line covers the city's heat as a category (row 37); the city's own lines still name no supplier |
| 52 | Phase 2 row 75; Phase 3 row 71; Phase 4 row 142 ("every written route in ... through the one neighbor") | **Narrowed** to the southwest approach (row 3); the "one road" stands |
| 53 | Phase 2 row 67; Phase 3 row 136; Phase 4 row 143 (the closure, provisional) | **The season is now canon** (Highways L174); the length stays open |
| 54 | Phase 2 row 72 (stopped-while-passing: empty) | **Possible in kind** for robots (row 29); still none written |
| 55 | Phase 3 row 104; Phase 4 row 131 (arrival through the one neighbor) | **Narrowed** (row 3) |
| 56 | Spine row 13 / CF-4, as am. rows 132, 147 have them | **Consistent** (rows 17, 20) |
| 57 | Frame AS-6 (the city's power source not assumed; the outpost's draw not extended) | **Still honored:** row 37 cites a national line, flags it, and adopts neither form |
| 58 | **General-population discipline (`00b`).** The vivid relations (the faith tie, the outpost partnership, the watch on the national structure) belong to sub-populations: devotees, outpost staff, observers. **The general resident's relation to elsewhere is the road's season and the warmth it delivers**, the store she draws on and the gauge she reads (rows 35, 47). The arithmetic stands from Phase 4 row 190: about 58 in 100 residents are not in astronomy |
| 59 | **Shadow proportion (`00d`), candidates, each a byproduct, no villain.** **(a)** The city's warmth supply is named only at the nation's scale; its residents meet warmth as a place and never as a delivery, so a lapse at the source would be felt before it could be understood (row 37); discoverable by asking where the warmth comes from. **(b)** By standing on a national road no human may enter, the city closes the road's interior to humans without anyone deciding to (row 28); unintended (the ban is a safety measure), unnoticed from inside (no resident needs to pass). **(c)** The city's outward account is written entirely by others' files (row 16). **Proportion:** the surface is true: a working city tied along its road to a partner and a faith, by wire to its subnet, and upward to orbit |
| 60 | **Expressions.** **Seen:** the road empty of humans in both directions from the city's edge; haulers only in the light months; the waypoint airfield the corridor's one lit, warm stop. **Heard:** the haul season loud, the dark season silent on the road. **Done:** a visitor still inside when the road shuts becomes one more charge drawn from the store. **Hooked:** a traveler held at the city by the closure (Phase 2 RF-5); a human party turned back at the airfield; the relay's far end noticing a lapse the city has not. **The violation is the gameplay:** a player escorting a human companion along Hwy 37 cannot pass through the city |

**T4 - SHED:** the composition's tiers and per-nation rows; the sky's bands, aurora and the observing year; daily routines, rest rooms and
the made night's internal schedule; the labor figure's decimals beyond what the parent books; the store's fuel, technology and quantity;
the archive's reason and outflow; the early humans' history; faith content; dishes, drink, music, dress and slang; every ranking in the
relationship files ("highest", "loneliest", "only two", "hardest to hitchhike"), held for the terminal check.

---

## T3 position coverage

| # | Position | The row of this phase that covers it |
|--:|---|---|
| 61 | The Child | **Row 33:** the robot made here, the one resident who never crossed the edge inward (PROVISIONAL, frame AS-5) |
| 62 | The Lover, as a position | **Blank** |
| 63 | The Parent | **Blank** (5c's parent is the polity, not a person in the parent position) |
| 64 | The Ruler | **Row 21, in relation only:** the national road authority, present but inoperative in the moment, with the call falling to "whoever is there". Who that is waits for Phase 7 and the DCI |
| 65 | The Elder | **Blank** |
| 66 | The Mentor | **Blank** (the robot-care institute is a national body far away; no mentor is written in it here) |
| 67 | The Passer-Through | **Rows 26, 28, 29:** the newcomer, the human stopped at the edge, the robot passing through |
| 68 | The Neighbor | **Rows 7, 8:** the launching neighbor and the neighbor in the northeast direction, each as a relation |
| 69 | The Lover faculty | **Blank** |

---

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 70 | **Phase 6** | The airport file's account of the outpost as an attempt to give the plateau a capability of its own, read at the height only (row 39); the burial ground as the one human presence inside the edge (row 34); the uncompared climate record (row 12) |
| 71 | **Phase 7** | Forms only, law waiting for the DCI: who is "whoever is there" on the city's stretch of Hwy 37, and by what right (row 21); who meets humans at the edge, and where a party parts (rows 28, 34); who decides the closure's end and what crosses in the dark; who orders and could withdraw §22's booked half (row 17); who allocates chambers from the outpost (Step 1 row 77) |
| 72 | **Phase 8** | Chamber-making at the shared outpost; the engineering the city did jointly (rows 7, 39) |
| 73 | **Phase 9** | Populations by crossing: devotees on the faith tie, outpost staff, trainees away and returning, haulers, the robot visitor passing through (rows 26-33) |
| 74 | **Phase 10** | Places to name, no names written: the road's edge at the city on each side; the waypoint airfield as the city's nearest stopping place; the dual-junction (rows 3, 6, 28) |
| 75 | **Step 5** | Check against the city's own culture material, last: whether its faith-pole framing (CSR L114; NC L318-320) came from the city's own prior extrapolation (RF-4) |
| 76 | **Step 7** | Gate 9's second run on the conversion by closure (row 35: what of a visitor who wants to leave in the dark?) and on the human edge (row 28) |
| 77 | **The faith stage** | The faith tie's content, its rites and the city's standing in it; Gate 9 on its pilgrim material (row 30) |
| 78 | **After the run** | Datasheet Phase_5 L22 (the geothermal count, DD-1) and L34 (the cross-subnet pairing, DD-6); the airport file's served-not-host list against its L18 (Q-4); CRD L284's "altitude too extreme for population growth" against robot canon (RF-5) |
| 79 | **Terminal differentiation check** | The measures dropped here: "only two 100%-robot cities", "two loneliest", "highest station", "hardest route ... by a wide margin", "one of the only facilities" (RF-8, RF-9) |

---

## Questions for the developer (Q), each with a recommended answer, PROVISIONAL

| # | Question | Recommended answer (PROVISIONAL) |
|--:|---|---|
| Q-1 | Phase 5's carve-out allows naming counterparties from the city's own lines; the pass keeps every neighbor unnamed while contract Q-1 is open. Name them in the merged file? | Keep roles until contract Q-1 is answered; then name the two direct highway neighbors as relations, and keep the others by role |
| Q-2 | Does Hwy 37 pass **through** the city, or near it? If through, the road is cut for humans at its edge (row 28) | Through, as the route rows write it (L156, L170). Record the cut as a consequence of the ban; a bypass, if wanted, is the developer's to add |
| Q-3 | The city's heat: the geothermal file's national statement (delivered by the grid) against the pass's store-by-road reading (Phase 3 row 141), with option (C) unapplied | Write both as candidates on different objects (warmth and charge by grid; siligel, parts and materials by road), PROVISIONAL; settle with the grid file (REQ-2) |
| Q-4 | Is the city served, not host, by the waypoint airfield? (Airports L18 against L50-57) | Yes: add it to the served-not-host list, summer at most (Step 3 row 239) |
| Q-5 | Does "Access type: ON" mean network status? | Probably; confirm. Until then, a label only |
| Q-6 | Does the relay's onward ground link run through the hub's relay hardware? (row 14) | Hold as a candidate until the relay's form is set (am. Q-11) |
| Q-7 | May Phase 5 write a belief the city holds about its parent, where no line states one? | No; record the absence (row 23) and hold the candidate |
| Q-8 | Does "no road reaches the subnet's coast" stand? (row 19) | Narrow it: Hwy 37 does not; a road does, by transfer at the Hwy 22 dual-junction or at the southwest terminus |
| Q-9 | Adopt the closure as the conversion mechanism (row 35)? | Yes, as a candidate, PROVISIONAL on the closure's length |
| Q-10 | The axis wording (row 48) | "Fed by road, joined by wire, facing up" |
| Q-11 | Narrow the earlier phases' "one gate through the one neighbor" (row 3)? | Yes: "one road, two directions; from the southwest through the launching neighbor" |
| Q-12 | The faith tie: existence, route, direction and strength only, with content waiting? | Yes, per `DR-140` item 2 |

## Reserved findings (RF)

- **RF-1 — Through-traffic past the city.** By its own route line, Hwy 37 traffic between the airfield and the Hwy 22 dual-junction
  passes the city (L156). That cargo does move that way is written only in another location's supply lines (CSR L75-82). Not adopted.
- **RF-2 — An enabling gift behind the outpost.** Airports L18 says the outpost began with means and a push from outside the two plateau
  cities. The clause rests on another location's institute and lines. Not adopted; the joint outpost stands on L203.
- **RF-3 — A diaspora claim.** Airports L18: "A moderate share of both plateau populations had come up from [a coastal cluster] to do
  scientific research". It rests on a census-tier kinship argument (`DR-28` D6: ties on census tiers wait for the census review; Step 1
  row 31) and on other cities' census lines. The specialists' "from where" stays unwritten (Phase 2 row 64).
- **RF-4 — The national connections may be partly self-originated.** NC built its ties from "each city's own Full Extrapolation" and
  vignette work (L25-27). This city's prior extrapolation is withheld and read last (contract row 15). The ties are carried as relation
  (route, direction, strength); no characterization rests on them.
- **RF-5 — A human-centered note in the city's own entry.** CRD L284: "altitude too extreme for population growth" conflicts with robot
  canon (altitude costs a robot nothing, physiology L379). Not used.
- **RF-6 — Geothermal option (C).** Deep-drilled plateau heat for this city, among others (Geothermal L215), unapplied; the file
  recommends (A). Not adopted.
- **RF-7 — The local tier on the city's stretch.** "Whoever is there" (Highways L30) is undefined for the city's stretch. Phase 7.
- **RF-8 — The hitchhiking measure.** "The hardest route in Tepenia to hitchhike, by a wide margin" (L175): a ranking, held for the
  terminal check.
- **RF-9 — Other measures.** "Only two 100%-robot cities" (CSR L113), "two loneliest" (NC L321), "highest station" (CRD L278, L284),
  "one of the only facilities" (NC L325): held for the terminal check; the ties stay.

## Requests (REQ)

- **REQ-1 — NC beyond L330.** The sixth tie ends mid-sentence at the span's end; any further ties in the city's section are unseen.
  Extend the span to the section's end. *Holds back:* row 13. *Sensitivity:* moderate.
- **REQ-2 — The national grid file** (named by file at Geothermal L3, L90, L217; its name carries the tower's, so it is not written here) for whether non-geothermal plateau
  cities took heat and charge by grid. *Holds back:* rows 37, 47; Q-3. *Sensitivity:* high.
- **REQ-3 — Hwy 37's closure length, and the volume on the road.** The season is canon (L174); the length and what moves are not.
  *Holds back:* rows 35, 47. *Sensitivity:* moderate.
- **REQ-4 — Which coast and harbor feed the city.** The Register's "coast the city faces" and the ports file name none. *Holds back:*
  rows 5, 40. *Sensitivity:* moderate.
- **REQ-5 — Whether the waypoint airfield is survivable for humans** (altitude), so a party's parting place can be written. *Holds back:*
  row 34. *Sensitivity:* low.
- **REQ-6 — Hwy 22's own section and distances along Hwy 37** (not on this list), to place the dual-junction against the city.
  *Holds back:* rows 3, 19. *Sensitivity:* low.

---

## PROOF blocks

*Note: the PROOF blocks for entries 12, 13, 14, 15 and 17 each carry a positional line with a name this brief forbids, so each is
followed by an EXEMPT line; those five blocks are placed first, so that nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Highways.md
LRANGE: 1-72,154-182,285-303,354-397
LINES: 164
L1: # Tepenian Highway Network
LMID: - **Added 2026-07-06 — Mountain Pass Airport:** a waypoint between Kunlun and Ariun Nuur, not a city of its own. Confirmed via the developer's own "Tepenian Airport Map" reference image as one of Tepenia's genuine functional airstrips. Positioned to be reasonably accessible to Kunlun, Dome Fuji, Amundsen Station (via the nearby Hwy 22 dual-junction), and Concordia to an extent — a shared regional airfield for the whole Hwy 37 interior corridor. See `Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md` for the real-world airstrip research this cross-references against. **Confirmed 2026-07-07:** the outpost here was a joint Ariun Nuur-Kunlun venture, manufacturing fabrication-synthesis chambers (part of the nationwide Cradle infrastructure) shipped out via this same highway/airport network — see `Locations/Infrastructure/Airports.md`, `Specs/Ariun_Nuur.md`, and `Specs/Kunlun.md`. **Historical, not current** — the outpost ran on residual overflow from Amundsen Tower's continent-wide regulated grid, too remote to have its own dedicated power infrastructure; the Tower's destruction ended that supply and the outpost's manufacturing capability permanently, though it's still standing, simply dark rather than destroyed.
LLAST: hitchhiking works on these particular routes... not yet developed — flagged for future design.")*
QUOTE: **Hwy 37's entire interior length has exactly one: Mountain Pass Airport.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Airports.md
LRANGE: 1-59
LINES: 59
L1: # Tepenia Airport Network
LMID: "highway-only" is misleading.** *(The pattern already existed for Pergamino; it is now stated as a category.)*
LLAST: 
QUOTE: **Access is via the highway network only**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Ports.md
LRANGE: 1-36,478-490,725-746,806-881
LINES: 147
L1: # Tepenian Maritime Ports
LMID: 1. ⭐ **Ask what the port COSTS before asking what it carries.** *A free harbor and a rebuilt one produce
LLAST: - **SANAE IV distance to coast and convoy resupply** — https://en.wikipedia.org/wiki/SANAE_IV
QUOTE: ## ⛔ 5.5 Landlocked — no sea access, no port question
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Geothermal_Heating.md
LRANGE: FULL
LINES: 217
L1: # Geothermal Heating — the six volcanic cities
LMID: ---
LLAST: > **Related:** the national grid file (`Amundsen_Power_Supply.md`, drafted 2026-11-02 with the generation centers) and the question of nuclear power across Tepenia as a whole (`Research_Logs/Tepenia_Nuclear_Power_Logistics_Research_2026-11-02.md`).
QUOTE: | **Every other city** | **heat is a national service, delivered, and interruptible** |
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Relationship_Database.md
LRANGE: 1-60,276-287
LINES: 72
L1: # Tepenian City Relationship Database
LMID: **Hitchhiking, established 2026-07-05:** on a specific subset of highways, hitchhiking is a genuinely valid, established way to get around Tepenia — not a desperate last resort, but a normal travel option: **Hwy 7** (Belgrano Highway), **Hwy 4** (Mawson-Sinheung Highway), **Hwy 110** (Coastal Cut Highway), **Hwy 2** (Dumont Coast Highway), and a short segment of **Hwy 1** specifically between Marambio and Rothera. Exact in-world reasoning for why hitchhiking works on these particular routes (traffic density, cultural norms, freight-truck culture, something else) not yet developed — flagged for future design.
LLAST: 
QUOTE: Six subnets, each named after its hub city.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_5.md
LRANGE: FULL
LINES: 40
L1: # Kunlun — Datasheet · Phase 5 (Relation & Geometry)
LMID: | Arcanet subnet | Mirny | `Specs/Kunlun.md` L22 |
LLAST: who-knows-it analysis — this phase's actual content.
QUOTE: Checked, **zero hits for Kunlun** by name (198-line file)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/No_National_Stereotypes_Quick_Reference.md
LRANGE: FULL
LINES: 109
L1: # Tier U Reference — No National Stereotypes (GPS Law)
LMID: 
LLAST:   and is derived after the DCI.
QUOTE: A city's real-world **station-builder** nation is a GPS coordinate only.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Founders_and_Renames_Quick_Reference.md
LRANGE: FULL
LINES: 129
L1: # Founders and Renames — Quick Reference
LMID: **Read this first if a file still says an old name** *(the table's own first line, L3)*. Files that are records, quotes or frozen inputs were deliberately left with the old names; the table is how to read them. Since 2026-10-23 the pass-record and concept-art folders of seven of the eight cities carry the NEW names (§3b, quoted after Batch 2 below); only the megasheet folders (`City_Megasheets/…`) and `Background-Lore/Cities/…` keep the old names, until the megasheets are rewritten. *(The sentence this sheet carried before 2026-10-30 — that pass folders keep the old names by design — stopped being true on 2026-10-23.)*
LLAST: > *(`DEVELOPER_RULINGS_LOG.md` L1165)*
QUOTE: **A founding nation stands on geography and access, never on the real station**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Second_Interwar_Period_Quick_Reference.md
LRANGE: FULL
LINES: 57
L1: # Tier U Reference — The Second Interwar Period
LMID: 3. ⛔ **NOT the Tower's only effect** — it is primarily energy regulation, not the cause of everything.
LLAST:    `DEVELOPER_RULINGS_LOG.md` L1994; `DR-137` item 10, L2003.)*
QUOTE: **A pass captures a place at its HEIGHT.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2752
LINES: 91
L1: # Step 4 — Write the phases
LMID: > | | |
LLAST: > to go check whether it was correctly refused or simply missed. **A pass may not proceed to Step 5 with a
QUOTE: **Phase 5 is mandatory and is written mid-spine specifically so it cannot be dropped.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 82-272,615-750
LINES: 327
L1: # 0. Why eleven, and why these
LMID: 
LLAST: ---
QUOTE: **Write a relation as a mechanism, not a rivalry.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md
LRANGE: FULL
LINES: 507
L1: # Robot Physiology and Cultural Practices
LMID: > actually be, worked from what a robot is physically made of, with published sources.
LLAST: > write that a robot left in the cold **can** die, never how or below what temperature.
QUOTE: Humans are kept out of these locations the way people keep each other out of a minefield, not the way a closed club keeps people out.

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

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 491-583
LINES: 93
L1: ## ✅ AND THE DISTINCTION IS NOW SETTLED — **RELATION is not COMPARISON**
LMID: > ⭐ **`M-156` diagnosed the comparison instruments as STEERING devices.** ***This is the stage past steering:
LLAST: 
QUOTE: *"Depends on a harbor it does not own"* survives.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md
LRANGE: FULL
LINES: 31
L1: # Locations
LMID: 
LLAST: - **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation. See `Reference/No_National_Stereotypes.md` before writing a new location's Character & Culture section.
QUOTE: a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Cross_Subnet_Relationships.md
LRANGE: 1-133
LINES: 133
L1: # Cross-Subnet City Relationships
LMID:   cross-subnet contact never fully died even after the Split Brain?). Currently unexplored — flagged
LLAST: ---
QUOTE: ## Part 2 — Already-Established Cross-Subnet Connections (cataloged here for the first time as a set)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_National_Connections.md
LRANGE: 1-33,266-267,317-330
LINES: 49
L1: # City-to-City National Connections (Post-Tower)
LMID: **Method:** each city's own Full Extrapolation, Physical Infrastructure Attributes, Local Cultures, and Specs
LLAST:   engineering consultation from Tower-era planners, the same reliability discipline Kunlun's own engineering
QUOTE: **Strength key:** **Strong** = load-bearing, actively maintained;

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-21,40-475,497-576
LINES: 537
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L27–L27 | DEMOTED | — | A DLC field: game design, not a place attribute. Reachability is reserved design (RF-20). (Split: B FLAGGED for the endpoint clause, then DEMOTED in R3.) |
LLAST: - **Q-23 — Blank lines inside excluded sections: INERT line by line, or folded into the EXCLUDED span?** **Recommended answer (PROVISIONAL):** INERT line by line, as §5 writes them. The brief keeps INERT for blank lines, rules and separators, and the line-level form is the one in which the L222–226 slip was visible. *Readers: B (R3); A and C folded some blanks.*
QUOTE: **Holds back:** Phases 3 and 5 run thinner.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-20,84-556,582-687
LINES: 599
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST:   characterizes no place, and carries nothing about another location into the pass. *(Round 3 (c) from A.)*
QUOTE: **AS-7 — The subnet supplies network position only:**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-20,62-202,240-406
LINES: 328
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: ### Reserved findings (RF): found, not adopted here
LLAST:   (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18 (row 61), and on frame Q-4 (not run), Q-5 (row 58) and Q-6 (row 81).
QUOTE: **Who travels to meet whom is not written:**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,95-660
LINES: 589
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID: 
LLAST: 
QUOTE: Direction: up and along, never down (CF-8);

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-21,262-414,435-479
LINES: 219
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 176 | Workforce | 148,497 | 148,497 | Census I, raw (`DR-4`), the whole population counted as workforce; §22's three tiers sum to it by hand | A · B · C343 |
LLAST: 
QUOTE: Relations: one gate through the one neighbor on Hwy 37;

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-21,66-471
LINES: 427
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: 
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: Canon closes Hwy 37 through the deep polar night; its length is asked, not inferred

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-20,142-333,362,393
LINES: 214
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 84 | **When as much as where (robots)** | Robots live for centuries, and a robot built early in the divergence and one built late are not carrying the same culture (runbook L2234–2238; physiology L215). So a founding-generation robot (Act 1, origin fresh) may still be resident at the height beside robots made in Act 2: **the transplanted layer may be present as persons, not only as ancestry.** National as a property; here it reaches the whole population. Reserved (frame RF-4; RF-6) | runbook L2234–2238; physiology L215 | A-25, C-234 |
LLAST: | REQ-7 | **Hwy 37's closure, its season and length** (the highway file; Step 3 REQ-8 and Q-16), on Phase 4's and Phase 5's lists | Rows 67, 72, 113 | Moderate | A-REQ2, B-REQ102, C-REQ204 |
QUOTE: Every written route in runs along Hwy 37:

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-26,87,96,149-397
LINES: 277
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: | 107 | **Everything outside is still.** Anything hung or stood outdoors stays as it was set. Nothing has drifted against a wall; instead, things have sunk a little, level, into the snow. Tracks go under within years (Step 3 row 47, an UNVERIFIED inference). **The snow looks newer than the city:** a smooth, young surface over an old town. Whether the city's own structures make drift is a reserved Step 3 finding (Step 3 RF-7) | spec L103, L114; Step 3 rows 47, 223 | canon (stillness); inference (tracks) | A34, B179, C310 |
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: **The dark season is a sealed town on a store (provisional).**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-26,104,179-414,432
LINES: 264
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 137 | *The faith-and-pilgrimage sector (15%) and the altitude-legacy medical and facility maintenance sector (10%)* | **Not written as days:** the first's content waits (`DR-140`); the second is held from in-run use, a share only (am. row 195) | §22 L2264, L2314–2317 | held | A (unnumbered row after its 107) |
LLAST: | Q-10 | **(R3 c)** Are Kunlun's ~1,856 maintenance workers its own residents trained away, and do its robot-care trainees come home? Canon says every city staffs its own clinicians and the training cities export their graduates permanently (medical L15–16, L140); no line says a Kunlun trainee returns | Leave open; Phases 5 and 9. Nothing here writes them as residents trained away | C Q-203 · B r3 |
QUOTE: Visits and arrivals only in the light months (row 131);
