# Kunlun — Step 7 (QA: the seventeen gates): T8 round records

Three sub-units by files (Q1: the Step −1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2–3; Q2: Phases 4–8; Q3: Phase 4 again, Phases 9–10, Steps 5–6), each writing `07.1_Step7_Gates_QN.md`, then a synthesis (Q4) writing `07_QA_Gates.md`. The orchestrator's mechanical sweeps are `.t8_Step7_sweeps.md` (run 1) and `.t8_Step7_sweeps_run2.md` (run 2). All PROPOSED; not declared complete. Run mode WARM; no graph tool (`DR-145` item 2).


## Step 7, sub-unit Q2 (2026-12-02)

**Writes:** `07.1_Step7_Gates_Q2.md` (751 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q2.md` (sha256[:16] a95ac6b7403ff09d, frozen at dispatch). **List:** `.t8_required_07_Step7_Q2.txt` (14 entries). **Readers (opus):** A `a5c490c2ce4e27dde` · B `afbefab93243c3953` · C `a2e015a6eeaaed784`. **Merge writer:** `a96024f8b40e3ca8c`.

### Round 1
Output lines: A 614 · B 545 · C 492. Every MANIFEST 14 of 14. Departures, self-reported: readers piped `sed -n` through `cat -A`, `cut` (B, C) and once `wc -c` (C); no content rests on them.

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md  [range 1-362,364-365] ===
  agent1   ✅ all fields match ground truth
  agent2   ⛔ LMID  MISMATCH  claimed='> **Refusals — `unmet` and `declined` together — should be c'  actual='> protects** rather than how hard the panel was run, so **a '
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md  [range 1-20,22-46,48-54] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 603-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 1527-1528,1602,1612,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md  [range 1-381] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md  [range 1-403] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md  [range 1-455] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md  [range 1-425] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
⛔ NOT UNANIMOUS - DO NOT WRITE. Log which agent/file failed and why.
```
Second run, after a field repair (`DR-117` item 2), raw output whole:
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md  [range 1-362,364-365] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md  [range 1-20,22-46,48-54] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 603-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 1527-1528,1602,1612,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md  [range 1-381] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md  [range 1-403] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md  [range 1-455] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md  [range 1-425] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B read the same material: its positional lines, figures and quotations match my own readings, and nothing it says conflicts with a source. · VERDICT C: CONSISTENT — C read the same material: its positional lines, figures and quotations match my own readings, and its new Gate 3 finding holds at source. |
| B | VERDICT A: CONSISTENT — A's reading log, figures and quoted lines match the files I read, and its differences from me are matters of judgment, not of source. · VERDICT C: CONSISTENT — C read the same spans and reproduces the same lines and figures, and it found one real contradiction that I missed (Phase 5 rows 42 and 118). |
| C | VERDICT A: CONSISTENT — A's output quotes, at the right lines, the same Step 7 datasheet, gate text, rulings, spine, Phase 4–8 and sweep content I read, and none of its findings misstates a source. · VERDICT B: CONSISTENT — B's output reproduces the same passages, figures and sweep lines I read, and its one stale reading-log line (sheet L182) is already correct in its PROOF block. |

Round 2 UNANIMOUS after one field repair: run 1 failed on reader B's LMID for the gates sheet (L182); B repaired it; run 2 UNANIMOUS (42 ticks). Round 3: six of six CONSISTENT. Narrowest verdicts: 0 FAIL, 3 FAIL, C FAIL; 5, 6, 9, 11, F FLAG; 1, 2, 4, 8, I, G PASS; 7 not Q2's; 10 Step 8; P N/A. The merge prompt's unit notes were appended and checked present (the fixed script).

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 130 not found: 13
  MISS: 'A city of science first' describes the city's identity and function, not most residents' days
  MISS: no manufacturing
  MISS: ; P7 L234, 
  MISS: . *Corrected statement:* 
  MISS: . *Corrected statement:* 
  MISS: through the closure, whose length is unwritten (Phase 5 row 16; Phase 7 row 40), inside a polar night of about 131 days
  MISS: . *Corrected statement:* 
  MISS: . *Corrected statement:* 
  MISS: true of any polar station
  MISS: altitude-legacy medical infrastructure / facility maintenance
  MISS: a narrowing
  MISS: each arrives somewhere named
  MISS: MATCHES in substance, except L15
07.1_Step7_Gates_Q2.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 16, 26, 30, 33, 34, 35, 36, 37, 38, 39, 79, 182, 345, 387, 431], 'Mirny': [16, 387]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8441   chars: 167,737,323
files audited: 07.1_Step7_Gates_Q2.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 32
NOT FOUND in corpus: 9
  of those, in TABLE CELLS : 5
  of those, in PROSE       : 4

  [07.1_Step7_Gates_Q2.md:181]           'a city of science first' describes the city's identity and function, not most residents' days
  [07.1_Step7_Gates_Q2.md:267]  [CELL]  (row 92) whole: the weakest. any remote station mends imported equipment and makes records; p8 row 93 concedes
  [07.1_Step7_Gates_Q2.md:401]           sealed for the dark (p4 row 143; p8 row 70)
  [07.1_Step7_Gates_Q2.md:623]           through the closure, whose length is unwritten (phase 5 row 16; phase 7 row 40), inside a polar night of about 131 days
  [07.1_Step7_Gates_Q2.md:631]           takes her warm charge at the hour the clock sets for her
  [07.1_Step7_Gates_Q2.md:666]  [CELL]  ) be read at city scale yes, after the run: read
  [07.1_Step7_Gates_Q2.md:668]  [CELL]  does the station-builder denial rule ( dr-19 ; runbook l2944) reach a denial about the real station's program or history reader a:
  [07.1_Step7_Gates_Q2.md:669]  [CELL]  does that fall under the denial rule reader a: keep only
  [07.1_Step7_Gates_Q2.md:742]  [CELL]  ) flag p5 row 86 and p8 row 38 say only

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

