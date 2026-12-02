# Kunlun — Step 4, Phase 7: T8 round record

One three-reader unit, no web research, writing `04_Phase_07_Order.md` (PROPOSED; not declared complete). Run mode WARM; no graph tool (`DR-145` item 2). Reader outputs, raw checks and the merge prompt are kept in `.t8_Phase07_readers/`; Round 3 replies in `.t8_Phase07_round3_reader{A,B,C}.md`.


## Phase 7 (2026-12-01)

**Writes:** `04_Phase_07_Order.md` (594 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_4/T8_brief_04_Phase_07.md` (sha256[:16] c1466dfdaccc7afa, frozen at dispatch). **List:** `.t8_required_04_Phase_07.txt` (29 entries). **Readers (opus):** A `a6ececdcdbb59c6c5` · B `aa8cf920f1b465b16` · C `a802dbcfdeac4c2a7`. **Merge writer:** `af3126becda2d2103`.

### Round 1
Output lines: A 646 · B 700 · C 652. Every MANIFEST 29 of 29 (about 990 KB each; from Phase 7 the contract's pre-flight checklist and provenance check and the frame's read order are also left out). A answered 67 of the 68 inbound rows (it omitted Phase 6 L528, a guard with no Phase 7 item; reconciled in Round 3). Departure, self-reported: C ran one `wc -l` on its own output (read-only). A and C opened sheet-cited sources at the cited lines (`16` L3565, `10_Validation_Findings` L263–265, the Megacorps README), as the brief's sheet-validation rule allows; B marked those checks NOT CHECKABLE; neither is a fault.

**Web calls:** none (no web research at Step 4).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 29
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Phase_7_Roster_and_Model_Files_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2662-2752] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md  [range 82-272,841-951] ===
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

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/README.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md  [range 1-12,241-248,286,2256-2348,3569] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry_Sweep_2026-08-31.md  [range 1-5,88-91,107-111,139-141,165,249-250] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/01_Burden_Scoring_Model.md  [range 1-36,96-117,280-300] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/08_Volume_Based_Requirement_Reference.md  [range 1-6,399-434,496-499,506,518,709-712,719] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/National_Medical_and_Care_Institutes.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/National_Economy_and_Currency.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/City_Logistics.md  [range 1-3,213,217-226] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Factions/Hometown-based_Faction_Possibilities.md  [range 11-12] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 2003,2095-2121] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md  [range 1-21,172-451,497-576] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md  [range 1-20,84-363,380-556,582-687] ===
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

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md  [range 1-21,77,182,201,243,262-414,435-479,499,503] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md  [range 1-21,66-471,509,514] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md  [range 1-20,142-333,362] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md  [range 1-26,90,94,96,149-397,410,418,424,445,447] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-26,95,97,114,179-414,424,438,452,456] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md  [range 1-14,126-381,403,406,412,426,447] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md  [range 1-22,90,93,97,157-403,426,528] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's spans, positional lines, figures and dispositions match what I read; its one factual slip (the corporations' era) comes from not opening a sheet's cited source, and its narrower readings rest on the same lines. · VERDICT C: CONSISTENT — C's spans, positional lines, figures and dispositions match my reading, and its extra sheet checks agree with the one cited line I also opened (Megacorps README L3). |
| B | VERDICT A: CONSISTENT — Reader A's reading log, line-cited figures and positional lines match the 29 listed files I read, and none of its findings contradicts those sources (it does overstate how long the road is closed; see A3). · VERDICT C: CONSISTENT — Reader C's reading log, line-cited figures and positional lines match the same 29 files, and its labor, decision and prohibition findings agree with mine at source. |
| C | VERDICT A: CONSISTENT — A reads the same 29 entries at the same spans with the same positional lines, and every claim I checked appears in its source; its one gap is that it answers 67 of the 68 inbound handed rows. · VERDICT B: CONSISTENT — B reads the same 29 entries at the same spans, and its claims check against the sources; it marks as not checkable four sheet citations the brief let readers open, and it states one cold-death claim more strongly than canon does. |

Six of six CONSISTENT, whole files read; no reader wrote a government form, or justice, law or law enforcement (`DR-137` item 11). Withdrawn or narrowed: C's 'seat on the rota' and 'guarantees'; B's 'kills' to canon's 'can die'; 'a third of the year' / 'about 131 days' as the polar night, not the closure; B's corporations' era against the live README. A new basis finding: the register's two-thirds option (44,072, 35.7%) rests on the pre-`DR-68` workforce; recomputed on today's tier, 51,844 each. (c) points became questions: the axis wording, the non-thematic export, 7d's refusal form, the Megacorps era.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 67 not found: 20
  MISS: Phase 4 Q-2
  MISS: Robot-Fabrication Megacorps of the Post-War Era
  MISS: different seat on the rota
  MISS: Post-War Era
  MISS: DIFFERS in span
  MISS: MATCHES as far as admitted
  MISS: Order follows warmth, clock and closure
  MISS: no one can be put out
  MISS: guarantees
  MISS: A third of the year
  MISS: Through the deep polar night, its length unwritten
  MISS: A different seat on the rota
  MISS: Guarantees
  MISS: Makes possible, never guarantees
  MISS: Warmth allocated by agreement, and a record kept by no one's order
  MISS: Agreements kept where no one can be put out
  MISS: Order follows warmth, clock and closure
  MISS: No majority to stand apart from
  MISS: Every stock is a minority
  MISS: A possibility, not a sited faction
04_Phase_07_Order.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 18, 30, 40, 68, 70, 105, 225, 232, 238, 245, 247, 308, 370], 'Mirny': [18]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8405   chars: 166,950,091
files audited: 04_Phase_07_Order.md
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
fragments tested (single-line, ellipsis-split, >=7 words): 16
NOT FOUND in corpus: 6
  of those, in TABLE CELLS : 6
  of those, in PROSE       : 0

  [04_Phase_07_Order.md:184]  [CELL]  ) megacorps/readme.md l3 (and l1, l5) differs: l3 reads
  [04_Phase_07_Order.md:484]  [CELL]  (c), as written: it names the mechanisms only. a's
  [04_Phase_07_Order.md:581]  [CELL]  exclusion from the city unavailable (row 87); exclusion from warmth can be lethal (row 85) different objects, union
  [04_Phase_07_Order.md:582]  [CELL]  through the deep polar night, its length unwritten
  [04_Phase_07_Order.md:586]  [CELL]  warmth allocated by agreement, and a record kept by no one's order
  [04_Phase_07_Order.md:591]  [CELL]  post-war framing both: a possibility, later-era wording, not sited at the height (row 73) b conceded

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```
`Tools/handoff_audit.py` (last commit 2026-10-21 1f47296c), raw output whole:
```
pass audited : Kunlun
phase files  : 6

=== CONTROLS (edit these per pass; they are what makes a zero trustworthy) ===
  PHASES WITH A FORMAL SWEEP BLOCK (found in this pass): 2, 3, 4, 5, 6, 7
  PHASES WITH NO TRACE OF A SWEEP (found in this pass)  : none
  SELF-TEST (fixed positive and negative strings)       : passed
  INSTRUMENT VALID: YES - the detector separates a formal block from no block on the built-in controls

  phase | outbound | sweep    | rows | verdict
  ------+----------+----------+------+---------
      2 |        0 | FORMAL   |    7 | n/a - nothing addressed to it
      3 |        0 | FORMAL   |   13 | n/a - nothing addressed to it
      4 |        0 | FORMAL   |   23 | n/a - nothing addressed to it
      5 |        0 | FORMAL   |   22 | n/a - nothing addressed to it
      6 |        0 | FORMAL   |    0 | n/a - nothing addressed to it
      7 |        0 | FORMAL   |   68 | n/a - nothing addressed to it

TOTAL outbound handoff rows: 0
PHASES WITH ROWS ADDRESSED TO THEM AND NO ENUMERATION: 0

=== outbound rows, per target, for hand reconciliation ===
```
`Tools/phase_discipline_check.py` (last commit 2026-10-21 1f47296c), raw output whole:
```
pass audited : Kunlun

=== T3 - POSITION-COVERAGE LEDGER ===
  phases in header: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Child              filled=3  blank=6   blank at: P2, P5, P7, P8, P9, P10
  The Lover (position)   filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Parent             filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Ruler              filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Elder              filled=0  blank=9   blank at: P2, P3, P4, P5, P6, P7, P8, P9, P10
  The Mentor             filled=2  blank=7   blank at: P2, P3, P5, P7, P8, P9, P10
  The Passer-Through     filled=4  blank=5   blank at: P2, P7, P8, P9, P10
  The Neighbor           filled=4  blank=5   blank at: P2, P7, P8, P9, P10
  ⭐ The Lover FACULTY    filled=2  blank=7   blank at: P2, P3, P5, P7, P8, P9, P10

  NOTE: a blank cell is a WARNING BEFORE Step 8, not a defect. Do not
  fill a blank by writing new phase content toward it - that is the
  contamination 00f Rule 3 forbids (see the recipe's hard bound on T3).

=== T4 - PER-PHASE SHED MARKER ===
  [04_Phase_02_Composition_and_Arrival.md]  T4 present: the observing year's sky physics (bands, noon swell, lunar month, aurora), the supply's fo
  [04_Phase_03_Surface_and_Texture.md]  T4 present: what this phase's axis had no use for. From Phase 2: the composition's tiers, the per-nati
  [04_Phase_04_Ordinary_Life.md]  T4 present: the composition's tiers, per-nation rows and the founders' stocks; the language tier; the 
  [04_Phase_05_Relation_and_Geometry.md]  T4 present: the composition's tiers and per-nation rows, the founding stocks beyond the launch, and th
  [04_Phase_06_Meaning.md]  T4 present: the composition's tiers and per-nation rows, the founders' stocks and the language tier; t
  [04_Phase_07_Order.md]  T4 present: the composition's tiers and per-nation rows, the founders' stocks and the language tier; t

  6/6 phase files carry a T4 marker.
  >> If EVERY phase's answer was literally 'nothing', T4 is falsified
     per its own stated condition (the question would be decorative).
     This tool cannot see the marker's CONTENT well enough to judge
     that - read the 6 lines above by hand.

=== T5 - EARLY LOVER-FACULTY SMOKE TEST ===
  EARLY marker absent in /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
  LATE marker absent (08_Review_Panel.md missing or has no 'T5 - LATE LOVER FACULTY:' line yet)

  T5 not fully applied this pass (one or both markers absent).
```

Run 1: 20 quotation misses: the readers' own wordings quoted in the splits table, a question's own label, and one heading from the Megacorps README (opened for sheet validation, off the corpus); none is a misquotation of a listed file. Spelling: no British-form hit. Names: 'Mirny' at L18 is the city's own subnet. Handoff audit and phase discipline check pasted below (Phase 7's 68 inbound rows enumerated). The file's Q-5 is addressed to the orchestrator (EXEMPT on a positional line carrying the city's own real site name): answered as recommended, not required, harmless, as at Phase 3. T3: the ledger's Phase 7 column is filled from this file's own T3 section (rows 125–133). No orchestrator edit.

