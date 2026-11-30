# Kunlun — Step 0 (the frame) T8 round record (2026-11-29)

**Unit:** Step 0 (the frame) → `00_Frame.md` (merged, 770 lines; PROPOSED; not declared complete).
**Run mode:** WARM; no graph tool (`DR-145` item 2). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_0/T8_brief_Step0.md` (sha256[:16] cadfd85316e2a8ff, frozen at dispatch). **List:** `.t8_required_00_Step0.txt` (14 entries).
**Readers (opus, private staging folders):** A `a445c5130dfe8a1e4` · B `ab4373a3af8205679` · C `ae4008689e7208632`. **Merge writer:** `a0e1db869c91568bf`.
Reader outputs and every raw check are kept in `.t8_Step0_readers/`; Round 3 replies in the pass folder's `.t8_Step0_round3_reader{A,B,C}.md`.

## Round 1
| Reader | Output lines | Type | Bands (pop · extent) | Gate 0 rows | RF | PA | DS diffs | REQ | Q | MANIFEST |
|---|--:|---|---|--:|--:|--:|--:|--:|--:|---|
| A | 389 | Settlement (Restricted proposed, not adopted) | 4 · 4 | 36 | 17 | 9 | 10 | 7 | 6 | 14 of 14 |
| B | 372 | Settlement + Restricted (proposed) | 4 · 4 | 27 | 21 | 8 | 7 | 9 | 6 | 14 of 14 |
| C | 402 | Settlement + Restricted (proposed) | 4 · 4 | 22 | 18 | 11 | 14 | 9 | 10 | 14 of 14 |

**Orchestrator errors, caught by reader B:** the brief's §2 and §4 were reused from the Step −1 brief, so §2 called the Founding Register "entry 5" and §4 marked several rulings "on your list" that this list does not hold; and the Step −1 contract's REQ-1 (end the rulings span at L413, keeping the symbol token at L415 out) was not applied. The list governed; the reads were unaffected. **Fix applied to every later brief:** `Kunlun_Run_Briefs/tools/make_brief.py` with list-neutral §2 and §4 and entry descriptions computed from the list. **Reader A self-reported** one `awk` run on entry 5 (returned nothing; not used).

## Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2455-2522] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/06_Worked_Example_Provenance.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/01_Frame_Typology_and_Inheritance.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Repo_Scope.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/README.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/Timeline.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Official_Population_Census.md  [range 1-41,444-452,529,562] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md  [range 522-540,601-604,627] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 96-109] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 203-252,386-417,437-481,486-533,538-553] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_0.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```
**Round 2: UNANIMOUS on the first run; no repair.**

## Round 3 — six cross-verdicts (replies saved verbatim)
| Reader | On the first other | On the second other |
|---|---|---|
| A | B: CONSISTENT | C: CONSISTENT |
| B | A: CONSISTENT (two citation slips) | C: CONSISTENT (citation slips; language names) |
| C | A: CONSISTENT | B: CONSISTENT |

**All six CONSISTENT.** The merge writer settled 13 splits (SP-1 to SP-13) and wrote 48 single-reader finds under union. **Process note:** the merge writer created one helper script in the session scratchpad (`renum_req.py`, outside the repo), against the merge rule's "create no other file"; it was used once to renumber requests and is recorded here.

