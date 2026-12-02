# Kunlun ULM Step 7, sub-unit Q3 — T8 Round 1, reader C

*Gates over Phase 4 (read last, Gate 3), Phase 9, Phase 10, Step 5 (`05_Reconciliation.md`) and Step 6 (`06_Differentiation.md`), 2026-12-02.
WARM run; no graph tool (`DR-145` item 2). No web research. Every verdict PROPOSED; every recommended answer PROVISIONAL. Nothing here
is declared complete. Items, errata, sheet checks, datasheet checks, questions, reserved findings, requests and hand-offs are numbered
from 201.*

## 0 · Reading log

- Brief read in full; list file read: 14 entries, matching the brief's count, paths and spans (the list and the brief agree).
- `wc -l` run on all 14 files: 39 · 366 · 3226 · 931 · 54 · 709 · 2137 · 762 · 557 · 916 · 1069 · 421 · 538 · 986.
- Entry 1 `Step_7.md` FULL, read first. 39 lines. First "# Kunlun — Datasheet · Step 7"; middle (20) "| 11 | Plausibility |"; last (39) "Tier C figures, which several gates will check against." (the Read display showed a phantom line 40; `sed -n '39p'` confirms 39 is the last).
- Entry 2 sheet, span 1–362 (one Read) and span 364–365 (one Read): 364 lines. First "# QA Gates — Full Text"; middle (182) "> protects** rather than how hard"; last (365) blank (`sed` confirms).
- Entry 3 runbook 2936–2977: 42 lines. First "# Step 7 — QA"; middle (2956) "> 2. **Verify by spot-check"; last (2977) blank (`sed` confirms).
- Entry 4 `04` 96–422: 327 lines. First "# Part I — The carried gates"; middle (259) "> can be checked against whether this gate looked"; last (422) blank (`sed` confirms).
- Entry 5 `Phase_7.md` 1–20, 22–46, 48–54 (three Reads): 52 lines. First "# Kunlun — Datasheet · Phase 7 (Order)"; middle (27) "| Why ice core is half, not zero"; last (54) "counterculture derivation, sanction-proportionality pricing".
- Entry 6 extent 603–604, 627 (two Reads): 3 lines. First "| City | Subnet | Census I"; middle (604) "|---|---|--:|"; last (627) "| **Kunlun** | Mirny | 148,497 | 15 | 21".
- Entry 7 rulings 1527–1528, 1602, 1612, 2095–2121 (four Reads): 31 lines. First (1527) "| **Developer, verbatim** | **Headcount:**"; middle (16th = 2106; first computed as 2104, self-corrected) "## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS"; last (2121) "| **Files** | `Cities/Research_Logs/DECISIONS".
- Entry 8 spine 1–23, 89, 95–500 (three Reads): 430 lines. First "# Kunlun — ULM Step 2: the spine"; middle (215th = 285; first written as the line before it, self-corrected) "  thing that can be cut without anything breaking"; last (500) blank (`sed` confirms).
- Entry 9 Phase 9, span 1–433, too large for one Read: two consecutive chunks inside the span (1–220, 221–433). 433 lines. First "# Kunlun — ULM Step 4, Phase 9: populations"; middle (217) blank (`sed` confirms); last (433) "sheet's missing line on the early deaths behind the ban".
- Entry 10 Phase 10, span 1–790: four consecutive chunks (1–200, 201–400, 401–600, 601–790). 790 lines. First "# Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2"; middle (395) "| 204 | the ring's handwritten log"; last (790) "| 516 | **After the run** |".
- Entry 11 `05_Reconciliation.md` FULL: six consecutive chunks. 1069 lines. First "# Kunlun — ULM Step 5, Stage A, the synthesis"; middle (535) "| RF-10 | The axis's free half is narrowed"; last (1069) "| 27 | Out-of-frame line lists |".
- Entry 12 `06_Differentiation.md` FULL: two chunks. 421 lines. First "# Kunlun — ULM Step 6, differentiate (WRITE-ONLY)"; middle (211) a code fence; last (421) "| S-21 | Phase 5 divergence: the tie |".
- Entry 14 sweeps FULL (read before entry 13 was written up, after it was read; order of reading: entries 1–12, then 13, then 14): four chunks. 986 lines. First "# Kunlun — Step 7 mechanical sweeps"; middle (493) "02.1_G7_Unit_Kunlun_K10.md:49:generator"; last (986) a code fence (`sed` confirms).
- Entry 13 Phase 4, span 1–414, read LAST of the pass files for Gate 3: three chunks (1–179, 180–299, 300–414). 414 lines. First "# Kunlun — ULM Step 4, Phase 4: ordinary life"; middle (207) "| 89 | **Warmth is a place"; last (414) "| 209 | **After the run** |".
- **Reads off the list, as the brief allows (a pass file outside this sub-unit, at most 60 lines, cited by one of my files):** `04_Phase_03_Surface_and_Texture.md` L151–152 (cited by `06` row 69) and L352 (cited by Phase 10 row 101). Logged here; nothing else off the list was opened.
- Hand-checks made: keeper sectors 62,213 + 15,553 = 77,766, ÷ 148,497 = 52.37%; Phase 9 row 85's five shares sum to 148,497; 64,805 ÷ 148,497 = 43.64%; 38,883 ÷ 148,497 = 26.18%; 148,497 × 12.5 ÷ 1,000 = 1,856.2 and × 3.25 ÷ 1,000 = 482.6; 18 ÷ 0.31 = 58.1 mm, 24 ÷ 0.30 = 80 mm; 148,497 ÷ 15 = 9,899.8 and ÷ 21 = 7,071.3; polar night Apr 18–Aug 26 = 13 + 31 + 30 + 31 + 26 = 131 days; midnight sun Oct 17–Feb 26 = 15 + 30 + 31 + 31 + 26 = 133; shoulders 50 + 51 = 101; 131 + 133 + 101 = 365; 33,054 ÷ 123,449 = 26.8%.
- Every PROOF field below was compared read-only against its source with `sed -n` before hand-back.

## Canon opened

| # | Entry | Admitted span | Lines | Result |
|--:|---|---|--:|---|
| 201 | 1 `Kunlun/Datasheets/Step_7.md` | FULL | 39 | ✅ OPENED, first; datasheet rows DD-201 to DD-206 |
| 202 | 2 `Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md` | 1–362, 364–365 | 364 | ✅ OPENED; validated (SV-201 to SV-219) |
| 203 | 3 `00_RUNBOOK.md` | 2936–2977 | 42 | ✅ OPENED |
| 204 | 4 `04_QA_Gates_and_Differentiation.md` | 96–422 | 327 | ✅ OPENED; the source the sheet copies |
| 205 | 5 `Kunlun/Datasheets/Phase_7.md` | 1–20, 22–46, 48–54 | 52 | ✅ OPENED; DD-207 to DD-211 |
| 206 | 6 `Extent_and_Density_Per_City.md` | 603–604, 627 | 3 | ✅ OPENED (Gate 11) |
| 207 | 7 `DEVELOPER_RULINGS_LOG.md` | 1527–1528, 1602, 1612, 2095–2121 | 31 | ✅ OPENED; lines naming other locations read as national canon only |
| 208 | 8 `Kunlun/02_Spine.md` | 1–23, 89, 95–500 | 430 | ✅ OPENED (Gate G; frame of every gate) |
| 209 | 9 `Kunlun/04_Phase_09_Populations.md` | 1–433 | 433 | ✅ OPENED |
| 210 | 10 `Kunlun/04_Phase_10_Catalog.md` | 1–790 | 790 | ✅ OPENED |
| 211 | 11 `Kunlun/05_Reconciliation.md` | FULL | 1069 | ✅ OPENED (Stage A and Stage B) |
| 212 | 12 `Kunlun/06_Differentiation.md` | FULL | 421 | ✅ OPENED |
| 213 | 13 `Kunlun/04_Phase_04_Ordinary_Life.md` | 1–414 | 414 | ✅ OPENED, **last of the pass files** (Gate 3) |
| 214 | 14 `Kunlun/.t8_Step7_sweeps.md` | FULL | 986 | ✅ OPENED; hits read in context in my files |
| 215 | off-list, allowed | `04_Phase_03_Surface_and_Texture.md` L151–152, L352 | 3 | ✅ OPENED (cited by `06` row 69 and Phase 10 row 101) |

