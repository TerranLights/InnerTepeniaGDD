# Kunlun ULM Step 7, sub-unit Q1 — T8 Round 1, reader B

*Scope: the gates over the Step −1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3. Every
verdict is Proposed; every recommended answer is PROVISIONAL. No pass file was edited; every FAIL proposes its fix. Items are
numbered from 101 in every series.*

## 0 · Reading log

- (started) Brief read in full: `Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q1.md`.
- List file `.t8_required_07_Step7_Q1.txt` read: 16 entries, matching the brief's §0.3 enumeration (no disagreement).
- Entry 1 `Step_7.md` FULL, 39 lines (wc). first L1 "# Kunlun — Datasheet · Step 7"; middle pos 20 = L20 "| 11 | Plausibility |"; last L39 "Tier C figures, which several gates". Done.
- Entry 2 QA sheet, spans 1-362 + 364-365 (364 lines). first L1 "# QA Gates — Full Text"; middle pos 182 = L182 "> protects** rather than how hard" (corrected by sed from my first note, which named L181's words); last L365 (blank, confirmed by sed). Done.
  - Sheet-validation openings (off the list, at the cited lines only): `04` L84-92 (governing test) and `04` L5-8 (LAW 0 line); runbook L2941-2944 already admitted (entry 3).
- Entry 3 runbook 2936-2977 (42 lines). first "# Step 7 — QA"; middle pos 21 = L2956 "> 2. **Verify by spot-check"; last L2977 (blank, confirmed by sed). Done.
- Entry 4 `04` 96-422 (327 lines). first L96 "# Part I — The carried gates"; middle pos 164 = L259 "> faculty that produced the error."; last L422 (blank, confirmed by sed). Done.
- Entry 5 `Phase_7.md` 1-20, 22-46, 48-54 (52 lines). first L1 "# Kunlun — Datasheet · Phase 7"; middle pos 26 = L27 "| Why ice core is half"; last L54 "counterculture derivation, sanction". Done.
- Entry 6 extent 603-604, 627 (3 lines). first L603 "| City | Subnet | Census I"; middle pos 2 = L604 "|---|---|--:|"; last L627 "| **Kunlun** | Mirny | 148,497". Done.
- Entry 7 rulings 1527-1528, 1602, 1612, 2095-2121 (31 lines). first L1527 "| **Developer, verbatim** | **Headcount:**"; middle pos 16 = L2106 "## `DR-148` ·"; last L2121 "| **Files** | `Cities/Research_Logs/". Done.
- Entry 8 spine 1-23, 89, 95-500 (430 lines): pos 1-23 = L1-23, pos 24 = L89, pos k>=25 = L(70+k). first L1 "# Kunlun — ULM Step 2: the spine"; middle pos 215 = L285 "  thing that can be cut without anything breaking"; last L500 (blank, confirmed by sed). Done (read 1-23, 89, 95-300, 301-500).
- Entry 9 contract 1-493 (493 lines). first L1 "# Kunlun — ULM Step −1: the input contract"; middle pos 247 = L247 "| G4 | Founding condition | Register L64"; last L493 "*The datasheet's fact rows (DS L30–43)". Done (read 1-250, 251-493).
- Entry 10 frame 1-578 (578 lines). first L1 "# Kunlun — ULM Step 0: the frame"; middle pos 289 = L289 "- every **capability and hazard** finding"; last L578 "population field) against contract L46". Done (read 1-290, 291-578).
- Entry 11 Step 1 1-236 (236 lines). first L1 "# Kunlun — ULM Step 1: the audit"; middle pos 118 = L118 "| 40 | The outpost was too remote"; last L236 "Industry source rows behind DS L32–35". Done.
- Entry 12 amendment 1-476 (476 lines). first L1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle pos 238 = L238 "| 105 | Light, warmth and radio kept off"; last L476 "| 240 | **After the run** | After the DCI". Done (read 1-240, 241-476).
- Entry 13 Step 3 1-471 (471 lines). first L1 "# Kunlun — ULM Step 3: Research"; middle pos 236 = L236 "| 120 | Natural cold used as free storage"; last L471 "B7 HF-1 to HF-5. (C)". Done (read 1-240, 241-471).
- Entry 14 Phase 2 1-333 (333 lines). first L1 "# Kunlun — ULM Step 4, Phase 2"; middle pos 167 = L167 "| 59 | **Guard on rows 50 and 58.**"; last L333 "| 126 | **After the run** | Datasheet corrections". Done (read 1-170, 171-333; a single Read of the span exceeded the tool's size cap).
- Entry 15 Phase 3 1-397 (397 lines). first L1 "# Kunlun — ULM Step 4, Phase 3"; middle pos 199 = L199 (blank, confirmed by sed); last L397 "| 181 | **After the run** | Reconcile". Done (read 1-150, 150-274, 275-397).
- Entry 16 sweeps FULL (986 lines). first L1 "# Kunlun — Step 7 mechanical sweeps"; middle pos 493 = L493 "02.1_G7_Unit_Kunlun_K10.md:49:generator"; last L986 "```". Done (read 1-250, 251-500, 501-750, 751-986).
- **Process departure, recorded (recording law):** in one `sed -n 'Np'` check run, I piped five lines' output through `head -c` to
  shorten the display. The command touched no file (only the output stream), but the brief allows only `wc -l` and `sed -n`; it is
  recorded, not excused. No PROOF field was taken from a truncated display: every PROOF line below is copied from the Read display.
- No pass file outside the sub-unit was opened; no spec line was opened. No graph tool was used (`DR-145` item 2).

## Canon opened

| # | Entry | Span | Status |
|--:|---|---|---|
| 101 | 1 `Kunlun/Datasheets/Step_7.md` | FULL, 1–39 | ✅ OPENED first |
| 102 | 2 `Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md` | 1–362, 364–365 | ✅ OPENED, one Read per span; validated (rows 121–141) |
| 103 | 3 `00_RUNBOOK.md` | 2936–2977 | ✅ OPENED |
| 104 | 4 `04_QA_Gates_and_Differentiation.md` | 96–422 | ✅ OPENED |
| 105 | 5 `Kunlun/Datasheets/Phase_7.md` | 1–20, 22–46, 48–54 | ✅ OPENED, one Read per span |
| 106 | 6 `Extent_and_Density_Per_City.md` | 603–604, 627 | ✅ OPENED, one Read per span |
| 107 | 7 `DEVELOPER_RULINGS_LOG.md` | 1527–1528, 1602, 1612, 2095–2121 | ✅ OPENED, one Read per span (L1527–1528, L1602: Kunlun's clauses only) |
| 108 | 8 `Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED |
| 109 | 9 `Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | 1–493 | ✅ OPENED (two contiguous Reads) |
| 110 | 10 `Kunlun/00_Frame.md` | 1–578 | ✅ OPENED (two contiguous Reads) |
| 111 | 11 `Kunlun/01_Inherited.md` | 1–236 | ✅ OPENED |
| 112 | 12 `Kunlun/02.2_Step2_Amendment.md` | 1–476 | ✅ OPENED (two contiguous Reads) |
| 113 | 13 `Kunlun/03_Research.md` | 1–471 | ✅ OPENED (two contiguous Reads) |
| 114 | 14 `Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED (two contiguous Reads) |
| 115 | 15 `Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED (three contiguous Reads) |
| 116 | 16 `Kunlun/.t8_Step7_sweeps.md` | FULL, 1–986 | ✅ OPENED (four contiguous Reads) |

**Off the list, for sheet validation only:** `04` L5–8 and L84–92. **REFUSED:** nothing. The rulings spans name other locations; they
were read as national canon only. The brief's §4 results 4 (`DR-85` item 5, item 3; `DR-93`; `DR-94` item 3) MATCH L1527–1528, L1602
and L1612 as read.

### Sheet validation (`QA_Gates_Full_Text_Quick_Reference.md`, as it stands on 2026-12-02; only lines used)

*The sheet's block for each gate sits 66 lines above `04`'s (sheet L36 = `04` L102; sheet L222 = `04` L288). Each pair was read side by
side, line for line.*

| # | Sheet line(s) used | Cited source and line | Result |
|--:|---|---|---|
| 121 | L3–5: Parts I–II are `04` L96–L419, Part I at L96, Part II at L288, Part III from L423 | `04` L96, L288, L419–422 | **MATCHES** for L96, L288, L419; "Part III begins at L423" **NOT CHECKABLE** (outside the admitted span; L421 "---" and blank L422 are consistent with a break) |
| 122 | L13–16 (LAW 0 line) | `04` L5–8 | **MATCHES** |
| 123 | L18–26 (governing test, two failure modes) | `04` L84–92 | **MATCHES** |
| 124 | L36–42 (Gate 0, with the `M-287` line) | `04` L102–108 | **MATCHES** |
| 125 | L44–59 (Gate 1, three outcomes) | `04` L110–125 | **MATCHES** |
| 126 | L61–66 (Gate 2) | `04` L127–132 | **MATCHES** |
| 127 | L68–75 (Gate 3, close point) | `04` L134–141 | **MATCHES** |
| 128 | L77–82 (Gate 4) | `04` L143–148 | **MATCHES** |
| 129 | L84–88 (Gate 5) | `04` L150–154 | **MATCHES** |
| 130 | L90–101 (Gate 6 in-run; substitutes 3 and 4 only) | `04` L156–167 | **MATCHES** (L101 = L167 word for word) |
| 131 | L148–151 (Gate 7) | `04` L214–217 | **MATCHES** |
| 132 | L153 (Gate 8) | `04` L219 | **MATCHES** |
| 133 | L155–175 (Gate 9) | `04` L221–241 | **MATCHES** |
| 134 | L177–184 (Gate 10; used for the NOT RUN reason only) | `04` L243–250 | **MATCHES** |
| 135 | L186–218 (Gate 11) | `04` L252–284 | **MATCHES** |
| 136 | L233–274 (Gate C, with the `M-312` line) | `04` L299–340 | **MATCHES** |
| 137 | L276–291 (Gate F) | `04` L342–357 | **MATCHES** |
| 138 | L293–321 (Gate I) | `04` L359–387 | **MATCHES** |
| 139 | L323–337 (Gate P; for the N/A reason only) | `04` L389–403 | **MATCHES** |
| 140 | L339–353 (Gate G) | `04` L405–419 | **MATCHES** |
| 141 | L361, L364–365 (runbook Step 7 rules "copied word for word from L2941–L2944") | runbook L2941–2944 | L364 **MATCHES** the close of L2942; L365 (blank) **MATCHES** L2943. The sheet's L363 and L366 lie outside my admitted span, so the copies of L2941 and L2944 are **NOT CHECKABLE** in the sheet; both rules were used from the runbook directly |

### Datasheets on the list against live sources (the live source governs; nothing corrected)

| # | Datasheet line | Live line | Result |
|--:|---|---|---|
| 142 | Step_7 L13: Gate 4, "Pick the partner most likely to fail it" | `04` L144: "Pick the partner most likely to survive the swap" | **DIFFERS:** the one-liner inverts the live wording (E-104) |
| 143 | Step_7 L15: Gate 6 in-run, "Part III.4 substitutes" | `04` L167: substitutes 3 and 4 only; 1 deferred; 2 not run | **DIFFERS** (imprecise; E-105) |
| 144 | Step_7 L19: Gate 10, "see `Review_Panel` Tier U content" | sheet L359: that name belongs to no file (corrected 2026-11-18) | **DIFFERS** (E-105) |
| 145 | Step_7 L31: extent L627 as a "2026-09-05 snapshot" | extent L627: 148,497 · 15 · 21 (the live Census I) | **DIFFERS** (dated wording; the row is live); its "note L631" is outside my span |
| 146 | Step_7 L9–12, L14, L16–18, L20–25: gate one-liners | `04` L102–419 | **MATCH** as paraphrase |
| 147 | Phase_7 L22: Half B at the time, baseline 28.6% / free 71.4%; §22 "Mandate 26.8% / Free 44.6%" | rulings L2100 (`DR-147` item 1): §22 governs, **26.2% mandated, 43.6% free**; Half B mandate 0.0%, free 69.8% | **DIFFERS:** both pairs sit on the pre-`DR-68` base (123,449), by hand: 37.5% × 71.4 = 26.8; 71.4 − 26.8 = 44.6 (E-103) |
| 148 | Phase_7 L25: the review item's "44,072 (35.7%)" under a note that counts were recomputed 2026-11-03 | 44,072 ÷ 123,449 = 35.70%; 44,072 ÷ 148,497 = 29.68% | **DIFFERS:** the quoted count is on the old base (E-103) |
| 149 | Phase_7 L24, L28: 38,883 mandated (30% of distinctive 31,106 + 7.5% 7,777); unmandated halves 31,106 + 7,777 | am. rows 178–179; by hand 103,688 × 0.375 = 38,883.0; × 0.30 = 31,106.4; × 0.075 = 7,776.6 | **MATCHES** |
| 150 | Phase_7 L37–38: the baseline's terms (B3 robot maintenance and B4 coolant/siligel ≈ 1.0; A1–A4, C3, C4, D1 ≈ 1.0) | spine RF-12, am. row 177: "the other 42,470 (28.6 points) rests on terms stated on no admitted line" | **Citation-only lead, unverified** (REQ-102); not a difference in the pass's standing, which was correct for its own lists |
| 151 | Phase_7 L30 ("the one city capable of reaching orbital structures directly"); L28 (the faith sector's words) | one-location law; `DR-140` | **Not used** (comparative; faith waits) |

## Gate verdicts

| Gate | Verdict | One line |
|---|---|---|
| 0 | **PASS** | Every Q1 file's own claims and counts hold at the target; Status PROPOSED everywhere; the Step 7 forward references are honored at Gate 9 |
| 1 | **PASS** | Every applicable step and phase answered or its absence explained; one scan instrument shown case-blind to upper case |
| 2 | **PASS** | §22 arithmetic test run in Phases 2 and 3; first impressions from upkeep, not the eyepiece; specialists scoped |
| 3 | **PASS** (Q1 only) | Every contradiction inside the Q1 files is resolved on a named ground or left open with both sides; the full gate (Ordinary Life last) is Q4's |
| 4 | **PASS** | Swapped onto a real year-round plateau station with an ice-core store; weakest: Phase 3's warm-public/cold-institutions split and the axis's first half |
| 5 | **FLAG** | The import side (supply) is unwritten; discards' landing beyond the site uncross-referenced; DoI baseline terms on the list not yet used |
| 6 | **NOT RUN** | Not assigned to Q1; against-siblings half TERMINAL; one within-location candidate handed to Q4 |
| 7 | **FLAG** | The per-pick changed/ornamented/withheld/omitted record lies in group and bundle files not on this list; Step 3 row 85 gives "B3 several" |
| 8 | **PASS** | Standout named here: a robot city whose only human population is the dead of the period before it began |
| 9 | **PASS** | Run twice; the second run fires on six pass-written mechanisms, all carried open; one new shadow candidate (RF-101) |
| 10 | **NOT RUN** | The Review Panel is Step 8 |
| 11 | **FLAG** | Density sub-check cannot fire (area built from population); scale flag on the winter store for 148,497 |
| C | **FAIL** | Two station-builder denial clauses inside findings (E-101, E-102); `DR-147` lag list recorded per `M-312` (E-103) |
| F | **FLAG** | Type, Band and Status hold; the orbital threshold (frame Q-4) and the Restricted modifier (frame Q-1) stay open |
| I | **FLAG** | The pass never classed its institutions (Step 1 Q-13); walked here: Originated 6 : Inflected 6; site inheritance fits no class |
| P | **N/A** | Gate P runs on a parent's pass; this city has no written children (Band 4 decomposition deferred, `DR-4`) |
| G | **PASS** | Three independent anchors (G2, G3, G4), nine conflicts mined, nulls recorded, deficits researched after the profile, Instrument after |

## Gate by gate

### Gate 0 — Does the completion claim match the file?

*Question (sheet L36):* reconcile each claim against the file, both directions; read scope words and forward references (L42).
*Checked:* every count, tally and status claim I could reach inside the admitted set, by hand.

```
contract L12  Status PROPOSED; not declared complete            -> holds (no completion claim anywhere in Q1 files)
contract L448 "COVERAGE: Kunlun.md 1-261, no gaps, no overlaps" -> walked by hand, L268-L446 rows: L1 ... L261 continuous; holds
contract §1 entry 4: "fourteen spans, 336 lines"               -> 14 spans; 50+52+32+45+48+16+67+1+1+1+1+8+8+6 = 336; holds
frame §1 entry 12: 191 lines; entry 10: 24; entry 9: 52        -> 50+32+45+48+16=191; 19+4+1=24; 41+9+1+1=52; hold
Step 1 §1 entry 7: 86 lines                                    -> 16+67+1+1+1 = 86; holds
am. §1 entries 1,2,4-11: 40, 382, 291, 303, 302, 392, 334, 283, 33, 96 -> each recomputed; all hold
am. L210-212 tally: 24·24·28·17·2 = 95; raw 119+103+120+74+2 = 418 -> rows 1-24, 25-48, 49-76, 77-93, 94-95; holds
spine L348-353 shape counts W 4·6·5·1, F 6·7·8·3            -> re-counted from rows 1-36; holds
spine L122: 131+133 = 264; 365-264 = 101; 50 + 51              -> Feb 27-Apr 17 = 2+31+17 = 50; Aug 27-Oct 16 = 5+30+16 = 51; holds
```
*Outward (scope words, forward references):* three rows hand Gate 9 work to Step 7 (spine row 76, L493; Phase 2 row 124, L331; Phase 3
row 180, L396); all three are run at Gate 9 below. Step 3 L467 says no bundle hands a row to Step 7 and records a withdrawn proposal
(its Q-42): consistent. The Step_7 datasheet's note (L33–35) asks Gate F to verify that the Step −1 datasheet's exclusion boundaries
were honored in Step 4: run at Gate F. **Verdict: PASS.** The datasheet differences (rows 142–151) are errata, not completion claims.

### Gate 1 — Coverage

*Question (sheet L44):* each applicable phase answered, not gestured at; verify the scan before trusting a zero.
*Checked:* Step −1 (Tier 0–3, §5 dispositions), Step 0 (0.1–0.6), Step 1 (inventory, asymmetry), Step 2 (profiles, comparison, shape,
addresses, axis), the amendment, Step 3 (3.1–3.7), Phase 2 (A–E, band, axis), Phase 3 (A–F, split, seam, seasons, mechanism).
*Absent and explained, not absent and unexplained:* Phase 2 D, Borrowed Form "Not run in this phase" with its reason (L239, row 88);
Phase 3 architecture "absent here for a stated reason" (L187–190); smell "the thinnest sub-field, and the reason is stated" (row 88);
the language supporting tier "Not computed here; no group named" (Phase 2 row 60); Step 3 3.7 by pointer (L442–447).
*Instrument check (the orchestrator's generator-vocabulary sweep), on a known case:*
raw output, excerpted (653 lines omitted: sweep §2 has 658 hits; kept the spine hits around rows 8–11 and Phase 3's two, to test the instrument)
```
02_Spine.md:138:standing cost
02_Spine.md:145:capability
02_Spine.md:151:generator
04_Phase_03_Surface_and_Texture.md:211:standing cost
04_Phase_03_Surface_and_Texture.md:213:standing cost
```
Spine L135 (row 8: "**STANDING COST — warmth and charge, every rest, for 148,497 residents.**"), L136 (row 9) and L137 (row 10) are
not in the output, while L138 hits on its lower-case "a material standing cost"; L135–137 carry the term in upper case and score zero. **The sweep is
case-sensitive**, so any zero it reports for an upper-case term is untested (RF-103). For coverage this does not move a verdict: the
phases above were read whole. The Phase 3 hits (L211 "the imposed half of the standing cost"; L213 "at a standing cost") are method words
in a finding line; plain enough, cleared. **Verdict: PASS.**

### Gate 2 — General population

*Question (sheet L61):* per `00b` (Band-1 inversion n/a: Band 4); check every finding, inherited ones too.
*Raw evidence:* Phase 2 row 109 (L305) "astronomy is 60% of the distinctive 103,688, about 62,213 workers, 41.9% of 148,497 … **Most
residents (about 58 in 100) are not in astronomy**". By hand: 103,688 × 0.60 = 62,212.8; ÷ 148,497 = 41.89%; 100 − 41.9 = 58.1. Phase 3
row 151 applies it: "the commonest working texture is upkeep"; row 109 "What they are doing: upkeep, not the eyepiece"; row 112 scopes
the observatory's impression to keepers. Dress: Phase 3 rows 52, 90 (coats and gloves for every resident; no origin dress). Music,
dishes, dress styles wait (Phase 2 row 80). Per-population culture: Phase 2 rows 49, 54, 79 (no row a majority; "heritage rows" never a
trait; the made-here robot "of the city"). Inherited: spine row 12 scopes the still watcher to "an instrument's tending, a long
observation"; Step 1 row 47 scopes arrivals to specialists, and Phase 2 row 98 names the general population's arrival as unwritten.
*A recorded failure re-opened:* Step 1 RF-2's heritage-onto-people drift. Phase 2 row 54 (L162): "no finding may say residents are
astronomers by heritage". Fixed in the phase text. **Verdict: PASS.**

### Gate 3 — Internal contradiction (inside the Q1 files only)

*Question (sheet L68):* check every phase against Ordinary Life. Ordinary Life (Phase 4) is not in Q1; only contradictions inside my
files are run.

| # | Pair | Disposition |
|--:|---|---|
| 152 | Spine rows 13, 19, 70 and CF-4 (0.0% mandated; 69.8% free) against am. rows 137, 158, 176–186 (§22: 26.2% / 43.6%) | Resolved by ruling (`DR-147` item 1, L2100); the amendment sits beside the unrewritten spine by design (am. L12); Phases 2–3 use §22 only |
| 153 | Spine row 2 (~131 days of unbroken dark) against Step 3 row 14 (~32 days of unbroken visible-light dark) | Resolved on two objects (sunless; dark by band), Step 3 row 226 |
| 154 | Spine CF-7 (L179 altitude the founders' constraint; L91 robots unaffected) | Closed by ruling as two objects (am. rows 148, 191; `DR-147` item 2) |
| 155 | Spine row 21 (every technique relearned from paper) against handed row 38 | CONTRADICTED and narrowed on a named ground (am. rows 139, 170) |
| 156 | Phase 3 row 56 (winds 3–5 m/s) beside row 57 (measured 1.5–4.2 m/s) | Both stated with sources; the spine's figure stands in-run with its year caution (Step 3 rows 195, 249) |
| 157 | Phase 3 row 144 (one shared night) against am. row 129 (several nights) | Left open, both sides written ("contested") |
| 158 | Spine row 3 ("the site's human ceiling never bound the founding") against `DR-147` item 2 | Consistent: the early humans belong to the node period before the founding (am. row 138; `DR-148` item 3) |

**Verdict: PASS** for the Q1 part; none silent. The Ordinary Life read is handed to Q4 (row 211).

### Gate 4 — Swap test

*Question (sheet L77):* would each finding survive on a comparable location; partner most likely to survive; never a Tepenian city.
*Partner chosen:* a real-world year-round high-plateau research station with a resident crew and an ice-core cold store (the kind of
place Step 3's bundles 3, 4 and 7 describe), the comparable most likely to share Kunlun's answers.

| # | Finding | Survives the swap? | Why |
|--:|---|---|---|
| 159 | Spine axis (L446) "The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost." | **First half: yes. Second half: in part** | Step 3 row 102 counts "cold, dry, high or still places keep long records" on G2's root; the keepers' cost survives in form, not in kind (charge every rest, 148,497 robots) |
| 160 | Phase 3 split (L272–273) "warm public, cold institutions … Warmth marks rest, and cold marks duty" | **Yes, almost unchanged** | Any station with a cold store and warm quarters dresses to go in to the store |
| 161 | Phase 3 axis (L151–153) "The city is its own weather" | **In part** | A real dome station shares the calm and the lid; "a population that does not breathe" (row 108) does not transfer |
| 162 | Phase 2 axis (L284–285) "Drawn robots, buried humans" | **No** | Real stations are posted and rotate, and admit humans; the burial of a population that can never be admitted is this place's |
| 163 | Spine/am. CF-4 as narrowed (half booked, half chosen; relay and archive unbooked) | **In part** | Real observatories split mandated and discretionary work; §22's figures are Kunlun's own |

**Weakest under the swap:** row 160 (Phase 3's split), then row 159's first half. Both stand on G2's root; their Kunlun weight comes only
from the robot body and the scale. **Verdict: PASS**, the weakest recorded (handed to Step 8, row 213).

### Gate 5 — Cross-location consistency

*Question (sheet L84):* export/import coherence (from canon such as the Division of Industry); shared-environment consequences; new
categories named and cross-referenced. *Relation only; no other location's lines read.*
*Exports, written:* contact upward (spine rows 14, 28), records, the outpost's chambers to cities across the region (contract row 21),
§22's mandated science halves as national need (am. row 178). *Imports:* "**What it receives, from where and how much, is not written on
any admitted line**" (spine row 32, L231); supply "in the parent (PROVISIONAL)" (spine row 56; am. row 167).
*DoI canon on my list:* Phase_7 L37–38 cite `01_Burden_Scoring_Model.md` L100–113: "robot maintenance and coolant/siligel production
expand into the space" in a zero-human city. Frame AS-4 assumes "Siligel arrives by shipment". These may be compatible (coolant made
locally, siligel shipped) or not; unread at source (Q-105; REQ-102).
*Shared environment:* emissions stay local under the lid (Step 3 row 44; Phase 3 row 149); discards "leave on the supply line's return
trip" (Phase 3 row 143; Step 3 row 54). Where they land beyond the site is not cross-referenced as a relation along Hwy 37 (am. row 56:
"its last stage beyond the site"). *New categories* (the made night, warmed charging places as infrastructure, the post-mortem apparatus)
are each tied to national canon or a ruling. **Verdict: FLAG** (import side and discards' landing; Q-105).

### Gate 6 — Duplicate institutions

**NOT RUN:** not among Q1's gates (brief §3). Against-siblings half TERMINAL. One within-location candidate seen while walking Gate I:
"warmed charging places" (Phase 3 rows 65, 89) and "warm rest rooms" (Phase 3 L394, row 178) may be one institution under two names
(Q-104; handed to Q4, row 212).

### Gate 7 — Research accounting

*Question (sheet L148):* every pick changed · ornamented · withheld · omitted; expect ~70–80% changed.
*Raw evidence:* Step 3 L166 "**The whole pick list was researched**"; am. §1 lists six group profiles (G1–G6) and L210–212's tally (418
raw group rows). Step 3 row 85 (L183): "Ornament rows, kept as each bundle marks them, carrying nothing (B1 11, B2 8, B3 several, B4 8,
B5 6, B6 26 not CHANGES, B7 8)". These are finding rows per research bundle, not picks; "several" is not a count.
*What I could not do:* compute a per-pick share. The per-pick record lies in the unit, group and bundle files, none on my list and none
cited at a line I may open. **Verdict: FLAG** (REQ-101: Q4 computes the share from those files and replaces "several" with a number).

### Gate 8 — Standout recorded

*Question (sheet L153).* No Q1 file records one (it is Step 7's). **Named here:** Phase 2 row 103 (L262–264): "a robot population whose
only human layer is the dead of the period before the city began", with row 91's "the city at its height holds the burial ground of a
population it can never admit". *Why:* it joins a ruling (`DR-147` item 2), the site's physics (L91 through am. row 124) and the
composition into one claim that fails the swap (row 162), and it costs the pass no invention (form, rite and monument stay reserved,
`DR-149`). *Runner-up:* Step 3's B1 F9, "sunless is not dark" (row 77), the one research finding that corrects the spine's own physics.
**Verdict: PASS.**

### Gate 9 — Asymmetry (second run)

*Question (sheet L155):* for every threshold, gate, conversion, verdict, admission or status change: both ways written; route back?
First run: Step 1 §2 (rows 57–81, 12 hold, 13 one-sided). Second run, on what this pass wrote, including the three Step 7 forward rows:

| # | Mechanism (pass row) | Against side written? | Route back? | Disposition |
|--:|---|---|---|---|
| 164 | The pull (Phase 2 row 64; spine row 19) | No: "Not absent: placeless" (Phase 2 row 99) | None written | One-sided; recorded as a shadow (Phase 2 row 111 (a)); Phase 7 |
| 165 | The founding launch (Phase 2 row 62) | Whether a founder could return: not written | Not written | One-sided, open (Step 1 row 62; REQ-2 there) |
| 166 | Stillness outdoors (spine row 12; am. row 131) | Yes, on canon (cold file via am. row 127) | Rescue as work (am. row 68, candidate); conditional on the stay being known (am. row 81) | Partly two-sided; condition is Phase 7's |
| 167 | Warmth schedule (Phase 3 rows 145–146) | Yes: the out-of-step charge "cold, or dear" (row 156) | None written | One-sided, on a contested premise (row 144) |
| 168 | The made night (spine row 10) | Who may keep another clock: not written | Not written | One-sided; who keeps the clock is Phase 7's |
| 169 | The separate reserve (Phase 3 rows 141–142; HF row 180) | Who may draw, and whom it refuses: not written | Not written | One-sided, candidate object; Phase 7 |
| 170 | The lifting practice (Phase 3 row 127; HF row 180) | Yes: what is not raised goes under, "buried in order" | Digging (Step 3 row 175, UNVERIFIED inference) | Two-sided in candidate form |
| 171 | §22's booked halves (am. rows 162–163) | Yes: "can also be ended from above" | None written; who orders is unwritten | One-sided; law waits for the DCI |
| 172 | The road's closure (Phase 2 row 67; Phase 3 row 136) | A traveler held for the dark (Phase 2 RF-5) | The road reopens in the light | Two-sided, provisional |
| 173 | The ban, at the burial ground (Phase 2 rows 90–91) | Written as characterization only: "in a place living humans may not reach" | None, by physics | **New fire:** decides against the early humans' own stocks' living people, as well as visitors; "no route back" not perceived as a cost to anyone (RF-101) |

**Count, second run:** 10 mechanisms; 3 two-sided (in part or in candidate), 7 one-sided; 6 already carried open by the pass, 1 new
(row 173). **Verdict: PASS** (run twice, fired on pass-written material; nothing silent except row 173, now recorded as RF-101; it waits
with the dead, `DR-149`, and is not a gap).

### Gate 10 — The Review Panel

**NOT RUN:** Step 8 (brief §3).

### Gate 11 — Plausibility

*Question (sheet L186):* would a person do this, at this cost, for this reason; whose behavior; what population does the source
describe? Report what it cleared as well as what it flagged.
*Mechanical sub-check, hand-checked row:*
raw output, excerpted (983 lines omitted: the rest of the sweep file; its §6 is whole)
```
L603: | City | Subnet | Census I | @10k | @7k | Site |
L627: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
```
By hand: 148,497 ÷ 10,000 = 14.85 → 15; ÷ 7,000 = 21.21 → 21; 148,497 ÷ 15 = 9,899.8; ÷ 21 = 7,071.3 (spine row 63 and frame L177–178
agree). **The instrument cannot fire here:** the area was computed from the population at the band's raw densities (frame RF-20), so
the division returns its own input. Its zero is a construction, not a finding.
*Flagged:*
- **174 · The winter store, at city scale.** Phase 3 row 136 "The dark season is a sealed town on a store", rows 141–142 and Phase 2 row
  67 rest on Step 3 rows 3, 50, 240, whose comparables are plateau stations of tens of people (am. row 220: "crews of 2 to about 7,000 do
  not settle a city of 148,497"). The one city-scale comparable Step 3 found is continuous (row 6: gas carried in and "piped to 98% of
  households"; a "1,076 km product pipeline"), which points away from a seasonal store. The pass marks every such row provisional and
  "forms only"; the scale question is not stated against them. Held (Q-102).
- **175 · The deposit at city scale** (hand-computed, not adopted): 18–24 mm water equivalent a year over 15–21 km² is 0.018 × 15 km²
  = 270,000 t to 0.024 × 21 km² = 504,000 t of snow a year on the city's footprint. What share is kept clear is unwritten (spine row 11;
  am. row 56). The cost the spine left "neither declared absent nor sized" has an upper bound on admitted lines (RF-102).
*Cleared:* no breath clouds in −60 °C air (no respiration, physiology L9 through Phase 3 row 108); altitude costs a resident nothing
(am. rows 119, 122); the glove's trade at instruments (Phase 3 row 90); carried things waiting out condensation (equipment only, row 98);
"age reads as depth" at 6–8 cm a year (Phase 3 row 127; 18 ÷ 310 kg/m³ = 5.8 cm by hand); the made night as a warmth schedule, with
its own "would fail if" (row 146). *Whose behavior:* every flagged and cleared row is written for robots or equipment; none for a human.
**This is the weakest gate; reported as such.** **Verdict: FLAG** (rows 174–175).

### Gate C — Canon check, federated

*Question (sheet L235):* the four-question check across three tiers, search paths named; shared constants at source; rulings' applied
lists; rank order; reserved routing; new things cross-referenced.
*Tiers and paths, named:* every Q1 file carries a Canon opened table with paths and spans; the universe repo was opened (frame entries
6–8; Phase 2 entry 10). *Shared constants at source:* Census I 148,497 (census L529, frame G0-3, G0-4); the era 2564–2812 and the tower
~2688 (README, timeline, frame line 6); extent 15 / 21 (L627); §22's counts (am. rows 176–180, at `16` L2256–2348). *Rank order:* the
Register over rulings L780/L807 for founders (contract row 70); the live spec over the Step −1 datasheet (contract rows 75–85).
*Station-builder scan, assertions and denials (runbook L2944):*
raw output, excerpted (245 lines omitted: sweep §1 has 277; kept the 32 hits in Q1 files inside their admitted spans, as file:line only, the hit text being at that line of the sweep)
```
00.1_Step_MINUS-1_Input_Contract.md:44 / :247 / :280 / :319 / :467 / :485
00_Frame.md:257 / :374 / :569
01_Inherited.md:80 / :96 / :106 / :160 / :170 / :219 / :227
02_Spine.md:165
02.2_Step2_Amendment.md:292 / :405 / :448 / :462
03_Research.md:227 / :271
04_Phase_02_Composition_and_Arrival.md:102 / :103 / :105 / :158 / :159 / :224 / :226 / :240
04_Phase_03_Surface_and_Texture.md:144
```
*(Lines joined per file to save space; each hit's text is in the sweep at its own line. Hits outside my spans, spine L68, L81, L673;
contract L606; Step 1 L247, L272, L436; am. L494, L544; Step 3 L506, are not mine.)*
*Read in context:* Phase 2 L105, L224, L226, L240 hit "the divergence operator" (false hits). Am. L292 and Step 3 L227 concern the
picks' own operators (real-world pick facts). Phase 2 L102–103 are sheet-validation rows quoting the rule. Contract L44, L280, L319, L485;
frame L257, L374, L569; Step 1 L80, L96, L106, L160, L170, L219, L227; spine L165; am. L448, L462; Step 3 L271; Phase 3 L144 state the
GPS law as a filter on inputs or record a datasheet difference: they explain no form. Contract L467 (row 69) is the founders' disposition
itself (Q-101). **Two lines deny the station as the explanation of a form, inside a
finding:** spine L169–170 (G4, "Who": the top tier's lead "… never because of the station (Step 1 RF-1)") and Phase 2 L158 (row 50,
"Why the Sinian Federation leads … neither the station … Never because of the real station: its operator is a coordinate only").
"A sentence saying the builder does *not* explain a form is the same violation as one saying it does" (runbook L2944): **FAIL**, E-101 and
E-102. Guard lines of the same shape in method columns (contract L247 "never because of the station"; Step 1 L98 "never grounded on the
station"; Phase 2 L159; am. L405) are put to the developer (Q-101).
*Instrument check:* spine L169 itself, a known denial, is **not** in the sweep (it says "the station", not "operator" or "builder"),
nor is Step 1 L98. The scan misses denials worded without those two terms (RF-103; REQ-104).
*Rulings' applied lists (`M-312`, sheet L267):* `DR-147` places corrections after the run (L2101). Files that lag it today: Phase_7 L22,
L25 (rows 147–148); Step_1_and_2 DS L32–33's 71.4% (Step 1 row 97); spine rows 13, 19, 70 (unrewritten by design, am. L12); spec L91,
L179, L215 and the census "19-nation" lines (Phase 2 rows 33, 126). Recorded as the gate requires (E-103); every Q1 phase writes §22.
*Other:* Step 3 L167 cites `DR-151` "as the brief names it", outside every span on my list (REQ-103). **Verdict: FAIL** (E-101 to E-103).

### Gate F — Frame integrity

*Question (sheet L278):* four checks against the declaration (frame L86–146).
- **Type** (Settlement; Restricted PROPOSED, frame Q-1): the Q1 phases answer the settlement questions (composition, arrival, surface);
  no Corridor shape. Holds; the modifier stays open.
- **Band** (4, Census I): Phase 2 row 105 "The patterning is deferred by ruling, and this pass says so"; no sub-location written.
  Holds; the comparables' scale is Gate 11's flag (row 174).
- **Status** (Living): no decline written; one snapshot (frame line 5). Holds.
- **Temporal frame** (2564–2812, pre-war, at the height, Act 2 inferred): the excluded post-war lines (spec L21, L227–247; L205's
  destruction clause) are used in no Q1 phase: Phase 3 L42 "the post-war `Status:` and L227–247 are not inputs"; contract L403. The
  Step_7 DS note (L33–35) asks that the Step −1 datasheet's boundaries be honored; they sit +11 off the live spec (contract rows 75–81), so
  the pass honored the contract's §5 instead (Phase 3 row 39), which is correct. Adjacent-era nouns: the war, the tower's loss, Census II,
  post-orbital migration appear only as exclusions or conditionals (Phase 2 row 97). **Open:** the orbital threshold (frame Q-4: a relay
  to orbital structures against a census labeled "Pre-Orbital Era"), and the Act (frame Q-3). **Verdict: FLAG** (two filed questions).

### Gate I — Inheritance classification

*Question (sheet L295):* class every named institution and custom; count Originated against Inflected.
*Evidence that the pass did not:* Step 1 row 104 (L229): "Not supplied here (card rule 3). Q-13". No later Q1 file classes them.
*Walked here (reader B, not the pass):*

| Class | Named institutions and customs (pass row) | Count |
|---|---|--:|
| Determined | national language (Phase 2 row 60); currency and calendar (frame AS-2); robot physiology, recharging, siligel (AS-9); the human prohibition as national settled policy (physiology L379 via Phase 2 row 57); a fabrication chamber, provisional (AS-5); §22's mandate (am. row 178) | 6 |
| Inflected | cold-weather dress and the glove's trade (Phase 3 rows 52, 90); the made night (spine row 10); several nights (am. row 129); the seed archive kept as a catalog (spine row 13); warmed charging places (Phase 3 row 65); a robot's vernacular (Phase 2 row 85) | 6 |
| Originated | the observing program, "begun with the city" (Step 1 RF-5); the orbital relay; the ice-core program on inherited research; the shared chamber outpost (jointly); the dark-and-quiet ring (candidate); the store and reserve (candidate) | 6 |
| Aggregated | the founding channel (Phase 2 row 77); formation from founders' own-era skills (am. row 139, candidate) | 2 |
| Cannot be classed | the station plant and records under `DR-24` to `DR-26` (site inheritance, neither parent nor arrival); the burial ground and post-mortem apparatus (reserved, `DR-149`) | 2 |

Originated : Inflected = 6 : 6, well under 3 : 1. No local climate, currency or calendar is invented. **Verdict: FLAG**: the pass's own
classification is missing (Step 1 Q-13), and site inheritance fits none of the four classes (Q-103); Originated rows go to Gate 6 (Q4).

### Gate P — Parent reconciliation

**N/A:** runs on a parent's pass; this city has no written children (frame line "Children: none in-run"; `DR-4`).

### Gate G — Generator honesty (the spine's table, run whole)

*Question (sheet L341).* Evidence from contract §4 (L240–251), spine §1 (L95–247), §2 (L251–331), am. L48–53, L161–168.

| Check | Evidence | Result |
|---|---|---|
| ≥3 generators, independent | G2, G3, G4 anchors; "G2 and G3 share one root … counts once"; G4/G5 share the launch; G8 downstream, counted once (spine L97–105) | Holds |
| Full profile before comparison | Three readers, each generator profiled §1.1–1.6 before §2; G7 profiled from names only (rows 24–27), its whole-list profile written after the comparison by plan (`DEC-1149`), then the shape re-read (am. row 161) | Holds, with the G7 sequence noted |
| Conflicts mined, not smoothed | CF-1 to CF-9 through the both-are-true test; two left open (L316), later CF-7 closed by ruling, CF-4 narrowed (am. rows 147–148) | Holds |
| Nulls recorded | G4 GT row 23 "**A null from an available generator is data**"; G7 GT row 27; G6 "none is sited here" (L89) | Holds |
| Deficit researched after the profile | Spine L191 "**No research was done**"; Step 3 "aimed at what Step 2 named" | Holds |
| Unrecognized Instrument after the profile | Step 3 §6 (L305): "Run after the profile, never before" | Holds |

**Verdict: PASS.**

## Errata (PROPOSED; the pass files are not edited)

1. **E-101 · spine L169–170** (G4, "Who"). *Now:* "leads because the city was set up in part through a joint agreement by it (`DR-85`;
   brief §4 item 4), never because of the station (Step 1 RF-1)." *Corrected:* "leads because the city was set up in part through a joint
   agreement by it (`DR-85`; brief §4 item 4)." The positive ground stands alone; the denial ties the station to the lead (runbook L2944).
2. **E-102 · Phase 2 L158** (row 50). *Now:* "The row stands on two grounds, neither the station: geography for the founding, the
   agreement for the lead (Step 1 RF-1). Never because of the real station: its operator is a coordinate only (`DR-19`)". *Corrected:*
   "The row stands on two grounds: geography for the founding, the agreement for the lead (Step 1 RF-1)."
3. **E-103 · the `DR-147` lag list** (Gate C, `M-312`). *Lagging:* Phase_7 L22 (26.8% / 44.6%; Half B 71.4%) and L25 (44,072 = 35.7%,
   on 123,449) against rulings L2100 (26.2% mandated, 43.6% free; Half B 0.0% / 69.8%); Step_1_and_2 DS L32–33 (71.4%); spine rows 13,
   19, 70; spec L91, L179, L215; census "19-nation". *Fix:* none in-run (`DR-147`, L2101); add Phase_7 L22 and L25 to the after-run list.
4. **E-104 · Step_7 DS L13** (Gate 4). *Now:* "Pick the partner most likely to fail it". *Corrected (`04` L144):* "Pick the partner most
   likely to survive the swap, not a convenient comparable". After the run.
5. **E-105 · Step_7 DS L15, L19, L31.** L15: "+ Part III.4 substitutes" → "Part III.4 substitutes 3 and 4 only; substitute 1 deferred;
   substitute 2 not run" (`04` L167). L19: "see `Review_Panel` Tier U content" → "`Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md`"
   (sheet L359). L31: "(2026-09-05 snapshot…)" → the live row, 148,497 · 15 · 21 (extent L627). After the run.

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 211 | **Q4** | Gate 3 in full: read Phase 4 last and check Q1's phases against it; rows 152–158 are the Q1 part |
| 212 | **Q4** | Gate 6 within-location: "warmed charging places" against "warm rest rooms" (Phase 3 rows 65, 89, 115, 178) and the Originated rows of Gate I (Q-104) |
| 213 | **Step 8** | Gate 4's weakest findings (rows 159–160) for the Panel's swap-minded positions; the standout (Gate 8) and RF-101 for the Lover faculty's question |
| 214 | **Q4** | Gate 7's per-pick share from the unit, group and bundle files (REQ-101); E-101 to E-105 into `07_QA_Gates.md` |
| 215 | **Step 9** | Recording law: the two instrument limits (RF-103) and my process departure (reading log) |
| 216 | **Terminal check** | The "only … orbital structures" capability (contract RF-9) and Phase_7 L30's comparative; Gate 6's against-siblings half; Gate 4's partners among cities |

## Questions for the developer (all PROVISIONAL)

- **Q-101** · Do guard sentences in method or disposition columns that deny the station as a ground (contract L247; Step 1 L98; Phase 2
  L159; am. L405) fall under runbook L2944? *Recommended:* no for pure input dispositions; where a positive ground exists, state only it.
- **Q-102** · At its height, is Kunlun supplied continuously along Hwy 37 (a line) or seasonally with a winter store? *Recommended:* hold
  Phase 3 rows 136, 141–142 and Phase 2 row 67 as scale-conditional until answered; the store's comparables are station-scale.
- **Q-103** · Which Gate I class takes site inheritance under `DR-24` to `DR-26`? *Recommended:* Inflected (the national rulings set the
  rule; the site supplies the material), with no new class.
- **Q-104** · Are the warmed charging places and the warm rest rooms one institution? *Recommended:* one, until Phase 4 or 7 says otherwise.
- **Q-105** · Does the zero-human baseline (Phase_7 L37–38) put coolant or siligel production in the city, against frame AS-4?
  *Recommended:* read `01_Burden_Scoring_Model.md` L100–113 at source before Phase 3's supply rows are reused.

**Reserved findings**
- **RF-101** · The burial ground: the ban decides against every living human, the two collaborating stocks' people included; no route
  back by physics; written only as characterization. A candidate shadow for the work after the DCI (`DR-149`); not written in-run.
- **RF-102** · The deposit's upper bound: 270,000–504,000 t a year on the 15–21 km² footprint (hand-computed); the share kept clear is
  unwritten; held.
- **RF-103** · Two sweep limits, each shown on a known case: the vocabulary sweep is case-sensitive (spine L135–137); the station-builder
  scan misses denials worded "the station" (spine L169; Step 1 L98).

**Requests**
- **REQ-101** · Q4: per-pick changed/ornamented/withheld/omitted from the unit, group and bundle files; a number for "B3 several".
- **REQ-102** · `01_Burden_Scoring_Model.md` L100–113 at source (spine RF-12, REQ-8; Q-105).
- **REQ-103** · Confirm `DR-151` at its source line (Step 3 L167).
- **REQ-104** · Re-run the station-builder scan with "station", "real station" and "never because" added, and the vocabulary sweep
  case-insensitive.

## PROOF blocks

*Note: the PROOF block for entry 7 (the rulings log) is placed first, because its L1 line names other locations and must carry the
EXEMPT line; every other block follows it, so that nothing follows the final QUOTE line. Blocks are in list order otherwise.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 1527-1528,1602,1612,2095-2121
LINES: 31
L1: | **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
LMID: ## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **§22 of the industry sheet (`16`) governs: 26.2% mandated, 43.6% free**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: Pick the partner most likely to fail it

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
QUOTE: A sentence saying the builder does *not* explain a form is the same violation as one saying it does

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-422
LINES: 327
L1: # Part I — The carried gates
LMID: > faculty that produced the error. **Record what it flagged *and* what it cleared**, so a later external catch
LLAST:
QUOTE: **Pick the partner most likely to survive the swap, not a convenient comparable**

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
QUOTE: (The row itself, by hand: 148,497 ÷ 10,000 = 14.85 → 15; 148,497 ÷ 7,000 = 21.21 → 21.)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-236
LINES: 236
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: | 40 | The outpost was too remote for its own dedicated power and ran on "residual overflow" from the national tower's continent-wide regulated grid | spec L205, first sentence only | HC, pre-war clause only | Contract L403 admits this clause; the destruction clause is later-era and excluded (contract Q-6). The cited grid file is not on this list | A26, B134, C234 |
LLAST: Industry source rows behind DS L32–35 (A, B, C).
QUOTE: Not supplied here (card rule 3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-476
LINES: 476
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 105 | Light, warmth and radio kept off an instrument's field, because they degrade the observing | G2 #83: 6 (light); G4 #82: 4 (its on-site rules one diffused practice); G6 K16 row 38: 2; G6 #61 not pooled | root (a) joins G2's #8/#18 legs with G4's on-site-rules leg: once | **6 (G2's)**, not summed; split: C 9 provisional with G4's legs; B: the diffusion caution (G2 #85; G4 #82), unchecked, would bring it to one | rows 50, 79; 2's third order, 8, 12, CF-3 | A84 · B201 · C274 |
LLAST: | 240 | **After the run** | After the DCI is fully complete: how these robots handle death, the early humans' post-mortem apparatus and any monument (`DR-149`); the pointers on the dead gathered by every group | G1 RF-1; G2 RF-2; G3 pointer block; G4 RF-1; G5 RF-11; G6 RF-1, #123 | A186 · B264 · C386 |
QUOTE: Replace the figure with §22's: free 43.6% (64,805), never 69.8% (`DR-147` item 1).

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
QUOTE: Never because of the real station: its operator is a coordinate only (`DR-19`)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-397
LINES: 397
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID:
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: **The dark season is a sealed town on a store (provisional).**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md
LRANGE: FULL
LINES: 986
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K10.md:49:generator
LLAST: ```
QUOTE: 148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
