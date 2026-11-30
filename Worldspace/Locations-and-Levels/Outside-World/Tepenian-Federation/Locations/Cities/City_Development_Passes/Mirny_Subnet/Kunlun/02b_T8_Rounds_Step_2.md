# Kunlun — Step 2 (the spine: Phase 1, constraint and capability) T8 round record (2026-11-29)

**Unit:** Step 2 (the spine: Phase 1, constraint and capability) → `02_Spine.md` (merged, 762 lines; PROPOSED; not declared complete).
**Run mode:** WARM; no graph tool (`DR-145` item 2). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_2/T8_brief_Step2.md` (sha256[:16] 4890f44de60c62e2, frozen at dispatch). **List:** `.t8_required_02_Step2.txt` (14 entries).
**Readers (opus, private staging folders):** A `ac5da182a958f8b65` · B `a1e02a85a60b8fb34` · C `a1ef7e4a402c04fab`. **Merge writer:** `a43f9a8b577fbc6c2`.
Reader outputs and every raw check are kept in `.t8_Step2_readers/`; Round 3 replies in the pass folder's `.t8_Step2_round3_reader{A,B,C}.md`.

## Round 1
| Reader | Output lines | Named axis (Round 1) | Shape, withheld set · full set | Generators (anchors) | Conflicts | Deficit addresses | Handed forward | RF | REQ | Q | MANIFEST |
|---|--:|---|---|---|--:|--:|--:|--:|--:|--:|---|
| A | 751 | different from B's and C's | net-negative · cost-dominant | 6 (3) | 6 | 7 | 12 | 7 | 6 | 5 | 14 of 14 |
| B | 654 | different from A's and C's | net-negative · cost-dominant | 6 (3) | 5 | 7 | 13 | 8 | 7 | 7 | 14 of 14 |
| C | 602 | different from A's and B's | balanced (corrected in Round 3) · cost-dominant | 6 (4) | 4 | 4 | 13 | 9 | 6 | 6 | 14 of 14 |

The three Round 1 axes and the single wording the merge chose are in the merged file's Splits settled table; the final axis is a developer question. Reader C self-reported one `wc -l` on its own output and, in Round 3, an undisclosed `cut -c` on display; neither changed a PROOF field.

## Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 14
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2540-2568] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md  [range 321-400] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Energy_Grid_Failure_Rationale.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md  [range 1-12,31] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md  [range 1-12,241-248,286,340-361] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Inspirational-Influences.md  [range 1-21,96-101] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md ===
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
| A | B: CONSISTENT | C: CONSISTENT (snow per decade off by ten; provisional ground) |
| B | A: CONSISTENT | C: CONSISTENT (the same arithmetic; shape label against its own counts) |
| C | A: CONSISTENT | B: CONSISTENT |

**All six CONSISTENT.** Reader C confirmed both slips found in its file (self-corrections in its reply); reader B withdrew its "doubled strength" qualifier. Each reader proposed a near-identical single axis wording. The merge settled 24 splits and wrote 44 single-reader finds under union. **Process note:** the merge writer ran two `grep` calls inside listed files to settle splits (recorded in the merged file's Canon-opened receipt); a `grep` can surface lines outside an admitted span, so later merge briefs forbid it.

## Close checks
**First run** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:
```
quoted strings checked: 135 not found: 43
  MISS: applies to subagents too
  MISS: PRODUCED · Proposed
  MISS: matter comes in; signal and records go out
  MISS: a population assembled by attraction is a population that has already demonstrated willingness to move
  MISS: cannot keep itself
  MISS: the city mandates itself
  MISS: This location reads net-negative on G2 and G4 with G5's attribute lines, its known institutions withheld.
  MISS: This location reads cost-dominant on G2, G3 and G4, with G5 and G8 in support, its known institutions, the industry row [DoI derivation] and, separately, the of
  MISS: removal
  MISS: what lies still
  MISS: ; twenty-one years fits 2005–2025, not 1991–2025. Spec L145 (admitted) and DS L27–28 repeat 
  MISS: demand peaks when ambient light is absent
  MISS: no order from above
  MISS: no order at all
  MISS: MANDATORY … applies to subagents too
  MISS: removal
  MISS: nowhere at all, earned
  MISS: The cold keeps the record for nothing and charges the keeper
  MISS: A keeper that cannot keep itself
  MISS: Still things keep; running things cost
  MISS: the keepers pay for everything that must keep running
  MISS: begun already connected
  MISS: covers the widest set of findings
  MISS: Unresolved: none
  MISS: recoverable?
  MISS: imposed or chosen
  MISS: under 2 cm a decade
  MISS: balanced, leaning cost
  MISS: tied with deficit
  MISS: The cold keeps the record for nothing and charges the keeper.
  MISS: The cold keeps still things for nothing; the keepers pay for everything that must keep running.
  MISS: A keeper that cannot keep itself.
  MISS: The cold keeps whatever lies still for nothing; whatever must keep running, the keepers pay for.
  MISS: Still things keep; running things cost.
  MISS: The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.
  MISS: Removal
  MISS: leaving, and arriving
  MISS: one item, total
  MISS: No sun, and those are the coldest days
  MISS: The polar night covers the coldest stretch; only September, outside it, is colder than May
  MISS: the ranking clause not used
  MISS: the highest and coldest site on the continent
  MISS: Unresolved: none