**Sheet validation** (`QA_Gates_Full_Text_Quick_Reference.md` as it stands 2026-12-02; every line used, against the cited source; compared by
reading side by side, since no diff tool is admitted; the live source governs):

| # | Sheet line | Cited source, line | Result |
|---|---|---|---|
| SV-201 | L3–5: copied from `04` Parts I–II, L96–L419; Part I at L96, Part II at L288, Part III at L423 | `04` L96, L288, L419–423 | MATCHES at L96, L288, L419; L423 NOT CHECKABLE (outside the span; L421 is the separator, consistent) |
| SV-202 | L4: LAW 0 line at `04` L5–8; governing test at L84–92 | `04` L5–8, L84–92 | NOT CHECKABLE (outside the admitted span); the governing test is not used beyond the datasheet's copy |
| SV-203 | L36–42 Gate 0 | `04` L102–108 | MATCHES, word for word (offset 66) |
| SV-204 | L44–59 Gate 1 | `04` L110–125 | MATCHES |
| SV-205 | L61–66 Gate 2 | `04` L127–132 | MATCHES |
| SV-206 | L68–75 Gate 3 | `04` L134–141 | MATCHES |
| SV-207 | L77–82 Gate 4 | `04` L143–148 | MATCHES |
| SV-208 | L84–88 Gate 5 | `04` L150–154 | MATCHES |
| SV-209 | L90–146 Gate 6 (L101, the in-run substitutes) | `04` L156–212 (L167) | MATCHES, including the `DR-142` item 2 wording at L101 = L167 |
| SV-210 | L153 Gate 8 | `04` L219 | MATCHES |
| SV-211 | L155–175 Gate 9 | `04` L221–241 | MATCHES |
| SV-212 | L186–218 Gate 11 | `04` L252–284 | MATCHES |
| SV-213 | L233–274 Gate C | `04` L299–340 | MATCHES |
| SV-214 | L276–291 Gate F | `04` L342–357 | MATCHES |
| SV-215 | L293–321 Gate I | `04` L359–387 | MATCHES |
| SV-216 | L323–337 Gate P | `04` L389–403 | MATCHES |
| SV-217 | L339–353 Gate G | `04` L405–419 | MATCHES |
| SV-218 | L361, L364: runbook Step 7's rules "copied word for word from L2941–L2944" | runbook L2941–2944 | L364 = L2942: MATCHES. The sheet's copies of L2941 (its L363, cut from the list) and of L2944 (past L365) are outside the admitted span: NOT CHECKABLE; the live L2941 and L2944 were read and used directly |
| SV-219 | L101's citations: `DR-142` item 2, `DR-136` item 6, `DR-137` item 10; `Run_Modes_Warm_and_Cold.md` L127 | rulings log; `Run_Modes` (no path) | NOT CHECKABLE: multi-city rulings rows: checked by the orchestrator; `Run_Modes` has no path given |

**Datasheet rows against live sources** (the live source governs; recorded, never corrected):

| # | DS line | Live source | Result |
|---|---|---|---|
| DD-201 | `Step_7.md` L15: Gate 6 in-run "within-location duplicates only + Part III.4 substitutes" | `04` L167 | **DIFFERS (dated):** live text runs substitutes 3 and 4 only, substitute 1 after the pass, substitute 2 at the terminal check |
| DD-202 | `Step_7.md` L9–25, the other one-line gate summaries | `04` L102–419 | MATCHES in substance |
| DD-203 | `Step_7.md` L31: Kunlun's extent at `Extent_and_Density_Per_City.md` L627 ("note L631") | extent L627 | MATCHES (148,497 · 15 · 21); L631 NOT CHECKABLE (not on the list) |
| DD-204 | `Step_7.md` L31–32: the figure "recorded in `Step_0.md` and `Step_1_and_2.md`" | `05` L154 (§1 row 96), L299 (§6 row 11) | **DIFFERS:** those datasheets carry 13.5 / 19.3 km² on the pre-`DR-90` total (carried by Step 5) |
| DD-205 | `Step_7.md` L32–33: check the spec's own stated area | spec, not on the list | NOT CHECKABLE (REQ-202) |
| DD-206 | `Step_7.md` L33–35: Gate F to verify `Step_-1.md`'s excluded-section boundaries through Step 4 | `Step_-1.md`, not on the list | NOT CHECKABLE (REQ-203) |
| DD-207 | `Phase_7.md` L22: §22 "Mandate 26.8% / Free 44.6%" | rulings L2100 (`DR-147` item 1): 26.2% / 43.6% | **DIFFERS (stale base):** 33,054 ÷ 123,449 = 26.8%, the pre-recount halves over the earlier total; carried as `05` §6 row 73 |
| DD-208 | `Phase_7.md` L24: 38,883 mandated, 37.5% of the distinctive tier | Phase 4 L325 (row 161); rulings L2100 | MATCHES (38,883 ÷ 148,497 = 26.18%) |
| DD-209 | `Phase_7.md` L31: "current Census I is 0 humans / 148,497 robots" | extent L627 | MATCHES |
| DD-210 | `Phase_7.md` L38: "robot maintenance and coolant/siligel production expand into the space" | Phase 4 L206, L215 (rows 88, 97: siligel by shipment, provisional; sustenance handling at a flat rate) | **DIFFERS in sense:** the burden model is marked superseded at `05` L370 (§6 row 82, carried) |
| DD-211 | `Phase_7.md` L40: Residents 123,449; 12.3% | the row's own note (pre-`DR-68`) | MATCHES its own dating |

## Gate verdicts

| Gate | Verdict | One line |
|---|---|---|
| 0 | **FAIL** | `06` keeps Q-6, split S-1 and hand-off 101 open after REQ-4 was answered in the same file (E-207); Phase 4 row 185 and Phase 10 L756 make self-claims their own rows contradict (counted at E-202, E-205) |
| 1 | **PASS** | Every applicable section answered; instruments verified on known cases; the vocabulary sweep is case-sensitive, so its zeros miss capitalized forms (REQ-201) |
| 2 | **FAIL** | Phase 10 row 275 calls the keepers "a scoped minority", while Phase 9 row 9 sizes their two sectors at 77,766, 52.4% of residents (E-208) |
| 3 | **FAIL** | Reading Ordinary Life last finds five wording contradictions (E-201 to E-205) and one false "silent" claim in Step 5 Stage B (E-206) |
| 4 | **PASS** | Run against a generic wintering plateau station; weakest under the swap: membership by wintering (Phase 9 row 54; Phase 10 row 412) |
| 5 | **FLAG** | Flows coherent with the industry sheet; the Ice Pit's discards go into the ice the city cores, and where they arrive is unwritten (Q-204) |
| 6 | **FLAG** | Within-location half: six candidate institution pairs named twice in the catalog; and Phase 10's axis wording is one of Phase 3's three axis wordings (Q-202, Q-203). Substitutes recorded correctly |
| 7 | NOT RUN | Not this sub-unit's gate |
| 8 | **PASS** | Standout recorded at `05` §7: the human split, on tier-1 legs; this reader concurs |
| 9 | **FLAG** | Second run fires: membership by wintering is written only one way; no exit, lapse or re-entry is written (Q-201; RF-202) |
| 10 | NOT RUN | The Review Panel is Step 8 |
| 11 | **FAIL** | Two city-wide singular rooms in Phase 10 are installation-scale (the Muster Room; the Link Point) for 148,497 residents (E-209, E-210). Weakest gate; cleared items listed |
| C | **FAIL** | At the source, `06` row 69's §3 cell takes one of three provisional wordings at Phase 3 L151–152 (E-211). Shared constants and rulings otherwise verified |
| F | **PASS** | Type, band, status and temporal frame held; the band problem is counted once at Gate 11; `Step_-1.md`'s boundaries not checkable (REQ-203) |
| I | **PASS** | Phase 9's own tags give Inflected 28 · Inherited 15 · Emergent 3; no parent-determined variant invented |
| P | N/A | Runs on a parent's pass; this city has no written children |
| G | **PASS** | At least three independent generators; full profiles; nine conflicts mined; nulls recorded; deficits researched after the profile |

