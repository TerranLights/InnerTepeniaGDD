# Reader C — Kunlun, ULM Step 2 amendment, Stage B1, G7 group 6 (Kunlun_K15, Kunlun_K16)

## 0 · Reading log
- Output file created first (Write). Reading list file read with Read: 6 entries, matching the brief's §0 item 3 (no disagreement).
- Entry 1 `00_RUNBOOK.md` :: 2540-2568 (29 lines, one Read) and 2614-2624 (11 lines, one Read). Admitted set 40 lines; middle = 20th = L2559. First L2540 "# Step 2 — Build the spine"; middle L2559 "> other quarantined them. **Never report ..."; last L2624 "it.**". DONE.
- Entry 2 `02_Generators_Capability_and_Symbols.md` :: 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66); four Reads, one per span. Admitted set 223 lines; middle = 112th = L379. First L106 "# 2. The generator stack"; middle L379 "A location's function is what it is *for*. ..." (corrected by sed -n '379p'; first noted wrongly as L380's text); last L636 is blank (sed -n '636p' prints an empty line). DONE.
- Entry 3 `02_Spine.md` FULL. `wc -l` = 762 (the Read display said 763: phantom final line). The Read tool refused one Read for size (42,029 tokens), so read in two consecutive Reads: 1-385 and 386-762 (offset 386, limit 377), together exactly the file. First L1 "# Kunlun — ULM Step 2: the spine ..."; middle = 381st = L381 "     conditions their work needs.** On the cost-dominant ..." (sed checked); last L762 "| SP-24 | **The EXEMPT mark on entry 10's ..." (sed checked). DONE.
- Entry 4 `02.1_G7_Unit_Kunlun_K15.md` :: 61-455 (395 lines). One Read of the whole span refused for size (40,196 tokens); a Read of 61-260 also refused (29,904 tokens). Reading in consecutive Reads covering exactly 61-455: part 1 = 61-180 (done; first L61 "## Claims tested"); part 2 = 181-320 (done); part 3 = 321-455 (done). Admitted set 395 lines; middle = 198th = L258 "- Every food item (the Athos fasts, ..."; last L455 "---". DONE (first, middle and last checked with sed -n).
- Entry 5 `02.1_G7_Unit_Kunlun_K16.md` :: 67-316 (250 lines). After entry 4's two refusals, read in two consecutive Reads without first trying one whole Read: 67-186 and 187-316, together exactly the span. Admitted set 250 lines; middle = 125th = L191, which is blank; first L67 "## Claims tested"; last L316 "---". DONE (first, middle and last checked with sed -n; L191 prints empty).
- Entry 6 `DEVELOPER_RULINGS_LOG.md` :: 2095-2121 (27 lines, one Read). Middle = 14th = L2108 "| | |"; first L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1 ..."; last L2121 "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED ..." (sed checked). DONE.
- All 6 entries read; nothing outside the admitted spans opened. The graph hook fired on Read calls (a staleness notice preferring a graph query); disregarded under `DR-145` item 2 with `DR-6`.
- Working notes: the picks in this group. K15: #80, #86, #87, #88, #89, #90. K16: #77, #92, #93. No line in either unit file links a K15 pick with a K16 pick.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 (two consecutive Reads, the tool refusing one for size) | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K15.md` | 61–455 (395 lines; three consecutive Reads after two refusals for size) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K16.md` | 67–316 (250 lines; two consecutive Reads) | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

The list file and the brief agree (6 entries, same spans). Lines naming other locations (in the rulings span and the unit files' sensitive-history
notes) were read as national canon or method only; nothing about another location is carried. The real station's operator is never a cause
(`DR-19`). The unit profiles' provenance tables were not opened (they are outside the admitted spans).

**Generators used:** **G7** only (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at spine
L88; the contract itself is not on this list and was not opened), read through the two unit profiles of group 6, with the spine's G2, G3,
G4, G5 and G8 rows used only as the frame each contribution bears on. No research was done.

**Pick key (all real-world; named only as G7 list entries):** K15: #80 Mount Athos (real-world) · #86 Grande Chartreuse (real-world) ·
#87 Nyepi, Bali (real-world) · #88 Rohatsu sesshin (real-world tradition) · #89 Surtsey, with its support island (real-world) · #90 Ilha da
Queimada Grande (real-world). K16: #77 Stellafane (real-world) · #92 Jet Propulsion Laboratory and its Deep Space Network (real-world) ·
#93 Lockheed Skunk Works (real-world; working culture only).

---

## Group G7 profile by quadrant

*Standing is copied from the unit rows. "Merged" rows carry every unit row that gives the same mechanism. A contribution resting on an
UNVERIFIED research line is marked so. Nothing here is promoted. Spine rows are written "row N".*

### STRENGTH

| # | Contribution to Kunlun | Standing | Unit rows (research lines) | Spine rows, and how |
|--:|---|---|---|---|
| 201 | A closed place supplies from inside the competence an open place would call in: no human can work inside Kunlun, so every repair, rescue and service inside is done by residents (or by robots from elsewhere, which no admitted line writes), taken up as one's own duty, not hired. | contribution (carried to the 2nd order) | K15 row 7 (R1 L30, L80; R2 L61) | row 9 ADDS · row 14 SUPPORTS · row 43 NARROWS (never an outside human) |
| 202 | What is kept out lets the ground keep its own course: no human comes at the height, so the human marks in the ground's ledger are the early humans' own (`DR-147` item 2(b), (d)). Pointer only; no mechanism, rite, layout or monument. | contribution; 3rd step inference | K15 row 8 (R1 L74) | row 1 SUPPORTS · bears on `DR-148`, `DR-149` as a pointer |
| 203 | A closed core with an outer place that carries contact and supply, so the core keeps its purpose. Whether the shared outpost carries either is not written. | candidate, provisional | K15 row 15 (R1 L142, L152; R2 L120) | rows 32, 56, 58 ADD a candidate form · row 18 SUPPORTS |
| 204 | A closed core kept by an outward-facing few the community assigns itself, by its own decision, with the house's purpose capping the outward trade: a real form of a community that "mandates itself". | candidate, not adopted; conditional on §22 at its source | K15 row 16 (R1 L146, L168, L170, L171; R2 L120, L133, L158) | row 43 ADDS · row 17 ADDS · CF-4, list (b) NARROWS |
| 205 | A bounded territory with few entrances is cheap to keep closed: Kunlun's way in runs through the one neighbor on Hwy 37, a single gate. | contribution | K15 row 17 (R1 L142; R2 L120) | row 32 SUPPORTS · row 44 bears on it (where an inflow could be known) |
| 206 | A whole population can stop together, for a set span, and the stop is real; at Kunlun the stop is native (every resident recharges overnight, frame AS-9) and only its timing is agreed. | contribution | K15 row 21 (R1 L233, L235, L246, L248) | row 10 SUPPORTS and NARROWS |
| 207 | A span with no natural divisions is held by a kept schedule and named timekeepers. The sleepless form does not transfer. | contribution | K15 row 27 (R1 L315, L337; R2 L287) | row 10 SUPPORTS, ADDS named timekeepers |
| 208 | A community fixes its own period of concentrated work by its own date, whatever the sky does. Gives no darkness precedent. | contribution | K15 row 28 (R1 L304, L315, L318, L333, L337; R2 L287, L310) | row 10 SUPPORTS · CF-2 ADDS (a held form) |
| 209 | A still, closed place keeps an unbroken record with almost no keepers, trustworthy by what did not enter it. Divergence stated: that place keeps by exclusion under law; Kunlun keeps by cold, a city standing on the site it keeps. | contribution; one root with G3 on row 14 | K15 row 34 (R1 L387, L397, L401, L406, L428; R2 L349) | rows 1, 37, 55 SUPPORTS · row 14 SUPPORTS, counted once with G3 |
| 210 | A closed place costs every entrant except the population it is open to; Kunlun charges its residents nothing for the altitude. | contribution | K15 row 39 (R1 L492) | row 3 SUPPORTS |
| 211 | Stated as divergence: the real installation's keepers left and it is visited; Kunlun's keepers live at their instruments. | contribution (divergence) | K15 row 40 (R1 L491; R2 L415, L425) | row 14 SUPPORTS · row 24 NARROWS (precision kept by residence) |
| 212 | Standing earned by making the instrument, judged by a physical test; the city already holds the test bench, a sky that does not misreport itself. | contribution; 3rd step inference | K16 row 4 (R1 L19, L50, L92, L99, L121) | row 14 ADDS · row 1 SUPPORTS · row 21 ADDS (tested work as a second authority) · list (d) ADDS |
| 213 | Instrument-makers formed by making, outside any school: a precision craft relearned from print with kits and books, then taught in a class. A capacity, not a written fact of the city. | candidate only | K16 row 5 (R1 L35, L37, L50, L90–91; R2 L23) | rows 25, 61, list (d) ADD · row 59's capacity half ADDS · row 21 SUPPORTS |
| 214 | Free time becomes a craft that feeds the trade, forming the function's future practitioners outside any school (on `DR-147` item 1's 43.6% free; basis unstated). | contribution; 3rd step inference; conditional on §22 | K16 row 6 (R1 L35, L89, L91; R2 L66) | row 19 ADDS · row 48 ADDS a candidate only · row 40, list (d) ADD |
| 215 | Builds the instruments and talks to what it builds: restates G3. | counts once with G3 | K16 row 18 (R1 L174, L194, L202) | rows 14, 24 SUPPORT, one root |
| 216 | A shared link others route through, wanted by more users than it has hours. Whether Kunlun's relay has several users is unwritten. | conditional | K16 row 19 (R1 L174, L194, L196) | row 14 SUPPORTS, ADDS · row 28 SUPPORTS · row 47 ADDS a question (who allocates) |
| 217 | A small group builds for others on proven parts, new in one thing at a time; the inherited instrument set is the proven hardware. | contribution; steps 2–3 inference | K16 row 31 (R1 L341, L344, L376) | rows 14, 20, 22 SUPPORT |
| 218 | Practitioners formed on the work, without a degree; standing earned by building. | contribution; row 61 a candidate only | K16 row 32 (R1 L345, L369) | rows 25, 61, list (d) ADD |

