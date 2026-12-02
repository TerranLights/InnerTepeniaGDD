# T8 Round 1 — reader A — Kunlun, Phase 10, Stage 10A, catalog unit 1

*Reader A, numbering from 1 in every series. Status: PROPOSED; nothing here is declared complete. Every recommended answer is
PROVISIONAL. No web search was run (see `## Searches run`). The graphify hook fired on every Read and was disregarded under `DR-145`
item 2 (standing line 3).*

## 0 · Reading log
- Brief read in full (T8_brief_04_Phase_10A_1.md, 166 lines). Output file created first, with Write.
- List file read: 13 entries (the Read display showed an empty 14th line). Agrees with the brief's 13. `wc -l` run on all 13 files.
- Entry 1 Phase_10.md, whole, 24 lines (wc). first "# Kunlun — Datasheet · Phase 10"; mid (12) "| Calethina — the narrow, admissible fact"; last (24) "established character, border-adjacency texture". DONE; sed-checked.
- Entry 2 00_RUNBOOK.md 2662-2752 (91 lines), one Read. first "# Step 4 — Write the phases"; mid (46th = L2707) "> | | |"; last (L2752) "> to go check whether it was correctly refused". DONE; sed-checked.
- Entry 3 03_The_Phase_Spine.md 82-272 (191) + 1101-1188 (88) = 279; two Reads. first "# 0. Why eleven, and why these"; mid (140th = L221) blank; last (L1188) blank. DONE; both blanks sed-checked.
- Entry 4 00b, whole, 261 lines (wc). first "> # ⚠ ULM COPY"; mid (131) blank; last (261) "baseline stated beside it." DONE; sed-checked.
- Entry 5 02_Spine.md 1-23 (23) + 89 (1) + 95-500 (406) = 430; three Reads. first "# Kunlun — ULM Step 2: the spine"; mid (215th = L285) "  thing that can be cut without anything breaking"; last (L500) blank. DONE; sed-checked. Key: named axis row 64 (L446); row 77 to Phase 10 (L494); the four official picks named L188-190.
- Entry 6 Phase 3, 1-26 (26) + 81 + 96 + 149-400 (252) + 408 = 281; five Reads. first "# Kunlun — ULM Step 4, Phase 3: surface and texture"; mid (141st = L261) "| 109 | **What they are doing: upkeep, not the eyepiece.**"; last (L408) "| Q-2 | The concept-art folder is empty." DONE; sed-checked. Key: Phase 10 handoff row 178 (L394).
- Entry 7 Phase 4, 1-26 (26) + 84 + 179-415 (237) = 264; three Reads (179-415 in one Read with allow_large). first "# Kunlun — ULM Step 4, Phase 4: ordinary life"; mid (132nd = L283) "| 137 | *The faith-and-pilgrimage sector (15%)"; last (L415) blank (a first note here wrote row 209's text; the sed check showed L415 is blank and row 209 sits at L414; corrected). DONE. Key: axis row 178 (L356).
- Entry 8 Phase 7, 1-22 (22) + 100 + 164 + 220-456 (237) = 261; four Reads. first "# Kunlun — ULM Step 4, Phase 7: order"; mid (131st = L326) "| 70 | **Third order.** (1) The cold teaches conduct"; last (L456) blank (same slip as entry 7: row 140 sits at L455; corrected on the sed check). DONE. Key: Phase 10 handoff row 136 (L446).
- Entry 9 Phase 8, 1-32 (32) + 82 + 85 + 89-90 (2) + 98 + 148-428 (281) = 318. The 148-428 span exceeded the Read size limit even with allow_large, so it was read in two consecutive Reads inside the span (148-287, 288-428), as the dispatch message allows; a deviation from standing line 2's "one Read per span", recorded here. first "# Kunlun — ULM Step 4, Phase 8: making"; mid (159th = L269) "| 66 | **Outdoors, motion is cheap and stillness is dear.**"; last (L428) blank. DONE; sed-checked. Key: Phase 10 handoff row 130 (L415).
- Entry 10 Kunlun R1, whole, 454 lines (wc); two Reads (1-230, 231-454). first "# Kunlun: Inspiration place research, Round 1"; mid (227) "- **A Hua He Inoa**"; last (454) "**American English check:** scanned for British variants". DONE; sed-checked. Picks 1 (L19-121), 2 (L136-276), 3 (L281-350), 4 (L355-413).
- Entry 11 Kunlun R2, whole, 320 lines (wc); two Reads (1-215, 216-320). first "# Kunlun: Inspiration place research, Round 2"; mid (160) "- **Kitt Peak summit life after the 2022 fire**"; last (320) "**American English check:** scanned after Pick 4." DONE; sed-checked. Picks 1 (L19-91), 2 (L95-184), 3 (L188-237), 4 (L241-289).
- Entry 12 K01 R1, whole, 586 lines (wc); three Reads (1-200, 201-400, 401-586). first "# Kunlun_K01 — Inspiration place research, Round 1"; mid (293) blank; last (586) "Finished 2026-11-29." DONE; sed-checked. Picks #5 (L17-147), #6 (L150-240), #22 (L243-320), #23 (L323-406), #24 (L409-482), #29 (L485-550).
- Entry 13 K01 R2, whole, 469 lines (wc); three Reads (1-160, 161-320, 321-469). first "# Kunlun_K01 — Inspiration place research, Round 2"; mid (235) "2. `\"Chacaltaya\" 70 años laboratorio"; last (469) "Finished 2026-11-29." DONE; sed-checked. Picks #5 (L17-103), #6 (L106-187), #22 (L190-250), #23 (L253-311), #24 (L314-372), #29 (L375-430).
- All 13 entries read. Every positional line checked with `sed -n 'Np'` (with `cat -A` on the blank ones) inside its admitted range.

## Canon opened

| # | Entry | Span | Result |
|--:|---|---|---|
| 1 | ✅ `Kunlun/Datasheets/Phase_10.md` | whole (24) | OPENED, read first. See DS rows below |
| 2 | ✅ `00_RUNBOOK.md` | 2662-2752 | OPENED (Step 4: push every finding to an expression, L2694; null is a result, L2691) |
| 3 | ✅ `03_The_Phase_Spine.md` | 82-272, 1101-1188 | OPENED (§0.2 mechanics; Phase 10: four headings L1137-1143, process B L1152-1154, band 5-6 delegation unavailable L1180-1185) |
| 4 | ✅ `Disciplines/00b_General_Population_Discipline.md` | whole | OPENED (object-colonization rule L181-243: widen the sector before the signature instance) |
| 5 | ✅ `Kunlun/02_Spine.md` | 1-23, 89, 95-500 | OPENED (named axis row 64, L446) |
| 6 | ✅ `Kunlun/04_Phase_03_Surface_and_Texture.md` | 1-26, 81, 96, 149-400, 408 | OPENED (Phase 10 handoff row 178, L394) |
| 7 | ✅ `Kunlun/04_Phase_04_Ordinary_Life.md` | 1-26, 84, 179-415 | OPENED (axis row 178, L356) |
| 8 | ✅ `Kunlun/04_Phase_07_Order.md` | 1-22, 100, 164, 220-456 | OPENED (Phase 10 handoff row 136, L446) |
| 9 | ✅ `Kunlun/04_Phase_08_Making.md` | 1-32, 82, 85, 89-90, 98, 148-428 | OPENED (Phase 10 handoff row 130, L415) |
| 10 | ✅ `Kunlun_Inspiration_Place_Research_R1.md` | whole | OPENED, read in full |
| 11 | ✅ `Kunlun_Inspiration_Place_Research_R2.md` | whole | OPENED, read in full |
| 12 | ✅ `Kunlun_K01_Inspiration_Place_Research_R1.md` | whole | OPENED, read in full |
| 13 | ✅ `Kunlun_K01_Inspiration_Place_Research_R2.md` | whole | OPENED, read in full |

**The list and the brief agree** (13 entries, the same spans). **Pick-number mapping, from the research files' own headings** (the
candidate list is not on my list): #1 NOIRLab, #2 Kitt Peak / Maunakea, #3 CHEXS/CHESS, #4 MIT are the `Kunlun` unit's Picks 1-4
(entry 10 L11-14; their PRIMARY/SECONDARY tags at L19, L136, L281, L355 match the brief's tiers); #5, #6, #22, #23, #24, #29 are the
`Kunlun_K01` unit's picks (entry 12 L6-11). **⛔ Refused or not opened:** the Phase 10 `MUST OPEN` addresses (characters canon,
Enneagram index, Zodiac file; entry 3 L1105-1114): not on this list and not this unit's (Stage 10B's); the symbol files (`DR-8`); the
spec; the candidate list; the slang files the research logs point to (entry 12 L559; entry 13 L439). **n/a:** Zodiac Lens (process B2)
and the Planet/Element pair (B3) belong to Stage 10B.