## Gate by gate

### Gate 0 — Does the completion claim match the file?

*Question (sheet L36–42 = `04` L102–108):* reconcile each claim against the file, and the file's own open questions against what has been
resolved; check the target, never the claim. *Checked:* each file's status line, its own open questions and its forward references to Step 7.

```
06 L185 (row 69): | 69 | Axis | **the city is its own weather** (PROVISIONAL; wording DEC-1317). ... supplied by the orchestrator on 2026-12-02 in answer to REQ-4
06 L344 (REQ-4): **Answered 2026-12-02:** the orchestrator supplied Phase 3's own axis row (L151–152: the city is its own weather; wording DEC-1317), which fills §3's Axis cell.
06 L318 (Q-6): Phase 3's own axis row is outside this unit's list. Insert A's and C's candidate (...), or wait for the phase's own wording?
06 L401 (S-1): Written: **Pending Phase 3's own axis row**; the candidate travels as a note with REQ-4
06 L296 (HF 101): Gate 3: fill or check the §3 Axis cell from Phase 3's own differentiation-axis row before the insert (REQ-4)
P4 L370 (row 185): this phase never writes the made night as settled to one night (rows 83, 170; Q-2)
P4 L256 (row 119): so **the city dreams on schedule, all at once, each alone.**
P10 L756: **No contradiction with Phases 1 to 9 was found.** (all)
```

| # | Claim | Target | Result |
|--:|---|---|---|
| 216 | Every file: "PROPOSED; not declared complete" (P4 L12, P9 L12, P10 L12, `05` L7 and L637, `06` L12) | content | Consistent: no file declares itself complete |
| 217 | `06` Q-6, S-1, HF 101 open | REQ-4 answered in the same file; row 69 filled | **FAIL** (E-207): the file's own open list lags its own answer |
| 218 | P4 row 185: never writes one night as settled | P4 row 119 | **False** on its own file; counted at E-202 |
| 219 | P10 L756: no contradiction with Phases 1 to 9 | P10 rows 140, 485 against P4 rows 131, 142 | **False** on the wording; counted at E-205 |
| 220 | `05` RF-13 (Borrowed Form unneeded; "for Step 7 to confirm") | P4 L102 (row 19), P9 L129 (S-3), P10 L142 (row 45) | **Confirmed** for these files: nothing borrowed |
| 221 | `05` Stage A REQ-3 and Stage B REQ-5 (Phase 10 rows 102–444 for Gate 6) | on this list | Met here (Gate 6) |

**Verdict: FAIL** (E-207). Gate 0 outward (tracker scope words) cannot be run: no tracker is on this list.

### Gate 1 — Coverage

*Question (sheet L44–59):* each applicable phase answered, not gestured at; verify the scan before trusting any zero; paste raw counts.
*Checked:* each file's required sections; each sweep block against a known case.

| # | File | Required parts | Answered? |
|--:|---|---|---|
| 222 | Phase 4 | MUST OPEN, A–E, the free share, band, axis, backward check, T3 | yes (L64–75, L179–315, L316–333, L335–350, L352–357, L359–379, L387–402) |
| 223 | Phase 9 | lens, A–D, swap test, axis, backward check, T3 | yes (L163–376, L401–416); blanks state their reasons |
| 224 | Phase 10 | B2, B3, C (1)–(4), events, figures, nulls, D, band, axis, check | yes (L197–756) |
| 225 | Step 5 | Stage A (carry, across, close-pass, zodiac, symbol backstop, docket, translation, strongest finding); Stage B | yes (`05` L52–625, L629–1069) |
| 226 | Step 6 | no-sibling statement, substitutes 3 and 4, substitutes 1 and 2 recorded, ten rows | yes (`06` L83–272) |

**Instrument verification** (each sweep block against a case known to contain a hit):

| # | Sweep | Known case | Found? | Standing of a zero in my files |
|--:|---|---|---|---|
| 227 | Station-builder (§1) | P9 L168 names the operator in a statement of the law | **yes**, listed | trusted |
| 228 | Generator vocabulary (§2) | spine L139 ("**GRUDGING TOLERANCE — stillness outdoors.**", capitals only); `06` L163 ("Deficit address", capital D) | **no**: neither is listed, while spine L138 and `06` L157 (lower case) are | **not trusted for capitalized forms**: the scan is case-sensitive (REQ-201) |
| 229 | American English (§3) | hits in Step 3 bundles ("fibre", "centre", "organisation") | yes | trusted; my own reading of the five files found none |
| 230 | Other-location names (§4) | Step 3 Bundle 1 L125, a line the station-builder block shows carries another location's name | yes | trusted; my reading found only relations from Kunlun's own lines |
| 231 | National tower's name (§5) | none shown | **not verifiable** from the output | my full reading of the five files found no instance (by reading, not search) |

Station-builder block, my files' hits:
```
raw output, excerpted (269 lines omitted: hits in files outside this sub-unit)
04_Phase_09_Populations.md:168: | 2 | **Not origin.** Founders come from the Founding Register only (`DR-19`): the launch neighbor's community's stock and the top-tier stock, on relation and geography (Step 1 rows 15–16), never the real station's opera
04_Phase_10_Catalog.md:761: observatory's findings; the real station's history and operator; the pick names; the faith, holiday, dish, drink, music, dress, game
05_Reconciliation.md:406: | 10 | Ph2 row 82 | the divergence operator as the subject of a place claim | B1 10 | A 9 · B 110 · C 209 |
05_Reconciliation.md:746: | 28 | CU L34, L98 (the real station's builder, its year and age, as the city's start) | GPS law (`DR-19`); `DR-16`; P9 row 2 | Differs | The builder is a coordinate only; site history is not an input; out of frame as a 
05_Reconciliation.md:869: | 128 | **The station's builder, dates, and a census operation as an event:** CU L34, L98 (builder, year, age at the treaty); CU L266 | `DR-19`; `DR-16` (histories after the ULM); census operations are not events | A · B
05_Reconciliation.md:887: | 137 | CU L34, L98 | The real station's builder is a coordinate only (`DR-19`) | Strike the builder, its year and its age as a cause; keep the inherited infrastructure | High | A D-4 · C 205 |
05_Reconciliation.md:997: | Row 28, docket 137 | The station's builder, year and age (CU L34, L98) as a docket row: a coordinate only | C | A (R3, site history), B (R3) |
05_Reconciliation.md:1067: | 25 | CU L98's builder and age | A: out of frame (site history) · B: out of frame as a vision line only · C: a docket row | Out of frame, and a docket row (137) | Union; B (a) in Round 3 |
TOTAL 277 lines
```
*Each hit read in context:* P9 L168 restates `DR-19` for founders (a denial that the operator founded anything, naming no one and explaining
no cultural form: not a violation on my reading; Q-205 asks whether a restatement counts); P10 L761 lists the operator among things shed;
`05` L406 is a false hit ("divergence operator"); `05` L746–1067 are the pass's own corrections striking a read-last file's builder lines.
**No assertion or denial explaining a form by the station's builder is found in my files.** P4 and `06`: zero, trusted (row 227).

