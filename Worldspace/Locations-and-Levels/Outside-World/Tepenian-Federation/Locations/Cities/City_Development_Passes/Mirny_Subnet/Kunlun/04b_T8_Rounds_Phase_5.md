# Kunlun — Step 4, Phase 5: T8 round record

One three-reader unit, no web research, writing `04_Phase_05_Relation_and_Geometry.md` (PROPOSED; not declared complete). Run mode WARM; no graph tool (`DR-145` item 2). Reader outputs, raw checks and the merge prompt are kept in `.t8_Phase05_readers/`; Round 3 replies in `.t8_Phase05_round3_reader{A,B,C}.md`.


## Phase 5 (2026-12-01)

**Writes:** `04_Phase_05_Relation_and_Geometry.md` (535 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_4/T8_brief_04_Phase_05.md` (sha256[:16] 0c8092ae8d98248f, frozen at dispatch). **List:** `.t8_required_04_Phase_05.txt` (27 entries). **Readers (opus):** A `a9bb6d03477c99b69` · B `ab1b3affde70b5a4f` · C `a97a0fad0a012f537`. **Merge writer:** `a761b6bbfdf71fe4c`.

### Round 1
Output lines: A 623 · B 690 · C 688. Every MANIFEST 27 of 27 (about 895 KB each; trimmed from 1,005 KB: earlier pass files without their receipt sections, every line addressed to Phase 5 kept). Three orchestrator errors the readers found: (1) the dispatch forbade opening a sheet's cited source while brief §3 allows it at the cited lines: A and C followed the dispatch (NOT CHECKABLE), B followed the brief (opened `No_National_Stereotypes.md` L21, the Founding Register L1–30, the project CLAUDE.md L109–129 and the era README at the cited lines); neither is a fault; (2) the brief said no line of the geothermal file names the city: its L215 does; (3) the national-connections span ended mid-sentence at L330 (Kunlun's section runs to L331). C read entry 27 in two chunks inside its span.

**Web calls:** none (no web research at Step 4).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 27
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_5.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/No_National_Stereotypes_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Founders_and_Renames_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Second_Interwar_Period_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2662-2752] ===
  agent1   ⛔ LINES MISMATCH  claimed=[REDACTED - found at L933, outside the admissible range, sha1:08a35293e09f]  actual='91'
  agent1   ⛔ L1    MISMATCH  claimed=[REDACTED - found at L491, outside the admissible range, sha1:7119246e2436]  actual='# Step 4 — Write the phases'
  agent1   ⛔ LMID  MISMATCH  claimed=[REDACTED - found at L537, outside the admissible range, sha1:4669551f63c4]  actual='> | | |'
  agent1   ⛔ LLAST MISMATCH  claimed=''  actual='> to go check whether it was correctly refused or simply mis'
  agent1   ⛔ QUOTE NOT IN ADMISSIBLE RANGE  (found at L510, outside the admissible range, sha1:c666d733b862)
  agent2   ⛔ LINES MISMATCH  claimed=[REDACTED - found at L933, outside the admissible range, sha1:08a35293e09f]  actual='91'
  agent2   ⛔ L1    MISMATCH  claimed=[REDACTED - found at L491, outside the admissible range, sha1:7119246e2436]  actual='# Step 4 — Write the phases'
  agent2   ⛔ LMID  MISMATCH  claimed=[REDACTED - found at L537, outside the admissible range, sha1:4669551f63c4]  actual='> | | |'
  agent2   ⛔ LLAST MISMATCH  claimed=''  actual='> to go check whether it was correctly refused or simply mis'
  agent2   ⛔ QUOTE NOT IN ADMISSIBLE RANGE  (found at L505, outside the admissible range, sha1:eef8bd3bac65)
  agent3   ⛔ LINES MISMATCH  claimed=[REDACTED - found at L933, outside the admissible range, sha1:08a35293e09f]  actual='91'
  agent3   ⛔ L1    MISMATCH  claimed=[REDACTED - found at L491, outside the admissible range, sha1:7119246e2436]  actual='# Step 4 — Write the phases'
  agent3   ⛔ LMID  MISMATCH  claimed=[REDACTED - found at L537, outside the admissible range, sha1:4669551f63c4]  actual='> | | |'
  agent3   ⛔ LLAST MISMATCH  claimed=''  actual='> to go check whether it was correctly refused or simply mis'
  agent3   ⛔ QUOTE NOT IN ADMISSIBLE RANGE  (found at L533, outside the admissible range, sha1:fece0e515d3b)

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md  [range 82-272,615-750] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00b_General_Population_Discipline.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00d_Shadow_Proportion_Discipline.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 491-583] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Highways.md  [range 1-72,154-182,285-303,354-397] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Airports.md  [range 1-59] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Ports.md  [range 1-36,478-490,725-746,806-881] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Geothermal_Heating.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Cross_Subnet_Relationships.md  [range 1-133] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Relationship_Database.md  [range 1-60,276-287] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_National_Connections.md  [range 1-33,266-267,317-330] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md  [range 1-21,40-475,497-576] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md  [range 1-20,84-556,582-687] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md  [range 1-20,62-202,240-406] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,95-660] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md  [range 1-21,262-414,435-479] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md  [range 1-21,66-471] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md  [range 1-20,142-333,362,393] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md  [range 1-26,87,96,149-397] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-26,104,179-414,432] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
⛔ NOT UNANIMOUS - DO NOT WRITE. Log which agent/file failed and why.
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B read the same 27 entries at the same spans: its PROOF fields and positional lines match mine, and its main findings rest on the same lines. · VERDICT C: CONSISTENT — C read the same material: its MUST OPEN results, closure line, geometry and truncation finding match mine, and one finding differs from me on substance (point 3). |
| B | VERDICT A: CONSISTENT — A's output follows the same 27 entries at the same spans, and every claim I checked agrees with the source I read; the differences between us are dispositions, not misreadings. · VERDICT C: CONSISTENT — C read the same material and grounds its claims at the right lines, but one finding (that no road reaches the subnet's coast) leaves out a highway endpoint written in the files we both read; I flag it as a contradiction below. |
| C | VERDICT A: CONSISTENT — Reader A's route order, its MUST OPEN results (including that Geothermal L215 names the city), the closure line, the six national ties with the cut sixth, and the handoff sweep all match the sources as I read them; one claim (row 16) is contradicted at source, but it is a slip in reading, not a sign of different material. · VERDICT B: CONSISTENT — Reader B's spans, positional lines, tie table, the closure, the transfer route to the subnet's coast and the heat reading all trace to lines I also read; B opened the sheets' cited sources, which the orchestrator has ruled is not a fault. |

Six of six CONSISTENT, whole files read. C's 'no road to the subnet's coast' contradicted at source (the network reaches it by transfer two ways: Highways L61, L296; Relationship DB L25, L28, L49); written per A and B. Narrowed: no ranking of the nation's needs; no 'full priority' for heat; 'idle together' and A row 16 not written; the other place's character struck from two ties; measures dropped from every tie. Counterparties written by role while the contract's naming question is open. (c) points became questions: naming, the axis wording, the city's heat, Hwy 37 cut for humans at the city, the parent-belief candidates, the Child and Ruler cells.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 93 not found: 38
  MISS: Kunlun was launched from, shares an outpost with, and trades equipment and reagents with its neighbor beyond the airfield.
  MISS: Kunlun reaches its subnet's network through relay hardware at the hub
  MISS: Kunlun's ice-core record has never been cross-referenced with a second record
  MISS: a shared door and a lethal edge.
  MISS: fed by road, joined by wire, facing up
  MISS: Wintered in, wired out
  MISS: by inclusion
  MISS: by category only
  MISS: the road shuts behind her
  MISS: the city's warmth is laid in for her
  MISS: a shared door and a lethal edge
  MISS: fed by road, joined by wire, facing up
  MISS: Wintered in, wired out
  MISS: one road, reached from both sides
  MISS: held beyond the pass
  MISS: none (not checked)
  MISS: full priority
  MISS: absent as road
  MISS: by inclusion
  MISS: by category only
  MISS: at full priority
  MISS: The nation needs the relay most
  MISS: needs the relay most
  MISS: leans hardest
  MISS: stood idle together
  MISS: None calls it a supplier of anything material
  MISS: humans, into either
  MISS: the road shuts behind her
  MISS: being laid in for
  MISS: Fed by road, joined by wire, facing up
  MISS: Wintered in, wired out
  MISS: a shared door and a lethal edge
  MISS: understates the nation
  MISS: held beyond the pass
  MISS: Not drawn on
  MISS: only as Step 3's comparables
  MISS: none new, carried from Step 3
  MISS: The city's road to the sea runs out of its subnet
04_Phase_05_Relation_and_Geometry.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 11, 108, 130, 151, 159, 160, 167, 175, 176, 177, 179, 180, 205, 254, 305, 306, 315, 410, 421, 445, 521, 522], 'Mirny': [11, 175, 177, 184, 211, 215]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8401   chars: 166,852,656
files audited: 04_Phase_05_Relation_and_Geometry.md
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
fragments tested (single-line, ellipsis-split, >=7 words): 21
NOT FOUND in corpus: 12
  of those, in TABLE CELLS : 11
  of those, in PROSE       : 1

  [04_Phase_05_Relation_and_Geometry.md:89]  [CELL]  routed to the terminal check csr l113-115 differs in disposition ( m-159 ; entry 10 l512-539): the tie (road, faith) is relation; 
  [04_Phase_05_Relation_and_Geometry.md:175]  [CELL]  is a label; its content is game material, reserved (contract rf-8) strong, scientific/social (nc); the outpost developer-confirmed
  [04_Phase_05_Relation_and_Geometry.md:177]  [CELL]  kunlun reaches its subnet's network through relay hardware at the hub
  [04_Phase_05_Relation_and_Geometry.md:179]  [CELL]  is not carried: the cores are research begun with the city and carried on, never a tradition from the station (step 1 row 29; dr-2
  [04_Phase_05_Relation_and_Geometry.md:198]  [CELL]  spec l203); the ports sea freight crosses (unwritten); the users of the relay and of the booked observing (
  [04_Phase_05_Relation_and_Geometry.md:400]  [CELL]  as the working axis, because it claims no supplier and no belief
  [04_Phase_05_Relation_and_Geometry.md:412]  [CELL]  caller (the ruler) cover their positions (r3 c: a, b, c on the child; a, b on the ruler) leave both blank (as written, the narrowe
  [04_Phase_05_Relation_and_Geometry.md:413]  [CELL]  is neither. (r3 c: b) hand the tie as a place-relation to phase 6 (relation only), and list its content under
  [04_Phase_05_Relation_and_Geometry.md:462]           names a round 3 reader who found the passage at source, or
  [04_Phase_05_Relation_and_Geometry.md:520]  [CELL]  none calls it a supplier of anything material
  [04_Phase_05_Relation_and_Geometry.md:522]  [CELL]  ) not carried: the brief bars the other place's character kept as a shared trait kunlun's own status only; the other place's not c
  [04_Phase_05_Relation_and_Geometry.md:535]  [CELL]  the city's road to the sea runs out of its subnet

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```
`Tools/handoff_audit.py` (last commit 2026-10-21 1f47296c), raw output whole:
```
pass audited : Kunlun
phase files  : 4

=== CONTROLS (edit these per pass; they are what makes a zero trustworthy) ===
  PHASES WITH A FORMAL SWEEP BLOCK (found in this pass): 2, 3, 4, 5
  PHASES WITH NO TRACE OF A SWEEP (found in this pass)  : none
  SELF-TEST (fixed positive and negative strings)       : passed
  INSTRUMENT VALID: YES - the detector separates a formal block from no block on the built-in controls

  phase | outbound | sweep    | rows | verdict
  ------+----------+----------+------+---------
      2 |        0 | FORMAL   |    7 | n/a - nothing addressed to it
      3 |        0 | FORMAL   |   13 | n/a - nothing addressed to it
      4 |        0 | FORMAL   |   23 | n/a - nothing addressed to it
      5 |        0 | FORMAL   |   22 | n/a - nothing addressed to it

TOTAL outbound handoff rows: 0
PHASES WITH ROWS ADDRESSED TO THEM AND NO ENUMERATION: 0

=== outbound rows, per target, for hand reconciliation ===
```
`Tools/phase_discipline_check.py` (last commit 2026-10-21 1f47296c), raw output whole:
```
pass audited : Kunlun

=== T3 - POSITION-COVERAGE LEDGER ===
  phases in header: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Child              filled=2  blank=7   blank at: P2, P5, P6, P7, P8, P9, P10
  The Lover (position)   filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Parent             filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Ruler              filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Elder              filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Mentor             filled=1  blank=8   blank at: P2, P3, P5, P6, P7, P8, P9, P10
  The Passer-Through     filled=2  blank=7   blank at: P2, P5, P6, P7, P8, P9, P10
  The Neighbor           filled=2  blank=7   blank at: P2, P5, P6, P7, P8, P9, P10
  ⭐ The Lover FACULTY    filled=1  blank=8   blank at: P2, P3, P5, P6, P7, P8, P9, P10

  NOTE: a blank cell is a WARNING BEFORE Step 8, not a defect. Do not
  fill a blank by writing new phase content toward it - that is the
  contamination 00f Rule 3 forbids (see the recipe's hard bound on T3).

=== T4 - PER-PHASE SHED MARKER ===
  [04_Phase_02_Composition_and_Arrival.md]  T4 present: the observing year's sky physics (bands, noon swell, lunar month, aurora), the supply's fo
  [04_Phase_03_Surface_and_Texture.md]  T4 present: what this phase's axis had no use for. From Phase 2: the composition's tiers, the per-nati
  [04_Phase_04_Ordinary_Life.md]  T4 present: the composition's tiers, per-nation rows and the founders' stocks; the language tier; the 
  [04_Phase_05_Relation_and_Geometry.md]  T4 present: the composition's tiers and per-nation rows, the founding stocks beyond the launch, and th

  4/4 phase files carry a T4 marker.
  >> If EVERY phase's answer was literally 'nothing', T4 is falsified
     per its own stated condition (the question would be decorative).
     This tool cannot see the marker's CONTENT well enough to judge
     that - read the 4 lines above by hand.

=== T5 - EARLY LOVER-FACULTY SMOKE TEST ===
  EARLY marker absent in (no Phase 6 file found)
  LATE marker absent (08_Review_Panel.md missing or has no 'T5 - LATE LOVER FACULTY:' line yet)

  T5 not fully applied this pass (one or both markers absent).
```

Round 2 run 1 failed for all three readers alike on one entry (the runbook listed twice; the verifier keys PROOF blocks by path); run 2 checked that entry alone on reader-file copies with the other runbook block removed: UNANIMOUS. Both raw outputs are in the scratch folder (`round2_run1.txt`, `round2_run2_entry5.txt`); the builder now refuses a list naming a file twice. Close run 1: 38 quotation misses, all the readers' own wordings quoted in the splits table or narrowed claims named there; none is a misquotation of a listed file. Spelling: no British-form hit. Names: every 'Mirny' is the city's own subnet (L11, 175, 177, 184, 211, 215); no other city named. The merge writer opened single admitted lines with `sed` inside their spans to settle contradictions and check quotations, and piped three of them through `grep -o`; recorded. T3: the ledger's Phase 5 column is filled from this file's own T3 section (rows 122–130). No orchestrator edit.