*No two units give the same strength mechanism: the units' strengths fall on different objects. Does not apply: none. Held: K15 row 22
(the shared rest darkening the city's own sky; Step 3).*

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows (research lines) | Spine rows, and how |
|--:|---|---|---|---|
| 219 | **Merged.** A text or a written rule does not carry a practice without someone who already does it: a text is read inside a living teacher's practice (what the founding lacked is the voice, not the text); a written rule is what an institution makes after losing its practitioners, and it then governs by compliance; rules adopted by people who never did the work turn into paperwork. | contributions; K15 row 29 placement split (K15 Q-9); 3rd steps inference | K15 row 29 (R1 L314, L315, L334; R2 L310) · K16 row 21 (R2 L225) · K16 row 33 (R1 L346, L376, L390) | row 21 SUPPORTS (its characteristic failure gets a real mechanism) · row 59 SUPPORTS · row 59's capacity half ADDS and NARROWS (K15) · list (d) ADDS · spine row 65 ADDS a negative case (K16) |
| 220 | **Merged.** Renewal is by forming arrivals, bounded by those who can form them: a forming stage around an elder, needing a living practitioner who arrives with the group (which Kunlun's founding lacked); a class whose capacity, not demand, bounds renewal. The aging form of the problem does not apply (lifespans reserved, frame RF-4). | contributions; K15 row 9 placement split (K15 Q-2) | K15 row 9 (R1 L39, L40; R2 L24, L35) · K16 row 8 (R1 L51, L53, L58, L118, L121; R2 L23, L66) | row 40 SUPPORTS and NARROWS (renewal by arrival and forming) · row 35 SUPPORTS (K15) · rows 21, 59 NARROWS (K15) · rows 25, 61 SUPPORT, row 59's capacity half SUPPORTS (K16) |
| 221 | The closure has no porous category for humans: the labor population that carries a closed place's upkeep elsewhere is the one Kunlun cannot host, so the keepers are the payers. | contribution; 3rd step provisional; leans on UNVERIFIED R1 L46, L47, R2 L27 | K15 row 10 (R1 L46, L47; R2 L29, L30, L38) | row 43 NARROWS · rows 15, 56, 58 SUPPORTS |
| 222 | The place cannot be seen; any account of it given to humans is given outside it. The other half (refusing news) contradicts a relay and is not carried. | contribution | K15 row 18 (R1 L136, L152, L160; R2 L132) | row 58 SUPPORTS, ADDS (the account lies outside) · row 18, CF-9: the news rule CONTRADICTS, not carried |
| 223 | A closed place is known outside by story, made where no one can check it. | contribution | K15 row 43 (R1 L501, L520) | row 58 ADDS · row 32 ADDS (what the city sends out is the only check) |
| 224 | While everyone stops, nobody answers but the exempt; a recharge cut short happens when fewest are awake. | contribution | K15 row 23 (R1 L232, L246, L247; R2 L213) | rows 8, 17 SUPPORT |
| 225 | The stop cannot be total: an exemption list names what may not stop, and the exemptions leak. At Kunlun: contact and the warmth-and-charge supply. | contribution; the facilities list is UNVERIFIED (R2 L240) | K15 row 24 (R1 L236, L246; R2 L240) | row 18, spine RF-13 SUPPORTS · row 8 ADDS |
| 226 | Every need comes from outside, by way of the inhabited neighbor; the pick supports the dependency's shape, never its size. | contribution | K15 row 35 (R1 L393, L413, L414; R2 L349, L350) | row 56 SUPPORTS · rows 7, 15 SUPPORT · list (c) · row 44 unanswered |
| 227 | A single lifeline mendable only in one season; at Kunlun the cheap outdoor season is the light half while demand peaks in the dark. No Kunlun line says Hwy 37 needs seasonal repair. | candidate; placement split (K15 Q-11) | K15 row 36 (R2 L351, L352) | row 30, list (c) ADD (provisional) · rows 7, 56 SUPPORT |
| 228 | The installation's own keepers were the main threat to what the closure protects; in a place that sheds nothing the change is permanent. | contribution | K15 row 41 (R1 L494; R2 L415) | row 1, spine RF-7 ADD · supports 241 |
| 229 | What lies still can be lost by being taken, through those admitted. Nothing written says anything is taken from Kunlun. | candidate | K15 row 42 (R1 L518; R2 L415) | row 55 NARROWS (candidate) · row 47 ADDS a question |
| 230 | A keeping place run for decades without a plan of its own, ruled by an overlapping authority's rules; only the shape carries (law waits for the DCI). | contribution | K15 row 44 (R1 L482; R2 L416) | row 47 SUPPORTS · list (b) bears on it |
| 231 | No retreat from the cold, and the cold season is the observing season. Divergence: the pick's observing peak is in summer and its modern answer is to leave; only its older answer (stay, someone keeps the fire) is open to Kunlun. | contribution | K16 row 7 (R1 L56, L58, L59; R2 L33–34, L46) | CF-2 SUPPORTS (by contrast; the dark-season observing is Kunlun's own) · rows 4, 8 SUPPORT |
| 232 | A practice held by a person leaves with her; her record stays. At Kunlun the loss route is departure, not death. | contribution; 3rd step inference | K16 row 9 (R1 L38, L114, L118; R2 L64) | row 21, CF-5 SUPPORT · row 35 NARROWS |
| 233 | A national service held on another's order can be withdrawn: withdrawal from above, beside the spine's lapse from within. Shedding staff and light-time delay do not transfer. | conditional; none placed until §22 at its source | K16 row 20 (R1 L179, L181, L191, L253; R2 L197, L227) | CF-4, row 13, list (b) NARROW · row 56 SUPPORTS |
| 234 | Building for others and never seeing it run: no word comes back from use, so design competence is at risk. | contribution; quadrant unsettled (deficit or tolerance; K16 Q-10 recommends deficit) | K16 row 34 (R1 L341, L370, L376) | row 14, CF-9 NARROW · row 32 ADDS (word back as an inflow) |

*Does not apply: K15 row 30 (no darkness precedent). Parts inside K16 row 8 (the aging form) and K16 row 20 (layoffs; light-time).*

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows (research lines) | Spine rows, and how |
|--:|---|---|---|---|
| 235 | **Merged.** Upkeep of instruments and the places around them is a named, visible duty of those who use them (a monk's 04:00 weather reading, "one more obedience"; scheduled work parties; record keeping counted toward membership). The split in which admitted outsiders keep the paths cannot form at Kunlun. | contributions; candidate forms, not adopted (K16) | K15 row 12 (R1 L43; R2 L60, L61) · K16 row 10 (R1 L44, L50, L57, L102, L121; R2 L33, L46, L101) | row 9 SUPPORTS · row 22 SUPPORTS (K16) · list (e) NARROWS toward named and visible · row 43: ADDS a candidate form (K15); left standing at city scale (K16) |
| 236 | **Merged.** Warmth paid per cell or per building is visible to its payer (each cell's own stove; the member who walks up early to light the stove). At Kunlun the warmth comes from beyond the site, so row 8's invisibility is the form the cost takes there, not a property of every warmth cost. And a night broken on purpose by all together is a second form for the made night. | contribution (K15; label split settled, K15 Q-6); building-scale candidate only (K16) | K15 row 19 (R1 L142, L168, L169, L170) · K16 row 10 (R1 L102; R2 L46) · K16 row 7 (R2 L46) | row 8 NARROWS · row 43 NARROWS (K15); left standing at city scale (K16) · row 10, spine RF-13 ADD (K15) |
| 237 | A place whose time is its own must keep it and translate it at every contact; a sunset-anchored count cannot run at Kunlun. | contribution; clock tables and two wall clocks UNVERIFIED (R2 L68) | K15 row 11 (R1 L78; R2 L68) | row 10 SUPPORTS, ADDS a translation cost · row 4 NARROWS · spine RF-13 ADDS |
| 238 | **Merged.** Contact through a shared rest takes one of three real forms: a named, rostered waking few; interval upkeep where no one lives; or handover to another node (which needs a node elsewhere, a relation no admitted line names). | K15 row 25 contribution · K15 row 45 provisional · K16 row 22 contribution, form conditional on the relay being one node of several | K15 row 25 (R1 L232, L233, L235, L236; R2 L237, L238, L240) · K15 row 45 (R1 L491; R2 L415, L425) · K16 row 22 (R1 L198; R2 L160, L188, L192) | row 10 SUPPORTS, ADDS a named crew · row 18, spine RF-13: SUPPORTS for the watched form (K15 row 25), NARROWS to a conditional (K15 row 45, K16 row 22) · spine REQ-9, Q-6 ADD forms · row 43 NARROWS (the real case names its payer) |
| 239 | A written list of what may never lapse, and a regular check-in that makes a private exposure visible. Kin: K15 row 24 (the exemption list, as a deficit). | contribution; 3rd step inference | K16 row 26 (R2 L179, L192, L203) | rows 8–9 ADD a practice · row 12 NARROWS (inference, provisional on frame Q-5) |
| 240 | **Merged.** The place and instruments of the season's work must be made ready first; at Kunlun the making and mending would fall in the light months, the polar night holding the observing. | K15 row 31 contribution · K16 row 12 offered only, not adopted | K15 row 31 (R1 L328, L333; R2 L288, L289, L312) · K16 row 12 (R1 L56, L58; R2 L33–34) | rows 9, 22 SUPPORT, ADD (K15) · row 40 SUPPORTS (K15) · CF-2: resemblance only (K15); ADDS the second half of the year, offered (K16) · rows 9, 12 NARROW (K16) |
| 241 | **Merged.** What the city sets down on its own ground stays, and removing it is continuing, deliberate work, paid long after the work that made it: a standing cost on its own object (the city's leavings, not the snow). | contributions; K15 row 37's wider form (heat and exhaust on the observing air) is inference, to Step 3; parts of K16 row 25's record UNVERIFIED, not leaned on | K15 row 37 (R1 L401, L402, L406, L426, L427; R2 L349, L350) · K16 row 25 (R2 L222) | row 1's other face, row 11, spine Q-3 ADD · spine RF-7 SUPPORTS · row 43 NARROWS (K15) · named axis SUPPORTS (K15) |
| 242 | **Merged.** A kept record hides its own loss: a slow decline falls within the noise of the record meant to show it; a record kept by count shows its gaps only against the calendar, and the keepers misstate them. | contributions; K15 row 46 second ground UNVERIFIED (R1 L500) | K15 row 46 (R1 L499) · K16 row 14 (R1 L19; R2 L24) | rows 54–55 SUPPORT · row 17 SUPPORTS (K16) · named axis SUPPORTS (K16) |
| 243 | A sole keep at one site is backed up elsewhere, and the copy has its own upkeep. Whether Kunlun's sky and ice records are copied is not written. | contribution; placement split (K15 Q-14) | K15 row 47 (R1 L507; R2 L415, L424) | row 13 SUPPORTS · row 17 ADDS a question |
| 244 | Keeping the dark: at Kunlun the nearest disturbance to its sky is the city itself (warm interior, lights, activity), so keeping them from the instruments is a cost of the function. The rules are policy (Phase 7). | contribution, provisional (K16 Q-2); K15 holds the same object as candidates (see 252, conflict 270) | K16 row 11 (R1 L93, L102, L106, L108, L118) | row 2's (3) NARROWS · CF-2 ADDS · rows 26, 39 ADD |
| 245 | The site's own work interferes with its instruments; at Kunlun separation would be inside the city or by season. | contribution; 3rd step inference | K16 row 27 (R2 L183) | row 39 ADDS · row 49 ADDS a reason a layout matters |
| 246 | An observers' calendar keyed to the moon, beside the clock-night. Whether the moon gives a visible rhythm through the polar night is unwritten. | candidate only | K16 row 13 (R1 L56, L59; R2 L33) | row 10 ADDS a candidate · row 57 left standing |
| 247 | A station paid for from outside keeps its own reserve and rehearses losing a node; no rate, size or kind of reserve is written. | contribution; 3rd step inference | K16 row 23 (R1 L209; R2 L160, L179, L180, L192, L194, L203) | row 56 SUPPORTS · row 7 SUPPORTS, ADDS · row 8 ADDS · row 18 SUPPORTS · list (c) ADDS |
| 248 | Provision around the clock for those on another clock: the supply serves more than one schedule. | contribution, provisional | K16 row 24 (R1 L214; R2 L170, L172) | row 8 ADDS · row 10 SUPPORTS |
| 249 | Teaching the practice to every newcomer, and keeping the group small: a continuity cost of the practice beside row 17's continuity of the record. | contribution; 3rd step inference | K16 row 35 (R1 L320, L345, L346, L376; R2 L290) | row 17 ADDS · row 40 SUPPORTS · row 35 ADDS a G7 ground · row 21's (3) NARROWS |

*Does not apply: K15 row 13 (holding the boundary against humans costs Kunlun nothing; physics holds it, lethally, `DR-147` item 2; stated
as divergence, K15 Q-4) and K15 row 32 (the sleepless core; contradicts the overnight recharge). K16: none whole.*

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows (research lines) | Spine rows, and how |
|--:|---|---|---|---|
| 250 | **Merged.** Keeping a clock other than the shared one is unforbidden and handled without punishment; the keeper pays alone (rest taken alone, isolation, adaptation the majority does not see), and it reads as her own choice or a feature of the job. | contributions; K15 row 26 leans on UNVERIFIED R2 L212; K16 row 28's 3rd step provisional on frame Q-5 | K15 row 26 (R2 L212, L219, L220, L221, L239, L243, L244) · K16 row 28 (R1 L214; R2 L176, L219) | row 10's (3) SUPPORTS · spine RF-13 SUPPORTS, ADDS · row 27, list (a) ADD · rows 41, 42 ADD (K15) |
| 251 | **Merged.** The outdoor stillness the work does not require is chosen, and its cost reads as choice or as honor: the harshest edge permitted and admired; optional extra stillness, the extreme honored and the dropout read as personal failure; the eye brought indoors, so standing still outside becomes optional. At Kunlun forgoing rest costs charge, and the sleepless form is not carried. | contributions, provisional on frame Q-5; K15 row 33 split (K15 Q-10); K16 row 15 conditional on a layout | K15 row 14 (R2 L22, L23, L24, L66; R1 L77) · K15 row 33 (R1 L314, L329, L336; R2 L287, L288) · K16 row 15 (R1 L42, L98; R2 L89) | row 12, CF-3 SUPPORT and NARROW (K15: choice or honored hardship; K16: the shadow attaches to the unrequired watch) · row 8 NARROWS (K15) · row 27, list (a) ADD |
| 252 | **Same object, standings differ.** Residents' unforbidden activity near the instruments (noise, near-use, moving and working there in the dark season), whose cost lands on the record or the observers, not on the one who does it. | K15 rows 20, 48: **held**, not written as contributions · K16 row 16: **provisional, held uncounted** in any shape recount | K15 row 20 (R1 L161, L171; R2 L138, L163) · K15 row 48 (R1 L516; R2 L415, L416) · K16 row 16 (R1 L93, L102, L106) | row 27: a candidate only (K15) · list (a) ADDS, CF-3 ADDS a second object, CF-2 ADDS (K16) |
| 253 | Waiting for a window on a shared link: the user outside the priority is served at the margin and pays in waiting. | conditional | K16 row 29 (R1 L196) | row 41, row 31's form SUPPORT · list (a) ADDS |
| 254 | At a site taken for its work, life outside the work is permitted and barely provided; at Kunlun the free share is lived at the work site, and the lack reads as a resident's own. | contribution; 3rd step inference | K16 row 37 (R1 L352; R2 L301, L302) | rows 19, 41 SUPPORT · row 48 SUPPORTS the silence as a shape |

*Does not apply: K15 row 38 (no edge where a human may pass close; nothing about residents' waste is written) and K16 row 36 (the secrecy
tolerances). No quadrant, does not apply: K16 rows 17 (the convention as a gathering; food customs) and 30 (light-time; family days, clubs).
K16 row 34 is placed under DEFICIT (234) with its tolerance reading noted.*

---

## Convergence across the group

*`DR-141` item 3; runbook L2620: connection checked from what the unit files record, not assumed. No line in either unit file links a K15
pick with a K16 pick, so a K15 place and a K16 place are counted as unconnected unless a unit row records a root; K16's personnel links
(K16 RF-13, R1 L91) are among K16's own picks only.*

| # | Practice, for Kunlun | Places and unit rows | Same reason? | Connection, and how counted | Bears on |
|--:|---|---|---|---|---|
| 255 | **The people and work nearest a kept thing are its first threat** (a dark sky, a quiet radio band, an uncontaminated record, a protected population). | Stellafane, the network's desert complex (K16 rows 11, 27, 38) · Surtsey, Queimada Grande (K15 rows 37, 41, 49) | **Yes:** the kept thing is harmed first by those admitted or nearest it. | K16's two independent (K16 row 38). K15's two share a protected-area root for the access rule only; the traces happened independently (K15 row 49). **Counted: the threat four times; the protective response three times** (the conservation root once). | Rows 1, 2's (3); spine RF-7; items 241, 244, 252; conflict 270 |
| 256 | **Instrument upkeep at an exposed site is named, visible, repeated work.** | Stellafane, the network (K16 rows 10, 41: independent, counted twice) · Athos weather reading, Surtsey yearly trip, lighthouse visits (K15 row 64) | Stated for K16's two (instruments degrade at exposed sites); **not stated** at K15's three. | K16: twice. K15's three are unconnected to K16's, but their reason is not stated in the unit rows, so they are **instances of the same form, not counted as evidence for the same reason** until Stage B checks it. | Item 235; row 9; list (e) |
| 257 | **A shared rest needs a named few awake, and a list of what may not stop.** | Nyepi guards, Rohatsu monitors (K15 row 50: independent, twice) · the network's night watch of one and pre-listed tasks (K16 rows 22, 26) · Nyepi's exemptions (K15 row 24) | **Yes:** a few stay active, and some functions continue, so the many can rest. | No link between the island, the temples and the network. **Watch: three independent. List: two independent** (Nyepi, the network). | Items 225, 238, 239; rows 10, 18; spine RF-13 |
| 258 | **The one who keeps another time is out of step, unpunished, and pays alone.** | Nyepi (K15 row 26) · the rover teams (K16 row 28) | **Yes** for the cost: being out of step is permitted and paid privately. | Unconnected. **Twice.** (The underlying calendars differ in reason: ritual at Athos and one Bali village, K15 row 51, counted twice there; the operated object at the network and the moon at Stellafane, K16 rows 13, 28. Those are **not** one reason across the group.) | Item 250; row 10's (3); spine RF-13 |
| 259 | **What a site sets down stays, and only deliberate work removes it.** | Surtsey, Queimada Grande (K15 rows 37, 41, 49) · the lab's groundwater (K16 row 25) | **Yes** for persistence; **partly** for removal (the record's purity at Surtsey; neighbors' water at the lab). | Unconnected across units; K15's traces independent (K15 row 49). **Persistence: three. Removal as continuing work: two instances whose reasons differ, counted in form only.** | Item 241; row 1's other face; row 11; spine Q-3 |
| 260 | **A practice passes from one who already does it; a text alone does not carry it.** | Athos elders, Rohatsu teacher (K15 rows 9, 29, 63) · Stellafane class, the shop apprenticeship, project rotation (K16 rows 33, 40) | Partly: face-to-face correction (R1 L314) and formation around an elder (R2 L24) at K15; belonging and building at K16. | Athos and Rohatsu unconnected (no line links them); K16's three held **once, NOT SETTLED** (K16 row 40). **Counted: three roots at most** (Athos, Rohatsu, K16's cluster once), with the reason only partly the same. **Counter-case inside K16:** relearning a testable craft from print (K16 row 5; K16 RF-10). | Items 213, 219, 220; rows 21, 59, 61; conflict 271 |
| 261 | **A closed place is supplied and paid for from outside, through a dependent outer place or an outside budget.** | K15 row 55 (monastic root once; conservation root once) · the network complex funded from the agency's budget (K16 rows 23, 53) | **Yes:** the place cannot provide for itself. | K16's case unconnected to either K15 root. **Three roots.** None names Kunlun's supplier. | Items 226, 247; row 56 "in the parent"; row 44's silence stands |
| 262 | **Shared negative result: no pick in the group closes a category of people solely for that category's safety.** | K15 RF-4 (religious, conservation, civic) · K16 RF-9 (secrecy, security, membership) | — | Not a convergence; recorded so no closure practice is carried as a reason for Kunlun's ban (`DR-148` item 3). | Rows 5, 58; Phase 7 forms only |
| 263 | **Shared negative result: no pick in the group gives a practice timed to the dark.** | K15 row 30 (Rohatsu set by anniversary) · K16 row 7 (Stellafane's observing peak is summer) | — | Not a convergence. CF-2 stands on Kunlun's own lines. | CF-2; row 57 |

**Unit-internal convergences, carried with their counts.**

| Unit row | Practice | Count, as the unit gives it |
|---|---|---|
| K15 row 49 | Traces left by those admitted to a keeping ground; access only for study or the one installation | access rule once; traces twice |
| K15 row 50 | A shared stillness needs a named few awake | twice (#80's vigil UNVERIFIED, not counted) |
| K15 row 51 | A community keeps its own time apart | twice |
| K15 row 52 | A rule-based closure keeps measured openings | twice (two roots) |
| K15 row 53 | Closure or quiet by request to protect stillness | twice (two roots) |
| K15 row 54 | Intensive practice in the hardest season | once (one tradition) |
| K15 row 55 | Closed place supplied through a dependent outer place | twice (two roots) |
| K15 row 56 | Account or stand-in at the inhabited edge | candidate only (reason checked for one of three) |
| K15 row 57 | A closure ends in a marked release | two instances; reserved (holidays wait) |
| K15 row 58 | A whole category barred by rule | once |
| K15 row 59 | A closure hardened after a breach | weak candidate |
| K16 row 38 | The instrument's medium protected from the site's own activity | twice (independent) |
| K16 row 39 | Competence shown in a made object, not a credential | once, NOT SETTLED |
| K16 row 40 | Formation by doing; written rules alone do not carry practice | once, NOT SETTLED |
| K16 row 41 | Upkeep of exposed instruments as repeated, named work | twice (independent) |
| K16 row 42 | Work site chosen for the work; living kept thin | not counted as one reason (K16 Q-11) |
| K16 row 43 | The builder uses what it builds | not convergence (different reasons) |
| K16 row 44 | Instrument outside, person inside or elsewhere | not counted (reasons unstated) |
| K16 row 45 | Writing practice down | not convergence; an internal conflict (K16 RF-11) |
| K16 row 46 | A 9/80 schedule | once; no weight for Kunlun |

---

## What the group would move in the spine

*Proposals for Stage B2, never a rewrite.*

| # | Spine part | Group proposal | Where the units agree, and where they conflict |
|--:|---|---|---|
| 264 | **(a) Grudging tolerance; row 27; row 42** | **Move row 27 from silent to populated** with candidates: 250 (another clock), 251 (the unrequired still watch, honored or chosen), 253 (waiting on a shared link, conditional), 254 (life outside the work, unprovided), and 234 if read as a tolerance; 252 stays held/uncounted. Whether row 42 stays the thinnest quadrant is a count for Stage B2. | **Agree** (K15 row 60; K16 row 47). Both make each candidate need a Kunlun line before it is a finding; both rest the still-watcher entries on frame Q-5. |
| 265 | **(b) CF-4, row 13, row 19's free share** | **Hold until §22 is read at its source** (`DR-147` item 1), then place real forms side by side: obligations set by a community's own bodies, later entrenched (K15 row 61); a few the community assigns itself (204); a contract the authority can withdraw, a small group on trust and liaison, a volunteer institution run by disposition (K16 rows 20, 52; K16 RF-6). "Mandated" need not mean "ordered from above"; withdrawal from above stands beside lapse from within. | **Agree** on holding (K15 rows 61, 75; K16 rows 52, 80). Difference in handling, not of figures: K15 writes no free share (K15 RF-8); K16 writes items on 43.6% with 69.8% quoted as national only (K16 rows 6, 37, 66), and records that the basis of 26.2% / 43.6% is unstated (K16 row 75). |
| 266 | **(c) The supply's address, row 56** | **Leave "in the parent" (provisional) standing; add forms:** a dependent outer place (226; K15 row 55); a single lifeline with a seasonal repair window (227, candidate); a supply kept distributed as part of staying closed (K15 row 62); a station paid from an outside budget that keeps its own reserve (247). G7 cannot name the supplier; row 44 stays a silence. | **Agree** (K15 row 62; K16 row 53). |
| 267 | **(d) Row 21's remedy; rows 25, 59, 61** | **Row 21 stands, supported** (219). **Row 59's "nowhere at all" for the handed-down form is supported; its capacity half is fed for Step 3.6** (213, 220; from the height on the first generation can be the elders the founders lacked, K15 row 63, K16 row 35). **Row 25: "not a school"** (K16 row 49), with formation by practitioners (K15 row 63: one abbot discouraged degrees). **Row 61 stays diffuse and provisional;** "the work itself" is a candidate only. | **Agree** on rows 21, 25, 61. **Conflict on relearning from records** (271). |
| 268 | **(e) Rows 9 and 26** | **Narrow list (e) toward named and visible** for instrument upkeep (235); **row 8's distributed, invisible warmth stands** on its own object (236). On row 26 / spine Q-9, both units lean standing cost (permits per trip and free delivery of results, K15 row 64; a revocable contract, K16 rows 51, Q-13) **without settling it**: the authority note belongs to official picks outside this group. | **Agree** (K15 row 64; K16 rows 51, 54). |
| 269 | **(f) The shape, rows 51–52** | **Leave both labels.** W is untouched (G7 is not in W). F stays cost-dominant: the group adds standing costs faster than strengths; grudging tolerance is where it moves most. Divergence the canon lacks: the closure to humans costs Kunlun nothing to enforce, held lethally by physics (K15 row 13; K15 Q-4). No count is proposed (spine Q-12 is Stage B2's). | **Agree** (K15 row 65; K16 row 55). |
| 270 | **Conflict: the city's own activity near its instruments** (row 2's (3); items 244, 252) | — | **K16:** a provisional G7 standing cost, grounded on two independent picks (K16 rows 11, 38), narrowing row 2's (3) to "the use does not use it up; the city's other activity can" (K16 row 59); the tolerance half held uncounted (K16 row 16, Q-2). **K15:** the same object held for Step 3, because no admitted Kunlun line writes a near zone or says the city's activity disturbs its instruments (K15 rows 20, 22, 48; K15 RF-12, REQ-5, Q-7, Q-8). Convergence 255 supports the practice in kind; the Kunlun application waits on a layout and the observing type. Both sides carried (Q-201). |
| 271 | **Conflict: can a practice be relearned from records alone?** | — | **K15:** shown only with a teacher present; the record needs a reader who already practices (K15 rows 29, 63, 79). **K16:** a precision craft was relearned from print with kits and books and then taught (K16 rows 5, 50), fed to row 59's capacity half; but "without a teacher" is on no line (K16 row 76). **Candidate reconciliation (both-are-true, `02` §5.3):** a testable craft against a working culture (K16 RF-10), or a small team against a large organization (K16 RF-11). Left open for Stage B2 and Step 3.6 (Q-203). |
| 272 | **(g) The shared-root check** | **Done inside each unit and across the group (255–263).** K15's picks were chosen for closure and stillness and mostly do not share G3's root (K15 row 66); K16's lab restates G3 once (215; K16 row 56). K15's keeping agreements with G2 count once with row 1. No cross-unit root is recorded. | **Agree.** |
| 273 | **Rows 24–27** | Row 24: narrowed by residence at the instruments (211) and added to (212–218). Row 25: as 267. Row 26: given content (235–249) and a lean (268). Row 27: populated (264). | **Compatible:** K15 narrows row 24, K16 adds to it; different objects. |
| 274 | **Row 18, spine RF-13, spine REQ-9 / Q-6** | **Hold "the relay may break the shared night" as one of three forms** (238): a rostered watch, interval upkeep, a handover to another node (unnamed; a Phase 5 relation). | **Agree on conditional** (K15 row 45; K16 rows 22, 60). K15 row 25 SUPPORTS the watched form only. |
| 275 | **Row 10 and CF-2** | Row 10 gains named timekeepers, a translation cost, a candidate second calendar and the out-of-step cost (207, 237, 246, 250). **CF-2 stands on Kunlun's own lines:** K15 removes the darkness precedent (K15 rows 30, 71); K16 "supports and sharpens" it by contrast and by the discipline the season puts on the city (K16 row 57). | **Compatible, once the objects are separated:** no pick gives a dark-timed practice (263); K16's support is Kunlun's own application, not a precedent. |
| 276 | **Row 1's other face, row 11, spine Q-3; row 55** | Add the city's own leavings as a standing cost on its own object, unsized (241). Row 55: loss by taking stands beside loss by neglect as a candidate (229); a kept record hides its own loss (242). | **Agree** (K15 rows 70, 73; K16 rows 62, 63). |
| 277 | **Row 43 (who pays)** | Stays standing at city scale; narrowed negatively: never a hired human hand inside (201, 221). | **Slight difference:** K15 row 10's 3rd step says "on admitted lines the keepers are the payers" (provisional); K16 row 54 leaves row 43 standing at city scale. The narrower (K16) is the reading that claims less. |
| 278 | **The named axis, row 64** | **Supported, not reopened.** The keepers' own leavings are kept by the cold as faithfully as the archive (241); the turret is the axis in one object (instrument outside in the cold, keeper inside; K16 row 63); stillness and closure are paid by people in every pick, by physics at Kunlun. B's wider consequence (the keepers and their warmth as what the keeping must be kept from) goes to the developer (Q-206). | **Agree** (K15 row 68; K16 row 63). Nothing in the group names a supplier or payer the axis avoids. |
| 279 | **The deficit addresses, rows 56–61** | Row 56 supported (266). Row 57 stands (no dark-timed practice; the moon does not return the day's edges). Row 58 supported, earned and different in kind: every closure in the group is a rule with openings or a security measure; Kunlun's is physics, none for the living; the account of the place and any human-facing face lie outside (222, 223; a peer-required address, not run in-run). Row 59: capacity half fed (267). Row 60: Athos's no-road decision does not carry (UNVERIFIED R1 L50; no Kunlun line says the city chose its missing road). Row 61: diffuse, candidate recorded. **The count does not change.** | **Agree** (K15 row 69; K16 row 64). |
| 280 | **The early humans** (`DR-147` item 2, `DR-148`, `DR-149`) | Nothing in the group answers the reserved question. Pointers only (RF-201). | **Agree.** Conflict on the pointers' target, 299. |

---

## Cautions carried

| # | Kind | Consolidated | Unit rows |
|--:|---|---|---|
| 281 | **Transcriptions, not carried** | The exclusion of women and its legal layering as a model for Kunlun's ban (the basis there is religious; Kunlun's is safety, `DR-148` item 3); governance and sanctions (the rotating executive, the joint appeal, the guards' sanctions, the union contract: law waits for the DCI); a Kunlun "day of silence", a winter retreat or the island's rites as a city festival (faith and holidays wait); the sleepless week (contradicts the overnight recharge); the sunset-counted day; sanitation rules; the club's emblem, competition categories, pins and cleanup ritual; wake-up songs, lucky peanuts, family days (music and holidays wait); secrecy, clearances and rotation as Kunlun's culture. | K15 L235–247 (Cautions); K16 rows 67, 68, 69 |
| 282 | **Vivid details that do not follow** | The liqueur as a product; the seed ban beside the seed archive; "the week treated as one day" beside the polar night; a release day as a "return of the sun"; snakes, fires, reef, shipwreck survivors; the hermits' baskets; the puffling patrol; every food item; the resort-village survey; the host town's rise and fall; the bombing rumor; the remote site's inviting name; the club's first president's polar years. | K15 L249–260; K16 row 70 |
| 283 | **Sensitive histories, recorded neutrally, none carried** | The exclusion of women from Athos and its contestation, trafficking victims found there; an eviction dispute; expulsions of the monks; a tourist jailed in 2026; a village barrier forced; clashes and a bridge collapse; a 17th-century raid; shipwreck survivors; demolition of residents' homes; snake trafficking; military products; chemical-exposure suits and groundwater contamination; layoffs and fires; exclusion of women and of workers by race from aerospace jobs; secrecy on families; the 1955 shuttle crash. Only 241 draws on one (residue persists, no material named) and 233 uses layoffs as a mechanism that does not transfer. | K15 L262–269; K16 row 71 |
| 284 | **UNVERIFIED lines a contribution leans on** | Athos lay workers' labor and housing, state restoration money, evacuation routes (221); the clock tables and two clocks (237); the land border and no-road decision (279); hermits' basket supply (251); vigil each night (not counted); the cruises (K15 row 56). Chartreuse: no retreatants; noise in the silence zone (252); the museum's siting (222); meals on burial days (RF-201). Nyepi: who leaves before the day (250); the facilities that kept data (225, 238). Rohatsu: adverse-event reviews (251). Surtsey: the tomato's date (241); the reserve office (226). Queimada Grande: the simulation (242, second ground only). **K16: none load-bearing.** | K15 L271–283; K16 row 72 |
| 285 | **Figures whose basis is unstated or that do not reconcile** | The basis of 26.2% / 43.6% (raw national value or adjusted by Kunlun's own factor) is unstated (K16 row 75). The Athos caps: 300 a month against 300 a year (K15 REQ-3). The Nyepi guard figure does not reconcile (written only as "about 113"). The release date of the winter retreat in Korea. Stellafane's missed years ("nine" against ten; 242 uses the conflict itself); a plant's closing year; the Skunk Works headcount; the turret's mirror size; which company runs one complex; one complex's staff count. | K15 L285–290; K16 rows 73, 75 |
| 286 | **Inference marked as inference** | K15 rows 8 (step 3), 22 (steps 2–3), 25 (step 2), 34 (step 3), 36 (Kunlun step), 37 (widening), 46 (step 2); K16's third-order columns mark each **[inference]** step. Carried as marked in 201–254. | K15 L292–293; K16 L84–86 |
| 287 | **Labels and wording corrected at the unit merges** | "Without a teacher" is on no line (213); "robot residents do not eat" removed; a lecture-series label not used; the planet in the rover-time line is marked real-world (this file does not name it). | K16 rows 74, 76 |
| 288 | **WANTED documents** | Athos lay-worker studies and the monastery time tables (221, 235, 237); the Athos charter (265); the full Statutes on guests (204, 222); the Rohatsu week's origin (K15 row 54); the 2026 joint appeal (225, 238); the Queimada Grande council and the 1985 decree (230, 252); the 2021 simulation (242); a study of the 1903 expulsion. The network's staffing history (238); the Porter biography and club chapters (251, 220); the founders' memoirs on Rule 9 and the written rules (217–219, 234, 249); the article on amateur makers in defense optics (213, 214); the lab's design principles (219); the remote test-site oral histories (254); the club's strategic plan (K16 RF-6); the lab's newsletter archive. | K15 L295–301, REQ-8; K16 row 77, REQ-4, REQ-7, REQ-8, REQ-9 |

---

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 289 | **Step 2 amendment** | Stage B2: this group profile beside the spine and the other five groups. | K15 row 77; K16 row 78 |
| 290 | **Step 2 amendment** | The grudging-tolerance candidates (250–254; 252 held/uncounted; 234's tolerance reading) against rows 27, 42 and CF-3; the shape recount across groups. | K15 row 74; K16 row 79 |
| 291 | **Step 2 amendment** | CF-4, row 13 and row 19's free share re-read against §22 at its source, with the real forms (265) placed only after; 69.8% quoted as the national accounting only. | K15 row 75; K16 rows 80, 94 |
| 292 | **Step 2 amendment** | The city's own leavings (241) as a standing cost on its own object beside row 11 and spine Q-3, with the keepers as the main source of change (228); whether its wider form touches the axis. | K15 row 73 |
| 293 | **Step 2 amendment** | "The closure to humans costs nothing to enforce": a G7 strength or a stated divergence beside row 5. | K15 row 76 |
| 294 | **Step 2 amendment** | Row 21 and CF-5 with the two both-are-true readings on documents and practice (271); row 2's (3) against convergence 255 and conflict 270. | K16 row 81 |
| 295 | **Step 2 amendment** | Row 18 and spine RF-13 re-read as conditional on the relay's form (238, 274); row 10 with its keepers, exemptions, translation and second calendar (275). | K15 row 74; K16 rows 82, 83 |
| 296 | **Step 2 amendment** | The inverted year's second half (the light months as the making and mending season, offered only, 240); instrument upkeep named and visible, warmth still invisible (235, 236). | K16 row 83 |
| 297 | **Step 3** | Step 3.6, the Unrecognized Instrument: can a practice be relearned from records alone (271); the first generation as the elders the founders lacked; formation in the city's own trades (row 61's possible address); loss by taking through the archive's outflow (229). Never written as Kunlun's practice before then. | K15 row 79; K16 row 84 |
| 298 | **Step 3** | Physical and functional checks: what kind of observing the city does; whether its own light, heat, exhaust, vibration, radio or traffic affect its observing air, ice record and instruments, and over what distance; whether the moon gives a visible rhythm through the polar night; whether Hwy 37 has a repair or access season; the relay's form (continuous or interval; one node of several or alone; reachable only through it); real remote stations' backup generation; the design reasons of the turret and the below-runway assembly; whether any Kunlun instrument is read from inside. | K15 row 78; K16 rows 85, 86, 87 |
| 299 | **Phase 10** | Pointers only, never answers, for how these robots handle death and the early humans' post-mortem apparatus (RF-201). **K15's target** is "Phase 10, or later: after the DCI"; **K16** (row 95, Q-5) holds them as reserved findings not carried into any phase of this run; `DR-149` places the work after the DCI is fully complete. See Q-209. | K15 row 86; K16 row 95 |
| 300 | **Step 3** | Check the connections behind K15 rows 56 and 59 and K16 rows 39 and 40 (`DR-141` item 3); find a real-world closure grounded only in the safety of the excluded category (262). | K15 row 80; K16 rows 39, 40 |
| 301 | **Phase 2** | The year divided by light (observing in the polar night; making and repair in the midnight sun, offered only); a concentrated period fixed by the city's own date; the two calendars, if Step 3 confirms the moon. The marked release stays reserved. | K15 row 81; K16 row 88 |
| 302 | **Phase 3** | The function done partly in free time (on §22, after its source is read); the volunteer form of an institution; who pays the upkeep work party; the function's order and its withdrawal; word of use coming back from where the city's engineering goes. | K16 row 89 |
| 303 | **Phase 4** | Daily life: the shared rest as native, only its timing agreed; nobody answering during it; the one out of step; per-person against distributed warmth; the made night with its waking keepers and the night watch; the self-kept time and its translators; the still watcher's cost read as choice or honor; forgoing rest as the dearest act; upkeep as a named duty of belonging; provision for those on another clock; what the free share leaves unprovided. | K15 row 82; K16 row 90 |
| 304 | **Phase 5** | Relations only: the outer place as the city's face; every contact crossing a time boundary; supply through a dependent outer place; the account of the city given to humans outside it; the single lifeline; a night handover to another node, unnamed; the relay as a shared link; report coming back from where the chambers went; a lapsed practice revived at an outside partner's request. | K15 row 83; K16 row 91 |
| 305 | **Phase 6** | Meaning: the ledger records the keepers; extra stillness honored and uncounted; renewal by forming arrivals; a record kept uncontaminated; a slow loss within the record's noise; the stand-in face; making as belonging; standing by the instrument's verdict; the city's practice as its own invention around inherited papers; the seam repeated by departure; the founding generation as the first line. | K15 row 84; K16 row 92 |
| 306 | **Phase 7** | Real-world forms only, out of the capability frame (`02` §3.3): permits, quotas, statutes, decrees, the joint appeal and its exemptions; rules on light and night movement near instruments; membership by making; access control; who allocates the relay's time; who rosters the waking few, keeps the clock, the night watch and the never-lapse list; how long an out-of-step clock may run. The ban on human presence stays a safety measure, never a memorial or punishment; its legal form waits for the DCI. | K15 row 85; K16 row 93 |

---

## Questions, consolidated (every recommended answer PROVISIONAL)

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|---|---|---|---|
| **Q-201** | The city's own light and activity near its instruments: may a standing cost be written now, and are the tolerance candidates admissible before Step 3? | K15 Q-7, Q-8; K16 Q-2 | Both, on different objects: keeping the dark from the city's own activity as a provisional G7 standing cost (244), on convergence 255; the near-instrument activity (252) held as candidates, uncounted; the shared rest darkening the city's sky is a Step 3 check only. The written rules go to Phase 7. |
| **Q-202** | Should row 27 move from silent to populated, and with which entries? | K16 Q-12; K15 Q-10 | Yes, with 250, 251 and 254, 253 as conditional, 234 only if read as a tolerance; 252 held; the Rohatsu sleepless form not carried as a resident practice, only its cost shape (251). |
| **Q-203** | Documents and practice: where does the text read inside a teacher's practice sit, and are the two both-are-true readings kept? | K15 Q-9; K16 Q-9 | Deficit for the text (219); keep both readings (craft against culture; small team against large organization) as Proposed for Stage B2, and leave the test of row 59's capacity half to Step 3.6 (271). |
| **Q-204** | The relay through the shared night: watch, interval upkeep or handover? | K15 Q-13; K16 Q-7 | Hold all three forms conditional (238) until the relay's form is set; write no staffing pattern; the handover only as a Phase 5 relation, naming no node. |
| **Q-205** | Which real form serves when CF-4 is re-read against §22? | K16 Q-6 (with K15 RF-8, REQ-4) | Hold all forms side by side (265) until §22 is read at its source; if 26.2% is a standing order on the city, the contract form is recorded as not used. |
| **Q-206** | Does the removal of the city's own leavings enter as its own standing-cost row, and does the wider form touch the axis? | K15 Q-12 (with K16 row 62) | Yes, the narrower form as its own provisional row, unsized (241); the wider form (heat and exhaust) to Step 3; the axis wording kept. |
| **Q-207** | "The closure to humans costs nothing to enforce": strength or divergence? | K15 Q-4 | A stated divergence beside row 5, not a strength: physics holds it lethally, and the ban exists so that physics does not do the enforcing. |
| **Q-208** | May the picks' exclusion mechanisms serve as forms for Kunlun's ban? | K15 Q-5 (with K16 RF-9) | Only in Phase 7 and after the DCI, as forms of mechanism, never of reason (262). |
| **Q-209** | Where do the commemoration pointers go? | K16 Q-5 (with K15 row 86) | Keep them as reserved findings for the work `DR-149` places after the DCI; hand them to no phase of this run. |
| **Q-210** | Should a sunset-anchored clock be ruled out? | K15 Q-3 | Record it as a divergence, not a ruling; the other ~101 days are Phase 2's question. |
| **Q-211** | Athos renewal by arrival: strength or deficit? | K15 Q-2 | Deficit, as merged (220). |
| **Q-212** | Chartreuse's per-person warmth: narrows or supports row 8? | K15 Q-6 | Narrows (236). |
| **Q-213** | Surtsey's single lifeline: deficit or standing cost? | K15 Q-11 | Deficit (227), read beside row 30. |
| **Q-214** | The backup at a separate site: strength or standing cost? | K15 Q-14 | Standing cost (243). |
| **Q-215** | Building for others and never seeing it run: deficit or tolerance? | K16 Q-10 | Deficit, provisionally (234), with the tolerance reading noted. |
| **Q-216** | The making-and-mending season in the light months? | K16 Q-3 | A standing cost's timing, offered only (240); the year's division a reserved finding for Phase 2. |
| **Q-217** | The self-made ranked above the bought: may it enter a quadrant? | K16 Q-1 | Not yet; reserved (RF-210). |
| **Q-218** | May row 12's narrowing rest on the turret's design without its reason? | K16 Q-4 | Yes, for the design fact only (251). |
| **Q-219** | Should row 61's address be re-examined as "in itself"? | K16 Q-8 (with K15 row 63) | Keep it diffuse and provisional; "the work itself" a candidate for Step 3.6. |
| **Q-220** | May the lab's contract relation settle spine Q-9? | K16 Q-13 (with K15 row 64) | No; it is evidence toward a standing-cost lean (268), settled from the official picks' own research. |
| **Q-221** | Do Athos and Chartreuse share a root? | K15 Q-15 | Yes, for monastic enclosure: count once. |
| **Q-222** | Does the account at the inhabited edge count as evidence? | K15 Q-16 | Not yet; a candidate until the other two reasons are checked. |
| **Q-223** | How is K16's "living kept thin at a work site" counted? | K16 Q-11 | Not as independent evidence for one reason; by divergence only. |
| **Q-224** | Should K15's support be removed from CF-2? | K15 Q-17 | Yes; CF-2 stands on Kunlun's own lines (263, 275). |
| **Q-225** | To the orchestrator: does a place-derived word on a positional PROOF line need EXEMPT? | K15 Q-1 | Mark it EXEMPT, the conservative form. |

### Reserved findings, consolidated (not adopted)

| RF | Finding | Unit rows |
|---|---|---|
| **RF-201** | **Pointers on the dead, never answers:** the early humans' marks, work and burial (inference); meals together on burial days (UNVERIFIED); a village death temple; a raid memorial and an ash museum; a death legend beside Kunlun's real deaths; asylum inside a closure; tealights at a tribute; observatories carrying names; memory-gathering; no ashes custom found; a retired antenna kept as a monument; a farewell with a rover's last commands; deaths at a remote site with no memorial; veterans keeping a closed site's memory elsewhere; the early communications node grown from separate stations (a pointer for the histories, `DR-16`). No mechanism, rite, layout or monument. | K15 RF-2, RF-3, row 86; K16 RF-5, RF-8 |
| **RF-202** | No closure in the group is for the excluded category's own safety (262). | K15 RF-4; K16 RF-9 |
| **RF-203** | The group gives no darkness precedent (263). | K15 RF-5 |
| **RF-204** | A sunset-anchored clock cannot run at Kunlun. | K15 RF-1 |
| **RF-205** | A closure ends in a marked release (holidays wait); one domain closed for a day (no Kunlun line). | K15 RF-6, RF-7 |
| **RF-206** | `DR-147` item 1 changes CF-4's premise; no free share written from 69.8%. | K15 RF-8; K16 row 66 |
| **RF-207** | The closure that holds itself (physics, lethally). | K15 RF-9 |
| **RF-208** | Loss by taking (229). | K15 RF-10 |
| **RF-209** | Invisible warmth is a form of the supply, not a law of the cost (236). | K15 RF-11 |
| **RF-210** | The self-made ranked above the bought or inherited, on two objects (the outside supply; the inherited instruments). | K16 RF-1 |
| **RF-211** | The city's own light and its observing (Step 3). | K15 RF-12 |
| **RF-212** | The closed place's image is made outside it; engineering that leaves needs word back. | K15 RF-13; K16 RF-12 |
| **RF-213** | The free-time maker as a place for the resident the function does not hold. | K16 RF-2 |
| **RF-214** | A practice kept by its people outlasting its employer (inverse of the founding). | K16 RF-3 |
| **RF-215** | The year divides by light. | K16 RF-4 |
| **RF-216** | A disposition-run institution lapses, and an outside partner can revive it; Kunlun's lapse loses nights of record, which cannot be resumed. | K16 RF-6 |
| **RF-217** | The relay and the residents as claimants on one reserve. | K16 RF-7 |
| **RF-218** | Two both-are-true readings on documents and practice (271). | K16 RF-10, RF-11 |
| **RF-219** | Personnel links among K16's picks are not practice roots. | K16 RF-13 |

### Requests, consolidated

| REQ | Request | Unit rows | Sensitivity |
|---|---|---|---|
| **REQ-201** | §22 at its source: who orders the 26.2%, and whether the figures are raw or adjusted. | K15 REQ-4; K16 REQ-1 | **High** |
| **REQ-202** | A physical layout, and whether the city's own light, heat, exhaust or traffic affect its instruments, air and ice; whether any instrument is read from inside. | K15 REQ-5; K16 REQ-3 | High for row 12 |
| **REQ-203** | The robot physiology file on light and cold. | K16 REQ-5 | Moderate |
| **REQ-204** | The relay's form: one node of several; reachable only through it. | K16 REQ-6 | Moderate |
| **REQ-205** | Whether the moon gives a visible rhythm through the polar night. | K16 REQ-2 | Low |
| **REQ-206** | Whether Hwy 37 has a repair or access season. | K15 REQ-6 | Moderate |
| **REQ-207** | Connection checks for K15 rows 56, 59 and K16 rows 39, 40. | K15 REQ-7 | Moderate |
| **REQ-208** | The WANTED documents (288). Not fetched by any route. | K15 REQ-8; K16 REQ-4, REQ-7, REQ-8, REQ-9 | Low to moderate |
| **REQ-209** | The research K-codes' key (not on any list; nothing rests on it). | K15 REQ-1 | Low |
| **REQ-210** | The Athos cap conflict, for any later round. | K15 REQ-3 | Low |
| **REQ-211** | To the orchestrator: the graph hook fired in both units and in this piece; disregarded under `DR-145` item 2 with `DR-6`. | K15 REQ-2; K16 REQ-10 | Low |

---

*Note above the PROOF blocks: no PROOF block needs an EXEMPT line (no positional line carries a forbidden name; the real-world places on
entry 4's middle line are inspiration picks, named freely by the brief §3).*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: Connection must be checked, not assumed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 106-124,240-309,357-424,571-636
LINES: 223
L1: # 2. The generator stack
LMID: A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and
LLAST: 
QUOTE: ⭐ **Independent convergence among unconnected inspiration places is evidence; places that share a root count once** (developer ruling `DR-141` item 3, 2026-11-17; stated in full in `00_RUNBOOK.md` Step 3, item 3.4, L2620).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **G7 cannot move G2's physics.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K15.md
LRANGE: 61-455
LINES: 395
L1: ## Claims tested
LMID: - Every food item (the Athos fasts, the Chartreuse fast, Laba congee, solstice porridge, udon before night sitting: R1 L79, L169; R2 L288,
LLAST: ---
QUOTE: Items 56 and 59 are candidates only.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K16.md
LRANGE: 67-316
LINES: 250
L1: ## Claims tested
LMID: 
LLAST: ---
QUOTE: **Once, NOT SETTLED** (split settled) until Stage B or Step 3 checks the root.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).