Generator-vocabulary block, my files' hits:
```
raw output, excerpted (612 lines omitted: hits in files outside this sub-unit)
04_Phase_04_Ordinary_Life.md:71:freedom margin
04_Phase_04_Ordinary_Life.md:92:standing cost
04_Phase_04_Ordinary_Life.md:92:unbooked
04_Phase_04_Ordinary_Life.md:135:freedom margin
04_Phase_04_Ordinary_Life.md:151:freedom margin
04_Phase_04_Ordinary_Life.md:239:unbooked
04_Phase_04_Ordinary_Life.md:305:unbooked
04_Phase_04_Ordinary_Life.md:328:freedom margin
04_Phase_04_Ordinary_Life.md:331:freedom margin
04_Phase_04_Ordinary_Life.md:367:unbooked
04_Phase_04_Ordinary_Life.md:376:operating system
04_Phase_04_Ordinary_Life.md:409:unbooked
04_Phase_04_Ordinary_Life.md:458:freedom margin
04_Phase_04_Ordinary_Life.md:505:unbooked
04_Phase_04_Ordinary_Life.md:512:freedom margin
04_Phase_09_Populations.md:148:unbooked
04_Phase_09_Populations.md:225:unbooked
04_Phase_09_Populations.md:255:unbooked
04_Phase_09_Populations.md:311:unbooked
04_Phase_09_Populations.md:384:standing cost
04_Phase_09_Populations.md:394:operating system
04_Phase_09_Populations.md:522:unbooked
04_Phase_10_Catalog.md:244:unbooked
04_Phase_10_Catalog.md:476:unbooked
04_Phase_10_Catalog.md:753:operating system
04_Phase_10_Catalog.md:869:unbooked
05_Reconciliation.md:64:standing cost
05_Reconciliation.md:207:generator
05_Reconciliation.md:368:capability
05_Reconciliation.md:397:standing cost
05_Reconciliation.md:409:standing cost
05_Reconciliation.md:411:operating system
05_Reconciliation.md:416:freedom margin
05_Reconciliation.md:418:unbooked
05_Reconciliation.md:425:capability
05_Reconciliation.md:427:signature instance
05_Reconciliation.md:430:operating system
05_Reconciliation.md:519:generator
06_Differentiation.md:125:generator
06_Differentiation.md:127:generator
06_Differentiation.md:128:generator
06_Differentiation.md:140:generator
06_Differentiation.md:142:generator
06_Differentiation.md:142:standing cost
06_Differentiation.md:157:deficit address
06_Differentiation.md:408:generator
TOTAL 658 hits
```
*Read in context (inside my spans; P4 L458, L505, L512, P9 L522 and P10 L869 lie outside the admitted spans and were not read):* method or
citation lines, not defects: P4 L71, L92, L135, L151, L367, L376, L409; P9 L148, L311, L384, L394; P10 L753; every `05` and `06` hit (the
reconciliation rows, the §8 translation table itself, and the Step 6 method tables). **Ledger vocabulary inside a place claim** (the class
`05` §8 row 22 already records, RF-14 there, not adopted): P4 L239 (row 111), P4 L305 (row 149, **new**), P4 L328–331 (rows 164, 167; the
labor section), P9 L225 (row 38, **new**), P9 L255 (row 58, **new**), P10 L244 (row 81, **new**), P10 L476 (row 280, **new**). Handed to Q4
with the word-boundary sweep (HF-201). **Verdict: PASS** (coverage answered; instrument defect recorded as REQ-201, not a pass defect).

### Gate 2 — General population

*Question (sheet L61–66):* per `00b`, check every finding; highest risk: dress, first impressions, music, visitor experience, per-population culture.

```
P9 L185 (row 9): | 9 | **The keepers of instruments and records** (astronomy, read broadly; ice-core science) | about 62,213 (41.9%) and about 15,553 (10.5%); ...
P10 L471 (row 275): | 275 | the keeper of instruments and records | A73 · B263 | A scoped minority who dresses to go *in* to work and rests in the warm; ...
P9 L220 (row 33): The ordinary resident is drawn from upkeep and the warm room, never from the observatory (Phase 4 row 190; `00b` L223).
P4 L184 (row 77): The astronomy sector itself is read broadly (instrument care, data, records), never as everyone at the eyepiece
hand-check: 62,213 + 15,553 = 77,766; 77,766 ÷ 148,497 = 0.5237
```

| # | Category | Where | Result |
|--:|---|---|---|
| 232 | Dress | P4 row 81; P10 row 186 | general (every resident, every door); styles held |
| 233 | First impressions; visitor | P10 rows 344, 349, 360–365; P9 rows 20, 43 | general and robots only |
| 234 | Music | held everywhere (`DR-140`) | consistent |
| 235 | Per-population culture | P9 §B | the ordinary resident drawn from upkeep and the warm room |
| 236 | The keepers' size | P9 row 9 against P10 row 275 | **FAIL** (E-208): the keepers' two sectors are 52.4% of residents; "minority" is arithmetic, and wrong. P9 rows 33 and 85 hold only because P4 row 77 reads the sectors broadly; that basis is not stated beside them (RF-201) |

**Verdict: FAIL** (E-208).

### Gate 3 — Internal contradiction (Ordinary Life read last)

*Question (sheet L68–75):* read Ordinary Life last and check every other phase against it; this gate closes Phase 4's contradiction role.
*Checked:* Phase 4's own detector (row 208, L413), Phase 9's (row 100, L427), Phase 10's (row 514, L788) and `05`'s Step 7 hand-offs (L497–500)
against P9, P10, `05`, `06` and P4 itself.

```
P4 L413 (row 208): ... the commonest day is upkeep, never a day organized around observing (rows 77, 128); ... siligel arrives by shipment, provisionally (row 88); ...
P4 L229 (row 106): | 106 | **Upkeep is the commonest work.** About 3 in 10 residents are in the baseline (44,809).
P10 L459 (row 263): | 263 | **the upkeep hand** (the commonest figure) | ... About 3 in 10 residents (44,809, ...
P4 L201 (row 83): **Whether the city keeps one night or several by coordination is not settled** (am. row 129; ...
P10 L549 (row 348): | 348 | **the city dreaming on schedule** | A125 · B2 Pisces | Each resident dreaming while she charges, alone, on schedule (E5 L452–456) | candidate |
P10 L665 (row 446): | 446 | a meal, kitchen or food labor | A199 · B null 2 | robots do not eat | rC 546 |
P10 L383 (row 192): | 192 | **siligel** | A38 | Shipped in; energy first, repair second; processed as heat, so eating is warming | candidate; class and taste held |
P4 L293 (row 142): | 142 | **The scale of the outside: one road, one gate.** Every written route in runs along Hwy 37 through the one neighbor
P10 L326 (row 140): | 140 | **Road's End** | ... | Where Hwy 37 meets the city, on each side (two edges): ...
P4 L275 (row 129): Half her sector's work is booked as work the country needs (watching near-Earth space for a large orbital population, L2294–2299; focus TENTATIVE, L2301); half is the city's own
05 L829 (Stage B row 100): **No:** SA §1 row 3 carries the focus as TENTATIVE without content; the record and findings are reserved (P3 L360–361)
```