## Close checks
**First run** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:
```
quoted strings checked: 131 not found: 28
  MISS: contract RF-2
  MISS: contract Q-2
  MISS: no exposure
  MISS:  and several 
  MISS: PROPOSED, not adopted
  MISS: Settlement + Restricted (PROPOSED)
  MISS: Settlement + Restricted
  MISS: to be computed at Step 0
  MISS: the spec has not caught up
  MISS: Census I is the peak; Census II is post-orbital-migration
  MISS: still defines the substitute as running via
  MISS: The city run beginning 2026-09-06 is WARM throughout
  MISS:  / B, C 
  MISS: one snapshot only
  MISS: as of Act 2
  MISS: the parent's tower-regulated grid and the orbital tier
  MISS: Settlement + (PROPOSED, not adopted: Restricted)
  MISS: Settlement + Restricted (PROPOSED)
  MISS: Settlement + Restricted
  MISS: Settlement + (none declared)
  MISS: bears only on visitors
  MISS: a provisional assumption is provisional by definition
  MISS: the overlapping group
  MISS: the fifth group
  MISS: named at DS L26
  MISS: not applicable
  MISS: not applicable
  MISS: not applicable
00_Frame.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 37, 38, 89, 150, 327, 357, 631, 673], 'Mirny': [109, 113, 223, 233, 315, 499, 552, 612]}
tower-name count: 0
```
Triage of the 28 misses (by `Kunlun_Run_Briefs/tools/classify_misses.py`): 24 are the readers' own wording, carried as quotations of a reader (allowed); three that cite a source line were checked by hand and are verbatim in the source, missed only because the source wraps them across blockquote lines or emphasis (run-modes L31–32; census L21–23; rulings L508); four were found nowhere: three are this file's own labels, and one, at L327, quoted reader A as "the spec has not caught up", which no reader wrote. It was rewritten unquoted (backup `00_Frame_before_precheck_fix.md` in the evidence folder).

**Second run** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:
```
quoted strings checked: 129 not found: 27
  MISS: contract RF-2
  MISS: contract Q-2
  MISS: no exposure
  MISS:  and several 
  MISS: PROPOSED, not adopted
  MISS: Settlement + Restricted (PROPOSED)
  MISS: Settlement + Restricted
  MISS: to be computed at Step 0
  MISS: Census I is the peak; Census II is post-orbital-migration
  MISS: still defines the substitute as running via
  MISS: The city run beginning 2026-09-06 is WARM throughout
  MISS:  / B, C 
  MISS: one snapshot only
  MISS: as of Act 2
  MISS: the parent's tower-regulated grid and the orbital tier
  MISS: Settlement + (PROPOSED, not adopted: Restricted)
  MISS: Settlement + Restricted (PROPOSED)
  MISS: Settlement + Restricted
  MISS: Settlement + (none declared)
  MISS: bears only on visitors
  MISS: a provisional assumption is provisional by definition
  MISS: the overlapping group
  MISS: the fifth group
  MISS: named at DS L26
  MISS: not applicable
  MISS: not applicable
  MISS: not applicable
00_Frame.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 37, 38, 89, 150, 327, 357, 631, 673], 'Mirny': [109, 113, 223, 233, 315, 499, 552, 612]}
tower-name count: 0
```
27 misses remain, all of the kinds above.

**Quotation audit** (`Tools/quotation_audit.py`, last commit 2026-11-02 5a63e074; `--files 00_Frame.md --own-pass`; run before this record existed): raw output, excerpted (18 fragment lines omitted here; the whole output is `.t8_Step0_readers/qaudit_run2.txt`):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8289   chars: 161,913,966
files audited: 00_Frame.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 23
NOT FOUND in corpus: 13
  of those, in TABLE CELLS : 11
  of those, in PROSE       : 2


⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```
Triage of the 13 fragments (`qaudit_triage_run2.txt`): 9 are connective prose between two quotations; 4 are quoted strings: L735 and L757 quote readers' own words (found in the reader files); L357's two quote the datasheet (DS L3 and L29, verbatim by hand; the audit's corpus does not include the `Datasheets/` subfolder). **Confirmed misquotations: 0** (after the one pre-check rewrite).

## Questions filed
`DEC-1137` to `DEC-1148` (the merged file's Q-1 to Q-12, verbatim, PROVISIONAL), in `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`.

## Tokens (from the task notifications; `TOKEN_LOG_Kunlun.md`)
Readers' Round 1: A 319,948 · B 286,091 · C 317,057. Round 3 (cumulative): A 379,974 · B 350,279 · C 377,770. Merge writer: 267,905.
**Unit total (last figures): 1,375,928.**