See the raw checks below; quotation misses, if any, are readers' wordings. The merge writer opened entry 10 L159, entry 9 L79–80, entry 12 L233–234 inside admitted spans. No orchestrator edit.


## Step 7, sub-unit Q1 (2026-12-02)

**Writes:** `07.1_Step7_Gates_Q1.md` (709 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q1.md` (sha256[:16] a772a6a595692ea6, frozen at dispatch). **List:** `.t8_required_07_Step7_Q1.txt` (16 entries). **Readers (opus):** A `adc3f6a058d499151` · B `a7a2c7bf2320603da` · C `a86d678ffe59a554e`. **Merge writer:** `a6daea4d03aa8dac8`.

### Round 1
Output lines: A 636 · B 588 · C 668. Every MANIFEST 16 of 16. Departures, self-reported: readers piped `sed -n` through `head -c` (B) and `cut`/`head` (A); no content rests on them. Sheet-validation openings of cited lines off the spans (C), allowed by the brief.

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 16
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md  [range 1-362,364-365] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md  [range 1-20,22-46,48-54] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 603-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 1527-1528,1602,1612,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md  [range 1-493] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md  [range 1-578] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md  [range 1-236] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md  [range 1-476] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md  [range 1-471] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md  [range 1-333] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md  [range 1-397] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's spans, positional lines, hand checks and sweep readings agree with mine at every point I re-checked, and where we differ it is in disposition, not in what the sources say. · VERDICT C: CONSISTENT — C read the same spans; its quotations (Step 3 L315, am. L287, rulings L2101) are where it says they are, and its one find I missed, the free-share contradiction, is correct at source. |
| B | VERDICT A: CONSISTENT — A's spans, positional lines, hand-checks and sweep excerpts match the files as I read them, and where we differ it is over dispositions, not over source facts. · VERDICT C: CONSISTENT — C's quotations, counts and recomputations match the sources as I read them, and the two findings of C's that I lack (Step 3 row 170, Step 1 L96) are on the page where C cites them. |
| C | VERDICT A: CONSISTENT — Every positional field, count and hand figure in A's output that I checked matches the same spans I read, and its findings can be traced to lines I can find. · VERDICT B: CONSISTENT — B's sheet rows, datasheet rows, labor arithmetic and station-builder reading all match the sources at the same lines, and its one finding I lacked (Step_7 DS L13) is in the file as B quotes it. |

Round 2 UNANIMOUS on the first run (48 ticks). Round 3: six of six CONSISTENT. Narrowest verdicts: 0 FAIL, 3 FAIL, C FAIL; 1, 5, 7, 9, 11, F, I FLAG; 2, 4, 8, G PASS; 6 not Q1's; 10 Step 8; P N/A. The basis of the Phase 7 datasheet's 26.8 and 44.6 is the pre-robot-term tier (the amendment's L375–376), not a census base. Unit notes appended and checked present.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 137 not found: 14
  MISS: # Part III — The differentiation instrument
  MISS: pre-`DR-68` base
  MISS: pre-`DR-90` tier
  MISS: ) and Step 1 L98 (
  MISS: the free share (43.6%, §22) \| Free time
  MISS: , against am. L287 (row 137): §22's free share is 
  MISS: spends her own time elsewhere
  MISS: The row stands on two grounds: geography for the founding (Register L64) and the joint agreement for the lead (`DR-85`; Step 1 RF-1).
  MISS: . **Corrected, PROPOSED:** Step 1 row 18 keeps `DR-19`'s text as a national rule, 
  MISS: a cost paid without end
  MISS: at a continuing cost
  MISS: at a distance not yet sized for a city of 148,497
  MISS: what the city took up from the inherited plant and what began with the city
  MISS: left open, both sides written
07.1_Step7_Gates_Q1.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 5, 18, 28, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 96, 123, 134, 236, 256, 300, 305, 307, 308, 311, 406, 511, 592, 602], 'Mirny': [18, 406]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8441   chars: 167,743,004
files audited: 07.1_Step7_Gates_Q1.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 30
NOT FOUND in corpus: 14
  of those, in TABLE CELLS : 11
  of those, in PROSE       : 3

  [07.1_Step7_Gates_Q1.md:93]  [CELL]  extent l627 now carries the live census i: 148,497; 15 and 21 km² (frame g0-27, dd-6) differs (dated wording; the row is live). it
  [07.1_Step7_Gates_Q1.md:95]  [CELL]  beside half b's baseline 28.6% / free 71.4% rulings l2100 ( dr-147 item 1)
  [07.1_Step7_Gates_Q1.md:277]  [CELL]  ) the one shared night is written as settled in expression and hand-forward rows while the same files hold it contested fail (erra
  [07.1_Step7_Gates_Q1.md:384]  [CELL]  only by digging (step 3 row 175; phase 3 row 154, an unverified inference); who decides is unwritten fires: a
  [07.1_Step7_Gates_Q1.md:419]  [CELL]  light and warmth kept in, under a 14 m lid where plumes run 1 km sideways; separations
  [07.1_Step7_Gates_Q1.md:420]  [CELL]  (phase 3 row 136; rows 141-142; phase 2 row 67) warmth and charge for 148,497 through 131 sunless days at a mean near -54 c, along
  [07.1_Step7_Gates_Q1.md:420]  [CELL]  the one city-scale comparable (step 3 row 6: gas carried in and piped to 98% of households; a 1,076 km product pipeline) points aw
  [07.1_Step7_Gates_Q1.md:470]  [CELL]  inside a finding): the top tier's lead rests on the joint agreement ( dr-85 )
  [07.1_Step7_Gates_Q1.md:521]  [CELL]  ); g7's silent at names-only (row 27); g6 absent
  [07.1_Step7_Gates_Q1.md:537]           against am. l287 (row 137): 22's free share is
  [07.1_Step7_Gates_Q1.md:543]           the row stands on two grounds: geography for the founding (register l64) and the joint agreement for the lead ( dr-85 ; step 1 rf-
  [07.1_Step7_Gates_Q1.md:549]           corrected, proposed: step 1 row 18 keeps dr-19 's text as a national rule
  [07.1_Step7_Gates_Q1.md:593]  [CELL]  at a distance not yet sized for a city of 148,497
  [07.1_Step7_Gates_Q1.md:594]  [CELL]  what the city took up from the inherited plant and what began with the city

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

See the raw checks below. The merge writer opened Phase 3 at L210–213, L329–330, L344–345, L380–392 inside its span; departures, self-reported by the merge writer: `sed -n` piped into `cut`, a directory listing filtered with `grep`, and `grep`/`wc -l` on its own output (read-only). No orchestrator edit.


## Step 7, sub-unit Q3 (2026-12-02)

**Writes:** `07.1_Step7_Gates_Q3.md` (805 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q3.md` (sha256[:16] e7bf184b78d87036, frozen at dispatch). **List:** `.t8_required_07_Step7_Q3.txt` (14 entries). **Readers (opus):** A `a399e32e022fed728` · B `a6b323d4dedf8f2fe` · C `af4df136f90c5314a`. **Merge writer:** `a395fca729456c7c5`.

### Round 1
Output lines: A 504 · B 590 · C 659. Every MANIFEST 14 of 14. Departures, self-reported: reader B piped `sed -n` through `grep -o` once on lines already read whole. Off-list reads under the brief's allowance: Phase 3 L151–152 (B, C).

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md  [range 1-362,364-365] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ⛔ LMID  MISMATCH  claimed='> can be checked against whether this gate looked at it.'  actual='> faculty that produced the error. **Record what it flagged '

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md  [range 1-20,22-46,48-54] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 603-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 1527-1528,1602,1612,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md  [range 1-433] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md  [range 1-790] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
⛔ NOT UNANIMOUS - DO NOT WRITE. Log which agent/file failed and why.
```
Second run, after a field repair (`DR-117` item 2), raw output whole:
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md  [range 1-362,364-365] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md  [range 1-20,22-46,48-54] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 603-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 1527-1528,1602,1612,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md  [range 1-433] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md  [range 1-790] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B read the same spans as I did, quotes the same lines at the same numbers, and reaches the same core findings (errata 101–104 and 107 match my errata 1, 2, 4 and 8). B broke the command rule once, recorded it openly, and the break does not affect the content. · VERDICT C: CONSISTENT — C read the same spans, quotes the same lines at the same numbers, and reaches the same core findings (E-201 to E-205 and E-209 match my errata 1, 2, 4, 9, 7 and 8). C does write held symbol and sign names outside a PROOF line (see item 7). |
| B | VERDICT A: CONSISTENT — Reader A's line-level claims match what I read at the same lines, and its errata overlap mine closely. · VERDICT C: CONSISTENT — Reader C's line-level claims match the same sources, and its off-list read of Phase 3 L151–152 turns up exactly the text I found there. |
| C | VERDICT A: CONSISTENT — Reader A's output follows the same 14 entries at the same spans, and every claim I checked against those sources holds; where we differ it is over what to flag, not over facts. · VERDICT B: CONSISTENT — Reader B's output follows the same material and matches the sources I checked; B records one breach of procedure (a `grep -o` pipe), which changes no finding. |

Round 2 UNANIMOUS after one field repair: run 1 failed on reader C's LMID for `04` (L259); C repaired it; run 2 UNANIMOUS. Round 3: six of six CONSISTENT. Narrowest verdicts: 0, 1 (against the instrument), 2, 3, 11, C FAIL; 5, 6, 9, F FLAG; 4, 8, I, G PASS; 7 not Q3's; 10 Step 8; P N/A. Step 6's §3 cell found to claim more than Phase 3 L151–152 gives (three held wordings): an erratum, PROPOSED. Unit notes appended and checked present.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 161 not found: 30
  MISS: No weather, only the city
  MISS: charging a cold cell does permanent damage
  MISS: Leavers: unknown, not absent
  MISS: No weather, only the city
  MISS: comparable, unadopted
  MISS: held: three provisional wordings (P3 L151–152, P3 Q-7; DEC-1317)
  MISS: ), L344 (REQ-4). *Proposed:* S-1's written view 
  MISS: ; Q-6 marked answered by REQ-4 except the choice; HF 101 reads 
  MISS: the axis cell held in three wordings, not departed from
  MISS: rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once the made-night wording (E-7) is applied
  MISS: ; P10 L742 (row 498) 
  MISS: ; P10 row 263 to 
  MISS: upkeep is the largest work outside the observatory's sectors
  MISS: ; P10 L218 (row 78) and L549 (row 348) 
  MISS: . *Proposed:* row 84 
  MISS: ; row 119 
  MISS: the city has no kitchen; its sustenance is a store and a handling trade
  MISS: the closure's season is canon (SA §1 row 56); its length and the store's form are provisional
  MISS: ; L959 (Q-4). *Proposed:* 
  MISS: ; Q-4 becomes 
  MISS: . *Proposed:* 
  MISS: a place where residents send and receive outward messages through the relay; how many is unwritten
  MISS: Mandate 26.2% (38,883) / Free 43.6% (64,805), on 148,497
  MISS: charging a cold cell does permanent damage
  MISS: held: three provisional wordings
  MISS: the reopening is her way out; whether membership outlasts leaving is not written
  MISS: handed out
  MISS: each Reserve
  MISS: by a keeper
  MISS: By a keeper
07.1_Step7_Gates_Q3.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 23, 27, 30, 31, 32, 33, 34, 35, 36, 113, 247, 300, 301, 313, 360, 375, 482, 501, 576, 646, 647, 744, 754], 'Mirny': [375, 482]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8441   chars: 167,747,987
files audited: 07.1_Step7_Gates_Q3.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 35
NOT FOUND in corpus: 22
  of those, in TABLE CELLS : 9
  of those, in PROSE       : 13

  [07.1_Step7_Gates_Q3.md:100]  [CELL]  (30.2%) against astronomy's 41.9% by headcount; the keepers called
  [07.1_Step7_Gates_Q3.md:244]  [CELL]  and sp. l139 (capitals) not listed while sp. l138 (lower case) is; 06 l163
  [07.1_Step7_Gates_Q3.md:245]  [CELL]  (sa 8 row 26); p4 l378 (row 193) and p9 l395 (row 87)
  [07.1_Step7_Gates_Q3.md:326]  [CELL]  (p4 l22, dr-140 item 4) - flag , already filed (b2 q-6; sa 1 row 77, 05 l135); recommended wording
  [07.1_Step7_Gates_Q3.md:404]           p10 l361 (row 175): the core rooms hold
  [07.1_Step7_Gates_Q3.md:605]           held: three provisional wordings (p3 l151-152, p3 q-7; dec-1317)
  [07.1_Step7_Gates_Q3.md:609]           ), l344 (req-4). proposed: s-1's written view
  [07.1_Step7_Gates_Q3.md:610]           q-6 marked answered by req-4 except the choice; hf 101 reads
  [07.1_Step7_Gates_Q3.md:611]           the axis cell held in three wordings, not departed from
  [07.1_Step7_Gates_Q3.md:613]           rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once the made-night wording (e-7) is applied
  [07.1_Step7_Gates_Q3.md:622]           upkeep is the largest work outside the observatory's sectors
  [07.1_Step7_Gates_Q3.md:630]           each resident dreams alone while she charges, at the hour her clock sets
  [07.1_Step7_Gates_Q3.md:637]           the city has no kitchen; its sustenance is a store and a handling trade
  [07.1_Step7_Gates_Q3.md:650]           the closure's season is canon (sa 1 row 56); its length and the store's form are provisional
  [07.1_Step7_Gates_Q3.md:656]           a warm room beside the reserve where those near it go if warmth fails; how many is unwritten
  [07.1_Step7_Gates_Q3.md:658]           a place where residents send and receive outward messages through the relay; how many is unwritten
  [07.1_Step7_Gates_Q3.md:660]           mandate 26.2% (38,883) / free 43.6% (64,805), on 148,497
  [07.1_Step7_Gates_Q3.md:691]  [CELL]  until ruled (e-1). when ruling, give phase 3 a wording other than phase 10's own
  [07.1_Step7_Gates_Q3.md:695]  [CELL]  the reopening is her way out; whether membership outlasts leaving is not written
  [07.1_Step7_Gates_Q3.md:705]  [CELL]  at p4 row 149 (l305), p9 rows 38 (l225) and 58 (l255), p10 rows 81 (l244) and 280 (l476); p4 rows 164, 167 (l328-331, the labor se
  [07.1_Step7_Gates_Q3.md:706]  [CELL]  at p4 l378 (row 193) and p9 l395 (row 87), and
  [07.1_Step7_Gates_Q3.md:792]  [CELL]  from phase 3's row; only the stale self-report fixed three held wordings three held wordings three held wordings, the choice the d

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

See the raw checks below. The merge writer opened no list file. No orchestrator edit.


## Step 7, the synthesis (2026-12-02)

**Writes:** `07_QA_Gates.md` (438 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q4.md` (sha256[:16] 004c87acdcc602d1, frozen at dispatch). **List:** `.t8_required_07_Step7_Q4.txt` (7 entries). **Readers (opus):** A `af5b0facf890994cf` · B `a0cb33cdaa915885f` · C `a2e17cb6329309907`. **Merge writer:** `a261a94b1f0d79bf7`.

### Round 1
Output lines: A 334 · B 362 · C 303. Every MANIFEST 7 of 7. All three agree on every whole-pass verdict. Departures, self-reported: A and C piped `sed -n` through `cat -A`/`cut` for display (A's log omits it, A disclosed it in Round 3); B's attempt was refused by the permission layer and redone plainly. Settlement reads off the list under the brief's allowance: A `05` L368–372 and `04_Phase_04` L227–231; B Phase 9 L168 and Phase 3 L344.

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 7
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2936-2977] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-422] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q1.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q2.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q3.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps_run2.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's whole-pass verdicts, positional lines, sweep totals and line citations all match the seven list entries as I read them, and B adds one more erratum (P9 L168) that it checked at its source line. · VERDICT C: CONSISTENT — C's verdicts and its 22 errata line up one for one with mine, and every sweep line and sub-unit row C cites is where C says it is. |
| B | VERDICT A: CONSISTENT — A's output follows the seven list entries line for line, its positional fields and totals match what I read, and the one quotation it took from an off-list source agrees in substance with Q3 row 52's report of `05` L370. · VERDICT C: CONSISTENT — C's output reflects the same seven entries, its run-2 totals and positive controls match the sweeps file exactly, and every merged erratum traces to the same sub-unit erratum I traced it to. |
| C | VERDICT A: CONSISTENT — A's gate verdicts, positional lines, run-2 totals and 22 deduplicated errata all match what I found in the same seven entries, and every disagreement A settles cites a line I can trace. · VERDICT B: CONSISTENT — B's verdicts, run-2 figures and errata match my reading. B adds one erratum (P9 L168) made in the synthesis, based on a line it opened with a permitted settlement read, and labels it as such. |

