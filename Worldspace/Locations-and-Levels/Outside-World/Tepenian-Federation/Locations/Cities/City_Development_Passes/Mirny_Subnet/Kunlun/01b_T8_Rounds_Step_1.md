# Kunlun — Step 1 (the audit of what is inherited) T8 round record (2026-11-29)

**Unit:** Step 1 (the audit of what is inherited) → `01_Inherited.md` (merged, 490 lines; PROPOSED; not declared complete).
**Run mode:** WARM; no graph tool (`DR-145` item 2). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_1/T8_brief_Step1.md` (sha256[:16] e79ed523ae16a409, frozen at dispatch). **List:** `.t8_required_01_Step1.txt` (9 entries).
**Readers (opus, private staging folders):** A `a622bb0d87e4e3823` · B `a96713a0c53dea099` · C `a7a21f1f732e4c964`. **Merge writer:** `aa9cc6d46d73f1e28`.
Reader outputs and every raw check are kept in `.t8_Step1_readers/`; Round 3 replies in the pass folder's `.t8_Step1_round3_reader{A,B,C}.md`.

## Round 1
| Reader | Output lines | Inventory rows | Asymmetry rows (one-sided) | DS diffs | RF | REQ | Q | MANIFEST |
|---|--:|--:|---|--:|--:|--:|--:|---|
| A | 356 | 45 (+2 null) | 12 (7) | 17 | 5 | 6 | 3 | 9 of 9 |
| B | 278 | 52 | 25 (10) | 19 | 5 | 4 | 7 | 9 of 9 |
| C | 338 | 46 | 18 (10; 1 not run) | 22 | 8 | 6 | 5 | 9 of 9 |

First unit briefed by `Kunlun_Run_Briefs/tools/make_brief.py` (list-neutral §2 and §4; entry descriptions computed from the list).

## Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 9
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2523-2539] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md  [range 221-242] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md ===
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

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md  [range 538-553,623-689,780,807,1612] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Founding_Register.md  [range 36-37,64] ===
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
| A | B: CONSISTENT | C: CONSISTENT |
| B | A: CONSISTENT | C: CONSISTENT |
| C | A: CONSISTENT | B: CONSISTENT |

**All six CONSISTENT.** **Orchestrator error, noted by readers A and B:** the Round 3 template named "Step −1" in its first line (baked in when it was adapted); all three answered for Step 1; the template now names no step. Round 3 raised one finding none of the Round 1 files stated: the datasheet's industry counts rest on the flat national working value (DS L32). The merge settled 15 splits and wrote 32 single-reader finds under union.

## Close checks
**First run** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:
```
quoted strings checked: 130 not found: 13
  MISS: frame RF-11
  MISS: Proposed (contract)
  MISS: Proposed (frame)
  MISS: Written?
  MISS: not drawn
  MISS:  is the developer's own term for the census selection rule (L1612) and stays. People are 
  MISS: , and the word never describes residents or a continuity from the station. The spec's 
  MISS: Only residents can make the journey
  MISS: not inherited
  MISS: hard-canon root, DEMOTED
  MISS: a tier marker only
  MISS: Only residents can make the journey
  MISS: Not run here
01_Inherited.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 3, 28, 29, 30, 33, 65, 79, 110, 207, 211, 225, 251, 482, 483, 484, 487], 'Mirny': [28, 83, 179, 211, 294, 482]}
tower-name count: 0
```
Triage of the 13 misses (`classify_misses.py`): 9 are the readers' own wording; 4 found nowhere: two are connective text captured between two quotations and two are this file's own tier labels ("Proposed (contract)", "Proposed (frame)"). No rewrite needed.

**Quotation audit** (`Tools/quotation_audit.py`, last commit 2026-11-02 5a63e074; `--files 01_Inherited.md --own-pass`; run before this record existed): raw output, excerpted (22 fragment lines omitted here; the whole output is `.t8_Step1_readers/qaudit_run1.txt`):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8290   chars: 162,038,980
files audited: 01_Inherited.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 26
NOT FOUND in corpus: 17
  of those, in TABLE CELLS : 13
  of those, in PROSE       : 4


⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```
Triage of the 17 fragments (`qaudit_triage_run1.txt`): 12 connective; 5 quoted strings: L207 and L222 quote the datasheet (the audit's corpus does not include `Datasheets/`; the readers carried the words, checked by script against their files), L220 is reader wording, and L360–361 are connective captures (each fragment begins mid-sentence between two quotations). **Confirmed misquotations: 0.**

## Questions filed
`DEC-1150` to `DEC-1162` (the merged file's Q-1 to Q-13, verbatim, PROVISIONAL), in `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`.

## Tokens (from the task notifications; `TOKEN_LOG_Kunlun.md`)
Readers' Round 1: A 235,342 · B 250,723 · C 247,566. Round 3 (cumulative): A 297,443 · B 308,484 · C 302,694. Merge writer: 230,300.
**Unit total (last figures): 1,138,921.**
