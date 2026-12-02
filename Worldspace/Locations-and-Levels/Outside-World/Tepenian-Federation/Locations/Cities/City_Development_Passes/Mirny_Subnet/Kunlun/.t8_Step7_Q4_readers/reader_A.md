# Kunlun — ULM Step 7 (QA: the gates), the synthesis (Q4) — T8 Round 1, reader A

*Status: PROPOSED; not declared complete. Every recommended answer is PROVISIONAL. No pass file was edited. Kunlun is described on its own
terms; no other location is named, ranked or used as a baseline. The national tower is referred to by its role only.*

*Citation convention. The three sub-unit files are Q1, Q2, Q3. Their items are cited as `Q1/row 115`, `Q2/e1` (Q2's erratum 1),
`Q3/E-5`, `Q1/Q-9` (Q1's question 9), `Q2/RF-5`, `Q3/REQ-6`, `Q2/HF-2`. This file's own series run from 1: errata 1–22, flags F1–F12,
disagreements D1–D16, handed-forward rows H1–H14, questions Q-1 to Q-5, reserved findings RF-1 to RF-6, requests REQ-1 to REQ-5. Raw
evidence is cited by sub-unit and row, not pasted again; the one raw block below is entry 7's, which no sub-unit had.*

## 0 · Reading log
- (started) brief read in full; list file read (7 entries, matches the brief).
- Entry 1 Step_7.md, whole, 39 lines by wc -l (line 39 is the last real line). First line 1 "# Kunlun — Datasheet · Step 7"; middle line 20 "| 11 | Plausibility |"; last line 39 "Tier C figures, which several". DONE.
- Entry 2 00_RUNBOOK.md 2936-2977, 42 lines, one Read. First 2936 "# Step 7 — QA"; middle 2956 "> 2. **Verify by spot-check"; last 2977 blank (checked). DONE.
- Entry 3 04 96-422, 327 lines, one Read. First 96 "# Part I — The carried gates"; middle 259 (checked); last 422 blank (checked). DONE.
- Entry 4 Q1, whole, 709 lines (wc -l), two Reads (1-360, 361-709). First 1 "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q1"; middle 355 "pick as changed, ornamented, withheld" (checked); last 709 "| 236 | Am. row 239's omission" (checked). DONE.
  - Notes Q1 verdicts: 0 FAIL, 1 FLAG, 2 PASS, 3 FAIL, 4 PASS, 5 FLAG, 6 NOT RUN, 7 FLAG, 8 PASS (candidates), 9 FLAG, 10 NOT RUN, 11 FLAG, C FAIL, F FLAG, I FLAG, P N/A, G PASS. Errata 1-6. Q-1..Q-10, RF-1..RF-11, REQ-1..REQ-7. Handed to Q4: rows 147-154, 158.
- Entry 5 Q2, whole, 751 lines (wc -l), two Reads (1-380, 381-751). First 1 "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q2: Phases 4 to 8"; middle 376 is blank (checked); last 751 "| 12 | Gate 4 partner rationale" (checked). DONE.
  - Notes Q2 verdicts: 0 FAIL, 1 PASS, 2 PASS, 3 FAIL, 4 PASS, 5 FLAG, 6 FLAG, 7 NOT RUN, 8 PASS (P5 row 72; alt P6 row 74), 9 FLAG, 10 NOT RUN, 11 FLAG, C FAIL, F FLAG, I PASS, P N/A, G PASS. Errata 1-6 (6 = Phase_7 datasheet lag, shared with Q1 e6). Q-1..Q-10, RF-1..RF-7, REQ-1..REQ-7, HF-1..HF-10.
- Entry 6 Q3, whole, 805 lines (wc -l), two Reads (1-400, 401-805). First 1 "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q3: Phase 4 again"; middle 403 "P10 L352 (row 166): Line's Landing" (checked); last 805 "| 270 | P9 row 35's proposed wording (E-11)" (checked). DONE.
  - Notes Q3 verdicts: 0 FAIL, 1 FAIL (instrument), 2 FAIL, 3 FAIL, 4 PASS, 5 FLAG, 6 FLAG, 7 NOT RUN, 8 PASS (the human split, SA §7), 9 FLAG, 10 NOT RUN, 11 FAIL, C FAIL, F FLAG, I PASS, P N/A, G PASS. Errata E-1..E-16 (E-16 = Phase_7 datasheet lag again). Q-1..Q-9, RF-1..RF-8, REQ-1..REQ-6.
- Entry 7 sweeps run 2, whole, 2193 lines (wc -l). Reads 1-220, 221-480, 481-730, 731-1230, 1231-1730, 1731-2193 (the first attempt at 1-450 was refused for size and returned no content). First line 1 "# Kunlun — Step 7 mechanical sweeps (orchestrator, raw output". §1 station-builder scan L5-662, TOTAL 654 lines (L661). §2 vocabulary sweep starts L663.
  - Notes §1: run 2 now hits spine L169, L170 and Step 1 L98 (01_Inherited:98 at sweep L48), so the "the station" gap (Q1 RF-1) is closed for the scan's term list. In-pass lines worth reading against the denial rule: P2 L158 (e3), spine L169 (e4), P9 L168 (Q3 Q-2), P7 L233-234 (Q2 Q-9), P6 L266 (Q2 Q-10), P5 L167; also P2 L252 (row 94: "the real station's people bridged nothing"), P2 L187 (row 70). Most others are the inherited plant ("the station's records/methods"), legal under DR-24 to DR-26.
  - Reads 1231-1730 and 1731-2193 done. §2 TOTAL 1486 hits (L2151); §3 16 hits (L2171); §4 25 lines in 7 files; §5 TOTAL 0 in the pass files, positive control 2 lines in the spec (L2185-2186); §6 density raw (L2189-2192). Middle line 1097 "02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance" (checked); last line 2193 is a code fence (checked). DONE.
  - Notes §2: case now caught (spine L135-139 hit), "booked" (P9 L185), "the pull" (P9 L169), "deficit address" (`06` L163) hit. Still not hit: P4 L184 "Written away from it", P4 L378 and P9 L395 "the gameplay", P9 L268 "a player robot".
- Settlement reads (brief §3: a pass file a sub-unit cites, at most 60 lines, to settle a disagreement): `05_Reconciliation.md` L368-372 (cited by Q3 row 52 as L370), one Read; `04_Phase_04_Ordinary_Life.md` L227-231 (cited by Q3 E-5 as L229), one Read. Nothing else off the list was opened.
- MANIFEST: 7 of 7 entries read. PROOF fields compared read-only against each source with `sed -n` before hand-back.

## Canon opened

| # | Entry | Admitted span | Status |
|--:|---|---|---|
| 1 | `Kunlun/Datasheets/Step_7.md` | FULL (39) | ✅ OPENED, read first; citation-only |
| 2 | `00_RUNBOOK.md` | 2936–2977 (42) | ✅ OPENED (Step 7's live lines; L2944, the denial rule) |
| 3 | `04_QA_Gates_and_Differentiation.md` | 96–422 (327) | ✅ OPENED (Parts I and II; the live gate text governs) |
| 4 | `Kunlun/07.1_Step7_Gates_Q1.md` | FULL (709) | ✅ OPENED |
| 5 | `Kunlun/07.1_Step7_Gates_Q2.md` | FULL (751) | ✅ OPENED |
| 6 | `Kunlun/07.1_Step7_Gates_Q3.md` | FULL (805) | ✅ OPENED |
| 7 | `Kunlun/.t8_Step7_sweeps_run2.md` | FULL (2193) | ✅ OPENED; every block read; lines naming other places read as raw output only, nothing carried |

- The list file and the brief agree on all seven entries and spans.
- **Off the list, to settle two disagreements (brief §3):** `05_Reconciliation.md` L368–372 (D3) and `04_Phase_04_Ordinary_Life.md`
  L227–231 (D1). One Read each. **REFUSED:** nothing.
- **Datasheet (entry 1) against live sources:** its L13 ("Pick the partner most likely to fail it") differs from `04` L144 ("most likely
  to survive the swap"); its L15 omits `04` L167's restriction to substitutes 3 and 4; its L19 points to a file name no file has; its L31–32
  carry a dated area note; its L33–35's Step −1 check was not checkable in any sub-unit. All three sub-units record these (Q1/rows 40–45,
  Q2/DD-2 to DD-7, Q3/rows 42–47); the live source governs; they go on the after-run list (H9).

## Gate verdicts, whole pass

*Rule (brief §3): the narrowest sub-unit verdict; a gate one sub-unit did not run is credited to the one that did.*

| Gate | Whole pass | Q1 | Q2 | Q3 | Why (one line) |
|---|---|---|---|---|---|
| 0 Completion claim | **FAIL** | FAIL | FAIL | FAIL | Self-reports and open lists lag their files and `DR-147` to `DR-149` (errata 1–6) |
| 1 Coverage | **FAIL** | FLAG | PASS | FAIL | Every phase answered; the FAIL lies on Step 7's own sweep run 1; run 2 mends case, station terms and the tower control, and still misses two known positives (RF-2) |
| 2 General population | **FAIL** | PASS | PASS | FAIL | "Upkeep is the commonest work" at 3 in 10 against astronomy's 41.9%; the keepers called "a minority" at 52.4% (errata 7–8; D1) |
| 3 Internal contradiction | **FAIL** | FAIL | FAIL | FAIL | Ordinary Life read last (Q2, Q3): eleven wording and standing conflicts (errata 5, 9–18) |
| 4 Swap test | **PASS** | PASS | PASS | PASS | Real-world partners only; the weakest recorded in every sub-unit |
| 5 Cross-location consistency | **FLAG** | FLAG | FLAG | FLAG | Flows cohere with the industry datasheet; where discards land is unwritten; the import side is unwritten; one counterparty fact carried |
| 6 Duplicate institutions (within) | **FLAG** | NOT RUN | FLAG | FLAG | The held 10% sector against the baseline's upkeep; eight catalog pairs; the against-siblings half is TERMINAL |
| 7 Research accounting | **FLAG** | FLAG | NOT RUN | NOT RUN | Credited to Q1: no per-pick changed / ornamented / withheld / omitted record on any admitted line |
| 8 Standout | **PASS** | PASS | PASS | PASS | The human split, chosen across the three (D2) |
| 9 Asymmetry (second run) | **FLAG** | FLAG | FLAG | FLAG | Fires on material this pass wrote, in every sub-unit; each recorded, nothing invented |
| 10 Review Panel | **NOT RUN** | NOT RUN | NOT RUN | NOT RUN | Step 8 |
| 11 Plausibility | **FAIL** | FLAG | FLAG | FAIL | One scale error, seen by all three: station-scale forms asserted of 148,497; two "the one … everyone" lines fail (erratum 19) |
| C Canon, federated | **FAIL** | FAIL | FAIL | FAIL | The `DR-147` applied-list lag (erratum 6); three station-builder lines (errata 20–22); the Step 6 axis cell (erratum 1) |
| F Frame integrity | **FLAG** | FLAG | FLAG | FLAG | Type and status hold; the band slip is Gate 11's, counted once there; the orbital threshold open (Q1/row 135) |
| I Inheritance classification | **FLAG** | FLAG | PASS | PASS | Every count far under 3 : 1; the inherited station plant fits no agreed class (D10) |
| P Parent reconciliation | **N/A** | N/A | N/A | N/A | Kunlun has no written children; decomposition deferred (`DR-4`) |
| G Generator honesty | **PASS** | PASS | PASS | PASS | Three independent anchors, profiles before comparison, nine conflicts mined, nulls kept, research after the profile |

**Gate 6, the in-run substitutes, stated as `04` L167 requires (Q2/HF-2):** substitutes 3 (real-world comparables) and 4 (the
generator-conflict method) were run, in every phase's peer-free test and the spine's CF-1 to CF-9; substitute 1 is deferred; substitute 2
is not run. Step 6 says so in its own words (`06` L85–87, Q3 Gate 6).

## Entry 7, read whole: what run 2 changes

```
raw output, excerpted (2181 lines omitted: the hit lines of sections 1–3, the headers, and section 6, which the sub-units already carry; kept each total, the whole of section 4's list and the whole of section 5) — .t8_Step7_sweeps_run2.md, line number before each kept line
L661: TOTAL 654 lines
L2151: TOTAL 1486 hits
L2171: TOTAL 16 hits
L2175: 00.0b_Readiness_Check_2026-11-29.md: 1 lines: [9]
L2176: 03.1_Step3_Bundle_1.md: 3 lines: [98, 125, 155]
L2177: 03.1_Step3_Bundle_2.md: 4 lines: [200, 327, 340, 347]
L2178: 03.1_Step3_Bundle_3.md: 11 lines: [105, 128, 129, 131, 156, 157, 159, 162, 236, 237, 313]
L2179: 03.1_Step3_Bundle_4.md: 3 lines: [211, 213, 216]
L2180: 03.1_Step3_Bundle_7.md: 1 lines: [152]
L2181: 09.5_Log.md: 2 lines: [46, 47]
L2185: TOTAL 0 lines in the pass files
L2186: POSITIVE CONTROL (run 2): the same pattern over the city spec, a file known to carry the name: 2 lines (a nonzero count proves the scan can find a hit)
```

*Against run 1 (as the sub-units quote it): section 1 rose from 277 lines to 654, section 2 from 658 hits to 1486 (now case-insensitive,
more terms); sections 3 and 4 are unchanged; section 5 now carries a positive control.*

- **Station terms:** the known denials run 1 missed are now hit: spine L169–170 (sweep L374–375) and Step 1 L98 (sweep L48). The Q1/RF-1,
  Q2/RF-1 gap is closed for this term list.
- **Case:** spine L135–139 now hit (sweep L1693–1697); "booked" at P9 L185, "the pull" at P9 L169, "deficit address" at `06` L163 hit.
- **Still missed, known positives** (Q3/row 69): P4 L184 "Written away from it", P4 L378 and P9 L395 "the gameplay", P9 L268 "a player
  robot": none in section 2's P4 or P9 hits (sweep L1895–1917, L2008–2024). REQ-5 of Q3 is met in part (RF-2).
- **Tower name:** the zero is now proved (positive control, 2 lines in the spec). Q1/REQ-3, Q2/REQ-4, Q3/REQ-6 are met.
- **New lines for the denial test**, in pass files and not read in context by any sub-unit: P2 L187 (row 70) and P2 L252 (row 94, "the
  real station's people bridged nothing"). The other new phase hits (P4 L80, L240; P6 L248, L329; P7 L319, L434; P8 L160; P9 L207, L240;
  P3 L294, L297) read in their excerpts as the inherited plant and records under `DR-24` to `DR-26`, not as the builder (RF-3; REQ-3).
- **Sections 3 and 4:** all 16 and all 25 lines sit in Step 3 bundles, the readiness check or the log, files no sub-unit's list admitted;
  none was read in context at Step 7 (REQ-4).

## Errata (PROPOSED; after the run; each enters the Review Panel's brief as a fact)

*Deduplicated across the three sub-units; each lists every source line and every crediting erratum. No pass file is edited mid-run.*

| # | Gate | Source line(s) | Now | Corrected statement, PROPOSED | Credit |
|--:|---|---|---|---|---|
| 1 | 0, C | `06` L185, L189 (row 69, §3 Axis cell) | "the city is its own weather" | "held: three provisional wordings (P3 L151–152, P3 Q-7; DEC-1317)"; record that one of the three is Phase 10's own axis (Q3/RF-8); not inserted until ruled (Q3/Q-1) | Q3/E-1 |
| 2 | 0 | `06` L401 (S-1), L318 (Q-6), L296 (HF 101), L282 (row 92) | still "pending" after REQ-4 was answered (L344) | S-1: "Phase 3's row supplied: the axis is held in three provisional wordings; the choice is the developer's"; Q-6 answered except the choice; HF 101 "check" only; row 92 "held in three wordings" | Q3/E-2 |
| 3 | 0 | P4 L370 (row 185) | "never writes the made night as settled to one night" | "rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 9 is applied" | Q3/E-3 |
| 4 | 0 | P10 L756 | "No contradiction with Phases 1 to 9 was found." | "No contradiction was found by this phase's own check; Step 7 found the wording defects listed in its errata." | Q3/E-4 |
| 5 | 0, 3 | P4 L106 (row 23), L223 (row 100), L294 (row 143), L349 (row 176), L413 (row 208) | Hwy 37's dark-season closure kept "provisional" | "The closure's season is canon (Highways L174, via Phase 5 rows 16, 112; Step 5 §1 row 56); its length and who closes it are unwritten; the store's form stays provisional." | Q2/e1, Q3/E-13 (D5) |
| 6 | 0, C | `Datasheets/Phase_7.md` L22, L25; spine L151, L157, L296–299, L306–309, L316, L329, L362–364, L383, L393, L396, L465, L487; contract L97, L224; frame L322; `Step_1_and_2` datasheet L32–33; spec L91, L179, L215; the census "19-nation" lines | `DR-147` items 1–2 applied in the pass, not in these lines | L22: §22's live table, baseline 30.2% (44,809), mandated 26.2% (38,883), free 43.6% (64,805); Half B 30.2 / 0.0 / 69.8, the old 28.6 / 0.0 / 71.4 kept only as a superseded quotation. L25: the two-thirds figure **51,844 each, 34.9%** of 148,497 (*basis:* 103,688 × 0.75 × 2/3, §22's raw shares at flat national working values). Each stale spine line gets a pointer to the amendment row that supersedes it (Q1/Q-1); contract L97 and frame G0-10 marked answered by `DR-147` item 2; the after-run list names the Phase 7 datasheet and the other files (`DR-147` L2101) | Q1/e6, Q2/e6, Q3/E-16 (D13) |
| 7 | 2, 3 | P4 L229 (row 106), L274 (row 128), L375 (row 190), L413 (row 208); P9 L220 (row 33); P10 L459 (row 263), L742 (row 498) | "Upkeep is the commonest work"; "never from the observatory" | "about 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; P10 row 263 "the upkeep hand (about 3 in 10 residents)"; never "upkeep is the largest sector" (Q3 SA Q-2) | Q3/E-5 (D1) |
| 8 | 2 | P10 L471 (row 275); P9 L393 (row 85) | "A scoped minority who dresses to go *in* to work" | "a scoped trade: its two sectors hold about 52 in 100 residents by headcount (77,766 of 148,497; raw §22 shares on flat national working values), read broadly; those who dress to go in to the cold rooms are fewer, with no share written"; P9 row 85 states the 52.4% and its broad reading | Q3/E-6 |
| 9 | 3 | P3 L345 (row 152), L388 (row 172), L212 (row 77's heading); P2 L309 (row 113); P4 L202 (row 84), L256 (row 119); P5 L267 (row 72); P10 L218 (row 78), L549 (row 348) | the shared night written as one settled night | Each line carries row 144's standing: "the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled: P3 row 144; P4 Q-2; am. row 129)"; P4 row 119 "the city dreams at the hour its clock sets (one night or several, unsettled)"; P5 row 72 "at the hour the clock sets for her"; P10 rows 78, 348 add "(conditional: one night or several; DEC-1514)" as row 345 does. P8 rows 30, 81 take the same caveat (a wording note, Q2) | Q1/e1, Q2/e5, Q3/E-7 (D6) |
| 10 | 3 | Step 3 L315 (row 170); P2 L307 (row 111(a)) | §22's free share read as a resident's free time | "the resident outside every sector (no §22 line; am. row 137), for an unrelated reason: time no line allocates (unwritten)"; P2: "spends her own time elsewhere" | Q1/e2 |
| 11 | 3 | P4 L293 (row 142), L277 (row 131), L79–80 (Generators line) | "one road, one gate"; every route in through the one neighbor | "one road, Hwy 37, reaching the city from both ends; the launch came through the one neighbor" (Phase 5 rows 14, 105; Step 5 §1 row 63; P10 rows 140, 485; spine row 28), pending Phase 5 Q-11 | Q2/e2, Q3/E-10 (D7) |
| 12 | 3 | P4 L294 (row 143); P8 L273 (row 70) | the dark's closed company holds "for about 131 days" | "through the closure, whose length is unwritten (Phase 5 row 16; Phase 7 row 40), inside a polar night of about 131 days" | Q2/e3 |
| 13 | 3 | P5 L216 (row 42), L339 (row 118) | the city's difficulty factor of 2.70 stated as settled | "…the city's own difficulty factor of 2.70 on Phase 4 row 160's reading, which am. row 177 disputes; not settled (Phase 4 Q-7)", as P6 row 58, P7 row 3 and P8 row 86 write it | Q2/e4 |
| 14 | 3 | P10 L665 (null 446), L383 (row 192), L490 (row 294); P4 L205 (row 87), L231 (row 108), L332 (row 168) | "robots do not eat" against "eating is warming"; "the city's kitchen" against null 446 | null 446's reason "no human population; siligel is shipped (provisional) and taken with no meal"; P4 rows 87, 168 scope the quotation as the human food layer's line; P10 row 294 "the city has no kitchen; its sustenance is a store and a handling trade" | Q3/E-8 |
| 15 | 3 | P9 L220 (row 33); P10 L383 (row 192) | siligel "shipped in", the provisional tag dropped | add "(provisional, frame AS-4)", as P4 row 88 and the detector at L413 have it | Q3/E-9 |
| 16 | 3 | P9 L222 (row 35), L395 (row 87) | "a newcomer corrected by the cold, not by anyone", unscoped | "Done: a newcomer corrected by the cold in the crossing customs, and led to the clock's hour" | Q3/E-11 |
| 17 | 3 | `06` L113 (row 39), L117 (row 43) | "Kunlun has none" reads as no open season | "the real cases are occupied only in an open season, or have winter sun or wind; Kunlun is occupied through every season, with no winter sun and little wind, and cannot be vacated" | Q3/E-12 |
| 18 | 3 | `05` L778 (Stage B row 60), L829 (row 100), L959 (Q-4) | the pass called "silent" on the observatory's focus | "carried at Phase 4 row 129 (L275) from §22 L2294–2301: half the keepers' work booked as watching near-Earth space, focus TENTATIVE (L2301)"; Q-4 reworded to keep that standing | Q3/E-14 |
| 19 | 11 | P10 L300 (row 114, the Muster Room); P10 L350 (row 164, the Link Point) | "The one warm room everyone goes to if warmth fails"; "The one place a resident sends and receives outward messages" | "a warm room beside the Reserve where those near it go if warmth fails; how many is unwritten"; "a place where residents send and receive outward messages through the relay; how many is unwritten" | Q3/E-15 |
| 20 | C | P2 L158 (row 50) | "…neither the station … Never because of the real station: its operator is a coordinate only (`DR-19`)" | "The row stands on two grounds: geography for the founding (Register L64) and the joint agreement for the lead (`DR-85`; Step 1 RF-1)." The denial removed | Q1/e3 |
| 21 | C | spine L169–170 (G4, "Who") | the positive ground, then "never because of the station (Step 1 RF-1)" | the positive ground stands alone; the clause and its pointer struck (runbook L2944) | Q1/e4 |
| 22 | C | Step 1 L96 (row 18) | "applied here because the top-tier origin nation and the real station's operator coincide (RF-1)" | "applied here as a guard (RF-1)", with no sentence saying why it applies here, so no line identifies the operator by nation | Q1/e5 |

*Not errata (Q3/Gate 1): Gate 1's FAIL lies on Step 7's own sweep, not on a pass file; its fix is a request (REQ-2), not an erratum.*

## Flags

| # | Gate | Flag | Developer question it needs |
|--:|---|---|---|
| F1 | 1 | Run 2 still misses four known positives (RF-2); ledger and game words in place prose (Q3/RF-1, RF-2) | Q-2 (new); Q-3 (new) |
| F2 | 5 | Where discards land: the return haul's destination; the Ice Pit's discards into ice that moves and that the city cores | filed: Q3/Q-3 (Q2/RF-4, Q1 Gate 5) |
| F3 | 5 | The import side unwritten (what, from where, how much); Phase 5 row 27 carries another location's own fact (another location: not used) | filed: Q1 Gate 5, contract REQ-12; Q2/RF-5 |
| F4 | 6 | §22's held 10% sector against the baseline's upkeep and robot care | filed: Q2/Q-2 |
| F5 | 6 | Eight catalog pairs (the Hub's parts; siligel handed out or self-served; the Big Hall and the Muster Room; three off-clock rests; Relay Room, Link Point, Line's Landing; Record Vault and Core Rooms; three reception points; Charging Rooms and Warm Rooms) | filed: Q3/Q-4 (D9 settles Q1/Q-3 inside it) |
| F6 | 7 | No per-pick record on any admitted line; Step 3 L183's "several"; if none exists in the unit and group files, the verdict becomes FAIL with the fix "compile the 93-row table" | filed: Q1/Q-4; REQ-1 |
| F7 | 9 | Fires: the pull's placeless resident; a founder's return; the separate reserve; the lifting practice; the made night's out-of-step keeper; the burial ground's route back; the fetch against chosen stillness; membership by wintering with no way out, lapse or re-entry | filed: Q1/Q-5, Q-6; Q2/Q-4, Q-5; Q3/Q-5 (Q2/Q-5 and Q3/Q-5 are one mechanism, answer together) |
| F8 | 11 | Station-scale forms beyond erratum 19: the stand-off ring at ~9,900 per km²; the sealed town on a store; "the same company", one store gauge, "every face in the warm room"; the company of a dark; no vehicle for a season's store and a city-wide lift | filed: Q1/Q-7 = Q2/Q-6; Q1/Q-8; Q2/Q-7; Q3/Q-6, Q-7 |
| F9 | 11 | "Nobody stands about outside" (Q1/row 117); the deposit's 270,000–504,000 t a year (Q1/RF-10); 62,213 astronomy workers read as who is seen where (Q1/row 119); upkeep at raw flat rates in the hardest conditions (Q2 flag 3); the national road cut for humans, an inference (Q2 flag 4) | none new; carried to Step 8 |
| F10 | 11, C | The 6–8 cm snow range: the arithmetic clears (D4); its 8 cm end is carried without "comparable, unadopted" | filed: Step 5 SA Q-1 (Q3/row 168; Q2/Q-8 answered in part) |
| F11 | F | The orbital threshold (a relay to orbital structures against a census labeled pre-orbital); the Act; `Step_-1.md`'s boundaries not checkable | filed: frame Q-3, Q-4; Q1/row 135; REQ-3 of Q2 and Q3 |
| F12 | I; C | The inherited station plant's class (D10); the station-builder guard lines in method columns and phase rows (D15) | filed: Q1/Q-10; Q1/Q-9, Q2/Q-9, Q-10, Q3/Q-2, consolidated as Q-1 (new) |

*Carried flags from Gate 3 (Q3/rows 97–98), already filed and not re-asked:* P4 row 83's "below freezing" (B2 Q-6; recommended "charging
a cold cell does permanent damage"); the firn (about −58 °C at 10 m) against a core store at about −50 °C, which would contradict the
axis's free half if the store is held warmer than its surroundings.

## What Gate 11 cleared and what it flagged

*The weakest gate, run with the same faculty that reads the pass, and reported as such (`04` L258–260).*

- **The density sub-check, hand-checked by all three:** 148,497 ÷ 15 km² = 9,899.8 and ÷ 21 km² = 7,071.3 per km² (Extent L627; sweeps §6).
  The area was built from the population at the band's raw densities, so the division returns its own input: its zero is a construction,
  not a finding (Q1, Q2, Q3). A disc of 15–21 km² is about 4.4–5.2 km across (Q1/row 115; Q2, *basis:* a stated single-circle assumption).
- **Flagged and failed:** the Muster Room and the Link Point, "the one … everyone" at city scale, against the catalog's own rule "never
  one room at the city's scale" (erratum 19).
- **Flagged:** F8 and F9 above. The shared ground of every flag: the comparables are crews of 2 to about 7,000, and the pass asserts some
  of their forms of a city of 148,497 (am. row 220's caution, not applied to these rows).
- **Cleared:** no breath clouds and no breath, food or oxygen (canon); warmth as the scarce thing; altitude costs a resident nothing;
  outdoor work in short bouts; the glove's trade; carried things waiting out condensation (equipment); a whole-city charging night as
  national canon; about 58 in 100 not in astronomy; the burial ground in the city (rulings L2100, L2112); no origin row a majority
  (15.09%); haul pulses in the light months (conditional); the made night as a warmth schedule; one carer per about 80 residents
  (1,856.2 = 148,497 × 12.5 ÷ 1,000); the free share as heads, not hours; the Warm Rooms as many rooms; the commute as exposure, not
  distance; workforce equals population for robots; withholding warmth as maiming and sanction pricing; privacy costing warmth; materials
  in cold; the Watchers' placement; chambers at the outpost; a human unable to pass the city's stretch of Hwy 37; membership by wintering
  as behavior (conditional on the store); the snow arithmetic (D4); the Hub, the Arrivals House, the Key Desk and the Watch Room at their
  scope. *Whose behavior:* every flagged and cleared row is written for robots or equipment; none for a living human.

## The standout (Gate 8)

**The human split: one property of the site, an altitude and cold lethal to a human body that cost a robot's body nothing, produces both
halves of the city's relation to humankind. It stops every living human at the city's edge, and it holds inside that edge the dead of the
only humans who ever lived there, the node period's, to whom the city's robots owe a burial by their own standard** (Step 5 §7, `05`
L445–448, as Q3 quotes it; its sharpest wording P9 row 71: "contact without presence for the living, presence without contact for the
dead"; Phase 2 rows 91, 103, 107; Phase 6 rows 74, 79).

**Why this one:**
1. It joins three independent roots: the site's lethality (G2, spec L91), the early humans (`DR-147` item 2), and the robot-only
   composition (G8) (Q1/row 96).
2. It fails every swap partner in every sub-unit: a real station admits and rotates humans (Q1/row 88; Q2 Gate 4; Q3/row 99).
3. It costs the pass no invention: form, rite and monument stay reserved (`DR-148`, `DR-149`).
4. Step 5 chose it independently as the pass's strongest finding, and Step 6 finds it the least exposed (`06` row 37) (Q3 Gate 8). This
   convergence counts once: Step 5 and the phases share a root.
5. Three of the sub-units' candidates are forms of it (Q1/row 96; Q2's alternative, P6 row 74; Q3's pick) (D2).

**Recorded with it:** its one exposed leg is an absence at the visitor scale (no living human present at the height), supported at the
resident scale and silent at the visitor scale (Step 5 Stage B §1). Its ground is canon given by ruling, so the pass's own contribution is
the consequence, not the fact (Q2/RF-6). **Runner-up:** the spine's two-kind standing cost (warmth fails loudly and at once; the record
lapses silently and for good; Q1/row 97). **Not chosen:** membership by wintering (Q2's pick), which is the weakest finding under Q3's swap
(Q3/row 104).

## Disagreements between sub-units

| # | Point | Q1 | Q2 | Q3 | Settled | How |
|--:|---|---|---|---|---|---|
| D1 | Gate 2, "upkeep is the commonest work" | PASS (texture "from upkeep, not the eyepiece") | PASS (P4 rows 77, 128 read as the general answer first) | FAIL (E-5) | **FAIL** | Read at source, P4 L229: "**Upkeep is the commonest work.** About 3 in 10 residents are in the baseline (44,809)." The sentence ties "commonest" to the baseline's 3 in 10, against astronomy's 41.9% on the same pass's count. Q1's and Q2's PASS rest on other claims (texture, general answer first), which stand |
| D2 | Gate 8, the standout | rows 96 or 97 | P5 row 72; alternative P6 row 74 | the human split (SA §7) | **The human split** | Q1's row 96 and Q2's alternative are forms of it; Step 5 and Step 6 support it; Q2's pick partly survives Q2's own swap and is Q3's weakest. Content, not count |
| D3 | Gate 5, the zero-human baseline's coolant and siligel production against frame AS-4 | canon tension (Q1/Q-2) | — | the datasheet's burden model superseded, not used (Q3/row 52) | **Superseded; AS-4 stands** | Read at source, `05` L370: "Phase_7 L37–39 \| Mark the burden model superseded; no figure citable". Siligel by shipment, provisional; Q1/REQ-5 becomes an after-run correction only |
| D4 | Gate 11, 6–8 cm of snow a year | cleared | flagged: 4.8–6.7 cm from figures on its list (Q2/Q-8) | cleared; FLAG on standing (row 168) | **Arithmetic cleared; standing FLAG kept** | The 8 cm end needs about 24 mm water equivalent, which Q1 and Q3 cite as Step 3's measured mean (24 ÷ 0.300 = 80 mm), a comparable, unadopted (SA Q-1); Q2's list lacked that figure. Both bases stated |
| D5 | The closure season still "provisional" | — | Gate 0 (e1) | Gate 3 (E-13) | **One erratum (5), both gates** | Same lines, same fix; counted once |
| D6 | Wording for P4 row 119 | — | "the city dreams at the hour its clock sets (one night or several, unsettled)" | "each resident dreams alone … at the hour her clock sets" | **Q2's** | It states the unsettled standing outright; "her clock" leans toward several nights, which is the open question |
| D7 | Wording for the route (P4 rows 131, 142) | — | names the second approach in full | "one road … from both ends; the launch through the one neighbor" | **Q3's** | It claims least and names no road the brief's relation list does not give; Q2's fuller form remains Phase 5's own |
| D8 | Gate 6, whether the pass says substitutes 3 and 4 were run | — | no file says so (HF-2) | `06` L85–87 says so | **Both true** | Q2's files (Phases 4–8) do not; Step 6 does; this record states it (Gate table note) |
| D9 | Warmed charging places and warm rest rooms (Q1/RF-3, Q-3) | possibly one institution twice | one institution under three names, used consistently | one institution on Phase 4's reading (row 123, DEC-1654) | **One institution** | All three agree on one; the defect, if any, is P10 rows 102–103 keeping two catalog rows (inside Q3/Q-4) |
| D10 | Gate I, the inherited station plant | unclassable; recommend Inflected (Q1/Q-10) | not classed | hand samples class the archive, observatory, drill site and relay room as determined | **Left with the developer (Q1/Q-10)** | No admitted line settles the class; the ratio passes on every count |
| D11 | Gate I verdict | FLAG | PASS | PASS (Phase 9's tags 3 : 27) | **FLAG** | The narrowest rule; Phase 9's own tags narrow Q1's "classification missing" to P4 and P10 |
| D12 | Gate 1 verdict | FLAG | PASS | FAIL (on the instrument) | **FAIL, on the instrument** | The narrowest rule; checked against entry 7: run 2 closes three gaps and leaves one (RF-2) |
| D13 | Cause of the Phase 7 datasheet's 26.8% / 44.6% | 0.375 × 71.4 on the distinctive tier before the robot term | — | pre-recount halves on 123,449 | **Both, one arithmetic** | 123,449 × 0.714 × 0.375 = 33,053.5 ≈ 26,443 + 6,611 = 33,054; ÷ 123,449 = 26.78%. The percentage does not depend on the base; only the count 44,072 sits on 123,449 |
| D14 | "unbooked" and "the pull" in place claims | — | cleared: the pass's own defined accounting word | ledger vocabulary in place claims (RF-1) | **Both; no FAIL** | The word is defined; its use inside resident-facing expressions is Step 9's translation matter (Q-3) |
| D15 | Station-builder lines in denial form | errata 20–22; guard lines to the developer (Q1/Q-9) | P7 L233–234, P6 row 75: developer questions (Q2/Q-9, Q-10) | P9 L168: no violation recommended (Q3/Q-2) | **Errata 20–22 stand; the rest one question (Q-1)** | The three errata name or deny inside findings; the others recite `DR-19`, `DR-25`, `DR-28` and name no nation. Q3/HF 190 asks for one decision across the sub-units |
| D16 | Gate 11 verdict | FLAG | FLAG | FAIL | **FAIL** | The narrowest rule; all three describe one scale error, and Q3's two "the one … everyone" lines are its plainest instances |

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| H1 | **Step 8** | Errata 1–22 as facts for the Review Panel's brief, with their sources |
| H2 | **Step 8** | The standout (the human split) and its exposed leg, an absence at the visitor scale, for the Lover faculty's question and the Passer-Through |
| H3 | **Step 8** | Weakest under the swap: P3 rows 120 and 127; P8 row 92, then P7 row 94; membership by wintering (P9 rows 43, 54; P10 row 412); the spine axis's first half. For the swap-minded positions, the Passer-Through and the Neighbor |
| H4 | **Step 8** | Gate 9's fires (F7), for the Passer-Through, the Neighbor and the Lover faculty: the held robot who becomes a member against her plan; the resident who chose to stay out and is fetched |
| H5 | **Step 8** | Gate 11's flagged and cleared lists (F8, F9 and the cleared list above), so a later external catch can be checked against what the gate looked at |
| H6 | **Step 8** | The keepers' 52.4% by headcount (Q3/RF-3), for the general-population positions; keys and the go/no-go call with no decided-against side (Q3/RF-6) |
| H7 | **Step 9** | Record every erratum as PROPOSED, never applied mid-run; do not insert `06` §3's cell until P3 Q-7 is ruled (erratum 1) |
| H8 | **Step 9** | Recording law: run 1's instrument gaps (case; "the station" terms; no tower control) and run 2's remaining miss (RF-2); Gate 1's FAIL recorded on the instrument |
| H9 | **Step 9** | After-run corrections: `Step_7.md` L3, L13 (to "most likely to survive the swap"), L15 (substitutes 3 and 4), L19 (the Review Panel sheet's real name), L31–32, L33–35; `Phase_7.md` L22, L25 (erratum 6), L28, L35, L37–39 (superseded, D3), L44–46; the `Step_1_and_2` datasheet; the spec and census lines in erratum 6 |
| H10 | **Step 9** | Translation pass: method and ledger words in place prose (P3 L211, L213 "standing cost"; Q3/RF-1, RF-2; run 2's wider "the pull" and "booked" hits in Phases 2, 3, 5, 7, 9) |
| H11 | **Step 9** | Read in context the 16 American English hits and 25 other-location lines (REQ-4) and the new denial-test lines P2 L187, L252 (REQ-3) |
| H12 | **Terminal check** | Gate 6's against-siblings half; Gate 4's partners among cities, the weakest findings first (H3); `06` RF-3 (eight of ten axes on one property) |
| H13 | **Terminal check** | Phase 10's axis sharing one of Phase 3's wordings (Q3/RF-8); P9's originated rows 54, 58, 71; the findings Q3's partner (b) did not break |
| H14 | **Terminal check** | Phase 5 row 27's counterparty fact (Q2/RF-5); the Phase 7 datasheet's L30 comparative of orbital reach and contract RF-9; the measures Phase 5 dropped (its L381) |

## Questions for the developer (Q)

| # | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-1 | **Gate C, one ruling for all three sub-units:** does runbook L2944's denial rule reach (a) guard lines in method or disposition columns (contract L247, L467; Step 1 L98; am. L405; P2 L159), (b) recitals of `DR-25`/`DR-28` compliance inside phase rows (P7 L233–234; P6 row 75), (c) a restatement of `DR-19` naming the operator only to deny it (P9 L168), and (d) the lines run 2 newly surfaced (P2 L187, L252)? Consolidates Q1/Q-9, Q2/Q-9, Q-10, Q3/Q-2. | Where a positive ground stands beside the denial, keep only the positive ground (as errata 20–22 do). A recital that names no nation and explains no form stands, moved after the run to a method column or reduced to the ruling's number alone. Reword contract L247's persistence test to "what the city took up from the inherited plant and what began with the city". P2 L187 and L252 read in context first (REQ-3) |
| Q-2 | **Gate 1:** run 2 still misses "Written away from it", "the gameplay" and "a player robot" (RF-2). Add the rest of Step 5 SA §8's terms in a run 3 before the Panel's brief is frozen, or leave them to Step 9's translation pass? | Run 3 before the Panel's brief, with each new term proved on its known positive; a zero counts only after that |
| Q-3 | **Gates 1 and 3:** "booked", "unbooked" and "the pull" are the pass's own defined ledger words, and run 2 now finds them inside place claims in Phases 2, 3, 4, 5, 7, 9 and 10. Keep them in place prose? | Keep them in accounting and method rows; in resident-facing expressions (Seen, Heard, Done, Spoken) write the plain thing ("the half the country books", "the work no one books", "what draws arrivals"); Step 9 |
| Q-4 | **Convention:** a gate whose FAIL lies only on Step 7's own instrument (Gate 1). Record it as the pass's FAIL? | Yes, as FAIL "on the instrument" under the narrowest rule, cleared at the next proved run; it adds no erratum to the pass |
| Q-5 | **Gate 8:** confirm the human split as the pass's standout, with the two-kind standing cost as runner-up (answers Q2/Q-3, which asked between two other candidates) | Confirm; carry membership by wintering as a strong candidate that the Panel should test, since it is the weakest under the swap |

## Reserved findings (RF)

| # | Finding |
|---|---|
| RF-1 | Run 2 proves three of Step 7's instruments: the tower-name zero (positive control, 2 lines in the spec), the "station" denials (spine L169–170, Step 1 L98 now hit) and case (spine L135–139 now hit). Q1/REQ-3, REQ-4, Q2/REQ-3, REQ-4, Q3/REQ-6 are met; Q3/REQ-5 in part |
| RF-2 | Run 2's vocabulary sweep misses four known positives: P4 L184 "Written away from it", P4 L378 and P9 L395 "the gameplay", P9 L268 "a player robot". Its silence on those terms is not evidence (Q-2) |
| RF-3 | Run 2's station-builder scan surfaces P2 L187 (row 70) and P2 L252 (row 94, "the real station's people bridged nothing"), which no sub-unit read at the denial test; the other new phase hits read in their excerpts as the inherited plant under `DR-24` to `DR-26` |
| RF-4 | Every Gate 3 erratum in Phases 2–10 is a wording or standing defect; none overturns a finding. Phase 4 closes its contradiction role at this gate with errata 3, 5, 7, 9, 11, 12, 14 open (Q2 Gate 3; Q3 Gate 3) |
| RF-5 | Gate 9 fired on material this pass wrote in every sub-unit, and every fire is a membership, admission or reserve mechanism written from the favorable side: the shape `04` L237–241 predicts. Nothing was invented to close one |
| RF-6 | Gate 7's FAIL condition is open: if the unit and group files carry no per-pick changed / ornamented / withheld / omitted record, the verdict becomes FAIL with the fix "compile the 93-row table" (Q1 Gate 7) |

## Requests (REQ)

| # | Request |
|---|---|
| REQ-1 | The per-pick Gate 7 record from the unit, group and bundle files, with the 93-row count and a number for Step 3 L183's "several" (as Q1/REQ-6) |
| REQ-2 | Run 3 of the vocabulary sweep with Step 5 SA §8's remaining terms, each proved on its known positive first (Q-2) |
| REQ-3 | P2 L187 and L252 read in context against runbook L2944 (Q-1) |
| REQ-4 | The 16 American English hits (Step 3 bundles 2, 3, 4, 5, 7) and the 25 other-location lines (readiness check, bundles 1–4 and 7, the log) read in context; filenames and URLs aside, prose spellings corrected after the run |
| REQ-5 | Still open from the sub-units, cited not repeated: `DR-151` at its source (Q1/REQ-2); Step 3 L166's "whole pick list" against the coverage tracker (Q1/REQ-1); Extent L631 and the spec's own area (Q2/REQ-1, Q3/REQ-1, REQ-2); `Step_-1.md`'s boundaries (Q2/REQ-2, Q3/REQ-3); P3 L152's continuation (Q3/REQ-4); the frame's Phase 0 block and the Phase 5 spine block (Q2/REQ-6, REQ-7) |

*Note above the PROOF blocks: no positional line on this list carries a name the brief forbids, so no EXEMPT line is needed; the blocks
follow in list order.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: Would the finding survive unchanged on a comparable location? Pick the partner most likely to fail it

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
QUOTE: A ruling applied to some sources and not others is recorded as a Gate C failure, with the files that lag.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q1.md
LRANGE: FULL
LINES: 709
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q1: the Step −1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3
LMID: pick as changed, ornamented, withheld or omitted, or gives the share that changed a finding,** so the 70–80% expectation cannot be
LLAST: | 236 | Am. row 239's omission of the Phase 7 datasheet | a lag | — | `DR-147` L2101 covers the datasheets in general | The ruling covers them; the after-run list should name it | Both true |
QUOTE: The synthesis (Q4) chooses the standout between rows 96 (A, B) and 97 (C).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q2.md
LRANGE: FULL
LINES: 751
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q2: Phases 4 to 8
LMID: 
LLAST: | 12 | Gate 4 partner rationale | the partner most likely to expose a shared answer | the partner most likely to let a finding survive | the same as A | **one partner, stated by the source's rule** (most likely to survive the swap) | The same partner on every side; the source's wording governs (DD-2) |
QUOTE: Which single standout the synthesis writes is a developer question (Q-3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q3.md
LRANGE: FULL
LINES: 805
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q3: Phase 4 again (Ordinary Life read last), Phases 9 and 10, Step 5 and Step 6
LMID: P10 L352 (row 166): Line's Landing: "Where the city's line upward begins"
LLAST: | 270 | P9 row 35's proposed wording (E-11) | corrected by the cold in the crossing customs, and led to the clock's hour | the same, "by a keeper" | — | A's wording | "By a keeper" names an agent the pass has not written |
QUOTE: The second run fires on rows 128 and 129: a membership mechanism written from the favorable side only, the shape `04` L237–241 predicts.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps_run2.md
LRANGE: FULL
LINES: 2193
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance
LLAST: ```
QUOTE: POSITIVE CONTROL (run 2): the same pattern over the city spec, a file known to carry the name: 2 lines (a nonzero count proves the scan can find a hit)