# ULM token measurements — the per-city average

**Developer, 2026-11-18:** measure how much one full ULM city run takes, step by step and in all, on Kunlun and Ariun Nuur, to reach a rough
average per city. The per-run logs are `TOKEN_LOG_Ariun_Nuur.md` and `TOKEN_LOG_Kunlun.md` (beside this file). When both runs have
recorded Step 10, copy each run's per-unit totals here and average them.

| Unit | Ariun Nuur | Kunlun | Average |
|---|--:|--:|--:|
| Readiness check | 0 (orchestrator only) | | |
| Step −1 | 914,005 | | |
| Step 0 | 1,246,877 | | |
| Step 1 | 1,039,412 | | |
| Step 2 | 1,821,034 | | |
| Step 3 | 2,251,404 | | |
| Phases 2 to 10 (each) | P2 1,761,476 · P3 1,879,739 · P4 2,199,874 · P5 2,415,795 · P6 2,377,220 · P7 2,889,464 · P8 2,775,209 · P9 3,072,828 · P10 (six units: catalog 2,017,304 · 10R 1,662,510 · 10C 775,655 · 10R2 5,844,612) 10,300,081 | | |
| Step 5 (both stages) | 5,421,139 | | |
| Steps 6 to 10 (each) | S6 1,229,906 · S7 5,410,716 · S8 4,336,659 · S9 1,343,288 · S10 998,089 | | |
| **Run total (subagents)** | **55,684,215** | | |
| **Allotment used (meter)** | start 12% · end 53% (2026-11-20 13:10) · **used 41 points** of the weekly allotment (⚠ provisional: possibly 50–55%; see the note below) | | |

*Ariun Nuur column copied 2026-11-20 at Step 10 from `TOKEN_LOG_Ariun_Nuur.md`'s per-unit rows (subagent tokens only; Phase 10 ran as six units because the LAW 0-P ruling of 2026-11-19 added the candidate-list research mid-run). The closing allotment reading, 53% at 2026-11-20 13:10, was given by the developer on their return and entered the same day; nothing ran between Step 10 (~11:05) and that reading.*

