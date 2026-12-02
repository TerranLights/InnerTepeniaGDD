# Kunlun — Step 3: T8 round record of Step 3 proper (Stage 3B)

Step 3 ran in two stages (`DEC-1243` (a) and its addendum, PROVISIONAL): seven bundle research units (Stage 3A; their records are in `03.1b_T8_Rounds_Step3_Bundles.md`), then Step 3 proper, one three-reader unit with no new searching, which writes `03_Research.md` (PROPOSED; not declared complete). Run mode WARM; no graph tool (`DR-145` item 2). Reader outputs, raw checks and the merge prompt are kept in `.t8_Step3_readers/`; Round 3 replies in `.t8_Step3_round3_reader{A,B,C}.md`.


## Step 3 proper (2026-12-01)

**Writes:** `03_Research.md` (665 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_3/T8_brief_03_Step3.md` (sha256[:16] e56a8fe247971a50, frozen at dispatch). **List:** `.t8_required_03_Step3.txt` (14 entries). **Readers (opus):** A `a883ca189ceb1b047` · B `ae8ea21dfa451f1b1` · C `adf8323942f70163d`. **Merge writer:** `acde740e72abfcdfd`.

### Round 1
Output lines: A 537 · B 619 · C 556. Every MANIFEST 14 of 14 (about 701 KB each: the datasheet, the runbook's Step 3, the generator file L357–570, the spine and the amendment whole, the research-log README, DR-147–149, and the seven Stage 3A bundles at their research content). No search and no fetch. Reader A ran `wc -l` once on its own output (self-reported). Reader B read long spans in consecutive chunks inside each span, as the dispatch message asked (standing line 2 says one Read per span; its purpose, never to read outside the span, was kept; recorded). The official picks' two research files are not on this list (DEC-1243 addendum: read whole in Stage A's unit 'Kunlun' and carried up the whole-list chain, DR-151).

**Web calls:** none (no new searching by design; Stage 3A's 659 searches are logged in the seven bundle files).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2569-2661] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md  [range 357-570] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_1.md  [range 41-54,269-542] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_2.md  [range 44-54,317-659] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_3.md  [range 54-73,320-618] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_4.md  [range 57-74,315-588] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_5.md  [range 49-66,312-638] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_6.md  [range 37-50,269-493] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_7.md  [range 46-60,339-666] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's output matches the admitted spans everywhere I checked, and every standing, figure and count I traced back to a bundle line agrees with its source. · VERDICT C: CONSISTENT — C's output matches the admitted spans everywhere I checked; it has one convergence row (346) that runs two of bundle 7's rows together, which I flag below. |
| B | VERDICT A: CONSISTENT — every claim I checked matches the same bundle rows, spine lines and amendment lines I read, at the same standings, and its PROOF fields match mine field for field (its QUOTE lines differ, but each one I checked is found inside the admitted range). · VERDICT C: CONSISTENT — every claim I checked is found at the cited bundle row or line, and C reconciles several points I missed without contradicting any source. |
| C | VERDICT A: CONSISTENT — A's positional lines, quotes, standings and bundle row citations match the sources I read, and where A differs from me it is a narrower or a different reasonable disposition, not a misreading. · VERDICT B: CONSISTENT — B's positional lines, quotes, standings and citations match the sources, and B finds two real points I missed (the 1 m against 2 m figures; the pressure range's standing). |

Six of six CONSISTENT, whole files read. Named: reader C's merged frost count (withdrawn); the 10 m firn's standing (narrower ONE SOURCE governs); the turbine left open; B's Step 7 row (withdrawn) and 'not counted' wording (withdrawn to 'evidence for the form only'); slips (B's electronics grades; an RF cross-reference); bases unstated (pressure altitude, warmed-air humidity, radio horizon, wind ratios). Reader A's two procedural questions (fetch-tool copies and arXiv HTML; EXEMPT marks) were answered by the orchestrator in the merge notes and are not developer questions.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 4 not found: 1
  MISS: B2 F12
03_Research.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 5, 18, 26, 29, 30, 33, 34, 35, 36, 37, 38, 39, 59, 75, 78, 89, 91, 98, 99, 100, 101, 105, 114, 132, 142, 177, 189, 195, 201, 202, 205, 208, 212, 218, 270, 272, 276, 277, 279, 283, 299, 415, 418, 498, 502, 505, 509, 510, 511, 556, 557, 600, 610, 613]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8391   chars: 166,648,000
files audited: 03_Research.md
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
fragments tested (single-line, ellipsis-split, >=7 words): 0
NOT FOUND in corpus: 0
  of those, in TABLE CELLS : 0
  of those, in PROSE       : 0


⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

Run 1: one quotation miss ('B2 F12', a cited row label, not a quotation). Spelling: no British-form hit. Names: no other Tepenian location's name. Quotation audit: no fragment of seven words or more. No orchestrator edit.

