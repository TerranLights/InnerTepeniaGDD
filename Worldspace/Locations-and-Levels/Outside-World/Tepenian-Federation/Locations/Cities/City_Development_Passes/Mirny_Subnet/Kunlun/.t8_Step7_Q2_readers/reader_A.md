# Kunlun ULM, Step 7 (QA: the gates), sub-unit Q2 (Phases 4 to 8): T8 Round 1, reader A

## 0 · Reading log
- Brief read in full (T8_brief_07_Step7_Q2.md).
- List file `.t8_required_07_Step7_Q2.txt` read: 14 entries; matches the brief's §0 item 3 exactly.
- Entry 1 `Datasheets/Step_7.md` FULL, read. wc -l 39. First "# Kunlun — Datasheet · Step 7"; middle (20) "| 11 | Plausibility |"; last (39) "Tier C figures, which several gates".
- Entry 2 QA sheet, span 1-362 (one Read) + span 364-365 (one Read). Set = 364 lines. First "# QA Gates — Full Text"; middle (set pos 182 = file L182) "> protects** rather than how hard"; last (file L365) BLANK (checked with sed -n '365p').
- Entry 3 `00_RUNBOOK.md` 2936-2977 (one Read), 42 lines. First "# Step 7 — QA"; middle (pos 21 = L2956) "> 2. **Verify by spot-check"; last L2977 BLANK (sed checked).
- Entry 4 `04_QA_Gates_and_Differentiation.md` 96-422 (one Read), 327 lines. First "# Part I — The carried gates"; middle (pos 164 = L259) "> faculty that produced the error."; last L422 BLANK (sed checked).
- Entry 5 `Datasheets/Phase_7.md` spans 1-20, 22-46, 48-54 (three Reads), 52 lines. First "# Kunlun — Datasheet · Phase 7 (Order)"; middle (pos 26 = L27) "| Why ice core is half, not zero |"; last L54 "counterculture derivation, sanction-proportionality". wc -l 54.
- Entry 6 `Extent_and_Density_Per_City.md` spans 603-604, 627 (two Reads), 3 lines. First "| City | Subnet | Census I |"; middle (pos 2 = L604) "|---|---|--:|"; last L627 "| **Kunlun** | Mirny | 148,497".
- Entry 7 `DEVELOPER_RULINGS_LOG.md` spans 1527-1528, 1602, 1612, 2095-2121 (four Reads), 31 lines. First L1527 "| **Developer, verbatim** | **Headcount:**" (names other locations: EXEMPT); middle (pos 16 = L2106) "## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS"; last L2121 "| **Files** | `Cities/Research_Logs/DECISIONS". Lines naming other locations read as national canon only.
- Entry 8 `02_Spine.md` spans 1-23, 89, 95-500 (three Reads), 430 lines. First "# Kunlun — ULM Step 2: the spine"; middle (pos 215 = L285) "  thing that can be cut without anything breaking"; last L500 BLANK (sed checked).
- Entry 10 (Phase 5) too large for one Read (tool limit): read in consecutive chunks inside 1-381.
- Entry 10 `04_Phase_05_Relation_and_Geometry.md` 1-381 (chunks 1-190, 191-381), 381 lines. First "# Kunlun — ULM Step 4, Phase 5"; middle (L191) BLANK (sed checked); last L381 "- **The terminal differentiation check:**".
- Entry 11 `04_Phase_06_Meaning.md` 1-403 (chunks 1-199, 200-403), 403 lines. First "# Kunlun — ULM Step 4, Phase 6: meaning"; middle (L202) "*Two source trees, kept apart"; last L403 "  Q-6); Rituals L44–45 and README".
- Entry 12 `04_Phase_07_Order.md` 1-455 (chunks 1-210, 211-455), 455 lines. First "# Kunlun — ULM Step 4, Phase 7: order"; middle (L228) "| # | Finding | Grounds | Standing | Src |"; last L455 "| 140 | After the run |".
- Entry 13 `04_Phase_08_Making.md` 1-425 (chunks 1-200, 201-425), 425 lines. First "# Kunlun — ULM Step 4, Phase 8: making"; middle (L213) "| 35 | **What the conditions demand"; last L425 "  (the sheet's separate-inputs clause, Q-2).".
- Order kept for Gate 3: Phases 5, 6, 7, 8 read before Phase 4 (entry 9), which is read last.
- Entry 9 `04_Phase_04_Ordinary_Life.md` 1-414 (chunks 1-200, 201-414), read LAST of the pass files, 414 lines. First "# Kunlun — ULM Step 4, Phase 4"; middle (L207) "| 89 | **Warmth is a place"; last L414 "| 209 | **After the run** |".
- Entry 14 `.t8_Step7_sweeps.md` FULL (chunks 1-250, 251-500, 501-750, 751-986), wc -l 986. First "# Kunlun — Step 7 mechanical sweeps"; middle (L493) "02.1_G7_Unit_Kunlun_K10.md:49:generator"; last L986 a closing code fence (sed checked).
- wc -l on entry 2 gives 366: lines 363 and 366 lie outside the admitted span and were not read.
- Off-list openings: none. Every sheet line used was checked against entry 4 or entry 3, both on the list. No pass file outside Q2 and no spec line was opened.
- Manifest: 14 of 14 entries read.

*Scope.* Sub-unit Q2: Phases 4 to 8 (entries 9 to 13). No pass file was edited. A FAIL proposes its fix. No web research. No other
location is named here except relations Kunlun's own lines give (the Mirny subnet, Hwy 37, Hwy 22's junction on the city's stretch,
Mountain Pass Airport, the launch neighbor by role). The national tower is referred to by its role only.

---

## Canon opened