*Allotment note, Ariun Nuur (developer, 2026-11-20): log **41%** for the run, with the caveat that it may be **50–55%**. The 41 is the meter's
end reading (53%) minus its start reading (12%, given by the developer at the run's start, 2026-11-18 13:16). The developer recalls the
allotment beginning at zero after a manual reset, so the 12 points already on the meter at the start may include work that belongs to the
run's cost; what used them is not known for certain (the 11-18 datasheet preparation, about 1 point by the run's own rate, and possibly the
11-17 evening's work, if the reset came before it). **Kunlun's full run (week of 2026-11-29 to 12-04) is expected to give the more accurate
figure.** For that run: read the meter at the reset, again just before the run starts (with nothing else run in between, or a note of what
was), and at each close.*

---

## Tracking per Step and Phase, run after run (developer, 2026-12-02)

**Why.** The developer, 2026-12-02: *"over the course of the next few weeks, while we're doing ULM runs, I want to make
sure to keep track of how many tokens each Step, each Phase, uses on average, generally speaking. That will make it possible to plan a
long-term schedule of pacing these processes over the course of the next few years."* It serves the weekly budget (`DR-152`: a ULM city run
about 60% of a week's meter) and LAW 0: *"If it ends up taking three years to get those correct, in-depth, accurate results, then that's how
long it takes."* **These figures pace runs; they never set a cap on a unit's depth.**

### How to keep it
- **During a run:** the run's own `TOKEN_LOG_<City>.md` records every agent notification (its rules are at the top of that log).
- **After a run's Step 10:** run `python3 Tools/ulm_token_by_step.py TOKEN_LOG_<City>.md --markdown` and add the city's column below, with the
  meter readings that bracket the run. The tool reads labels and numbers only, never a log's prose.
- ⛔ **Never during another city's run.** A run opens no other city's file; add another run's column only from outside any run.
- **What is not in these figures:** the orchestrator's own tokens (no tool reports them; the meter readings capture them) and the developer's
  other use of the week. **Convert to meter points with the run's own measured rate**, not a fixed one.
- **Averages** are worth stating once three or more runs are in, and always with the spread beside them (cities differ, mostly with the
  length of the pick list: pick research, the Step 2 amendment, Step 3 and Phase 10 all grow with it).

- **After both runs' Step 10,** the table at the top of this file is filled as its own note says; the tool's output is the per-unit source for each column.

### Kunlun, provisional (through Step 8, 2026-12-02; Steps 9 and 10 run 2026-12-06)

Meter 0% → 93% through Step 8; logged agent tokens 139,230,209; about 1.50 M per meter point. Pick-list rows researched in-run: 97 (#1–#97).

| Unit | Agent tokens | Share | Agents | Notifications | Tool uses | Agent minutes |
|---|--:|--:|--:|--:|--:|--:|
| Readiness check (before the run) | 806,680 | 0.6% | 3 | 3 | 171 | 9 |
| Step −1 (input contract) | 1,137,498 | 0.8% | 4 | 7 | 166 | 56 |
| Step 0 (frame) | 1,375,928 | 1.0% | 4 | 7 | 235 | 50 |
| Step 1 (inherited) | 1,138,921 | 0.8% | 4 | 7 | 173 | 41 |
| Step 2 (spine) | 1,456,462 | 1.0% | 4 | 7 | 155 | 59 |
| Quick-reference back-check | 1,725,526 | 1.2% | 4 | 7 | 247 | 67 |
| Pick-list research (every pick, LAW 0-P) | 20,096,295 | 14.4% | 36 | 36 | 9994 | 1332 |
| Step 2 amendment (whole pick list) | 35,325,816 | 25.4% | 96 | 170 | 4181 | 1434 |
| Step 3 (research synthesis) | 12,518,134 | 9.0% | 32 | 57 | 3025 | 607 |
| Phase 2 | 2,011,887 | 1.4% | 4 | 8 | 286 | 64 |
| Phase 3 | 2,011,313 | 1.4% | 4 | 7 | 243 | 59 |
| Phase 4 | 2,116,931 | 1.5% | 4 | 7 | 375 | 64 |
| Phase 5 | 2,177,817 | 1.6% | 4 | 7 | 404 | 72 |
| Phase 6 | 2,231,978 | 1.6% | 4 | 7 | 382 | 71 |
| Phase 7 | 2,439,962 | 1.8% | 4 | 7 | 508 | 77 |
| Phase 8 | 2,295,393 | 1.6% | 4 | 7 | 370 | 64 |
| Phase 9 | 2,339,437 | 1.7% | 4 | 8 | 427 | 60 |
| Phase 10 | 23,780,305 | 17.1% | 48 | 89 | 3613 | 730 |
| Step 5 (reconciliation) | 7,578,358 | 5.4% | 20 | 35 | 1525 | 298 |
| Step 6 (differentiation) | 1,641,722 | 1.2% | 4 | 7 | 422 | 51 |
| Step 7 (QA gates) | 7,254,302 | 5.2% | 16 | 28 | 941 | 228 |
| Step 8 (Review Panel) | 5,769,544 | 4.1% | 16 | 29 | 752 | 197 |
| Step 9 (record) | not yet run | | | | | |
| Step 10 (readiness check) | not yet run | | | | | |
| **Total** | **139,230,209** | 100% | | | | |

**Reading it (Kunlun only, so no average yet):**
- **The research front end is about half the run:** pick-list research 14.4%, the Step 2 whole-list amendment 25.4%, Step 3 9.0% (49%
  together). Phase 10, the catalog, which reads every pick row again, is another 17.1%.
- **Phases 2 to 9 are steady,** about 2.0 to 2.4 M each (1.4% to 1.8%), one three-reader unit each.
- **The checking steps** (5, 7, 8) cost about 5.8 to 7.6 M each, because each ran as three or four sub-units.
- **Steps −1 to 2 and the back-check** are about 1.1 to 1.7 M each.