Round 2 UNANIMOUS on the first run (21 ticks). Round 3: six of six CONSISTENT. Errata 22 deduplicated plus one labeled 'settled in Q4' (Phase 9 L168), 23 rows. Unit notes appended and checked present.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 176 not found: 29
  MISS: sweep L<n>
  MISS: held: three provisional wordings (P3 L151–152; P3 Q-7); the choice is the developer's
  MISS: Phase 3's row supplied: the axis is held in three provisional wordings; the choice is the developer's
  MISS: rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 9 is applied
  MISS: The closure's season, through the deep polar night, is canon (Highways L174, via Phase 5 rows 16, 112; Step 5 SA §1 row 56); its length and who closes it are un
  MISS: a scoped trade: its two sectors hold about 52 in 100 residents by headcount, 77,766 of 148,497 (*basis:* raw §22 shares at flat national working values; 62,213 
  MISS: the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled: P3 row 144; P4 Q-2; am. row 129)
  MISS: the city dreams at the hour its clock sets (one night or several, unsettled)
  MISS: the resident outside every sector (no §22 line; am. row 137); her unallocated time is unwritten
  MISS: one road, Hwy 37, reaching the city from both ends; the founding launch came through the one neighbor
  MISS: carried at Phase 4 row 129 (L275) from §22 L2294–2301: half the keepers' work booked as watching near-Earth space, focus TENTATIVE (L2301)
  MISS: keep the focus at TENTATIVE standing until §22's focus is settled?
  MISS: Mark the burden model superseded; no figure citable
  MISS: the city dreams at the hour its clock sets (one night or several, unsettled)
  MISS: Mark the burden model superseded; no figure citable
  MISS: settled in Q4
  MISS: on Step 7's instrument, not the pass
  MISS: compile the 93-row per-pick table
  MISS: the reopening is her way out; whether membership outlasts absence or leaving is not written
  MISS: the half the country books
  MISS: the work no one books
  MISS: what draws arrivals
  MISS: what did the pass find, not inherit
  MISS: settled in Q4
  MISS: the city dreams at the hour its clock sets (one night or several, unsettled)
  MISS: met by run 2
  MISS: absent from the term list as printed
  MISS: No hit carries these terms
  MISS: met by run 2