**Datasheet rows (entry 1, read first; the live source governs where it differs):**

| # | Datasheet row | Check against live lines on my list | Result |
|--:|---|---|---|
| DS-1 | L20 Notable Locations: observatory, ice core drill site, altitude medical infrastructure, "Additional locations: TBD" | Phase 3 row 64 (L176) lists the observatory, the drill site, the deep seed archive and the communications infrastructure, and the spec's open additional locations; it does not list a medical site. The 10% altitude-legacy medical and facility-maintenance sector is **held as a share only, not used in-run** (Phase 3 row 69, L181; Phase 7 row 7, L236; Phase 4 row 137, L283) | **Differs.** The live pass governs: no medical place is carried as a catalog candidate. The datasheet's spec line (L213-216) is not on my list; Stage 10B to open it (REQ-2) |
| DS-2 | L16 two Notable Figures placeholders (a named chief astronomer; a named devotee and a "civic ritual") | Phase spine L1140 (no invented proper names); `DR-140` item 2 (faith waits) | **Not used.** Named persons are the spec's unfinalized placeholders; the ritual is faith content |
| DS-3 | L17-18 Zodiac Lens and the element assignment | `DR-8`; brief §2 (symbol files open only at Stage 10B) | **Not opened, not used** by this unit |
| DS-4 | L12 a character's chamber build chain names "engineering at Kunlun (Mirny subnet)" | Phase 7 row 12 (L241), Phase 8 row 39 (L217): engineering is one of the city's products; chambers made at the shared outpost | Consistent; character canon, not pick material; not carried |
| DS-5 | L14 another character's undetermined connection to the city | — | Not used (no pick bearing) |
| DS-6 | L19 no invented person names | Phase spine L1114, L1140 | **Agrees**; followed throughout (roles only) |
| DS-7 | L7 "3 of 3" MUST-OPEN coverage | Its addresses are not on this list | Not re-checked by this unit (Stage 10B) |

**Sheet validation:** no shared quick-reference sheet is on my list. The one Tier U sheet the datasheet cites (L17, the zodiac
quick-reference) is not on the list and was not opened: **n/a for this unit**, recorded, not skipped silently.

## Rows

*Every row read in full in all four research files. "R1"/"R2" = the `Kunlun` unit's files (entries 10, 11); "K1"/"K2" = the
`Kunlun_K01` unit's (entries 12, 13). All real-world names below are real-world facts only. P = places; T = things; R = roles;
S = settings.*

