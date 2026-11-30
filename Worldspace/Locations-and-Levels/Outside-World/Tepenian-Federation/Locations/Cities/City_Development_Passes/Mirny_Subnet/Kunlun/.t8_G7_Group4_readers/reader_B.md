# Reader B — Kunlun Step 2 amendment, Stage B1, G7 group 4 (K09, K10, K11)

## 0 · Reading log
- (started) Brief read in full. Output file created.
- List file read with Read: 7 entries, paths and spans agree with brief §0 item 3 (no disagreement).
- Entry 1 (runbook, 2540-2568 + 2614-2624; 29 + 11 = 40 lines), two Reads, one per span. First 2540 "# Step 2 — Build the spine"; middle (20th) = L2559 "   > other quarantined them. **Never report a shape..."; last L2624 "   it.**".
- Entry 2 (generators file, 106-124, 240-309, 357-424, 571-636; 19+70+68+66 = 223 lines), four Reads, one per span. First L106 "# 2. The generator stack"; middle (112th) = L379 "A location's function is what it is *for*..."; last L636 blank.
- Entry 3 (spine, FULL; wc -l = 762). Read in two consecutive Reads (1-385, 386-762) because one Read was refused for size; together exactly the whole file. First L1 "# Kunlun — ULM Step 2: the spine..."; middle (381st) = L381 "     conditions their work needs.** On the cost-dominant..."; last L762 "| SP-24 | **The EXEMPT mark on entry 10's...". (Corrected after the positional check: a first note here had put the middle one line early.)
- Entry 4 (K09, 58-401; 344 lines). A single Read was refused for size; read in three consecutive Reads (58-172, 173-287, 288-401) that together cover exactly the span. First L58 "## Claims tested"; middle (172nd) = L229 "| 87 | Uncorroborated origin story | The #49 series..."; last L401 "---". Picks #48, #49, #61, #62, #75, #76; rows 7-49 (tally S10/D13/SC11/GT9), convergence 50-61, moves 62-78, cautions 79-94, HF 95-108, RF-1..18, REQ-1..10, Q-1..15.
- Entry 5 (K10, 60-422; 363 lines). Read in three consecutive Reads (60-179, 180-299, 300-422) covering exactly the span (a single Read of the whole span would exceed the size cap, as with entry 4). First L60 "## Claims tested"; middle (182nd) = L241 "| 61 | A 37; B (a); C (a) | **(a) The grudging-tolerance quadrant**..."; last L422 "---". Picks #52-#57; contributions items 7-48 (K10 calls them items; cited here as "K10 row N"), convergence 49-60, moves 61-73, cautions 74-83, HF 84-98, RF-1..17, REQ-1..8, Q-1..18.
- Entry 6 (K11, 71-440; 370 lines). Read in three consecutive Reads (71-190, 191-315, 316-440) covering exactly the span, same reason. First L71 "## Claims tested"; middle (185th) = L255 "| # | Spine target | What this unit would move..."; last L440 "---". Picks #58, #59, #60, #67, #96, #97; rows 7-52 contributions, 53-56 pointers, 57-73 convergence, 74-89 moves, 90-101 cautions, 102-118 HF, RF-1..16, REQ-1..8, Q-1..16.
- Entry 7 (rulings, 2095-2121; 27 lines), one Read. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle (14th) = L2108 "| | |"; last L2121 "| **Files** | `Cities/Research_Logs/...".
- Positional check, read-only, with `sed -n 'Np'` inside each admitted range, done for all 21 positional lines before writing PROOF fields; `wc -l` on the spine (762) and the three unit files (491, 513, 522; whole-file counts, used only to confirm the spans lie inside them). Note: the Read display reported the spine as 763 lines; `wc -l` and `sed` give 762 (the phantom final line the standing lines warn of). Entry 2's last admitted line (L636) is blank (checked with `sed ... | cat -A`).
- No grep, awk or search run on any file. No other file opened. The graph hook fired on every Read; disregarded under `DR-145` item 2, with `DR-6`.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K09.md` | 58–401 (344 lines) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K10.md` | 60–422 (363 lines) | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K11.md` | 71–440 (370 lines) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED |

**Generators used:** **G7** only, the real-world inspiration generator, as the contract's G7 row gives it (`00.1_Step_MINUS-1_Input_Contract.md`
L250, as the spine cites it, spine §Canon opened "Generators used"), read through this group's three Stage A unit profiles. The spine's
other generators (G2, G3, G4, G5, G8) enter only as the spine rows a contribution bears on. G7 cannot move G2's physics (spine §1.4).
**Not opened:** the unit files' provenance tables (outside the spans), §22 of the industry sheet, the official picks' units, the research
rounds themselves, the city's culture, vision and megasheet files, the symbol files. **Exposure:** the unit files and rulings name other
locations and nations; read as method or national canon only, nothing carried. The national tower is referred to by role only.

**Pick key (real-world inspiration places; named freely, brief §3).** K09: #48 Royal Observatory Greenwich and the Nautical Almanac
Office · #49 Pulkovo Observatory · #61 International Astronomical Union · #62 telescope time allocation committees · #75 Arecibo
Observatory · #76 Very Large Array. K10: #52 CERN · #53 Arts at CERN · #54 JINR, Dubna · #55 Akademgorodok · #56 Los Alamos · #57 Star
City. K11: #58 Ny-Ålesund · #59 Alert · #60 the space station's partner crew allocation · #67 Esrange (with its staff town) · #96 Kourou ·
#97 Woomera. The one name collision a unit flagged (a neighborhood at #75, K09 row 93) is not written here.

**Conventions.** Citations take the form `K09 row N` (K10 calls its rows "items"; they are cited as rows). "Rnn L…" is that unit's
research line. Spine rows are written "spine row N". Standings are copied from the unit rows: **F** finding · **C** candidate · **Cd**
conditional · **P** provisional · **H** held · **U** leans on an UNVERIFIED line (the unit's own marking). Bearing verbs: SUPPORTS · ADDS ·
CONTRADICTS · NARROWS. Every contribution below is a statement about Kunlun at its height (Census I, 148,497 robots, robot-only), as each
unit adjusted it; no recommendation here is a rewrite of the spine.

---

## Group G7 profile by quadrant

### STRENGTH

| # | Contribution to Kunlun (as the units write it; merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 101 | **The work splits into a site-bound half and a portable half.** Observing the still dark sky, the relay through the thin air and the archive kept by the cold are bound to the dome; catalogs and processing travel. The parent's admitted needs fall on the site-bound half. | F (steps 2–3 adjustment) | K09 row 7 (R1 L20, L59) | 14 SUPPORTS; CF-9 SUPPORTS; 37 NARROWS (keeping splits into portable record and fixed conditions); 13 ADDS; list (f) ADDS |
| 102 | **A record is worth most where nothing about its making changes;** stillness extends to the instrument and to the record's frame (a catalog kept long holds its founding conventions on purpose). | F; one replacement-date note U, not leaned on | K09 rows 13, 18 (R1 L125, L491, L222–224) | 1 ADDS; 14, 17, 37 SUPPORT; 21 NARROWS (the founding seam is a break in homogeneity); 47 NARROWS (form and keeping may have different authors); 24 ADDS |
| 103 | **The record outlives the instrument; only its continuation is lost.** Divergence stated: the pick's record survived by leaving the site; Kunlun's is kept where it lies, by the cold. | F | K09 row 35 (R2 L361, L381); K09 conv. row 51 | 55 and the axis's plain statement SUPPORT; 1, 14 SUPPORT |
| 104 | **The altitude bill real high sites pay for staff is absent,** so the whole population lives at the instruments permanently, with no rotation. | F (acclimatization line U, not leaned on) | K09 row 24 (R1 L283, L285; R2 L290) | 3 SUPPORTS; 17 ADDS; 58 SUPPORTS by contrast |
| 105 | **The work's users are wholly away;** resident crews do the work for users who can never come, and trust in the record rests on the city's own checking. | P (K09: no admitted line says others request observations; K10: separate object, Q-3) | K09 row 25; K10 row 8 | 14 SUPPORTS; 17 NARROWS (the far end that notices a lapse is where the users are; K10); 58 SUPPORTS (K09) |
| 106 | **The scarce good is dark-season instrument time, and its calendar is the sky's own:** prepare in the light, observe in the dark. | F; third order P | K09 row 26 (R1 L265, L271 U, L303; R2 L313) | CF-2 SUPPORTS; 10 ADDS |
| 107 | **A judgement spread across those who propose** (distributed peer review), if instrument time is shared among residents. | C, Cd | K09 row 27 | list (d) ADDS, conditional |
| 108 | **In a regional crisis the city gives contact, not supplies.** Shelter practices are not sited here. | F | K09 row 36 (R2 L354) | CF-9 SUPPORTS; 18 ADDS a use |
| 109 | **Heavy outdoor work is rarely stopped by wind** (Kunlun's 3–5 m/s means against a real 8.94 m/s move limit; means, not gusts). | F (G2 figure read against a real threshold; RF in K09) | K09 row 44 (R1 L436) | 12 step (1) SUPPORTS |
| 110 | **Begun by taking up a site already working; inherited buildings outlive each role and become the community's center,** while no predecessor practice is shown carrying over. Builder a coordinate only. | F | K10 rows 21, 36 (R1 L200, L341, L358; R2 L202); K11 conv. row 66; K10 conv. row 56 | 20 SUPPORTS; 22 SUPPORTS; 37 SUPPORTS (K10); 21 consistent, NOT SETTLED (K10 row 21) |
| 111 | **The institution carries the town;** the work units are the social units. | F (K10 row 23); P (K10 row 22) | K10 rows 22, 23 (R2 L200, L202, L215, L216) | 14 ADDS; 47 NARROWS (an author for services, if the function's institutions provide them); 17 SUPPORTS |
| 112 | **Where the one daily need everyone meets is met in a shared place, the trades meet there.** At Kunlun the need is warm rest and charge, so the question is whether rest is taken in common; the meal itself is a transcription. | Cd C, not counted (K10); evidence, not for the practice (K11) | K10 row 7; K11 conv. row 70 | 8, 10 ADDS, conditional on a layout; 49 bears |
| 113 | **A duty held by disposition rather than by clock or enforcement.** Attendance held after the work clock was removed (one diarist); a rule-heavy place where enforcement exists and is unused. | K10: contribution on one diarist; K11: C, H (Q-10) | K10 row 30 (R2 L279); K11 row 48 (S1 L81–82) | CF-4 SUPPORTS at the scale of daily attendance (K10); CF-4 candidate held (K11); 10 two objects, a rest clock and a work clock (K10); 55 SUPPORTS (K11) |
| 114 | **A credentialed support trade under the headline competence,** whose work far outnumbers the headline work. | C | K10 row 42 (R1 L408, L433; R2 L416) | list (e) ADDS named form; 26 NARROWS; 9, 17 SUPPORT |
| 115 | **A practice acquired once from a living institution elsewhere, then kept by logged repetition.** A separate, peer-required address, not run in-run. | C | K10 row 43 (R2 L416) | 59 NARROWS; CF-5 SUPPORTS; list (d) |
| 116 | **A practice passes keeper to keeper without a school:** a register that records how a thing was done and by whom; a successor trained on site; practitioner-written guides. | C, for Step 3.6 only | K11 rows 8, 21; K09 row 65 and RF-18 | 59 capacity half ADDS; 21 SUPPORTS, and NARROWS (one missing handover, at the founding; K11 row 21); 25/61 NARROWS (formation on the job; K11 row 21) |
| 117 | **The asset is a condition or an absence (a quiet, an empty area, still dark air) that the work does not use up;** other uses of the place can wear it. | F as support of row 2; narrowing H for Step 3 | K11 rows 7, 35, 47 | 2 SUPPORTS; 24 SUPPORTS; RF-7 ADDS (A); 13 ADDS a possible relay–observing conflict (C) |
| 118 | **A jointly run facility works on one timeline and lends across the ownership line in a failure:** a form for the outpost staffed with the one neighbor on the highway. | P (terms unwritten) | K11 row 27 (R1 L222, L228; R3 L223) | 20 NARROWS / ADDS; 28 SUPPORTS |
| 119 | **No supply seam inside the city:** one body, one energy profile, so any store serves any resident. | F (first-order contrast) | K11 row 28 | 33 ADDS (a strength unnoticed) |
| 120 | **Continuity kept by availability, not presence:** core hours plus on-call duty with remote watch. | F on content; quadrant split (STRENGTH or STANDING COST, K11 Q-5) | K11 row 20 (R3 L154) | 18 NARROWS; spine Q-6 / REQ-9 NARROWS; spine RF-13 NARROWS (one keeper on call, not a crew) |

*Does not apply (STRENGTH):* K11 row 40 (the base's strengths for an existing town; no prior population, no function-built services).

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 121 | **The city cannot warm, light or grow itself near its instruments without spending the conditions its first purpose uses.** The erosion the real site suffered from outside would come, at Kunlun, from inside. | F (step 1 research; steps 2–3 adjustment); placement Q (K09 Q-1) | K09 row 8 (R1 L60) | 8 against 2 and 13: ADDS a conflict (K09 row 74); sharpens reading F |
| 122 | **A paying authority keeps the work it needs; others' dependence does not keep the maker.** The city's first-ranked work, astronomy, has the weakest claim on anyone above it, so it is what a lean year exposes first. | Cd on §22 (1993 clause sourced; 1980s policy U) | K09 row 9 (R1 L20, L39, L59; R2 L49) | 15 SUPPORTS; 44, list (c) SUPPORT; 13 ADDS its third order; CF-4 re-read (K09 row 63) |
| 123 | **The half of the work sized to outside demand is the half the parent can idle or withdraw;** the own-terms first purpose is the part no outside decision can idle. One line, no redundancy, a future decided by the parent. | F (K11 row 41, one source); F (K11 row 49); inferences marked | K11 rows 41, 49 (R3 L371; R2 L396; S1 L73) | 13 NARROWS; 7, 15, 56 SUPPORT; 30, 38 SUPPORT in kind |
| 124 | **What is kept warm is not kept by the cold.** The real losses came from war, fire and water in warm storage; "cannot be lost by neglect" holds only for what lies in the cold. | F | K09 row 14 (R1 L142; R2 L139) | 55, 1 NARROW; axis SUPPORTS; 49 ADDS a question |
| 125 | **The midnight-sun third of the year idles observing that needs a dark sky.** | P (what the city observes by is unwritten) | K09 row 15 (R1 L154) | CF-2 SUPPORTS and ADDS an idle season; 4 ADDS |
| 126 | **Records are read through conventions fixed when they were made; re-measuring archival data errs** without an outside check. | F (committee line sourced; rest of line U) | K09 row 19 (R1 L491; R2 L215) | 21 SUPPORTS; 59 capacity half NARROWS |
| 127 | **The city can never take its turn as host;** conditionally, it has no standing where the form of its record is set. | F; second half Cd | K09 row 20 | 5, 58 SUPPORT; CF-9 SUPPORTS; 13 ADDS, conditional |
| 128 | **Practitioners who seldom stand at their instrument;** a practice done at a distance renews row 21's gap. | F on its first order; steps 2–3 U | K09 row 28 (R2 L292 U, L300 U) | CF-3, 21 SUPPORT |
| 129 | **The instruments cannot take everyone the function draws; most who propose are refused.** | Cd (no allocation written) | K09 row 29 | 19 ADDS (refusal by allocation) |
| 130 | **A lost night is lost, and no rule gives it back.** | F; size NOT SETTLED | K09 row 30 (R2 L313; R1 L294 U) | 54 SUPPORTS |
| 131 | **A population held by the work leaves when the work ends.** A statement of exposure, not an event (no defining event at the height). | F (one quotation U) | K09 row 37 (R1 L382; R2 L354, L364) | 35 SUPPORTS; 19 ADDS; 56 SUPPORTS |
| 132 | **A practice lives in its practitioners: buildings and records cross a gap, the practice does not, and the record outruns its witnesses.** Divergence: the pick keeps living veterans; Kunlun has none (`DR-25`). | F | K09 row 39 (R1 L355, L359, L380; report WANTED); K11 row 9 (S2 L29, L49, L51) | 21 SUPPORTS (K09: and NARROWS); CF-5 SUPPORTS; 59 handed-down form SUPPORTS; 40 SUPPORTS |
| 133 | **Supplied from outside along one line:** no host community, so the parent and the one neighbor are the only address; the supplier's calendar dates the city's stoppages; the stock on hand is the margin; in shortage the parent ranks its users. | P (the supply is unwritten, spine REQ-5) | K09 row 38 (R2 L354); K10 rows 9, 38 (R1 L35, L352, L354; R2 L27–30); K11 rows 11, 22 (R1 L37, L43, L78, L152–154) | 56 SUPPORTS; 56 NARROWS (no host town, K10 row 9); 38 SUPPORTS; 44 ADDS a search target; 7 SUPPORTS; 30 SUPPORTS (provisional); CF-2 ADDS (K11) |
| 134 | **The next practitioners are formed inside the work, not in a school, and forming takes years;** practitioners imported first, local ones decades later. Human figures not carried. | F (K10 row 24: founding claim U); C (K11 row 43 third step, inference) | K10 row 24 (R1 L203, L223); K11 row 43 (R1 L396; R2 L334) | 25 SUPPORTS; 21, 40 SUPPORT; 59 capacity half ADDS; 25/61 candidate address in the location (K10, Q-9) |
| 135 | **Kunlun is the summit and the town at once:** residents live at the instruments, nobody commutes to them or passes through, and every comfort of the town is a cost to the summit. | Label split: K09 deficit reading named, divergence stated (Q-9); K10 divergence under DEFICIT (Q-3); K11 does not apply as a deficit. Radio clause Cd (K09). | K09 row 45; K10 row 10; K11 row 36 | 3 divergence; 49 ADDS a question; 40 SUPPORTS (K10); 32 ADDS the absent visiting practitioner (K10); 18 against 13 possible conflict (K09, Cd) |
| 136 | **The pick's site was chosen for its supply; Kunlun's was not:** chosen for the sky and the signal. | F (divergence) | K10 row 25 (R1 L200; rulings L2100, L2111) | 7, 56 SUPPORT |
| 137 | **Cut off from culture made elsewhere; residents found their own.** Mechanism only; content waits. | F | K10 row 31 (R2 L285, L294) | 29 SUPPORTS; 48, 19 ADD |
| 138 | **What residents build outside the function has no standing and can be ended from outside,** surviving only by entering the institutions. | C (K10 Q-12); youth-cooperative line U | K10 row 32 | 19, 47 ADD a characteristic failure (provisional) |
| 139 | **No outside hand: Kunlun's upkeep has no day of absence that would show it.** | F (divergence) | K10 row 37 (R1 L354; R2 L350) | 43, 8, 16 NARROW; 62 SUPPORTS (under-reporting) |
| 140 | **A one-competence town offers little outside the competence;** life outside it falls to private rooms. | F ("no bar" U) | K10 row 44 | 48, 19 SUPPORT |
| 141 | **Divergence stated: the pick's defining event happens elsewhere; Kunlun's work is done on its own site.** | F (divergence) | K10 row 45 | CF-9, 17 SUPPORT |
| 142 | **The work counts in continuities, not events:** no moment at which success is counted and shared, so keeping goes unmarked until it lapses. | P | K11 row 42 (R3 L369, L371) | 17, 55 ADD |
| 143 | **Dry air builds static:** a first consequence of row 6 to check. Nothing about robot bodies is written. | P, candidate (RF-8 in K11) | K11 row 23 (R1 L134) | 6 ADDS |

*Held (DEFICIT):* K11 row 10 (a working place that forms nobody; split; K11 Q-2). *Does not apply (DEFICIT):* K11 row 29 (quotas and
credentials; evacuation-capacity limit).

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 144 | **Holding the city's own warmth, light, devices and building back from its instruments:** a restraint renewed by every warm space, every device and every arrival; at the real sites a protection zone or a monitoring trade. | P throughout (K09 row 16: physical inference, REQ-6; K10 row 34: C, H, Q-14; K11 row 14: P on REQ-3) | K09 row 16 (R1 L127, L145, L152, L154); K10 row 34 (R2 L280); K11 row 14 (R1 L65; R3 L83) | 39 SUPPORTS; 8 ADDS a conflict; 2 candidate NARROWS, held for Step 3 (K10); 17, 2 ADD (K11); 12 ADDS; list (f) ADDS |
| 145 | **A record others depend on must be checked as well as kept,** and on a site that keeps everything an unchecked error becomes part of the oldest record. | F ("notorious" clause sourced; hiring details U) | K09 row 10 (R1 L33) | 17 SUPPORTS and ADDS checking; 21's characteristic failure SUPPORTS |
| 146 | **Turning each night's observing into the catalog regenerates, done by many and credited to the few.** Size open. | F in kind | K09 row 11 (R2 L24–28; R1 L35) | 17 SUPPORTS in kind and NARROWS |
| 147 | **Observing must be guarded from orbital objects, which the relay serves.** | C, P, held unplaced (orbital line sourced; 2024 resolution U) | K09 row 22 (R1 L213, L500) | 13 ADDS (a possible physical interference between the two purposes); 18 |
| 148 | **The judging regenerates every cycle,** carried by the community it judges. | Cd (no allocation written) | K09 row 31 | 17 ADDS; list (e) ADDS; 47 |
| 149 | **The work keeps clocks other than the city's made night:** observing by sky and weather, the relay by its counterparty; outside the polar night the watch crews rest while the city works, so the night is plural and held by coordination and courtesy. In the polar night, observing may sit in the clock day if the sky stays dark. | F (K11 rows 38, 50; one R1 L318 clause U, not used); P (K09 row 32 (b)) | K09 row 32 (R1 L283, L286, L292–293; R2 L291); K11 rows 38, 50 (R1 L317–318; S1 L88) | 10 SUPPORTS; spine RF-13 SUPPORTS (~101 days) and NARROWS in the polar night only if (b) holds (K09); RF-13 ADDS two clocks (K11); 18 NARROWS (not the only function that may break the night) |
| 150 | **The night is made, not given;** the season's turn, not its depth, is the hardest point. | F (RF-9 in K11 for the crossings) | K11 row 25 (R1 L170; R3 L155) | 10 SUPPORTS; 4 ADDS (provisional) |
| 151 | **Instrument upkeep is a large, named, visible trade:** half the staff or more; one unit always out; calibration after every move; a series fed every day, holidays included, by a small named team. | F | K09 rows 40, 46 (R1 L359, L419, L428–436); K11 row 16 (R3 L47, L61; R2 L31) | 9 SUPPORTS with a form; list (e) ADDS (named); 17 SUPPORTS and ADDS calibration; named-axis cost side SUPPORTS; CF-2 ADDS (the costliest season carried by the fewest; K11) |
| 152 | **A lapse in upkeep is silent: it shows first in the preventive half and away from the kept front, and it can end in collapse,** read afterward as the last storm or the cold. | F (K09: the full 2024 report WANTED; K10 row 46 pipes clause U, not leaned on) | K09 row 40 (R1 L359, L379, L380); K10 rows 11, 46 (R2 L30, L413) | 54–55 NARROW (a path from lapse to collapse; K09); 55 ADDS a spatial form (K10); 9, 17, 22 SUPPORT; 43 SUPPORTS |
| 153 | **In deep cold, machines are kept running rather than stopped.** For machines only; it neither verifies nor refutes the frame's reading for bodies. | F | K11 row 24 (R1 L153, L172; R3 L154) | 9 SUPPORTS; 12 / spine RF-9 bears on, does not settle; list (e) |
| 154 | **In a power shortage comfort is shed first and the fuel saved for the clock and the instruments;** some instruments take days to restart. | F | K09 row 41 (R2 L354) | CF-2's third order NARROWS; 10, 18 ADD; 8 |
| 155 | **Upkeep is fixed per place, so a shortfall of hands is taken out of the work:** the function disappears before the place does. Shares of crew time; never set beside the city's labor share. | F | K11 row 30 (S1 L42; R1 L224, L237) | 55 SUPPORTS; CF-2 SUPPORTS; 16 SUPPORTS in kind only |
| 156 | **Upkeep goes to the kind season:** the least-cold months fall in the midnight sun, when dark-sky observing cannot run, so the year divides into observe-in-the-dark and repair-in-the-light. | P (K09 row 47); H, reserved, not counted (K10 row 12, on U lines) | K09 row 47 (R1 L430, L434); K10 row 12 (R1 L59 U; R2 L43, L65 U) | CF-2 ADDS a repair season; 4 ADDS; 9 ADDS when the upkeep is paid |
| 157 | **A reserve kept against the supplier's lapse.** | C | K10 row 26 (R2 L233) | 56 ADDS a candidate cost; list (c) |
| 158 | **A distributed energy cost can be made visible:** visible turn-taking at a shared source, a standing request to restrain, a public gauge on a shared store. | K10 row 33 F (supports row 8 by contrast); K10 row 40 C, not counted; K11 row 13 F | K10 rows 33, 40 (R2 L279, L344); K11 row 13 (R2 L66, L72) | 8: SUPPORTS by contrast, NARROWS only if the supply's form is visible (K10); NARROWS (K11). See §4, conflict X-3 |
| 159 | **Everything comes in, and the cold failure is the morale failure.** | F | K10 row 39 (R2 L344; R1 L352) | 8, 30, 56 SUPPORT; list (c) |
| 160 | **Competence for a hostile setting is kept only by scheduled re-drilling,** paced by the seasons. | F | K10 row 47 (R1 L433, L439) | CF-5, 17 SUPPORT; list (e) |
| 161 | **Material practice outdoors is bounded by the material's own cold limit.** In kind only; no figure carried. | F in kind | K10 row 17 (R2 L150) | 9 SUPPORTS in kind |
| 162 | **Removal is a standing export, and the ground is cleaned after each working episode:** the cold keeps discards as freely as seeds, so the keeping strength makes its own removal cost. | P, Cd (what the city discards is unwritten) | K11 rows 12, 51 (R2 L72, L404; R3 L451); K10 row 98 pointer (an installations rule, R2 L149) | 1's other face ADDS; spine Q-3 NARROWS; 11 ADDS; CF-9, 30 ADD (provisional); spine RF-7 ADDS a check |
| 163 | **Keeping an inherited built stock is permanent, permission-bound work, and each restoration chooses which past to keep.** Divergence: there even still things cost; on the dome the cold keeps them free. | F | K11 row 15 (S2 L29–L59; S3 L37, L85) | 22 SUPPORTS and ADDS (use against record); CF-5 SUPPORTS; 43 comparable only; axis SUPPORTS by contrast |
| 164 | **A share of use is paid for by a share of upkeep, every year; a public service is booked as a base load,** availability paid for apart from use. One root (K11 row 73), counted once. | P, only after §22 is read at source | K11 rows 31, 37 (R1 L225–226, L340; R3 L229, L293) | CF-4 / list (b) ADDS booked forms; 22 NARROWS; 26 ADDS; 13 NARROWS; 18 ADDS; 43 comparable only |
| 165 | **Each operation measures and publishes its own footprint:** keeping the record clean of the city is itself a record to keep. | P (closures line U, not leaned on) | K11 row 44 (R3 L390) | 14 ADDS; 17 bears |

*Does not apply (STANDING COST):* K09 row 21 (membership dues; kept only as a note by contrast under spine rows 54–55); K10 row 16
(hosting; its self-funding candidate held, K10 Q-6); K10 row 27 (re-forming a rotating staff; one seam, not many); K11 row 45
(allowances to hold temporary specialists; pointer to spine row 35).

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 166 | **Warming, lighting, building or using devices toward the instruments: forbidden by no admitted line, and charged to the record.** The cost lands on the observing nights, not on whoever warmed, and reads as a bad night or the city's ordinary need; found afterward as a gap. | P (layout, REQ-3; Step 3 physics) | K09 row 17 (R1 L60, L127, L145, L152–155; R2 L133, L163); K11 row 17 (R1 L66–67; R3 L83) | 27, list (a) ADD; 42 thickens; 2 and 8 ADD a candidate conflict; 12, CF-3 SUPPORT and extend; 55 SUPPORTS (lapse) |
| 167 | **Outside the held work: permitted, unprovided, and paid by the doer;** permission granted, provision withheld; what is provided follows the work and the rest live on what it leaves; the cost read as the person's own choice or character ("If you're bored up here it's because you're boring."). | K09 row 43 F; K10 row 20 C; K11 row 18 C; K11 rows 26, 46 F | K09 row 43 (R2 L364); K10 row 20 (R1 L117, L125, L142; R2 L149); K11 rows 18, 26, 46 (R2 L46, L136, L332, L339) | 19 SUPPORTS; 41 SUPPORTS; 27 ADDS; 31 SUPPORTS in shape (K11 row 46); 48 bears (no fill: scale) |
| 168 | **Residents keep what nobody keeps, at their own cost.** The family half does not apply. | F as written (K10 Q-16) | K10 row 48 (R2 L413) | 41 SUPPORTS; 19's shape |
| 169 | **Contributing to the record without standing; former practitioners who keep practicing.** | C only, for Step 3.6 (K09 Q-5) | K09 rows 23, 49 (R2 L224, L449, L477) | 19, 48 ADD candidates; 12, CF-3 SUPPORT (the likeliest still watcher) |
| 170 | **Competing for instrument time is unforbidden; losing reads as merit,** though position and luck weigh in. | Cd C | K09 row 33 (R2 L298, L299, L313) | list (a) ADDS; 19, 47 ADD; 42 thickens |
| 171 | **Being present at one's own observation is permitted and uncompensated.** | F | K09 row 34 (R2 L313; R1 L271, L287) | 12, CF-3 SUPPORT and ADD the institutional form |
| 172 | **Being one of the keepers rather than the users:** essential, credited only when it fails. The research's origin divide is not carried. | C | K09 row 42 (R1 L359, L380; R2 L361) | 17 NARROWS; list (a), (e) ADD |
| 173 | **Hosting a guest is paid in the keeper's observing hours; a side practice beside the work is paid in persuasion.** | C, Cd (whether the city receives guests is unwritten; §22 placement) | K10 rows 18, 19 (R1 L138, L144; R2 L141) | 27 ADDS; 17, CF-2 SUPPORT; 19's shape SUPPORTS |
| 174 | **Working against the shared rhythm: permitted, often required, and unserved by a schedule built around the city's night.** | C (P on spine REQ-9) | K10 row 28 (R2 L199, L232) | 10 SUPPORTS; 18 and spine RF-13 ADD; 27 ADDS |
| 175 | **A grievance is permitted and has no channel,** so it surfaces late and in aggregate. | F | K10 row 29 (R2 L200) | 47, 56, 62 SUPPORT (under-reporting) |
| 176 | **Outdoor exposure:** the real cases price a risky outdoor act in accompaniment, pairing or a logged excursion, which makes the private reserve visible to someone; no such practice is written at Kunlun, so the lone watcher's cost stays private. Any rule is policy (Phase 7). | K10 row 35 C (P on frame Q-5); K11 row 19 recorded as the opposite arrangement; K11 row 33 placement Q (K11 Q-7) | K10 row 35 (R2 L293, L294, L304); K11 rows 19, 33 (R3 L79; R2 L65; S1 L46) | 12, CF-3 NARROW, conditional (split inside K10: NARROWS / ADDS / SUPPORTS); 27 ADDS (K10) |
| 177 | **Hazardous upkeep, with protection late,** read as part of the job. | F | K10 row 41 (R2 L350) | 12, CF-3 SUPPORT |
| 178 | **A small holder's right honored in time, not in turn, and paid for in waiting.** | F | K11 row 32 (R1 L225; R3 L229) | 31, 41 SUPPORT; list (a) |
| 179 | **Living by the work's calendar on the work's ground: yielding is unenforced and framed as a privilege,** so the cost goes unclaimed. | Cd (only if the function imposes windows on the city's own ground and residents; K11 Q-8, Q-11); K11 row 39 H | K11 rows 52, 39 (S1 L78, L81–82, L88–89; R2 L404) | 27 ADDS a conditional candidate; 19, CF-3 ADD; 12 SUPPORTS in kind; spine RF-13 ADDS |

*Does not apply (GRUDGING TOLERANCE):* K09 row 12 (human careers and age limits); K09 row 48 (another land use and devices; none sited
here); K09 row 23 second half (dues arrears; sold star names); K10 row 13 (catering and lodging conduct); K11 row 34 (a market in shares;
private human visitors); K11 row 39 as written (a prior people on the land).

*Totals:* STRENGTH 20 (101–120) · DEFICIT 23 (121–143) · STANDING COST 22 (144–165) · GRUDGING TOLERANCE 14 (166–179) = 79 rows. **Merged
from two or more units: 18** (105, 110, 112, 113, 116, 132, 133, 134, 135, 144, 149, 151, 152, 156, 158, 166, 167, 176), **of which
four draw on all three units (133, 135, 144, 167).** Two units' contributions on one object that disagree are kept apart (122 against 123; 154 against 155).

---

## Convergence across the group

*Connection checked from what the unit files record (`DR-141` item 3; runbook L2620). A shared root counts once. **One cross-unit root
not named by any unit is added here:** K11 lists the places of #60 as the station and the training town that is pick #57 (K10), so #57
and #60 share a root and count once wherever both appear. K09's national-funder root (#62 in part, #75, #76; K09 row 68) and K11's
space-agency family (#58, #60, #67, #96; K11 RF-14) are not recorded as touching any K10 pick, or each other.*

| # | Practice, and the shared reason | Legs (unit rows) | Connection checked | Counts |
|--:|---|---|---|--:|
| 180 | **Protecting the instrument's condition from the place's own light, warmth, radio and people** (the instrument needs a dark, still, quiet sky or band) | K09 row 50: #48, #49, the on-site rules once; K11 row 58: #58, #97 (with K11 row 7's 5G case at #58) | Inside each unit as each records it; across units no link recorded (#58's agency root does not reach K09's picks). K10 row 34 (#55's forest) is the same mechanism on a different asset: **not counted**, noted. | **5** |
| 181 | **Supplied from the parent along a single line, with stock held between deliveries** (no local source at a remote site) | K11 row 57: #58, #59, #97; K09 row 64: #62's desert site (water trucked), #75/#76 (delivered fuel; once); K10 row 39: #56 (all supply comes in) | K11's three checked independent. K09's and K10's legs are cited in move or contribution rows, not counted there as convergences; no link to K11's recorded. | **3** firm; **up to 6** with K09's and K10's legs, flagged |
| 182 | **A newcomer takes up existing structures, not the old practice** (a remote site's standing shelter is the cheapest start; a new body on a predecessor's site takes its buildings) | K11 row 66: #58, #96, #97, #67; K10 row 56: #56, #54 | K11: four countries, four eras, judged not agency-transmitted (K11 note under row 73); K10: independent. No cross-unit link recorded. The two units word the reason differently; the practice-not-carried half holds at all six (K10 row 56, K11 row 9). | **6** |
| 183 | **Isolation leads residents to build their own institutions of life** | K10 row 49: #56, and #55/#57 once; K11 row 61: #58, #59, #97 | #57's shared root with #60 does not touch K11 row 61 (no #60 leg). No other link recorded. The same reason, isolation, stated at each. | **5** |
| 184 | **A distant payer's decision ends, moves, reshapes or idles the work while the place stays** | K09 row 52: #48, #49, #75/#76 once; K10 row 51: #54/#55/#57 once; K11 row 49: #97 | Mechanism shared at five legs; whether the reason is the same was flagged by K09 for Stage B, and K10 records the state-system case as privilege ending, a different reason. #96 (K11 row 41) is a load mechanism, not counted. | **5 on the mechanism; reason NOT SETTLED** |
| 185 | **Never alone in a lethal outside** (a lone failure can be neither seen nor answered) | K11 row 60: #60, #58; K10 row 57: #55, #57 (one root; the #57 line U), #56 (U) | #57 shares a root with #60 (above), and #55 with #57: counted once with #60. #56's leg is U. | **2** |

**Checked, not counted (practice shared, reason not):** forming practitioners in house or on site (K10 row 50: formed specialists cannot
be hired; K11 row 63: the people change, the work must not; K09 row 65: on-the-job) · upkeep as a large named share (K09 row 53, K10 row
42, K11 row 62: different reasons) · a shared room around a shared necessity (K10 row 59: specialists need common ground; K11 row 70:
isolation and one supply; both reduce, for Kunlun, to one question: is warm rest taken in common) · the night kept by a clock (K09 row 55:
night observing; K11 row 67: no usable day) · trust or disposition doing the work of enforcement (K10 row 30; K11 row 65: different
reasons) · places closed to a category (K10 row 52; K11 row 56: secrecy, security or test hazard; Kunlun's reason is physics and safety)
· the dead kept at the working place (pointer only: K09 RF-4 to RF-6; K10 RF-11; K11 row 71).

**Unit-internal convergences carried, with their counts.** K09: row 50 (3) · 51 the record outlives its making (3; K09 Q-10) · 52 (3
roots, mechanism) · 53 (once) · 54 neighbors' reserve (once; none sited here) · 55 (not counted) · 56 observing for its own sake (4) · 57
fixity (once) · 58 (not counted) · 59 separating instrument from living (3; Kunlun inverts it) · 60 (not a convergence) · 61 staff
community at a remote site (4; Kunlun's is the whole city). K10: row 49 (2 legs, evidence) · 50 (candidate, NOT SETTLED) · 51 (one root)
· 52 (not evidence) · 53 builders not the town's people (pointer) · 54 #52/#53 one institution · 55 two populations (3; a transcription
risk, not a finding) · 56 (2, supports row 20) · 57 (NOT SETTLED) · 58 shared authors (root check) · 59 (3) · 60 (weak). K11: row 57 (3;
calendar 2) · 58 (2) · 59 (2) · 60 (2) · 61 (3) · 62 (1) · 63 (3) · 64 a single named operator (3) · 65 (3) · 66 (4) · 67 (3) · 68 a
standing premium (3; pointer only) · 69 lending across lines (2) · 70 (evidence, not the practice) · 71 (pointer) · 72 (0) · 73 (1).

---

## What the group would move in the spine

*Proposals for Stage B2; nothing here rewrites the spine. Where the three units agree, one line; where they conflict, both sides with
their rows.*

| # | Spine part | The group's proposal | Agree / conflict |
|--:|---|---|---|
| 186 | **(a) Grudging tolerance; rows 27, 42** | Row 27 moves from silent to candidates. Strongest: 166 (two units); 167 (three units); then 171, 178, 175, 177; conditional or candidate: 169, 170, 172, 173, 174, 176, 179. Count by spine Q-12 at Stage B2. | **Agree** on moving row 27 (K09 row 62; K10 row 61; K11 row 74). **Conflict X-6** on row 42 (below). |
| 187 | **(b) CF-4 and row 13** | Re-read both against §22 at its source (`DR-147` item 1: 26.2% mandated, 43.6% free) before anything is written; real forms of a booked function on offer (164; K10 row 62's models); a disposition case at the attendance scale (113). Row 19's free share: 43.6% × 148,497 = 64,744.7 ≈ 64,745 (K10 row 63; basis only partly stated). | **Agree** that nothing is adopted before §22 (K09 row 63; K10 row 62; K11 row 75). **Conflicts X-1 and X-10.** |
| 188 | **(c) The supply's address, row 56** | "In the parent" SUPPORTED, PROVISIONAL; no supplier named (row 44 stays a shared silence). Narrowed: no host community (133); the parent ranks its users in shortage (133); privilege lasts as long as the parent values the work (K10 row 51). Added: a single line's calendar and stock as margin (133); a reserve (157); a visible gauge (158, candidate). | **Agree** (K09 row 64; K10 row 64; K11 row 76). |
| 189 | **(d) Row 21's remedy; rows 25, 59, 61** | Row 25 (not a school) SUPPORTED (134). Row 59's handed-down form stays nowhere at all; its capacity half gains candidates for Step 3.6 (115, 116, 134, 126's narrowing). Row 21: the seam is single, at the founding (116; K10 row 27). | **Agree** on rows 25, 59 (K09 row 65; K10 row 65; K11 row 77). **Conflict X-5** on row 61. |
| 190 | **(e) Rows 9 and 26** | Row 9 SUPPORTED with proportion, form, named trades and a path from lapse to collapse (151, 152, 153, 160). Named or distributed: mostly named in the research; K11 records both forms (#60 spreads upkeep across the crew, K11 row 78). | **Agree** on row 9 (K09 row 66; K10 row 66; K11 row 78). **Conflict X-4** on row 26. |
| 191 | **(f) The shape, rows 51–52** | Reading W untouched (G7 is withheld there). Reading F stays cost-dominant; tolerance thickens and may stay thinnest; counting is Stage B2's. K09 offers a shape-level reading: Kunlun is the summit and the town at once (135; K09 Q-9). | **Agree** on the labels (K09 row 67; K10 row 67; K11 row 79). **Difference X-9** on strengths that are not costs. |
| 192 | **(g) The shared-root check** | Count once: K09's national-funder root with the official picks 1 and 3 (K09 row 68, REQ-9); #52/#53; #54/#55/#57 for state-set practices; #54/#55 shared authors (K10 row 68); K11's agency family, its cost-sharing, a possible range-safety root (#67/#97) and observing-network root (#58/#59) (K11 row 80); **and #57/#60 (this file)**. Contributions that only restate the function count once with G3. | **Agree** (all three). |
| 193 | **Rows 24–27** | Row 25 SUPPORTED, row 27 moved (above), row 26 X-4. Row 24: see X-8. Rows 24–27 are weighed at Stage B2, not replaced on this group alone (K10 row 69, written view). | Mixed (X-8). |
| 194 | **The named axis, row 64** | Stands; not reopened (K09 row 70; K10 row 70; K11 row 87). Offered for the plain statement under it, not the sentence: what lies still **in the cold** is kept, and what is kept warm is not (124; K09 RF-2); the cold keeps discards as freely as seeds (162; K11 Q-3); the keepers' warmth also spends the conditions the free side depends on (121, 144, 166). | **Agree** the axis stands. |
| 195 | **The deficit addresses, rows 56–62** | Row 56 supported; 57 and 58 stand; 59 as row 189; 60 silent in all three; 61 X-5. | **Agree**, except **X-7**. |
| 196 | **Rows 54–55, the two failure modes** | The modes stay. Added: a path from lapse to collapse and a power link between the halves (152, 154; K09 row 71, Q-8); a spatial form of lapse and a reason the chosen half fails silently (152, 139; K10 row 72); a real case with numbers and the missing success event (155, 142; K11 row 86). | **Agree** (all three add, none removes). |
| 197 | **CF-2's provisional third order** | See X-2. | **Conflict X-2.** |
| 198 | **Spine RF-13 and rows 10, 18** | Supported outside the polar night; narrowed in it only if the sky stays dark around the clock (149; K09 row 73, Q-7); the relay's break narrowed to one keeper on call (120; K11 row 84); a plural night held by coordination (149); the off-clock worker's cost a tolerance of its own (174; K10 Q-11). | **Agree** in direction. |
| 199 | **Row 2's third order** | Hold any narrowing ("not used up by the work, but worn by other uses and by the users it draws") as a Step 3 question (117, 144; K10 row 73, Q-14; K11 row 82, Q-1). | **Agree**: not now. |
| 200 | **New conflicts for the both-are-true test** | (i) The city's warmth against its instruments' air: one property, two objects, reconciled by distance (121, 144, 166; K09 row 74). (ii) The relay against the observed sky: held unplaced and uncounted until Step 3 (147; K09 row 75; K11 row 82, RF-4). | **Agree** across K09 and K11; K10 bears on (i) through 144. |
| 201 | **Row 8's "invisible"** | See X-3. | **Conflict X-3.** |
| 202 | **Row 6 and CF-7** | Row 6 gains a candidate first consequence, static (143; K11 row 83). CF-7 re-read as two objects (the early humans, the robots) is SUPPORTED by real graded rules for human bodies at high sites (K09 row 77, RF-9); pointers only, no dates or numbers. | No conflict. |

**The conflicts, each side with its rows.**
- **X-1 — Which half of the work is exposed to the parent.** K09 (rows 9, 63; conditional on §22): a paying authority keeps what it
  needs, so astronomy, ranked first by the city and needed by nobody above it, is the work a lean year exposes first. K11 (rows 41, 49,
  75): the half sized to outside demand (relay, archive) is the half the parent can idle or withdraw, and astronomy is the one part no
  outside decision can idle. *A both-are-true reading for Stage B2, not adopted:* two objects, resources in a cut (K09) and load set from
  outside (K11). Both wait on §22.
- **X-2 — CF-2's third order (in a lean winter the record is what can be cut).** K09 rows 41, 72: NARROWS (in a fuel shortage comfort
  went first; the clock and instruments were protected). K11 rows 30, 86: SUPPORTS (with too few hands, research went first). Two
  objects: power and labor.
- **X-3 — Row 8's "invisible".** K10 row 73 and K10 Q-13: stands, as a statement about the cost; a store or a common hour may be visible,
  separate objects. K11 row 13: NARROWS (a distributed cost written down for all residents as restraint).
- **X-4 — Row 26's authority note.** K11 row 78 and Q-6: STANDING COST, provisional. K09 row 66 and Q-13: unplaced until §22, placed with
  the units that research the official picks. K10 row 66: left standing (the note belongs to picks outside the unit).
- **X-5 — Row 61's address.** K09 row 65 and Q-12: propose moving it from diffuse to the city's own work, decided at Step 3.6. K10 row 65:
  split (one reader proposes in-the-location; written view: stands, pending K10 Q-9). K11 row 77 and Q-15: stands, diffuse, provisional.
- **X-6 — Row 42's note.** K10 row 61: one reader proposes narrowing "G4 and G7 are silent" to G4 alone. K09 row 62: weakened, not
  removed. K11 row 74: may still stand on firm counts.
- **X-7 — A new deficit address.** K09 row 76 offers row 125's midnight-sun idle season an address of nowhere at all, earned by
  latitude, for Stage B to confirm. K10 row 71 and K11 row 88: no new address.
- **X-8 — Row 24.** K09 row 69: SUPPORTED and widened (sameness over time; precision carried by maintenance trades). K10 row 69: one
  reader adds nothing beyond 114; one finds no pick keeping instruments at an extreme site; one proposes replacing rows 24–27. K11 row 81:
  one reader SUPPORTED (117), one finds nothing on precision instruments.
- **X-9 — Strengths that are not costs.** K09 row 67: adds some (101's fixed conditions; 104's absent bill). K11 row 79: its own unit adds
  none. A difference about each unit's entries, not about the shape label.
- **X-10 — CF-4: booked forms against disposition.** K11 row 75 and Q-10: split, held. K10 row 62: keep the attendance scale and the
  labor-accounting scale apart (113 sits on the first). K09 row 63: the jointly operated facility that stayed open is a pointer only.

---

## Cautions carried

| # | Kind | Item | Unit rows |
|--:|---|---|---|
| 203 | Transcription | Meals and the shared table in every form (mess, canteen, cafeteria, café-club, lodge, night lunch, pool); festivals, holidays, games, drink and club content (wait for the cultural synthesis or after it, `DR-140`); naming authority, dues and votes; time ball and time service; gate-and-pass and secrecy regimes; national groups, quotas and holidays by origin; artists' residency; retention by privilege; launch exclusion zones and sirens; displacement of a land's own people. | K09 rows 79–81; K10 row 74; K11 rows 90, 92 |
| 204 | Vivid detail that does not follow | Night canteens and pools; white gloves against skin oil; a burned edition, a bomb, a projection, an interstellar message; a hurricane, a frozen reservoir, a diving pool, a statue hoax; animals, bear-proof doors, a raft; the commissary's markup; machines run round the clock carried to bodies; the stratification by rank or mess. Held only if a written line earns them: the water-tank gauge and desire lines. | K09 rows 82–84; K10 rows 75, 76; K11 row 91 |
| 205 | Sensitive histories (reported as the rounds report them; none carried) | Arrests, executions, siege and war losses; a sacred mountain and a lawsuit; contested seats; unequal pay and exclusion; camp and disputed prison labor; homesteaders displaced; a protest, expulsions, arrests and a death in custody; colonial settlement and expropriation; a patrol over a land's own peoples, nuclear tests, a detention center; herding villages' loss of access; mine and air-crash deaths. | K09 row 85; K10 row 78; K11 row 94 |
| 206 | Closures and exclusions are not the ban's model | The picks' exclusions were by status, secrecy, security or test hazard; Kunlun's ban on human presence is a safety measure grown from the early deaths (`DR-148` item 3, `DEC-1201`). | K09 row 86; K10 conv. row 52, RF-12; K11 rows 56, 90 |
| 207 | UNVERIFIED lines a contribution leans on | K09 row 88's list (replacement instrument, acclimatization, remote observing, the hands-on argument, the yearly cycle, the site core, the self-financing policy, staff after closure, the 2024 resolution, weather loss, two night-crew sites, the moonbounce, the vigils); K10 row 79's list (the mending season's lines, the catering contract, the university's founding, the shares' basis, "no bar", the pipes clause, the divers' watch, apprenticeships, the rescue post, the youth cooperative; 113 on one diarist); K11 row 96's list (launch-day closures, a staffing snippet, items not used). No group row rests on a U line alone. | K09 row 88; K10 row 79; K11 row 96 |
| 208 | Physical inferences, not research | Warmth and light spoiling seeing at a still dome; orbital and radio interference; polar-night twilight; the off-season and the least-cold months coinciding; static; a town degrading its own sky. All for Step 3. | K09 row 89; K10 row 34, REQ-7; K11 RF-8, REQ-3 |
| 209 | Figures and their basis | Unit conversions and raw ratios (K09 row 90); 64,745 free on the raw §22 share applied to Census I, base population of §22 unread, so the basis is partly stated (K10 row 63); shares of crew time, of nights stayed and of workforce never set side by side (K11 rows 30, 99); 26.2% and 43.6% quoted from `DR-147`, not derived. No figure here comes from a rate or coefficient table. | K09 row 90; K10 row 63; K11 rows 30, 99 |
| 210 | WANTED documents | The 2024 collapse report; the computers' study; #49's post-2019 status; the array's land folder; a yearly-cycle report; per-country categories; #56's project history; the club-movement and cooperative studies; a forest study; the lab bulletin; the institute's annual report; crew oral histories; the range land-use agreement; #97's reviews and rules; the crew-criteria text; #59's papers; #58's strategy and mining history; the space center's archives; §22 at source. Requested, not worked around. | K09 row 91; K10 row 82; K11 row 100 |
| 211 | Coincidences, not ties | A newspaper title sharing the national language's name; a neighborhood name shared with a location of this setting (not written); nations on a member list that also appear in Kunlun's composition; picks lying in the countries of composition rows or of the early humans' two stocks. Nothing carried (`DR-19`). | K09 rows 92, 93; K10 row 77; K11 row 95 |
| 212 | Scale | Every pick's population lies between 0 and about 7,000; Kunlun's is 148,497. Mechanisms are taken, town-wide customs are not; the Band-5 decomposition is deferred (`DR-4`). | K11 row 93, RF-15 |
| 213 | Words and sources | "Subarctic" and "permafrost" are in no round's line; a self-declared AI-generated page, an advocacy feature and a secondary caption flagged; conflicts the rounds left open (stay lengths, populations, a de-restriction year). | K11 rows 97, 98, 101 |
| 214 | Write rule and process | No temperature or rate is written for any effect on a robot; the picks' human cold figures are not carried. Two K09 readers ran `wc -l` on their own output, recorded. | K10 row 80; K09 row 94 |
| 215 | The early humans | Every burial, memorial or monument practice in the picks is a pointer only; no mechanism, rite, layout or monument is proposed (`DR-148`, `DR-149`). | K09 RF-4 to RF-6; K10 row 83; K11 rows 53–56 |

---

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 216 | **Step 2 amendment** | Stage B2 reads this group profile (rows 101–179), its convergences (180–185) and proposals (186–202) beside the spine and the other groups; "does not apply" entries are results, not gaps, and are not filled by analogy. | K09 row 95; K10 row 84; K11 row 102, RF-12 |
| 217 | **Step 2 amendment** | CF-4, row 13's third order, row 19's free share, reading F's chosen half and row 26 re-read against §22 at its source, with the booked forms (164), the disposition case (113), X-1 and X-10. | K09 rows 97; K10 rows 85; K11 rows 103, 107 |
| 218 | **Step 2 amendment** | The grudging-tolerance candidates (166–179) against row 27, row 42 and both shape readings, uncounted until their grounds settle; the new standing-cost candidates (144, 162, 163, 164, 165). | K09 row 96; K10 row 84; K11 rows 104, 105 |
| 219 | **Step 2 amendment** | The warmth-against-air conflict and the relay-against-sky conflict (200) through the both-are-true test beside CF-1 and CF-3; row 2's held narrowing as a Step 3 question. | K09 row 96; K11 row 106 |
| 220 | **Step 2 amendment** | The shared-root rule for G7 against G3, and the roots in 192, including #57/#60. | K10 row 87; K09 row 68; K11 row 80 |
| 221 | **Step 2 amendment** | The two-populations divergence: Kunlun's upkeep and function share one population (with spine rows 16, 43). | K10 row 86 |
| 222 | **Step 2 amendment** | The pointers to the reserved question carried as a separate pointer block, outside the quadrants, never read as findings (`DR-149`). | K09 row 98; K11 row 108; K10 RF-11 |
| 223 | **Step 3** | Physics: clear nights and gusts; what the city observes by; polar-night twilight; whether warm buildings, light, exhaust or vibration spoil seeing at a still dome, and at what distance; orbital and radio interference, including the relay's own; static in very dry cold air; whether the ice under the instruments moves; whether work debris persists. | K09 row 99; K10 row 91; K11 rows 109, 113 |
| 224 | **Step 3** | The supply's form: continuous or bulk and seasonal; the stock covering the dark months; a single line without redundancy; whether the parent funds presence; a reserve; a gauge. | K10 row 92; K11 row 110 |
| 225 | **Step 3** | The Unrecognized Instrument (3.6): does the city form its own practitioners on the job, keep logs written for the next practitioner, or check its readings of inherited records; acquisition elsewhere as a separate, peer-required address; contribution without standing; the amateur and the former practitioner. | K09 row 101; K10 row 88; K11 row 111 |
| 226 | **Step 3** | Verify the UNVERIFIED lines contributions lean on (the mending-season line, the divers' watch, the rescue post; a second source for the diarist); the season split, checked not assumed; series instruments or arrays; where records are kept, cold or warm; the relay's physical requirement; the WANTED documents. | K10 rows 89, 90; K09 rows 100, 102; K11 row 112 |
| 227 | **Phase 2** | The inverted year: watching in the dark, preparing and mending in the light; the polar night's observing in the clock day if the twilight allows. | K09 row 103; K10 row 93 |
| 228 | **Phase 3** | Instrument time as a scarce good; the allocation round; the free share (43.6% on §22) and how much turns to the function; the baseline's upkeep as resident work with no imported status gap; labor comparables on their own objects. | K09 row 104; K10 row 94; K11 row 114 |
| 229 | **Phase 4** | The plural night and the off-clock trades; warmth visible or invisible; the common hour if the layout allows; the kept front and the lapsed back; the keeping trades' standing; restraint near the instruments; the resident outside the function and how the cost reads; the work with no success event; the season crossings. | K09 row 105; K10 row 95; K11 row 115 |
| 230 | **Phase 5** | Outflow (the site-bound and portable halves); contact, not supplies, in a crisis; the city's place in the parent's priority order; no host community; a user body wholly away; the joint outpost's one timeline and share of upkeep. | K09 row 106; K10 row 96; K11 row 116 |
| 231 | **Phase 6** | The long series and unchangedness as worth; records read through fixed conventions; the record that outruns its witnesses; the inherited building without the predecessor's practice; credit to users, failure to keepers. | K09 row 107; K10 row 97; K11 row 117 |
| 232 | **Phase 7** | Who allocates instrument time; who keeps the clock and the work's second clock; restraint, quiet, waste and pairing rules near the instruments; the human-presence ban as a safety measure, with closed places as pointers; a grievance channel; self-made bodies ended or absorbed; trust-based compliance. Law waits for the DCI. | K09 row 108; K10 row 98; K11 row 118 |

---

## Questions, consolidated (every recommended answer PROVISIONAL)

- **Q-101 — Where does the city's own warmth, light and emission against its instruments go, and may row 2 be narrowed now?** (K09 Q-1;
  K10 Q-14; K11 Q-1.) **Recommended (PROVISIONAL):** on four objects (121 deficit, 144 cost, 166 tolerance, 200 (i) conflict); no rule
  invented; row 2 not narrowed until Step 3 answers.
- **Q-102 — Does anything interfere with the city's observing (orbital structures, its own relay), and what does it observe by?** (K09
  Q-4; K11 RF-4, as a question.) **Recommended (PROVISIONAL):** hold unplaced and uncounted until Step 3.
- **Q-103 — Where does row 26's authority note go?** (K09 Q-13; K11 Q-6.) **Recommended (PROVISIONAL):** hold it unplaced until §22 is
  read and Stage B2 reads the units on the official picks; record K11's leaning to STANDING COST.
- **Q-104 — Do the tolerance candidates enter Stage B2, and how are they counted?** (K09 Q-5; K10 Q-7, Q-8; K11 Q-4, Q-14.)
  **Recommended (PROVISIONAL):** yes, each with its ground, uncounted until settled; count by spine Q-12.
- **Q-105 — Does row 61's address move from diffuse?** (K09 Q-12; K10 Q-9; K11 Q-2, Q-15.) **Recommended (PROVISIONAL):** not yet; keep
  diffuse, provisional; decide at Step 3.6 with every group's evidence; pick 4's note excludes that pick's university setting only.
- **Q-106 — Under `DR-147`, may CF-4 take the reading "a mandate on the book, the work done by disposition in practice"?** (K10 Q-6;
  K11 Q-10.) **Recommended (PROVISIONAL):** offer it and the booked forms as candidates only after §22 is read; keep the attendance and
  labor-accounting scales apart; "must win its keep" is not a standing cost under `02` §3.1.
- **Q-107 — Is the city at its instrument a deficit or a stated divergence, and does "summit and town at once" stand as a shape
  reading?** (K09 Q-9; K10 Q-3.) **Recommended (PROVISIONAL):** a divergence stated with the deficit reading named; offered to Stage B2,
  provisional on a layout.
- **Q-108 — Is the lapse-to-collapse path added to the two failure modes?** (K09 Q-8.) **Recommended (PROVISIONAL):** yes, as a narrowing
  of spine rows 54–55, with K10's spatial form beside it.
- **Q-109 — Outdoor exposure: tolerance or narrowing of row 12?** (K11 Q-7; K10 row 35's split.) **Recommended (PROVISIONAL):** a
  narrowing of row 12 and CF-3; offered to row 27 only if no written pairing practice exists at Kunlun.
- **Q-110 — May the work's calendar on its ground enter the tolerance quadrant with no second land use written?** (K11 Q-8, Q-11.)
  **Recommended (PROVISIONAL):** conditional candidate until it is written whether the work imposes windows on the city's own ground.
- **Q-111 — How are shared roots counted?** (K09 Q-14; K10 Q-4, Q-17; K11 Q-9; this file's #57/#60.) **Recommended (PROVISIONAL):** once
  for practices traceable to the root; independent where they arise from site physics with different operators, after checking; #67's
  staff town counts as the pick's sub-part.
- **Q-112 — Does row 8's "invisible" stand, and may a unit propose an instrument no line writes (a gauge, a keeper-and-questioner pair)?**
  (K10 Q-5, Q-13; K11 row 13 as X-3.) **Recommended (PROVISIONAL):** yes as a statement about the cost; visible stores or hours are
  separate objects, candidates only, never counted.
- **Q-113 — Is removal a standing cost?** (K11 Q-3.) **Recommended (PROVISIONAL):** a candidate tied to row 1's other face, provisional
  until what the city discards is written.
- **Q-114 — The shared night: may spine RF-13 be narrowed for the polar night, and is the off-clock rest a tolerance of its own?** (K09
  Q-7; K10 Q-11; K11 Q-5.) **Recommended (PROVISIONAL):** narrow only after Step 3 sets the twilight; the off-clock rest is its own object;
  the on-call placement is Stage B2's, the bearing the same either way.
- **Q-115 — The practice-formation strengths: a credentialed support trade, a practice acquired elsewhere, or both?** (K10 Q-15.)
  **Recommended (PROVISIONAL):** both, distinct; the second a peer-required address, not run in-run.
- **Q-116 — Do remote-station social mechanisms apply at Kunlun's scale?** (K11 Q-13, Q-16; K10 RF-3.) **Recommended (PROVISIONAL):** not
  as town-wide practices; only as the Phase 4 question whether rest is taken in common.
- **Q-117 — Series instruments or arrays; is the reduction work a large trade?** (K09 Q-2, Q-3.) **Recommended (PROVISIONAL):** carry
  both readings; write the reductions in kind only.
- **Q-118 — Convergence counts within K09.** (K09 Q-10, Q-11.) **Recommended (PROVISIONAL):** the record outliving its making counts
  three; the neighbors' reserve once, and is not applied.
- **Q-119 — Nationality coincidences on the pick list.** (K10 Q-1; K11 RF-16.) **Recommended (PROVISIONAL):** state that G7 is
  structural and no finding rests on a pick's country.
- **Q-120 — Single-unit questions carried as they stand:** K09 Q-6 (subnet dues; not in-run); K10 Q-2 (claim label), Q-10 (#54's cost),
  Q-12 (self-made bodies), Q-16 (#57's tolerance), Q-18 (baseline upkeep by the same population; yes). Each keeps its unit's recommendation.
- **Q-121 — Where do the pointers on the dead live?** (K11 Q-12; K09 row 98.) **Recommended (PROVISIONAL):** in the amendment as a
  separate pointer block, outside the quadrants, marked reserved under `DR-149`.
- **Q-122 — To the orchestrator: EXEMPT for a positional line carrying only real-world pick names?** (K09 Q-15.) **Recommended
  (PROVISIONAL):** no; the brief names pick places freely.

### Reserved findings, consolidated (found, not adopted)
- **RF-101 — Pointers on the dead and memorials** (K09 RF-4, RF-5, RF-6, RF-8, RF-15; K10 RF-11; K11 RF-13): for the work after the DCI.
- **RF-102 — Places closed to a category; founding at human cost; ground with rights reserved to others** (K10 RF-12, RF-13; K09 RF-17;
  K11 RF-13): pointers; none carried.
- **RF-103 — The observatory as clock-keeper; a clock that stops when fuel runs out** (K09 RF-1, RF-14).
- **RF-104 — The cold keeps only what lies in the cold; the city as the main threat to its own asset; the cold keeps discards too** (K09
  RF-2; K11 RF-3, RF-6).
- **RF-105 — The light months as idle and repair season; the season crossings** (K09 RF-3; K10 RF-4; K11 RF-9).
- **RF-106 — Practice carried by practitioners' writing; the first handover after the founding as a risk point** (K09 RF-18; K11 RF-7).
- **RF-107 — A lapse can become a collapse; the kept front and the lapsed back** (K09 RF-13; K10 RF-10).
- **RF-108 — The allocator: reviewers' silence, early luck that fades, the allocator's advantage** (K09 RF-10, RF-11, RF-12).
- **RF-109 — Contribution without membership; empty time read as character; a cost read as a privilege** (K09 RF-7; K11 RF-10, RF-11).
- **RF-110 — Human limits at high sites managed by graded rules** (K09 RF-9); **the wind threshold** (K09 RF-16); **static** (K11 RF-8).
- **RF-111 — A common hour at a shared stop; a public gauge; desire lines on a still surface** (K10 RF-3, RF-9, RF-7).
- **RF-112 — Who decides: a representative body; freedom felt as distance** (K10 RF-5, RF-8).
- **RF-113 — Relay against observing; presence as a parent need** (K11 RF-4, RF-5).
- **RF-114 — Counting cautions: G7 partly shares G3's root; shared authors; a researcher's cross-pick list not used; a strong
  convergence with no ground (two populations); the agency root; "does not apply" entries are results** (K10 RF-14 to RF-17; K11 RF-12,
  RF-14).
- **RF-115 — Source matters: the polar arts terms; the funding half unsettled; "subarctic"; the spine's display count; `DR-147`
  supersedes Half B; scale; nationality coincidences** (K10 RF-1, RF-2, RF-6; K11 RF-1, RF-2, RF-15, RF-16).

### Requests, consolidated
- **REQ-101 — §22 of the industry sheet at its source** (K09 REQ-1; K10 REQ-3; K11 REQ-1). *Sensitivity:* high.
- **REQ-102 — A physical layout; where records are kept, cold or warm** (K09 REQ-3; K10 REQ-2; K11 REQ-7). *Sensitivity:* high for 166.
- **REQ-103 — Step 3 physics, and what the instruments and relay are sensitive to** (K09 REQ-4, REQ-5, REQ-6; K10 REQ-7; K11 REQ-3).
- **REQ-104 — The physiology file: what a resident emits, how warm her rest must be, lifespans and arrival already formed** (K09 REQ-7;
  K10 REQ-4; K11 REQ-5).
- **REQ-105 — The city's supply form** (K10 REQ-5); **the relay's physical requirement** (K10 REQ-6); **what the city discards** (K11
  REQ-4); **the joint agreement's terms** (K11 REQ-6).
- **REQ-106 — The WANTED documents** (K09 REQ-8, REQ-10; K10 REQ-8; K11 REQ-8); **the official picks' rounds for the shared-root check**
  (K09 REQ-9).
- **REQ-107 — To the orchestrator: the graph hook** fired on every Read in all three units and here; disregarded under `DR-145` item 2,
  with `DR-6` (K09 REQ-2; K10 REQ-1; K11 REQ-2).

---

*Note above the PROOF blocks: no positional line on this list carries a name the brief forbids, so no EXEMPT line is needed. Entry 2's
last admitted line is blank and is written blank. The spine's count is `wc -l`'s 762, not the Read display's 763.*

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
QUOTE: The second answer is the stronger one, and it is the shadow.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **G7 cannot move G2's physics.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K09.md
LRANGE: 58-401
LINES: 344
L1: ## Claims tested
LMID: | 87 | Uncorroborated origin story | The #49 series instrument's reported origin (R1 L126) | Not used; only its UNVERIFIED replacement date appears, as a note not leaned on (row 13; SP-5). | A · C |
LLAST: ---
QUOTE: Each marked where used; no contribution rests on an UNVERIFIED line alone.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K10.md
LRANGE: 60-422
LINES: 363
L1: ## Claims tested
LMID: | 61 | A 37; B (a); C (a) | **(a) The grudging-tolerance quadrant** (row 27 silent; row 42 thinnest) | **ADDS** candidates, all provisional, after Round 3: item 28 (work against the shared night, permitted and unprovided; B's strongest, Q-11); item 35 (a risky outdoor act priced in accompaniment, on frame Q-5); items 18, 19, 20 (hosting paid in observing time, a side practice paid in persuasion, approval without money: three objects, Q-7); item 29 (a grievance with no channel); item 41 (hazardous upkeep, protection late); item 48 (residents keep what nobody keeps). Withdrawn: B 121 (a watcher trade) and B 124 (families, shape only). **Split:** C proposed moving G7's tolerance cell from silent to agreeing and narrowing row 42's note that G4 and G7 are silent to G4 alone; A and B proposed candidates that are not counted until their grounds are settled. **Written:** the candidates go to Stage B uncounted; C's move is carried as a proposal for Stage B (Q-8). | Items 18–20, 28, 29, 35, 41, 48 |
LLAST: ---
QUOTE: Every memorial or burial practice in the picks is a pointer only (RF-11).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K11.md
LRANGE: 71-440
LINES: 370
L1: ## Claims tested
LMID: | # | Spine target | What this unit would move, add or leave standing | Grounds | Source |
LLAST: ---
QUOTE: Independent (four countries, four eras).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