07_QA_Gates.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 14, 15, 29, 32, 33, 34, 35, 37, 80, 130, 195, 217, 344]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8442   chars: 167,772,517
files audited: 07_QA_Gates.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 52
NOT FOUND in corpus: 33
  of those, in TABLE CELLS : 33
  of those, in PROSE       : 0

  [07_QA_Gates.md:114]  [CELL]  one of phase 3's three held wordings (p3 l151-152, p3 q-7, dec-1317)
  [07_QA_Gates.md:115]  [CELL]  though the same file's l344 records req-4 answered s-1
  [07_QA_Gates.md:116]  [CELL]  rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 9 is applied
  [07_QA_Gates.md:118]  [CELL]  after phase 5 rows 16, 112 and step 5 (sa 1 row 56) made it canon
  [07_QA_Gates.md:120]  [CELL]  the ordinary resident drawn from upkeep, never from the observatory; against p4 row 77's own counts: astronomy 62,213 (41.9%), bas
  [07_QA_Gates.md:120]  [CELL]  never write upkeep as the largest sector (q3 sa q-2). phase 3 l344, which states both figures and calls upkeep
  [07_QA_Gates.md:122]  [CELL]  the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled: p3 row 144; p4 q-2; am. row 129)
  [07_QA_Gates.md:122]  [CELL]  the city dreams at the hour its clock sets (one night or several, unsettled)
  [07_QA_Gates.md:123]  [CELL]  the resident outside every sector (no 22 line; am. row 137); her unallocated time is unwritten
  [07_QA_Gates.md:124]  [CELL]  one road, hwy 37, reaching the city from both ends; the founding launch came through the one neighbor
  [07_QA_Gates.md:127]  [CELL]  against null 446; the food layer's line quoted unscoped null 446's reason
  [07_QA_Gates.md:127]  [CELL]  p4 rows 87, 168 scope the quotation as the human food layer's line; p10 row 294
  [07_QA_Gates.md:130]  [CELL]  reads as no open season, against the pass's own light-month road season
  [07_QA_Gates.md:131]  [CELL]  carried at phase 4 row 129 (l275) from 22 l2294-2301: half the keepers' work booked as watching near-earth space, focus tentative 
  [07_QA_Gates.md:131]  [CELL]  keep the focus at tentative standing until 22's focus is settled
  [07_QA_Gates.md:136]  [CELL]  a denial clause set beside the founding and top-tier stocks, the shape of erratum 20 strike
  [07_QA_Gates.md:148]  [CELL]  against dr-140 item 4 (no rate or temperature written) filed: b2 q-6 (sa 1 row 77); recommended
  [07_QA_Gates.md:271]  [CELL]  pass (texture, phase 3 row 151) pass (p4 rows 77, 128 read as the general answer first) fail (e-5) fail on the headcount lines (er
  [07_QA_Gates.md:272]  [CELL]  the city dreams at the hour its clock sets (one night or several, unsettled)
  [07_QA_Gates.md:328]  [CELL]  forms and the tower control. does it stand as the pass's gate 1 fail yes, as fail
  [07_QA_Gates.md:332]  [CELL]  the reopening is her way out; whether membership outlasts absence or leaving is not written
  [07_QA_Gates.md:333]  [CELL]  the company of a dark, the singular rooms) be read at city scale yes, after the run
  [07_QA_Gates.md:333]  [CELL]  and the company of a dark as city-wide categories held by those near each one, never one for the whole city; separation written
  [07_QA_Gates.md:335]  [CELL]  a headcount claim treat it as erratum 7's class unless
  [07_QA_Gates.md:342]  [CELL]  ). run 2 prints no term list (its 2 header gives only
  [07_QA_Gates.md:351]  [CELL]  across phases 3-10 (the pass's own 22 accounting word)
  [07_QA_Gates.md:351]  [CELL]  at p2 l77, l196, l257, l278, l284, l305, l331, l380; p4 l304; p5 l245, l296; p7 l292; p9 l169, l192, l193, l259
  [07_QA_Gates.md:423]  [CELL]  the city dreams at the hour its clock sets (one night or several, unsettled)
  [07_QA_Gates.md:426]  [CELL]  in row 119 only no difference in claim; a's is the fullest union
  [07_QA_Gates.md:429]  [CELL]  plus the four lines (rf-1) run 2 prints no term list ( 2 header gives only
  [07_QA_Gates.md:431]  [CELL]  deposit without basis 51,844 and 77,766 without basis; carers
  [07_QA_Gates.md:435]  [CELL]  membership not chosen union: the two-kind cost and
  [07_QA_Gates.md:435]  [CELL]  as runners-up; membership not chosen, carried to the panel to test not contradictory; b: (a) to c on

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

See the raw checks below. No orchestrator edit.