| # | Pick (tier) | What the research shows the real place has, by heading | Research lines |
|--:|---|---|---|
| 1 | **#29 IBBA, La Paz (supporting)** | **P:** an institute begun in borrowed rooms, later its own donated building opposite a national chest institute; the country's first hemodynamics room (1968); an auditorium for its annual altitude days. **T:** published altitude-specific "normal" blood and heart values for the city's own residents; results handed to race runners on a pocket card; a bulletin. **R:** altitude physiologists; research assistants placed for one project each (64 since 2000); residents trained in its respiratory units; patients on routine phlebotomy. **S:** paid clinical tests that fund the institute; free vital-sign checks at a fair; advice to arrivals from the coast | K1 L488, L493, L503-505; K2 L380-383, L387 |
| 2 | **#3 CHEXS/CHESS (secondary)** | **P:** a lab 80% underground under an athletic field, a tower and a hall at the surface; an experimental floor of hutches with a crane platform above; a postdoc office "usually a very social place". **T:** a "beam-phone" and a pager that call staff down to the beamlines; an electronic logbook in which an operator likes to write "User happy"; sensor parts that take a week or more to replace. **R:** about ten support specialists rotating so a technician is in the lab 24 hours during runs; a 30-year specialist who took two years to learn where everything is; a crane-certified operator. **S:** a year of about six months of round-the-clock running and six of shutdown for maintenance and building; a 2 a.m. call answered because a user may have only 24 hours | R1 L293, L296, L319; R2 L193-198 |
| 3 | **#4 MIT (secondary; "not a university setting")** | **P:** a remote radio site "on an isolated hill" under a white radome, built for tracking, later used for astronomy; interconnecting buildings "that facilitate interaction". **T:** a class ring, a motto, measuring units from a prank (symbols and customs). **R:** long-tenured staff (52 for over 50 years). **S:** a sanctioned month of self-organized learning; an on-campus pub; anonymous practical jokes | R1 L361, L363, L367, L370, L376-385, L393; R2 L249, L262 |
| 4 | **#5 Hale Pōhaku, mid-level facility (secondary)** | **P:** a common building (dining room, TV room, pool and ping-pong tables, exercise room, library, laundry), "the only shared indoor space on site"; 72 dorm rooms; a front desk; two 40,000-gallon water tanks; a fuel depot; an old generator room used as the summit lunch room, "Not so warm that we take off our coats to eat"; 1930s stone rest houses older than the science. **T:** a clipboard log of every gas fill per observatory; a summit emergency van "NOT equipped as an ambulance"; cold-weather gear rented by the item; room-darkening blinds. **R:** a six-person cross-trained utilities crew (some 30+ years); cooks who relay radio calls to rangers after hours; a road crew lead born on the island. **S:** "Residents are likely to be sleeping at all hours"; snow cleared in a fixed order; a monthly "magnet run" pulling metal debris off the road; water trucked in weekly | K1 L26, L46-53, L60; K2 L22-25, L31, L44 |
| 5 | **#24 Barcroft Station, White Mountains (secondary)** | **P:** stations stepped at four altitudes; at Barcroft, dorms for 20, three labs and a full workshop, off-grid; a bristlecone forest whose oldest tree is "not marked". **T:** a kitchen-wall schedule rotating researchers; a tree-ring chronology of nearly 9,000 years; snack packets that swell in thin air. **R:** staff who are "jacks of all trades"; a seasonal cook; "the person on station" in 1970. **S:** 25 people sharing two bathrooms; replacement parts not available nearby; one open-gate day a year; the station "not open to the public" | K1 L412, L416-418, L429, L432, L442; K2 L319-322 |
| 6 | **#1 NOIRLab (primary)** | **P:** a walled city-base compound beside a university with offices, an **Instrument Shop** "where many fundamental parts and pieces are fabricated and repaired", a data center and a remote observing room; mountain dormitories, a library, a round office building. **T:** a fixed-timetable shuttle; QR-coded room notices. **R:** a site manager and 20 maintenance staff "to have everything ready to do science at night"; night operators on six nights on, nine off who rarely see the day crew. **S:** a hard 4 p.m. handoff ("If you don't finish, then you have to dismantle everything"); arriving a day early to "look over-the-shoulder of the previous observer"; a Friday science tea | R1 L40, L42, L44, L80; R2 L25-29 |
| 7 | **#2 Kitt Peak / Maunakea (primary)** | **P:** a single summit served by one road; a mid-level dormitory and a summit; town bases; a visitor station. **T:** dark-sky lighting codes; a discovery-naming program in the island's language. **R:** a kitchen supervisor who rose from dishwasher over 33 years; outreach staff with cultural roles. **S:** physical presence on the mountain falling as remote observing grew; the 2022 fire showing dependence on one road and the host's utility for power and data; staggered half-hour lunch slots at a shared summit room | R1 L153, L202, L204, L227, L235; R2 L130, L136 |
| 8 | **#6 ALMA OSF / Chajnantor (primary)** | **P:** a 120-room residence with library, cafeteria, lounge, gym, pool, sauna; a polyclinic; a permanently oxygenated technical building at the high site. **T:** portable hyperbaric chambers, ambulances; water trucked daily; two antenna transporters whose driver's seat is shaped for an oxygen tank. **R:** paramedics on shift at all times; a nurse; certified drivers with copilots. **S:** "No one is allowed to sleep at the high site"; a sign asking for quiet by day because some staff sleep then; evening football; family strain of the 8-on, 6-off rotation | K1 L164-168, L190, L193; K2 L111-116 |
| 9 | **#22 Chacaltaya (primary)** | **P:** a stone lab with living quarters for 12-18 (1956); a ski lodge with fireplace and cafeteria; two old wooden club houses still standing; a renovated exhibition room. **T:** monthly mass-balance stakes on the glacier since 1991; a silver dome whose glint spoiled exposures, so the camera was moved outdoors. **R:** caretakers who "slept in a one-bed cabin beside the lift engine" and kept the cable; four station staff rotating around the clock; one who walked about 20 km and 1,600 m up when the road was blocked. **S:** early researchers sleeping on the floor and eating in three shifts; workdays capped near five hours; the lab as a day commute, nobody living there | K1 L257, L263-267; K2 L195-198, L201, L211 |
| 10 | **#23 Capanna Regina Margherita (primary)** | **P:** Europe's highest building, bunk rooms for 70, a bar, a mountaineering library; an unstaffed winter room "always open"; two lab rooms; a lower institute now a museum of antique scientific instruments. **T:** copper cladding and steel cables to the rock; permafrost boreholes and monitoring columns; a GNSS station on the ridge, solar and battery, read remotely. **R:** a guides' corps with emeritus members; visiting research teams. **S:** no washing at all; water by snowmelt and helicopter; a keeper who may add emergency places in bad weather | K1 L330, L335, L345, L349-351; K2 L258-260, L263, L278-279 |

