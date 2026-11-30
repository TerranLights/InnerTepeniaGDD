# Kunlun, Step 2 amendment, Stage B1: G7 group 5 (units K12, K13, K14) — reader C

*Proposed only; nothing here is adopted or complete. Every recommended answer is PROVISIONAL until the developer rules. Numbering is
reader C's (from 201 in every series); the merge renumbers.*

## 0 · Reading log
- List file `.t8_required_02.2_G7_Group5.txt` read with Read: 7 entries; paths and spans agree with the brief §0.3 (no discrepancy).
- Entry 1 runbook, spans 2540-2568 (29 lines) and 2614-2624 (11 lines), one Read per span; admitted set 40 lines; file 3226 lines. First L2540 "# Step 2 — Build the spine"; middle position 20 = L2559 "   > other quarantined them. **Never report..."; last L2624 "it.**" (checked with sed). L2568 is blank (inside the set, not last).
- Entry 2 generators file, spans 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66), one Read each; admitted set 223 lines; file 806 lines. First L106 "# 2. The generator stack"; middle position 112 = L379 "A location's function is what it is *for*..."; last L636 is BLANK (checked with sed).
- Entry 3 spine, FULL; `wc -l` 762 (the Read display showed 763, a phantom line). Read in two consecutive Reads (1-385, cut there by the tool's size cap, then 386-762); together exactly the file. First L1 "# Kunlun — ULM Step 2: the spine..."; middle L381 "     conditions their work needs.** On the cost-dominant..."; last L762 "| SP-24 | **The EXEMPT mark..." (checked with sed).
- Entry 4 K12 unit, spans 41-269 (229) and 360-384 (25); admitted set 254; file 384 lines. A single Read of 41-269 was refused for size, so that span was read in three consecutive Reads, 41-120, 121-195, 196-269, covering exactly the span; 360-384 in one Read. First L41 "## 2 · Claims tested"; middle position 127 = L167 "| 59 | **The canteen as the one all-staff room..."; last L384 "| **Q-19** | To the orchestrator..." (checked with sed).
- Entry 5 K13 unit, span 39-251 (213 lines); file 340 lines. A single Read was refused for size; read in two consecutive Reads, 39-118 and 119-251, covering exactly the span. First L39 "## Claims tested"; middle position 107 = L145 "| 47 | **(e) Rows 9 and 26** |..."; last L251 "---" (checked with sed).
- Entry 6 K14 unit, span 76-449 (374 lines); file 519 lines. Read in three consecutive Reads, 76-165, 166-265, 266-449, covering exactly the span. First L76 "## 2 · Claims tested"; middle position 187 = L262 "- **Sensitive histories, as the rounds report them..."; last L449 "---" (checked with sed).
- Entry 7 rulings log, span 2095-2121 (27 lines), one Read; file 2121 lines. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle position 14 = L2108 "| | |"; last L2121 "| **Files** | `Cities/Research_Logs/..." (checked with sed).
- Order of reading: list file, entries 1 to 7 in list order. Nothing outside the admitted spans was opened. No `grep` or `awk` was run; only `wc -l` and `sed -n 'Np'` inside admitted ranges. No graph-hook notice appeared in my tool results; had one appeared it would have been disregarded under `DR-145` item 2, with `DR-6`.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K12.md` | 41–269, 360–384 (254 lines) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K13.md` | 39–251 (213 lines) | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K14.md` | 76–449 (374 lines) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED |

**Generators used:** **G7** only, the real-world inspiration generator (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md`
L250, as the spine cites it at spine L88), as researched for this group's three units; the spine's other generators are read only as
the rows the contributions bear on. Not opened: the provenance tables of the three units, the research rounds themselves, §22 of the
industry sheet, the symbol files, any culture, megasheet or vision file, any other location's files.

**Pick key** (real-world places, named once here, then cited by number): K12 = #63 Parkes Observatory (real-world), #64 Canberra Deep
Space Communication Complex (real-world), #65a Goldstone complex (real-world), #65b Madrid complex at Robledo de Chavela (real-world),
#66 SvalSat (real-world), #68 Goonhilly Earth Station (real-world), #69 Pleumeur-Bodou Radôme (real-world). K13 = #70 Porthcurno
station (real-world), #71 Heart's Content station (real-world), #72 Alice Springs Telegraph Station (real-world), #73 Chappe semaphore
(real-world), #74 Jodrell Bank (real-world), #91 Tribute of the Three Cows (real-world). K14 = #79 St Catherine's Monastery
(real-world), #81 Great St Bernard Hospice (real-world), #82 Mount Kailash kora (real-world), #83 Qoyllur Rit'i (real-world), #84 Camino
credential (real-world), #85 Kōyasan (real-world).

## Group G7 profile by quadrant

*Contribution as the unit files write it, merged where two or more units give the same mechanism. "Standing" is the unit's own; no
candidate is promoted. Research lines (R1, R2 of the unit) are given where the unit row gives them; UNVERIFIED lines are marked. "Spine"
columns use the spine's row numbers. SUP = SUPPORTS · ADD = ADDS · CON = CONTRADICTS · NAR = NARROWS.*