02_Spine.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 33, 34, 35, 36, 39, 43, 190, 621, 668, 674], 'Mirny': [33, 52, 228, 672]}
tower-name count: 0
```
Triage (`classify_misses.py`): most misses are the readers' own wording; six found nowhere: one connective capture, and five quotation marks around text that is not a source's: reader B's claim given in shortened form and its corrected reading (SP-16), a paraphrase of reader A (SP-17), and the pass's own two shape statements (L357–358). All five were rewritten unquoted (backup `02_Spine_before_precheck_fix.md`).

**Second run** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:
```
quoted strings checked: 130 not found: 38
  MISS: applies to subagents too
  MISS: PRODUCED · Proposed
  MISS: matter comes in; signal and records go out
  MISS: a population assembled by attraction is a population that has already demonstrated willingness to move
  MISS: cannot keep itself
  MISS: the city mandates itself
  MISS: removal
  MISS: what lies still
  MISS: ; twenty-one years fits 2005–2025, not 1991–2025. Spec L145 (admitted) and DS L27–28 repeat 
  MISS: demand peaks when ambient light is absent
  MISS: no order from above
  MISS: no order at all
  MISS: MANDATORY … applies to subagents too
  MISS: removal
  MISS: nowhere at all, earned
  MISS: The cold keeps the record for nothing and charges the keeper
  MISS: A keeper that cannot keep itself
  MISS: Still things keep; running things cost
  MISS: the keepers pay for everything that must keep running
  MISS: begun already connected
  MISS: covers the widest set of findings
  MISS: Unresolved: none
  MISS: recoverable?
  MISS: imposed or chosen
  MISS: under 2 cm a decade
  MISS: balanced, leaning cost
  MISS: tied with deficit
  MISS: The cold keeps the record for nothing and charges the keeper.
  MISS: The cold keeps still things for nothing; the keepers pay for everything that must keep running.
  MISS: A keeper that cannot keep itself.
  MISS: The cold keeps whatever lies still for nothing; whatever must keep running, the keepers pay for.
  MISS: Still things keep; running things cost.
  MISS: The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.
  MISS: Removal
  MISS: leaving, and arriving
  MISS: one item, total
  MISS: the highest and coldest site on the continent
  MISS: Unresolved: none
02_Spine.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 33, 34, 35, 36, 39, 43, 190, 621, 668, 674], 'Mirny': [33, 52, 228, 672]}
tower-name count: 0
```
One miss found nowhere remains: connective text captured between quotations.

**Quotation audit** (`Tools/quotation_audit.py`, last commit 2026-11-02 5a63e074; `--files 02_Spine.md --own-pass`; run before this record existed): raw output, excerpted (21 fragment lines omitted here; the whole output is `.t8_Step2_readers/qaudit_run2.txt`):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8294   chars: 162,179,142
files audited: 02_Spine.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 26
NOT FOUND in corpus: 16
  of those, in TABLE CELLS : 10
  of those, in PROSE       : 6


⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```
Triage of the 16 fragments: 9 connective; 7 quoted strings, all the readers' own axis and shape wordings (found in their files by script). **Confirmed misquotations: 0** (after the five pre-check rewrites).

## Questions filed
`DEC-1163` to `DEC-1180` (the merged file's Q-1 to Q-18, verbatim, PROVISIONAL), in `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`. Q-15 is the named axis. Q-18, on whether a continent adjective on a positional line needs an EXEMPT mark, is addressed to the orchestrator: answered here as no (the brief forbids other locations' names and demonyms; a continent adjective is neither), with the conservative mark harmless.

## Tokens (from the task notifications; `TOKEN_LOG_Kunlun.md`)
Readers' Round 1: A 334,004 · B 327,611 · C 314,184. Round 3 (cumulative): A 403,830 · B 397,019 · C 387,385. Merge writer: 268,228.
**Unit total (last figures): 1,456,462.**