| # | Detector line | Broken by | Result |
|--:|---|---|---|
| 237 | "commonest" (P4 rows 106, 128, 208) | P4's own row 77 and P9 rows 8–9: astronomy 62,213 against upkeep 44,809 | **FAIL** (E-201); the superlative also in P10 rows 263, 498 |
| 238 | one night or several, unsettled (P4 rows 83, 170) | P4 row 119; P10 rows 78, 348 | **FAIL** (E-202) |
| 239 | no meal; siligel is food (P4 rows 87–88, 108) | P10 row 446's reason against P10 row 192 and `06` row 80 ("eating is warming") | **FAIL** (E-203) |
| 240 | siligel by shipment, provisional (P4 rows 88, 208) | P9 row 33 ("takes siligel shipped in"); P10 row 192 ("Shipped in", candidate) | **FAIL** (E-204) |
| 241 | one road, one gate (P4 rows 131, 142, L79) | P10 rows 140, 485 (two edges); spine L227 (between two direct neighbors); `05` L121 (wording to conform) | **FAIL** (E-205), Phase 4 the side to correct |
| 242 | the observatory's focus | P4 row 129 carries it from §22; `05` Stage B rows 60, 100 and Q-4 call the pass silent | **FAIL** (E-206) |
| 243 | no living human; no stock as a population; no believer share; no rank by Gen or by darks; senses never an identity marker; made-here provisional (P9 row 100) | P10 rows 297, 339, 342, 343, 445; `05`; `06` | consistent |
| 244 | no working name settled; nothing sited; no person named; no form for a held row; no burial form (P10 row 514) | `05` L624 (a working name not carried); `05` §4 row 3 (held); `06` | consistent |
| 245 | "Charging a cold cell below freezing does permanent damage" (P4 row 83) against "no rate or temperature written" in the same row | — | **FLAG**, already filed (B2 Q-6 via `05` L135); not re-asked |
| 246 | firn about −58 °C at 10 m (P10 row 136; `06` row 38) against a core store at about −50 °C below the snow (P10 rows 175, 214) | — | **FLAG**, carried (`05` L142, L179): if the store is held warmer than its surroundings, the free half of the axis is contradicted there |
| 247 | P9 row 35 "corrected by the cold" | P4 row 115 (the wrong hour unpunished) | consistent: P9 row 35 already scopes the cold's correction to the crossing customs and names the clock as taught |

**Verdict: FAIL** (E-201 to E-206). Phase 4 closes here: nothing in it is left pending later phases.

### Gate 4 — Swap test

*Question (sheet L77–82):* would each finding survive on a comparable location? Pick the partner most likely to survive; never another
city of the nation; record the weakest. *Partner:* a generic wintering station on a high polar plateau (a real-world comparable of the same type).

| # | Finding | Survives the swap? | What keeps it local |
|--:|---|---|---|
| 248 | The human split (`05` §7) | **No:** humans live at real stations | lethality to a human body, the dead of a node period, a standard the robots set (`DR-147` to `DR-149`) |
| 249 | Warm charging hour (P4 row 178) | **Largely:** crews sleep warm at clock-set hours in polar night | every rest of the year warm (no month above −34 °C); a charge, not sleep |
| 250 | Warm to rest, cold to keep (P10 row 493) | **Largely:** stations have warm quarters and cold stores | no kitchen and no meal; keepers dress to go *in* |
| 251 | **Membership by wintering** (P9 rows 43, 54; P10 row 412) | **Yes, almost unchanged:** winter-over crews are the real stations' own inside/outside line | only an absence (nobody posted or rotated, `05` RF-7) and no senescence |
| 252 | Hearing lean (P9 row 46) | partly | the need (a silent outdoors; moving firn), provisional on AS-5 |

**Weakest under the swap: membership by wintering** (row 251), which also is Gate 6's best partial cover (`04` L176–182): a default would show
first there. **Verdict: PASS.**

### Gate 5 — Cross-location consistency

*Question (sheet L84–88):* flows coherent against canon such as the Division of Industry; shared-environment consequences; new things cross-referenced.

```
Phase_7 DS L31: ... = 100% with no commercial, education, food, or manufacturing at all. Mitigating: 0 humans / 123,449 robots — a robot-only population's needs differ.
P10 L328 (row 142): | 142 | **the Ice Pit** | A18 · B42 | Where what the return haul does not take goes into the ice | candidate |
P10 L362 (row 176): | 176 | **the Drill Site** | A2 · B72 | The ice-core drill site on very old, deep ice; its old boreholes kept and read for the ice's temperature |
P10 L636 (row 427): | 427 | **the lifting season** ... | The great lift; buildings raised; the ice moving about 10 cm a year | candidate |
```

| # | Check | Result |
|--:|---|---|
| 253 | Exports (records, cores as matter, contact; chambers made at the outpost outside the edge) | coherent with the industry sheet's sectors (P10 rows 143, 236, 460, 485) |
| 254 | Imports (hauls, spares, siligel provisional) | coherent; the sheet's "production" line is the superseded model (DD-210) |
| 255 | Emitted (light, heat, haze) | written to land in the observing layer (P10 rows 147–149, 384; `05` §1 row 16) |
| 256 | **Discarded into the ice** (P10 row 142) | **arrival unwritten:** the ice moves (row 427) and is the ice the city cores (row 176); not cross-referenced |
| 257 | New categories | working names, marked for the developer (P10 L278) |

**Verdict: FLAG** (Q-204).

### Gate 6 — Duplicate institutions (within-location half only)

*Question (sheet L90–101):* does this pass name two institutions that are the same institution twice? Against-siblings half TERMINAL, not run.

| # | Pair or cluster | Lines | Result |
|--:|---|---|---|
| 258 | the Charging Rooms (102) and the Warm Rooms (103) | P10 L288–289; P4 L207 (row 89: "residents rest and charge side by side") | one institution on Phase 4's own reading; already filed (DEC-1654) |
| 259 | the Hub's care room, set-down room, spares desk, siligel and coolant counter (109) against the Care Rooms (111), the Cold Doors (123), the Spares Store (115), the Gel Store's draw point (113) | P10 L295–309 | each part named twice; the Hub reads as their front counters, or the city has two of each |
| 260 | the Record Vault holds "the cores" (169); the Core Rooms hold the core store (175) | P10 L355, L361 | one store or two |
| 261 | the Relay Room, "the city's one line upward" (161), and the Line's Landing, "where the city's line upward begins" (166) | P10 L347, L352 | one place or two |
| 262 | arrivals told the clock at Road's End (140) and at the Arrivals House (110); arrivals report at the Hub (109) | P10 L295–296, L326 | one reception or three |
| 263 | the Muster Room, "the one warm room everyone goes to" (114), and the Big Hall, "the one largest warm hall" (104) | P10 L290, L300 | see also Gate 11 |
| 264 | Phase 10's axis "WARM TO REST, COLD TO KEEP" (row 493) and Phase 3's reader-A axis wording "Warm to rest, cold to keep" | P10 L732; P3 L151–152 | two phase axes may carry one wording (RF-203; Q-203) |
| 265 | the node-period communications post and the relay | `05` L213 (§3 row 8) | two periods, not two institutions: no duplicate |
| 266 | Substitutes | `06` L83–149: 3 and 4 run and said; 1 deferred; 2 not run | as `04` L167 requires |

All pairs in rows 258–263 are candidates the catalog keeps at the finer split by its own rule (P10 L282, Q-14 there), so nothing is
adopted twice yet. **Verdict: FLAG** (Q-202, Q-203).

### Gate 8 — Standout recorded

