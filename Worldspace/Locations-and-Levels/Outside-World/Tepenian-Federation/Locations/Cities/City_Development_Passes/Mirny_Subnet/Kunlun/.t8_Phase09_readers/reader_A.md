# Kunlun — Phase 9, populations — T8 Round 1, reader A

## 0 · Reading log

- Brief read (T8_brief_04_Phase_09.md), whole.
- List file `.t8_required_04_Phase_09.txt` read: 29 entries (matches the brief's count).
- wc -l run on the whole-file entries: e1 20 · e2 183 · e3 45 · e6 507 · e7 261 · e8 222 · e9 54 · e10 89 · e11 48 · e12 43 · e13 52 · e14 67 · e15 37. (Process note: the one `wc -l` call used a shell glob that expanded to exactly the four listed chapter READMEs; no other file was touched.)
- e1 Phase_9.md (FULL, 20) read. first "# Kunlun — Datasheet · Phase 9" · mid (L10) "|---|---|---|" · last (L20) "relations, dual-tagging, swap test —".
- e2 Robot_Physiology_Quick_Reference.md (FULL, 183) read. first "# Tier U Reference — Robot Physiology" · mid (L92) "aren't produced sexually. Genuine internal" (checked by sed) · last (L183) "- ⏸️ **Not decided (research):** robot sustenance".
- e3 Doll_Representation_Categories_Quick_Reference.md (FULL, 45) read. first "# Doll Representation Categories — Quick Reference" · mid (L23) ">    Most prominently (but not limited to)" · last (L45) "⚠ **Sheet note (not source text)".
- e4 00_RUNBOOK.md 2662-2752 (91 lines), one Read. first "# Step 4 — Write the phases" · mid (L2707) "> | | |" · last (L2752) "> to go check whether it was correctly refused".
- e5 03_The_Phase_Spine.md 82-272 (191) then 1026-1098 (73); two Reads; set = 264. first "# 0. Why eleven, and why these" · mid (#132 = L213) "| **3** Surface & Texture | climate data" · last (L1098) blank (checked by sed).
- e6 Robot_Physiology_and_Cultural_Practices.md (FULL, 507) read in one Read (display showed a phantom L508). first "# Robot Physiology and Cultural Practices" · mid (L254) "> **`Siligel_Composition_Research.md`**" · last (L507) "> write that a robot left in the cold **can** die".
- e7 00b_General_Population_Discipline.md (FULL, 261) read. first "> # ⚠ ULM COPY" · mid (L131) blank (checked by sed) · last (L261) "baseline stated beside it.".
- e8 00d_Shadow_Proportion_Discipline.md (FULL, 222) read. first "> # ⚠ ULM COPY" · mid (L111) "> **A district operates on its own sincere conception" · last (L222) "secretly awful*, the proportion is wrong".
- e9 Laws_of_Robotics.md (FULL, 54) read. first "# The Fundamental Laws of Robotics" · mid (L27) "consent. A ..." (positional; carries a demonym; see the PROOF block's EXEMPT line) · last (L54) "- What further laws (the list is explicitly".
- e10 Robot_Universals README.md (FULL, 89) read. first "# Robot Universals" · mid (L45) "### [Part I — Ground-Level Fundamentals]" · last (L89) "27. [Cross-Media Application]".
- e11 ch.11 README (FULL, 48) read. first "# Chapter 11: Kinship, Clan" · mid (L24) "(Chapter 3) is not authoring" · last (L48) "them. What is different is the shape".
- e12 ch.12 README (FULL, 43) read. first "# Chapter 12: Cooperation" · mid (L22) "same way human culture itself" · last (L43) "robot's character has to be earned".
- e13 ch.13 README (FULL, 52) read. first "# Chapter 13: City/Locality" · mid (L26) blank · last (L52) "alongside.".
- e14 ch.14 README (FULL, 67) read. first "# Chapter 14: Generational Identity" · mid (L34) "installed in cities across the Federation" · last (L67) "implying anything about the earlier generation's own worth.".
- e15 Doll_Representation_Categories.md (FULL, 37) read. first "# Doll Representation Categories" · mid (L19) blank · last (L37) "  not yet developed.".
- e16 DEVELOPER_RULINGS_LOG.md L2029 (1), L2034 (1), L2095-2121 (27): three Reads; set = 29. first (L2029) the DR-140 heading (carries another location's name; EXEMPT) · mid (#15 = L2107) blank (checked by sed) · last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED...".
- e17 00.1 contract 1-21 (21), 172-451 (280), 497-576 (80): three Reads; set = 381. first "# Kunlun — ULM Step −1: the input contract" · mid (#191 = L341) "| L116–L116 | EXCLUDED | — | A pointer to a multi-city" · last (L576) "- **Q-23 — Blank lines inside excluded sections".
- e18 00_Frame.md 1-20 (20), 84-363 (280), 380-556 (177), 582-687 (106): four Reads; set = 583. first "# Kunlun — ULM Step 0: the frame" · mid (#292 = L355) "| G0-43 | `06` L55–56 | Add your worked examples" · last (L687) "  characterizes no place, and carries nothing about another location".
- e19 01_Inherited.md 1-20 (20), 62-202 (141), 240-406 (167): three Reads; set = 328. first "# Kunlun — ULM Step 1: the audit of what is inherited" · mid (#164 = L242) "### Reserved findings (RF): found, not adopted here" · last (L406) "  (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18".
- e20 02_Spine.md 1-23 (23), then 95-660 (566) read in three consecutive chunks inside the span (95-294, 295-474, 475-660) because one Read exceeded the tool's size limit; set = 589. first "# Kunlun — ULM Step 2: the spine" · mid (#295 = L366) blank · last (L660) blank (both checked by sed).
- e21 02.2_Step2_Amendment.md 1-21 (21), 262-414 (153), 435-479 (45): three Reads; set = 219. first "# Kunlun — ULM Step 2 amendment (Stage B2)" · mid (#110 = L350) "| 176 | Workforce | 148,497 | 148,497 |" · last (L479) blank (checked by sed).
- e22 03_Research.md 1-21 (21), 66-326 (261), 440-471 (32): three Reads; set = 314. first "# Kunlun — ULM Step 3: Research, aimed at what Step 2 named" · mid (#157 = L201) "| 94 | Huts that close for winter |" · last (L471) "B7 HF-1 to HF-5. (C)".
- e23 04_Phase_02 1-20 (20), 142-333 (192), L359 (1), L376 (1): four Reads; set = 214. first "# Kunlun — ULM Step 4, Phase 2: composition and arrival" · mid (#107 = L228) "| 84 | **When as much as where (robots)** |" · last (L376) "| RF-9 | **Builds and senses as the visible native line,**".
- e24 04_Phase_03 1-26 (26), L96 (1), 149-397 (249, read in two consecutive chunks 149-273, 274-397), L415 (1), L437 (1); set = 278. first "# Kunlun — ULM Step 4, Phase 3: surface and texture" · mid (#139 = L260) "| 108 | **Whom she sees:** robots only" · last (L437) "| RF-1 | **The senses' lean.**".
- e25 04_Phase_04 1-26 (26), L105 (1), 179-414 (236, two consecutive chunks 179-296, 297-414), L425 (1), L432 (1); set = 265. first "# Kunlun — ULM Step 4, Phase 4: ordinary life" · mid (#133 = L284) blank (checked by sed) · last (L432) "| Q-10 | **(R3 c)** Are Kunlun's ~1,856 maintenance workers".
- e26 04_Phase_05 1-14 (14), 126-381 (256, two consecutive chunks 126-253, 254-381), L453 (1); set = 271. first "# Kunlun — ULM Step 4, Phase 5: relation and geometry" · mid (#136 = L247) "| 59 | **Partners from the launch neighbor**" · last (L453) "| REQ-9 | **The medical file's L15–16 and L140**".
- e27 04_Phase_06 1-22 (22), L90, L97 (1 each), 157-403 (247, two consecutive chunks 157-280, 281-403), L528 (1); set = 272. first "# Kunlun — ULM Step 4, Phase 6: meaning" · mid (#136 = L268) "| 77 | **(d) A robot run down outdoors at the hour of rest**" · last (L528) "| 47 | Spine L494's row targets Phase 10".
- e28 04_Phase_07 1-22 (22), L100, L155 (1 each), 220-455 (236, two consecutive chunks 220-337, 338-455); set = 260. first "# Kunlun — ULM Step 4, Phase 7: order" · mid (#130 = L325) "| 69 | **Its forms here:** a robot made for a need" · last (L455) "| 140 | After the run | Datasheet corrections".
- e29 04_Phase_08 1-32 (32), L85, L89, L90 (1 each), 148-425 (278, two consecutive chunks 148-286, 287-425), L461 (1); set = 314. first "# Kunlun — ULM Step 4, Phase 8: making" · mid (#157 = L269) "| 66 | **Outdoors, motion is cheap and stillness is dear.**" · last (L461) "| RF-5 | A hearing lean toward vibration".
- All 29 entries read. Positional lines checked read-only with `sed -n 'Np'` inside admitted ranges (e2 L92; e3 L23, L45; e4 L2707, L2752; e5 L213, L1098; e7 L131; e16 L2107, L2121; e17 L341, L576; e18 L355, L687; e19 L242; e20 L366, L660; e21 L350, L479; e22 L201; e23 L228, L376; e24 L260, L437; e25 L284, L432; e26 L247, L453; e27 L268, L528; e28 L325, L455; e29 L269, L461).
- Sheet-validation source openings: every source the two sheets cite at a line I use is either on my list and already read whole or at its admitted lines (e6, e13, e14, e15, e16 L2034), or not on my list and **not opened** (`Robot_Cold_Physiology.md`; `DEVELOPER_RULINGS_LOG.md` L2003). No extra file was opened. The datasheet's cited sources `Step_0.md` and `Specs/Kunlun.md` L91 are not on my list and were not opened.

---

## Canon opened

| Entry | File (span) | Result |
|--:|---|---|
| 1 | `Datasheets/Phase_9.md` (FULL) | ✅ OPENED, read first; differences in DD rows below |
| 2 | `Robot_Physiology_Quick_Reference.md` (FULL) | ✅ OPENED, read first; validated (SV rows) |
| 3 | `Doll_Representation_Categories_Quick_Reference.md` (FULL) | ✅ OPENED, read first; validated (SV rows) |
| 4 | `00_RUNBOOK.md` (2662–2752) | ✅ OPENED |
| 5 | `03_The_Phase_Spine.md` (82–272, 1026–1098) | ✅ OPENED |
| 6 | `Robot_Physiology_and_Cultural_Practices.md` (FULL) | ✅ OPENED |
| 7 | `00b_General_Population_Discipline.md` (FULL) | ✅ OPENED |
| 8 | `00d_Shadow_Proportion_Discipline.md` (FULL) | ✅ OPENED |
| 9 | `Laws_of_Robotics.md` (FULL) | ✅ OPENED |
| 10–14 | Robot Universals README; ch. 11, 12, 13, 14 READMEs (FULL) | ✅ OPENED, all five |
| 15 | `Doll_Representation_Categories.md` (FULL) | ✅ OPENED |
| 16 | `DEVELOPER_RULINGS_LOG.md` (L2029, L2034, L2095–2121) | ✅ OPENED |
| 17 | contract (1–21, 172–451, 497–576) | ✅ OPENED |
| 18 | frame (1–20, 84–363, 380–556, 582–687) | ✅ OPENED |
| 19 | Step 1 (1–20, 62–202, 240–406) | ✅ OPENED |
| 20 | spine (1–23, 95–660) | ✅ OPENED |
| 21 | am. (1–21, 262–414, 435–479) | ✅ OPENED |
| 22 | Step 3 (1–21, 66–326, 440–471) | ✅ OPENED |
| 23 | Phase 2 (1–20, 142–333, L359, L376) | ✅ OPENED |
| 24 | Phase 3 (1–26, L96, 149–397, L415, L437) | ✅ OPENED |
| 25 | Phase 4 (1–26, L105, 179–414, L425, L432) | ✅ OPENED |
| 26 | Phase 5 (1–14, 126–381, L453) | ✅ OPENED |
| 27 | Phase 6 (1–22, L90, L97, 157–403, L528) | ✅ OPENED |
| 28 | Phase 7 (1–22, L100, L155, 220–455) | ✅ OPENED |
| 29 | Phase 8 (1–32, L85, L89, L90, 148–425, L461) | ✅ OPENED |

**The phase's MUST OPEN rows** (spine L1033–1040):

| MUST OPEN row | Status | What it gave this phase |
|---|---|---|
| **U** `Laws_of_Robotics.md`, binding | **OPENED** (entry 9) | Law 1 (full capacity to maximize her own future possibilities) and Law 2 (what she can do to others can be done to her), L3–4; both are civic safeguards built into how robots make robots, not programming in a robot's mind (L18–29); they inform the future constitution's spirit of "mutual vulnerability and reciprocity between all persons" (L43–46). Used at rows 30, 44, 49 |
| **U** `Robot_Universals/`, ch. 13 and 14 named | **OPENED** at its README (entry 10) and ch. 11, 12, 13, 14 (entries 11–14). The folder's other chapters are not on this list: **n/a by list**, not refused | Ch. 11 (clan from shared experience; the mentor institution; maker/made holds no weight), ch. 12 (convention learned, never installed), ch. 13 (identity seated in city-locality; body type carries essentially none), ch. 14 (Gen/Mark real, city-independent, never a hierarchy; a robot's fabrication and home city are, as a rule, the same place, L35–36). No line in the five files names Kunlun: opened, and empty of the city, **a result** |
| **U** `Doll_Representation_Categories.md` | **OPENED** (entry 15) | Four categories; only robots in use; categories 2–4 confirmed canon with no characters assigned (L26–27). Row 25 |
| **P** human-robot relations baseline | **OPENED** (entry 6, whole) | "egalitarian, skewed in favor of robots" (L377); the human-forbidden exception, a safety measure, not anti-human sentiment (L379, L408). Rows 26, 52–55 |

**Generators used:** G8, composition (contract row G8, entry 17 L251), the phase's primary input · G4, founding condition, PARTIAL (L247), with `DR-147` item 2 and `DR-148` item 3 for the early humans · G3, function and purpose (L246), through §22's sectors via am. rows 176–180 · G2, physical and environmental (L245), through the cold, the dark and the closure · G5, network position, PARTIAL (L248), through the edge populations (Phase 5) · G7, real-world inspiration (L250), carried from Step 3 as comparables only, **none new** · G6, absent (L249), none new: "none is sited here" · G1, deferred (L244; `DR-8`), not used.

**The handoff sweep.** Every row the orchestrator's sweep found, answered:

| # | File | Line | Row | How this phase takes it up |
|--:|---|---|---|---|
| S-1 | 02_Spine.md (20) | L494 | Row 77: G1 deferred to Phase 10, reconciled "once Phases 1–9 exist" | **Guard only:** its target is Phase 10; nothing here is written toward a symbol |
| S-2 | Phase 2 (23) | L160 | Row 52: the founders' stock is a minority (3 of 24 rows); a citation-only 26.41% parked for Phase 9 (REQ-4 there) | **In part:** taken up as row counts only (3 of 24 founding-wave rows; row 13). The parked 26.41% rests on a datasheet not on this list and is not used |
| S-3 | Phase 2 (23) | L239 | Row 88: Borrowed Form not run; "Phases 3–10 unwritten" | **Taken up:** no population category here comes up empty for want of material; renewal (Phase 2 row 89 (c)) is answered by arrival and making (rows 15–16) and formation by the mentor institution (row 39); nothing is borrowed |
| S-4 | Phase 2 (23) | L310 | Row 114: mixed builds seen and heard; "no sense or body type is stated here (RF-9; Phase 9)" | **Taken up:** rows 35–37 write the lean of builds and senses as a tendency |
| S-5 | Phase 2 (23) | L326 | HF row 119: which populations exist (launched founders, pulled specialists, made-here, founding generation, baseline and outside-every-sector, 24 rows as stock in Act 2, builds by where made, language by building, renewal gap, the early humans' dead, no living human, the parked figures) | **Taken up, the parked figures in part:** section A rows 5–26; the parked figures as row counts only (S-2) |
| S-6 | Phase 2 (23) | L359 | Q-19: how the majority outside the science sectors came; Phases 4 and 9 answer from the city's own needs | **In part:** their culture is written (rows 28, 40); **their arrival stays unwritten**; the made-here reading stays a candidate with no share (Phase 4 Q-3; Q-5 here) |
| S-7 | Phase 2 (23) | L376 | RF-9: builds and senses as the visible native line; which way they lean is Phase 9's | **Taken up:** rows 35–37, as tendencies, provisional on frame AS-5 |
| S-8 | Phase 3 (24) | L96 | Row 15: Phase 2's row 88 answered two ways; nothing borrowed | **Consistent;** nothing borrowed here (S-3) |
| S-9 | Phase 3 (24) | L216 | Row 81: the vibration need; the lean held for Phase 9 | **Taken up:** row 36 |
| S-10 | Phase 3 (24) | L393 | HF row 177: hearing and air-sensing lean as a tendency; builds suited to outdoor work with brittle equipment | **Taken up:** rows 35–37 |
| S-11 | Phase 3 (24) | L415 | Q-9: Phase 9 writes the lean as a tendency from the city's own needs, never an identity marker | **Taken up:** row 36; never an identity marker (row 38) |
| S-12 | Phase 3 (24) | L437 | RF-1: the senses' lean | **Taken up** as a provisional tendency (row 36; Q-3) |
| S-13 | Phase 4 (25) | L105 | Sweep row 22: Phase 2 Q-19 answered in part | **In part,** as S-6 |
| S-14 | Phase 4 (25) | L333 | Row 169: parked figures and their uses; "Phase 9 (populations by trade)" | **Taken up:** rows 6–11 carry the figures with their bases |
| S-15 | Phase 4 (25) | L411 | HF row 206: the populations whose days differ; the baseline's arrival as a candidate made-here layer; out-of-step trades; robot care at the flat rate, trained away; the trainee; bodies and senses weighted; founding generation reserved | **Taken up:** rows 6–20, 35–37 |
| S-16 | Phase 4 (25) | L425 | Q-3: may the baseline majority's arrival be read as made here for upkeep? Hold until frame AS-5 | **In part:** still held; AS-5 unanswered; written as a candidate with no share (row 15; Q-5) |
| S-17 | Phase 4 (25) | L432 | Q-10: are the ~1,856 maintenance workers residents trained away; do trainees come home? Leave open; Phases 5 and 9 | **In part:** still open. The medical lines that would settle it are not on this list (S-19; REQ-1); row 9 writes the trade, not the return |
| S-18 | Phase 5 (26) | L373 | HF row 134: the populations the edge creates (drawn specialists, winterers and light-month visitors, travelers at the airfield, partners and outpost staff, haulers, trainees, robots passing, the made-here); devotees reserved | **Taken up:** rows 17–20, 33 |
| S-19 | Phase 5 (26) | L453 | REQ-9: the medical file's L15–16 and L140 on Phase 9's list | **Not met:** the medical file is not on this list (REQ-1) |
| S-20 | Phase 6 (27) | L90 | Sweep row 3: spine L494 | **Guard only** |
| S-21 | Phase 6 (27) | L97 | Sweep row 10: Phase 3 L96 | **Consistent;** nothing borrowed |
| S-22 | Phase 6 (27) | L389 | HF row 139: the devout minority and the Watchers as two separate populations, no share; the faith sector a labor share; devotees reserved; the resident outside every sector as a movement's door; the keepers of the unbooked half; the early humans' dead a presence and a place, never a population | **Taken up:** rows 10, 12, 21, 31, 42 |
| S-23 | Phase 6 (27) | L528 | Row 47: spine L494 targets Phase 10 | **Guard only** |
| S-24 | Phase 7 (28) | L100 | S-4 there: spine L494, a guard | **Guard only** |
| S-25 | Phase 7 (28) | L155 | S-59 there: Phase 6 L90, a guard | **Guard only** |
| S-26 | Phase 7 (28) | L445 | HF row 135: the out-of-step trades; the resident who keeps her own night; the unrequired watcher; the keeper who will not stop; outside every sector; made for a need not taken to; trainees away; the robot held by the closure; robot care at the flat figure | **Taken up:** rows 8–9, 12, 16, 19, 29, 32 |
| S-27 | Phase 8 (29) | L85 | Note: spine L494 and Phase 3 L96 name "Phases 1–9" and "Phases 3–10" | **Consistent** (S-1, S-8) |
| S-28 | Phase 8 (29) | L89 | S-1 there: guard | **Guard only** |
| S-29 | Phase 8 (29) | L90 | S-2 there: Borrowed Form not run; gap (b) met by the mentor institution | **Taken up:** row 39 |
| S-30 | Phase 8 (29) | L205 | Row 32: hearing held; a lean toward vibration reserved for Phase 9 | **Taken up:** row 36 |
| S-31 | Phase 8 (29) | L261 | Row 63: builds and senses lean; which way here is Phase 9's | **Taken up:** rows 35–37 |
| S-32 | Phase 8 (29) | L414 | HF row 129: populations by making; the hearing lean as a need; hands and builds for gloved precision work, a need only | **Taken up:** rows 7–9, 35–37 |
| S-33 | Phase 8 (29) | L461 | RF-5: a hearing lean toward vibration | **Taken up:** row 36 |

**Sheet validation** (shared quick-reference sheets, as they stand today; one row per line used):

| # | Sheet and line | Cited source and line | Result |
|--:|---|---|---|
| SV-1 | Physiology sheet L11–16 (clothing, gloves) | general file L38–57 | MATCHES |
| SV-2 | L18–19 (dressed or not dressed, never gated by her body) | general file L47–51 | MATCHES |
| SV-3 | L23–24 (altitude costs nothing; cold costs a great deal) | `Robot_Cold_Physiology.md` | NOT CHECKABLE: the cold file is not on this list. The general file's companion box (L11–16) states the same in summary |
| SV-4 | L40–43 (safer moving than resting) | `Robot_Cold_Physiology.md` | NOT CHECKABLE (not on this list); consistent with general file L15–16 |
| SV-5 | L69–71 (downtime; leisure a condition of sanity; what the ULM writes) | general file L331–342; L2034 item 2; L2003 | MATCHES at L331–342 and L2034; L2003 (`DR-137` item 8) NOT CHECKABLE (not on this list) |
| SV-6 | L72–74 (the leisure history) | general file L350–362 | MATCHES |
| SV-7 | L83–86 (the baseline; the human-forbidden exception) | general file L377, L379 | MATCHES. The sheet does not carry the early deaths behind the ban (`DR-148` item 3, L2111): a lag, not a contradiction |
| SV-8 | L97–103 (ch. 13) | ch. 13 L12–52 | MATCHES |
| SV-9 | L104–105 (WHEN as much as WHERE) | general file L208–217 | MATCHES |
| SV-10 | L106–117 (ch. 14) | ch. 14 L8–60 | MATCHES |
| SV-11 | L118–121 (personality, build, language at fabrication) | general file L420–426 | MATCHES |
| SV-12 | L122–123 (kinship by shared experience) | general file L418; ch. 11 L18–44 | MATCHES |
| SV-13 | L129–135 (death; mortuary reserved) | general file L101–107, L142–170 | MATCHES |
| SV-14 | L143–147 (senses vary and lean to place) | general file L446–448 | MATCHES |
| SV-15 | L148–151 (dreaming; flight mode) | general file L450–467 | MATCHES |
| SV-16 | L152–156 (siligel mined, synthesized, shipped; warmth costs siligel) | general file L469–491 | MATCHES |
| SV-17 | L157–161 (cold can probably kill; write no how or temperature) | general file L495–507 | MATCHES |
| SV-18 | L162–163 (ancestry, for one robot) | the sheet's own pointer (L139–141): the general file's "Rulings of 2026-11-15" and `DR-137` | **DIFFERS (pointer):** the general file's appended section (L442–507) carries sensory specification, dreaming, siligel and cold death, and **no ancestry entry**. `DR-137` (L2003) is NOT CHECKABLE (not on this list). The rule itself stands at orchestrator-verified standing (brief §4 item 7) |
| SV-19 | L164–165 (the long-life tier) | same pointer | **DIFFERS (pointer):** no long-life entry in the general file's appended section; not used here |
| SV-20 | L174–177 (charge is electric charge from the supply) | L2034 item 4 | MATCHES (L2034 is on this list as entry 16 and was read as an admitted line) |
| SV-21 | L179–182 (everyday life waits; no national music form) | L2034 items 2–3 | MATCHES |
| SV-22 | Doll sheet L7–43 (the source pasted whole) and L3/L5 ("37 lines") | `Doll_Representation_Categories.md` L1–37; `wc -l` 37 | MATCHES line for line, including sheet L18 = source L12 |

**Datasheet differences** (entry 1 against the live sources; the live source governs):

| # | Datasheet line | Live source | Result |
|--:|---|---|---|
| DD-1 | L15: the categories file "(35 lines by `wc -l`)" | entry 15: 37 lines | **DIFFERS** |
| DD-2 | L17: "fatal to a human, harmless to a robot" | general file L11–16, L495–507; am. row 171 | **DIFFERS in its second half:** cold costs a robot charge, output and structural integrity and can kill. Also dated: no early humans (`DR-147` item 2) |
| DD-3 | L19–20: the phase's content "none of which exists yet" | this file | MATCHES as dated |
| DD-4 | L11: zero hits for Kunlun across `Robot_Universals/` | entries 10–14 | MATCHES for the five files on this list; the rest not on this list |
| DD-5 | L12: the Laws quoted | entry 9 L3, L4, L6 | MATCHES |
| DD-6 | L13–14: ch. 13 and 14 | entries 13–14 | MATCHES |
| DD-7 | L16: Census I 148,497, cited to `Step_0.md` (not on this list) | frame L94 | MATCHES at the frame |
| DD-8 | L7: "4 of 4" MUST OPEN addresses | spine L1033–1040 | MATCHES |

**List and brief.** The list governs; it agrees with the brief's 29 entries and spans. The brief's §4 rulings sources (L780, L1316, L1527, and others) are not on this list and are used only as the brief states them.

---

## 1 · The lens decision

| # | Finding | Grounds | Src |
|--:|---|---|---|
| 1 | **The lens: a shared constraint.** This city's populations organize their culture around **warmth kept through a cold that never lets up and a dark the road shuts in.** Every resident must take every rest warm, because every monthly mean is below −34 °C (spine row 8, §1.1); the hour is an agreement for ~264 days (spine row 10); and through the deep polar night the road is shut, so whoever is inside is carried on what was laid in (Phase 5 rows 16, 72; Phase 4 row 143, provisional). **Kind does not divide the city** (one kind); **origin does not** (row 2); **function divides the day, not the people** (row 3); **no exclusion falls on a resident** (the only exclusion is of humans, row 26) | spine rows 8, 10; Phase 4 rows 143, 178; Phase 5 rows 16, 72 | A |
| 2 | **Why not origin.** The founders come from the Founding Register only (`DR-19`): the founding stock of the launch neighbor's community (the two founding-wave stocks) plus the top-tier stock, on relation and geography (Step 1 rows 15–16), never the real station's operator. At the height the founding-wave stock is 3 of 24 origin rows; the largest row holds 15.09%, under a sixth; **no row is a majority, so no stock can be the city's default culture** (Phase 2 rows 49, 52, 78). At the height, written as an overall average, the city is in Act 2 (provisional, frame AS-8): origin is ancestry, not identity. Ch. 13: "city and culture of origin carries far more identity weight than Gen/Mark" (L29–30), and the city here is the city, not a stock | Step 1 rows 15–16; Phase 2 rows 49, 52, 78; frame AS-8; ch. 13 L27–36 | A |
| 3 | **Why not function alone.** The pull draws specialists (spec L179 via contract L381), but about 58 in 100 residents (86,284) are not in astronomy (0.60 × 103,688 = 62,213, 41.9% of 148,497); about 3 in 10 (44,809) keep the city running first (Phase 4 rows 77, 190). *Basis:* §22's own counts and raw sector shares on flat national working values; the baseline's 42,470 remainder carries Kunlun's own D = 2.70 on Phase 4 row 160's reading, which am. row 177 disputes (Phase 7 row 3). **Function sorts the day; it does not make separate peoples:** ch. 13's analogy of four people of very different builds and jobs from one city who are "unambiguously" that city's own (L14–25) applies directly | §22 via am. rows 176–180; Phase 4 rows 77, 160, 190; ch. 13 L12–25 | A |
| 4 | **Where kind does not divide the city, these do,** each in its own register: **trade** (whose work: upkeep, the keeping, the relay, care); **clock** (whose night: the made night or a second clock by trade, Phase 2 row 61); **season** (who was inside when the road shut; Phase 5 rows 54, 72); **making** (made here, provisionally, or arrived; Phase 2 rows 66, 74); **placement** (placed in a sector, or placed nowhere; Phase 4 row 133). And beside the living, **the dead**: the early humans, a past presence and a place, never a population (am. row 193) | as cited | A |

---

## 2 · A — The populations present, and the lens for each

*Census I governs (`DR-4`): 0 humans / 148,497 robots / 148,497 (frame L94). Band 4; the sub-location decomposition and the Band-5 distributional analysis are deferred by ruling, and this pass says so (frame line 3; contract row 39). Shares are of workers, never of hours (Phase 4 row 166). No population is named after a stock.*

| # | Population | Size, as written | Lens | Standing | Src |
|--:|---|---|---|---|---|
| 5 | **Every resident: the general population** | 148,497 robots, one national body (frame typicality property 4) | **Shared constraint:** the warm charge, the clock, the crossing, the closed dark | canon; Proposed | A |
| 6 | **The upkeep workers** (the baseline) | 44,809, 30.2% (§22 L2260 via am. row 177) | **The built environment and the constraint:** they keep the warm places warm and the running things running | DoI derivation | A |
| 7 | **The keepers of instruments and records** (astronomy, read broadly; ice-core science) | about 62,213 (41.9%) and about 15,553 (10.5%); half of each booked as national need (38,883, 26.2%) | **Function:** the keeping; and the cold rooms they dress to enter (Phase 3 row 120) | DoI derivation; Proposed | A |
| 8 | **The relay keepers** | in no §22 sector on any admitted line (am. L369–370; Phase 7 row 8); no count | **Function and a second clock:** orbit's passes (Step 3 row 16) | canon (silence); conditional | A |
| 9 | **Robot carers and sustenance handlers** | about 1,856 and about 483, at raw flat national rates (Phase 4 row 97) | **Function:** care for a population that is wholly robot; formed away (row 32) | DoI derivation (flat rate) | A |
| 10 | **The faith-sector workers** | about 15,553 (15% of the distinctive tier; 10.5% of residents) | **Chosen time:** a labor share, never a believer share; content waits (`DR-140` item 2; Phase 6 row 58) | canon (share); held | A |
| 11 | **The held sector** (altitude-legacy medical and facility maintenance) | about 10,369 (7.0%) | **Held:** a share only, not described, not read as care for anyone (`DEC-1202`; am. row 195) | held | A |
| 12 | **The resident outside every sector** | no share; §22 allocates the whole distinctive tier to four sectors (am. row 137) | **The shared constraint alone:** placeless, not absent (Phase 4 row 133) | Proposed (a mechanism) | A |
| 13 | **The 24 origin rows** | 1 / 14 / 9 rows; the founding-wave tag on 3 (Phase 2 rows 45, 48) | **Not a population:** stock and ancestry; the tag names stock, not arrival; no finding rests on a within-tier gap (`DR-12`) | canon | A |
| 14 | **The drawn arrivals** | no share | **Function (the pull)**, then the constraint once wintered (Phase 2 row 64; Phase 5 row 72) | canon (pull); provisional (wintering) | A |
| 15 | **The robots made here** | no share; provisional on a chamber in the city (frame AS-5, Q-9) | **The city itself** (ch. 13): built at a local community's initiative for a local need (general L424) | provisional | A |
| 16 | **The founding generation, if still resident** | none written | **Reserved** (frame RF-4; histories wait, `DR-16`) | reserved | A |
| 17 | **Light-month visitors and robots passing** | volume unwritten (Phase 5 REQ-3) | **Season:** present while the road is open (Phase 5 rows 54, 61) | canon (closure); provisional | A |
| 18 | **The robot held by the closure** | none counted | **Season:** a member against her plan (Phase 2 RF-5; Phase 5 rows 72, 74) | candidate | A |
| 19 | **Haulers; travelers waiting at the airfield** | unwritten | **The edge:** the open season; the corridor's one stopping place (Phase 5 rows 62, 64) | canon (node); open (who) | A |
| 20 | **The launch neighbor's staff at the shared outpost** | unwritten | **A relation, not a population of the city:** met at Mountain Pass Airport (Phase 5 rows 23, 59) | canon (pre-war clauses) | A |
| 21 | **The two minority faith populations:** the placeholder-named faith's devout minority; one roster denomination's Watchers | no share for either; none invented | **Belief, content waiting** (Phase 6 rows 44, 50, 54–55) | canon (placement); open (overlap, Q-6) | A |
| 22 | **Devotees on the faith tie along Hwy 37** | unwritten | **Reserved** for the faith stage (Phase 5 row 60; Phase 6 row 59) | reserved | A |
| 23 | **The early humans' dead** | no number, date or name (`DR-16`; `DEC-1198`) | **A past presence and a place, never a population** (`DR-147` item 2; am. row 193) | canon (place); form reserved | A |
| 24 | **Living humans** | 0 | **None is sited here:** human presence is forbidden as a safety measure (general L379; `DR-148` item 3) | canon | A |
| 25 | **Representation categories 2–4** (anthros, elves, aliens) | none | **None is sited here, never "none is possible here":** confirmed canon, with no characters assigned anywhere yet (entry 15 L26–27) | canon | A |
| 26 | **A resident's human partner** | not written (frame SP-2) | **Reserved:** if one exists, the bond is lived outside the city (Step 1 RF-3) | reserved | A |

---

## 3 · B — Per-population culture, drawing on every prior phase

*The ordinary condition first (phase spine L196–198): every resident is a robot, clothed, sheltered and mobile, dressed for the cold as preparation, never gated by her body (general L18–57). Altitude costs her nothing; cold costs charge, output and structural integrity, and a robot left in the cold can die, never how or below what temperature (general L495–507). The general population is written first (`00b`).*

| # | Population | Its culture, as the earlier phases and canon give it | Grounds | Standing | Src |
|--:|---|---|---|---|---|
| 27 | **Every resident** | Dresses at every door (Phase 4 row 81); crosses the outdoors moving, never standing (Phase 4 row 91); turns back at a point set by her own private reserve (Phase 4 row 92); rests warm at the hour the clock sets, and dreams (Phase 4 rows 82–83); takes siligel shipped in, so eating is warming (Phase 8 rows 18–20); fetches the overdue, not waits for them (Phase 6 row 36); is carried through the closed dark on what was laid in (Phase 5 row 72). Convention is learned, not installed (ch. 12 L11–30), and the cold enforces every rule but the clock (Phase 7 rows 65–66). **Expression, done:** a city walking at a working pace outdoors and resting together indoors | as cited | canon; Proposed | A |
| 28 | **The upkeep worker** (the commonest day) | Clearing what lands, re-leveling and lifting on moving firn, frost on optics, antennas, running parts, spares, stores laid in, in short outdoor bouts (Phase 4 rows 106, 128). Heavy work in the light months, a closed company in the dark. Her craft is keeping running what came from elsewhere (Phase 8 row 42). **How she came to the city is not written** (Phase 2 row 98). **Seen:** the first workers a newcomer meets are clearing, lifting and tending, not observing (Phase 7 row 20) | Phase 4 rows 106, 128; Phase 8 row 42 | Proposed | A |
| 29 | **The keeper** | Dresses to go *in* to kept-cold rooms; her own warmth is the holdings' one warming hazard (am. row 145; Phase 3 rows 116–120). **Her hardest season is her best:** the observing core falls at midwinter (Phase 4 row 129). Her authority on the station's methods rests on documents and on the sky, not on elders (Phase 7 row 63). Among keepers, the **keeper who will not stop** (Phase 4 row 111; unruled) and the **unrequired watcher** who stands still outside on her own reserve (Phase 4 row 120, candidate). **Seen:** a keeper in her coat indoors is at work (Phase 8 row 59) | am. row 145; Phase 3 rows 116–120; Phase 4 rows 110–111, 120, 129; Phase 7 row 63 | Proposed; candidate | A |
| 30 | **The relay keeper** | Keeps time by orbit's passes, shifting daily; a thin channel is always on; hands are needed only for a fault before morning (Step 3 rows 16, 32; conditional). **The likeliest to be out of step** with the made night (spine RF-13), charging where warmth is kept for few, at a higher cost per head, or cold and slow (Phase 4 row 113; contested locally, Phase 3 row 144). Her work is booked nowhere (am. row 147). **Every word the city exchanges with a human crosses the edge as signal** (Phase 8 row 77), and the relay is the city's line upward; whether its traffic carries human interlocutors is not written (RF-3) | Step 3 rows 16, 32; Phase 4 rows 113, 130; Phase 8 row 77; am. row 147 | conditional; candidate | A |
| 31 | **The faith-sector workers and the two minorities** | A labor share kept in the free tier as chosen time (Phase 4 row 121; Phase 6 row 58); a devout minority in "a city of science first" (Phase 6 rows 50–51, 54); a congregation point for one denomination's Watchers (Phase 6 row 44). No share for any; no form, rite or practice (`DR-140` item 2). **Belief here reaches a robot by community, beside a keeper, never by stock** (Phase 6 row 56). No counterculture is sited here (Phase 6 row 57) | Phase 6 rows 44, 50–58 | canon (placement); held (form) | A |
| 32 | **The robot carer** | Robot care is the mental-health system of a population that is wholly robot (Phase 7 row 16). Every carer is formed away, about 5,000 km off, residentially, with intake only when travel is possible (Phase 4 rows 109, 144). A vacancy that opens in the dark waits for the road (Phase 4 row 151). **The one population whose making is done elsewhere and whose return is unwritten** (Phase 4 Q-10, citing medical L15–16, L140: training cities keep their graduates; not on this list, REQ-1) | Phase 4 rows 109, 144, 151, Q-10; Phase 7 rows 16, 62 | canon (national); open (return) | A |
| 33 | **The edge populations** | Light-month visitors meet a city with no evening, robots only, no breath clouds (Phase 3 rows 106, 108); **outsider is a season, not a person** (Phase 5 row 54); a visitor who stays past the closure is carried and counted, a member by wintering (Phase 5 row 72, provisional); haulers make the light months the loud season (Phase 3 row 79); a traveler without transport waits at the airfield (Phase 5 row 62) | Phase 3 rows 79, 106, 108; Phase 5 rows 54, 62, 72 | Proposed; provisional | A |
| 34 | **The resident outside every sector** | Rests and is fed warm like anyone; **has no slot for a day outside both work and rest** (Phase 4 row 148); free on the books, placeless in the city (Phase 4 row 191 (e)); no rule places her and none excludes her (Phase 7 rows 34, 46). The one door a movement would use, a mechanism only; no movement is invented (Phase 6 row 57) | Phase 4 rows 133, 148; Phase 6 row 57; Phase 7 rows 34, 46 | Proposed | A |
| 35 | **Builds sort by trade, not by origin** (provisional on frame AS-5) | A robot's build is set at a local community's initiative, for a local interest or need, and statistically tracks local economic character: hard labor skews thicker, agility-demanding work slender, no strong lean gives variety (general L424). Here the city's needs pull two ways at once: lifting, re-leveling and hauling (Phase 4 row 106) and fine gloved instrument work (Phase 8 row 56). **(1)** So the city as a whole leans to neither; **(2)** each build tracks the trade its making community wanted; **(3)** so a crowd here sorts loosely by trade in its bodies, and arrivals add bodies built for other places' needs (Phase 2 row 86). **A tendency, never an identity marker:** body type carries essentially no identity weight (ch. 13 L29–31) | general L424; ch. 13 L29–44; Phase 2 row 86; Phase 4 row 106; Phase 8 row 56 | candidate; provisional | A |
| 36 | **The senses lean toward ground-carried vibration and low frequencies** (a tendency; provisional on AS-5 for robots made here) | Robots hear sound and vibration across a wider range than humans, structurally; which way it is wider varies by robot and is weighted by the needs of her home community and setting (general L187, L446–448). **The city's needs:** its characteristic failure is a running thing stopping in the cold (spine row 7; seizure, cold file via Phase 3 row 65); its ground moves about 10 cm a year and buildings are re-leveled without end (Step 3 row 48); outdoors there is no weather sound, so every sound has a maker and a fault announces itself as a new sound (Phase 3 row 74). **So the lean that serves this city is toward hearing a seizing part and a settling foundation through the ground.** **Heard:** a resident who stops at a machine because its note has changed. Written as a lean of the population made here, never a fact of every resident | general L187, L446–448; spine row 7; Phase 3 rows 74, 81; Step 3 row 48 | candidate; provisional (Q-3) | A |
| 37 | **The other two senses** | **Whether cold is felt as discomfort or only registered** varies by robot (general L448). The city's one private limit is the reserve, which nobody else can see (spine row 12; Phase 7 row 43); a sense that makes cold felt would serve a need here. **Held as a weaker candidate** (RF-2): it rests on reading a need from a privacy finding, not from a written cost. **Air sensing:** the outdoor air carries almost nothing (Phase 3 rows 85, 88), so the place gives no need a lean toward smell would serve: **no lean is written**, none sited | general L448; spine row 12; Phase 3 rows 85, 88; Phase 7 row 43 | candidate (weaker); result | A |
| 38 | **Gen/Mark, here** | Gen/Mark is real, independent of city, and never a hierarchy (ch. 14 L16–24); "a robot's fabrication and her home city are, as a rule, the same place" (L35–36). Robots have no senescence and die only in incidents (general L103–107), so **here the Gens accumulate side by side and are never thinned by age** (Phase 2 row 74): a robot built early and one built late are not carrying the same culture (general L215). **Yet Gen/Mark carries markedly less felt weight than the city** (ch. 13 L46–52; ch. 14 L3–6), and differences of Mark are of kind, never rank (ch. 14 L49–60). Which Mark the outpost's chambers were built to is unconfirmed (general L412); whether the city's own chamber came from that outpost is not written (Phase 2 row 66). **Expression, spoken (form only):** Gen noted as a biographical fact, never as standing | ch. 13 L46–52; ch. 14; general L103–107, L215, L412, L416 | canon; Proposed | A |
| 39 | **How every population is formed: beside a keeper** | "Mentor and mentee bonds are a genuine, culturally real robot institution" (ch. 11 L11); maker and made holds no weight (ch. 11 L18–27); clan forms on shared experience and geography, the genetics axis absent (L29–44). No school is sited and none is needed: the human-keyed schooling term is zero (Phase 7 row 60). **Done:** the crossing and the glove learned before the instrument (Phase 7 row 72) | ch. 11; Phase 7 rows 60, 72 | canon (institution); candidate (form) | A |
| 40 | **The robot made here** (provisional) | Comes online indoors, in warmth, after a real waiting period, inside the city's clock (Phase 3 row 113; Phase 4 row 132). Her body is shaped toward the need she was made for, her mind left partly free by law (general L422; Phase 7 row 61). Her vernacular is the city's (general L426); **she is of the city** (Phase 2 row 79). She may not take to the need, and the city has no written place for her then (Phase 4 row 114) | general L420–434; Phase 2 row 79; Phase 3 row 113; Phase 4 rows 114, 132; Phase 7 row 61 | provisional | A |
| 41 | **The drawn arrival** | Brings what she learned elsewhere; must learn the clock, the one custom taught rather than learned from the cold (Phase 7 row 66); keeps the wrong hour in her first weeks, unpunished (Phase 2 row 68); meets her first dark on what was laid in (Phase 4 row 115). Never "of heritage": she was drawn by the function (Step 1 RF-2; contract RF-10) | Phase 2 row 68; Phase 4 row 115; Phase 7 row 66; contract L510 | Proposed | A |
| 42 | **The early humans** | In the country's very early period humans of two collaborating stocks joined the robots in establishing the communications node; many died, mostly of altitude sickness, also of a lack of supplies and other causes; they were buried at what became Kunlun (`DR-147` item 2). The node period came before the city's founding; they are not founders (`DR-148` item 3). **The city holds a post-mortem apparatus for them, by the robots' own standard of a proper, dignified, respectful burial** (`DR-148` item 2); its form and any monument wait until the DCI is fully complete (`DR-149`). No number, date or name | rulings L2099–2100, L2110–2111, L2119–2120 | canon; form reserved | A |
| 43 | **The founding generation, if resident** | A founder could still be resident at the height, an Act 1 robot beside robots made in Act 2 (frame RF-4; Phase 2 row 84). **Reserved:** no culture is written for her (RF-5) | frame RF-4; Phase 2 row 84 | reserved | A |

---

## 4 · C — Inter-population relations: the local inflection

| # | Relation | Finding | Grounds | Standing | Src |
|--:|---|---|---|---|---|
| 44 | **Is there a category that matters more than kind? Yes: who was carried through the dark.** | Kind cannot divide a one-kind city, and origin does not (row 2). **(1)** Clan, for robots, forms on "living through the same struggles" (ch. 11 L31–33). **(2)** Here the struggle every resident lives together is the closed dark on the store (Phase 4 row 143), and the visitor becomes a member when the road shuts behind her (Phase 5 row 72). **(3)** So the felt line between "of the city" and "not yet" runs at the closure: a robot who has wintered here is inside it, a light-month visitor is not, and a robot made here in the dark is inside it from her first hour. **Not a rank:** no line ranks residents by darks wintered, and Gen, the city's one counted age, is never a hierarchy (ch. 14 L20–24). **Candidate,** provisional on the closure's length (Phase 5 REQ-3) and on the visitor-to-member mechanism (Phase 5 Q-9) (RF-1; Q-2). **Done:** the last road arrivals before the closure become, without ceremony, the people who are inside | ch. 11 L29–36; ch. 14 L20–24; Phase 4 row 143; Phase 5 rows 54, 72 | candidate | A |
| 45 | **Trade and clock beneath it** | Trade divides the day; clock divides the night. **The out-of-step trades** (relay fault-menders, dark-core observers) pay most for warmth and read it as their job (Phase 4 row 145; Phase 7 row 75); **a group by schedule, not a dissent** (Phase 7 row 79). Origin divides nothing (Phase 2 rows 54, 61) | Phase 2 rows 54, 61; Phase 4 row 145; Phase 7 rows 75, 79 | Proposed; conditional | A |
| 46 | **Upkeep workers and keepers** | **Rest is common, work is separated by a temperature line:** the keepers work in the city's coldest rooms and rest in its warmest; the upkeep workers work outdoors in short bouts and rest in the same warm rooms (Phase 3 rows 115, 120–122; Phase 4 row 105). They meet where everyone rests. **Entered:** the warm room, where a keeper's coat comes off | Phase 3 rows 115–122; Phase 4 rows 89, 105 | Proposed | A |
| 47 | **The fetchers and the fetched** | A robot run too low in deep cold cannot recover alone (Phase 4 row 107), and the overdue are fetched, not waited for (Phase 6 row 36). **The fetcher and the fetched are the same population at different hours:** any resident may be either. This is consistent with the reciprocity the Laws' constitutional spirit carries, "mutual vulnerability and reciprocity between all persons" (Laws L43–46), and with Law 2's wording (L4). **The Laws do not cause it:** they are a civic safeguard on how robots build robots, not programming in any robot's mind (L18–29), and the fetch is a convention learned in lived experience (ch. 12 L19–30). At the hour of rest the fetchers are fewest (Phase 4 row 146, inference) | Laws L4, L18–29, L43–46; ch. 12; Phase 4 rows 107, 146; Phase 6 row 36 | canon (need); Proposed | A |
| 48 | **The made-here and the arrived** | They accumulate side by side, with no generational succession (Phase 2 row 74). Ch. 13 makes both the city's own once its life is theirs (L24–36). The difference is **heard and seen as a tendency** (vernacular, build), never declared (Phase 2 row 86; Phase 8 row 73), and it is softened by row 44: the arrival who has wintered is inside the same line | ch. 13; Phase 2 rows 74, 86; Phase 8 row 73 | Proposed; provisional | A |
| 49 | **The placed and the placeless** | The pull writes the specialist and has no written "not drawn" side (Step 1 RF-6); the resident made for a need she does not take to exists because a portion of every new robot's personality is randomized by law, the engineering form of Law 1 (general L422; Laws L31–37). **So the city's free-will safeguard makes possible, never guarantees, a resident it has no slot for** (Phase 7 row 53). Neither is excluded; one is placed nowhere | general L422; Laws L31–37; Step 1 RF-6; Phase 7 rows 46, 53 | canon (national); Proposed | A |
| 50 | **The faith minorities and the science-first majority** | Canon: "a science-first city with a genuine devout minority, *not* itself a religious city" (Phase 6 row 50, the checklist's line) and the developer's "It's a city of science first" (Phase 6 row 51). **They coexist; no line writes friction.** Whether the devout minority and the Watchers overlap is not written (Phase 6 Q-18). No share is invented | Phase 6 rows 50–57 | canon; open | A |
| 51 | **Residents and the launch neighbor's staff** | A working partnership met at the shared airfield (Phase 5 rows 23, 59): equipment, reagents and modeling both ways; the one place the city decides with another party present (Phase 7 row 42). A relation only; the other city's people are not characterized | Phase 5 rows 23, 59; Phase 7 row 42 | canon (tie) | A |
| 52 | **Robots and humans: the national baseline has no co-present form here** | Nationally relations are "egalitarian, skewed in favor of robots" (general L377). Here no human may be present: the combination of altitude and cold would kill one, and humans are kept out "the way people keep each other out of a minefield, not the way a closed club keeps people out" (general L379). **The relation is not a sentiment; it is three conditions the place makes**, rows 53–55 | general L377, L379, L408 | canon | A |
| 53 | **(a) With the dead inside** | The city at its height holds the burial ground of a population it can never admit (am. row 193). **The robots owe the early humans a burial by a standard of their own** (`DR-148` item 2), and **no human mourner can ever stand at those graves** (Phase 6 row 74). The early deaths are the experience behind the ban, which stays a safety measure, never a memorial or a punishment (`DR-148` item 3). **Entered:** by robots only; form reserved (`DR-149`) | rulings L2100, L2111, L2120; am. row 193; Phase 6 row 74 | canon (place, standard); reserved (form) | A |
| 54 | **(b) With the living at the edge** | No human crosses the edge; a mixed party parts before the city, and where is not written (Phase 2 row 112; Phase 5 row 67); human space workers cannot rest there (brief §4 item 2). The treaty's open human channel ends at the city's edge by physics, not law (Phase 2 row 104). **For a human, the edge is absolute and physical** (Phase 5 row 53). **Done:** a human companion turned back at the airfield (Phase 5 row 120) | Phase 2 rows 104, 112; Phase 5 rows 53, 67, 120 | canon; candidate (where) | A |
| 55 | **(c) With the distant** | Humans reach the city only as accounts and data; to humans the city is a relay's far end and a record, never a street (Phase 5 rows 10, 99). **Every word between the city and a human crosses the edge as signal** (Phase 8 row 77). **Hooked:** a resident who has talked with humans only through the relay | Phase 5 rows 10, 99; Phase 8 row 77 | Proposed | A |
| 56 | **A resident bonded to a human, if any** | The nation was founded by sorting people according to whom they loved (general L86–90); the mixed ossuary has no co-present human half here (frame RF-12; Phase 6 row 76). Whether any resident has a human partner is not written; if one does, the bond is lived outside the city or not at all (Step 1 RF-3). **Reserved; not written toward** | general L80–93; frame RF-11, RF-12, SP-2; Phase 6 row 76 | reserved | A |

---

## 5 · D — Dual tags

*Inheritance: **I** directly inherited · **Ad** adapted · **E** genuinely emergent. Depth: **S** surface · **D** deep. A finding is flagged weaker only for a stated reason.*

| Row | Inheritance | Depth | Note |
|--:|---|---|---|
| 1 (the lens) | E | D | — |
| 2 (not origin) | Ad (national Act 2 and ch. 13, read on this city's rows) | D | — |
| 3 (not function alone) | Ad (`00b` arithmetic on §22) | D | — |
| 4 (what divides) | E | D | — |
| 5–26 (the census of populations) | Ad (the earlier phases' populations, gathered) | S | a register, not a finding |
| 27 (every resident) | Ad | D | — |
| 28 (upkeep worker) | Ad | S | — |
| 29 (keeper) | Ad | D | — |
| 30 (relay keeper) | E | D | **weaker:** conditional on the relay's form (Step 3 Q-5, carried) |
| 31 (faith populations) | I | S | content held by ruling |
| 32 (carer) | Ad | D | **weaker:** its return rests on medical lines not on this list |
| 33 (edge populations) | Ad | D | — |
| 34 (outside every sector) | Ad | D | — |
| 35 (builds by trade) | E | D | **weaker:** provisional on frame AS-5 |
| 36 (vibration lean) | E | D | provisional on AS-5 for the made-here |
| 37 (other senses) | E | S | **weaker:** reads a need from a privacy finding (RF-2) |
| 38 (Gen/Mark) | Ad | D | — |
| 39 (formation) | I | D | — |
| 40 (made here) | Ad | D | provisional on AS-5 |
| 41 (drawn arrival) | Ad | S | — |
| 42 (early humans) | I | D | — |
| 43 (founding generation) | I | S | reserved |
| 44 (wintered line) | E | D | **weaker:** provisional on the closure's length and on Phase 5 Q-9 |
| 45 (trade and clock) | Ad | D | — |
| 46 (upkeep and keepers) | Ad | S | — |
| 47 (fetch) | E | D | — |
| 48 (made and arrived) | Ad | D | — |
| 49 (placed and placeless) | E | D | — |
| 50 (faith and majority) | I | S | — |
| 51 (launch neighbor) | I | S | — |
| 52–55 (robots and humans) | E | D | — |
| 56 (human partner) | I | S | reserved |

**The diagnostic:** the findings do not cluster in inherited or surface; the emergent, deep ones (rows 1, 4, 30, 35–36, 44, 47, 49, 52–55) are welcome, not a ratio to balance (spine L1078–1088).

---

## 6 · E — Swap test, peer-free form

*Would satisfying this replace something specific to this place with something that could be true anywhere?*

| Row | Result |
|--:|---|
| 1 | **Localized.** A shared constraint of warmth could be true of any cold place; what makes it this place's own is the conjunction: every rest warm all year (every monthly mean below −34 °C), an hour that is an agreement for ~264 days, and a road that shuts the population in for the deep dark |
| 3 | **Localized:** it rests on this city's own §22 counts, never a general claim about observatory towns |
| 30 | **Localized, conditional:** a relay keeper out of step with a robot city's warm charging hour, booked nowhere, is this place's; generic only if the relay is written as staffed around the clock, which is not written |
| 35 | **Localized:** builds pulled two ways by lifting on moving firn and gloved precision at instruments are this city's two needs, not a generic "mixed builds" |
| 36 | **Localized:** the need is the seizing part and the settling foundation in a place with no weather sound; a generic "robots here hear well" would fail the test and is not written |
| 44 | **Localized:** it needs a robot population that does not age out, a road that shuts for the deep dark, and a membership at the closure; replaced by "long-time residents and newcomers" it would become true anywhere, so the wording keeps the closure |
| 47 | **Localized:** the fetch follows from a cold where a robot run low cannot recover alone and the reserve is private; a generic "residents help each other" is refused |
| 49 | **Localized:** it rests on this city's pull with no "not drawn" side and on §22's four sectors |
| 52–55 | **Localized:** the dead inside a gate no living human may pass, owed a burial by the robots' own standard, is this place's; a generic "robots and humans get along" would replace it, and is refused |

---

## 7 · The differentiation axis

**57 · This place's populations are organized around: WINTERED TOGETHER, SORTED BY CLOCK.** *(PROVISIONAL; Q-1.)* One kind of resident, no
majority stock, and a function most residents do not share: what makes "the people of this city" is being carried warm through the same
closed dark, and what sorts them, inside that, is whose clock they keep and whose trade they work, never their origin or their body. Its
humans are the dead it holds and the living it stops at the edge. *Written to Kunlun's own column of the differentiation instrument,
write-only; no other row read.*

**58 · Peer-free test, *could this be true anywhere?*** In parts, yes: many remote places have newcomers and old hands, night shifts and
day shifts, and a safety ban. **What could not be true just anywhere is the conjunction this place's own lines give:** a robot-only city
whose every rest must be taken warm because no month is mild (spine §1.1); an hour that is an agreement for ~264 days (spine row 10); a road
that shuts through the deep polar night, so a visitor becomes a member when it shuts behind her (Phase 5 rows 16, 72); robots who do not
age out, so cohorts accumulate (general L103–107; Phase 2 row 74); 24 origin rows with no majority (Phase 2 row 49); and the buried dead of
the humans who helped begin it, owed a burial by the robots' own standard, behind a gate no living human may pass (`DR-147`, `DR-148`).
**Delete every other place's name from each sentence and the claim stands.**

---

## 8 · Checked backward against Phases 1 to 8; the disciplines; expressions

| # | Earlier finding | Result | Src |
|--:|---|---|---|
| 59 | Spine rows 8, 10, 12, 19, 64; CF-3 | **Consistent:** the warm charge and the clock frame every population; the unplaced resident stays placeless; the axis sentence is not reopened | A |
| 60 | Spine row 33 (no origin row a majority); spine RF-14 and Step 1 RF-2 ("heritage" for rows, never residents) | **Consistent:** no population is "of heritage"; drawn by the function (row 41) | A |
| 61 | Phase 2 rows 45–91 and HF row 119 | **Consistent;** taken up (S-5). Composition by clock (Phase 2 row 61) becomes the clock line of the lens | A |
| 62 | Phase 3 rows 81, 108, 113, 120; RF-1 | **Consistent:** the lean written as a tendency (row 36) | A |
| 63 | Phase 4 rows 128–137, 145–158; Gate 3 detector (row 208) | **Consistent:** no meal, no living human, rest warm, the free share 43.6% of heads; nothing here writes the made night as settled to one night | A |
| 64 | Phase 5 rows 53–78, 134 | **Consistent:** "outsider is a season" is generalized into the lens's season line (row 44), still provisional | A |
| 65 | Phase 6 rows 44–59, 70–80, 139 | **Consistent:** the two minorities separate, no share; the dead a place, never a population | A |
| 66 | Phase 7 rows 16, 43–53, 60–69, 75–82, 135 | **Consistent:** no counterculture, no sanction; the cost of not learning is placelessness or rescue, never expulsion | A |
| 67 | Phase 8 rows 32, 42, 56, 59, 63, 73, 77, 129 | **Consistent:** builds and senses written here as Phase 8 handed them, as tendencies | A |
| 68 | **General-population discipline (`00b`).** The vivid sub-populations are the keepers, the watchers, the relay keepers, the devotees and the two faith minorities. **The general population is every resident**, and its ordinary member is drawn from upkeep and the warm room (rows 27–28). Arithmetic: astronomy about 62,213 (41.9%); ice-core science about 15,553 (10.5%); baseline 44,809 (30.2%); faith sector 15,553 (10.5%); held sector 10,369 (7.0%); together 148,497 within rounding. Each source scoped: §22 counts workers, not believers or hours; the spec's arrival line describes specialists (spec L179); the census describes stock, not arrival | **Applied** | A |
| 69 | **Shadow proportion (`00d`), candidates,** each a byproduct, unintended, unnoticed in-world, discoverable, with no villain. **(a) The wintered line** (row 44): the newcomer of the last light season is outside it through no act, and a robot made in the dark is inside it at once; nobody chose that; ask who was here last dark. **(b) Bodies read as jobs** (row 35): where builds sort by trade, a body may be read as a trade, though canon gives body type no identity weight; a robot made for lifting who wants the fine work carries the need in her body; ask what she was made for. **(c) Carers formed away** (row 32): the city's care for its whole population is formed elsewhere and may not come back; ask who trained the carer and where she went. **(d) The dead tended by a standard none of their kind can confirm** (carried from Phase 6 row 113 (a)). **(e) Free on the books, placeless in the city** (row 34). **Proportion:** the surface is true: a working robot city that carries everyone warm through the dark, fetches its own, forms its people beside a keeper and keeps its dead. No shadow is its operating system | **Applied** | A |
| 70 | **Every finding pushed to an expression.** **Seen:** robots only; bodies that lean by trade; a keeper in her coat indoors; no human face. **Heard:** a made-here robot's speech and an arrival's, told apart as a tendency; a resident stopping at a machine whose note changed. **Entered:** the warm room, where trades meet at rest; the burial ground, by robots only. **Done:** the overdue fetched; the last arrivals before the closure becoming residents without ceremony; a newcomer led to the charging place at the clock's hour. **Spoken (form only, no slang):** Gen noted as a fact, never as standing. **Hooked:** a resident who has spoken with humans only through the relay; a resident made for a need she does not take to; a carer who did not come back. **The violation is the gameplay:** a player who stays past the closure becomes one of the city's own; a human companion cannot follow the player in | A |

**T4 - SHED:** the sky's bands, aurora, lunar month and orbital geometry; the supply's form, fuel and quantity; the climate table beyond the all-year cold; §22's decimals beyond each population's size; the relay's physical form; the archive's custody and the seed archive's reason; the observatory's record; the sensory fields other than the senses' lean; the road's geometry beyond its closure; the outpost's power; the faiths' content and the national holiday lists; dishes, drink, music, dress styles, games and slang (`DR-140`); the per-nation rows and within-tier figures; the early humans' numbers, dates and names; government, law and the holders of decision points; the symbol.

---

## T3 position coverage

*The coverage ledger's definitions are not on this list (REQ-2); the nine positions are the brief's. A blank is a true gap; nothing is
written toward one.*

| # | Position | The row of this phase that covers it |
|--:|---|---|
| 71 | The Child | **Row 40:** the robot made here, of the city, her body shaped toward a need and her mind left partly free (PROVISIONAL, frame AS-5) |
| 72 | The Lover, as a position | **Blank** (row 56 is a reserved absence; an absence covers nothing) |
| 73 | The Parent | **Blank** (maker and made holds no weight, ch. 11 L18–27; the community that begins a build is not a parent) |
| 74 | The Ruler | **Blank** (no government form; `DR-137` item 11, as the brief gives it) |
| 75 | The Elder | **Blank** (the founding generation is reserved, row 43; the wintered line is not a rank, row 44) |
| 76 | The Mentor | **Row 39:** the keeper beside whom every population is formed (ch. 11 L9–16, canon; the form a candidate) |
| 77 | The Passer-Through | **Rows 17–18, 33:** the light-month visitor, outside the wintered line, and the robot held by the closure, inside it against her plan |
| 78 | The Neighbor | **Row 51:** the launch neighbor's staff at the shared airfield, a relation only |
| 79 | The Lover faculty | **Blank** (the unrequired watcher, row 29, is held, not counted, as Phases 4, 6, 7 and 8 held it) |

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 80 | **Phase 10** | Populations and places to name, no names written: the warm rooms where trades meet at rest; the shared airfield where the launch neighbor's staff are met; the burial ground (form reserved, `DR-149`); the chamber room (provisional). The Zodiac Lens's person-shaped results come back to this phase as a Step 5 amendment, per the close-pass docket (spine L264). No invented person names | rows 15, 46, 51, 53 |
| 81 | **Step 5** | Check this phase against the city's own culture material, last and as a check only: does it divide residents by origin or by stock; give the city a living human population; give the devout minority or the Watchers a share; or use "heritage" for people? Then the Zodiac Lens amendment to this phase | rows 2, 21, 24, 60 |
| 82 | **Step 7** | **Gate 3:** no later phase writes a living human resident, a population named after a stock, a believer share, a rank by Gen or by darks wintered, or a sense or build as an identity marker. **Gate 9's second run:** the wintered line (whom it decides against: the light-month visitor, the newcomer), the fetch (the robot out at the hour of rest), the placeless resident | rows 34–38, 44, 47 |
| 83 | **Step 3** | *(none new; carried)* the relay's form (Step 3 Q-5) before row 30 is read as more than conditional | row 30 |

**Held beyond the pass** (not a Phase or Step target; listed so nothing is lost): **after the DCI is fully complete** (`DR-149`): the early humans' post-mortem apparatus and any monument; how these robots handle death. **The faith stage:** the two minorities' and the faith sector's content; devotees on the faith tie. **The cultural synthesis:** languages beyond the national one, accents and code-switching. **After the run:** SV-18 and SV-19 (the physiology sheet's ancestry and long-life pointer); DD-1 and DD-2 (the datasheet).

---

## Questions for the developer (Q)

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-1 — The lens and the axis.** Is this city's population best read through a shared constraint (warmth through the closed dark), with trade and clock as its dividing lines, and named "Wintered together, sorted by clock"? **Recommended (PROVISIONAL):** yes; origin and kind do not divide it, and function divides the day, not the people.
- **Q-2 — The wintered line.** Should "carried through the dark" be written as the felt line between the city's own and not yet (row 44)? **Recommended (PROVISIONAL):** hold it as a candidate until the closure's length (Phase 5 REQ-3) and the visitor-to-member mechanism (Phase 5 Q-9) are ruled; never as a rank.
- **Q-3 — The senses' lean.** Adopt a lean toward ground-carried vibration and low frequencies as a tendency of robots made here (row 36)? **Recommended (PROVISIONAL):** yes, as a tendency from the city's own needs, never an identity marker; hold the cold-as-felt lean (row 37) as a weaker candidate; no smell lean.
- **Q-4 — Builds by trade.** Adopt that builds here sort loosely by the trade their making community wanted, with no city-wide lean (row 35)? **Recommended (PROVISIONAL):** yes, as a tendency, provisional on a chamber in the city.
- **Q-5 — The chamber, again** (frame Q-9; Phase 4 Q-3 carried). Several populations here rest on it (rows 15, 35–36, 40). **Recommended (PROVISIONAL):** confirm a chamber is installed; until then every made-here row stays provisional and no share is written.
- **Q-6 — The two faith minorities** (Phase 6 Q-18 carried). **Recommended (PROVISIONAL):** write them as separate populations, no share, until ruled.
- **Q-7 — The carers' return** (Phase 4 Q-10 carried). **Recommended (PROVISIONAL):** leave open; put the medical file's L15–16 and L140 on the next list that writes the carers (REQ-1).
- **Q-8 — Gen/Mark at the outpost.** Is the Mark of the outpost's chambers, and whether the city's own chamber came from the outpost, to be settled? **Recommended (PROVISIONAL):** leave open; a relation only; Gen is never a rank either way.

### Reserved findings (RF)

- **RF-1 — The wintered line** (row 44). *Found:* ch. 11's clan by shared struggle meets Phase 5's membership at the closure. *Would decide:* the felt in-group. **Not adopted;** Q-2.
- **RF-2 — Cold felt rather than registered** (row 37). *Found:* the private reserve as a need. *Would decide:* a second sensory lean. **Not adopted;** weaker by its ground.
- **RF-3 — The relay keepers as the city's human-facing population at a distance** (row 30). *Found:* every word with a human crosses the edge as signal. *Would decide:* whether the relay carries human interlocutors. **Not adopted;** the relay's form is unwritten.
- **RF-4 — Bodies read as jobs** (rows 35, 69 (b)). A shadow candidate. **Not adopted.**
- **RF-5 — The founding generation as Act 1 persons in an Act 2 city** (row 43). **Not adopted;** histories wait (`DR-16`).
- **RF-6 — The robot made in the dark,** inside the wintered line from her first hour (row 44). **Not adopted;** provisional on AS-5 and RF-1.
- **RF-7 — Gen cohorts accumulate, never thinned by age** (row 38). *Would decide:* how many Gens live side by side at the height. **Not adopted;** no Mark count is written.
- **Carried forward unchanged:** contract RF-1 to RF-24; frame RF-1 to RF-26; Step 1 RF-1 to RF-9; spine RF-1 to RF-18; and the reserved findings of the Step 2 amendment, Step 3 and Phases 2 to 8.

### Requests (REQ)

- **REQ-1 — The medical file's L15–16 and L140** (Phase 5 REQ-9), asked for this phase's list and not on it. *Holds back:* row 32's return of carers. *Did instead:* wrote the trade, not the return. *Sensitivity:* moderate.
- **REQ-2 — The coverage ledger's definitions** (as Phases 4 to 8 asked). *Holds back:* the T3 rows' fit. *Did instead:* used the brief's nine positions. *Sensitivity:* low.
- **REQ-3 — The closure's length** (Phase 5 REQ-3, carried). *Holds back:* rows 33, 44. *Sensitivity:* moderate.
- **REQ-4 — `DR-137` (rulings L2003) on the list of the step that checks the physiology sheet's ancestry and long-life lines** (SV-18, SV-19). *Holds back:* nothing here; the ancestry rule is used at brief §4 item 7's standing. *Sensitivity:* low.
- **Carried open:** every earlier request of this pass not answered here.

---

**Note on the PROOF blocks below:** the block for entry 16 comes first, because its L1 line carries another location's name and must be followed by an EXEMPT line; the other blocks follow in list order. The blocks for entries 3 and 9 also carry EXEMPT lines (a demonym inside a positional line: a repository path in entry 3's last line, the Laws' title and middle line in entry 9); neither is the last block, so nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2029,2034,2095-2121
LINES: 29
L1: ## `DR-140` · ✅ **RELUNG PANEN'S WALK-THROUGH (`DEC-598` TO `DEC-623`): THE ELEMENT IS WATER (EARTH + WATER); FAITH, HOLIDAYS, FOOD, MUSIC AND EVERYDAY LIFE WAIT FOR THE CULTURAL SYNTHESIS IN EVERY CITY; THERE IS NO NATIONAL MUSIC FORM, MUSIC IS REGIONAL AND DERIVED AFTER THE DCI; THE LIT GROWING ROOMS ARE GLAZED; THE OUTDOOR BELT IS RE-SIZED AT THIS OASIS; A TEPENIAN-BORN HUMAN MAY BE RECOGNIZED AS HUMAN BUT NOT AS A PERSON** *(2026-11-17)*
LMID: 
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: The standard is the robots' own, not one taken from a human culture.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_9.md
LRANGE: FULL
LINES: 20
L1: # Kunlun — Datasheet · Phase 9 (Populations)
LMID: |---|---|---|
LLAST: relations, dual-tagging, swap test — this phase's actual content, none of which exists yet for Kunlun.
QUOTE: Robots are **100%** of Kunlun's Census I population (148,497 of 148,497)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: FULL
LINES: 183
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: aren't produced sexually. Genuine internal pleasure-receptor network, not purely symbolic. Courtship customs
LLAST: - ⏸️ **Not decided (research):** robot sustenance at cities that do not process siligel (`DEC-616`).
QUOTE: **"Egalitarian, skewed in favor of robots."**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Doll_Representation_Categories_Quick_Reference.md
LRANGE: FULL
LINES: 45
L1: # Doll Representation Categories — Quick Reference
LMID: >    Most prominently (but not limited to) "dog-people," "cat-people," and "rabbit-people." Later developed into
LLAST: ⚠ **Sheet note (not source text), 2026-11-18:** the source's path at L12, "`DerivationMechanisms/Characters/Robot-specific/from TepenianUniverseTimeline/Robot_Universals/`", does not exist; the folder is `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/` (ls check). An error in the Timeline source, flagged here, not corrected there. *(Later on 2026-11-18: corrected in the source under `DR-142` item 13, and this sheet's L18 re-copied from it.)* `Robot_Universals_Summary.md` is at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Robot_Universals_Summary.md`.
QUOTE: > 1. **Robots** — the only category currently in active use across the Dolliverse.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2752
LINES: 91
L1: # Step 4 — Write the phases
LMID: > | | |
LLAST: > to go check whether it was correctly refused or simply missed. **A pass may not proceed to Step 5 with a
QUOTE: - **Push every finding to a physical or behavioral expression.** The violation is usually the gameplay.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 82-272,1026-1098
LINES: 264
L1: # 0. Why eleven, and why these
LMID: | **3** Surface & Texture | climate data · specs · physical infrastructure attributes · concept art |
LLAST: 
QUOTE: **Asks:** *What is life here like for each distinct kind of person present, and how do those kinds relate?*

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
LLAST: secretly awful*, the proportion is wrong — regardless of how well-sourced each individual finding is.
QUOTE: The Shadow is a **byproduct**, never the operating principle.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Laws_of_Robotics.md
LRANGE: FULL
LINES: 54
L1: # The Fundamental Laws of Robotics in the Tepenian Universe (so far):
LMID: consent. A Tepenian robot's own personality remains genuinely emergent, developed through lived experience —
LLAST: - What further laws (the list is explicitly not yet complete) — not yet developed.
QUOTE: 2. A robot will understand that anything she is capable of doing to others, it is also realistically possible for others to do to her.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/README.md
LRANGE: FULL
LINES: 89
L1: # Robot Universals
LMID: ### [Part I — Ground-Level Fundamentals](1_-_Part_I_Ground-Level_Fundamentals/README.md)
LLAST: 27. [Cross-Media Application](4_-_Part_IV_Applying_the_Universals/27_Cross-Media_Application/README.md)
QUOTE: 13. [City/Locality as the Seat of Identity](3_-_Part_III_Robot_Cultural_Universals/13_City-Locality_as_the_Seat_of_Identity/README.md)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/3_-_Part_III_Robot_Cultural_Universals/11_Kinship_Clan_and_the_Mentor-Mentee_Institution/README.md
LRANGE: FULL
LINES: 48
L1: # Chapter 11: Kinship, Clan, and the Mentor/Mentee Institution
LMID: (Chapter 3) is not authoring the resulting robot's own mind, only contributing a partial seed to it. A new
LLAST: them. What is different is the shape of the foundation, not the strength of what gets built on top of it.
QUOTE: Mentor and mentee bonds are a genuine, culturally real robot institution.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/3_-_Part_III_Robot_Cultural_Universals/12_Cooperation_Morality_and_Emergent_Social_Convention/README.md
LRANGE: FULL
LINES: 43
L1: # Chapter 12: Cooperation, Morality, and Emergent Social Convention
LMID: same way human culture itself is accumulated and transmitted rather than genetically hard-coded. This is
LLAST: robot's character has to be earned the same way a person's does, not issued at the factory.
QUOTE: robot's character has to be earned the same way a person's does, not issued at the factory.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/3_-_Part_III_Robot_Cultural_Universals/13_City-Locality_as_the_Seat_of_Identity/README.md
LRANGE: FULL
LINES: 52
L1: # Chapter 13: City/Locality as the Seat of Identity
LMID: 
LLAST: alongside.
QUOTE: The same logic applies directly to robots.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/3_-_Part_III_Robot_Cultural_Universals/14_Generational_Identity_-_Gen-Mark_as_Real_but_Non-Hierarchical/README.md
LRANGE: FULL
LINES: 67
L1: # Chapter 14: Generational Identity — Gen/Mark as Real but Non-Hierarchical
LMID: installed in cities across the Federation, where each city's own local chamber goes on to fabricate robots
LLAST: implying anything about the earlier generation's own worth.
QUOTE: It does not mark rank.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Doll_Representation_Categories.md
LRANGE: FULL
LINES: 37
L1: # Doll Representation Categories
LMID: 
LLAST:   not yet developed.
QUOTE: Categories 2-4 are confirmed canon but have no characters assigned to them yet.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-21,172-451,497-576
LINES: 381
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L116–L116 | EXCLUDED | — | A pointer to a multi-city comparison file (one-location law). Not on the list, not opened. |
LLAST: - **Q-23 — Blank lines inside excluded sections: INERT line by line, or folded into the EXCLUDED span?** **Recommended answer (PROVISIONAL):** INERT line by line, as §5 writes them. The brief keeps INERT for blank lines, rules and separators, and the line-level form is the one in which the L222–226 slip was visible. *Readers: B (R3); A and C folded some blanks.*
QUOTE: The admissible form is that arrivals were drawn by the site's function (a pull, L179), never that they carry a national professional lineage.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-20,84-363,380-556,582-687
LINES: 583
L1: # Kunlun — ULM Step 0: the frame
LMID: | G0-43 | `06` L55–56 | Add your worked examples to the manifest in the same commit | The `06` manifest | **No section for this subject exists;** the obligation applies at Step 10 only if this pass writes a worked example into a rule file. | B 122 |
LLAST:   characterizes no place, and carries nothing about another location into the pass. *(Round 3 (c) from A.)*
QUOTE: So a robot-only city's founding generation can still be resident at its height.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-20,62-202,240-406
LINES: 328
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: ### Reserved findings (RF): found, not adopted here
LLAST:   (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18 (row 61), and on frame Q-4 (not run), Q-5 (row 58) and Q-6 (row 81).
QUOTE: a membership with no author has no appeal process either.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,95-660
LINES: 589
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID: 
LLAST: 
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-21,262-414,435-479
LINES: 219
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 176 | Workforce | 148,497 | 148,497 | Census I, raw (`DR-4`), the whole population counted as workforce; §22's three tiers sum to it by hand | A · B · C343 |
LLAST: 
QUOTE: the early humans are buried at what became Kunlun, so the city at its height holds the burial ground of a population it can never admit, and holds a post-mortem apparatus for them.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-21,66-326,440-471
LINES: 314
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 94 | Huts that close for winter | Kunlun cannot close (am. 34) | B3 F38 | A40 · B185 · C256 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: Formation happens at the work, beside someone.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-20,142-333,359,376
LINES: 214
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 84 | **When as much as where (robots)** | Robots live for centuries, and a robot built early in the divergence and one built late are not carrying the same culture (runbook L2234–2238; physiology L215). So a founding-generation robot (Act 1, origin fresh) may still be resident at the height beside robots made in Act 2: **the transplanted layer may be present as persons, not only as ancestry.** National as a property; here it reaches the whole population. Reserved (frame RF-4; RF-6) | runbook L2234–2238; physiology L215 | A-25, C-234 |
LLAST: | RF-9 | **Builds and senses as the visible native line,** a tendency from the city's needs (row 86); which way they lean is the city's own later finding (frame RF-14), for Phase 9 | The look of a made-here robot | B-RF103, C-RF211 |
QUOTE: So a robot made here has, at city scale, no predominant population to take a learned origin from: **she is of the city** (all three readers agree on this in Round 3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-26,96,149-397,415,437
LINES: 278
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: | 108 | **Whom she sees:** robots only, dressed for the cold, moving rather than standing. A robot has no respiration, so **a street of residents in −60 °C air raises no breath clouds** (physiology L9). The only visible vapor a robot makes would be by choice, from national vapor products whose local use waits (physiology L325) (Q-10; RF-6). No human body anywhere (Phase 2 row 112). **Seen:** a cold street that does not steam | physiology L9, L40–45, L325, L379; cold L87–97 | canon | A, B175, C311 |
LLAST: | RF-1 | **The senses' lean.** Robots hear sound and vibration across a wider range than humans (physiology L187). The ground moves and is re-leveled (Step 3 row 48), and the city's characteristic failure is a running thing stopping in the cold. A lean toward ground-carried vibration and low frequencies would serve those needs, and whether air sensing amounts to smell here is open. Not adopted: the lean is the city's own later finding, as a tendency (Q-9) | Phase 9's sensory tendency | A RF-1, B RF-101, C RF-203 |
QUOTE: **Warmth marks rest, and cold marks duty.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-26,105,179-414,425,432
LINES: 265
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: 
LLAST: | Q-10 | **(R3 c)** Are Kunlun's ~1,856 maintenance workers its own residents trained away, and do its robot-care trainees come home? Canon says every city staffs its own clinicians and the training cities export their graduates permanently (medical L15–16, L140); no line says a Kunlun trainee returns | Leave open; Phases 5 and 9. Nothing here writes them as residents trained away | C Q-203 · B r3 |
QUOTE: Every resident has the one national body and the same need to charge warm; the days below differ by trade and by how she came.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md
LRANGE: 1-14,126-381,453
LINES: 271
L1: # Kunlun — ULM Step 4, Phase 5: relation and geometry
LMID: | 59 | **Partners from the launch neighbor** (equipment, reagents, modeling; outpost staff) | Hwy 37 from the southwest, through the airfield | **Most likely the outpost, not the city:** the joint work was done at the airfield (L203), where both cities' staff met. Whether partners come on into the city is not written | canon (tie, outpost); open | A 27, B 128, C 314 |
LLAST: | REQ-9 | **The medical file's L15–16 and L140** (training cities keep their graduates; every city staffs its own clinicians) on Phase 9's list | row 68; Phase 4 Q-10 | moderate | C REQ-203 |
QUOTE: **Outsider is a season, not a person**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
LRANGE: 1-22,90,97,157-403,528
LINES: 272
L1: # Kunlun — ULM Step 4, Phase 6: meaning
LMID: | 77 | **(d) A robot run down outdoors at the hour of rest** | Nothing marks her absence until morning (Phase 4 row 146): an inference, held. **(e) A robot who dies here: reserved** (`DR-149`) | Phase 4 row 146; `DR-149` | A31 (d), B136 (c) |
LLAST: | 47 | Spine L494's row targets Phase 10 and names "Phases 1–9" | sweep row 3 | B (`sed` check) | A |
QUOTE: ***Kunlun holds the dead of a population it can never admit, owes them a proper burial by its own standard, and what that burial is has not been decided; what it does for its own dead is not yet written, by ruling.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 1-22,100,155,220-455
LINES: 260
L1: # Kunlun — ULM Step 4, Phase 7: order
LMID: | 69 | **Its forms here:** a robot made for a need she does not take to (Phase 4 row 114, provisional); a newcomer keeping the wrong hour (Phase 4 row 115); a trainee who does not come back (Phase 4 row 155). None is excluded; none is placed | Phase 4 rows 114–115, 155 | provisional; candidate | B226 |
LLAST: | 140 | After the run | Datasheet corrections (DD-2, DD-3, DD-5, DD-6, DD-13); `16` L2318's stale halves; the README L70–71 lag (SV-3); the roster sheet's L16 era and the `Megacorps` README's L1, L3, L5 (SV-15); the roster sheet's L97 against span lists (SV-24); `08` L1's pointer in the roster index (SV-19) | B288 · C311 |
QUOTE: **The cost of not learning is placelessness or rescue, never expulsion**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md
LRANGE: 1-32,85,89,90,148-425,461
LINES: 314
L1: # Kunlun — ULM Step 4, Phase 8: making
LMID: | 66 | **Outdoors, motion is cheap and stillness is dear.** Working makes the heat that keeps cells and joints in range; stopping is the dangerous act (cold L87–104; sheet L40–43); weather never stops an outdoor activity (spec L103, L114 via Step 1 row 42). **So any outdoor pastime is done moving, in short bouts, or as a short, paid stop;** any that needs standing still is paid from her own reserve. A condition for the synthesis (RF-16); no sport is written | cold L87–104; sheet L40–43; Step 1 row 42 | canon; candidate | A-49; B-180; C-248 |
LLAST: | RF-5 | A hearing lean toward vibration, from the need to hear a seizing part (Phase 3 row 81) | row 32 | Phase 9's finding | B RF-104 |
QUOTE: **The city's need shapes the body it makes, never the mind**
