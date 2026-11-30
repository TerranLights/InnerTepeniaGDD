# Reader C — Kunlun, Step 2 amendment, Stage B1, G7 group 4 (K09, K10, K11)

## 0 · Reading log
- Output file created with Write; brief read in full.
- List file read: 7 entries; it agrees with the brief's §0 item 3 on every entry and span.
- Entry 1 (`00_RUNBOOK.md`, spans 2540-2568, 2614-2624): READ, two Reads (29 + 11 = 40 lines). First 2540 "# Step 2 — Build the spine"; middle (20th) 2559 "   > other quarantined them. **Never report..."; last 2624 "   it.**".
- Entry 2 (`02_Generators_Capability_and_Symbols.md`, spans 106-124, 240-309, 357-424, 571-636): READ, four Reads (19 + 70 + 68 + 66 = 223 lines). First 106 "# 2. The generator stack"; middle (112th) 379 "A location's function is what it is *for*..."; last 636 (blank per Read display; sed confirms it blank).
- Entry 3 (`02_Spine.md`, whole): READ, three consecutive Reads (1-260, 261-510, 511-762); `wc -l` 762. First 1 "# Kunlun — ULM Step 2: the spine..."; middle (381st) 381 "     conditions their work needs.** On the cost-dominant..."; last 762 "| SP-24 | **The EXEMPT mark on entry 10's...". Spine list (a)-(g) at L204-215; rows 24-27 at L198-201; shape rows 51-52 at L357-358; named axis row 64 at L446; addresses rows 56-61.
- Entry 4 (`02.1_G7_Unit_Kunlun_K09.md`, span 58-401): one Read of the whole span refused for size; reading in consecutive Reads. Read 1: 58-167 done (claims tested rows 1-6; picks #48, #49, #61, #62, #75, #76, rows 7-49; tally at L162-165). First 58 "## Claims tested".
  Read 2: 168-287 done (convergence rows 50-61; spine moves 62-78; cautions 79-94; handed forward 95-108; RF-1 to RF-8). Read 3: 288-401 done (RF-9 to RF-18; REQ-1 to REQ-10; Q-1 to Q-15). Entry 4 READ, three consecutive Reads covering exactly 58-401 (344 lines). Middle (172nd) 229 "| 87 | Uncorroborated origin story |..."; last 401 "---".
- Entry 5 (`02.1_G7_Unit_Kunlun_K10.md`, span 60-422): reading in consecutive Reads. Read 1: 60-169 done (claims tested 1-6; picks #52-#56, items 7-41). First 60 "## Claims tested".
  Read 2: 170-294 done (#57 items 42-48; pointers; convergence 49-60; moves 61-73; cautions 74-83; handed forward 84-98). Read 3: 295-422 done (RF-1 to RF-17; REQ-1 to REQ-8; Q-1 to Q-18). Entry 5 READ, three consecutive Reads covering exactly 60-422 (363 lines). Middle (182nd) 241 "| 61 | A 37; B (a); C (a) | **(a) The grudging-tolerance..."; last 422 "---".
- Entry 6 (`02.1_G7_Unit_Kunlun_K11.md`, span 71-440): reading in consecutive Reads. Read 1: 71-180 done (claims tested 1-6; picks #58, #59, #60, #67, #96, rows 7-46). First 71 "## Claims tested".
  Read 2: 181-310 done (#97 rows 47-52; pointers 53-56; convergence 57-73; moves 74-89; cautions 90-101; handed forward 102-113). Read 3: 311-440 done (HF 114-118; RF-1 to RF-16; REQ-1 to REQ-8; Q-1 to Q-16). Entry 6 READ, three consecutive Reads covering exactly 71-440 (370 lines). Middle (185th) 255 "| # | Spine target | What this unit would move..."; last 440 "---".
- Entry 7 (`DEVELOPER_RULINGS_LOG.md`, span 2095-2121): READ, one Read (27 lines). First 2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle (14th) 2108 "| | |"; last 2121 "| **Files** | `Cities/Research_Logs/...".
- Positional lines checked with `sed -n` inside each admitted range (entries 1-7); the span ends 636 (entry 2) is blank and 2624 (entry 1) is "   it.**".
- No `grep`, `awk` or other command run on any file. The graph hook fired on every Read (the "may be STALE ... Prefer `graphify query`" wording); disregarded under `DR-145` item 2, with `DR-6`.
- Writing note: real-world picks are cited by their list number only (#48 and so on), never by place name, so that no pick name that may also be a Tepenian location's name enters this file; the unit rows carry the names.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 (three consecutive Reads) | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K09.md` | 58–401 (344 lines; three consecutive Reads, exactly the span) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K10.md` | 60–422 (363 lines; three consecutive Reads, exactly the span) | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K11.md` | 71–440 (370 lines; three consecutive Reads, exactly the span) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

The list file and the brief agree on all seven entries and spans. A single Read of each unit span was refused for size; each was read in
consecutive Reads that together cover exactly the span (reading log). Nothing else was opened. The unit files' provenance tables are
outside the spans and were not read. No research was done.

**Generators used:** **G7** only, the real-world inspiration generator, as the Step −1 contract's G7 row gives it
(`00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at its L88–89), now over the researched picks of group 4
(K09: #48, #49, #61, #62, #75, #76; K10: #52–#57; K11: #58, #59, #60, #67, #96, #97). G7 cannot move G2's physics (spine L216).

**How to read the tables.** Citations keep the units' own numbering: `K09 row N`, `K10 row N` (K10 calls its rows "items"), `K11 row N`,
with the research line where the unit row gives it. **Standing** is copied from the unit row: *contribution* (written in the unit's
quadrant table with no qualifier), *candidate*, *conditional*, *provisional*, *held*, *does not apply*. "UNVERIFIED" marks a contribution
that leans on an UNVERIFIED research line, as its unit marks it. Spine rows are the spine's own numbers.

---

## Group G7 profile by quadrant

### STRENGTH

| # | Contribution to Kunlun (merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 201 | **The sited-for condition is the asset; the work does not use it up, but other uses near it can wear it, so its defense is turned inward** (Kunlun has no outside user; its only neighbor at the instruments is itself). Electromagnetic quiet and an empty, defended area are real forms. | K11 rows 7, 35, 47: contribution; row 2's narrowing **held** for Step 3 | K11 row 7 (R1 L65–68; R2 L30, L46; R3 L72, L83); K11 row 35 (R3 L299, L302); K11 row 47 (R1 L461; S1 L92) | Row 2 SUPPORTS; row 24 SUPPORTS; row 2's third order: narrowing HELD (K11 Q-1; see Q-201) |
| 202 | **The record outlives its making;** what is lost when the work stops is the continuation, not the past. *Divergence:* the real records survived by leaving the site; Kunlun's is kept by the site. | contribution | K09 row 35 (R1 L383 partly UNVERIFIED; R2 L361, L381); K09 row 51 (convergence) | Row 55 SUPPORTS; rows 1, 14 SUPPORT with the divergence stated |
| 203 | **A series is worth most where nothing about its making changes** (same instrument, same site; a catalog's frame held to its founding epoch on purpose). An upgrade costs the series; every repair is a possible seam. | contribution (K09 row 13's replacement-instrument note UNVERIFIED, not leaned on) | K09 row 13 (R1 L125, L154; R2 L144–145); K09 row 18 (R1 L491, L493–498) | Rows 14, 17, 37 SUPPORT; row 1 ADDS; row 21 NARROWS (the founding seam is a break in homogeneity); row 24 ADDS; row 47 NARROWS (the form of a record may have an author outside the keeping place) |
| 204 | **The work splits into a site-bound half and a portable half:** observing, the relay and the cold-kept archive are bound to the dome; catalogs and processing travel. The parent's admitted needs fall on the site-bound half. | contribution | K09 row 7 (R1 L20, L27, L59) | Row 14, CF-9 SUPPORT; row 37 NARROWS; row 13 ADDS; list (f) ADDS |
| 205 | **The altitude bill every real high site pays for its staff is absent:** no rotation, oxygen or acclimatization, so the whole population can live at the instruments, tended by residents who never leave. | contribution (R2 L289 UNVERIFIED in support) | K09 row 24 (R1 L283, L285; R2 L290) | Row 3 SUPPORTS; row 17 ADDS; row 58 SUPPORTS by contrast |
| 206 | **The work's users are elsewhere, and for any human user the city's resident crews are the only way in;** they know the work only through its data and the city's own certification. | K09 row 25: contribution, provisional on others requesting observations (R2 L292 UNVERIFIED in a parenthesis); K10 row 8: provisional, a separate object (K10 Q-3 places the same line as K10 row 10) | K09 row 25 (R1 L271, L286–287, L306); K10 row 8 (R2 L23) | Row 14 SUPPORTS; row 58 SUPPORTS; row 17 NARROWS (K10: the far end that notices a lapse is where the users are) |
| 207 | **The scarce good is dark-season instrument time, on the sky's own calendar;** what is not ready by the dark window waits, so the light months become the preparation season. | contribution (the yearly-cycle clause UNVERIFIED, not leaned on) | K09 row 26 (R1 L265, L303, L309; R2 L313) | CF-2 SUPPORTS; row 10 ADDS |
| 208 | **A judgement spread across those who propose** (distributed review), if instrument time is shared out among residents. | candidate, conditional | K09 row 27 (R1 L273, L304) | List (d) ADDS, conditional |
| 209 | **Heavy outdoor work is rarely stopped by wind** (a real 20 mph limit against Kunlun's 3–5 m/s means, by hand). | contribution (means, not gusts; REQ-203) | K09 row 44 (R1 L436) | Row 12 (1) SUPPORTS; G2's physics untouched |
| 210 | **In a regional crisis what the city can give is contact, not supplies** (the real shelter practices are not sited here). | contribution | K09 row 36 (R1 L373–374; R2 L354) | CF-9 SUPPORTS; row 18 ADDS |
| 211 | **A shared daily necessity met in a shared place is where the trades meet.** At Kunlun the shared necessity is warm rest and charge; whether it is taken in common is unwritten. The meal, mess or canteen itself is a transcription. | K10 row 7: conditional candidate, not counted (also RF-3); K11 row 70: mechanism only, as a Phase 4 question (K11 Q-13) | K10 row 7 (R1 L42; R2 L51); K10 row 59; K11 row 70 | Rows 8, 10 ADD, conditional on layout; row 17 SUPPORTS |
| 212 | **Someone outside the work makes the keepers say why it matters** (a guest or a resident outside the function paired with a keeper). | candidate (K10 Q-5) | K10 row 14 (R1 L124, L139; R2 L141–142) | Rows 13, 14, 19, 55 ADD |
| 213 | **Begun by taking up a working site and its buildings; the buildings carry, the practice is not shown to.** An inherited building outlives each role; its upkeep passes to whoever claims it. | contribution | K10 row 21 (R1 L200; R2 L202); K10 row 36 (R1 L341, L358); K10 row 56; K11 row 66 | Row 20 SUPPORTS; row 22 SUPPORTS; row 21: consistent, NOT SETTLED (K10 row 21) |
| 214 | **The work units are the social units** (the trades). | provisional | K10 row 22 (R2 L216) | Row 17 SUPPORTS |
| 215 | **The institution carries the town:** civic life and work are one structure, and services reach residents through the work. | contribution | K10 row 23 (R2 L200, L202, L215; R1 L209) | Row 14 ADDS; row 47 NARROWS (an author exists for services if the function's institutions give them) |
| 216 | **Work held by disposition once the work clock is taken away;** the rest stays held by the clock: two objects. | contribution, resting on one diarist | K10 row 30 (R2 L279) | CF-4 SUPPORTS at the scale of daily attendance; row 10 split (NARROWS / ADDS) |
| 217 | **A credentialed support trade beneath the headline work, whose work far outnumbers it.** | candidate (K10 Q-15) | K10 row 42 (R1 L408, L433; R2 L416) | List (e) ADDS; row 26 NARROWS; rows 9, 17 SUPPORT |
| 218 | **Practice carried in documents practitioners write for their successors** (a register of repairs signed by trade; operators' guides). | candidate for Step 3.6, not adopted | K11 row 8 (R3 L36–38; R2 L34); K09 row 65 and RF-18 (R1 L286) | Row 59 ADDS (capacity half); row 21 SUPPORTS |
| 219 | **A record kept unbroken through short tenures by training the successor on site, on the job** (mentor shifts, then certification). *Divergence (K11):* one keeper can carry a series for a long span, so the handover routine has no pressure to form. | K11 row 21: contribution; K09 row 65: spine proposal | K11 row 21 (R1 L133, L175; R3 L154–155); K09 row 65 (R1 L273, L286) | List (d) ADDS; row 59 ADDS; rows 25, 61 NARROW (formation can be on the job); row 21 NARROWS (one missing handover, at the founding) |
| 220 | **A practice acquired once from a living institution elsewhere, then kept by logged repetition:** a separate, peer-required address, not run in-run. | candidate (K10 Q-15) | K10 row 43 (R2 L416) | Row 59 NARROWS; CF-5 SUPPORTS; list (d) |
| 221 | **A jointly run facility runs on one timeline and lends across the ownership line** (the shared outpost's possible form). | provisional (terms unwritten, REQ-210) | K11 row 27 (R1 L222, L228; R3 L223) | Row 20 NARROWS and ADDS; row 28 SUPPORTS |
| 222 | **What real places negotiate across a seam is Kunlun's default:** one body, one energy profile, so any store serves any resident. | contribution | K11 row 28 (R1 L228; R2 L199; R3 L223) | Row 33 ADDS |
| 223 | **Continuity kept by availability, not presence:** core hours plus one keeper on call with remote watch. | contribution; quadrant split (STRENGTH or STANDING COST, K11 Q-5) | K11 row 20 (R3 L154; R1 L172) | Row 18, spine Q-6 / REQ-9 NARROW; spine RF-13 NARROWS (one keeper on call, not a crew) |
| 224 | **A rule-heavy place that runs on trust,** enforcement present and unused. | candidate, held until §22 is read (K11 Q-10) | K11 row 48 (S1 L81–82) | CF-4: candidate, held; row 55 SUPPORTS; row 47 stands |

*Does not apply (STRENGTH):* K11 row 40.

### DEFICIT

| # | Contribution to Kunlun (merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 225 | **The city cannot warm, light or grow near its instruments without spending the conditions its first purpose uses;** the erosion real observatories suffered from outside comes, at Kunlun, from inside. The separation real arrays keep between instrument and settlement is open to it only inside the city. | K09 row 8: contribution (its placement Stage B's, K09 Q-1); K09 row 45: DEFICIT for two readers, divergence for one (K09 Q-9); radio half conditional | K09 row 8 (R1 L60); K09 row 45 (R1 L419, L422, L442; L437 UNVERIFIED; R2 L426); K09 row 59 | Row 8 against rows 2, 13: ADDS a conflict (K09 row 74); row 3 divergence; row 49 ADDS a question |
| 226 | **The parent-need half of the work is the half an outside party sizes and can withdraw;** a paying authority keeps the work it needs, and others' dependence on a product does not keep its maker. The work the city ranks first is the one no outside decision can idle, and the one with the weakest claim on anyone above it. | K09 row 9: conditional on §22 (REQ-201); 1980s policy clause UNVERIFIED; K11 rows 41, 49: contribution | K09 row 9 (R1 L20, L39, L59; R2 L49); K11 row 41 (R3 L371); K11 row 49 (S1 L73; R3 L463); K09 row 52; K10 row 51 | Row 13 NARROWS (K11) and ADDS its third order (K09); row 15 SUPPORTS; row 44 and list (c) SUPPORT; CF-4 re-read against §22 |
| 227 | **No supply of its own; one line; its arrivals are the calendar and its stock the margin; in shortage the parent ranks its users.** The site was chosen for the sky and the signal, never for supply (the early communications-node use, rulings L2100). With no host community, every service the city cannot hold comes along Hwy 37. A function that depends on what it does not hold stops on the supplier's calendar. | K10 rows 9, 25, 38: contribution (K10 row 9's catering clause UNVERIFIED); K11 rows 11, 49: contribution; K11 row 22: provisional; K09 row 38: contribution | K10 row 9 (R1 L35; R2 L27–30); K10 row 25 (R1 L200; rulings L2100, L2111); K10 row 38 (R1 L352, L354); K11 row 11 (R1 L37, L43, L78; R2 L66, L72); K11 row 22 (R1 L152–154; R3 L154); K11 row 49; K09 row 38 (R2 L354) | Rows 7, 15, 30, 38, 56 SUPPORT; row 56 NARROWS (K10: the parent and the one neighbor are the only address); row 44 ADDS a search target; CF-2 ADDS (K11, provisional); row 56's shadow NARROWS (K09: under-reporting would hide how low the city stands) |
| 228 | **What is kept warm is not kept by the cold;** records in warm storage are exposed to the building's own water, heat and power. | contribution | K09 row 14 (R1 L142; R2 L139) | Rows 55, 1 NARROW; axis SUPPORTS in its own terms; row 49 ADDS |
| 229 | **The midnight-sun third of the year idles observing that needs a dark sky** (the least cold months). | provisional (CF-2 is an inference; REQ-204) | K09 row 15 (R1 L154; spine L121–122) | CF-2 SUPPORTS and ADDS an idle season; row 4 ADDS |
| 230 | **Old records are read through conventions fixed when they were made, and re-measuring them errs;** with no teacher across the gap, the check must come from outside or from the records. | contribution (R2 L215 rest UNVERIFIED) | K09 row 19 (R1 L491; R2 L215) | Row 21 SUPPORTS; row 59 NARROWS |
| 231 | **The city can never host its field;** its standing among peers rests on what it sends and who travels out. | contribution; seat clause conditional | K09 row 20 (R1 L197, L205, L209; R2 L206, L211–213) | Rows 5, 58, CF-9 SUPPORT; row 13 ADDS, conditional |
| 232 | **The practice leaves with its practitioners; structures and records remain, and the record outruns its witnesses.** A restoration that keeps one past erases another. | contribution | K11 row 9 (S2 L21, L29, L49, L51; R1 L36); K09 row 39 (R1 L355, L359, L380; full report WANTED) | Row 21 SUPPORTS (both) and NARROWS (K09); CF-5, row 59 (nowhere at all), row 40 SUPPORT |
| 233 | **Practitioners who seldom stand at their instrument;** a practice done at a distance renews the founding gap. | contribution (steps 2–3 lean on UNVERIFIED R2 L292, L300) | K09 row 28 | CF-3, row 21 SUPPORT |
| 234 | **The next practitioners take years to form, and are formed on the job, inside the work, not in a school;** the place's own practice may date from its first locally formed cohort. | contribution (K10 row 24's founding clause UNVERIFIED; human figures not carried) | K10 row 24 (R1 L203, L223); K11 row 43 (R1 L396; R2 L334) | Rows 21, 40 SUPPORT; row 25 SUPPORTS (K11); rows 25, 61: a candidate address in the location (K10, K10 Q-9); row 59 ADDS; list (d) |
| 235 | **No practitioners pass through; whoever does the work lives there,** so a lapse in a trade has no outside cover. | divergence under DEFICIT (one reader wrote "does not apply") | K10 row 10 (R2 L23, L34) | Row 40 SUPPORTS; row 32 ADDS a named absent channel |
| 236 | **The instruments cannot take everyone the function draws;** the refused are outside it by a result that looks fair. | conditional | K09 row 29 (R1 L265, L268, L271; R2 L287–288, L314) | Row 19 ADDS, conditional |
| 237 | **A lost night is lost, and no rule gives it back;** the loss reads as weather. | contribution (the 20–35% figure UNVERIFIED) | K09 row 30 (R2 L313; R1 L294) | Row 54 SUPPORTS |
| 238 | **A population held by the work is as durable as the work;** the city cannot hold by its own means residents its work no longer holds (exposure, not an event). | contribution | K09 row 37 (R1 L382; R2 L354, L364; R1 L522 UNVERIFIED) | Row 35 SUPPORTS; row 19 ADDS; row 56 SUPPORTS |
| 239 | **Cut off from culture made elsewhere;** residents make their own (mechanism only). | contribution | K10 row 31 (R2 L285, L294) | Row 29 SUPPORTS; rows 48, 19 ADD |
| 240 | **What residents build outside the function has no standing and can be ended from outside;** survival by entering the institutions. | candidate (K10 Q-12; R2 L284 UNVERIFIED in part) | K10 row 32 (R1 L286, L300; R2 L285) | Rows 19, 47 ADD |
| 241 | **A one-competence town offers little outside the competence;** life outside it falls to private rooms. | contribution (one snippet UNVERIFIED) | K10 row 44 (R2 L414, L420, L429) | Rows 48, 19 SUPPORT |
| 242 | **Its defining work happens on its own site;** only its outputs and the relay's far end are elsewhere. | divergence stated | K10 row 45 (R1 L432–433) | CF-9, row 17 SUPPORT |
| 243 | **Dry air builds static:** a first consequence for row 6, to check at Step 3; nothing about bodies. | provisional | K11 row 23 (R1 L134) | Row 6 ADDS |
| 244 | **The work counts in no events;** its keeping goes unmarked until it lapses. | provisional | K11 row 42 (R3 L369, L371) | Rows 17, 55 ADD |

*Does not apply (DEFICIT):* K11 rows 29, 36. *Held, not carried:* K11 row 10 (a working place that forms nobody; K11 Q-2).

### STANDING COST

| # | Contribution to Kunlun (merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 245 | **Restraint: holding the city's own warmth, light, building and emissions back from its instruments,** a category of task renewed by every warm space and every device; where the quiet is spectrum, a monitoring trade. Who pays: everyone, in where they may warm, light or build. | K09 row 16: contribution, a physical inference (REQ-204); K10 row 34: candidate, held for Step 3 (K10 Q-14); K11 row 14: provisional (REQ-204) | K09 row 16 (R1 L127, L145, L152, L154; R2 L133, L163, L166); K10 row 34 (R2 L280); K11 row 14 (R1 L65; R3 L83) | Row 39 SUPPORTS; row 8 ADDS a conflict (K09 row 74); row 2: a narrowing held; row 17 ADDS (K11); row 12 ADDS (the watcher crosses the distance); list (f) ADDS |
| 246 | **A record others use must be checked as well as kept, and reduced:** both regenerate with every entry, by many hands credited to the few who observe. | contribution (K09 row 10's hiring details UNVERIFIED); size open (K09 Q-2) | K09 row 10 (R1 L33); K09 row 11 (R2 L24–28; R1 L35) | Row 17 SUPPORTS, ADDS (checking) and NARROWS (reductions); row 21's failure SUPPORTS |
| 247 | **Upkeep of running things is a named, visible trade,** often the larger share (one unit always out; calibration each night); **its lapse is silent first** (its preventive half; the back, not the front) **and can end in collapse.** In deep cold machines are kept running rather than stopped (machines only; nothing for bodies). | contribution | K09 row 40 (R1 L359, L379–380; report WANTED); K09 row 46 (R1 L419–436, L452); K10 row 11 (R2 L30); K10 row 46 (R2 L413; pipes clause UNVERIFIED); K11 row 24 (R1 L153, L172; R3 L154) | Rows 9, 22 SUPPORT; rows 54–55 NARROW (a path from lapse to collapse; K09 Q-8) and ADD a spatial form (K10); row 43 SUPPORTS; list (e) ADDS |
| 248 | **Competence and series are kept only by scheduled acts:** seasonal re-drilling; a daily measurement through every holiday by a very small named team, so the costliest season is carried by the fewest. | contribution | K10 row 47 (R1 L433, L439); K11 row 16 (R3 L47, L61; R2 L31) | CF-5, row 17 SUPPORT; CF-2 ADDS |
| 249 | **Upkeep and outdoor work gather in the light months,** the least cold and the observing off-season: observe in the dark, repair in the light. | K09 row 47: provisional; K10 row 12: held reserved, not counted (UNVERIFIED R1 L59, R2 L65) | K09 row 47 (R1 L430, L434, L536); K10 row 12 (R2 L43) | CF-2, row 4 ADD; row 9 ADDS (when the upkeep is paid) |
| 250 | **The made night is plural:** the work's clocks are set by the sky and by the counterparty; outside the polar night watch crews rest by day and the city keeps two rests; telling everyone affected is a continuing task. The night is made, not given. | K09 row 32: contribution, its polar-night half (b) provisional; K11 rows 25, 38, 50: contribution | K09 row 32 (R1 L283, L286, L292–293; R2 L291); K11 row 25 (R1 L170; R3 L155); K11 row 38 (R1 L317–318, L339; R3 L296, L299); K11 row 50 (S1 L88; R3 L454) | Row 10 SUPPORTS; spine RF-13 SUPPORTS outside the polar night and ADDS a second clock; row 18 NARROWS |
| 251 | **The judging of instrument time regenerates every cycle,** carried by the community it judges. | conditional (allocation unwritten) | K09 row 31 (R1 L270–273; R2 L281–284) | Row 17, list (e) ADD |
| 252 | **In a shortage, loads are ranked, and what is cut depends on what is short:** short of power, comfort is cut first and the clock and instruments are kept (an instrument that takes days to restart is not cut without breaking something); short of hands, the research is cut first and the upkeep kept. | contribution (both) | K09 row 41 (R2 L354); K11 row 30 (S1 L42; R1 L224, L237) | CF-2's provisional third order: NARROWS (K09) / SUPPORTS (K11); row 55 SUPPORTS; rows 10, 18 ADD |
| 253 | **Removal is a standing export,** and leaving the ground clean after each working episode is a separate task, the first dropped: the cold keeps discards as freely as seeds. | provisional (REQ-209); K11 row 51 conditional on spine RF-7 | K11 row 12 (R2 L72; R1 L68); K11 row 51 (R3 L451; R2 L404) | Row 1's other face ADDS; spine Q-3 NARROWS (removal has an object); row 11 ADDS; CF-9, row 30 ADD (provisional) |
| 254 | **A distributed energy cost can be made visible:** as a standing request to everyone, as a public gauge on the store, or as a shared chore. | K11 row 13: contribution; K10 row 40: candidate, not counted (RF-9); K10 row 33: contribution, supports by contrast | K11 row 13 (R2 L66, L72); K10 row 40 (R2 L344); K10 row 33 (R2 L279) | Row 8: NARROWS (K11); SUPPORTS by contrast, NARROWS only conditionally (K10; K10 Q-13); rows 43, 56, 62 bear |
| 255 | **Keeping an inherited built stock is permanent, permission-bound work, and each restoration chooses which past to keep.** *Divergence:* there the ground settles; on the dome what lies still is kept for nothing. | contribution | K11 row 15 (S2 L22, L29–30, L43, L49; S3 L37, L50, L85) | Row 22 SUPPORTS and ADDS; CF-5 SUPPORTS; row 43 comparable only; axis SUPPORTS by contrast |
| 256 | **A joint or shared facility's relation is a continuing cost:** a share of use bought with a share of upkeep; availability booked as a base load apart from use; a reserve against the supplier's lapse. | K11 rows 31, 37: provisional, after §22 (one root, K11 row 73); K10 row 26: candidate | K11 row 31 (R1 L217, L225–226, L231, L235; R3 L229, L246; S1 L42); K11 row 37 (R3 L293; R1 L340); K10 row 26 (R2 L233) | CF-4, list (b) ADD candidate frames; row 22 NARROWS; row 26 ADDS; row 56 ADDS |
| 257 | **Measuring the city's own footprint on its records,** so that keeping the record clean is itself a record to keep. | provisional (rests on SOURCED R3 L390; R3 L389 UNVERIFIED not rested on) | K11 row 44 | Row 14 ADDS; row 17 bears |
| 258 | **Observing must be guarded from orbital objects, which the relay serves.** | candidate, provisional (R1 L500 UNVERIFIED beside SOURCED R1 L213) | K09 row 22 | Row 13 ADDS (a possible physical interference between the two purposes) |
| 259 | **Material practice outdoors is bounded by the material's own cold limit** (in kind; the figure not carried). | contribution, in kind | K10 row 17 (R2 L150) | Row 9 SUPPORTS in kind |

*Does not apply (STANDING COST):* K09 row 21; K10 rows 16 (with C's self-funding candidate held, K10 Q-6) and 27; K11 row 45.

### GRUDGING TOLERANCE

| # | Contribution to Kunlun (merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 260 | **Warming, lighting or other activity toward the instruments is forbidden by no admitted line, and its cost lands on the record,** not on the one who acts; it reads as a bad night's seeing or the city's ordinary need for room, found afterward as fewer good nights. | provisional (layout, REQ-203; physics, REQ-204) | K09 row 17 (R1 L60, L127, L145, L152–155; R2 L133, L137, L163); K11 row 17 (R1 L66–67; R3 L83) | Row 27, list (a) ADD; row 42 thickens; row 12, CF-3 SUPPORT and extend; row 55 SUPPORTS |
| 261 | **Going outside, and being present at one's own observation, is permitted and uncompensated;** alone, the cost stays private; paired or accompanied, a partner pays and the cost is seen. | K09 row 34: contribution; K10 row 35: candidate (provisional on frame Q-5); K11 row 33: provisional (placement K11 Q-7); K11 row 19: the opposite arrangement, recorded | K09 row 34 (R2 L313; R1 L271, L287); K10 row 35 (R2 L293–294, L304); K11 row 33 (S1 L46; R3 L79; R2 L65); K11 row 19 (R1 L67, L77; R3 L79) | Row 12, CF-3: SUPPORT (K09); split NARROWS / ADDS / SUPPORTS (K10); NARROW, conditional (K11) |
| 262 | **Outside the held work, life is permitted, unprovided and paid by the doer, and the cost is read as her own choice or her character:** staying without the work; approval without money; keeping what nobody keeps; every other use on the work's terms; empty time ("boring"); provision that follows the work. | contribution (K09 row 43's R1 L522 UNVERIFIED beside SOURCED R2 L364) | K09 row 43; K10 row 20 (R1 L117, L125, L142; R2 L149); K10 row 48 (R2 L413); K11 row 18 (R1 L27, L59, L67; R2 L40, L46); K11 row 26 (R2 L136); K11 row 46 (R1 L391–392; R2 L332, L339) | Rows 19, 41 SUPPORT; row 31 SUPPORTS in shape (K11 row 46); row 27 ADDS (K10 row 20) |
| 263 | **Working against the shared rest is permitted, often required, and unserved** by a schedule built around the shared night. | candidate, provisional on spine REQ-9 (K10 Q-11) | K10 row 28 (R2 L199, L232; R1 L201) | Row 10 SUPPORTS; row 18, spine RF-13 ADD |
| 264 | **A grievance is permitted and has no channel;** it surfaces late and in aggregate. | contribution | K10 row 29 (R2 L200) | Rows 47, 56, 62 SUPPORT |
| 265 | **Hazardous upkeep, protection late,** read as part of the job. | contribution | K10 row 41 (R2 L350) | Row 12, CF-3 SUPPORT |
| 266 | **The keeping trade is the larger, credited only when it fails.** | candidate | K09 row 42 (R1 L359, L380; R2 L361) | Row 17 NARROWS; list (a), (e) ADD |
| 267 | **Competing for instrument time is unforbidden; refusal reads as merit, though position partly decides.** | conditional | K09 row 33 (R1 L269, L272, L278; R2 L284, L298–299, L313) | List (a), rows 19, 47 ADD |
| 268 | **Hosting a guest is paid in observing hours; a side practice beside the work is paid in persuasion.** | candidates, conditional (guests; §22) | K10 rows 18, 19 (R1 L138, L144; R2 L141) | Row 27 ADDS; row 17, CF-2 SUPPORT |
| 269 | **A small holder's right is honored in time, not in turn, and paid for in waiting.** | contribution | K11 row 32 (R1 L225; R3 L229) | Rows 31, 41 SUPPORT |
| 270 | **On ground shaped by one work, other uses are interrupted, not forbidden, and the cost is framed as the price of a privilege, so it goes unclaimed.** | conditional (K11 Q-8, Q-11); K11 row 39 held conditional | K11 row 52 (S1 L78, L81–82, L88–89; R2 L404; R1 L485, L498); K11 row 39 | Row 27 ADDS, conditional; row 19, CF-3 ADD, conditional; row 12 SUPPORTS in kind |
| 271 | **The resident who observes or contributes for her own sake, without standing.** | candidate only, not adopted; Step 3.6 (K09 Q-5) | K09 row 23 (R2 L224); K09 row 49 (R2 L449, L477) | Rows 19, 48 ADD; row 12 SUPPORTS |

*Does not apply (GRUDGING TOLERANCE):* K09 rows 12, 48 and the second half of row 23; K10 row 13 and the family half of row 48; K11 rows
34 and 39 (as written), the visitor form in K11 rows 17–18, and the other tolerances named in K11 row 26.

**Counts:** STRENGTH 24 (rows 201–224) · DEFICIT 20 (225–244) · STANDING COST 15 (245–259) · GRUDGING TOLERANCE 12 (260–271).
**Given by two or more units, merged:** rows 206, 211, 213, 218, 219, 226, 227, 232, 234, 245, 247, 248, 249, 250, 252, 254, 256, 260,
261, 262 (20). No quadrant is silent in the group.

---

## Convergence across the group

*Checked only from what the unit files record (`DR-141` item 3; runbook L2620). A shared root counts once. Where a unit flags a possible
root as unchecked, it is counted once. The roots the units record: one national science funder behind #75 and #76 and part of #62, shared
with the official picks 1 and 3 (K09 row 68); #52 and #53 one institution (K10 row 54); #54, #55 and #57 one state science-town system
(K10 Q-17); one space-agency family behind #58, #60, #67 and #96 (K11 RF-14).*

| # | Practice, and the shared reason | Legs, by unit row | Connection checked | Counts | Bears on |
|--:|---|---|---|--:|---|
| 272 | **Isolation leads residents to build their own institutions of life** (reason stated at each leg: isolation) | K10 row 49: #56, #55/#57; K11 row 61: #58, #59, #97 | No link recorded between any K10 leg and any K11 leg; #55 and #57 one root. **Independent.** | **5** | Rows 19, 41, 48; content waits for the cultural synthesis; town-wide customs not carried at Kunlun's scale (K11 row 93) |
| 273 | **Inherited structures become the newcomer's founding core; the old practice is not shown to come with them** (reason: standing shelter is the cheapest start) | K10 row 56: #56, #54; K11 row 66: #58, #96, #97, #67 | K11 row 66 checks four countries and eras; K11 RF-14 says none of its rows 57–69 reached its picks through the agency root. No link recorded across units. **Independent.** | **6** | Rows 20, 21, 22; `DR-24` to `DR-26`; CF-5 |
| 274 | **Supplied from outside along a single line, no local source at a remote site** | K11 row 57: #58, #59, #97; K10 row 39 (#56, all supply came in); K09 row 64 (#62's site; #76 and #75) | K11's three independent. #75 and #76 share the funder: once. No link recorded between #56 and #76, but both are one state's federal science and the link is unchecked: counted **once together**. #62's site independent. | **5** | Row 56 (in the parent), rows 7, 15, 30, 44; the supplier stays a shared silence (K11 row 57) |
| 275 | **Protecting the sited-for condition (a dark, still or quiet sky; an empty area) from the place's own people, light, warmth, radio or growth** | K09 row 50: #48, #49, the on-site rules of #62/#76 (once); K11 row 58: #58, #97; K10 row 34: #55 (the town's growth against its sited-for forest) | #49 and #55 lie in one state; a shared protection practice is possible and unchecked: **once together**. #58's radio quiet and the on-site radio rules may share a professional practice: **once together**. #48 and #97 independent. | **4** | Row 2 (narrowing held), rows 8, 12, 16–17 of K09; rows 245, 260 here |
| 276 | **Never alone in a lethal outside; the risky act priced in accompaniment** (reason: a lone failure can be neither seen nor answered) | K11 row 60: #60, #58; K10 row 35: #55 | No link recorded among the three. K10 row 57's further leg (#56) rests on an UNVERIFIED line: not counted. | **3** | Row 12, CF-3 (row 261 here); the rule itself is Phase 7 |
| 277 | **Practice handed on by on-site overlap and written logs, not by a school on site** (reason: the people change; the work must not) | K11 row 63: #59, #58, #60; K09 row 65: #62's site (mentor shifts, operators' guides) | No link recorded; #62's operator is not the K11 agency family on any unit line. K10 row 50 (in-house teaching) gives a different reason: **not added**. | **4** | Row 59's capacity half, row 61, list (d); rows 218–219 here |
| 278 | **A distant authority's decision ends, moves or reshapes the work while the place stays** | K09 row 52: #48, #49, #75/#76 (once); K11 row 49: #97 | Counted on the **mechanism** only; whether the reason is the same is one K09 reader's reading, unchecked. #96's idling (K11 row 41) is a different act: not added. | **4 (mechanism)** | Row 13, CF-4, list (b); row 226 here |
| 279 | **A shared necessity becomes a shared room** | K10 row 59 (three independent); K11 row 70 | Evidence for the mechanism only; the meal does not transfer. | **mechanism only** | Row 211 here; Phase 4 question (K11 Q-13) |
| 280 | **Upkeep lapses first where it is not watched, after its payer changes** | K09 row 40 (#75), K10 row 46 (#57); K10 row 11 (#52, staff shortage: a different reason) | No link recorded. | **2**, with #52 as a further instance of a different reason | Rows 54–55; row 247 here |

*Checked and not counted across the group:* closure by perimeter and pass (K10 row 52; K11 row 56 pointers): its reason is secrecy or
security, Kunlun's is physics and safety. Upkeep as a large named share (K09 row 53, once; K10 row 42; K11 row 62, once): different
practices. A standing premium to hold people far from home (K11 row 68): pointer only. Two populations, specialists over a local upkeep
class (K10 row 55): a transcription risk, not a finding (K10 RF-14). The dead kept at the working place (K11 row 71; K09 RF-4 to RF-6;
K10 RF-11): pointers only.

**Unit-internal convergences, carried with their counts.** K09: row 50 (3), row 51 (3, K09 Q-10), row 52 (3 roots, mechanism), row 53
(once), row 54 (once, K09 Q-11), row 55 (not counted across picks), row 56 (4, one partly UNVERIFIED), row 57 (once), row 58 (not counted),
row 59 (3; Kunlun inverts it), row 60 (not a convergence), row 61 (4; divergence: at Kunlun the community is the whole city). K10: row 49
(two independent legs, evidence), row 50 (candidate, NOT SETTLED), row 51 (one root), row 52 (not evidence for Kunlun), row 53 (pointer
only), row 54 (once), row 55 (transcription risk), row 56 (2), row 57 (NOT SETTLED), row 58 (a root check), row 59 (3), row 60 (weak).
K11: row 57 (3 / 2), row 58 (2), row 59 (2), row 60 (2), row 61 (3), row 62 (1), row 63 (3), row 64 (3), row 65 (3), row 66 (4), row 67
(3), row 68 (3), row 69 (2), row 70 (evidence, not for the practice), row 71 (pointer only), row 72 (0), row 73 (1).

---

## What the group would move in the spine

*A proposal for Stage B2, never a rewrite. "Agree" means every unit that speaks to the part says the same.*

| # | Spine part | The group's proposal | Agreement or conflict (with unit rows) |
|--:|---|---|---|
| 281 | **(a) Grudging tolerance; rows 27, 42** | Row 27 moves from silent to present on provisional and conditional candidates (rows 260–271 here). Strongest across units: row 260 (activity toward the instruments, charged to the record; K09 and K11) and row 262 (life outside the held work, unprovided, read as choice; all three units). Row 42 (thinnest quadrant) is weakened, not removed. Counting is B2's, under spine Q-12. | **Agree** on the move (K09 row 62; K10 row 61; K11 row 74). **Conflict on counting:** K10's reader C would move G7's cell to "agreeing" and narrow row 42's note to G4 alone; K10's A and B and K11 (firm three: K11 rows 26, 32, 46) hold the candidates uncounted until their grounds settle (K10 Q-8; K11 Q-14). |
| 282 | **(b) CF-4 and row 13** | Re-read CF-4 against §22 at its source (`DR-147` item 1, entry 7 L2100), with the group's real forms beside it: closure or reshaping by a payer's decision (row 226); booked forms (share of use for share of upkeep; base fee and availability; reserve; statutory share; row 256); a disposition case at the scale of daily attendance (row 216); trust with unused enforcement (row 224). Row 13's divergence stands, **narrowed**: the parent-need half is the half sized and withdrawable from outside. Nothing is adopted before §22 is read. | **Agree** on the re-read and on waiting for §22 (K09 row 63; K10 row 62; K11 row 75). **Conflict:** K11's reader A reads the booked forms as running against "by disposition"; K10's B and C and K11's B and C offer a both-are-true reading on two objects (the book and the practice; attendance scale against labor-accounting scale) (K10 row 62; K11 Q-10). K11 adds that no pick shows a remote facility serving an outside need with nothing booked (K11 row 75). |
| 283 | **(c) The supply's address, row 56** | "In the parent" stands, **provisional**, supported on five independent legs (row 274); narrowed: no host community, so only the parent and the one neighbor on the highway (K10 row 9); privilege lasts while the parent values the work (K10 row 51); the city's place in the parent's priority order is what under-reporting would hide (K09 row 38). Adds search targets (seasonal bulk stock; a single line without redundancy) and two candidates (a reserve; a gauge). The supplier stays a shared silence. | **Agree** (K09 row 64; K10 row 64; K11 row 76). |
| 284 | **(d) Row 21's remedy; rows 25, 59, 61** | Row 25 (not a school) supported. Row 21 narrowed: the seam is one missing handover, at the founding (K10 row 27; K11 row 21). Row 59's handed-down form stays nowhere at all; its capacity half gains forms for Step 3.6 (rows 218–220 here). | **Agree** on rows 25, 21, 59 (K09 row 65; K10 row 65; K11 row 77). **Conflict on row 61:** K09 proposes moving it from "diffuse" to the city's own work, decided at Step 3.6 (K09 row 65, K09 Q-12; with K10's reader A, K10 Q-9); K10 (as written) and K11 keep "diffuse, provisional" until B2 reads every unit or spine Q-8 is ruled (K10 row 65; K11 row 77, K11 Q-15). |
| 285 | **(e) Rows 9 and 26** | Row 9 supported with a form: upkeep as a named, visible trade whose lapse is silent and can collapse (row 247). The "named or distributed" question leans to named for instruments; row 43's payer stays silent. | **Agree** on row 9 (K09 row 66; K10 row 66; K11 row 78). **Conflict on row 26:** K09 keeps the authority note **unplaced** until §22 (K09 row 66, Q-13); K11 places it **STANDING COST, provisional** (K11 row 78, Q-6); K10 leaves it standing as outside its picks (K10 row 66). |
| 286 | **(f) The shape, rows 51–52** | Reading W untouched (G7 withheld). Reading F stays **cost-dominant**; grudging tolerance thickens and may stay thinnest. New standing-cost candidates: restraint (245), removal (253), choosing which past to keep (255), a joint facility's continuing share (256), the footprint (257). A shape-level reading offered: **Kunlun is the summit and the town at once**, which real observatories keep apart (K09 row 67, Q-9). | **Agree** on both labels (K09 row 67; K10 row 67; K11 row 79). K09 says its unit adds strengths that are not costs (row 204's fixed conditions, row 205's absent altitude bill); K11 says its own unit adds none: each about its own unit, not a conflict. |
| 287 | **(g) The shared-root check** | Count once: the funder root shared by #75, #76, part of #62 and official picks 1 and 3 (K09 row 68; REQ-208); #52/#53; #54/#55/#57; the agency family #58/#60/#67/#96; cost-sharing #60/#67 (K11 row 73); possible roots #67/#97 and #58/#59, unchecked (K11 rows 59, 62). **G7 here partly shares G3's root:** a contribution that only restates a function-city's conditions counts once with G3. | **Agree** (K09 row 68; K10 row 68; K11 row 80). |
| 288 | **Rows 24–27** | Row 24 supported and widened (sameness over time; precision carried by maintenance trades). Row 25 supported. Row 26 per row 285. Row 27 moved. | **Conflict on row 24's support:** K09 widens it (K09 row 69); K11's reader A supports it with K11 rows 7, 35, 47, its reader C finds nothing added (K11 row 81); K10's reader A finds nothing beyond K10 row 42, its reader C would replace rows 24–27 with its own entries; written in K10 as "stand; weigh, do not replace on one unit" (K10 row 69). |
| 289 | **The named axis, row 64** | **Stands; not reopened.** Two proposals for the plain statement under it: what lies still **in the cold** is kept, what is kept warm is not (row 228; K09 RF-2); and the cold keeps what the city would rather shed as freely as what it means to keep, so keeping makes a removal cost (row 253; K11 Q-3). A new tension: the keepers' warmth spends the conditions the axis's free side depends on (K09 row 70). | **Agree** that the axis stands (K09 row 70; K10 row 70; K11 row 87). |
| 290 | **Rows 54–55, the two failure modes** | The modes stay; a path between them is stated (a lapse in upkeep can end in collapse; K09 row 71, Q-8); lapse has a spatial form (a kept front, a lapsed back; K10 row 72); fixed upkeep takes hands from the work first, with numbers (K11 row 86). | **Agree** (no unit opposes). |
| 291 | **CF-2's provisional third order** | Run as a both-are-true pair on different objects: short of power, the instruments and clock are kept and comfort cut (K09 row 72); short of hands, the research is cut and upkeep kept (K11 row 30). | **Conflict as written** (K09 NARROWS; K11 SUPPORTS), resolved here as two objects (row 252). |
| 292 | **Row 8 ("invisible")** | Stands as a statement about the cost; a visible form (a request, a gauge, a shared chore, a common hour) would be a separate object, once supply and layout are known. | **Conflict:** K11 row 13 NARROWS row 8 outright; K10 keeps it standing and narrows only conditionally (K10 row 73, Q-13). |
| 293 | **Row 2, and the two purposes** | Hold row 2's third-order narrowing for Step 3; add, held, a possible conflict between the city's warmth and its instruments' air (K09 row 74) and between the relay and the observed sky (K09 row 75; K11 RF-4). | **Agree** on holding (K09 rows 74–75, Q-1, Q-4; K10 row 73, Q-14; K11 row 82, Q-1). |
| 294 | **Spine RF-13, rows 10 and 18** | Supported outside the polar night; plural clocks (row 250); the relay's break of the night narrowed to one keeper on call (K11 row 20); narrowed for observing in the polar night only if Step 3 sets the twilight (K09 row 73, Q-7). | **Agree;** complementary narrowings. |
| 295 | **The deficit addresses, rows 56–62** | Row 56 supported (row 283). Rows 57, 58 stand. Row 59 per row 284. Row 60: all three units silent or untouched. Row 61 per row 284's conflict; if it moves, the count in row 62 changes (diffuse ×1 → 0; K09 row 76). Row 15's off-season, if written as a deficit, has its address in the latitude, nowhere at all, for B2 to confirm (K09 row 76). No new address is proposed. | **Agree** except row 61 (K09 row 76; K10 row 71; K11 row 88). |
| 296 | **Row 19's free share and reading F's chosen half** | Under `DR-147` item 1 the free share is 43.6%: 43.6% × 148,497 = 64,744.7 ≈ 64,745 (by hand; the raw §22 share on the spine's whole-population workforce convention; §22's own base not read, so partly stated). | From K10 row 63 only; K09 and K11 write their bearing conditionally on REQ-201. |
| 297 | **CF-7 and the early humans** | Supports the re-reading as two objects: at ~4,000 m real human work needs rotation, oxygen and acclimatization; robots are unaffected (K09 row 77; K09 RF-9). Gives no dates, numbers or rites. | K09 only; K11 offers no line on the communications-node period (K11 row 89). |

---

## Cautions carried

| # | Kind | Item, consolidated | Unit rows |
|--:|---|---|---|
| 298 | **Transcriptions, not carried** | Meals, messes, canteens, cafés, pools and lodges as places; whole-town customs, clubs' named content, festivals, carnivals, drinking and holidays (wait for the cultural synthesis and after it, `DR-140`); national groups and member-state evenings (origin is ancestry at the height); gate-and-pass regimes, launch zones and sirens (prohibitions are Phase 7; Kunlun launches nothing); human residencies, visitors and rotation; quotas and credentials as population rules; the naming authority of the sky; time services; the town laid out by job status. | K09 rows 79–81; K10 row 74; K11 rows 90, 92 |
| 299 | **Vivid details that do not follow** | Night lunches and canteens (residents recharge, they do not eat); cryogenic gloves; hurricanes, reservoirs, rafts, bears, stuffed animals; individual anecdotes (burned observations, a bomb, an effigy, a hoax); the commissary markup; the bathtub hierarchy; robots' bodies run like vehicles (needs the physiology file). Held until a written line supports them: the gauge and desire lines (K10 row 76). | K09 rows 82–84; K10 rows 75–76; K11 row 91 |
| 300 | **Sensitive histories, reported only** | War and siege, arrests and executions, camp and prison labor, displacement and lower payment of prior residents, exclusions by sex and origin, a land's own peoples separated from their land, nuclear tests, detention, colonial settlement, fatal accidents and crashes, political expulsions and a death in custody. None has a Kunlun counterpart; the early humans **joined** the robots and were neither forced nor displaced (`DR-147` item 2; K10 RF-13). Exclusions by status are not the model for the ban, which is a safety measure (`DEC-1201`, entry 7 L2111). | K09 rows 85–86; K10 row 78; K11 rows 90, 94 |
| 301 | **UNVERIFIED lines a contribution leans on** | K09: R1 L126, R2 L289, R2 L292, R2 L300, R1 L271, R1 L437/R2 L426, R2 L49 (1980s clause), R1 L522, R1 L500, R1 L294, R2 L297, R1 L378, R2 L363, R2 L380. K10: R1 L59, R2 L65, R1 L33, R1 L203 (founding clause), R1 L30 (not used), R1 L419, R2 L413 (pipes), R2 L416 (last sentence, withdrawn), R1 L60, R1 L361, R2 L284; one diarist under K10 row 30. K11: R3 L389, R1 L318, R3 L145, R2 L130, R3 L301, R3 L445 (secondary), R2 L397. Each is marked where used; no contribution rests on one alone. | K09 row 88; K10 row 79; K11 row 96 |
| 302 | **Physical inferences, not research** | Warmth and light spoiling seeing at a still, cold dome; orbital and radio interference; the polar night's twilight; the off-season coinciding with the least cold months; static; whether the ice under the instruments moves; whether debris persists. All for Step 3. | K09 row 89; K10 row 73; K11 rows 83, 101 |
| 303 | **Figures whose basis is stated** | Unit conversions by hand (mph and m/s); raw ratios (0.56 ÷ 0.17; 2,849 ÷ 254; 74,000 ÷ 4,500, not a count of support dives); ~180 mm a decade on the design-grade 18 mm a year, basis unverified; 26.2% and 43.6% quoted from `DR-147`, not derived; 43.6% × 148,497 on the flat national value, §22's base unread; shares of crew time, of workforce and of nights stayed are three objects and never compared as one figure. | K09 row 90; K10 rows 42, 63; K11 rows 30, 99 |
| 304 | **WANTED documents** | K09: the 2024 report on the collapse; the computers' discipline study; #49's post-2019 status; the array's land folder; a yearly-cycle report; per-country categories; a blockade article. K10: a project history of #56's commissary; the club-movement studies; the youth-cooperative study; a forest-management study's end; a lab bulletin; an annual report; crew oral histories. K11: a land-use agreement; the #97 area reviews and rules; crew-criteria text; staff-college papers; a station strategy and mining-community history; the space center's archives. To the developer's WANTED list, not worked around. | K09 row 91; K10 row 82; K11 row 100 |
| 305 | **Coincidences, not ties** | Picks lying in the country behind one of Kunlun's origin rows; one pick in the country of a stock `DR-147` names for the early humans; a newspaper title sharing the national language's name. Nothing carried (`DR-19`). | K09 row 92; K10 row 77; K11 row 95 |
| 306 | **Names** | A place near #75 shares its name with a Tepenian location: not named. This file names no pick place at all. | K09 row 93 |
| 307 | **Scale** | Every pick's population lies between 0 and about 7,000; Kunlun's is 148,497. Mechanisms are taken; town-wide customs are not, until the deferred Band-5 decomposition (`DR-4`). | K11 row 93; K11 RF-15 |
| 308 | **The labor figure** | §22 governs (26.2% mandated, 43.6% free); nothing here writes the function as unordered or the free share as 69.8%. | K09 row 97; K10 row 63; K11 row 99 |
| 309 | **Process** | K09: two readers ran `wc -l` once on their own output file, recorded. K10: the spine's Read display showed 763 lines where `wc -l` gives 762 (harmless). K11: sources flagged by the rounds (one AI-generated page, not used); conflicts the rounds left open (no contribution rests on them); two words in no round's line. | K09 row 94; K10 RF-1; K11 rows 97–98, 101 |

---

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 310 | **Step 2 amendment** | Stage B2 reads this group profile (rows 201–271), its convergences (272–280) and its proposals (281–297) beside the spine and the other five groups; the candidates go uncounted until their grounds settle; "does not apply" entries are results, never filled by analogy from another unit. | K09 row 95; K10 row 84; K11 rows 102, RF-12 |
| 311 | **Step 2 amendment** | CF-4, row 13's third order, row 19's free share, row 26 and every payer reading re-read against §22 at its source, with rows 216, 224, 226, 256 here; keep the attendance scale and the labor-accounting scale apart. | K09 row 97; K10 row 85; K11 rows 103, 107 |
| 312 | **Step 2 amendment** | The internal conflict, warmth and growth against the seeing (rows 225, 245, 260), and the relay against the observed sky (row 258), run through the both-are-true test beside CF-1 and CF-3. | K09 row 96; K11 row 106 |
| 313 | **Step 2 amendment** | The tolerance candidates (281) and the standing-cost candidates (245, 253, 255, 256, 257) for both shape readings. | K11 rows 104–105; K09 row 96 |
| 314 | **Step 2 amendment** | The shared-root rule for G7 against G3, and the funder, institution, state-system and agency roots (287). | K10 row 87; K09 row 68; K11 row 80 |
| 315 | **Step 2 amendment** | The two-populations divergence: Kunlun's upkeep and function share one population, with no status gap imported. | K10 row 86 |
| 316 | **Step 2 amendment** | The pointers on the dead and on places closed to a category of people, carried unchanged as a separate block outside the quadrants, for the work `DR-149` places after the DCI. | K09 row 98; K11 row 108; K10 RF-11 to RF-13 |
| 317 | **Step 3** | Physics: clear nights and gusts; what the city observes by; the polar night's twilight; whether a warm, lit, populated settlement spoils its own sky (heat, light, exhaust, vibration, radio) and at what distance; orbital interference; the relay's bands against any observing; static in very dry cold air; whether the ice under the instruments moves; whether work debris persists. | K09 row 99; K10 row 91; K11 rows 109, 113 |
| 318 | **Step 3** | The supply's form: continuous or bulk and seasonal; the stock for the dark months; a single line without redundancy; whether the parent funds presence; visible or invisible warmth; a reserve; a gauge. | K10 row 92; K11 row 110 |
| 319 | **Step 3** | Step 3.6, the Unrecognized Instrument, on row 59's capacity half and row 61: practitioner-written logs, the successor trained on site, in-house formation by working keepers, acquisition from a living institution elsewhere; credited contribution without membership; the resident observing for her own sake; whether the city checks its readings of inherited records. | K09 row 101; K10 row 88; K11 row 111 |
| 320 | **Step 3** | Verify the UNVERIFIED lines contributions lean on (row 301) and the WANTED documents (row 304); find a second source for the disposition case (row 216). | K09 row 102; K10 row 89 |
| 321 | **Step 3** | Series instruments or rotating arrays; where records are kept, cold or warm; the relay's physical requirement (on-call or continuous); the season split in the midnight-sun months. | K09 row 100; K10 row 90; K11 row 112 |
| 322 | **Phase 2** | The inverted year: watching in the dark, preparing and mending in the light; the polar night's observing in the clock day if the twilight allows. | K09 row 103; K10 row 93 |
| 323 | **Phase 3** | Instrument time as a scarce good beside warmth; the allocation round; the free share (43.6%) and how much turns to the function; real-world comparables for the labor accounting (upkeep's claim on time; use-share and cost-share; base load; single-line supply); the baseline's upkeep as resident work. | K09 row 104; K10 row 94; K11 row 114 |
| 324 | **Phase 4** | Two nights on one clock; the off-clock trades unserved; the keeping trades and their standing; warmth paid unseen beside instrument upkeep paid by named trades; restraint near the instruments; whether warm rest is taken in common; the store made visible; a questioner outside the trade; life outside the function as self-made; unprovided time read as character; the work with no success event; the season crossings. | K09 row 105; K10 row 95; K11 row 115 |
| 325 | **Phase 5** | Outflow: the site-bound and portable halves; contact, not supplies, in a crisis; the city's place in the parent's priority order; no host community, so every service comes along Hwy 37; a user body wholly away; the joint outpost's possible form (one timeline, lending, a continuing share of upkeep); the subnet question. | K09 row 106; K10 row 96; K11 row 116 |
| 326 | **Phase 6** | The long series and unchangedness as worth; the seam; records read through fixed conventions; the record outliving its making, kept here by the place; the record that outruns its witnesses; the kept front and the lapsed back; the inherited building without the predecessor's practice. | K09 row 107; K10 row 97; K11 row 117 |
| 327 | **Phase 7** | Who allocates instrument time; who keeps the clock and the work's second clock; any written restraint near the instruments (zones, quiet rules); pairing and excursion notices outdoors; waste rules; trust-based compliance; a grievance with no channel; self-made institutions ended or absorbed; who decides the facility's continuation; the human-presence ban as a safety measure. Law waits for the DCI. | K09 row 108; K10 row 98; K11 row 118 |

---

## Questions, consolidated

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-201 — The city's own warmth, light, activity and emissions near its instruments: where does it go, and may row 2's third order be
  narrowed now?** (K09 Q-1, K09 Q-4; K10 Q-14; K11 Q-1, K11 Q-4.) **Recommended (PROVISIONAL):** not narrowed before Step 3. Write the
  restraint as a standing-cost candidate (row 245), the unauthored cost to the record as a grudging-tolerance candidate (row 260) and the
  conflict as one property on two objects; hold radio and orbital interference unplaced and uncounted; no rule invented.
- **Q-202 — Row 26's authority note: unplaced or STANDING COST?** (K09 Q-13; K11 Q-6.) **Recommended (PROVISIONAL):** STANDING COST,
  provisional, as K11 proposes, written only after §22 is read at its source, with "who decides" (row 47) kept beside it for Phase 7.
- **Q-203 — Under `DR-147`, may CF-4 carry "a mandate on the book, the work done by disposition in practice" beside the booked forms, and
  is self-funded work a standing cost?** (K10 Q-6; K11 Q-10.) **Recommended (PROVISIONAL):** offer both readings as candidates on two
  scales only after §22 is read; self-funding is not a standing cost under `02` §3.1 and goes to the CF-4 re-read as a comparable.
- **Q-204 — Does row 61 move from "diffuse", and what does the group's formation evidence weigh?** (K09 Q-12; K10 Q-9, K10 Q-15; K11 Q-2,
  K11 Q-15.) **Recommended (PROVISIONAL):** keep "diffuse, provisional" at B2; record on-the-job formation (rows 219, 234, 277), the
  practitioner-written record (218) and acquisition elsewhere (220, peer-required) as evidence; decide with Step 3.6. Pick 4's note excludes
  that pick's university setting only.
- **Q-205 — May the tolerance candidates enter B2, and how are they counted?** (K09 Q-5; K10 Q-7, K10 Q-8, K10 Q-12, K10 Q-16; K11
  Q-14.) **Recommended (PROVISIONAL):** yes, each as provisional or conditional with its ground; none counted in the shape until its ground
  settles; candidates that only restate the function count once with G3.
- **Q-206 — Is going outside alone a grudging tolerance or only a narrowing of row 12?** (K11 Q-7.) **Recommended (PROVISIONAL):** a
  narrowing of row 12 and CF-3; offer it to row 27 only if no written pairing practice is found.
- **Q-207 — May the "work's calendar charges those on its ground" mechanism enter, and does a pick's town count?** (K11 Q-8, K11 Q-9,
  K11 Q-11.) **Recommended (PROVISIONAL):** a conditional candidate until it is written whether the work imposes windows on the city's
  own ground and residents; a pick's researched town counts as its sub-part, weighed lower where it rests on that town alone.
- **Q-208 — Series instruments or rotating arrays?** (K09 Q-3.) **Recommended (PROVISIONAL):** carry both as a both-are-true pair until
  the instruments are set.
- **Q-209 — Add the path from a lapse in upkeep to a collapse to rows 54–55?** (K09 Q-8.) **Recommended (PROVISIONAL):** yes, as a
  narrowing, not a new axis; it rests on one pick and a news summary (REQ-206).
- **Q-210 — The city at its instrument: a deficit or a divergence, and may "the summit and the town at once" stand as a shape-level
  reading?** (K09 Q-9.) **Recommended (PROVISIONAL):** a divergence stated with the deficit reading named; offered to B2, provisional on
  the layout.
- **Q-211 — Is the baseline upkeep done by the same population as the function, with no status gap imported?** (K10 Q-18.)
  **Recommended (PROVISIONAL):** yes; any internal gap is for Phase 3 or 4 on Kunlun's own terms.
- **Q-212 — Does row 8's "invisible" stand, and may a contribution propose an instrument no line writes?** (K10 Q-5, K10 Q-13; K11
  Q-13.) **Recommended (PROVISIONAL):** row 8 stands as a statement about the cost; a gauge, a request or a common hour is a candidate on a
  separate object, never counted or written as fact before the owning phase adopts it.
- **Q-213 — Convergence counting across shared roots.** (K09 Q-10, K09 Q-11, K09 Q-14; K10 Q-4, K10 Q-17.) **Recommended
  (PROVISIONAL):** once for any practice traceable to a shared funder, institution, state system or agency; independent where a practice
  arises from site physics at unconnected operators, after checking each.
- **Q-214 — Is removal a standing cost of Kunlun?** (K11 Q-3.) **Recommended (PROVISIONAL):** a B2 candidate tied to row 1's other
  face, provisional until it is written what the city discards.
- **Q-215 — Where do the pointers on the dead live?** (K11 Q-12.) **Recommended (PROVISIONAL):** a separate pointer block outside the
  quadrants, marked reserved under `DR-149`; nothing written into any phase of this run.
- **Q-216 — The night: may RF-13 be narrowed, where does on-call keeping sit, and is the off-clock rest its own tolerance?** (K09 Q-7;
  K10 Q-11; K11 Q-5.) **Recommended (PROVISIONAL):** RF-13 stands outside the polar night, narrowed for the relay to one keeper on call and
  for the polar night only after Step 3 sets the twilight; on-call placement left to B2; the off-clock rest its own tolerance.
- **Q-217 — Does subnet membership carry anything like dues and votes?** (K09 Q-6.) **Recommended (PROVISIONAL):** not in-run; Phase 5.
- **Q-218 — Do picks in an origin row's country risk a heritage reading?** (K10 Q-1.) **Recommended (PROVISIONAL):** no, if B2 states
  that G7 is structural and no finding rests on a pick's country.
- **Q-219 — Is turning observations into the catalog a large trade?** (K09 Q-2.) **Recommended (PROVISIONAL):** in kind only, no size.
- **Q-220 — Do remote-station town-wide customs apply at Kunlun's scale?** (K11 Q-16.) **Recommended (PROVISIONAL):** no, as town-wide
  practices; re-read at sub-location scale after the Band-5 decomposition.
- **Q-221 — Users mostly elsewhere: STRENGTH or DEFICIT?** (K10 Q-3.) **Recommended (PROVISIONAL):** DEFICIT as a divergence (row 235),
  with the user body wholly away kept as a separate provisional STRENGTH object (row 206).
- **Q-222 — #54's standing cost: the reserve, the single seam, or retention?** (K10 Q-10.) **Recommended (PROVISIONAL):** the reserve
  (row 256) and the divergence (no rotation, one seam); retention not carried.
- **Q-223 — #56's claim label.** (K10 Q-2.) **Recommended (PROVISIONAL):** the round's own label, CONFIRMED with three corrections.
- **Q-224 — To the orchestrator: EXEMPT for a positional PROOF line carrying only real-world pick names?** (K09 Q-15.) **Recommended
  (PROVISIONAL):** no, since the brief names pick places freely; this file needed no EXEMPT line.

### Reserved findings, consolidated (found, not adopted)

- **RF-201 — Pointers on the dead, memorials and places closed to a category** (K09 RF-4, RF-5, RF-6, RF-8, RF-15, RF-17; K10 RF-11, RF-12,
  RF-13; K11 RF-13, rows 53–56). Pointers only, for the work after the DCI (`DR-149`); no mechanism, rite, layout or monument.
- **RF-202 — The human body's limits at real high sites managed by graded rules, not a ban** (K09 RF-9). Bears on `DR-147` item 2(c) and
  CF-7's re-reading; no dates or numbers.
- **RF-203 — Who keeps the clock** (K09 RF-1, RF-14). The observatory as clock-keeper; a clock that stops when fuel runs out. Phase 7.
- **RF-204 — The cold keeps only what is kept in the cold** (K09 RF-2). Proposed for the plain statement (row 289).
- **RF-205 — The light months as idle and repair season; the season crossings as points of disruption** (K09 RF-3; K10 RF-4; K11 RF-9).
- **RF-206 — The surface keeps traces: routes and discards** (K10 RF-7; K11 RF-6). Wait on spine RF-7's Step 3 check and on REQ-209.
- **RF-207 — Allocation's shadows** (K09 RF-10, RF-11, RF-12): the reviewers' silence; early luck does not compound; the allocator's
  advantage. Phase 7.
- **RF-208 — A lapse can become a collapse** (K09 RF-13). Q-209.
- **RF-209 — Carriers of practice** (K09 RF-7, RF-18): contribution credited without membership; practitioner-written guides. Step 3.6.
- **RF-210 — The wind threshold by hand** (K09 RF-16), until gusts are known.
- **RF-211 — The shared hour as the place of exchange; a public gauge** (K10 RF-3, RF-9). Candidates only.
- **RF-212 — A representative body where the employer is the state; freedom felt as distance** (K10 RF-5, RF-8). After the DCI.
- **RF-213 — The polar arts program's terms; the kept front and the lapsed back** (K10 RF-6, RF-10).
- **RF-214 — Two populations: a strong convergence with no ground in the place** (K10 RF-14).
- **RF-215 — Source and root checks** (K10 RF-2, RF-15, RF-16; K11 RF-14): an unsettled funding basis; shared authors; a cross-pick list
  not used as evidence; the agency-family root.
- **RF-216 — G7 here partly shares G3's root** (K10 RF-17; with K09 row 68 and K11 row 80).
- **RF-217 — `DR-147` item 1 supersedes the Half B reasoning for Kunlun** (K11 RF-1).
- **RF-218 — The city may be the main threat to its own asset; the relay against the observing** (K11 RF-3, RF-4). Step 3.
- **RF-219 — Presence as a parent need** (K11 RF-5). Would give CF-4 a third object.
- **RF-220 — The first handover after the founding as a risk point** (K11 RF-7); **static in dry air** (K11 RF-8).
- **RF-221 — Real framings of a cost as choice or privilege** (K11 RF-10, RF-11). Not adopted as Kunlun's voice.
- **RF-222 — "Does not apply" entries are results; scale; nationality coincidences** (K11 RF-12, RF-15, RF-16).
- **RF-223 — A display line count** (K10 RF-1); **"subarctic" unsettled** (K11 RF-2). No content turns on either.

### Requests, consolidated

- **REQ-201 — `16` §22 at its source,** with its base population (K09 REQ-1; K10 REQ-3; K11 REQ-1; carries spine REQ-7). *Sensitivity:* high.
- **REQ-202 — To the orchestrator: the graph hook** (K09 REQ-2; K10 REQ-1; K11 REQ-2). It fired on every Read here too; disregarded
  under `DR-145` item 2, with `DR-6`.
- **REQ-203 — A physical layout** (K09 REQ-3; K10 REQ-2; K11 REQ-7; carries spine REQ-11): the instruments' distance from the warm
  interior; whether rest is taken in common; where records lie, cold or warm. *Sensitivity:* high for rows 245 and 260.
- **REQ-204 — Step 3 physics** (K09 REQ-4, REQ-5, REQ-6; K10 REQ-7; K11 REQ-3): clear nights and gusts; what the city observes by; seeing
  near warm buildings; orbital and radio interference; twilight; ice movement; whether the function closes ground or sky to residents.
- **REQ-205 — The physiology files and the frame's reserved readings** (K09 REQ-7; K10 REQ-4; K11 REQ-5; carries spine REQ-4): what a
  resident emits and how warm her rest must be; lifespans and arrival already formed.
- **REQ-206 — The WANTED documents** (K09 REQ-8, REQ-10; K10 REQ-8; K11 REQ-8), by hand where the web cannot reach.
- **REQ-207 — The supply's form and the relay's requirement** (K10 REQ-5, REQ-6; carries spine REQ-5, REQ-9).
- **REQ-208 — The official picks' research rounds, for B2's shared-root check** (K09 REQ-9).
- **REQ-209 — What the city discards and where it goes** (K11 REQ-4).
- **REQ-210 — The joint agreement's terms and the outpost's cost-sharing** (K11 REQ-6).

---

*Note on the PROOF blocks below: no positional line carries a name the brief forbids, so no EXEMPT line is needed and the blocks run in
list order. The QUOTE for entry 7 is taken from a line that names no stock.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST:    it.**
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
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K09.md
LRANGE: 58-401
LINES: 344
L1: ## Claims tested
LMID: | 87 | Uncorroborated origin story | The #49 series instrument's reported origin (R1 L126) | Not used; only its UNVERIFIED replacement date appears, as a note not leaned on (row 13; SP-5). | A · C |
LLAST: ---
QUOTE: *Proposals for Stage B, never a rewrite.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K10.md
LRANGE: 60-422
LINES: 363
L1: ## Claims tested
LMID: | 61 | A 37; B (a); C (a) | **(a) The grudging-tolerance quadrant** (row 27 silent; row 42 thinnest) | **ADDS** candidates, all provisional, after Round 3: item 28 (work against the shared night, permitted and unprovided; B's strongest, Q-11); item 35 (a risky outdoor act priced in accompaniment, on frame Q-5); items 18, 19, 20 (hosting paid in observing time, a side practice paid in persuasion, approval without money: three objects, Q-7); item 29 (a grievance with no channel); item 41 (hazardous upkeep, protection late); item 48 (residents keep what nobody keeps). Withdrawn: B 121 (a watcher trade) and B 124 (families, shape only). **Split:** C proposed moving G7's tolerance cell from silent to agreeing and narrowing row 42's note that G4 and G7 are silent to G4 alone; A and B proposed candidates that are not counted until their grounds are settled. **Written:** the candidates go to Stage B uncounted; C's move is carried as a proposal for Stage B (Q-8). | Items 18–20, 28, 29, 35, 41, 48 |
LLAST: ---
QUOTE: **Two independent legs, the same reason stated at both (R2 L365; R2 L294): evidence** (`DR-141` item 3) that life outside the function is self-made in a place built for work and cut off (rows 19, 41, 48; rows 29–30, 58).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K11.md
LRANGE: 71-440
LINES: 370
L1: ## Claims tested
LMID: | # | Spine target | What this unit would move, add or leave standing | Grounds | Source |
LLAST: ---
QUOTE: **The supplier stays a shared silence** (row 44): G7 cannot name it.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: Until it is answered, the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form, and invents no mechanism, rite, place layout or monument.