*Question (sheet L153):* name the single strongest thing the pass produced, and why. *Checked:* `05` L439–485 and Stage B L690–715.

```
05 L445–448: One property of the site, an altitude and cold lethal to a human body while the altitude costs a robot's body nothing, produces both halves of the city's relation to humankind: it stops every living human at the city's edge, and it holds inside that edge the dead of the only humans who ever lived there, the node period's, to whom the city's robots owe a burial by their own standard.
```
Recorded, with tier-1 legs (`DR-147` items 2(b)–(d); `DR-148` items 2–3; `DR-149`), its one exposed leg named (an absence), and Stage B's
verdict (supported at the resident scale, silent at the visitor scale). It is the least exposed finding under Step 6 too (`06` row 37) and
fails Gate 4's swap (row 248). This reader concurs. **Verdict: PASS.**

### Gate 9 — Asymmetry (second run, on mechanisms this pass wrote)

*Question (sheet L155–175):* for every threshold, verdict, admission or status change: does the file write both ways; what happens to the
one decided against; is there a route back?

| # | Mechanism | Decided against | Written both ways? | Route back |
|--:|---|---|---|---|
| 267 | **Membership by wintering** (P9 rows 43, 54; P10 row 412) | the light-month visitor who leaves; the newcomer of the last light season; the robot held against her plan | **in only:** how one becomes a member is written; **no line writes whether membership lapses when a wintered member leaves, whether she re-qualifies on return, or whether the held robot may leave at the reopening** (P9 row 32: leavers "unknown, not absent") | the visitor's route in is written (stay through one closure); the way out is not | 
| 268 | The fetch (P9 row 60; P4 rows 107, 146) | the robot run low at the hour of rest | yes (P4 row 146) | who fetches held (`DR-137` item 11) |
| 269 | Placement in a sector (P4 rows 133, 148; P9 rows 44, 62) | the resident outside every sector | yes | none written; perceived in-pass (P9 row 86 (f)) |
| 270 | Booking as national need (P4 row 161; P9 rows 38, 58) | the unbooked halves | yes: the booked half has a claimant who could close it | open (`05` §1 row 5) |
| 271 | The ban on human presence (P9 rows 66–68) | every human | yes | none, by physics (earned) |
| 272 | Lean-winter shedding (P4 row 101; P10 rows 422–423) | the record's night | yes | none: "a missed night, never given back", perceived |
| 273 | The symbol determination (P10 rows 100–101) | the rival members | yes | Step 5 backstop; "open: Air or Wood" fallback |
| 274 | The strongest-finding pick (`05` §7) | the named axis | yes | Stage B checked both legs |

