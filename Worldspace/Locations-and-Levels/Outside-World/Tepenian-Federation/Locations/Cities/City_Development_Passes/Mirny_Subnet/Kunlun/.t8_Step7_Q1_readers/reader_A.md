# T8 Round 1, reader A: Kunlun ULM Step 7 (QA: the gates), sub-unit Q1

Status: PROPOSED; not declared complete. Every recommended answer is PROVISIONAL. Items are numbered from 1 in every series.
The national tower is referred to by its role only. No other location is named except Kunlun's own relations (the Mirny subnet,
Hwy 37, the one neighbor on the highway, unnamed, and the airport outpost).

## 0 · Reading log

- Brief read in full (T8_brief_07_Step7_Q1.md, 153 lines). Output file created first, with Write.
- List file `.t8_required_07_Step7_Q1.txt` read with Read: 16 entries, matching the brief's count and spans. The list governs; no disagreement found.
- `wc -l` run once on all 16 listed files (whole-file counts only, to check each admitted span ends inside its file).
- Entry 1 `Step_7.md` FULL, 39 lines (wc 39). First "# Kunlun — Datasheet · Step 7"; middle (L20) "| 11 | Plausibility |"; last (L39) "Tier C figures, which several gates". Read first, as directed.
- Entry 2 sheet, spans 1-362 and 364-365 (364 lines; two Reads). First (L1) "# QA Gates — Full Text Quick Reference"; middle = item 182 = L182 "> protects** rather than how hard the panel" (corrected from my first log entry, which named L181's text; fixed from `sed -n '182p'`); last L365, blank (sed-checked).
- Entry 3 `00_RUNBOOK.md` 2936-2977 (42 lines). First "# Step 7 — QA"; middle = item 21 = L2956 "> 2. **Verify by spot-check"; last L2977 blank (sed-checked).
- Entry 4 `04` 96-422 (327 lines). First "# Part I — The carried gates"; middle = item 164 = L259 "> faculty that produced the error." (corrected from my first entry, which named L260; fixed from sed); last L422 blank (sed-checked).
- Sheet validation done while reading entry 4: the sheet's cited source (`04` L96–419) lies inside my span, so no extra opening was needed. Sheet L30–L353 compared against `04` L96–L419 (offset 66); sheet L101 against `04` L167; sheet L361–365 against runbook L2941–2944 (entry 3). No other file was opened for validation.
- Entry 5 `Phase_7.md` spans 1-20, 22-46, 48-54 (52 lines; three Reads). First "# Kunlun — Datasheet · Phase 7 (Order)"; middle = item 26 = L27 "| Why ice core is half, not zero |"; last L54 "counterculture derivation, sanction-proportionality".
- Entry 6 extent file, spans 603-604, 627 (3 lines; two Reads). First "| City | Subnet |"; middle = L604 "|---|---|--:|"; last L627 (Kunlun's row).
- Entry 7 rulings, spans 1527-1528, 1602, 1612, 2095-2121 (31 lines; four Reads). First L1527 "| **Developer, verbatim** | **Headcount:**"; middle = item 16 = L2106 "## `DR-148` ·"; last L2121 "| **Files** |". Lines naming other locations read as national canon only.
- Entry 8 `02_Spine.md` spans 1-23, 89, 95-500 (430 lines; Reads 1-23, 89, 95-297, 298-500). First "# Kunlun — ULM Step 2: the spine"; middle = item 215 = L285 "  thing that can be cut"; last L500 blank (sed-checked). Hand checks: 13+31+30+31+26 = 131; 15+30+31+31+26 = 133; 131+133+50+51 = 365; 0.302 × 148,497 = 44,846.1; 148,497 ÷ 15 = 9,899.8; ÷ 21 = 7,071.3.
- Entry 9 contract 1-493 (493 lines; Reads 1-250, 251-493). First "# Kunlun — ULM Step −1: the input contract"; middle L247 "| G4 | Founding condition |"; last L493 "*The datasheet's fact rows". §5's COVERAGE line (L448) walked by hand: L1–L261 contiguous, no gap, no overlap.
- Entry 10 frame 1-578 (578 lines; Reads 1-290, 291-578). First "# Kunlun — ULM Step 0: the frame"; middle L289 "- every **capability and hazard** finding"; last L578 "population field) against contract L46". G0-1's "660 lines" agrees with `wc -l` (660).
- Entry 11 Step 1, 1-236 (one Read). First "# Kunlun — ULM Step 1"; middle L118 "| 40 | The outpost was too remote"; last L236 "Industry source rows behind DS L32–35". Hand checks: 38,883 ÷ 148,497 = 26.18%; 64,805 ÷ 148,497 = 43.64%; 44,809 ÷ 148,497 = 30.17%; 31,106 + 7,777 = 38,883.
- Entry 12 amendment 1-476 (Reads 1-240, 241-476). First "# Kunlun — ULM Step 2 amendment"; middle L238 "| 105 | Light, warmth and radio"; last L476 "| 240 | **After the run** |". Hand checks: 24+24+28+17+2 = 95; 119+103+120+74+2 = 418; 103,688 × 0.375 = 38,883.0, × 0.30 = 31,106.4, × 0.075 = 7,776.6.
- Entry 13 Step 3, 1-471 (Reads 1-235, 236-471). First "# Kunlun — ULM Step 3: Research"; middle L236 "| 120 | Natural cold used as free storage"; last L471 "B7 HF-1 to HF-5. (C)". Hand checks: (1.5 ÷ 5.36)³ = 0.022; (4.2 ÷ 5.36)³ = 0.48; 18 ÷ 0.310 = 58 mm.
- Entry 14 Phase 2, 1-333 (Reads 1-170, 171-333). First "# Kunlun — ULM Step 4, Phase 2"; middle L167 "| 59 | **Guard on rows 50 and 58.**"; last L333 "| 126 | **After the run** |" (my first note wrongly said the display stopped at L332; the display and sed both give L333 as row 126). Hand checks: 39,225 ÷ 148,497 = 26.41%; 22,415 + 100,865 + 25,217 = 148,497; 0.60 × 103,688 = 62,212.8 (41.9%); (15,553 + 10,369) ÷ 148,497 = 17.5%.
- Entry 15 Phase 3, 1-397 (Reads 1-200, 201-397). First "# Kunlun — ULM Step 4, Phase 3"; middle L199 blank (sed-checked); last L397 "| 181 | **After the run** |". Hand check: 18 ÷ 0.310 = 58 mm; 24 ÷ 0.300 = 80 mm.
- Entry 16 sweeps FULL, 986 lines (Reads 1-250, 251-500, 501-750, 751-986). First "# Kunlun — Step 7 mechanical sweeps"; middle = L493 "02.1_G7_Unit_Kunlun_K10.md:49:generator"; last L986 "```". Hand counts: §1 L7–L283 = 277 (TOTAL 277 agrees); §2 L288–L945 = 658 (agrees); §3 L950–L965 = 16 (agrees).
- Positional lines checked with `sed -n 'Np'` on every listed file, inside its span; some sed outputs were truncated by piping them into a second `sed -n`.
- **Process departure, recorded:** in one shell call I piped `sed -n` output into `cut` (which errored, printing nothing) and `head -c 0` (which printed nothing). Both acted on sed's output, not on a file, and nothing from them is used. The brief allows only `wc -l` and `sed -n`; the lines concerned were re-printed with `sed -n` alone. No grep, awk or other command touched any file. No off-list file was opened; no pass file outside my sub-unit was opened.
- Graph hook fired on every Read and was disregarded under `DR-145` item 2 (with `DR-6`).

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_7.md` | FULL, 1–39 | ✅ OPENED first |
| 2 | `Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md` | 1–362, 364–365 | ✅ OPENED; validated (rows 1–20 below) |
| 3 | `00_RUNBOOK.md` | 2936–2977 | ✅ OPENED |
| 4 | `04_QA_Gates_and_Differentiation.md` | 96–422 | ✅ OPENED |
| 5 | `…/Kunlun/Datasheets/Phase_7.md` | 1–20, 22–46, 48–54 | ✅ OPENED |
| 6 | `Extent_and_Density_Per_City.md` | 603–604, 627 | ✅ OPENED |
| 7 | `DEVELOPER_RULINGS_LOG.md` | 1527–1528, 1602, 1612, 2095–2121 | ✅ OPENED |
| 8 | `…/Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED |
| 9 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | 1–493 | ✅ OPENED |
| 10 | `…/Kunlun/00_Frame.md` | 1–578 | ✅ OPENED |
| 11 | `…/Kunlun/01_Inherited.md` | 1–236 | ✅ OPENED |
| 12 | `…/Kunlun/02.2_Step2_Amendment.md` | 1–476 | ✅ OPENED |
| 13 | `…/Kunlun/03_Research.md` | 1–471 | ✅ OPENED |
| 14 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED |
| 15 | `…/Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED |
| 16 | `…/Kunlun/.t8_Step7_sweeps.md` | FULL, 1–986 | ✅ OPENED |

**Sheet validation** (`QA_Gates_Full_Text_Quick_Reference.md`, as it stands 2026-12-02; only the lines I used):

| # | Sheet line | Cited source and line | Result |
|--:|---|---|---|
| 1 | L36–42 (Gate 0) | `04` L102–108 | MATCHES |
| 2 | L44–59 (Gate 1) | `04` L110–125 | MATCHES |
| 3 | L61–66 (Gate 2) | `04` L127–132 | MATCHES |
| 4 | L68–75 (Gate 3) | `04` L134–141 | MATCHES |
| 5 | L77–82 (Gate 4) | `04` L143–148 | MATCHES |
| 6 | L84–88 (Gate 5) | `04` L150–154 | MATCHES |
| 7 | L90–101 (Gate 6, in-run half) | `04` L156–167 | MATCHES (L101 = `04` L167, the 2026-11-18 amendment, word for word) |
| 8 | L148–151 (Gate 7) | `04` L214–217 | MATCHES |
| 9 | L153 (Gate 8) | `04` L219 | MATCHES |
| 10 | L155–175 (Gate 9) | `04` L221–241 | MATCHES |
| 11 | L186–218 (Gate 11) | `04` L252–284 | MATCHES |
| 12 | L233–274 (Gate C) | `04` L299–340 | MATCHES |
| 13 | L276–291 (Gate F) | `04` L342–357 | MATCHES |
| 14 | L293–321 (Gate I) | `04` L359–387 | MATCHES |
| 15 | L323–337 (Gate P) | `04` L389–403 | MATCHES |
| 16 | L339–353 (Gate G) | `04` L405–419 | MATCHES |
| 17 | L5: "Part I at L96, Part II at L288" | `04` L96, L288 | MATCHES |
| 18 | L5: "Part III begins at L423"; L4: LAW 0 at L5–L8, governing test at L84–L92 | `04` L423, L5–8, L84–92 | NOT CHECKABLE (outside my admitted span 96–422; L420–422 are a rule and two blanks, consistent) |
| 19 | L361, L364–365 (runbook Step 7's rules "copied word for word from L2941–L2944") | runbook L2942–2943 | MATCHES (sheet L364 = L2942; L365 = L2943, blank). Sheet L363 (= L2941) is cut from my list and not checkable; L2944 lies at sheet L366, outside my list |
| 20 | L359 (Gate 10 pointer) | not used | NOT CHECKED (Gate 10 is Step 8's) |

**Datasheet rows** (citation-only; the live source governs; nothing corrected):

| # | Datasheet line | Live source | Result |
|--:|---|---|---|
| 21 | Step_7 L7–25 (17-gate index) | sheet §Gates 0–G | MATCHES (the index abridges) |
| 22 | Step_7 L31: extent L627 is "(2026-09-05 snapshot; the census is live — note L631)" | extent L627 now carries the live Census I: 148,497; 15 and 21 km² | DIFFERS (dated; frame G0-27 and DD-6 record the same) |
| 23 | Step_7 L33–35: Gate F's temporal sweep to verify "the `Step_-1.md` excluded-section boundaries" | contract rows 75–81 (L480–486): that datasheet's addresses are offset +11 from the live spec | DIFFERS: the live boundaries are contract §5 (L21; L227–247; L253–254; L158); I used those |
| 24 | Step_7 L3: the shared pointer text sits mid-sentence | pointer convention (frame DD-2) | formatting defect; no fact changed |
| 25 | Phase_7 L22 and L25: §22's determination "Mandate 26.8% / Free 44.6%" (beside Half B's baseline 28.6%) | rulings L2099–2100 (`DR-147` item 1): 26.2% mandated, 43.6% free; am. rows 177–179 (§22 L2260–2262): 30.2% / 26.2% / 43.6% | **DIFFERS (stale)** — erratum 2 |
| 26 | Phase_7 L23, L24, L28: sectors 60/15/15/10; mandated halves 31,106 + 7,777 = 38,883 | am. rows 178–180 | MATCHES (sum by hand) |
| 27 | Phase_7 L31, L40: 123,449 | annotated in the datasheet itself as pre-`DR-68` | MATCHES its own note |
| 28 | Phase_7 L30: a quoted cross-reference ranking the city's orbital reach against others | contract RF-9 (comparative half held for the terminal check) | not used here |

## Gate verdicts

| Gate | Verdict | One line |
|---|---|---|
| 0 Completion claim | **FLAG** | Claims hold where checkable; Step 3's "whole pick list was researched" and its `DR-151` citation cannot be checked on this list |
| 1 Coverage | **FLAG** | Phases 2–3 answered; two sweep instruments have gaps (station denials without "operator"/"builder"; tower scan printed nothing) |
| 2 General population | **PASS** | `00b` arithmetic run in both phases; the headline institution is never the general answer |
| 3 Internal contradiction (Q1 files only) | **FAIL** | The shared night is contested (Ph3 row 144) but written as settled in expressions (Ph3 rows 77, 152; Ph2 row 113) |
| 4 Swap test | **PASS** | Run on real-world comparables; weakest under the swap: Ph3 row 127 ("forgets by snowfall") |
| 5 Cross-location consistency | **PASS** | Flows read as relation only; Division of Industry figures agree; volume stays a carried request |
| 6 Duplicate institutions | **NOT RUN** | Not a Q1 gate; against-siblings half TERMINAL. One within-location candidate handed to Q4 |
| 7 Research accounting | **FLAG** | No per-pick changed/ornamented/withheld/omitted table in the Q1 files; Step 3's count says "several" |
| 8 Standout | **PASS** | Ph2 rows 91, 103, 107: the city's only humans are its buried dead |
| 9 Asymmetry (second run) | **FLAG** | Fired on this pass's own mechanisms: the separate reserve, the founder's return, the placeless resident |
| 10 Review Panel | **NOT RUN** | Step 8 |
| 11 Plausibility | **FLAG** | 9,899.8 per km² hand-checked; station-scale texture and the dark-season store priced against a dense 15 km² city |
| C Canon check | **FAIL** | `DR-147`'s figure lags in the Phase 7 datasheet; one station-builder denial in phase content (Ph2 row 50) |
| F Frame integrity | **FLAG** | Type, status and temporal frame hold; band reading leans station-scale in Ph3 (with Gate 11) |
| I Inheritance classification | **FLAG** | Originated 3 : Inflected 5 written (8 : 5 with candidates); the station inheritance cannot be classed |
| P Parent reconciliation | **N/A** | Kunlun has no written children; the Band 4 decomposition is deferred (`DR-4`) |
| G Generator honesty | **PASS** | Independent anchors, full profiles first, nine conflicts mined, nulls kept, deficits researched after |

## Gate by gate

### Gate 0 — Does the completion claim match the file? (checked in both directions, in the Q1 files)

| # | File and line | Claim | Checked against | Result |
|--:|---|---|---|---|
| 1 | Every Q1 file's status line (contract L12; frame L10; spine L10; Step 1 L12; am. L12; Step 3 L12; Ph2 L10; Ph3 L9) | "PROPOSED; not declared complete" | the files' content | Holds; no file claims completion |
| 2 | contract L448 | "COVERAGE: Kunlun.md 1-261, no gaps, no overlaps" | contract §5 rows L268–446, walked by hand | Holds |
| 3 | spine row 70 (L487): Phase 3 gets "national mandate 0.0%, free 69.8%" | superseded by `DR-147` item 1 | am. rows 158, 186; Ph3 row 7 ("taken up as replaced") | Resolved elsewhere; reconciled |
| 4 | spine Q-5, RF-10, RF-11, REQ-7 | open | am. row 159 | Resolved (Q-5 superseded; REQ-7 met for §22) |
| 5 | spine row 76; Ph2 row 124; Ph3 row 180 | forward references: "Step 7: Gate 9's second run on …" | this file, Gate 9 | Taken up here |
| 6 | Step 3 L467 | a Step 7 row withdrawn; "its question stands (split 8; Q-42)" | — | Recorded; Gate 9 below runs the question on Step 3's own mechanisms only where Ph3 wrote them |
| 7 | Step 3 L166 | scope word: "**The whole pick list was researched**" | the unit/group files and the coverage tracker (not on this list) | **Not checkable here** (REQ 1) |
| 8 | Step 3 L167 | "(`DR-151`, as the brief names it)" | rulings spans end at L2121 (`DR-149`); `wc -l` = 2137 | **Not checkable here** (REQ 2) |
| 9 | Step_7 L31; Phase_7 L22, L25 | datasheet figures | live sources | DIFFER (Canon opened rows 22, 25) |

Verdict **FLAG**: everything checkable holds; rows 7–8 need a check off this list.

### Gate 1 — Coverage; verify the instrument before trusting any zero

*Coverage.* Phase 2 answers its parts A–E, band variance, the axis and the expressions (Ph2 §1–§8). Phase 3 answers A–F: four sensory
sub-fields separately, first impressions, the public/institutional split, the seam, seasonal variance and the Retroactive Mechanism.
Absences say why: smell "covered in substance and absent in form" (Ph3 row 85); architecture "absent here for a stated reason" (Ph3
L187–190). No term was inserted to satisfy a scan.

*The instruments* (raw output from entry 16; my files' lines only, so every block is labeled as an excerpt).

```
raw output, excerpted (235 lines omitted: hits in files outside sub-unit Q1) — §1 station-builder scan
00.1_Step_MINUS-1_Input_Contract.md:44: - **Position in the world:** present. ~80°25'S, 77°07'E, on the dome summit of the ice sheet, ~4,093 m (spec L20, L25, L89). The real station named on L20 and its operator are a GPS coordinate only (`DR-19`, rulings L552
00.1_Step_MINUS-1_Input_Contract.md:247: | G4 | Founding condition | Register L64; rulings L780, L807; spec L169, L179, L181; rulings L631, L645, L661; brief §4 items 1, 4, 5 | **PARTIAL** | **Who:** the launching community's founding stock (Künnarantaiga and M
00.1_Step_MINUS-1_Input_Contract.md:280: | L20–L20 | ADMITTED | G2 | Position and coordinates. The real station and its operator are a GPS coordinate only, never a cause (`DR-19`, rulings L552; `DR-24`, L631; `DR-7`, L352). |
00.1_Step_MINUS-1_Input_Contract.md:319: | L89–L89 | FLAGGED | G2 | **Admitted:** the dome's height and its physical qualities (calm, dry, stable air; old, deep ice; the edge of habitability). **Not used:** the real station's founding, operator and year, other 
00.1_Step_MINUS-1_Input_Contract.md:467: | 69 | Founders | Founders come only from the Register (L64), on relation and geography, never on the station (`DR-19`, L552). The real station's operator (L20, L89, L169) is a coordinate only | ADMITTED as on the Regist
00.1_Step_MINUS-1_Input_Contract.md:485: | 80 | DS L23–25: `## Founding Population Resolution` at "L160–170", founders line "L168", quoting a station-operator founders wording | spec L171–181; the founders line is L179, rewritten to the Register's founders; the
00.1_Step_MINUS-1_Input_Contract.md:606: | G4's persistence test (what would remain if the operator left) | C (G4) | — | G4 |
00_Frame.md:257: RF-3); G4 PARTIAL (founders from the Register's row as the contract copied it; never the real station's operator,
00_Frame.md:374: | 4 | Founding (founders from the Founding Register only) and events (never the Background-Lore vignettes or Course of Events) | The Register is **not** on this list (REQ-1). Founders are taken only from brief §4 items 1
00_Frame.md:569: | DD-9 | DS L15: names the real station and its operator as the "real-world basis" | `DR-19`, rulings L552: a station's builder or operator is a coordinate only, never a cause, identity, founder or tie (contract L44) | L
01_Inherited.md:80: | 2 | Position ~80°25'S, 77°07'E, on the dome summit of the ice sheet, at ~4,093 m. The real station named on the line, and its operator, are a coordinate only | spec L20, L25 (altitude clause), L89 (physical clauses); r
01_Inherited.md:96: | 18 | A founding nation is legitimate on geography and access. A real station's operator is a coordinate only and is never a reason, at any tier, in any file. Where the operator's nation is also geographically close, it
01_Inherited.md:106: | 28 | What the city could not inherit: a tradition, which passes person to person and which no one carried across the gap; and the station's operator as a reason for its founders, identity, culture or ties | rulings L63
01_Inherited.md:160: | 60 | **Founding legitimacy**, an admission of nations as founders (rows 15, 16, 18) | Yes: the stock and the Sinian Federation, on relation and geography (Register L64) | Yes: the real station's operator is never a rea
01_Inherited.md:170: | 70 | **Inheritance from the station**, a conversion of station material into the city's own (rows 26–29) | Yes: records, research, equipment, techniques, results (rulings L645, L661) | Yes: a tradition cannot cross, an
01_Inherited.md:219: | 94 | DS L29: a real-world airstrip row that names the real station's operator nation as a column value | Rulings L552 (`DR-19`): the operator is a coordinate only; frame RF-25 holds the skiway as a Step 3 lead, inherit
01_Inherited.md:227: | 102 | DS L38: founding "established by" the real station's operator in 2009, citing spec "L167–169" with the operator "as builder" at "L78" | Spec L78 is blank; the operator appears at L20 and L89 (an offset of +11). S
01_Inherited.md:247: run by an operator of that origin (spec L20, L89; not reproduced). *Would decide:* citation discipline. A finding about the founding
01_Inherited.md:272: L247) found that the living observing program would not remain if the operator left. So any observing custom is "kept since the
01_Inherited.md:436: | Row 102 (detail) | Spec L169 does not name the operator | A (17) | B, C (confirmed at spec L169) |
02.2_Step2_Amendment.md:292: | 142 | **Rows 24–27** (L198–201, G7 provisional from names only) | Replaced by this whole-list profile. **Row 24** narrows to researched strengths that do not restate G3: residence at the instruments, the free cold belo
02.2_Step2_Amendment.md:405: | 190 | **Whose founding** | Both lines belong to the node period before the founding; founders come only from the Register (`DR-19`). The humans who died were of the two collaborating stocks `DR-147` item 2(a) names, as
02.2_Step2_Amendment.md:448: | 219 | **The GPS law, names and coincidences:** operators, funders and countries of picks are pick facts; the real station's operator is used nowhere; a pick in a country behind an origin row or an early stock is a coor
02.2_Step2_Amendment.md:462: | 226 | **Step 3** | Physics: what the city observes (light, radio, both; which bands; whether observing by light is confined to the dark months), from the site's physics, never from the real station's operator (`DR-19`)
02.2_Step2_Amendment.md:494: | Q-11 | What does the city observe by, and may the relay interfere with observing? | G1 Q-9, Q-10; G2 Q-3, Q-14; G4 Q-2; G5 Q-3, Q-20 | A Q-8 · B Q-107 · C Q-211 | Unwritten in-run; Step 3, from the site's physics, neve
02.2_Step2_Amendment.md:544: | RF-14 | Shared roots and counting cautions (G7 shares G3's root in part; the foundation root; scale); the authority relation as an award through an operator, on a term | G1 RF-5, RF-7; G2 RF-4; G3 RF-4, RF-8; G4 RF-17,
02_Spine.md:68: real site (L31), on a list whose compiler says to verify any detail before treating it as load-bearing (L5). **The operator column
02_Spine.md:81: location) were read as method or national canon only; nothing about another location is carried. The real station's operator appears
02_Spine.md:165: operator is never a cause (`DR-19`). The date waits (`DR-16`).
02_Spine.md:673: | 86 | DS L29: the skiway row, quoted with its operator column | Entry 11 L31 | **Agrees** as text; the operator is a coordinate only and is not reproduced (`DR-19`) | A 73 · B DD-108 · C 207 |
03_Research.md:227: | 111 | An onward line built by or for a remote site | B2 F25, F27, F28 | no shared operator shown; a possible shared funder | **2 firm**; 3 if unconnected | A54 · B202 · C270 |
03_Research.md:271: | 142 | The real operator's haul, field season, staffing, program, history or station name | `DR-19`, `DR-24`: the site, not the operator; logged not used by every bundle | B3 Q-11; all seven | A83 · C299 |
03_Research.md:506: | Q-25 | Is the real operator's own logistics run usable as site-access physics? | B3 Q-11 | As season and distance physics only; held until ruled | A Q-25 · B Q-126 · C Q-218 |
04_Phase_02_Composition_and_Arrival.md:102: | 9 | NNS sheet L8–13 (builder a coordinate only; founders only from the Register, `DR-19`) | NNS law L5, L7, L9 (the sheet gives the file, no lines) | **MATCHES** (condensed; NNS law L9 adds time-zone proximity and prac
04_Phase_02_Composition_and_Arrival.md:103: | 10 | NNS sheet L34–45 (builder ≠ exile origin; provenance, not ethnicity) | NNS law L32, L39–43, L54–57 | **MATCHES**; the sheet omits the source's worked-example row (L44–45), a condensation | A-46, B-131, C-265 |
04_Phase_02_Composition_and_Arrival.md:105: | 12 | NNS sheet L54–61 (the divergence operator) | NNS law L72–97 | **MATCHES** (condensed; same operator list, L91; its worked case names other locations, read as method only) | A-48, B-133, C-266 |
04_Phase_02_Composition_and_Arrival.md:158: | 50 | **Why the Sinian Federation leads.** Kunlun "was set up in part through a joint agreement by the Sinian Federation" (developer, rulings L1527); Option A (L1528 item 5). The city was exempt from the national rule t
04_Phase_02_Composition_and_Arrival.md:159: | 51 | **The founders, from the Register only** (`DR-19`): the founding stock of the one neighbor on the highway (Künnarantaiga and Mongolia), plus the Sinian Federation; status ✅; `DR-34`, `DR-35`; "Not founders": none 
04_Phase_02_Composition_and_Arrival.md:224: | 80 | **What ethnic material is admissible now, and what waits** | **Named, not refused:** the founding stock (row 51) and the 24 rows as ancestry. **Not transplanted:** no dish, music, dress, game, slang or drinking sc
04_Phase_02_Composition_and_Arrival.md:226: | 82 | **The divergence operator, led by the five that vary** (runbook L2182–2205) | **Separation:** ~1,200 km+ from its subnet's coast with no road to it (Step 1 row 7; spine row 29); one road, one way in, through the o
04_Phase_02_Composition_and_Arrival.md:240: | 89 | **The predicted gaps, docketed, not blocking** (phase spine L253–256), for the phases that will meet them: **(a)** the human half of every national robot–human pairing practice (the shared night, the leisure histo
04_Phase_03_Surface_and_Texture.md:144: | 50 | L23: data period "every full year 1991–2025" | READER L6 says the same, but L7 (2005–2026) and L9 (21 years per month) imply 2005–2025 (spine RF-4; Step 3 row 248) | **DIFFERS:** a label conflict carried over from
```

Instrument check: it finds a known hit (contract L44; Ph2 L158, a denial). **Gap found:** it keys on "operator"/"builder", so denials worded
with "the station" alone escape it. Two such lines lie in my spans and are not in the hits: spine L169–170 ("never because of the station
(Step 1 RF-1)") and Step 1 L98 ("never grounded on the station (contract row 69)"). Several hits are false positives ("the divergence
operator", Ph2 L105, L226, L240). Every in-span hit was read in context (Gate C below). Ten pasted hits lie outside my admitted
spans (contract L606; Step 1 L247, L272, L436; spine L68, L81, L673; am. L494, L544; Step 3 L506) and were not opened (span rule); Q4
or Q2/Q3 hold them.

```
raw output, excerpted (652 lines omitted: hits outside Ph2 and Ph3; the method files' use of the vocabulary is their job) — §2 generator vocabulary
04_Phase_02_Composition_and_Arrival.md:239:capability
04_Phase_02_Composition_and_Arrival.md:307:operating system
04_Phase_03_Surface_and_Texture.md:192:capability
04_Phase_03_Surface_and_Texture.md:211:standing cost
04_Phase_03_Surface_and_Texture.md:213:standing cost
04_Phase_03_Surface_and_Texture.md:351:operating system
```

Counts for my method files (from the omitted lines, counted by hand): contract 20, frame 7, Step 1 1, spine 57, amendment 18, Step 3 10.
Instrument check: **case-sensitive** (spine L138's lowercase "standing cost" is hit; spine L135's "STANDING COST" is not). In context: Ph2
L239 and Ph3 L192 are method sentences; Ph2 L307 and Ph3 L351 are `00d`'s proportion statement; **Ph3 L211 (row 76) and L213 (row 78) use
"standing cost" inside place findings** (handed to Q4 with a rewording).

```
raw output (whole) — §3 American English
03.1_Step3_Bundle_2.md:103:fibre
03.1_Step3_Bundle_2.md:108:cancelled
03.1_Step3_Bundle_2.md:112:fibre
03.1_Step3_Bundle_2.md:115:fibre
03.1_Step3_Bundle_2.md:144:fibre
03.1_Step3_Bundle_2.md:151:fibre
03.1_Step3_Bundle_2.md:153:fibre
03.1_Step3_Bundle_2.md:208:fibre
03.1_Step3_Bundle_2.md:294:defence
03.1_Step3_Bundle_3.md:308:organisation
03.1_Step3_Bundle_4.md:257:vapourpressuretable_FritschenGay
03.1_Step3_Bundle_5.md:186:cancelled
03.1_Step3_Bundle_5.md:249:analyses
03.1_Step3_Bundle_5.md:308:centre
03.1_Step3_Bundle_7.md:175:analysed
03.1_Step3_Bundle_7.md:234:organisation
TOTAL 16 hits
```

Zero in my files; the instrument finds hits elsewhere, so the zero stands; my reading found no British spelling in the Q1 files.

```
raw output (whole) — §4 other-location name scan
00.0b_Readiness_Check_2026-11-29.md: 1 lines: [9]
03.1_Step3_Bundle_1.md: 3 lines: [98, 125, 155]
03.1_Step3_Bundle_2.md: 4 lines: [200, 327, 340, 347]
03.1_Step3_Bundle_3.md: 11 lines: [105, 128, 129, 131, 156, 157, 159, 162, 236, 237, 313]
03.1_Step3_Bundle_4.md: 3 lines: [211, 213, 216]
03.1_Step3_Bundle_7.md: 1 lines: [152]
09.5_Log.md: 2 lines: [46, 47]
```

Zero in my files; it finds hits elsewhere. My reading agrees: the Q1 files name only Kunlun's relations. Note: the subnet's own name is
never hit, though the Q1 files carry it dozens of times, so the scan's list leaves it out (legal as a relation; recorded for the instrument).

```
raw output (whole) — §5 the national tower's name
```

The block holds nothing, not even a TOTAL line, so this zero cannot be trusted: no hit anywhere proves the instrument ran (REQ 3). My own
reading of every Q1 span found the tower only by role.

Verdict **FLAG** (REQ 3, REQ 4).

### Gate 2 — General population (`00b`, every finding, inherited included)

- Ph2 row 109 runs the arithmetic test: astronomy 0.60 × 103,688 = 62,213, 41.9% of 148,497; ice core 10.5%; so "about 58 in 100 are not
  in astronomy" (100 − 41.9 = 58.1, by hand); scoped (Ph2 row 110). Ph3 rows 109 and 151 write the street register from upkeep, not the
  eyepiece; Ph3 rows 112 and 124 scope the observatory's interior to its trades.
- Per-population culture: no origin row characterizes residents (Ph2 rows 54, 76–80; "heritage rows" for the census only).
- Dress (Ph3 row 90), first impressions (Ph3 rows 103–114) and visitor experience (a robot visitor; Ph2 row 116) stay general.
- Inherited: spine row 14 ("every product of its work is a record or a link") describes the function, not the people. Band 1 inversion: n/a (Band 4).
- One overstatement noted under Gate 11 (Ph3 row 92, "nobody stands about outside").

Verdict **PASS**.

### Gate 3 — Internal contradiction (inside the Q1 files only)

| # | Lines | What disagrees | Result |
|--:|---|---|---|
| 1 | spine rows 13, 18, 19, 48, 70 (Half B: no mandate, 69.8% free) against am. rows 132, 137, 158 (§22) | superseded by `DR-147` item 1; the amendment records it; Ph2 and Ph3 use §22 only | reconciled |
| 2 | spine row 3, contract L142 ("a robot is unaffected"; altitude and cold never bind bodies) against am. rows 119, 122, 171 | the amendment grounds cold on canon; contract L142 corrected after the run | reconciled |
| 3 | spine CF-7 against spec L179 | closed as two objects (am. rows 148, 191) | reconciled |
| 4 | Ph3 row 56 (winds 3–5 m/s, canon) beside Ph3 row 57 and row 74 (1.5–4.2 m/s; medians 2.0–2.4) | different standings, both named (Step 3 row 249: L120 stands, year spread beside it) | no contradiction |
| 5 | **Ph3 row 144** (L330): "whether it holds as one night here is not settled" against **Ph3 row 77** (L212: "The made night falls quiet together"), **row 152** (L345: "the city going quiet together at a set hour, light outside or not"), **row 172** and **Ph2 row 113** (L309: "stops together each night to charge") | the shared single night is written as settled in headlines and expressions while the same files hold it contested (Ph2 row 61, am. row 129: several nights by coordination) | **FAIL** — erratum 1 |
| 6 | Ph3 row 44 ("polar-night monthly means (−61.4 to −64.2 °C, READER L15)") against spine L123–124, row 4 (May–August, the whole polar-night months, from −62.4 to −64.2) | −61.4 can only be April, which lies in the polar night from Apr 18 only; READER L15 is not on my list | not checkable; noted to Q4 |

Verdict **FAIL** (row 5). Gate 3 proper reads Ordinary Life last; Phase 4 is Q2's, so the Q1 check is internal only.

### Gate 4 — Swap test (partner: a real-world comparable or a generic high polar observatory station; never a Tepenian city)

| # | Finding | Swap partner most likely to keep it | Survives? |
|--:|---|---|---|
| 1 | spine axis, row 64 (the cold keeps what lies still for nothing; the keepers cost) | a permafrost seed or film archive with a resident crew (Step 3 rows 55, 120) | **Half survives:** the first clause is true at any cold store; the second holds here only through charge and warmth for every rest |
| 2 | spine CF-2 (the observing season is the costliest season) | any polar plateau observatory station | **Survives** in kind; Kunlun's difference is that every resident pays it as charge |
| 3 | Ph2 axis, row 107 (drawn robots, buried humans) | any polar research station | **Fails the swap**: humans are present at every comparable; strong |
| 4 | Ph2 row 74 (the arrival layer does not thin by age) | any station community | **Fails**: humans age out and rotate; strong |
| 5 | Ph3 row 108 (a street in deep cold that raises no breath) | any polar town | **Fails**: strong |
| 6 | Ph3 row 120 (warm public, cold institutions; keepers dress to go in) | a polar station's ice-core freezer and seed store | **Mostly survives**: true wherever cold storage sits beside warm quarters |
| 7 | **Ph3 row 127** ("the city forgets by snowfall"; age reads as depth) | any settlement on an accumulating ice sheet (Step 3 rows 47–48; Step 3 row 152 cut "buried stations" as a vivid detail) | **Survives whole**: the only Kunlun-specific half (a founding-era resident remembering the buried surface) is reserved (frame RF-4) |

**Weakest under the swap: Ph3 row 127.** Gate 4 doubles as partial cover for the deferred Gate 6: row 127 is the finding most likely to
reappear elsewhere. Verdict **PASS** (run on its hardest partners; the weakest recorded).

### Gate 5 — Cross-location consistency (relation only)

- **What flows, where it lands:** one road in, through the one neighbor on Hwy 37 (spine row 32; Ph2 row 75; Ph3 row 71); chambers went
  out from the shared airport outpost to cities across the region, and no robots were made there (contract L401; Step 1 row 39); contact
  goes up to orbit. Inflow is unwritten (contract REQ-12), carried by Ph2 and Ph3 as requests, never filled.
- **Division of Industry agreement:** Phase_7 L23–24 (60/15/15/10; 31,106 + 7,777 = 38,883) agree with am. rows 178–180; only the
  datasheet's percentages lag (Gate C).
- **Shared environment:** what the city vents stays local: plumes run ~1 km sideways under the lid, a trace lies days to a week in the snow
  (Step 3 rows 44, 223; Ph3 rows 86, 149); discards leave on the supply line's return trip or go into the ice (Step 3 rows 47, 54; Ph3
  row 143). The relay's emissions are written only against the city's own instruments (am. row 45), as relation-free.
- **New categories named and cross-referenced:** the post-mortem apparatus (`DR-148` item 2; am. row 193); warmed charging places
  (cold file L47 via am. row 173); the made night; the store and separate reserve (candidates, Step 3 rows 50–51).
- Ph2 row 75 records honestly that one founder's share has no written route in.

Verdict **PASS**.

### Gate 6 — Duplicate institutions — NOT RUN by Q1

Not on Q1's gate list; the against-siblings half is TERMINAL. Observed while reading, handed to Q4 for the within-location half: Ph3
rows 89, 115 and 178 name "warmed charging places" and "warm rest rooms" as two things to name, while row 89 says the charging places stand
"wherever residents rest". They may be one institution named twice.

### Gate 7 — Research accounting (all pick research and Step 3)

Evidence in my files: the amendment profiles 418 raw group rows into 95 merged rows (am. L210–212, re-added by hand) with "does not apply"
lists per quadrant; Step 3 ranks the seven bundles by difference (Step 3 rows 77–85) and gives one ornament count:

```
Step 3 L183: | 85 | Weighs least | Ornament rows, kept as each bundle marks them, carrying nothing (B1 11, B2 8, B3 several, B4 8, B5 6, B6 26 not CHANGES, B7 8) | C247 |
```

No Q1 file records each researched pick as changed / ornamented / withheld / omitted, so the 70–80% expectation cannot be computed here.
The bundles mark sources, not picks; "B3 several" is not a count. Withheld items are recorded with what they are held for (am. rows
210–225; Step 3 rows 136–165). Verdict **FLAG** (REQ 5).

### Gate 8 — Standout (candidate for the synthesis)

**Ph2 rows 91, 103 and 107: "The city's only human population is its dead," buried in a place no living human may reach.** Why: it joins
three independent roots (G2's lethality, spec L91; G4's early humans, `DR-147` item 2; G8's robot-only composition), fails the swap
against every real comparable (Gate 4 row 3), invents nothing the rulings hold back (`DR-148`, `DR-149`), and hands later phases a place
that is both kept and unvisitable. Runner-up: the spine's named axis (row 64), found by all three readers independently.
Verdict **PASS** (recorded).

### Gate 9 — Asymmetry, second run (thresholds this pass wrote)

| # | Mechanism (row) | Against side written? | Route back? | Result |
|--:|---|---|---|---|
| 1 | The pull on arrivals (spine row 19; Ph2 row 64) | Yes: the resident the function does not hold is "placeless" (Ph2 row 99), a shadow (Ph2 row 111(a)) | **Not written** | fires: shadow with no author (RF 1) |
| 2 | The founding launch (Ph2 row 62; Ph2 HF row 124) | Not written for a founder | at city level only, the highway (Step 1 row 62) | fires; histories wait (`DR-16`) (RF 2) |
| 3 | The human ban (Ph2 row 90) | Yes (every human; physics) | none, by physics; not a shadow | holds |
| 4 | Outdoor stillness (spine row 12; am. row 131; Ph3 row 92) | Yes: paid privately; a robot left in the cold can die | return to warmth, written | holds (conditional on Phase 7) |
| 5 | The made night as a warmth schedule (Ph3 rows 145–146, 156) | Yes: the out-of-step keeper charges alone, dearer | not written (who keeps the clock: Phase 7) | holds as candidate |
| 6 | **The separate reserve** (Ph3 rows 141–142; Ph3 HF row 180) | **No**: who may draw, who is refused, what a refusal costs | **not written** | **fires** (RF 3) |
| 7 | The lifting practice (Ph3 row 127; Ph3 HF row 180) | Yes: what is not raised goes under | partly: digging reads it back (Step 3 row 175; Ph3 row 154) | holds; who decides is Phase 7's |
| 8 | The road's closure (Ph2 rows 67, 72) | Yes: a traveler held for the dark (Ph2 RF-5) | yes, the road reopens | holds |
| 9 | The booked halves (am. rows 162–163) | Yes: a decided closure from above | not written | holds as written; route back unwritten |
| 10 | A robot made here for a need (Ph2 rows 66, 111(a)) | Yes: she may not take to the work | not written | carried with row 1 |
| 11 | The archive's outflow (Step 1 row 75; Step 3 rows 35, 70) | No (still unwritten after Step 3) | — | carried (Step 1 REQ-6) |

The second run fired on material this pass wrote (rows 1, 2, 6), as the gate expects. Verdict **FLAG**.

### Gate 11 — Plausibility (weakest gate; flagged and cleared both recorded)

```
raw output (whole) — §6 density sub-check
L603: | City | Subnet | Census I | @10k | @7k | Site |
L627: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
```

Hand-checked row: extent L627 read at source (148,497; 15; 21); 148,497 ÷ 15 = 9,899.8 and ÷ 21 = 7,071.3, agreeing with the sweep's
rounding and with spine row 63 and frame L98. The area was built from the population at assumed densities, so no divergence can be declared
(spine row 63). No score or rank is used.

**Priced against the texture.** About 148,497 residents on about 15 km² is a dense town some 4 km across, not a station.
- **Flagged 1 (scale):** Ph3 rows 63, 105, 110, 115 and 157 price separation at station scale: "instruments … at a stand-off, in a ring",
  plumes "for about a kilometer", separations "of tens to hundreds of meters" (Step 3 row 44, from stations of a few dozen people). Ten
  thousand residents a square kilometer under a 14 m lid emit far more than any comparable; the ring would have to sit kilometers out, and
  the city's own footprint exceeds the plume run. The finding "the city is its own weather" (Ph3 row 149) gets **sharper** at this density;
  the stand-off rows get **less certain**. Whose behavior is described? A station's (am. row 220's scale caution, not applied to these rows).
- **Flagged 2 (cost):** the dark season "lived wholly from what was laid in" (Ph3 row 136; Ph2 row 67) for a city of 148,497 along one
  road: plausible only once the closure's length and the volume are written (Step 3 Q-16; contract REQ-12).
- **Flagged 3 (overstatement):** Ph3 row 92, "nobody stands about outside", against canon "a robot can realistically remain standing still
  in most of the country" (physiology L42–43, quoted at Ph3 row 92) and the amendment's "optional, honored, paid by the chooser" (am. row 80).
- **Cleared:** no breath, food or oxygen for residents (physiology L9, canon); warmth as the scarce thing (spine rows 7–8); outdoor work in
  short bouts (cold file L87–97); 58 in 100 not in astronomy (arithmetic above); haul pulses in the light months (conditional, Step 3 row 3);
  the snow surface rate, about 6–8 cm a year (18 ÷ 0.310 = 58 mm; 24 ÷ 0.300 = 80 mm, by hand).

Verdict **FLAG**.

### Gate C — Canon check, federated

- **Files opened:** each Q1 file's "Canon opened" table names its files; the frame opened the universe repo's timeline files (frame rows
  6–8), so a negative there was searched beyond this repo. The Phase 3 megasheet file was REFUSED with the conflict recorded (Ph3 row 5).
- **Shared constants at their source:** Census I 148,497 at census L529 (frame G0-3, G0-4); the era 2564–2812 at timeline L1; the tower's
  ~2688 at timeline L47–52 (frame G0-48); §22's counts at §22 (am. rows 176–180). Rechecked here by hand: the counts sum to 148,497.
- **A ruling's applied list:** `DR-147` item 1 fixes the labor figure at 26.2% mandated, 43.6% free. **`Datasheets/Phase_7.md` L22 and L25
  still give "Mandate 26.8% / Free 44.6%"** (with Half B's 28.6% baseline); am. row 239's after-run list does not name this datasheet.
  A ruling applied to some sources and not others: **FAIL**, the lagging file named (erratum 2). The stale "19-nation" count and 123,449
  are already recorded with their files (contract RF-21; frame G0-23, G0-24; Ph2 row 126).
- **Rank order:** the Register over rulings L780/L807 for founders (contract row 70) — stated, not silently resolved.
- **Station-builder scan, assertions and denials (`DR-19`; runbook L2944).** In-span hits read in context. Method lines that cite the law
  (contract L44, L280, L319; frame L257, L569; Step 1 rows 2, 28, 94, 102; am. rows 219, 226) state the rule and characterize nothing.
  **Ph2 row 50 (L158), a phase finding:** "The row stands on two grounds, neither the station: … Never because of the real station: its
  operator is a coordinate only" — a denial set beside the top-tier nation, which is the violation in its denial form. **FAIL** (erratum 3).
  Same shape, but in method files: spine L169–170, contract L247 and L467, Step 1 L98 and row 18 (L96: "applied here because the top-tier
  origin nation and the real station's operator coincide (RF-1)"), which ties the operator to a named origin nation by identity (Q 1, Q 2).

Verdict **FAIL** (errata 2, 3).

### Gate F — Frame integrity (the frame is in my files; run whole against frame L86–146)

1. **Type** (Settlement; Restricted proposed, Q-1): Phases 2–3 answer the Settlement set; the Restricted questions are met where canon
   allows: who may not enter (Ph2 row 90), who decides (Phase 7, DCI), what exclusion costs (Ph2 row 92, reserved). The Phase 5 / Phase 8
   length test needs Q2/Q3's files. Holds.
2. **Band 4:** the decomposition is deferred and said so (spine row 63; Ph2 row 105); no city-wide type is read off the top row. **But Ph3's
   texture reads at station scale** (Gate 11 flagged 1): a Band 4 pass priced with Band 1–2 comparables, the scale error's own form. FLAG.
3. **Status: Living:** reads as a working city; no declining note. Holds.
4. **Temporal frame:** pre-war only. Adjacent-era sweep of every Q1 span by reading: the war appears only as "outside the frame"; the spec's
   post-war `Status:`, L227–247 and L253–254 are not inputs (contract §5; Ph3 entry 9); the tower only by role; Ph2 row 83's Act 2 is
   marked provisional; the early humans stay pre-founding history at the rulings' own words, no comparison in-run. The excluded-section
   boundaries were checked at contract §5, not at the Step −1 datasheet's offset addresses (Canon opened row 23). Holds, with REQ 4 (the
   tower scan's empty block).

Verdict **FLAG** (check 2).

### Gate I — Inheritance classification

| Element | Class |
|---|---|
| National language; currency and calendar (no local variant written); robot physiology; founders and composition (Register, census); §22's mandate | Determined (5 elements, counted 6 with the human ban) |
| The human ban (physiology L379, L408: national canon naming this city; frame AS-3) | Determined, physically grounded |
| The made night (national shared charging night, kept by clock here); warmed charging places (cold file L47); the seed archive kept by cataloging (`DR-52`); the free-share sectors; robots made here (frame AS-5, provisional) | Inflected (5) |
| The observing program (begun with the city, `DR-25`); the relay as the city's function; the pull on arrivals | Originated (3) |
| Candidates: the dark-and-quiet discipline; the separate reserve; the lifting practice; the acclimation space; the warmth schedule | Originated, not adopted (5) |
| The inherited station plant, records and ice-core research (`DR-24`–`DR-26`) | **Cannot be classed**: neither the parent's form nor a local invention (Q 3) |
| The burial ground and post-mortem apparatus | Reserved by ruling (`DR-149`); not classed |

Count: Originated : Inflected = 3 : 5 written, 8 : 5 with candidates — under the 3 : 1 stop line. No local variant of a determined thing
(no local climate, currency or calendar). Originated elements go to Gate 6 (Q4 in-run; terminal against siblings). Verdict **FLAG** (the
unclassable inheritance).

### Gate P — N/A

Kunlun has no written children; its Band 4 decomposition is deferred by ruling (`DR-4`; frame RF-1). Nothing to reconcile.

### Gate G — Generator honesty (the spine's generator table, run whole)

- **≥3 independent:** G2, G3, G4 anchors (contract L245–247; spine L97–105); G2/G3 share the air root, counted once; G8 downstream, once;
  G7 provisional, then the whole list (am. L48–53). Holds.
- **Full profile before comparison:** spine §1 profiles each generator separately; §2 compares; three independent readers. Holds.
- **Conflicts mined:** CF-1 to CF-9, each through the both-are-true test; CF-4 and CF-7 left open, then CF-7 closed by ruling and CF-4
  narrowed (am. rows 147–148). Not smoothed.
- **Nulls kept:** G4's and G7's grudging tolerance silent (rows 23, 27); G6 absent, "none is sited here" (contract L249).
- **Deficit researched after the profile:** Step 3 §1 maps each row to a spine deficit (rows 1–49). **Unrecognized Instrument after the
  profile:** Step 3 §6. Holds.

Verdict **PASS**.

## Errata

1. **Ph3 L212 (row 77), L345 (row 152), row 172; Ph2 L309 (row 113).** Present: "The made night falls quiet together"; "the city going
   quiet together at a set hour, light outside or not"; "the same population … stops together each night to charge". **Corrected,
   PROPOSED:** "the city goes quiet at the hour, or hours, its agreement sets (one night or several: Ph3 row 144; Ph2 row 61; am. row
   129)", so the expressions carry the standing that row 144 gives.
2. **`Datasheets/Phase_7.md` L22, L25.** Present: "§22's own individual determination (Mandate 26.8% / Free 44.6%)". **Corrected,
   PROPOSED, after the run with the other datasheets:** §22's live table and `DR-147` item 1: baseline 30.2% (44,809), mandated 26.2%
   (38,883), free 43.6% (64,805); Half B's 28.6% / 0.0% / 71.4% quoted as superseded only.
3. **Ph2 L158 (row 50).** Present: "The row stands on two grounds, neither the station: geography for the founding, the agreement for the
   lead (Step 1 RF-1). Never because of the real station: its operator is a coordinate only (`DR-19`)". **Corrected, PROPOSED:** "The row
   stands on two grounds: geography for the founding (Register L64) and the joint agreement for the lead (`DR-85`)." — the denial removed.

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| 1 | **Q4** | Gate 6, within-location half: "warmed charging places" and "warm rest rooms" (Ph3 rows 89, 115, 178) may be one institution named twice |
| 2 | **Q4** | Gate 3 against Ordinary Life (Phase 4, Q2): test the shared single night (erratum 1) and Ph3 row 44's −61.4 °C against READER L15 |
| 3 | **Q4** | Gate 7: assemble a per-pick changed / ornamented / withheld / omitted table from the unit and group files; replace Step 3 L183's "several" with bundle 3's count |
| 4 | **Q4** | Generator vocabulary in place findings: Ph3 row 76 (L211) and row 78 (L213) "standing cost" → "a cost paid without end" / "at a continuing cost" (PROPOSED) |
| 5 | **Q4** | Gate 1's instrument gaps (REQ 3, REQ 4) and the denials in method files (Q 1) |
| 6 | **Step 8** | As panel facts: the weakest finding under the swap (Ph3 row 127); the scale flags (Gate 11, flagged 1–3); the standout (Ph2 rows 91, 103, 107) |
| 7 | **Step 9** | Errata 1–3 |
| 8 | **Terminal check** | Gate 6's against-siblings half; Gate 4 row 7 (the snowfall finding is the likeliest to recur elsewhere); Phase_7 L30's comparative orbital-reach quotation (contract RF-9) |
| 9 | **Q4** | After the run: Step_7 L31 (extent L627 is no longer a snapshot) and Step_7 L33–35 (verify boundaries at contract §5, not `Step_-1.md`) |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

**Q 1.** Do method-file sentences that restate the GPS law beside a named nation ("never because of the station", spine L169–170, contract
L247 and L467, Step 1 L98) count as denials under the runbook's L2944 rule? *Recommended, PROVISIONAL:* only phase content and any line
pairing a named origin nation with the station; method files cite the law without naming the nation.
**Q 2.** Should Step 1 row 18's "the top-tier origin nation and the real station's operator coincide" be reworded after the run?
*Recommended, PROVISIONAL:* yes, to "applied here as a guard (RF-1)", so no line identifies the operator's nation.
**Q 3.** How is inherited station plant classed under `01` §5.1 (not the parent's form, not local invention)? *Recommended, PROVISIONAL:*
as Inflected (from the site), with a method note added to `01` §5.1 after the run.
**Q 4.** Should Ph3's separation rows be re-priced for a city of about 15 km² at ~9,900 per km²? *Recommended, PROVISIONAL:* yes; write
the stand-off as "at a distance not yet sized for a city of 148,497" until physics at city scale is researched.

**RF 1.** The resident the pull does not hold has no route back written: a shadow with no author (Ph2 rows 99, 111(a)).
**RF 2.** A founder's return is unwritten; only the city-level route (the highway) exists (Step 1 row 62).
**RF 3.** The separate reserve decides against someone with no rule written (who may draw, who is refused); reserved to Phase 7, law after the DCI.
**RF 4.** Weakest under the swap: Ph3 row 127; its Kunlun-specific half is reserved (frame RF-4).

**REQ 1.** Check Step 3 L166's "the whole pick list was researched" against the LAW 0-P coverage tracker and the unit files.
**REQ 2.** Confirm `DR-151` (Step 3 L167) exists in the rulings log beyond L2121 and says what Step 3 cites.
**REQ 3.** Re-run the tower-name scan with a known-positive control; its block printed nothing at all.
**REQ 4.** Re-run the station-builder scan with "the station" / "station's" near "never", "not", "because", "grounded" (spine L170 and Step 1 L98 were missed).
**REQ 5.** Bundle 3's ornament count (Step 3 L183 "several") as a number.

## PROOF blocks

*Note: the rulings block comes first because its L1 line carries names this brief forbids and must be followed by an EXEMPT line; every
other block follows, so nothing comes after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 1527-1528,1602,1612,2095-2121
LINES: 31
L1: | **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
LMID: ## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: Check the target, never the claim; fails in both directions

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md
LRANGE: 1-362,364-365
LINES: 364
L1: # QA Gates — Full Text Quick Reference (Step 7, 17 gates)
LMID: > protects** rather than how hard the panel was run, so **a low `unmet` count is not a soft panel** — it usually means the location's problems are absences it
LLAST: 
QUOTE: **Divide the population by the area. That is the whole technique.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2936-2977
LINES: 42
L1: # Step 7 — QA
LMID: > 2. **Verify by spot-check, not by re-reading the logic.** The wrong column survived four readings of the
LLAST: 
QUOTE: **The station-builder scan looks for denials as well as assertions.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-422
LINES: 327
L1: # Part I — The carried gates
LMID: > faculty that produced the error. **Record what it flagged *and* what it cleared**, so a later external catch
LLAST: 
QUOTE: **Record which finding was weakest under the swap**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md
LRANGE: 1-20,22-46,48-54
LINES: 52
L1: # Kunlun — Datasheet · Phase 7 (Order)
LMID: | Why ice core is half, not zero | Corrected from an "under-argued as pure science" reading — Dome A holds some of the oldest ice on Earth; the half-split keeps the paleoclimate-for-its-own-sake portion free | `16_Per_City_Three_Tier_Run.md` §22 |
LLAST: counterculture derivation, sanction-proportionality pricing — this phase's actual content.
QUOTE: §22's own individual determination (Mandate 26.8% / Free 44.6%) ran later and is the governing figure, itself provisional

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md
LRANGE: 603-604,627
LINES: 3
L1: | City | Subnet | Census I | @10k | @7k | Site |
LMID: |---|---|--:|--:|--:|---|
LLAST: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
QUOTE: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-493
LINES: 493
L1: # Kunlun — ULM Step −1: the input contract
LMID: | G4 | Founding condition | Register L64; rulings L780, L807; spec L169, L179, L181; rulings L631, L645, L661; brief §4 items 1, 4, 5 | **PARTIAL** | **Who:** the launching community's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation. Kunlun is robot-only, so "founding nation" is the robots' learned origin (Register L64; rulings L780, L807; `DR-11`). **Basis:** relation (launched from the one neighbor on the highway, via Hwy 37) and geography (the coast the city faces is the Sinian Federation's nearest; "gap 1" undefined, REQ-9), consistent with `DR-19` (rulings L552). **Why the Sinian Federation leads:** the city was set up in part through a joint agreement by the Sinian Federation (`DR-85`; brief §4 item 4; spec L25, L82), never because of the station. **With what:** the station's infrastructure, records, research, equipment and techniques (spec L169; rulings L631, L645, L661), including the ice-core work and the seed archive (brief §4 item 5). *Persistence test (C):* the station infrastructure, the ice cores and drill site, the climate records and the observatory's structure would each remain if the operator left; the living observing program would not, so the program is the city's own, begun with the city. **Without what:** no admitted line names a founding lack (REQ-10). **When:** after the treaty (L169); the date waits (RF-17). **Under what constraint:** open. L179's founding-constraint sentence conflicts with L91 (Q-7). The real station's operator is never a cause. | A (present → PARTIAL in R3) · B · C |
LLAST: *The datasheet's fact rows (DS L30–43) match the live spec at L1, L20, L22–27 and L33–34 (A §7 note).*
QUOTE: COVERAGE: Kunlun.md 1-261, no gaps, no overlaps

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-578
LINES: 578
L1: # Kunlun — ULM Step 0: the frame
LMID: - every **capability and hazard** finding: altitude does not bind a robot's body (no respiratory system, physiology L9),
LLAST: population field) against contract L46, L283, L286; DS L22 (repository scope) against Repo_Scope L5–18, L23.
QUOTE: **No finding at this step rests on a provisional assumption,** and the spine must not (`01` L439–441) (A).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-236
LINES: 236
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: | 40 | The outpost was too remote for its own dedicated power and ran on "residual overflow" from the national tower's continent-wide regulated grid | spec L205, first sentence only | HC, pre-war clause only | Contract L403 admits this clause; the destruction clause is later-era and excluded (contract Q-6). The cited grid file is not on this list | A26, B134, C234 |
LLAST: Industry source rows behind DS L32–35 (A, B, C).
QUOTE: The developer's re-ruling; never grounded on the station (contract row 69)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-476
LINES: 476
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 105 | Light, warmth and radio kept off an instrument's field, because they degrade the observing | G2 #83: 6 (light); G4 #82: 4 (its on-site rules one diffused practice); G6 K16 row 38: 2; G6 #61 not pooled | root (a) joins G2's #8/#18 legs with G4's on-site-rules leg: once | **6 (G2's)**, not summed; split: C 9 provisional with G4's legs; B: the diffusion caution (G2 #85; G4 #82), unchecked, would bring it to one | rows 50, 79; 2's third order, 8, 12, CF-3 | A84 · B201 · C274 |
LLAST: | 240 | **After the run** | After the DCI is fully complete: how these robots handle death, the early humans' post-mortem apparatus and any monument (`DR-149`); the pointers on the dead gathered by every group | G1 RF-1; G2 RF-2; G3 pointer block; G4 RF-1; G5 RF-11; G6 RF-1, #123 | A186 · B264 · C386 |
QUOTE: 44,809 + 38,883 + 64,805 = 148,497

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-471
LINES: 471
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 120 | Natural cold used as free storage | B4 F21, (c); B7 F35, F36, F48; B5 F29, F57 | all on G2's root; the mine archive and seed sites share a custody root | **Counted once with G2**, never an independent generator; B7 writes 2 on G2's root; am. 102 stands as written | A63 · B208 · C279 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: Ornament rows, kept as each bundle marks them, carrying nothing (B1 11, B2 8, B3 several, B4 8, B5 6, B6 26 not CHANGES, B7 8)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-333
LINES: 333
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 59 | **Guard on rows 50 and 58.** The early collaboration touches no census row: Australia's Notable row and the Sinian Federation's Primary row are rows of robots at the height, placed by heritage and by `DR-85`; no listed line ties either row to the node period, and the Register names founders alone. A row in either stock's country carries no weight from the node period (am. row 190; Q-10). Whether `DR-85`'s joint agreement and `DR-147`'s collaboration are one arrangement is asked, not assumed (Q-11) | rulings L1527, L2100; am. row 190 | C-guard, A-Q6, C-Q201 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: The row stands on two grounds, neither the station: geography for the founding, the agreement for the lead (Step 1 RF-1).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-397
LINES: 397
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: 
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: So the shared night is national canon, but **whether it holds as one night here is not settled**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md
LRANGE: FULL
LINES: 986
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K10.md:49:generator
LLAST: ```
QUOTE: 148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