| # | Entry | Span | Status |
|--:|---|---|---|
| 1 | `Datasheets/Step_7.md` | FULL (39) | ✅ OPENED first; citation-only; differences at DD-1 to DD-4 |
| 2 | `QA_Gates_Full_Text_Quick_Reference.md` | 1-362, 364-365 (364) | ✅ OPENED; validated at SV-1 to SV-20 |
| 3 | `00_RUNBOOK.md` | 2936-2977 (42) | ✅ OPENED (Step 7, live lines) |
| 4 | `04_QA_Gates_and_Differentiation.md` | 96-422 (327) | ✅ OPENED (Parts I and II; the source wins) |
| 5 | `Datasheets/Phase_7.md` | 1-20, 22-46, 48-54 (52) | ✅ OPENED; differences at DD-5 to DD-8 |
| 6 | `Extent_and_Density_Per_City.md` | 603-604, 627 (3) | ✅ OPENED (Gate 11) |
| 7 | `DEVELOPER_RULINGS_LOG.md` | 1527-1528, 1602, 1612, 2095-2121 (31) | ✅ OPENED (`DR-85` item 5, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`) |
| 8 | `02_Spine.md` | 1-23, 89, 95-500 (430) | ✅ OPENED (Gate G's generator table; the frame) |
| 9 | `04_Phase_04_Ordinary_Life.md` | 1-414 | ✅ OPENED, read LAST (Gate 3) |
| 10 | `04_Phase_05_Relation_and_Geometry.md` | 1-381 | ✅ OPENED |
| 11 | `04_Phase_06_Meaning.md` | 1-403 | ✅ OPENED |
| 12 | `04_Phase_07_Order.md` | 1-455 | ✅ OPENED |
| 13 | `04_Phase_08_Making.md` | 1-425 | ✅ OPENED |
| 14 | `.t8_Step7_sweeps.md` | FULL (986) | ✅ OPENED; Q2 hits read in context |

The brief and the list agree on all 14 entries and spans. Refused: none. Off-list openings: none.

### Sheet validation (entry 2, as it stands today; sheet line N in Part I–II = `04` line N+66; the live source governs)

| # | Sheet line used | Cited source and line | Result |
|---|---|---|---|
| SV-1 | L4–5: Parts I–II at `04` L96–L419, Part I at L96, Part II at L288 | `04` L96, L288, L419 | **MATCHES** |
| SV-2 | L5: Part III begins at L423 | `04` L423 | **NOT CHECKABLE** (outside the admitted span 96-422; L421 is a rule, L422 blank) |
| SV-3 | L4: LAW 0 at `04` L5–L8; governing test at L84–L92 (sheet L13–26) | `04` L5–8, L84–92 | **NOT CHECKABLE** (outside the admitted span); the governing test is used only as Step_7.md L27–28 states it |
| SV-4 | L36–42 (Gate 0, with the outward clause) | `04` L102–108 | **MATCHES** word for word |
| SV-5 | L44–59 (Gate 1, the instrument discipline; three outcomes) | `04` L110–125 | **MATCHES** |
| SV-6 | L61–66 (Gate 2) | `04` L127–132 | **MATCHES** |
| SV-7 | L68–75 (Gate 3, the close point) | `04` L134–141 | **MATCHES** |
| SV-8 | L77–82 (Gate 4, the partner never a city of this nation) | `04` L143–148 | **MATCHES** |
| SV-9 | L84–88 (Gate 5) | `04` L150–154 | **MATCHES** |
| SV-10 | L90–101 (Gate 6; substitutes 3 and 4 only, `DR-142` item 2 as corrected) | `04` L156–167 | **MATCHES** (L101 = L167 verbatim) |
| SV-11 | L153 (Gate 8) | `04` L219 | **MATCHES** |
| SV-12 | L155–175 (Gate 9, runs twice) | `04` L221–241 | **MATCHES** |
| SV-13 | L186–218 (Gate 11, the division) | `04` L252–284 | **MATCHES** |
| SV-14 | L233–274 (Gate C, incl. the applied-list bullet) | `04` L299–340 | **MATCHES** |
| SV-15 | L276–291 (Gate F) | `04` L342–357 | **MATCHES** |
| SV-16 | L293–321 (Gate I, the 3:1 count) | `04` L359–387 | **MATCHES** |
| SV-17 | L323–337 (Gate P) | `04` L389–403 | **MATCHES** |
| SV-18 | L339–353 (Gate G) | `04` L405–419 | **MATCHES** |
| SV-19 | L361: Step 7's rules copied word for word from runbook L2941–L2944 | runbook L2941–2944 | **MATCHES in part:** sheet L364 = runbook L2942 verbatim. Sheet L363 (cut by the list) and L366 (past the admitted span; `wc -l` gives 366) were not read, so the copies of L2941 and L2944 are **NOT CHECKABLE** here |
| SV-20 | L359 (the Gate 10 pointer) | — | Not used (Gate 10 is Step 8) |

### Datasheet differences (the live source governs; recorded, not corrected)

| # | Datasheet line | Live source | Result |
|---|---|---|---|
| DD-1 | Step_7 L13: Gate 4, "Pick the partner most likely to fail it" | sheet L78 / `04` L144: "Pick the partner most likely to survive the swap" | **DIFFERS:** the datasheet's one-liner reads as the inverse of the source's rule. The source governs; Gate 4 below follows it |
| DD-2 | Step_7 L15: Gate 6 in-run "+ Part III.4 substitutes" | `04` L167: substitutes 3 and 4 only; 1 deferred; 2 not run | **DIFFERS** (incomplete; the corrected `DR-142` item 2 limit is missing) |
| DD-3 | Step_7 L19: Gate 10 points to "`Review_Panel` Tier U content" | sheet L359: corrected 2026-11-18, "a name no file has" | **DIFFERS** (stale pointer) |
| DD-4 | Step_7 L31: Kunlun's extent at Extent L627 | Extent L627: 148,497; 15; 21 | **MATCHES.** L631 (the census note), `Step_0.md` and `Step_1_and_2.md` are not on this list: NOT CHECKABLE |
| DD-5 | Phase_7 L22, L25: §22 Mandate 26.8% / Free 44.6% | rulings L2100 (`DR-147` item 1): 26.2% mandated, 43.6% free | **DIFFERS** (already recorded at Phase 7 DD-3, DD-5; correction scheduled after the run, L2101) |
| DD-6 | Phase_7 L24, L28: 31,106 + 7,777 = 38,883 | by hand: 103,688 × 0.30 = 31,106.4; × 0.075 = 7,776.6; 38,883 ÷ 148,497 = 26.18% | **MATCHES** `DR-147`'s 26.2% (the `16` source itself is not on this list) |
| DD-7 | Phase_7 L31, L40: 123,449 robots | Extent L627: Census I 148,497 | **Dated, labeled as such** on both lines; no difference in use |
| DD-8 | Phase_7 L17: the medical and economy files "not covered" | Phase 7 entries 14–15 | Both were on Phase 7's list and opened (Phase 7 DD-12): **DIFFERS** (dated) |

---

## Gate verdicts

| Gate | Verdict | One line |
|---|---|---|
| 0 | **PASS** | Every Q2 file claims PROPOSED, never complete; open items reconciled (stale ones go to Gate 3's errata). The tracker is not on this list: outward half NOT CHECKABLE |
| 1 | **PASS** | Every section each phase requires is answered, and every absence says why. The station-builder scan's terms have a gap (RF-1) |
| 2 | **PASS** | All five phases run `00b` with arithmetic; the vivid sub-populations are scoped |
| 3 | **FAIL** | Phase 4, read last, is broken or outrun at four points (Errata 1–4) |
| 4 | **PASS** | Partner: a generic crewed winter-over station on a high polar plateau. Weakest: Phase 8's axis, then Phase 7's |
| 5 | **PASS** | Flows coherent with the industry datasheet and the outpost; one destination unwritten (RF-4) |
| 6 | **PASS** | Within-location half only: no institution named twice; one possible overlap held by ruling (Q-6). Against-siblings half TERMINAL, not run |
| 7 | **NOT RUN** | Not assigned to Q2 (research accounting runs on the pick files) |
| 8 | **PASS** | Candidates named; pick: Phase 6 row 74 |
| 9 | **FLAG** | Second run fires twice on mechanisms this pass wrote (Q-3, Q-4) |
| 10 | **NOT RUN** | The Review Panel is Step 8 |
| 11 | **FLAG** | Density hand-checked and cleared. One scale flag: the store's form is taken from small-crew comparables (Q-5) |
| C | **FLAG** | Shared constants hold at source. Two station references need a ruling (Q-1, Q-2) |
| F | **PASS** | Type, band, status and temporal frame held; the Step −1 boundary sub-check is partly NOT CHECKABLE (REQ-1) |
| I | **PASS** | Originated 5 : Inflected 10, well under 3:1 |
| P | **N/A** | Runs on a parent's pass; this city has no written children |
| G | **PASS** | At least three independent generators, profiled separately, nine conflicts mined, nulls recorded |

---

## Gate by gate

### Gate 0 — Does the completion claim match the file?
*Question:* reconcile the claim against the file, and the file's open list against what has been resolved elsewhere; check the target, never the claim.
*Checked:* each file's status line (P4 L12, P5 L10, P6 L10, P7 L12, P8 L12); each file's open items against later files.
```
P4 L12: | **Status** | **PROPOSED; not declared complete.** Every recommended answer is PROVISIONAL |
P5 L10: - **Status:** PROPOSED; not declared complete. Every recommended answer is PROVISIONAL until the developer rules.
P6 L10: - **Status:** PROPOSED; not declared complete. Every recommended answer is PROVISIONAL until the developer rules.
P7 L12: | **Status** | **PROPOSED; not declared complete.** |
P8 L12: | **Status** | **PROPOSED; not declared complete.** Every recommended answer is PROVISIONAL |
```
*Reconciliation:* Phase 4 row 23 (REQ-7: Hwy 37's closure "Not met on this list") is answered in part by Phase 5 row 16 ("Step 3 row 92's
reading is now canon at its season"), while P4 rows 100 and 143 still say provisional "On Step 3's reading" (Erratum 2). Phase 4 Q-10
(trainees' return) is still open in P5 row 68 and P7 row 62: consistent. No file uses a scope word (*complete*, *unattended*). Forward
references to Step 7 (P4 row 208, P5 row 137, P6 row 142, P7 row 138, P8 row 132) are taken up at Gates 3 and 9 below.
*Verdict:* **PASS.** The outward half (a tracker's claims) is NOT CHECKABLE: no tracker is on this list.

### Gate 1 — Coverage
*Question:* is each applicable phase answered, not gestured at; was the instrument proved before any zero was trusted?
*Checked:* each phase's required sections. P4: A–E, the free share, band, axis. P5: 5a–5e (5b a null with its reason, L205). P6: A–E,
band, axis. P7: 7a–7d, sanction pricing, band, axis. P8: A–D, band. Every absence says why: P4 row 86 (no week, "none is sited here");
P6 row 90 (observance, null by ruling); P7 row 58 (justice TBD); P8 rows 28, 71, 79 (music, games, slang held by `DR-140`).
*Instrument check on the sweeps (entry 14):* section 1 returns hits in P5 and P6, so it reaches these files. **But its terms miss a form
I found by reading:** P7 L233 ("Never the real station's program as the instance") and L234 ("never the real station's history") are in
the swept set and were not hit. Section 1 seems to hit "operator" and "builder" only (P6 L266 was hit on "operator"). That is a term
never on the list (RF-1). Section 3 (American English) hits other files and none in Q2; my reading of all five spans found no British
spelling. Section 5 (the tower's name) is empty for all 67 files. No known positive was on my list to prove it, so the zero is
corroborated only by my full reading of the Q2 spans (RF-2).
*Verdict:* **PASS** for coverage. The term gap goes to Q4.

### Gate 2 — General population
*Question:* per `00b`, every finding, inherited ones included; dress, first impressions, music, visitor experience, per-population culture.
*Checked:* P4 rows 77, 190; P5 row 118; P6 row 111; P7 rows 9, 106; P8 §3 rows 80–89. Arithmetic hand-checked:
```
0.60 × 103,688 = 62,212.8 → 62,213 (41.9% of 148,497); 148,497 − 62,213 = 86,284 (58.1%)
62,213 + 15,553 + 44,809 + 15,553 + 10,369 = 148,497
```
Dress: general answer first (P8 row 54); the keepers' cold-room dress is scoped (P8 row 59, "never the city's general dress"). First
impressions and visitors: P5 rows 57–71, L261, all robot-general. Music: held (P8 row 28). Per-population culture: §22's faith sector is
"a labor share, never a believer share" (P6 row 58; P7 row 6). Band-1 inversion: n/a (Band 4).
*Verdict:* **PASS.**

### Gate 3 — Internal contradiction (Phase 4 read last; Phases 5–8 checked against it)
*Question:* check every other phase against Ordinary Life; close Phase 4's contradiction role.
*The detectors, as Phase 4, 6 and 7 hand them:* P4 row 208 (every rest warm; no meal; no living human; outdoors crossed; free share
43.6% of heads, not leisure; made night one or several, unsettled; no week; upkeep the commonest day; warmth never free; siligel by
shipment, provisional; dark-season rows provisional). P6 row 142 (no faith form, rite, holiday, disposal or burial form). P7 row 138 (no
government, law, sanction, price, school, ban form, free share as hours).
*Held, no contradiction:* every rest warm (P5 row 72, P6 row 36, P7 row 86, P8 row 19); no meal or food labor (P7 row 10, P8 rows 16,
19); no living human (P5 rows 53, 65; P6 row 74; P8 row 77); outdoors crossed (P8 rows 55, 66); 43.6% as heads (P6 sweep row 15, P7 row
14, P8 row 69); no week (P6 row 93); upkeep the commonest day (P7 row 9, P8 rows 42, 86); siligel provisional (P5 row 9, P7 row 13, P8
row 20); no faith form or disposal (P7 rows 6, 54; P8 rows 53, 78); no school or price (P8 rows 50, 116).
*Found (the source lines, quoted in part; "..." marks a cut):*
```
P4 L293: | 142 | **The scale of the outside: one road, one gate.** Every written route in runs along Hwy 37 through the one neighbor (spine rows 29, 32; Phase 2 row 75); ...
P5 L159: ... **So the earlier phases' reading of one way in, through the one neighbor, narrows:** ... from the northeast a traveler reaches the city along Hwy 37 from the northeast neighbor, or by Hwy 22 through the dual-junction, without passing the launch neighbor *(split S-3; Q-11)* ...
P4 L223: | 100 | **The season's worry: the store** (provisional). On Step 3's reading, Hwy 37 closes through the deep polar night; ...
P5 L161: ... **Step 3 row 92's reading is now canon at its season;** the length, and who closes it, are not written (REQ-3; Q-18). ...
P4 L294: ... **the population that meets the polar night is the one present when the road closed, plus any robot made here, for about 131 days** ...
P8 L273: | 70 | ... The dark: for about 131 days the same company, plus any robot made here, on the store, with no newcomer (Phase 4 rows 127, 143; Phase 5 row 16). ...
P7 L281: ... The closure's length is unwritten (REQ-1); the polar night is about 131 days, and the closure is not stated to match it (Q-13; RF-4) ...
P4 L201: ... **Whether the city keeps one night or several by coordination is not settled** (am. row 129; Phase 3 row 144; split 5; Q-2). ...
P4 L256: ... The night is kept by the clock, so **the city dreams on schedule, all at once, each alone.** ...
P5 L267: ... a robot still in the city when it shuts is carried through the dark on the store, takes her warm charge at the clock's hour with everyone else, ...
```
Phase 5 recorded the first item itself (P5 row 105, "Narrowed"), so it is a known revision, not an unseen one; Phase 4's text still
carries it. The third item is a real contradiction: two files make the closure's length equal to the polar night's, and two hold it
unwritten. The fourth is a contradiction inside the detector itself.
*Verdict:* **FAIL** (Errata 1–4). Gate 3 closes Phase 4's contradiction role here, with those four errata open.

### Gate 4 — Swap test
*Question:* would each finding survive unchanged on a comparable location? Pick the partner most likely to survive the swap, never a
city of this nation; record the weakest.
*Partner:* **a generic crewed winter-over research station on a high polar plateau, closed to transport through the polar night**, chosen
because it shares the dark, the cold, the seasonal store and the observing work. This is the partner most likely to expose a shared answer
(the partial cover for a deferred Gate 6).
| Finding | Survives the swap? |
|---|---|
| P5 axis (row 101): "a shared door and a lethal edge" | **No:** the partner's own people are the humans the edge kills |
| P6 row 74: the early dead whom no human mourner can ever reach | **No:** rests on `DR-147`/`DR-148` and a robot-only city |
| P4 axis (row 178): the warm charging hour | **In part:** the partner keeps a clock-made night, but its day turns on meals and sleep, not charge |
| P5 row 72: a visitor becomes a member when the road shuts | **In part:** whoever is on site at the last departure winters over. What survives the swap is the unannounced, unselected joining |
| P6 axis (row 99): keeping what the cold cannot | **Largely:** any polar observatory loses an unobserved night; only §22's booked/unbooked split and the burial owe nothing to the swap |
| P7 axis (row 94): order follows warmth, clock and closure | **Nearly unchanged:** heated buildings, an agreed clock and a winter closure are the partner's order too |
| **P8 axis (row 92): matter mended, record made** | **Nearly unchanged: the weakest.** A remote station mends imported equipment and makes records. P8 row 93 concedes "In parts, yes"; its distinct parts (eating is warming; no breath) are national robot physiology, not this place |
*Verdict:* **PASS.** Weakest: P8 row 92, then P7 row 94. Handed to Step 8.

### Gate 5 — Cross-location consistency
*Question:* export/import coherence (read from canon such as the Division of Industry); shared-environment consequences; new categories
named and cross-referenced.
*Checked:* the Phase_7 datasheet's sectors (L23: astronomy 60, ice core 15, religious 15, medical/facility 10) against the outward flows.
No manufacturing sector is listed, and the pass sites the one made export, chambers, **outside the city's edge** at the shared outpost (P7
row 12; P8 row 39). The sweep's "no ... manufacturing at all" (DS L31) is answered on the city's own terms (P7 row 18). Imports (heat,
charge, siligel, spares, training) match the datasheet's structurally different baseline (DS L37–38, by reading only; that model is
superseded). Emissions: warmth and light into the observing layer (P4 row 191 (c)); sound outdoors (P8 row 29); transmissions (P7 row
29, candidate). Discards: "go into the ice" (P4 row 96; P5 row 86; P8 row 38, comparable standing). **Where they arrive is not written**
(RF-4). New categories named and cross-referenced: the post-mortem apparatus (`DR-148`), the made night, the fetch, the free share, the
booked and unbooked halves.
*Verdict:* **PASS**, with RF-4 handed forward.

### Gate 6 — Duplicate institutions (within-location half only)
*Question:* does this pass name two institutions that are the same institution twice?
*Checked:* the fetch (P6 row 36; P7 row 30) and rescue as work (P4 row 107): one institution, cross-referenced. The hub's relay hardware
(P5 row 25) and the national inter-subnet relay (P5 row 26): two layers in series, not one job twice. The road's localized tier and
"whoever is there" (P5 row 45; P7 row 31): one role. The Watchers' congregation point and the placeholder-named faith's devout minority
(P6 rows 44, 50): two faiths. Whether they are the same people is already open at P6 Q-18. **Possible overlap:** §22's "altitude-legacy
medical/facility maintenance" sector (10,369; P7 row 7) beside the baseline's upkeep remainder (42,470; P7 row 3). Both may name facility
upkeep. The first is held as a share only (`DEC-1202`), so no duplicate is written (Q-6). Part III.4 in-run substitutes: each phase's
peer-free test uses real-world comparables (sub 3: P4 row 179, P5 row 102, P6 row 100, P7 row 95, P8 row 93). The generator-conflict
method (sub 4) is the spine's CF-1 to CF-9. Substitute 1 is deferred (P5 L205).
*Verdict:* **PASS.** The against-siblings half is TERMINAL and is not run.

### Gate 7 — Research accounting
**NOT RUN:** not among Q2's gates. It runs on the pick files, outside this sub-unit's files.

### Gate 8 — Standout recorded (candidates)
1. **P6 row 74 (pick):** "it is a burial that only those not of their kind can tend". It is derived from three canon lines (`DR-147`
   item 2; `DR-148` item 2; physiology L379 via P6), it fails every swap (Gate 4), and it adds a consequence no ruling stated: no human
   mourner can ever stand at those graves.
2. P5 row 72: membership by wintering, a mechanism with no ceremony, derived from the closure and the store. Provisional, and it partly
   survives the swap.
3. P5 row 66: the city cuts the national road in two for every human body. Held as an inference (P5 Q-2).
4. P7 row 40: in the dark, authority from outside arrives as signal only.
*Verdict:* **PASS** (candidates for Q4; the pick is reader A's).

### Gate 9 — Asymmetry (second run on the mechanisms Q2 wrote)
*Question:* for every threshold, gate, conversion, verdict, admission or status change: does it run both ways; what of the one it decides
against; is there a route back?
| Mechanism | Against whom | Written? | Route back |
|---|---|---|---|
| Visitor → member at the closure (P5 rows 72–76) | the robot held against her plan; one who must leave in the dark | yes (P5 row 74) | the road reopens |
| **The same, for a member absent at the closure** (trainee ~5,000 km away, P4 row 155; outpost staff at the airfield, P5 row 21; haulers, P5 row 64) | a member away when the road shuts, counted (or not) "by being inside" (P7 row 33) | **no** | **unwritten** (Q-3) |
| The fetch (P6 row 36; P7 rows 30, 43) | the fetchers (P7 row 68 (a)); the robot out at the hour of rest (P4 row 146) | yes | — |
| **The fetch against the chosen stillness** (the unrequired watcher, P6 row 61; P7 row 77; "nobody forbids it") | the resident who stays out on purpose: "fetched, not waited for" overrides her choice | **no** (only a hook, P7 row 83) | **unwritten** (Q-4) |
| The clock (P7 rows 22, 66) | the out-of-step trades (P7 row 75); the newcomer (taught, unpunished) | yes | — |
| Lean-dark shedding (P6 rows 83, 86; P7 rows 23, 49) | the record; the keeper who will not stop | yes | none for a lost night, by physics (P6 row 86) |
| The booked half's withdrawal (P7 rows 24, 47) | the keepers | yes: "no local recourse written" | none written |
| The human edge (P5 rows 53, 66, 77) | every human | yes; the "no route back" is perceived (P5 row 119 (b)) | none, by physics |
| Placement outside every sector (P4 rows 133, 148; P7 rows 34, 46, 68) | the unplaced resident | yes: "placelessness or rescue, never expulsion" | the road, as an exit only |
| Exclusion in the dark (P7 rows 87, 90) | one who must leave (P4 row 153) | yes | the road reopens |
*Verdict:* **FLAG.** The second run fires twice, both on mechanisms written by membership-by-presence and by the fetch (Q-3, Q-4). This
is the transferable pattern the gate names: a membership mechanism with no author has no appeal process either.

### Gate 10 — The Review Panel
**NOT RUN:** Step 8.

### Gate 11 — Plausibility
*Question:* would a person do this, at this cost, for this reason, and whose behavior is described? The mechanical sub-check: population ÷ area.
*Raw (entry 14, section 6, whole):*
```
L603: | City | Subnet | Census I | @10k | @7k | Site |
L627: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
```
*Hand-checked row (entry 6 L627, read myself):* 148,497 ÷ 15 = 9,899.8; 148,497 ÷ 21 = 7,071.3; and 148,497 ÷ 10,000 = 14.85 → 15,
÷ 7,000 = 21.2 → 21. So the extent was built from the population at the band's assumed densities. The division returns its own input, and
no divergence can be declared (as spine row 63 and P4 row 138 already say). This is Kunlun's own figure only, with no rank.
*Flagged:* **scale.** The seasonal-pulse-and-store form (P4 rows 96, 100, 143; P5 rows 50, 72; P8 rows 18, 20) comes from comparables
that describe small station crews (Step 3 rows 3, 240, via those rows). Here it is asserted of 148,497 robots on one road with one stop
and a closure, and no volume is written (Q-5). Also flagged, and already recorded by the pass: robot upkeep at raw flat national rates
(1,856 + 483) in the city's hardest conditions (P4 row 97, RF-3 there).
*Cleared:* 62,213 in astronomy read broadly (P7 row 4); the coat all year (P8 row 54); no meals (P4 row 87); the fetch (P7 row 30); a human
unable to pass the city's stretch of Hwy 37 (P5 row 66); privacy costing warmth (P7 row 80); the visitor becoming a member (P5 row 72), as
a behavior. *This is the weakest gate, run by the same faculty that reads the pass; reported as such.*
*Verdict:* **FLAG.**

### Gate C — Canon check, federated
*Question:* the four-question check across all three tiers; shared constants at the source; ruling applied-lists; files opened named.
*Shared constants at source (hand-checked):*
```
rulings L2100: §22 of the industry sheet (`16`) governs: 26.2% mandated, 43.6% free
103,688 × 0.375 = 38,883.0 ; 38,883 ÷ 148,497 = 26.18% ; 64,805 ÷ 148,497 = 43.64% ; 148,497 − 44,809 = 103,688
Extent L627: Census I 148,497 (used by P4–P8 throughout)
```
Polar night ~131 days, midnight sun ~133, 264 without edges (spine L121–122) carried unchanged in P4 rows 82, 141 and P7 row 95. 15.09%
(spine row 33 = P7 row 82). ~1,200 km+ (P4 row 142 = P7 row 87).
*`DR-147` applied-list:* "no phase writes the city's function as unordered or its free share as 69.8%". Every Q2 file holds it (P4 rows
165, 181; P5 row 49; P6 row 37; P7 rows 2, 99; P8 row 33). Lagging: the Phase_7 datasheet (DD-5), already scheduled for after the run
(rulings L2101). `DR-148` item 3 (ancestry only, no one named): P6 row 70 holds it. `DR-148` item 1 and `DR-149` (monument, apparatus):
P6 rows 71, 87; P8 row 53 hold them.
*Station-builder scan (entry 14, section 1), every Q2 hit read in context. Raw output, excerpted (271 lines omitted: they are in files
outside Q2, or the TOTAL line):*
```
04_Phase_05_Relation_and_Geometry.md:62: | **P** `City_National_Connections.md` (entry 18) | **OPENED; span ends mid-entry.** The city's own section (L317–330): six ties, the sixth cut at L330. The file's not-an-input note (L12–16) and method (L25–27) applied: 
04_Phase_05_Relation_and_Geometry.md:72: | SV-1 | NNS sheet L8–13 (the station-builder is a GPS coordinate only; founders only from the Register, `DR-19`) | `No_National_Stereotypes.md` (Timeline repo), no line cited for this section | NOT CHECKABLE (no line ci
04_Phase_05_Relation_and_Geometry.md:73: | SV-2 | NNS sheet L37–43 (builder ≠ exile origin) | same file, no line given | NOT CHECKABLE (no line given) | C 237 |
04_Phase_05_Relation_and_Geometry.md:79: | SV-8 | Founders sheet L45–48 (founders only from the Register; a spec's founding line naming the operator is not evidence) | project `CLAUDE.md` L109–129 | **SOURCE MOVED** (B: L109–129 now hold other text; the passage
04_Phase_05_Relation_and_Geometry.md:344: **T4 - SHED:** the composition's tiers and per-nation rows, the founding stocks beyond the launch, and the language tier; the climate table, the sky's bands, aurora, geomagnetic figures and the observing year; the sensor
04_Phase_06_Meaning.md:266: | 75 | **(b) The makers of the inherited record** | The city keeps the station's records every night, but the people who made them are never a prior population (Step 1 row 30) and no practice crossed (`DR-25`): **remembe
04_Phase_06_Meaning.md:457: | RF-14 | The makers kept as record, not as people (row 75) | Shape only; no operator named | A RF-7 |
```
In context: P5 L62, L72–73, L79 and L344 are method records (a not-an-input note, sheet checks, a shed list). Clear. P6 L457 lies outside
the admitted span and was not read. **P6 L266 (row 75):** it places the record's makers, the real station's people, in the section "Who is
not mourned properly", and closes "No operator is named (`DR-19`)". That clause is a denial-form mention of the operator inside a
finding (Q-2). **Not hit by the scan but read (RF-1): P7 L233–234**, "Never the real station's program as the instance" and "never the
real station's history". These are denials that the real station's program or history explains the sector's signature (Q-1).
*Files opened:* every Q2 file names its canon openings by path and span. Negative results lean on the orchestrator's named searches (P7
L74–80, by folder path, the universe repo included). Rank-order conflicts are stated, not resolved (P5 Q-4 airport listing; P4 row 160
against am. row 177).
*Verdict:* **FLAG** (Q-1, Q-2). Otherwise passes.

### Gate F — Frame integrity
*Question:* type, band, status and temporal frame, each against the frame's declaration.
*Type:* Settlement ("Phase 8 is mandatory for a Settlement", P8 row 94). Phase 5 (381 lines) is shorter than Phase 8 (425 lines), but that
symptom is the Corridor test and does not apply. *Band:* 4, Census I 148,497, stated in P4 §7, P6 row 95, P7 row 91, P8 row 94; the
decomposition is deferred by ruling and each says so. *Status:* at the height. P5 5b is a null with its reason (L205), and no earlier-state
comparison runs. *Temporal:* pre-war clauses only (P5 rows 18, 21; P7 row 12; P8 row 39). Post-war lines are shed (P5 L344). Later-era
"remnants" is recorded and not used (P7 row 73). The tower is referred to by role only, and the tower-name sweep (section 5) is empty.
Contract exclusions are honored where the phases cite them: spec L175, L193, L195, L223 (P6 row 60); L207 demoted (P8 DD-5); L215 held
(P7 row 7); L205 first sentence only (P5 row 22). The datasheet's ask (Step_7 L33–35), to verify the `Step_-1.md` boundaries throughout
Step 4, is **NOT CHECKABLE in full**: neither that file nor the contract's §5 is on this list (REQ-1).
*Verdict:* **PASS** (partial sub-check noted).

### Gate I — Inheritance classification
*Question:* is every element correctly classed? Count; Originated > ~3:1 over Inflected is a stop.
| Element | Class |
|---|---|
| Robot-care training; the national language; currency and calendar (unwritten); §22's sectors and mandate; the faith placements (roster, folder) | determined |
| The made night (the national shared night, kept by clock); warmed charging places (the cold file); the fetch (rescue as work); formation beside a keeper (the mentor bond); the ban as locally applied; the road call ("whoever is there"); warmth by national category; the crossing customs (the cold file's costs); all-year dress (national clothing); the coolant habit (open) | inflected (10) |
| Membership at the closure; the post-mortem apparatus (by ruling, form reserved); the joint outpost; the unrequired watch (candidate); the instrument log (candidate) | originated (5) |
| The 10% altitude-legacy sector | unclassable (held, `DEC-1202`): a flag, carried as Q-6 |
*Count:* 5 : 10, under 3:1. The pass does not class explicitly except P8 §1 (native / national / transplanted), which matches this
table. The originated elements went to Gate 6: no duplicate.
*Verdict:* **PASS.**

### Gate P — Parent reconciliation
**N/A:** it runs on a parent's pass, and this city has no written children.

### Gate G — Generator honesty
*Question:* three or more independent generators, each profiled before comparison, conflicts mined, nulls recorded, deficit researched
after the profile, the Unrecognized Instrument run after.
*Evidence (spine):* independence stated with shared roots counted once (L97–105). G2, G3, G4, G7 and G5 are profiled by quadrant
separately (§1.1–1.5; G8 counted once, L235). CF-1 to CF-9 run through the both-are-true test, two left open (L316). Nulls kept: G4's
tolerance "silent ... A null from an available generator is data" (row 23); G7's (row 27); G6 "none is sited here" (L89). Deficit research
is handed to Step 3 after the profile (rows 65–68), and the Unrecognized Instrument runs "after this profile and never before" (row 67).
Q2 files: each opens with a "Generators used" line (P4 L77–84, P5 L64, P6 L75–82, P7 L82–88, P8 L77–82). G7 at the spine was a
names-only placeholder, re-profiled in the amendment (not on this list).
*Verdict:* **PASS.**

### Generator-vocabulary sweep (entry 14, section 2). Raw output, excerpted (598 lines omitted: they are in files outside Q2, or the TOTAL line):
```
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
04_Phase_05_Relation_and_Geometry.md:64:generator
04_Phase_05_Relation_and_Geometry.md:146:unbooked
04_Phase_05_Relation_and_Geometry.md:147:unbooked
04_Phase_05_Relation_and_Geometry.md:186:capability
04_Phase_05_Relation_and_Geometry.md:286:capability
04_Phase_05_Relation_and_Geometry.md:305:unbooked
04_Phase_05_Relation_and_Geometry.md:316:unbooked
04_Phase_05_Relation_and_Geometry.md:340:operating system
04_Phase_05_Relation_and_Geometry.md:344:unbooked
04_Phase_05_Relation_and_Geometry.md:370:capability
04_Phase_06_Meaning.md:76:unbooked
04_Phase_06_Meaning.md:103:unbooked
04_Phase_06_Meaning.md:195:unbooked
04_Phase_06_Meaning.md:247:unbooked
04_Phase_06_Meaning.md:281:unbooked
04_Phase_06_Meaning.md:282:unbooked
04_Phase_06_Meaning.md:283:unbooked
04_Phase_06_Meaning.md:319:unbooked
04_Phase_06_Meaning.md:328:unbooked
04_Phase_06_Meaning.md:338:operating system
04_Phase_06_Meaning.md:339:unbooked
04_Phase_06_Meaning.md:387:unbooked
04_Phase_06_Meaning.md:389:unbooked
04_Phase_06_Meaning.md:452:unbooked
04_Phase_06_Meaning.md:495:unbooked
04_Phase_07_Order.md:180:freedom margin
04_Phase_07_Order.md:222:signature instance
04_Phase_07_Order.md:233:signature instance
04_Phase_07_Order.md:238:signature instance
04_Phase_07_Order.md:240:capability
04_Phase_07_Order.md:240:unbooked
04_Phase_07_Order.md:248:unbooked
04_Phase_07_Order.md:299:capability
04_Phase_07_Order.md:338:capability
04_Phase_07_Order.md:339:unbooked
04_Phase_07_Order.md:388:unbooked
04_Phase_07_Order.md:397:operating system
04_Phase_07_Order.md:397:unbooked
04_Phase_07_Order.md:471:unbooked
04_Phase_07_Order.md:535:unbooked
04_Phase_07_Order.md:554:unbooked
04_Phase_08_Making.md:82:generator
04_Phase_08_Making.md:174:capability
04_Phase_08_Making.md:211:capability
04_Phase_08_Making.md:217:capability
04_Phase_08_Making.md:309:operating system
```
In context (admitted lines; the hits past each span were not read): each is a method line (the MUST OPEN rows, "Generators used",
`00b`'s "signature instance", `00d`'s "operating system", the capability reading), a sheet check, a canon quotation (P5 L286 and P8 L217:
the airport file's "capability of their own"; P8 L211: "a flat capability"), or the pass's own accounting term ("unbooked", for §22's
split). No defect is found in Q2's admitted lines. Section 3 (American English): 16 hits, none in Q2. Section 4 (other-location names):
the whole output lists 7 files, none in Q2.

---

## Errata (PROPOSED; each enters the Review Panel's brief as a fact)

1. **P4 L293 (row 142)** and **P4 L277 (row 131).** *Source line:* "Every written route in runs along Hwy 37 through the one neighbor";
   "Arrives along Hwy 37 through the one neighbor". *Contradicted by:* P5 row 14 (Highways L61, L156, L171, L296; CRD L283). *Corrected
   statement:* "One road, reached from both sides: from the southwest through the launch neighbor and the airfield; from the northeast
   along Hwy 37, or by Hwy 22 through the dual-junction (Phase 5 row 14)." Adoption follows P5 Q-11.
2. **P4 L106 (row 23), L223 (row 100), L294 (row 143).** *Source line:* the closure is provisional "On Step 3's reading"; "every
   dark-season row stays provisional". *Corrected statement:* "Hwy 37's seasonal closure through the deep polar night is canon (Highways
   L174, via Phase 5 rows 16, 112); its length and who closes it are unwritten (Phase 5 REQ-3)." The store's form stays provisional.
3. **P4 L294 (row 143)** and **P8 L273 (row 70).** *Source line:* the dark's company holds "for about 131 days". *Contradicted by:* P5
   row 16 (length unwritten) and P7 row 40 ("the closure is not stated to match it"). *Corrected statement:* "through the closure, whose
   length is unwritten (Phase 5 row 16; Phase 7 row 40), inside a polar night of about 131 days".
4. **P4 L256 (row 119)** and **P5 L267 (row 72).** *Source line:* "the city dreams on schedule, all at once"; "takes her warm charge at the
   clock's hour with everyone else". *Contradicted by:* P4 rows 83, 170 and the detector at row 208 (one night or several, unsettled).
   *Corrected statement:* "the city dreams at the hour its clock sets (one night or several, unsettled: Phase 4 Q-2)"; and "takes her warm
   charge at the hour the clock sets for her".

---

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 1 | **Q4** | Errata 1–4 (Gate 3 FAIL), for `07_QA_Gates.md` |
| 2 | **Q4** | The station-builder scan's term gap (RF-1) and the unproved tower-name zero (RF-2): re-run section 1 with "real station" and "station's" added, and prove section 5 against a known positive outside this list |
| 3 | **Q4** | DD-1 to DD-3 (the Step_7 datasheet's Gate 4 inversion, Gate 6 substitutes, Gate 10 pointer); SV-19's unread copies (sheet L363, L366) |
| 4 | **Step 8** | Gate 4's weakest findings: P8 row 92, then P7 row 94. The panel should press them as could-be-anywhere |
| 5 | **Step 8** | Gate 9's two fires (Q-3: the member absent at the closure; Q-4: the fetch against chosen stillness), for the Passer-Through and the Neighbor |
| 6 | **Step 8** | Gate 11's scale flag (Q-5) and its cleared list, so a later catch can be checked against what this gate looked at |
| 7 | **Step 9** | Record Gate 3's close of Phase 4's contradiction role with Errata 1–4 open, and Gate 9's second run as fired |
| 8 | **Terminal check** | Gate 6's against-siblings half; P5's dropped rankings (P5 L381) |

## Questions for the developer (PROVISIONAL)

- **Q-1.** P7 L233–234 write "Never the real station's program as the instance" and "never the real station's history". Does the
  station-builder denial rule (`DR-19`; runbook L2944) reach a denial about the real station's program or history (`DR-28`)?
  *Recommended:* yes; strike both clauses and keep "no practice crossed (`DR-25`)" and "inherited research (`DR-26`)". The guard belongs
  in the method, not in the finding.
- **Q-2.** P6 row 75 lists the inherited record's makers under "Who is not mourned properly" and adds "No operator is named". *Recommended:*
  keep only "the maker absent from the record" as a fact about records (am. row 236). Take it out of the death section, and strike the
  operator clause.
- **Q-3.** Is a member who is away when the road shuts (a trainee, outpost staff, a hauler) carried and laid in for, or counted out like a
  stranger? *Recommended:* write the against side as unwritten in Phase 7's forms, held for after the DCI. Do not invent a rule in-run.
- **Q-4.** The fetch ("fetched, not waited for") meets the permitted, chosen stillness of the unrequired watcher. May she decline the
  fetch? *Recommended:* record it as an open tension; its form waits for the DCI. Step 8 should press it.
- **Q-5.** The store's seasonal form rests on small-crew comparables and is asserted of 148,497 robots. *Recommended:* keep it provisional
  and size it after the run together with the heat question (P5 Q-3).
- **Q-6.** May §22's 10% "altitude-legacy medical/facility maintenance" sector and the baseline's upkeep name one job twice?
  *Recommended:* settle it when spec L215 is revised after the run (`DEC-1202`); no in-run action.

## Reserved findings

- **RF-1.** The station-builder sweep's terms (evidently "operator" and "builder") do not match "the real station's ...". P7 L233–234 were
  in the swept set and not hit.
- **RF-2.** The tower-name sweep is empty for all 67 files. With no known positive on this list it is unproved; the Q2 zero is corroborated
  by reading only.
- **RF-3.** The Phase_7 datasheet's §22 figures (26.8% / 44.6%) lag `DR-147` (26.2% / 43.6%); correction is scheduled after the run.
- **RF-4.** Discards "into the ice": where they arrive (the dome's ice moves about 10 cm a year, P4 row 106) is not written. They are a
  shared-environment consequence of comparable standing.
- **RF-5.** Gate 8's pick (P6 row 74) leans on canon given by ruling; the pass's own contribution is the consequence, not the fact.

## Requests

- **REQ-1.** For Gate F's temporal sub-check: `Step_-1.md` and the contract's §5 boundary table, for Q4 or another sub-unit to verify
  against Step 4 in full.
- **REQ-2.** The sweep script's term list for section 1, so its reach can be proved rather than inferred.

---

## PROOF blocks

*Note: entry 7's block is placed first because its L1 carries names the brief forbids and must be followed by an EXEMPT line; nothing
follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 1527-1528,1602,1612,2095-2121
LINES: 31
L1: | **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
LMID: ## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: §22 of the industry sheet (`16`) governs: 26.2% mandated, 43.6% free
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
QUOTE: Divide the population by the area. That is the whole technique.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2936-2977
LINES: 42
L1: # Step 7 — QA
LMID: > 2. **Verify by spot-check, not by re-reading the logic.** The wrong column survived four readings of the
LLAST: 
QUOTE: Read every hit in context.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-422
LINES: 327
L1: # Part I — The carried gates
LMID: > faculty that produced the error. **Record what it flagged *and* what it cleared**, so a later external catch
LLAST: 
QUOTE: A gate that only ever reports success is not being run honestly.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md
LRANGE: 1-20,22-46,48-54
LINES: 52
L1: # Kunlun — Datasheet · Phase 7 (Order)
LMID: | Why ice core is half, not zero | Corrected from an "under-argued as pure science" reading — Dome A holds some of the oldest ice on Earth; the half-split keeps the paleoclimate-for-its-own-sake portion free | `16_Per_City_Three_Tier_Run.md` §22 |
LLAST: counterculture derivation, sanction-proportionality pricing — this phase's actual content.
QUOTE: §22's own individual determination (Mandate 26.8% / Free 44.6%) ran later and is the governing figure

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
QUOTE: The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-414
LINES: 414
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 89 | **Warmth is a place, and the warm rest room is the commons** (candidate). Outside, every monthly mean is below −34 °C; warmth exists only where it is built and paid for, from one supply (spine rows 7–8; Step 3 row 5; Phase 3 row 89). So the shared spaces of ordinary life are the warm ones, where residents rest and charge side by side; the outdoors is a corridor between warm rooms. **Entered:** warm, lit, dry, static at the door handle (Step 3 row 49) | Phase 3 rows 89, 115; Step 3 rows 5, 49, 268 | candidate | A68 · B168, B187 · C288 |
LLAST: | 209 | **After the run** | Datasheet Phase_4 corrections (rows 64–65, 67, 72–73; Q-8); the robot sheet's long-life-tier and ancestry source (row 52; Q-4); README L70–71's wording against rel. sheet L40 (row 55); §22 L2318 and L2283 (row 75); am. row 177 against 09 L50 (row 160; Q-7) | rows 52, 55, 64–65, 67, 72–73, 75, 160 | A165 · B245 |
QUOTE: the made night is unsettled as one or several (row 170)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md
LRANGE: 1-381
LINES: 381
L1: # Kunlun — ULM Step 4, Phase 5: relation and geometry
LMID: 
LLAST: - **The terminal differentiation check:** the measures dropped here: "only two 100%-robot cities", "two loneliest", "highest station", "hardest route ... by a wide margin", "one of the only facilities" (RF-8, RF-9). *(A 79.)*
QUOTE: the length, and who closes it, are not written (REQ-3; Q-18).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
LRANGE: 1-403
LINES: 403
L1: # Kunlun — ULM Step 4, Phase 6: meaning
LMID: *Two source trees, kept apart (DS L23–24): the robot-religion roster (`Factions/Robot_Religions/`) and the faith-research folder. They
LLAST:   Q-6); Rituals L44–45 and README L142–143 (Q-16); `DR-140`'s heading wording (Q-1). *(A, B, C)*
QUOTE: it is a burial that only those not of their kind can tend.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 1-455
LINES: 455
L1: # Kunlun — ULM Step 4, Phase 7: order
LMID: | # | Finding | Grounds | Standing | Src |
LLAST: | 140 | After the run | Datasheet corrections (DD-2, DD-3, DD-5, DD-6, DD-13); `16` L2318's stale halves; the README L70–71 lag (SV-3); the roster sheet's L16 era and the `Megacorps` README's L1, L3, L5 (SV-15); the roster sheet's L97 against span lists (SV-24); `08` L1's pointer in the roster index (SV-19) | B288 · C311 |
QUOTE: The closure's length is unwritten (REQ-1); the polar night is about 131 days, and the closure is not stated to match it (Q-13; RF-4)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md
LRANGE: 1-425
LINES: 425
L1: # Kunlun — ULM Step 4, Phase 8: making
LMID: | 35 | **What the conditions demand of the record as a thing.** It is kept cold, since the keepers' own warmth is the holdings' one warming hazard (am. row 145); it is taken out only across a crossing that waits out condensation (Step 3 row 43); it is handled in dry warm rooms where static destroys electronics and ice gives no earth (Step 3 row 49; Phase 3 row 97), so handling and earthing are an indoor discipline | am. row 145; Step 3 rows 43, 49; Phase 3 row 97 | Proposed; comparable | A-28; C-230 |
LLAST:   (the sheet's separate-inputs clause, Q-2).
QUOTE: The dark: for about 131 days the same company, plus any robot made here, on the store, with no newcomer (Phase 4 rows 127, 143; Phase 5 row 16).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md
LRANGE: FULL
LINES: 986
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K10.md:49:generator
LLAST: ```
QUOTE: 148,497 ÷ 15 km² = 9,900 per km² (the @10k column)