The second run **fires** on row 267: a membership mechanism written from the favorable side only (`04` L237–241's shape). Nothing may be
invented; the record is the absence itself. **Verdict: FLAG** (Q-201; RF-202).

### Gate 11 — Plausibility (the weakest gate on the list, reported as such)

*Question (sheet L186–218):* would a person do this, at this cost, for this reason, and whose behavior is described? Divide population by area.

```
L603: | City | Subnet | Census I | @10k | @7k | Site |
L627: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
```
*(The sweep's §6 block, whole.)* Hand-checked against the extent row as I read it: 9,899.8 and 7,071.3. **The division cannot test the texture**:
the area was constructed from the population at assumed densities (spine L437–439), so the scale question carries the gate.

```
P10 L300 (row 114): | 114 | **the Muster Room** | B14 | The one warm room everyone goes to if warmth fails, beside the Reserve | candidate (conditional: the Reserve's form) |
P10 L350 (row 164): | 164 | **the Link Point** | B63 | The one place a resident sends and receives outward messages through the relay | candidate (low) |
P10 L289 (row 103): Many warm rooms, each the commons of those near it: ... never one room at the city's scale
```

| # | Finding | Result |
|--:|---|---|
| 275 | the Muster Room: one room for "everyone" in a warmth failure, at 148,497 residents | **FLAGGED → FAIL** (E-209): an installation-scale muster point asserted of a Band 4 city; the catalog's own warm-room rule (row 103) already refuses one room at the city's scale |
| 276 | the Link Point: "the one place" every resident messages through | **FAIL** (E-210), same scale error |
| 277 | Hub, Arrivals House, Key Desk, Watch Room (singulars) | cleared at their scope (arrivals, keepers, one control room); counts unwritten |
| 278 | warm rest at the clock's hour | cleared: priced against monthly means of −34.9 to −64.2 °C and national charging canon |
| 279 | carers 1,856; sustenance 483 | cleared: hand-checked at the flat national rate |
| 280 | the deposit, 6–8 cm a year | cleared: hand-checked; upper end on a comparable (`05` Q-1) |
| 281 | the fetch; the closure membership | cleared at trade and season scale |
| 282 | a walked city with no vehicle written, about 15–21 km² | cleared only as a null ("none written"), not as a claim; distances wait for a layout |

**Verdict: FAIL** (E-209, E-210). What it cleared is listed so a later external catch can be checked against it.

### Gate C — Canon check, federated

*Question (sheet L233–274):* the four-question check run; negatives named by path; canon checked at the source; shared constants at the
source; rulings' applied lists; rank order; binding matters reserved; files opened recorded.

| # | Check | Evidence | Result |
|--:|---|---|---|
| 283 | Files opened | each of my files has a "Canon opened" table naming files and spans | yes |
| 284 | Negatives | "opened and empty" results are full reads, not searches (P4 L72–74; P9 L69; P10 L68) | named |
| 285 | Census I, 148,497, 0 humans | extent L627; `Phase_7.md` L31; rulings L2100 | verified at source |
| 286 | Polar night ~131 days; midnight sun ~133; 264 and 101 | spine L121–123; hand-computed | verified |
| 287 | §22: 26.2% mandated, 43.6% free (`DR-147` item 1) | rulings L2100; P4 rows 161–163; P9 row 80; `05` §1 row 1 | applied; lagging files: `Phase_7.md` L22, L25 and spine rows 13, 16, 19 / CF-4, **lag by the ruling's own schedule** ("no ... datasheet ... is edited mid-run", L2101), recorded as the gate asks |
| 288 | `DR-148` item 3, `DEC-1202`: altitude-medical held | P9 row 14; P10 rows 182, 340 | applied |
| 289 | `DR-149`: no monument, rite or form | P9 rows 27, 52, 72; P10 rows 178, 261, 386, 439, 454 | applied |
| 290 | `DR-94` item 3: 24 rows | P9 row 16; `05` §1 row 47 | applied |
| 291 | **Project canon at the source, not the last pass:** `06` row 69's §3 cell | P3 L151–152 (opened): *"A wrote "Warm to rest, cold to keep", B "No weather, only the city", and C "The city is its own weather"."*, PROVISIONAL, Q-7 | **FAIL** (E-211): the cell writes one of three held wordings as the phase's axis |
| 292 | P10 row 101 cites P3 L352 ("nothing breathes") | P3 L352 (opened) | matches |
| 293 | Binding beyond the location | `06` Q-2 (method); `05` §3 row 25 (detector proposal) | routed |

**Verdict: FAIL** (E-211).

### Gate F — Frame integrity

| # | Check | Evidence | Result |
|--:|---|---|---|
| 294 | Type: Settlement | P9 row 6; P10 row 492 | answered as a Settlement |
| 295 | Band: 4 | P4 §7; P9 L17; P10 row 492 | declared; the installation-scale singulars are the one scale slip, counted at Gate 11 |
| 296 | Status: at its height | P10 L22 (later-era clauses unused); spine row 31 (pre-war first sentence only) | held |
| 297 | Temporal frame | the national tower by role only; no post-war Status; no histories or dates (`DR-16`) | held; `Step_-1.md`'s boundaries (DD-206) not checkable (REQ-203) |

**Verdict: PASS.**

### Gate I — Inheritance classification

Phase 9's own tags (P9 L280–324), mapped I → determined/inherited, Ad → inflected, E → originated: **Ad 28 · I 15 · E 3** (E: rows 54, 58, 71).
Originated : Inflected = 3 : 28, far under 3 : 1. The three originated rows went to Gate 6 (none is a duplicate). No local currency, price or
week (P4 rows 86, 108; P10 nulls 448, 476). The City Clock (P10 row 195) is a daily agreement about rest, not a calendar; the parent's
position on time is unwritten on this list. **Verdict: PASS.**

### Gate P — Parent reconciliation

**N/A:** this gate runs on a parent's pass; Kunlun has no written children.

### Gate G — Generator honesty

Spine §1 (L95–247): G2, G3, G4, G7 (provisional), G5, G8; independence stated (L97–105: G2 and G4 independent; G3 shares one root with G2,
counted once); each profiled in four quadrants before the comparison (§2, L251); nine conflicts run through the both-are-true test
(L275–317), two left open; nulls recorded (row 23, row 27; G6 "none is sited here", L89); deficits sent to Step 3 after the profile (rows
65–68); the Unrecognized Instrument after it (row 67). **Verdict: PASS.**

## Errata

*Each FAIL, with its source line and the corrected statement, PROPOSED. The pass's files are not edited.*

1. **E-201 (Gate 3).** P4 L229 (row 106) "**Upkeep is the commonest work.**"; P4 L274 (row 128) "the commonest day"; P4 L413 (row 208)
   "the commonest day is upkeep"; P10 L459 (row 263) "(the commonest figure)"; P10 L742 (row 498) "the commonest day is upkeep". *Proposed:*
   "about 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; never
   "upkeep is the largest sector" (`05` Q-2, L515).
2. **E-202 (Gates 3, 0).** P4 L256 (row 119) "the city dreams on schedule, all at once, each alone"; P10 L218 (row 78) and L549 (row 348)
   "the city dreaming on schedule"; P4 L370 (row 185) "this phase never writes the made night as settled to one night". *Proposed:* "each
   resident dreams alone while she charges, at the hour her clock sets (one night or several: unsettled, P4 Q-2)"; row 185's claim
   then true.
3. **E-203 (Gate 3).** P10 L665 (row 446) reason "robots do not eat", against P10 L383 (row 192) "eating is warming" and P4 L231 (row 108)
   siligel and coolant "are food and drink". *Proposed reason:* "no human population; siligel is shipped (provisional) and taken with no
   meal" (`05` L140); and P4 L205 (row 87) scopes its quotation: "Robots do not eat." in the food layer's sense (`11` L339).
4. **E-204 (Gate 3).** P9 L220 (row 33) "takes siligel shipped in"; P10 L383 (row 192) "Shipped in". *Proposed:* add "(provisional, frame
   AS-4)", as P4 L206 (row 88) and the detector at L413 have it.
5. **E-205 (Gates 3, 0).** P4 L293 (row 142) "**one road, one gate.** Every written route in runs along Hwy 37 through the one neighbor";
   P4 L277 (row 131); P4 L79 ("Hwy 37 as the one gate"). *Proposed:* "one road, Hwy 37, reaching the city from both ends; the launch came
   through the one neighbor" (P10 rows 140, 485; spine row 28; `05` §1 row 63, P5 Q-11 filed). P10 L756's "No contradiction with Phases 1
   to 9 was found" then holds.
6. **E-206 (Gate 3).** `05` L778 (Stage B row 60) "Silent in the pass"; `05` L829 (row 100) "SA §1 row 3 carries the focus as TENTATIVE
   without content"; `05` L959 (Q-4). *Proposed:* "carried at Phase 4 row 129 (L275) from §22 L2294–2301: half the keepers' work is booked
   as watching near-Earth space for a large orbital population, focus TENTATIVE (L2301); the culture file's lean agrees in content"; Q-4
   becomes "keep Phase 4 row 129's focus at TENTATIVE standing until §22's focus is settled?"
7. **E-207 (Gate 0).** `06` L318 (Q-6), L401 (S-1 "Written: Pending Phase 3's own axis row"), L296 (HF 101 "fill or check"). *Proposed:*
   Q-6 marked answered by REQ-4 (L344) except the wording check; S-1's written view updated; HF 101 reads "check" only (and see E-211).
8. **E-208 (Gate 2).** P10 L471 (row 275) "A scoped minority who dresses to go *in* to work". *Proposed:* "a scoped trade: its two sectors
   hold about 52 in 100 residents by headcount (77,766 of 148,497; raw §22 shares on flat national working values), read broadly
   (instrument care, data, records); those who dress to go in to the cold rooms are fewer, with no share written". P9 L393 (row 85) to
   state the 52.4% beside its arithmetic and the broad reading it rests on (P4 row 77).
9. **E-209 (Gate 11).** P10 L300 (row 114) "The one warm room everyone goes to if warmth fails". *Proposed:* "a warm room near each
   Reserve where those nearby go if warmth fails; count unwritten", in the form row 103 already uses.
10. **E-210 (Gate 11).** P10 L350 (row 164) "The one place a resident sends and receives outward messages through the relay". *Proposed:*
    "a place where residents send and receive outward messages through the relay; count unwritten".
11. **E-211 (Gate C).** `06` L185 and L189 (§3 Axis cell) "**the city is its own weather** (PROVISIONAL; wording DEC-1317)". *Proposed:*
    "held: three provisional wordings (P3 L151–152, Q-7; DEC-1317)", the narrowest cell, until the developer rules; and record that one
    of the three is Phase 10's axis wording (RF-203).

## HANDED FORWARD

| # | Target | Row |
|---|---|---|
| HF-201 | **Q4** | The word-boundary translation sweep (`05` §3 row 19): the five new ledger-vocabulary instances (P4 row 149; P9 rows 38, 58; P10 rows 81, 280) beside `05` §8 row 22; and a case-insensitive rerun of the vocabulary sweep (REQ-201) |
| HF-202 | **Q4** | Errata E-201 to E-211 into `07_QA_Gates.md`; Gate 3's two carried flags (row 245, row 246) |
| HF-203 | **Q4** | Q-205 (a restatement of the GPS law naming the operator only to deny it): decide once for all three sub-units |
| HF-204 | **Step 8** | The Review Panel: the strongest finding's absence leg (`05` §7); the Gate 9 fire (Q-201) as a likely Passer-Through objection; the keepers' 52.4% (RF-201) for the general-population positions |
| HF-205 | **Step 9** | Record the errata as PROPOSED corrections, never applied mid-run; DD-201, DD-204, DD-207, DD-210 with the after-run datasheet docket |
| HF-206 | **Terminal check** | Membership by wintering, the swap's weakest finding (row 251); the two phase axes sharing a wording (RF-203); Gate 6's against-siblings half |

## Questions for the developer (Q)

| Q | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-201 | Membership by wintering is written only one way (Phase 9 rows 43, 54). Does a wintered member who leaves stay of the city; does she re-qualify on return; may a robot held by the closure leave at the reopening? | Write nothing in-run; record the exit side as "not written" beside P9 rows 43 and 54, and answer after the run with the closure's length (REQ-5 there) |
| Q-202 | The catalog names several institutions twice (Gate 6 rows 259–263). Fold each pair into one row? | Yes, as parts of one institution: the Hub as the front counters of rows 111, 113, 115 and 123; one core store; the Relay Room and its landing as one place; one reception for arrivals; Charging and Warm Rooms one (answer DEC-1654 so) |
| Q-203 | Phase 10's axis wording is Phase 3's reader-A wording, one of the three Phase 3 holds (Q-7 there). Answer P3 Q-7 and P10 Q-8 together? | Yes, so the two phases do not end with one wording |
| Q-204 | Discards go into the ice (Phase 10 row 142), ice the city cores and that moves. Where may they go? | Hold the Ice Pit as a candidate; site it away from the Drill Site and the Clean Field once a layout exists, and cross-reference rows 142, 149, 176 |
| Q-205 | Phase 9 row 2 restates `DR-19` as "never the real station's operator". Does a restatement of the law count under the denial rule? | No, since it names no one and explains no form; prefer citing `DR-19` alone in the final form |

## Reserved findings (RF)

| RF | Reserved finding | Standing |
|---|---|---|
| RF-201 | The keepers' two sectors are a headcount majority (52.4%); the general-population discipline holds here only because the sectors are read broadly (P4 row 77), a basis Phase 9 does not state | recorded |
| RF-202 | A membership mechanism with no written way out: the second-pass shape `04` L237–241 predicts | not adopted; Q-201 |
| RF-203 | Phase 10's axis "WARM TO REST, COLD TO KEEP" is one of Phase 3's three held axis wordings (P3 L151–152) | recorded; Q-203 |

## Requests (REQ)

| REQ | To | Request |
|---|---|---|
| REQ-201 | Orchestrator, Q4 | Rerun the generator-vocabulary sweep case-insensitively; spine L139 and `06` L163 are the known misses |
| REQ-202 | Orchestrator | The spec's own stated area, if any (`Step_7.md` L32–33), for Gate 11 |
| REQ-203 | Orchestrator | `Step_-1.md`'s excluded-section boundaries (`Step_7.md` L33–35), for Gate F's temporal sweep |
| REQ-204 | Orchestrator | A known-case check for the national tower's name scan (§5's empty block) |