## Catalog candidates

*Every candidate below is a **candidate**: Stage 10B decides. **No place or thing is given a name** (the earlier phases' handoffs say
"no names written"; naming is the developer's, Q-7). Each is the Kunlun form, refracted through the city's own lines, never the real
place copied. Rule applied (`00b` L228-232): the general breadth first, the vivid instance scoped inside it. Convergence is marked
where unconnected picks reached the same thing; picks sharing a root count once (`DR-141` item 3; RF-5).*

### 1 · Named places and landmarks (described, not named)

| # | Candidate (Kunlun form) | Source rows and research lines | Pass row it attaches to | Standing |
|--:|---|---|---|---|
| 1 | **The warm commons hall** where residents rest, charge side by side and spend downtime: the city's one kind of shared room, the general answer before any institution | Row 4 (K2 L44: the common building as "the only shared indoor space on site"); row 8 (K1 L164); row 6 (R2 L26) — convergent across unconnected picks | Phase 4 rows 89, 118 (L207, L255); Phase 3 row 115 (L277); Phase 8 row 65 (L268); Phase 3 handoff row 178 (L394) | candidate (convergent) |
| 2 | **The instrument shop**, where parts for the instruments are made, mended and fitted from matter that came in by road; inside the broad astronomy sector and the baseline upkeep, never a sector of its own | Row 6 (R1 L42, Instrument Shop); row 5 (K1 L418, "a full workshop"); row 2 (R1 L296, staff "design, build, troubleshoot, and maintain" the equipment); row 9 (K2 L201) — four unconnected roots | Phase 7 row 4 (L233: instrument care and repair); Phase 8 rows 41-42 (L219-220: "Mending, adapting, re-leveling and keeping"); Phase 8 handoff row 130 (spares and tool stores) | candidate (convergent) |
| 3 | **The store and the separate reserve**, the city's laid-in supply for the dark, the reserve kept apart and itself kept warm; its level the visible gauge of winter | Row 4 (K2 L25: two 40,000-gallon tanks, water trucked weekly; K1 L49 fuel depot); row 8 (K1 L168, water trucked daily) | Phase 3 rows 136, 141-142 (L312, L327-328); Phase 4 row 100 (L223); Phase 7 handoff row 136 (L446) | candidate (the forms are Phase 3's; no fuel, technology or quantity) |
| 4 | **The half-warm stop at the instruments' ring**: a room kept just warm enough for keepers to pause between cold rooms without taking their coats off | Row 4 (K2 L23: the summit lunch room, "Not so warm that we take off our coats to eat"); row 7 (R2 L130, the same room; same root, counted once) | Phase 3 rows 117, 120-121 (L279, L282-283: dress to go *in*; the crossing); Phase 8 row 59 (L257: the coat marks duty) | candidate |
| 5 | **The always-open warm refuge** on the far side of a crossing: an unstaffed warm room that anyone run low can reach without being fetched | Row 10 (K2 L258: "an unmanaged winter room always open"; K1 L330) | Phase 4 rows 107, 146-147 (L230, L302-303: the run-low robot at the hour of rest, nobody passing); Phase 7 row 30 (L268) | candidate; who keeps it warm is Phase 7's/the DCI's (Q-5) |
| 6 | **The reading room for the station's papers**, a warm room where the inherited methods are read and argued over, apart from the kept-cold holdings | Rows 4, 8, 10 and 6 all have a library at the remote site (K1 L26; K1 L164; K1 L330; R2 L26) — convergent | Phase 7 row 63 (L319: methods relearned from records; authority rests on documents and the sky); Phase 8 row 35 (L213: records handled in dry warm rooms, static) | candidate; what is shelved there is not written |
| 7 | **The robot-care rooms**, where the city's maintenance workers (about 1,856 at the flat national rate) look after residents' bodies | Row 8 (K1 L165: the polyclinic, paramedics on shift); row 1 (K2 L381: a care service as a standing local function) | Phase 4 rows 97, 109, 150 (L215, L232, L306); process A (an implied-but-unnamed place, entry 3 L1149-1151) | candidate; whether resident carers of each kind exist is unwritten (Phase 4 row 150) |
| 8 | **The plant room where warmth and charge are made**, with its keeper resting beside the machine she keeps | Row 9 (K2 L196: caretakers in a one-bed cabin beside the lift engine) | Phase 3 rows 76, 141 (L211, L327: warmth as the by-product of making charge; the machine's kind unwritten) | candidate, low; the supply's form is unwritten (spine row 44) |
| 9 | **The road's end, the loading ground** where the light months' hauls are unloaded and discards loaded out | Row 4 (K1 L50: a base yard for weekly delivery companies); row 8 (K1 L168) | Phase 3 handoff row 178 (L394: "the road's end at the city"); Phase 4 row 96 (L214) | candidate; provisional on the road (REQ-2 of Phase 4) |
| 10 | **The oldest plant building still in use**, older than the city, kept as working plant | Row 4 (K1 L60: 1930s stone rest houses predate the observatories); row 9 (K2 L198: old wooden houses still stand) | Phase 3 row 126 (L295); Phase 8 row 4 (L163) | candidate; unsited (Phase 3 row 125); **plant, never heritage** (`DR-28`, `DR-25`) |

### 2 · Physical things

| # | Candidate (Kunlun form) | Source rows and research lines | Pass row it attaches to | Standing |
|--:|---|---|---|---|
| 11 | **The log at each instrument**, a running record of who kept the series and what happened, written by the keepers themselves | Row 2 (R2 L194: the electronic logbook where an operator writes "User happy"); row 4 (K2 L22: every fill written into a log) — unconnected roots | Phase 8 row 36 (L214, candidate, RF-6 there); Phase 7 row 71 | candidate; strengthens an existing candidate, does not adopt it |
| 12 | **The draw log at the store**: each drawing from the store written down by the drawer | Row 4 (K2 L22, gas log on a clipboard at the front desk, per observatory) | Phase 3 row 142 (L328: the store's level as gauge); Phase 7 row 23 (L261: reading the store, keeper unwritten) | candidate; who reads it is Phase 7's |
| 13 | **The fault call**: the signal that wakes a relay keeper when something breaks before morning | Row 2 (R2 L194: the "beam-phone" and pager; R2 L198: the 2 a.m. call) | Phase 3 row 118 (L280: the relay's room awake only when something breaks); Phase 4 rows 113, 130 (L241, L276) | candidate |
| 14 | **Accumulation stakes**: a line of stakes that shows how much has landed and stayed | Row 9 (K1 L266: monthly stake surveys since 1991, UNVERIFIED there) | Spine row 11 (L138, the deposit unsized, REQ-6); Phase 3 row 60 (6-8 cm a year) | candidate; its source line is UNVERIFIED |
| 15 | **A fixed mark that measures how far the city has moved** on its ice, with posts in the firn under buildings | Row 10 (K2 L278: a GNSS station read remotely; K1 L345: borehole monitoring columns) | Phase 3 rows 60, 95, 127 (ice moves ~10 cm a year; buildings re-leveled); Phase 4 row 103 (L226) | candidate |
| 16 | **A carrying frame kept at the instruments' ring** for bringing a run-down resident back to warmth (not a vehicle: none is admitted) | Row 4 (K1 L52: the summit van "NOT equipped as an ambulance") | Phase 4 rows 107, 138 (L230, L289); Phase 7 row 30 (L268) | candidate |
| 17 | **The glove rack**: gloves of several weights kept at the cold rooms' doors, since the task decides the glove | Row 4 (K2 L22: cold-weather gear lent by the item) | Phase 8 row 56 (L254: "one day's work may need several"); Phase 4 row 81 (L199) | candidate, weak |
| 18 | **The care trade's own table of what is ordinary** for a body that lives in this cold, kept locally; no figure, rate or temperature written | Row 1 (K1 L504: "normal values at 3,600 m"; K2 L380: values "used in clinical practice") | Phase 4 rows 97-98, 109 (L215, L221, L232) | candidate; no number may be written (physiology L506-507 via Phase 4 L21-22) |
| 19 | **Sealed goods that arrive swollen**, packed lower down and opened at the summit's thin air | Row 5 (K1 L429: "Snack packets swell") | Phase 8 row 20 (L188: siligel by shipment); Phase 3 row 98 (L243: the crossing into warmth) | candidate; inference from a comparable (RF-4) |

### 3 · People as role-archetypes (no proper names)

| # | Candidate (Kunlun form) | Source rows and research lines | Pass row it attaches to | Standing |
|--:|---|---|---|---|
| 20 | **The cross-trained upkeep hand**, who clears, re-levels, mends and lays in, whatever the day needs: the commonest working figure | Row 4 (K1 L48: six cross-trained utilities staff); row 5 (K1 L429: "jacks of all trades") — unconnected roots | Phase 4 rows 106, 128 (L229, L274); Phase 7 row 9 (L238) | candidate (convergent); the general answer first |
| 21 | **The instrument-shop maker and mender** | Rows 6, 5, 2 (R1 L42; K1 L418; R1 L296) | Phase 7 row 4; Phase 8 row 42 | candidate (convergent) |
| 22 | **The keeper of the spares**, who knows where every part is in a city where a missing part waits for the road | Row 2 (R2 L198: two years to learn where everything is); row 5 (K1 L429: parts not available nearby) | Phase 4 row 102 (L225); Phase 8 row 38 (L216) | candidate |
| 23 | **The plant's keeper**, who rests beside the machine that makes the city's warmth | Row 9 (K2 L196) | Phase 3 row 141; Phase 4 row 113 | candidate, low (as candidate 8) |
| 24 | **The relay's fault-mender**, woken before morning | Row 2 (R2 L198); recovered from Phase 3 row 156 and Phase 4 row 130 (process A) | Phase 4 rows 113, 130 | candidate; confirms an existing role |
| 25 | **The haul crew of the light months**, who lay in the store and take the discards out | Row 4 (K1 L49-50); row 8 (K1 L168) | Phase 4 row 96 (L214); Phase 3 row 79 | candidate; provisional on the road |
| 26 | **The long-serving keeper** of one instrument across a span that may cover most of its record (not counted as the Elder position, which stays blank) | Row 3 (R1 L361, L393: long tenures); row 7 (R1 L153: 33 years) | Phase 7 row 64 (L320: no death forces a handover; inference) | candidate; inference; not written toward a T3 blank |

### 4 · Settings

| # | Candidate (Kunlun form) | Source rows and research lines | Pass row it attaches to | Standing |
|--:|---|---|---|---|
| 27 | **The handoff hour**: the clock time by which upkeep must leave an instrument ready for the watch, or undo its work and come back | Row 6 (R1 L44: the hard 4 p.m. stop) | Phase 4 row 85 (L203: several clocks by trade); Phase 3 row 77 | candidate |
| 28 | **The day crew and the watch who never meet** | Row 6 (R1 L44: "It's very rare that I'll actually see any of the people who make the mountain operate") | Phase 4 rows 113, 135 (L241, L281: divisions by clock) | candidate |
| 29 | **Quiet at all hours around the charging rooms**, if the city keeps several nights | Row 4 (K2 L22: "Residents are likely to be sleeping at all hours"); row 8 (K1 L190: a sign asks for quiet by day) — unconnected roots | Phase 4 row 83 (L201, one night or several unsettled, its Q-2); Phase 3 row 144 | candidate, **conditional** on Phase 4 Q-2 |
| 30 | **The over-the-shoulder handover**: an incoming keeper's first watch spent beside the outgoing one | Row 6 (R2 L28) | Phase 7 rows 60, 63 (L316, L319); Phase 8 row 50 | candidate |
| 31 | **The retrieval round**: a periodic sweep for dropped metal and parts before the snow takes them under | Row 4 (K1 L48: the monthly "magnet run") | Phase 3 rows 127, 143 (L296, L329: removal is all labor; the city forgets by snowfall); Phase 8 rows 38, 45 | candidate |
| 32 | **Two seasons of work**: the light months as building and upkeep season, the dark core as the watch; the changeover when the road opens | Row 2 (R1 L296, L319: six months running, six months maintenance and building) | Phase 3 rows 133-134, 139 (L309-310, L315) | comparable; supports Phase 3's candidate |
| 33 | **The keeper in her coat at the half-warm stop** (the setting of candidate 4) | Row 4 (K2 L23) | Phase 3 row 120 (L282: "the keepers put on their coats to go *in* to work") | candidate |
| 34 | **An instrument moved out of a building's glint**: a building's own reflected light spoiling the watch | Row 9 (K1 L263: the silver dome reflected starlight into exposures) | Phase 3 rows 78, 149 (L213, L335: the lid holds light thrown up) | candidate, conditional on the dark-and-quiet discipline (RF-3) |

**General-population check (`00b` L248-252):** the first candidate in each heading is the general one (the warm commons, the upkeep
hand, the crossing settings); the instrument-side candidates are scoped trades on top, never the city's texture (Phase 3 row 151;
Phase 4 row 190). **The theme is refracted, not restated:** none of the 34 is "an observatory"; the observatory, drill site, archive
and relay stay as the spec gives them (Phase 3 row 64).

## Nulls

| # | Pick | Heading or item | Why it offers nothing (result, not gap) |
|--:|---|---|---|
| 1 | #29 | An institute building for altitude medicine | Robot-care training is national and sited elsewhere (another location: not used; Phase 4 row 109); altitude costs a resident nothing (Phase 3 row 100) |
| 2 | #29 | Phlebotomy patients; coca; football at altitude; the city's festivals; the alcohol law | Human physiology (no human present, Phase 4 row 136); games, drink and festivals wait (`DR-140`); law waits (`DR-137` item 11) |
| 3 | #29 | Paid clinical services funding the institute | No price, fee or wage is written (`DR-3`; Phase 7 row 15) |
| 4 | #3 | The town's festivals, hockey and chimes customs, a local currency, a graduate union | `DR-140` (games, music, customs); `DR-3`; order and labor forms wait (Phase 7 row 108) |
| 5 | #3 | Visiting users' lodging in hotels | No transient human users; robot arrivals rest where everyone rests (Phase 4 row 133) |
| 6 | #4 | Ring, motto, measuring prank, hacks, the pub, the learning month | Symbol (`DR-8`); humor, games, drinking held (Phase 8 rows 71, 107); no school, schooling term zero (Phase 7 row 60); the note itself says not a university setting |
| 7 | #4 | Interconnected buildings | **Refused as a candidate:** enclosing the routes would remove the crossing, which Phase 4 row 91 makes the day's unit; and no layout exists (Phase 4 row 138) |
| 8 | #4 | The radome over the remote antenna | Built against weather the dome does not have (spec L103, L114 via Phase 3 row 58); the relay's physical form is shed (Phase 7 T4 L421) |
| 9 | #5 | Oxygen, acclimatization stop, medical screening, the visitor station | No breath and no altitude cost (Phase 3 rows 100, 102; Phase 8 row 61); no human visitor (Phase 4 row 136) |
| 10 | #5 | Meals, night lunches by form, signed meals, hot lunches driven up | No meal; robots do not eat (Phase 4 row 87). The night-lunch form's analog, booking warmth outside the made night, is an allocation rule: Phase 7's/the DCI's |
| 11 | #5 | Cooks relaying radio calls; two people per telescope; mandatory orientation; summit hours | Decision holders and rules are held for the DCI (Phase 7 rows 30, 57, 108-109); Q-6 |
| 12 | #5, #2 | Sacred sites, ceremonies, the naming program, hunting, snow day, the town festivals | Faith, holidays and language held (`DR-140`); Q-4 on naming |
| 13 | #5 | The construction camp; the room-darkening blinds | No separate camp written; the blinds rest on robot sleep needs not on my list (RF-1) |
| 14 | #24 | Stations stepped at four altitudes | **Divergence kept:** the summit is the town, flat, 2.7 m of relief (Phase 3 rows 59, 63) |
| 15 | #24 | The kitchen-wall rotation | Phase 7 row 22 records no roster or rota; a rota is an order form, not written here |
| 16 | #24 | The unmarked oldest tree; the open-gate day; the art competition; town festivals; water disputes | Custody rules are Phase 7's (Phase 7 row 26); robots meet a pull, not a gate (Phase 7 row 36); arts held (`DR-140`); the valley's disputes are another place's |
| 17 | #1 | The city base and the remote mountain; the shuttle | **Divergence kept:** residents live at the work, one level (Phase 3 row 63); no vehicle is admitted (Phase 4 row 138) |
| 18 | #1 | Dark-sky laws, the science tea, the region's festivals and spiritual seekers, astrotourism | Law waits (DCI); a shared occasion around consumables waits (Phase 4 row 88); faith and holidays wait; no human tourism |
| 19 | #2 | The three-level system (summit, mid-level, town) | As null 17 |
| 20 | #2 | Staggered half-hour lunch slots | An allocation form: Phase 7's |
| 21 | #6 | Hyperbaric chambers, oxygenated building, oxygen seats, copilots, the 8-on 6-off rotation | No breath, no altitude cost; no vehicle; no rotation: residents live here (Phase 4 rows 133, 138) |
| 22 | #6 | Pool, sauna, football, fun runs, the strike slogan, the Earth ritual, the canal-cleaning duty | Water need unwritten (spine row 6); games, slang, faith held (`DR-140`); labor and duty forms wait (DCI) |
| 23 | #6 | The canal-cleaning sanction of cutting water and electricity | **Refused by the pass's own pricing:** withholding warmth or charge is bodily harm here, never a sanction (Phase 7 rows 85-86) |
| 24 | #22 | The cemetery, the massacre, the anniversary, the heritage campaign | Death, monuments, histories wait (`DR-148`, `DR-149`, `DR-16`) |
| 25 | #22 | The walker on the blocked road | Rests on a road length and closure no line gives (Phase 7 row 40, REQ-1 there); RF-2 |
| 26 | #22, #23 | The exhibition room; the museum of antique instruments | Not a candidate: would read the station's plant as heritage (`DR-25`, `DR-28`; spine CF-6); Q-2 |
| 27 | #23 | Cladding, anchoring cables, water by melt and helicopter, the tariff and its rules, weddings, guides' blessings | No rock (frame RF-17 via Phase 3 row 59); water need unwritten; prices and rules held; faith and holidays wait |
| 28 | all | Any sub-location (a quarter, a district) | `DR-4`: delegation unavailable; none invented (entry 3 L1180-1185) |

## Searches run

none. Count: **0 of 10.** The four research files answered every catalog question this unit asked; no fact needed a search to be
written. WebSearch was not refused; it was not called.

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 1 | **Phase 10** | Stage 10B: the 34 candidates above, under the four headings, with their attachments; none adopted | Catalog candidates |
| 2 | **Phase 10** | Convergent candidates to weigh first: the warm commons (1), the instrument shop (2, 21), the cross-trained upkeep hand (20), the log (11), quiet at all hours (29, conditional) | Candidates 1, 2, 11, 20, 21, 29 |
| 3 | **Phase 10** | Open the spec's Notable Locations (L213-216) before writing: the datasheet's "altitude medical infrastructure" differs from the live pass (DS-1) | DS-1; REQ-2 |
| 4 | **Phase 10** | Confirm the pick-number mapping against the candidate list (Q-1) | Canon opened |
| 5 | **Phase 10** | The places earlier phases handed to Phase 10 that the picks did not touch: the observatory, drill site, archive, relay (spec-given); the buried layer; the go/no-go point on Hwy 37; the shared outpost at Mountain Pass Airport; the chamber room (provisional); the burial ground (form reserved, `DR-149`). This unit adds nothing to them | Phase 3 row 178; Phase 7 row 136; Phase 8 row 130 |
| 6 | **Step 5** | Check the candidates against the city's own culture material, last and as a check only | all |
| 7 | **Step 7** | Gate 3: no later file adopts a refused item here (an enclosed route, a utility cut-off as sanction, a display of inherited instruments as heritage, a sub-location) | Nulls 7, 23, 26, 28 |

## Questions for the developer, reserved findings, requests

| # | Question | Recommended answer (PROVISIONAL) |
|--:|---|---|
| Q-1 | Are #1-#4 the `Kunlun` unit's Picks 1-4 and #5-#29 the `Kunlun_K01` unit's, as their headings show? | Yes; Stage 10B to confirm against the candidate list |
| Q-2 | Two unconnected picks keep a room of their own old instruments (#22, #23). Does Kunlun keep one? | No; leave "none is sited here": it would read inherited plant as heritage (`DR-25`, `DR-28`) |
| Q-3 | Where does a mixed human-and-robot party part on the way in? The real mid-level stop (#5) is a comparable | Leave unsited (Phase 3 row 114); a Phase 5 or developer matter |
| Q-4 | Do the keepers name what their instruments find, in the national language (#2's naming program)? | Hold for the cultural synthesis (words, `DR-140`) |
| Q-5 | The always-open warm refuge (candidate 5): a place only, or does it pre-empt Phase 7's unwritten fetch? | A place only; who keeps it warm and who checks it waits for the DCI |
| Q-6 | Is there a night desk at the warm commons that relays calls (#5's cooks)? | Hold; a decision holder, unwritten by ruling (Phase 7 row 139) |
| Q-7 | Should Stage 10B give any of these places proper names, or leave them described? | Leave described; the developer names them |

| # | Reserved finding |
|--:|---|
| RF-1 | Darkened charging rooms under the midnight sun (#5's blinds): rests on whether a robot's rest needs dark, which no line on my list gives. Held |
| RF-2 | The overland walker in the dark (#22): needs the road's length and the closure's span (REQ-1 of Phase 7). Held |
| RF-3 | A building's glint spoiling the watch (candidate 34): conditional on the dark-and-quiet discipline, which is a Phase 7 form |
| RF-4 | Swollen sealed goods (candidate 19): inference from one comparable; the siligel container is unwritten |
| RF-5 | Shared roots counted once: #1 and #2 share the national lab (it runs the Arizona summit and a Maunakea telescope: R1 L25); #2 and #5 share the Maunakea mid-level (the same Hale Pōhaku rules at R2 L130 and K2 L22). Convergence claims above use only unconnected pairs |

| # | Request |
|--:|---|
| REQ-1 | The candidate list for Stage 10B, to check tiers and numbering (Q-1) |
| REQ-2 | The spec's Notable Locations lines (L213-216) for Stage 10B (DS-1) |
| REQ-3 | The developer's concept art, if any, before any built form is named (Phase 3 Q-2, entry 6 L408) |

---

*Note on the PROOF blocks: the block for entry 10 comes first because its LMID line carries a demonym and must be followed by an
EXEMPT line; the other blocks follow in list order, so nothing comes after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 454
L1: # Kunlun: Inspiration place research, Round 1
LMID: - **A Hua He Inoa** ("calling forth a name"): an 'Imiloa program, with UH Hilo's Hawaiian-language college, giving Hawaiian names to discoveries made from Hawai'i observatories. It started after a 2017 approach to the Kahu Kū Mauna advisory council. Names include **Pōwehi** (the first imaged black hole) and **'Oumuamua**; students also named an instrument "Wenaokeao" (2024). **UNVERIFIED** — snippets (maunakeaobservatories.org, hilo.hawaii.edu, mauinow.com), not opened.
LLAST: **American English check:** scanned for British variants after Pick 4; the only hits were the three "Theatre" proper nouns, now Americanized. Remaining "-ised" matches are ordinary American words (revised, raised, televised).
QUOTE: where many fundamental parts and pieces are fabricated and repaired for the proper operation of the telescopes.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_10.md
LRANGE: FULL
LINES: 24
L1: # Kunlun — Datasheet · Phase 10 (Catalog)
LMID: | Calethina — the narrow, admissible fact | Her fabrication-synthesis chamber's build chain names **"engineering at Kunlun (Mirny subnet)"** as one of nine stages across eight locations and six subnets. This single stage is Second-Interwar-era (her construction happened during the Second Interwar) | `Characters/Dolls/Calethina/README.md` L58 |
LLAST: established character, border-adjacency texture — this phase's actual content.
QUOTE: Both explicit placeholders, neither finalized

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2752
LINES: 91
L1: # Step 4 — Write the phases
LMID: > | | |
LLAST: > to go check whether it was correctly refused or simply missed. **A pass may not proceed to Step 5 with a
QUOTE: The violation is usually the gameplay.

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

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-26,81,96,149-400,408
LINES: 281
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: | 109 | **What they are doing: upkeep, not the eyepiece.** About 58 in 100 residents are not in astronomy (row 69), and the baseline keeps the city running. So what a newcomer sees first, in the light months, is the upkeep season. *Candidates for the visible named trades:* clearing what lands, frost cleared from optics as a daily task, antennas tended, foundations re-leveled and lifted, running parts tended and stores laid in, all in short outdoor bouts | Phase 2 row 109; am. rows 176–180; Step 3 rows 3, 42, 47–48, 73, 75; spine rows 9, 11 | Proposed; candidate | A38, B176, C312 |
LLAST: | Q-2 | The concept-art folder is empty. Should the developer's own images or notes be added before Phase 10 names places? | Yes, if any exist. Until then, every built form stays a candidate | C Q-204 |
QUOTE: **Warmth marks rest, and cold marks duty.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-26,84,179-415
LINES: 264
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 137 | *The faith-and-pilgrimage sector (15%) and the altitude-legacy medical and facility maintenance sector (10%)* | **Not written as days:** the first's content waits (`DR-140`); the second is held from in-run use, a share only (am. row 195) | §22 L2264, L2314–2317 | held | A (unnumbered row after its 107) |
LLAST: 
QUOTE: Every resident's day bends toward getting back into warmth to charge, and for most of the year the clock, not the light, says when.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 1-22,100,164,220-456
LINES: 261
L1: # Kunlun — ULM Step 4, Phase 7: order
LMID: | 70 | **Third order.** (1) The cold teaches conduct, so the city needs few teachers of conduct. (2) So its teaching is all of work, passed beside a keeper. (3) So a robot who learns the conduct but not the work has nothing left to fail at: she is safe and unplaced. The failure mode for the unlearned is not exclusion but having no slot (Phase 4 row 148) | rows 65–68 | inference | C253 |
LLAST: 
QUOTE: Places to name, no names written

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md
LRANGE: 1-32,82,85,89-90,98,148-428
LINES: 318
L1: # Kunlun — ULM Step 4, Phase 8: making
LMID: | 66 | **Outdoors, motion is cheap and stillness is dear.** Working makes the heat that keeps cells and joints in range; stopping is the dangerous act (cold L87–104; sheet L40–43); weather never stops an outdoor activity (spec L103, L114 via Step 1 row 42). **So any outdoor pastime is done moving, in short bouts, or as a short, paid stop;** any that needs standing still is paid from her own reserve. A condition for the synthesis (RF-16); no sport is written | cold L87–104; sheet L40–43; Step 1 row 42 | canon; candidate | A-49; B-180; C-248 |
LLAST: 
QUOTE: **92 · This place's making is organized around: MATTER MENDED, RECORD MADE.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 320
L1: # Kunlun: Inspiration place research, Round 2
LMID: - **Kitt Peak summit life after the 2022 fire** (which dorms were rebuilt, current summit staffing): not searched further this round; Round 1's snippet-only fire details remain UNVERIFIED.
LLAST: **American English check:** scanned after Pick 4. The only hits were two "Theatre" spellings (Kahilu Theatre). Both are Americanized with a note. The remaining "-ised/-ising" matches are ordinary American words (raised, televised, improvised, advertising).
QUOTE: QUIET PLEASE: Residents are likely to be sleeping at all hours.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K01_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 586
L1: # Kunlun_K01 — Inspiration place research, Round 1
LMID: 
LLAST: Finished 2026-11-29.
QUOTE: and run a **monthly "magnet run"** to pull metal debris off the road.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K01_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 469
L1: # Kunlun_K01 — Inspiration place research, Round 2
LMID: 2. `"Chacaltaya" 70 años laboratorio física cósmica 2022 aniversario acto UMSA homenaje Lattes Escobar` (extended) → found.
LLAST: Finished 2026-11-29.
QUOTE: **Caretakers slept in a one-bed cabin beside the lift engine**