### STRENGTH

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| G-201 | **Practitioners are formed at the working site, beside signed-off practitioners, not in a school;** the founding generation is the one exception, with no one to finish or sign them off (so a misreading made then is passed on faithfully) | candidate (K12: outside the quadrants; K13: RF-3; K14: a form only) | K12 row 50 (R1 L134–135; R2 L138); K13 row 7 (R1 L21, L41, L69; R2 L32; the training sequence before the station UNVERIFIED); K14 row 45 (R2 L403–404) | row 25 NAR (K12, K13) / left standing (K14); row 59 capacity half ADD (all three); row 21 ADD its transmission (K12); list (d) |
| G-202 | **A rare contact capability is what others route to;** the station's worth is what it alone can reach, judged at the far end. Restates the function: **counts once with G3** | finding; uniqueness conditional (K12, REQ-3) | K12 row 15 (R1 L119, L125–126, L133, L136; L142 outage UNVERIFIED); K13 row 11 (R1 L136, L143, L148); K13 row 23, first half (R1 L438, L442, L447) | rows 14, 28 SUP; K12 ADD uniqueness of view; spine REQ-9, Q-6 bear |
| G-203 | **The needed second function carries the first-ranked one** (tracking paid for the instrument) | provisional; quadrant open (K13 Q-7) | K13 row 23 (R1 L447–448) | row 13's third order, CF-4 ADD (list (b)); read against §22 first |
| G-204 | **Calm and quiet draw an instrument;** mildness and ice-free ground are not taken (divergence stated; Kunlun's ground is the ice) | finding | K12 row 8 (R1 L31, L33, L55); K13 row 32 conv (R1 L442, L469; R2 L386) | row 2 SUP; row 24 NAR (K12); `DR-147` item 2(a) ADD a candidate basis for Step 3 |
| G-205 | **Position by latitude:** coverage of particular orbits from a high latitude, a siting ground beside thin, stable air | conditional (Step 3 physics) | K12 row 35 (R1 L325, L329–331, L335, L339; the 2024 count UNVERIFIED) | `DR-147` item 2(a) ADD; rows 14, 28 ADD; list (f) ADD |
| G-206 | **A self-protecting instrument makes watching it outdoors optional,** so whoever still watches does it by choice | placement a developer question (K12 Q-1) | K12 row 9 (R1 L35; R2 L24) | row 12, CF-3 SUP (sharpened) |
| G-207 | **The practice is held by the practitioners, not the employer;** the trade outlasts its arrangements | finding on UNVERIFIED lines | K12 row 21 (R1 L221, L224, L235 UNVERIFIED; R2 L209 UNVERIFIED) | row 21's second half NAR; row 17 SUP |
| G-208 | **Inherited hardware is kept by heavy works in place and taken up for work its builders never planned;** at Kunlun refurbishment and relearning were one act | finding | K12 row 22 (R1 L220, 1982 UNVERIFIED; R2 L212); K12 row 41 (R1 L414, L418 grade UNVERIFIED, L424, L437; R2 L398) | rows 20, 22 SUP; row 21 sharpened; row 13 ADD (a change of purpose is ordinary); row 59 capacity half ADD |
| G-209 | **A held record can yield more than its keepers read** when it was set down; only the competence of reading back transfers | proposal (pointer for Step 3.6) | K14 row 7 (R1 L21, L26, L47, L75) | row 59 capacity half ADD; row 20 ADD; rows 1, 14, 37 SUP; not a remedy for row 21's seam |
| G-210 | **A retired instrument kept by people outside the paid crew still does national-scale work** | candidate | K12 row 45 (R1 L499, L510; R2 L492, figures UNVERIFIED) | row 20 SUP; row 59 capacity half ADD; rows 19, 48 ADD; list (d) |
| G-211 | **Remote but reachable; several instruments can act as one** | arraying NOT SETTLED | K12 row 27 (R1 L247–248) | rows 28, 32 SUP; row 14 ADD, conditional |
| G-212 | **The function holds a support tier of trades,** not only specialists | finding | K12 row 28 (R1 L124, L253) | row 16 SUP in kind; row 19 SUP (K12's split) |
| G-213 | **A chain that checks itself link by link on a signed register:** a lapse becomes a named gap | candidate (Step 3.6) | K13 row 19 (R1 L347, L360, L379; R2 L288) | rows 17, 55 ADD; row 54 SUP |
| G-214 | **A record whose worth is its dated, unbroken sequence;** the proof is the sequence, not any entry | finding | K14 row 40 (R1 L397, L400–401, L420, L425, L438) | rows 14, 17, 55 SUP; row 47 ADD |
| G-215 | **Residents keep an unbroken observational record as a side duty;** counts once with G3 | finding; ordered or chosen NOT SETTLED | K14 row 15 (R2 L113, the series publication UNVERIFIED; R1 L127) | rows 14, 17, 24 SUP (once with G3); row 54 SUP; list (e) ADD |
| G-216 | **The hardest season is the busiest** (for a different reason at the source) | finding, divergence stated | K14 row 16 (R1 L127, L138–139; R2 L110) | CF-2 SUP |
| G-217 | **The most valued act is done in the dark and the cold by a named corps** | finding (shape) | K14 row 32 (R1 L326, L342, L360) | CF-2, row 17 SUP |
| G-218 | **Order at a hard site kept by its own members, with no outside enforcer** | proposal; the form goes to Phase 7 | K14 row 31 (R1 L314, L324, L326; R2 L272, L278, L291) | row 47 ADD; CF-4 ADD, pending §22 |
| G-219 | **A site first used for signals keeps taking new signals** | pattern only (K13 Q-3, Q-4) | K13 row 15 (R1 L255, L272, L283, L286) | row 20 and `DR-147` item 2 ADD a pattern; rows 14, 28 SUP once with G3 |
| G-220 | **A tie between two neighbors kept as standing institutions, renewed in person, its keepers named again** | candidate form; a relation (Phase 5) | K13 row 27 (R1 L520, L524, L528–529, L531, L555; R2 L442) | rows 20, 28, CF-8 ADD; row 55 ADD |

*Does not apply (STRENGTH):* K14 row 24 (a center nobody may reach; a transcription). *Note outside the quadrants, folded into G-201:*
K12 row 50.

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| G-221 | **A remote station's living arrives from beyond its site, and Kunlun's dependence is stricter** (no self-sufficient half). Forms: emptiness forced an in-house plant and services (K12); imports at high prices (K13 12(b)); one line, one replenishment a cycle, a store against the interval (K13 16); the means held outside the house, so the house is exposed to the parent's decisions (K14 8); stores laid in plus counted air resupplies (K14 17) | finding (supports); K13 16's cycle-and-store form a candidate; K14 17 conditional on a sealed season (REQ-207) | K12 row 16 (R1 L119, L124, L129, L143, L154); K13 row 12(b) (R1 L166–167); K13 row 16 (R1 L244, L255, L262 store UNVERIFIED, L284); K14 row 8 (R1 L41–42; R2 L61); K14 row 17 (R2 L111–112; R1 L134, L143) | rows 7, 15, 38, 56 SUP; row 44 silence stands; dependence NAR to stricter (K13); CF-1 SUP by contrast (K14) |
| G-222 | **A relay's worth depends on onward links it does not keep;** Kunlun's ground-side carrier is unwritten, and a cut elsewhere idles it | finding; provisional (REQ-203) | K12 row 36 (R1 L328, L337 cause UNVERIFIED, L354); K13 row 12(a) (R1 L143, L151, L153) | row 32 ADD an unwritten carrier; rows 29, 30, 38, 60, CF-8 SUP (K12); row 18 ADD a question (K13) |
| G-223 | **A practice held only by doing ends with its doers;** real revivals and operator changes carried a crew across, and Kunlun's founding is the break where none crossed | finding (K12); candidate characteristic failure (K14) | K12 row 23(ii) (R1 L221, L235, L241; R2 L209 UNVERIFIED); K12 row 46 (R1 L491, L495–496, L499, L510); K12 row 30 (R1 L253; divergence, counted once with row 23); K14 row 33 (R2 L279) | CF-5, rows 21, 59 SUP; list (d) ADD (K14) |
| G-224 | **The face that meets outsiders stands away from the instruments** | finding | K12 row 23(i) (R1 L230 reason UNVERIFIED, L235) | row 58 SUP; pointer to `DR-148` item 3, Phase 5 |
| G-225 | **The instrument names the place but does not occupy it;** the emblem and most working lives can diverge unnoticed | finding; row 48 content a proposal only | K12 row 10 (R1 L21, L33, L38, L43, L49–50, L56–57, L65; R2 L21, L41) | row 19 SUP; row 48 ADD; row 15 SUP by contrast |
| G-226 | **The function is labor-light; the city is not:** real crews of about 90–100 against about 38,906 mandated by hand (0.262 × 148,497; basis at K12 row 29) | real-world comparable, not a transfer | K12 row 29 (R1 L124, L224, L248, L252; R2 L209) | rows 19, 48 SUP; tension with any §22 reading that mandates the function alone (RF-204) |
| G-227 | **A node hands its work away when its site fails; a sole node has nowhere to send it** | conditional (REQ-203) | K12 row 30 (R1 L253, L256) | row 17 SUP, conditional |
| G-228 | **Isolation pulls the general, movable part of a practice away; the site-bound part stays** | proposal | K13 row 8 (R1 L41–42) | row 61 NAR (split in two); row 25 NAR; row 15 SUP |
| G-229 | **Weather, the usual stop of a relay or instrument, is near-absent here; the light and the cold remain,** so a gap in the record is most often a keeper's lapse (written narrowly) | stated divergence; K12's step is inference on row 7 | K13 row 20 (R1 L354, L361, L368, L385; R2 L288); K12 row 8, third order | rows 1–2, 12 SUP by divergence; row 4 SUP; row 10 ADD (a fixed hour, not the light); row 18 ADD a fallback-carrier question |
| G-230 | **The work's continuation is set by decisions outside the city:** the users' need for the relay can stop (K12, a candidate not counted); the first purpose lives on another's renewal (K13 24(a), two readings) | K12: candidate, not counted; K13: provisional | K12 row 42 (R1 L423, L441, L499 cause UNVERIFIED; R2 L124 UNVERIFIED, L398); K13 row 24(a) (R1 L442, L448, L450, L469; R2 L385–387) | row 13, CF-4 ADD; row 55 NAR (a second way the chosen half lapses); the two units' third orders conflict (§ What the group would move, (b)) |
| G-231 | **Staffing decided away from the place** | a question, not a finding | K12 row 47 (R1 L499; R2 L495) | row 47 ADD a question |
| G-232 | **A receiving observatory and a transmitting relay compete for one quiet:** the city would host its own interference, a conflict between its first and second purposes | conditional, NOT SETTLED; kept out of the shape count | K13 row 24(b) (R2 L372 UNVERIFIED, L385–387); K12 row 13, third order (R1 L55, L72; R2 L28 UNVERIFIED) | row 13 ADD a conditional conflict; list (f); CF-4 NAR, conditional (K12) |
| G-233 | **A tie held by an obligation to appear needs a meeting place both sides can reach** | proposal | K13 row 28 (R1 L520, L528–531; R2 L463, closure UNVERIFIED) | row 29, CF-8 NAR |
| G-234 | **Keeping guards against decay, not against removal** | one case | K14 row 9 (R1 L47) | row 55, CF-9 NAR; row 1's other face ADD |
| G-235 | **A continuity rule breeds counterfeit continuity;** a gap is found only if someone with standing checks | proposal; fraud is not a shadow | K14 row 41 (R1 L421; R2 L353, L360) | row 54 NAR; row 47 ADD; beside row 21 ADD a candidate (Phase 6) |
| G-236 | **A record of service is not a claim** | finding | K14 row 42 (R1 L397, L401, L421) | CF-4 NAR (holds whatever §22 covers) |
| G-237 | **The keeping place's lasting want is renewal, met from outside itself** | finding in kind | K14 row 46 (R1 L483, L501, L507; R2 L403, L409, L412) | row 40 SUP; rows 5, 58 SUP by divergence |

*Does not apply (DEFICIT):* K14 row 18 (the pass's danger to human travelers); K14 row 25 (as a capability; the town note held, K14 Q-5);
K14 row 34 (a change over time). *Candidate or pointer not counted:* K12 row 42 (in G-230), K12 row 17 (pointer: payer and rule-setter
can differ).

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| G-238 | **The relay's watch runs through the clock-kept night:** a day crew with one rostered night watcher, rotating 24-hour duty, or staffing round the clock; its attention may shrink from handling to monitoring; at Kunlun it follows the clock, not the sun | NAR; conditional on the relay's form (REQ-203) | K12 row 18 (R1 L119, L132–136, L136 UNVERIFIED, L155); K13 row 9 (R1 L36, the meal clause UNVERIFIED, L37); K13 row 13(c) (R1 L148); K13 row 17 (R1 L244, L293 patrols UNVERIFIED) | row 18, spine RF-13, REQ-9, Q-6 NAR; row 10 SUP, ADD; row 17 SUP; row 54 SUP |
| G-239 | **Instrument upkeep is a named, visible trade** (named roles and out-of-hours duty, work at height, weekly cell renewal, spares and rounds per post, phased repainting); observing can move off the instrument, its keeping cannot, so outdoor calls fall on the maintainers | finding (K12 25 and part of K12 11 UNVERIFIED) | K12 row 11 (R1 L32, L35 local-staff clause UNVERIFIED, L56; R2 L24, L26); K12 row 25 (R1 L224 UNVERIFIED); K13 row 17(a) (R1 L257–258, L261); K13 row 21 (R1 L360–362, L368; R2 L288); K13 row 25 (R2 L363–364 partly UNVERIFIED; R1 L448, L450, L466, L469) | row 9 SUP; row 26 NAR (upkeep and safety separable from the science, K12); list (e) ADD (all three units; K14 row 67 by its row 15); row 17 SUP |
| G-240 | **Upkeep takes the largest instruments out of service in planned outages, scheduled outside observing;** at Kunlun, by inference, in the light, least-cold months, giving the instruments two working seasons; some gaps are scheduled, not lapses | finding at the sources; Kunlun's timing an inference, provisional | K12 row 24 (R1 L220 UNVERIFIED; R2 L212); K12 row 31 (R1 L252; R2 L212); K13 row 25 (R2 L363) | row 9 SUP; row 55 ADD (planned gaps); CF-2 NAR (K12) / ADD a timing question (K13) |
| G-241 | **A thinner watch narrows the record before it breaks it** | finding (the two-receivers line UNVERIFIED) | K12 row 12 (R2 L26) | rows 17, 55 ADD; row 9 SUP |
| G-242 | **A stored margin sized against the line's interval or repair time:** in the parent, with a reserve held in the city | finding at the source; a wording proposal | K12 row 37(a) (R1 L335–336; R2 L309 UNVERIFIED); the same form under DEFICIT at K13 row 16 and K14 row 17 | rows 7, 8 SUP; row 56 NAR (K12) |
| G-243 | **Removal of what accumulates is deliberate, regenerating work whose last stage lies beyond the site** | finding | K12 row 37(b) (R1 L336); K14 row 26 (R2 L213); K14 row 36 (R1 L329; R2 L284) | row 1's other face, spine Q-3 SUP; row 11 ADD removal beside clearing (K12); ADD where removal ends (K14) |
| G-244 | **The instruments need their own inflow,** on the same road as the residents' supply | finding; its last clause inference | K12 row 43 (R1 L422, L499; R2 L397) | row 44 ADD; row 30 ADD; row 38 SUP; row 56 NAR; list (c) |
| G-245 | **A structure with no resting state:** short cycles inside every night, long ones scheduled; it fails by collapse when its input stops, while its observing can thin by lapse | comparable in kind only; no dome written for Kunlun | K12 row 48 (R1 L495–496, L499, L507; R2 L483 UNVERIFIED) | rows 9, 26, 39 SUP; row 64's second half SUP; row 55 SUP; spine RF-13 SUP in kind |
| G-246 | **An agreement-founded station carries its agreement** (user pays; host gives the site; renewable terms) | pointer | K12 row 32 (R1 L123, L246, L272) | row 22 SUP in kind; row 23 ADD a pointer; list (b) |
| G-247 | **Candidate payer forms for distributed costs** (grouped, not merged; each distinct): the network's owner (K13 13(a)); members' mutual aid (K13 13(b)); a per-household duty, each its own stretch (K13 29(b)); a yearly charge borne in turn by an elected holder (K14 37); an unpaid upkeep that loses its keepers to paid work (K14 12) | candidates; none written for Kunlun | K13 row 13 (R1 L148–149, L158–159, L166, L168, L190; R2 L123); K13 row 29(b) (R2 L449); K14 row 37 (R1 L325); K14 row 12 (R1 L37, L57; R2 L27, L32) | silences 43, 44 ADD; row 8 ADD a distribution form (K13); row 56 SUP (K13 13(a)); row 22 SUP (K14 12) |
| G-248 | **A high, cold post's warmth and spares are allocated by the network;** a shortfall shows first in the number at the post, and a pair shrinks to one | finding; Kunlun's adjustment provisional | K13 row 21 (R1 L360–362, L368; R2 L288) | rows 8, 9, 18, 56 SUP; row 55 SUP; lists (c), (e) ADD |
| G-249 | **A tie holds while a recurring shared act recurs;** the renewal is itself a cost and a missed year is a debt | mechanism only; a relation (Phase 5) | K13 row 29(a) (R1 L520, L524, L530–531, L535); K14 row 11 (R1 L55–56; R2 L48) | row 22 SUP by analogy; row 20 ADD; row 29, CF-8 SUP by the converse case (K14) |
| G-250 | **Warmth decides where shared life happens:** in the cold season communal life contracts into the heated rooms; the counterpart of a remote workplace's one all-staff room is warm rest | K14: finding (two independent places); K12: a question, not a finding; layout provisional | K14 row 19 (R2 L110, L130); K14 row 50 conv (R2 L343); K12 row 59 conv (R2 L130; R1 L129; R2 L331) | row 8 and row 64's cost half SUP; row 49 ADD a pointer |
| G-251 | **A day held by a schedule kept as a standing obligation;** at the sources under a sky that still marks the day, at Kunlun because the sky gives none; a watch relieved at a fixed hour, not by the light | form only | K14 row 10 (R1 L60); K14 row 47 (R2 L404; R1 L487, L496, L517 UNVERIFIED); K13 row 20 (the fixed-hour relief; K13 RF-4) | row 10 SUP in form; row 17 SUP |
| G-252 | **Shelter kept open below cost and defended as a public service;** the parent's accounts show a cost with no return, which meets row 56's expected under-reporting | finding; the "about 25%" holds only against cost with overheads | K14 row 43 (R2 L341, L347; R1 L408, L413) | rows 17, 18, 26 SUP; row 56 SUP, ADD; lists (b), (c) ADD |
| G-253 | **A self-kept order has a ceiling:** overload, then a call for outside keepers | candidate (K14 RF-4) | K14 row 35 (R1 L326; R2 L284) | row 55 and row 54's failure axis NAR, candidate |
| G-254 | **A standing rescue service for those the outdoors can kill** | candidate; provisional on frame Q-5 | K14 row 27 (R1 L235, L262; L265 UNVERIFIED, not leaned on) | the quadrant ADD a candidate; row 12 ADD |
| G-255 | **The instruments' quiet as a cost the city pays as their nearest neighbor:** a kept distance and low horizon around receivers; the rule's legal form is a prohibition (Phase 7) | placement open (K12 Q-9 recommends STANDING COST; K13 Q-8 holds this reading beside a GT candidate); conditional on receivers and on a layout | K12 row 33 (R2 L215); K13 row 25, B's reading (R2 L385–386) | row 12, CF-3 SUP; row 49 and spine REQ-11 ADD a layout constraint, conditional |

*Does not apply (STANDING COST):* K14 row 20 (the pass's clearing and re-marking, two orders of magnitude on raw figures); K14 row 48
(guest service and a daily rite). *Note outside the quadrants:* K14 row 21, a gift that narrows to a token when demand outruns it, a
candidate third way a cost can fail (beside G-241 and G-253; see (f) below).

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| G-256 | **The amateur or volunteer keeper outside the function** takes up the city's own act or a retired instrument, permitted and unprovided, paying in her own time; the function may rely on her without counting her, and **the still watcher of row 12 and the resident of row 19 may be the same resident** | candidate (all); K13 provisional on frame Q-5 | K12 row 14 (R2 L43; the dark-sky observatory UNVERIFIED); K12 row 49 (R1 L510; R2 L492 figures UNVERIFIED, L502); K13 row 26(a) (R2 L370) | list (a), (d) ADD; rows 12, 19 ADD; row 48 ADD; row 40 NAR (K12 49); Step 3.6 candidate |
| G-257 | **Emitting or acting near the receivers is not forbidden but negotiated, refused or made costly;** the residents' own emissions would pay | conditional on radio receivers (REQ-202) | K12 row 13 (R1 L55, L72; R2 L28 UNVERIFIED); K13 row 26(b) (R2 L372 UNVERIFIED, L376–377, L385–386; R1 L438, L457, L465, L469) | list (a), row 27 ADD; row 12, CF-3 ADD (K13); CF-4 NAR, conditional (K12) |
| G-258 | **The outdoor cost falls on those doing the keeping's outdoor work,** read as part of the job | candidate (K14); K12's step partly inference | K14 row 22 (R1 L143, L168; R2 L120, L122, L142); K12 row 11, third order | row 12, CF-3 SUP; list (a) ADD; row 12 stays provisional on frame Q-5 |
| G-259 | **Going out is permitted; a bad outcome is the goer's own account** (written there as a rule; authorless at Kunlun) | supports in structure; the rule to Phase 7 | K12 row 38 (R2 L329) | row 12, CF-3 SUP |
| G-260 | **The lone keeper:** a watch meant for two, left to one, who pays with the shared night | candidate, provisional (spine REQ-9; frame Q-5) | K13 row 22 (R1 L347, L362–363, L368, L385; R2 L288) | list (a), row 27 ADD; row 18, RF-13 ADD; row 12, CF-3 SUP |
| G-261 | **The hazard outdoors is made known to someone else** (who is out; the state of the snow; night departures reported; only a credentialed corps on the ice) | NAR; the rule forms to Phase 7 | K14 row 23 (R1 L143; R2 L113); K14 row 28 (R1 L235, L262); K14 row 39, note (R1 L326, L351) | row 12, CF-3 NAR: the shadow stands only where no practice makes the outdoor limit known |
| G-262 | **Unbooked work gets the margin of the booked instrument** | held until §22 is read (K12 Q-6) | K12 row 19 (R1 L123, L160) | row 41 ADD a fourth instance, conditional; row 13, CF-4 NAR; list (a) |
| G-263 | **A scarce supply brought on an interval is shared out by standing, with nobody deciding** | candidate (as reported, "said to") | K14 row 13 (R2 L24) | rows 31, 41 SUP; rows 8, 47 ADD; list (a) |
| G-264 | **A separation kept by custom, not rule:** the function's amenities reached through someone inside it | a form only, provisional | K13 row 14 (R1 L171, L173, L183, L187) | list (a), row 27 ADD; bears on row 19 |
| G-265 | **The outlying work site, permitted and paid in distance** | held until a layout exists (K14 Q-1) | K14 row 14 (R1 L37, L57; R2 L32) | row 12 ADD a spatial form, conditional |
| G-266 | **The cost read as worth** (structure only) | held, not counted (K14 Q-8) | K14 row 30 (R1 L223, L247; R2 L201) | row 12, CF-3 would ADD |

*Does not apply (GRUDGING TOLERANCE):* K12 rows 20, 34, 40, 44; K13 rows 10, 18, 30; K14 rows 38, 44, 49. *Silent:* K12 row 26.
*Moved out of the frame as policy:* K12 row 39 (limited provision chosen on purpose; row 19 NAR by the policy/shadow line). *Notes:* K14
row 29 (work shared by draw, a candidate for row 19 and Phase 3, not a quadrant entry).

*Counts:* STRENGTH 20 · DEFICIT 17 · STANDING COST 18 · GRUDGING TOLERANCE 11 (66). Merged from two or more units: G-201 (3 units),
G-202, G-221 (3 units), G-222, G-223, G-229, G-230, G-232, G-238, G-239 (3 units, with K14 row 67), G-240, G-243, G-249, G-250, G-251,
G-255, G-256, G-257, G-258 (19). G-247 is grouped, not merged.

## Convergence across the group

*Checked from what the unit files record, never assumed (`DR-141` item 3; runbook L2620). A shared customer or a shared event is not a
shared practice (K12 §4, L154). The deep space network (K12 #64, #65a, #65b, with the Apollo-era equipment at #63) is one root; the
telegraph picks K13 #70, #71 (and #72 until checked) one root; K14 #79 and #81 one monastic root. No unit file records a connection
between a K12 pick, a K13 pick and a K14 pick.*

| # | Practice, and the shared reason | Places, by unit row | Connection checked | Count I used |
|--:|---|---|---|---|
| CV-201 | Sited for an absence of interference, because faint signals need quiet | K12 row 51 (#63; the network once; the 1961 pair once); K13 row 32 (#74, R1 L442) | #74's move was its own team's decision; its Apollo tracking is a shared event, not a shared practice | **4 independent.** K13's #70 (anchors and a cable) is **not added**: its reason protects a line, not faint signals |
| CV-202 | Contact held through the hours when the crew rests, by a thin rostered presence, because traffic or passes arrive at any hour | K12 row 55 (the network once; #66); K13 row 34 (the telegraph root once) | the 1860s–70s telegraph root, the network and #66 are unconnected | **3 independent;** a 4th if K13 #72 is shown independent (K13 Q-12) |
| CV-203 | Planned downtime of the largest structures, scheduled outside their use, because big structures need periodic heavy repair | K12 row 58 (the network once; #69); K13 row 25 (#74, R2 L363) | #74 is outside the network and the 1961 pair | **3 independent** |
| CV-204 | Operators formed on the job at the working instruments, for the network's own needs | K12 row 50 (the network: sign-off, simulation; one root, K12 row 62); K13 row 7 (#70) | a cable company of the 1870s and a space network: unconnected | **2 independent.** K14 row 45 (#85) is not added: its reason is religious formation |
| CV-205 | A support household of trades around the signal staff, because a station draws in the trades that keep it standing | K12 row 28 (#65b and the network, one root); K13 row 17(b) (#72) | unconnected | **2 independent** |
| CV-206 | The remote post's living supplied from beyond the site, because the site cannot supply or be reached | K13 row 31 (#73; #72; #71 with #70); K14 row 17 (#81, "everything must be in before the seal") | #81 is unconnected to the K13 picks | **3 or 4 independent** (K13's 2–3, plus #81). K14 row 59's #79 and #84 are not added (other reasons). K12 row 54 (reserve power, because contact must not lapse) is a **separate** practice, 3 independent there |
| CV-207 | A practice held only by doing ends with its doers | K12 row 46 (#69); K14 row 33 (#83) | unconnected | **2 independent** (the reasons the chains broke differ; the reason loss follows is the same) |
| CV-208 | A tie between two parties held by a recurring shared act or renewal | K13 rows 27, 29 (#91); K14 row 11 (#79) | unconnected | **2 independent** (mechanism only; K14's two-population compact does not apply) |
| CV-209 | Weather is what stops a relay or an instrument | K13 row 33 (4 places); K12 rows 8 (#63, wind) and 48 (#69, a storm) | each site's weather is its own physics (K13's own rule) | **up to 6 independent, as divergence only** (Kunlun's stillness removes it; written narrowly, Q-210) |
| CV-210 | The hazard outdoors is made known to someone else | K14 row 51 (#81, #82, #83); K12 row 81 (the network's 1960s sister station: a clipboard warning that someone is up the antenna, R2 L130) | unconnected | **3 firm** (K14); the K12 case is **a candidate 4th only**, since K12 holds it as a detail that follows only if earned (answers K14 REQ-6 for item 51) |
| CV-211 | Removal carried off a site that cannot shed it | K14 row 52 (#82, #83); K12 row 37(b) (#66) | unconnected | **2 firm;** #66 is consistent but its reason is not stated, so **not added** (answers K14 REQ-6 for item 52) |
| CV-212 | A practice offshoot beside the station, founded by its own experts | K12 row 56 (#63, #69); K13 row 26(a) (#74's society) | unconnected | **2** (K12's); #74's society is **not added**: its founding by the observatory's own people is not recorded |
| CV-213 | Automation takes the routine; the part needing a person at the site stays | K12 rows 9, 11 (#63); K13 row 35 (#70, #71 once); K14 row 15 (#81) | unconnected | **Recorded, not counted:** no common reason is stated at all three |

*Checked and not counted:* fixed daily schedules (K14 row 56; K13 row 20): the reasons differ (a rule of prayer; relief of keepers). A
record checked from outside (K13 row 19; K14 row 41): different reasons (tracing errors; fraud). Places closed to a category of people
(K12 RF-4; K13 row 40; K14 row 49): different reasons, pointers only.

**Unit-internal convergences, carried with their counts.** K12: row 51 (3), 52 (1 root, no independent weight), 53 (4, reason partly
UNVERIFIED), 54 (3), 55 (2), 56 (2), 57 (4), 58 (2), 59 (2), 60 (3, reserved); rows 61–65 not convergences. K13: row 31 (3, or 2), 32
(2), 33 (4), 34 (once; at most two), 35 (once), 36 (once); rows 37–42 not counted. K14: row 50 (2), 51 (3), 52 (2), 53 (candidate, 2,
reason not established), 54 (candidate; reason stated for one of three), 55 (candidate, 2), 56 (candidate, 2); rows 57–62 not
convergences (62 a pointer only).

## What the group would move in the spine

*A proposal for Stage B2, never a rewrite.*

| Spine part | Where the units agree | Proposals | Conflicts (both sides) |
|---|---|---|---|
| **(a) Grudging tolerance** (rows 27, 42) | All three: row 27 is no longer silent, **candidates only**, none counted until Stage B recounts (K12 row 66; K13 row 43; K14 row 63) | G-256 to G-266; the policy/shadow line (K12 row 39) | **Row 12's shadow:** SUPPORTED by G-258, G-259, G-260 (K14 row 22; K12 row 38; K13 row 22); NARROWED by G-261 (K14 rows 23, 28, 39; conv 51): it stands only where no practice makes the outdoor limit known (K14 Q-3). Thinnest still? K13 row 43 and K14 row 68: yes; K12 row 71: Stage B's count (K12 Q-17) |
| **(b) CF-4 and row 13** | All three: **move nothing until §22 is read at its source** (`DR-147` item 1; K12 row 67; K13 row 44; K14 row 64) | user pays (G-246); payer and rule-setter apart (K12 row 17); narrowing (G-241); scale tension (G-226); the margin (G-262); second carries first (G-203); a levy and a monopoly line (K13 row 44); below-cost service (G-252); a gift that narrows (K14 row 21); self-kept order and ceiling (G-218, G-253). **NAR:** a record of service is not a claim (G-236) | **The first-ranked work's exposure:** K12 row 42's third order (astronomy is the half no parent's choice can make obsolete) and K13 row 24 reading A (no outside funder; exposure runs inside, as lapse) **against** K13 row 24 reading B (if the nation's need is the relay, astronomy is exposed first when the relay's standing lapses). And the real ratio is inverted at #64 (about 5% astronomy; K12 row 67) |
| **(c) The supply's address** (row 56) | All three leave **"in the parent," PROVISIONAL** standing and support it (K12 row 68; K13 row 45; K14 row 65) | K12: narrow the wording to "in the parent, with a reserve held in the city" (G-242); K12: the instruments' consumables share the inflow (G-244); K14: stock against a season plus counted resupplies, conditional (G-221) | K12 row 68 narrows the address's wording on real comparables; K13 Q-13: a comparable is not a Kunlun line and cannot move it. Both can stand: the wording as a proposal, the status provisional. The heating half of spine row 65's call is in no unit (K14 REQ-5) |
| **(d) Rows 21, 25, 59, 61** | All three: **row 21's seam stands**; row 59's handed-down half stays nowhere; its capacity half gains candidates (G-201, G-209, G-210, G-213). **No real case of relearning a practice from records alone:** K12 row 69 finds none; K13 row 46 reinforces row 59 by contrast; K14's forms (rows 7, 45) are not such a case either (my check), so spine row 65's request stays open | simulation as the one formation needing no prior practitioner (K12 row 50) | **Rows 25 and 61:** NARROWED by K12 row 69 and K13 row 46 (formation at the working site) against **left standing** by K14 row 66 (its reader withdrew a narrowing in Round 3). **Row 61's form:** reword (K12 Q-15) against split into a movable and a site-bound half (K13 row 8) |
| **(e) Rows 9 and 26** | All three: **instrument upkeep is a named, visible trade** (G-239; K12 row 70; K13 row 47; K14 row 67); row 26's operating burden SUPPORTED; its authority note **not placed by this group** | K13: a possible third kind of standing cost, imposed by physics but paid by a named trade (K13 row 47, RF-8); K14: a standing rescue service (G-254) | none |
| **(f) The shape** (rows 51–52) | All three: **both labels stand;** reading W unchanged; F cost-dominant stands (K12 row 71; K13 row 48; K14 row 68) | report this group's entries separately with their inputs (runbook L2556–2559); G-232 adds a conflict, not a quadrant | **Row 55's failure modes:** K12 row 12 writes narrowing as a second form of **lapse**; K14 rows 21, 35 (RF-4, Q-2) propose a **third mode** beside collapse and lapse; K13 row 47 proposes a third **kind** of cost, a different axis |
| **(g) Shared roots** | K12: at most three G7 voices, all on G3's relay root (K12 row 72). K13: #70 and #71 one root, #72 with them until checked; rows 11, 23 once with G3 (K13 row 49). K14: largely independent of G3; #79 and #81 one root (K14 row 69) | Group: the K12 and K13 relay strands count once with G3; K14's keeping, hazard, removal and shared-work findings are the group's most independent G7 weight | none |
| **Rows 24–27** | Row 26: burden SUPPORTED by all; note unplaced. Row 27: candidates from all | — | **Row 24:** NARROWED by K12 row 73 (only #63 names a mild, ice-free climate; no pick shares Kunlun's cold, altitude or calm) against SUPPORTED by K13 row 50 (posts kept running at up to 2,340 m) and K14 row 70 (G-215). Both can stand: different picks. **Row 25:** see (d) |
| **The named axis** (row 64) | All three: **leave it standing;** its cost half SUPPORTED (K12 row 76; K13 row 51; K14 row 71); no rewording proposed | — | **Its keeping half:** K13 row 51 SUPPORTS it (stillness removes the weather that thieves the hours elsewhere, CV-209) against K12 row 76 (untouched: no pick keeps anything for free; Kunlun's own) and K14 row 71 (no G7 support; a contrast: the hospice's freezers) |
| **Deficit addresses** (rows 56–62) | Row 56 supported (all); row 57 untouched (all); row 59 as in (d) | row 58: the face kept apart (G-224; K12 row 77) and "contact at the boundary," an UNVERIFIED comparable not leaned on (K14 row 72); row 60 SUPPORTED by a station-built line (K12 row 77) | **Row 61:** NARROWED (K12 row 77; K13 row 52) against untouched (K14 row 72). **The count:** K12 row 77 offers a seventh, candidate address (the relay's need set outside, in the parent) against "unchanged" (K13 row 52; K14 row 72) |
| **Also** | CF-2: NAR (K12 row 75; upkeep in the light months), a timing question (K13 row 25), SUP (G-216). Row 18 and RF-13: NAR (G-238, G-260). CF-7 and `DR-147` item 2: K12 silent on altitude (K12 rows 79, RF-12); K13 a pointer (the mountain posts' first winter, illness tied to the huts; K13 row 53); K14 no narrowing of row 5 (K14 row 73, Q-5) | — | none between units |

## Cautions carried

| # | Kind | What, consolidated | Unit rows |
|--:|---|---|---|
| CA-201 | **Transcriptions (not carried)** | Every station's public face (visitor centers, tours, festivals); a town branded by its dish; the staff colony's imported leisure; tunnels, camel trains, semaphore arms; the valley's status rules, costume, cows and ritual; a pilgrimage, merit, lodging or visitor economy; a guardian population around the keepers; a center nobody may reach; a purity boundary; a seed vault's co-location at a real mountain; a lineage claimed from earlier first signals (CF-6's failure) | K12 row 80; K13 row 55; K14 §6 first bullet (L250–255) |
| CA-202 | **Vivid details that do not follow** | Light rules for other reasons; instruments' names; a dome held by air against wind; insignia on boulders; fire as a hazard; keepers who never knew the code as a robot-as-machine image; a bribed keeper; deep snow, a rope exit, flashlights on a retreating glacier; rescue dogs; stamp collecting; a novel's keeper (literary, not fact). *May follow only if earned:* the clipboard on the controls (K12 row 81) | K12 row 81; K13 rows 56, 57; K14 §6 second bullet |
| CA-203 | **Sensitive histories (none carried)** | Indigenous land, water and renamings at several picks; a removed-children institution; an expropriated orchard; treaty and intelligence disputes; a migrant camp; exclusions by status or sex; abuse cases; mining conflicts and protest deaths; a bulldozed cemetery; industrial disputes. Kunlun's ban on human presence is a safety measure, never read through any of them (`DR-148` item 3) | K12 row 82; K13 row 58; K14 §6 third bullet |
| CA-204 | **UNVERIFIED lines a contribution leans on** | G-202 (the ~11-month outage); G-207 (union continuity); G-208 (the 1982 grout loss; the listing grade); G-210, G-256 (figures); G-221 (a year's store); G-222 (the cable fault's cause); G-223 (crew continuity); G-224 (the reason for the face elsewhere); G-238 (daylight-only line; meal sittings; patrols); G-239 (the upkeep trades; repaint details); G-240 (1982); G-241 (the two-receivers line); G-242 (25 on site); G-245 (the blower); G-251 (06:00 services); G-257 (zone radii; interference disputes); G-215 (the series publication); K14 row 25 (the town's winter closing, held) | K12 row 83; K13 row 60; K14 §6 fourth bullet |
| CA-205 | **Figures whose basis is unstated or was stated late** | §22's 26.2% and 43.6%: basis (raw coefficient or adjusted; share of population or of workforce) unknown until §22 is read (K12 row 29; K13 row 64; K14 §6 seventh bullet); 38,906 = 0.262 × 148,497 on the raw figure (K12 row 29); "about 25%" only against cost with overheads, about 45% against direct costs (K14 row 43); "two orders of magnitude" on raw precipitation against the spine's design-grade figure (K14 row 20); 13 or 16 listed events (K12 row 86); unreconciled numbers no contribution rests on (K14 §6 sixth bullet) | K12 rows 29, 86; K13 row 64; K14 rows 20, 43 |
| CA-206 | **NOT FOUND facts that would change a contribution** | #70's staff counts; #72's pay; #74's headcount; the Tribute's present attendance (K13 row 61); the monastery's and the plateau's supply routes, resident monk counts, comparsa costs, what heats the hospice (K14 §6 fifth bullet) | K13 row 61; K14 §6 |
| CA-207 | **WANTED documents** | The regulator's zone document; the union–contractor agreement; #66's expansion assessment; #68's list entry; closure-era pages and oral histories (K12 row 84); station-era accounts of #70; the semaphore network's history; the Tribute's inventory sheet; the telescope's construction history; festival licensing (K13 row 62); the hospice's standard history; the 1817–1863 series; the audit office's text; the directorate's book; the town's population documents; the heritage report; the garden book (K14 §6 eighth bullet) | K12 row 84; K13 row 62; K14 §6 |
| CA-208 | **The GPS law and the early humans** | Picks standing in the same real-world country as one of `DR-147`'s two collaborating stocks are a coordinate only, never a cause, practice or identity of the early humans or founders (`DR-19`; `DR-148` item 3); the stocks are named nowhere here. The dead: pointers only (RF-201) | K12 row 85; K13 rows 59, 63; K14 §6 ninth bullet |

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Weigh the grudging-tolerance candidates (G-256 to G-266) and the policy/shadow line against row 27 and silence 42; recount the shape with this group's entries shown separately and their inputs named | K12 row 87; K13 row 68; K14 row 77 |
| HF-202 | **Step 2 amendment** | Re-read CF-4, row 13, row 19 and row 55's chosen half against §22 at its source, with the forms in (b) above; run the both-are-true test on the scale tension (G-226) and on the exposure conflict before writing | K12 row 89; K13 row 66; K14 row 76 |
| HF-203 | **Step 2 amendment** | Re-read row 18, RF-13, spine REQ-9 and Q-6 against the patterns of continuous contact (G-238, CV-202), conditional until the relay's form is known | K12 row 88 |
| HF-204 | **Step 2 amendment** | Row 56: supported as a pattern (CV-206), wording narrowed to "a reserve held in the city" as a proposal, status PROVISIONAL; the relay-need deficit candidate and its address | K12 row 90; K13 row 65 |
| HF-205 | **Step 2 amendment** | Rows 25, 59, 61 and row 21's transmission (G-201, G-228), with the conflict in (d) | K12 row 90; K13 row 67 |
| HF-206 | **Step 2 amendment** | Row 55: a third failure mode (narrowing or overload) and a third kind of cost (imposed, paid by a named trade), as candidates | K13 row 69; K14 row 79 |
| HF-207 | **Step 2 amendment** | Row 12 and CF-3 held conditional on no practice making the outdoor limit known (G-261); the cross-unit count for the hazard and removal convergences (CV-210, CV-211) | K14 rows 78, 80 |
| HF-208 | **Step 2 amendment** | The convergence counts and shared-root notes (CV-201 to CV-213); K12 and K13 relay strands once with G3; K14 largely independent | K13 rows 70, 71; K14 row 81 |
| HF-209 | **Step 2 amendment** | Row 20 and the CF-7 re-read: patterns and pointers only (G-219; K13 row 53) | K13 row 72 |
| HF-210 | **Step 3** | What the instruments are (radio, light, both; bands), whether they need quiet, a horizon and distance from power lines; the site's position for radio, latitude and orbital coverage as grounds; ice as a foundation; cryogenic load at the ambient cold | K12 row 91; K13 row 74 |
| HF-211 | **Step 3** | The relay: sole node or one of a chain; what only it reaches; which orbits; what carries its contact onward on the ground | K12 row 92; K13 row 77 |
| HF-212 | **Step 3** | Step 3.6, the Unrecognized Instrument: a reserve of practice in residents outside the function; records read again; formation in residence; a signed register as a guard against lapse; simulation as the lead for relearning from records | K12 row 93; K13 row 76; K14 row 83 |
| HF-213 | **Step 3** | Supply: real reserve spans as comparables; stock against a season; whether Hwy 37 runs through the dark months; what the instruments consume | K12 row 94; K14 row 82 |
| HF-214 | **Step 3** | Whether #70, #71 and #72 share a root; whether the two logging practices are connected | K13 row 75 |
| HF-215 | **Step 3** | Where Kunlun's discards go and where their removal ends; who keeps the shared outpost and where its staff rest | K14 row 84; K13 row 77 |
| HF-216 | **Phase 2** | The inverted year: upkeep in the light, least-cold months and observing in the dark (two working seasons, an inference); the hardest season the busiest; short cycles inside the clock-kept night | K12 row 95; K14 row 85 |
| HF-217 | **Phase 3** | How the mandated and free shares are borne, after §22: work by turn, by need, a yearly charge in turn, core plus turns | K14 row 86 |
| HF-218 | **Phase 4** | Daily life at the instruments; the watch's out-of-step rest and the lone keeper; payer and distribution forms; the warm room as the dark months' commons; a standing rescue service; outdoor instrument work as the coldest work, if the layout separates it | K12 row 96; K13 rows 78, 79; K14 row 87 |
| HF-219 | **Phase 5** | The handover as where keeping shows outside; the onward link and the one road as everyone's line; the public face outside a closed site; the tie with the one neighbor on the highway kept by renewal at a reachable point; contact at the boundary; whether the relay's keepers read what passes | K12 row 97; K13 rows 80, 81; K14 row 88 |
| HF-220 | **Phase 6** | Kept instruments as the city's past; a misreading passed on by sign-off; keeping without authorship (NOT SETTLED); a gap filled to look unbroken and who checks; the cost read as worth (held); a practice displaced from its role | K12 row 98; K13 row 82; K14 row 89 |
| HF-221 | **Phase 7** | The rule forms kept out of the frame: exclusion distances, rescue-cost and reporting rules, a credentialed corps, keepers' rules, communal duties with fines, limited provision as policy; who keeps the watch and the clock, who allocates warmth, charge and supply, who decides staffing, who checks the record, the outflow of holdings. Law waits for the DCI | K12 row 99; K13 row 83; K14 row 90 |

*Items whose target is after the DCI (`DR-149`) are recorded as reserved findings (RF-201), not as handed-forward rows (K14 Q-12; Q-226).*

## Questions, consolidated (all recommended answers PROVISIONAL)

- **Q-201 — Which grudging-tolerance candidates are written into row 27, and does any count in the shape?** *(K12 Q-3, Q-17; K14 Q-10.)* Write G-256 to G-260, G-263 and G-264 as provisional candidates; hold G-262 (until §22), G-265 (layout) and G-266 (faith waits); keep G-261 as a narrowing note; send K14 row 29 to row 19 and Phase 3; count none until Stage B2 recounts under spine Q-12.
- **Q-202 — Does row 12's shadow stand, given real cases that make the outdoor limit known?** *(K14 Q-3; K12 Q-10.)* Keep row 12 on its admitted lines, add the note that three unconnected places made the limit known (CV-210), and leave whether Kunlun does so to Phase 7; the rescue-cost rule supports row 12 in structure, its written form going to Phase 7.
- **Q-203 — May the frame use the cost a rule describes, sending the rule itself to Phase 7?** *(K13 Q-10; K14 row 28.)* Yes (`02` §3.3).
- **Q-204 — What may be written of the mandated share before §22 is read?** *(K12 Q-6, Q-8; K13 Q-7.)* Nothing about which work is mandated; hold the margin (G-262) and "second carries first" (G-203) with no quadrant fixed; if §22 mandates the function alone, run the both-are-true test on the scale tension and leave it flagged open.
- **Q-205 — May a third failure mode stand beside collapse and lapse?** *(K14 Q-2; with K12 row 12 as evidence.)* Offer one merged candidate, "overload, met by narrowing to a token or by calling in outside keepers," noting that K12 reads narrowing as a form of lapse; adopt only with Kunlun line support, after §22.
- **Q-206 — The relay's need set outside the city: a deficit, and its address?** *(K12 Q-11.)* A candidate only, not counted, addressed in the parent; decided after Step 3 says what the relay serves.
- **Q-207 — Which pattern of continuous contact fits Kunlun's relay?** *(K12 Q-5.)* Carry both (a day crew with a lone watcher; rotating 24-hour duty) as conditional readings; write neither until the relay's form is known.
- **Q-208 — Where do the instruments' quiet and the receiver-against-transmitter conflict belong?** *(K12 Q-2, Q-9; K13 Q-8.)* All conditional on Step 3's band: any rule goes to Phase 7; the kept distance is a standing cost, conditional (K12 Q-9); the residents' own emissions a grudging-tolerance candidate (K13 Q-8); the conflict carried, out of the shape count. The two placements are on different objects and both stand.
- **Q-209 — Is a station's own school a "university setting," and what happens to row 61?** *(K12 Q-15; K13 Q-1, Q-2.)* No, it is a different form; reword row 61 as formation on the job with the founding generation as the exception, keeping K13's movable/site-bound split beside it; hold both if frame AS-10 is ruled. K14 leaves rows 25 and 61 standing (see (d)).
- **Q-210 — How narrowly is "a gap is a keeper's lapse" written?** *(K13 Q-6; with K12 row 8.)* Narrowly: wind, fog and storm near-absent; snowfall and the cold remain; so most gaps, not all.
- **Q-211 — The yearly renewal of a tie: a relation or a calendar item?** *(K13 Q-11.)* A relation only (Phase 5); no ritual, date or legal form in-run.
- **Q-212 — Do the telegraph picks count as one root until checked?** *(K13 Q-12.)* Yes; weather excepted.
- **Q-213 — Is pick #65 two sub-parts?** *(K12 Q-7.)* Yes; their network role counts once.
- **Q-214 — May the picks be read beside `DR-147`'s early node and early humans?** *(K13 Q-4; K12 Q-4, Q-18.)* As patterns and comparables only, never for dates, events, rites or a monument, never tying a pick's country to the early stocks, and never tying the early deaths from lack of supplies to a reserve the city holds.
- **Q-215 — Is the relay to orbit the function longest on the site?** *(K13 Q-3.)* Not as stated; write only that a communications node preceded the city on its site.
- **Q-216 — Does the town at 4,670 m narrow row 5?** *(K14 Q-5.)* No; SUPPORTS in form only; the tension goes to the histories (`DR-16`).
- **Q-217 — The semaphore keepers' ignorance of what they relayed?** *(K13 Q-5.)* Record it, NOT SETTLED for Kunlun; Phases 5 and 6.
- **Q-218 — May a religious mechanism give its structure to the frame before the faith stage?** *(K14 Q-8.)* Structure only, labeled, held and not counted.
- **Q-219 — Must a pick resting on visitors, lodging or merit be written as a stated divergence?** *(K14 Q-4.)* Yes; dropping it loses the record that it was looked at.
- **Q-220 — How does a self-protecting instrument count?** *(K12 Q-1.)* Both rows on different objects; the STRENGTH once.
- **Q-221 — The research center that drew a population?** *(K12 Q-12.)* Reserved; its SOURCED staff figures only as a comparable for row 19's pull.
- **Q-222 — Who decides the function's staffing?** *(K12 Q-13.)* Leave the silence; Phase 7 after the DCI.
- **Q-223 — Is the pressure-held dome an admissible comparable?** *(K12 Q-14.)* Yes, as a comparable only.
- **Q-224 — How does a funding relation bear on spine Q-9?** *(K13 Q-9.)* Weak, indirect evidence only.
- **Q-225 — Can comparables move row 56 from PROVISIONAL?** *(K13 Q-13.)* No.
- **Q-226 — Where do the dead go, and may the burial facts be listed?** *(K14 Q-11, Q-12; against K13 row 73, which hands them to the Step 2 amendment.)* List them as pointers only, unadjusted, in a reserved finding targeted after the DCI (`DR-149`), not as a handed-forward row.
- **Q-227 — The mountain gardens: inherited upkeep or a tolerance paid in distance?** *(K14 Q-1.)* K14 reader B's standing-cost placement (G-247); K14 reader C's spatial reading held (G-265).
- **Q-228 — A standing rescue service in the cost quadrant now?** *(K14 Q-6.)* A G7 candidate, provisional on frame Q-5; any rule to Phase 7.
- **Q-229 — Phase 3 mechanisms for bearing the shares?** *(K14 Q-7.)* Candidates only, after §22.
- **Q-230 — Convergence item 50 as evidence for the axis's cost half?** *(K14 Q-9.)* Yes, the cost half only.
- **Q-231 — To the orchestrator: a positional PROOF line carrying an ethnic label.** *(K12 Q-19.)* Mark it EXEMPT, the conservative form. (No positional line on this list carries a forbidden name; see the note above the PROOF blocks.)
- *Withdrawn or lapsed, recorded only:* K12 Q-16; K14's lapsed B Q-103.

### Reserved findings, consolidated (not adopted)

- **RF-201 — The dead and any monument: pointers only, target after the DCI** (`DR-147` item 2(d)–(e), `DR-148` items 1–2, `DR-149`); no mechanism, rite, layout or monument; the robots' own standard governs. *(K12 RF-3, RF-6; K13 RF-17, row 63; K14 RF-3, RF-5.)*
- **RF-202 — Places closed to a category of people,** each a pointer to rows 5 and 58 by divergence. *(K12 RF-4; K13 RF-18; K14 RF-9.)*
- **RF-203 — The keepers as an organized body; the handover as leverage** (Phase 7). *(K12 RF-1.)*
- **RF-204 — The scale tension under `DR-147` item 1** (G-226). *(K12 RF-2.)*
- **RF-205 — The second function carries the first** (G-203). *(K13 RF-2.)*
- **RF-206 — A third failure mode; a third kind of cost.** *(K14 RF-4; K13 RF-8.)*
- **RF-207 — The network supplies its remote post; the supply was the hardest find.** *(K13 RF-1; K14 RF-10.)*
- **RF-208 — Formation at the working station.** *(K13 RF-3.)* **RF-209 — A watch bounded by a fixed hour.** *(K13 RF-4.)*
- **RF-210 — Two "CONFIRMED" verdicts narrow in substance.** *(K13 RF-5.)*
- **RF-211 — The city as its instruments' nearest neighbor; a receiver against a transmitter.** *(K13 RF-6, RF-14.)*
- **RF-212 — The amateur watcher.** *(K13 RF-7.)* **RF-213 — Payer forms for distributed costs.** *(K13 RF-10.)*
- **RF-214 — "Use by day, rest at home," by shape only.** *(K13 RF-11.)* **RF-215 — The weather convergence.** *(K13 RF-12.)*
- **RF-216 — The lone keeper.** *(K13 RF-13.)* **RF-217 — Renewal as the remedy for lapse; a compact of reciprocity.** *(K13 RF-15; K14 RF-2.)*
- **RF-218 — A communications node preceded the city; the mountain posts as a comparable; this group is silent on altitude except as pointers.** *(K13 RF-9, RF-16; K12 RF-12.)*
- **RF-219 — A research body, not a station, drew a population.** *(K12 RF-5.)* **RF-220 — Anniversaries by decade; the sun's return as an event (holidays wait).** *(K12 RF-7, RF-15.)*
- **RF-221 — Shared disasters: one root only.** *(K12 RF-8.)* **RF-222 — Contact by passes or by chain.** *(K12 RF-9.)*
- **RF-223 — Kunlun is somewhere the source never went: no pick is a city grown from a station.** *(K12 RF-10.)*
- **RF-224 — Recurring outside inspection** (law; the DCI). *(K12 RF-11.)* **RF-225 — Decline and revival arcs are earlier states.** *(K12 RF-13.)*
- **RF-226 — A shared real-world nation carries no weight.** *(K12 RF-14.)* **RF-227 — Outflow from a keeping place.** *(K14 RF-1.)*
- **RF-228 — A standing rescue service.** *(K14 RF-6.)* **RF-229 — The cost read as worth.** *(K14 RF-7.)* **RF-230 — A record checked from outside.** *(K14 RF-8.)*
- **RF-231 — K14 largely independent of G3.** *(K14 RF-11.)* **RF-232 — The spine's display count, 763 against 762 by `wc -l`** (confirmed by this reader). *(K14 RF-12.)*

### Requests, consolidated

- **REQ-201 — §22 of the industry sheet at its source,** with the basis of 26.2% and 43.6% (carries spine REQ-7; `DR-147` item 1). High. *(K12 REQ-4; K13 REQ-2; K14 REQ-1.)*
- **REQ-202 — What the instruments are and need** (medium, bands, quiet, horizon; what the city emits near them; shared instruments). High. *(K12 REQ-2; K13 REQ-3.)*
- **REQ-203 — The relay: sole node or chain; orbits; the onward ground carrier** (carries spine REQ-9). High. *(K12 REQ-3; K13 REQ-1.)*
- **REQ-204 — A physical layout** (carries spine REQ-11). Moderate. *(K12 REQ-5; K14 REQ-3; part of K13 REQ-3.)*
- **REQ-205 — Step 3 physics:** ice as a foundation; orbital view at the site; cryogenic load; a pressure-held enclosure. *(K12 REQ-1.)*
- **REQ-206 — What the instruments consume beyond power.** *(K12 REQ-6.)* **REQ-207 — Whether Kunlun's inflow has a season (Hwy 37 in the dark months).** *(K14 REQ-4.)*
- **REQ-208 — What heats the hospice (#81).** *(K14 REQ-5.)* **REQ-209 — The shared outpost: who keeps it, on what terms, where its staff rest.** *(K13 REQ-4.)*
- **REQ-210 — The WANTED documents** (CA-207). *(K12 REQ-7; K13 REQ-5; K14 REQ-7.)*
- **REQ-211 — To the orchestrator: the graph hook** fired in all three units' runs and was disregarded under `DR-145` item 2 with `DR-6`; recorded so the carve-out stays visible. *(K12 REQ-8; K13 REQ-6; K14 REQ-2.)*
- **REQ-212 — K14's request to check other units for its two firm convergences:** answered for this group at CV-210 and CV-211; the other groups are Stage B2's. *(K14 REQ-6.)*

*Note on the PROOF blocks below: no positional line on this list carries a forbidden name, so no block needs an EXEMPT line. Entry 2's
last admitted line (L636) is blank, so its LLAST field is empty. Entry 3's count is `wc -l` (762), not the Read display (763).*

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
QUOTE: Do not ask which generator is right.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: G7 cannot move G2's physics.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K12.md
LRANGE: 41-269,360-384
LINES: 254
L1: ## 2 · Claims tested
LMID: | 59 | **The canteen as the one all-staff room of a remote workplace**, because everyone is fed in one place | The network (the canteen at Honeysuckle was the only room large enough to hold all staff, R2 L130; #64 had a cafeteria by 1970, R1 L129); #66's town as a company town (residents ate at the company canteen; the first restaurant opened in 1979; R2 L331) | The network: one root. A mining company town: unconnected. | **2 independent.** Adjusted: robots do not eat; the necessity every resident goes to is warmth and charge (row 8). So the common room's counterpart would be where rest is taken warm: a Phase 4 and Phase 7 question, not a finding. | C CV-207 |
LLAST: | **Q-19** | To the orchestrator: R2's middle positional line carries an ethnic label. Does it need an EXEMPT line? | All three readers marked it EXEMPT in their PROOF blocks, the conservative form. This file copies no PROOF block, so the label is not reproduced here. | A Q-5 · B · C |
QUOTE: Every contribution on the relay strand counts once with G3: this unit's picks are all ground stations.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K13.md
LRANGE: 39-251
LINES: 213
L1: ## Claims tested
LMID: | 47 | **(e) Rows 9 and 26** | **Instrument upkeep is a named, visible trade** in every case that records it (weekly cell renewal, item 17; firewood, spares and inspectors' rounds per post, item 21; phased repainting and maintenance that stops observing, item 25). That puts row 9 on the visible side while row 8 (warmth) stays invisible and everyone's, which supports the named axis's cost side (the chosen half paid by a few, visibly to each other, row 54). **So row 55's split may have a third kind** (B): a cost imposed by physics yet paid by a named trade. **Row 26's "authority" note** comes from picks outside this unit and is not placed here: #73 is a comparable for a line under a national authority, whose cost fell on the keepers' pay and regime; #74's funding relation is offered to spine Q-9 as weak, indirect evidence, read as exposure (A) or as a recurring standing cost (C): Q-9. | Items 17, 21, 24, 25; R1 L257–258, L359, L362, L368, L448, L450, L466; R2 L363, L364 | A 40 · B move-105, move-110 · C move-205 |
LLAST: ---
QUOTE: Places sharing a root count once (`DR-141` item 3); connection is checked, not assumed (runbook L2620).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K14.md
LRANGE: 76-449
LINES: 374
L1: ## 2 · Claims tested
LMID: - **Sensitive histories, as the rounds report them (reported neutrally, none carried):** at #79, the state development project
LLAST: ---
QUOTE: Convergence across units is Stage B's.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