## PROOF

*Note: entry 7's PROOF block carries a positional line that names other locations, so it is placed first and followed by its EXEMPT line;
the other blocks follow in list order, so nothing follows the final QUOTE line.*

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
QUOTE: | 4 | Swap test | Would the finding survive unchanged on a comparable location? Pick the partner most likely to fail it | §Gate 4 |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md
LRANGE: 1-362,364-365
LINES: 364
L1: # QA Gates — Full Text Quick Reference (Step 7, 17 gates)
LMID: > protects** rather than how hard the panel was run, so **a low `unmet` count is not a soft panel** — it usually means the location's problems are absences it
LLAST: 
QUOTE: **Gate 0 outward also reads a tracker's scope words (*unattended*, *in the developer's absence*, *complete*) and its forward references (*Step N to confirm*) against the files, not only its completion marks.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2936-2977
LINES: 42
L1: # Step 7 — QA
LMID: > 2. **Verify by spot-check, not by re-reading the logic.** The wrong column survived four readings of the
LLAST: 
QUOTE: Verify the instrument before trusting any zero.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-422
LINES: 327
L1: # Part I — The carried gates
LMID: > faculty that produced the error. **Record what it flagged *and* what it cleared**, so a later external catch
LLAST: 
QUOTE: > **Divide the population by the area. That is the whole technique.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md
LRANGE: 1-20,22-46,48-54
LINES: 52
L1: # Kunlun — Datasheet · Phase 7 (Order)
LMID: | Why ice core is half, not zero | Corrected from an "under-argued as pure science" reading — Dome A holds some of the oldest ice on Earth; the half-split keeps the paleoclimate-for-its-own-sake portion free | `16_Per_City_Three_Tier_Run.md` §22 |
LLAST: counterculture derivation, sanction-proportionality pricing — this phase's actual content.
QUOTE: §22's own individual determination (Mandate 26.8% / Free 44.6%) ran later and is the governing figure, itself provisional (`16` register item 15, L3569: the developer is weighing two-thirds of each, 35.7% / 35.7%) — record this row only so the table's own 0.0% is not misread as current.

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
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md
LRANGE: 1-433
LINES: 433
L1: # Kunlun — ULM Step 4, Phase 9: populations
LMID: 
LLAST: sheet's missing line on the early deaths behind the ban (SV-9); datasheet L15 and L17 (DD-1, DD-2). *(A · B · C282–283.)*
QUOTE: **The general population is every resident robot** (rows 7, 33–35), and its ordinary member is drawn from upkeep and the warm room.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md
LRANGE: 1-790
LINES: 790
L1: # Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2
LMID: | 204 | the ring's handwritten log | B86 | Every movement in the Ring and every alarm, transcribed later | candidate (conditional) | rA 72 · rB 146 · rC 302 |
LLAST: | 516 | **After the run** | The character file's outpost partner (Q-3); the datasheet's L12 citation and reading (RF-4); the quick sheet's abridgments (Q-7); the elementals file's "six" (RF-3); the assignments file's member count (RF-2); the assignments file's element cell, filled only after the developer rules (Q-1) | rA 206 · rB 105 · rC HF-206 |
QUOTE: The one warm room everyone goes to if warmth fails, beside the Reserve

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md
LRANGE: FULL
LINES: 1069
L1: # Kunlun — ULM Step 5, Stage A, the synthesis (the head of 05_Reconciliation.md)
LMID: | RF-10 | The axis's free half is narrowed on three sides (time, access, object), all inside "what lies still" (§2 row 24) | not adopted; the axis stands | C RF-202 |
LLAST: | 27 | Out-of-frame line lists | Each reader listed by reading; the lists differ slightly | The union (rows 117–118); the orchestrator's search counts (34 and 37) govern | No dispute in Round 3; no search allowed |
QUOTE: **No:** SA §1 row 3 carries the focus as TENTATIVE without content; the record and findings are reserved (P3 L360–361)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md
LRANGE: FULL
LINES: 421
L1: # Kunlun — ULM Step 6, differentiate (WRITE-ONLY)
LMID: ```
LLAST: | S-21 | Phase 5 divergence: the tie | "goes slack quietly" | "holds quietly" | "holds quietly" | **holds quietly, slack without a contest** | Step 3 L100 and L415 checked: both phrases are the source's; no contradiction |
QUOTE: **Answered 2026-12-02:** the orchestrator supplied Phase 3's own axis row (L151–152: the city is its own weather; wording DEC-1317), which fills §3's Axis cell.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-414
LINES: 414
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 89 | **Warmth is a place, and the warm rest room is the commons** (candidate). Outside, every monthly mean is below −34 °C; warmth exists only where it is built and paid for, from one supply (spine rows 7–8; Step 3 row 5; Phase 3 row 89). So the shared spaces of ordinary life are the warm ones, where residents rest and charge side by side; the outdoors is a corridor between warm rooms. **Entered:** warm, lit, dry, static at the door handle (Step 3 row 49) | Phase 3 rows 89, 115; Step 3 rows 5, 49, 268 | candidate | A68 · B168, B187 · C288 |
LLAST: | 209 | **After the run** | Datasheet Phase_4 corrections (rows 64–65, 67, 72–73; Q-8); the robot sheet's long-life-tier and ancestry source (row 52; Q-4); README L70–71's wording against rel. sheet L40 (row 55); §22 L2318 and L2283 (row 75); am. row 177 against 09 L50 (row 160; Q-7) | rows 52, 55, 64–65, 67, 72–73, 75, 160 | A165 · B245 |
QUOTE: Half her sector's work is booked as work the country needs (watching near-Earth space for a large orbital population, L2294–2299; focus TENTATIVE, L2301); half is the city's own

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md
LRANGE: FULL
LINES: 986
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K10.md:49:generator
LLAST: ```
QUOTE: 148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
