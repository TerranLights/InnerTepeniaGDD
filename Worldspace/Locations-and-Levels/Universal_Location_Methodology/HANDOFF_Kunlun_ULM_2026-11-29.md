# HANDOFF — the Kunlun ULM run, from Sunday 2026-11-29 (start here)

**Written 2026-11-25, about 17:50, at the developer's instruction, by the session that ran Casey's whole-list pick research. Preparation
only: that session does not run Kunlun, and nothing in this file is Kunlun's content or any other city's.** This file is the entry point.
It does not replace the startup file; it brings it up to date.

**Developer, 2026-11-25 (verbatim):** *"beginning on Sunday morning, we'll do the ULM run on Kunlun with a clean, empty weekly model
allotment in order to get accurate readings on how much ULM runs actually cost. Then, after Kunlun's ULM run is complete, we'll pick up
where we left off with Casey. Then, when that's done, we'll go through with the full, complete, inspirational-pick research with the
other remaining cities of the Mirny subnet as well."*

**And the same evening (`DR-146`, verbatim):** *"Remember, research \*all\* of the inspirational picks, not just "the ones that have
labels". \*\*\*ALL\*\*\* of them. Also, it's perfectly okay if \*any\* ULM run for \*any\* city requires more than one session in order
to reset the web search allotment. I don't want these results "quickly". What I want is for you to get it \*right\*. If that ends up
taking longer, then that's fine."* **So: every row, full depth, as many sessions as it takes. Nothing in this file is a schedule.**

---

## 0.0 · ▶ THE RUN IS UNDER WAY: if you are a fresh session resuming it, start here (added 2026-11-29 13:10; updated 14:37)

The run began 2026-11-29 05:02 and has already used three sessions (each switch was for a fresh web-search quota, `DR-146`; the
third closed day 1 at 14:37 with 66 of 93 pick rows done in both rounds). **You are continuing it, not starting it.**
1. **Read this file in full and the startup file in full** (as §0 says), then **`RUN_PROGRESS_Kunlun.md` from its last `RESUME POINT`
   block** (the latest one supersedes the earlier ones). That block is the state: what is recorded, which pick unit-rounds are done, which
   to dispatch next, the pacing figures and the return checks. **Resume from the files, never from memory.**
2. **Do not redo** the readiness check, Steps −1 to 2, the quick-reference back-check, or any pick unit-round the tracker shows ✅.
   **Do not re-ask for the starting meter reading** (it is recorded); do ask for a current reading if the developer has one, and record it.
3. **Create ONE morning job** (developer, 2026-11-29 ~13:15): a one-shot job at **05:02 tomorrow morning** with the §2.5 wording, and log
   its ID in the progress file. **Not one per day:** each morning's session creates the next morning's job at its close (§2.5). The
   earlier sessions' jobs were deleted or ended with them. **Run `CronList` first; if a job already exists, do not add another.**
4. **If the clock is 05:00–13:59, dispatch the next pick unit-rounds the RESUME POINT names, at once**, by the pacing rule in §2.3 (as
   amended 2026-11-29: a worst case of **200** searches per unit-round). The web clock for the pacing rule starts at **your** first dispatch,
   and the counter reads **your** session's tasks folder.
5. **The pick research only needs §2.1, §2.3, §4 and the RESUME POINT.** **Before the Step 2 amendment or Step 3**, the session that runs
   them must have read `00_RUNBOOK.md` and the rest of the startup file's §1 **in full** (startup §1; project `CLAUDE.md`).
6. Everything else (the do-nots in §6 and startup §3, the banded memory files in the progress file's list, no graphify, no commit) holds.

## 0 · What to read, in this order

1. **This file, in full.** Where it differs from the startup file, **this file governs** (each difference is listed in §2).
2. **`STARTUP_Kunlun_ULM_2026-11-29.md`** (this folder), **in full**, and follow it: the clock, the window, the morning jobs, the reading
   list (its §1), the run (its §2), the binding rules (its §3), the canon to carry (its §4), the banded memory files (its §9).
3. Everything the startup file's §1 lists (the runbook in full first, as project `CLAUDE.md` requires).

**Do not read** `RUN_PROGRESS_Ariun_Nuur.md`, Ariun Nuur's handoffs, or any other city's run file: they carry that city's findings in
their summaries. The method lessons you need from that run are in §3 below, stated without content.

## 1 · The purpose and the measurement

- **Two purposes (unchanged):** finish Kunlun's ULM run (Step −1 to Step 10), and **measure exactly what one full ULM run costs** of the
  weekly model allotment, start to finish.
- **A clean, empty allotment (developer, 2026-11-25).** The developer will start the run on an empty weekly allotment. **Before any agent
  runs, ask for the reading and record it** as the first line of `RUN_PROGRESS_Kunlun.md` and in `TOKEN_LOG_Kunlun.md`'s meter table, with
  the time. **The developer has said it will read `0%`** (2026-11-25: *"at the beginning of Sunday morning, the meter reading will be
  `0%`, because I need to gather accurate readings on how much weekly model allotment resources one `[1]` individual ULM run actually
  requires"*). Still ask and record the figure the developer gives; if it is not zero, record it as given, with their note of what used it.
  > **Developer, 2026-11-28:** the starting reading will be `0%` on a fresh weekly meter, with nothing else running. **Do not wait for a
  > reply before starting.** Record `0%` as the starting reading, marked "stated by the developer in advance, 2026-11-28", with the time
  > the run began. This replaces "ask for the reading" **for the start only**, including in the startup file's §0.1 and §0.5. If the
  > developer reports a different figure, record that too. Readings at each morning's close and at the end still apply as written.
- **Nothing else runs during the run:** no DCI session, no Casey work, no other research. If anything else is running, tell the developer
  at once. Casey's pick research is paused and resumes only after this run (§5).
- **Meter readings:** at the start, at every morning's close if the developer is present, and at the end (as `ULM_Token_Measurements.md`'s
  note asks: at the reset, just before the start, and at each close).
- **Keep the pick research's tokens apart (developer's choice, 2026-11-25).** The whole-list pick research (§2.1) is part of this run and
  counts toward its cost, but its units are logged under their own unit names (`Kunlun_K01` … ) with their own total line in
  `TOKEN_LOG_Kunlun.md`, so the run's totals give **both numbers: the ULM's own steps, and its pick research**. At Step 10, add a row
  "Whole-list pick research" to `ULM_Token_Measurements.md` for Kunlun (Ariun Nuur's was inside its Phase 10 units).

## 2 · What has changed since the startup file was written (2026-11-18)

### 2.1 ⛔ LAW 0-P: the whole pick list is researched, in this run, at full depth (`DR-144`, `DR-145`; developer, 2026-11-25)

- **The law** (project `CLAUDE.md`; `DR-144`; amended by `DR-145` item 1): every ULM run fully and thoroughly researches **every** pick on
  the whole list, the official picks (`Cities/Inspirational-Influences.md`) **and every row of the candidate list**
  (`Reference/Real-World/Inspiration_Place_Research/candidates/Kunlun.md`), whatever its tier. **Tiers decide only how prominently a pick
  figures in the place, never how thoroughly it is researched.** A reading list that gives a reader only part of the pick list is a defect.
- **Where Kunlun stands (checked by structure on 2026-11-25):** `candidates/Kunlun.md` §2 holds **98 numbered rows**.
  - **#1–#4** are the official picks (marked `[EXISTING]`), already researched in two rounds (unit `Kunlun`,
    `Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R1/R2.md`).
  - ⛔ **#5–#97, all 93, are researched in this run. ALL of them** (`DR-146`): rows with a tier and rows **with no tier set** (the
    developer's review never tiered the third batch, rows 66–98: `candidates/_REVIEW_PROGRESS.md` L23), rows the review notes flag as
    **repeating another location's subject** (researched on Kunlun's own terms; the other location's name never goes into an input), and
    rows that look like a poor fit. No label, status or note removes a row.
  - **#98** (solo road-travel music, subnet-wide) is the **only** row not researched, by the developer's rulings of 2026-11-19 and
    2026-11-20 (its own study after the CST; `_LAW_0-P_COVERAGE_TRACKER.md`).
  - The file's **§3 "Gaps and doubts"** adds no new places; its per-row doubts (#3, #6, #9 … #83) go into those rows' care notes as things to
    verify (row #3 is an official pick already researched: give its doubt to Step 3's readers instead). **If any part of the file, or
    `candidates/_DEVELOPER_ADDITIONS.md`, names a place that is not a numbered row, ask the developer whether it is a pick; never decide.**
  - Before building anything, recount from the file: 93 rows to build, every one once.
- **The developer's choice (2026-11-25): in the run, at full depth, before Step 3.** The 93 rows are researched as **their own research
  units** (`DR-144` item 4: a full candidate list gets its own units with their own web budget), **two rounds each, by the standing
  inspiration-place protocol**, exactly as Casey's whole list was. Step 3 and Phase 10 process B then read the results.
- **How (the Casey machinery, already proven on 102 rows):**
  1. Read `Reference/Real-World/Inspiration_Place_Research/HANDOFF_Casey_Full_Pick_Research_Day2.md` **§3, §5 and §6 only** (budget and
     measurements, the prompts, the do-nots), and `_PROTOCOL_AND_BRIEFS.md`, `WHAT_TO_LOOK_FOR.md`, `_DISPATCH_TEMPLATES.md` in that folder.
     **Never read that handoff's §2, §4 or §7** (they name Casey's picks), **the Casey section of `_TRACKER.md`, Casey's input files, its
     research files or its log.** The formats you need are given below.
  2. **Build the units** from `candidates/Kunlun.md` (the orchestrator reads it; readers never do): about **15–16 units of six rows**,
     grouped by shared facet, named **`Kunlun_K01`** onward (`Kunlun` is the official-picks unit). One input file each,
     `inputs/Kunlun_K<nn>.md`, in this form (the header proven on Casey's units, with the unit name, theme and drafting date filled in):
     ```
     # Research unit `Kunlun_K<nn>`: Kunlun, candidate list (<the unit's shared facet, in plain words>)

     This file holds ONLY the picks of this unit. Do not read any other unit's picks, any city's spec, or any other city's files.
     The picks below were drafted from general knowledge on <the candidate list's drafting date> and have NOT been verified. Each line gives the row number and the place, then a **claim to test** (an unverified drafting guess about why it might be a useful parallel; it is NOT a fact, and the research should confirm, narrow or correct it), then any care note (things to verify, and how to report sensitive history). Tiers are the developer's; do not judge them. Every pick gets the same full depth.

     - **#<row>** <place> // claim to test: <the row's "why it parallels" text> (<its K tags>). // care: <its care note, or "none">
     ```
     A care note that says "same nation note as #<n>" is written out as "Nation note: structure only." Anything the candidate file's own
     notes section flags as doubtful for a row is added to that row's care note as a thing to verify. **Copy rows as-is wherever realistically possible**;
     reword only where a row names a fictional place or uses the city's own facet codes, and log each change. **Strip any other Tepenian
     city's name** (real-world place names stay). Check mechanically: every row once, none missing.
  3. Add a **Kunlun K-unit section** at the foot of `_TRACKER.md` (append; do not read the sections above it) so
     `Worldspace/Locations-and-Levels/Universal_Location_Methodology/Tools/inspiration_tracker_set.py Kunlun_K<nn> <1|2> ✅` can tick it
     (the tool matches lines starting `` | `Kunlun_K01` | ``). Form: a `## Kunlun, whole candidate list (<n> rows; LAW 0-P, in the ULM run,
     added <date>)` heading, a one-paragraph dated note (scope, rows excluded and why, file names, the run log), then:
     ```
     | Unit | City | Subnet | Picks | Round 1 | Round 2 | Note |
     |---|---|---|---|---|---|---|
     | `Kunlun_K01` | Kunlun | Mirny ("Australian") Subnet | 6 | ☐ | ☐ | <theme> (#<row>, #<row>, …) |
     ```
  4. **Dispatch** with the Casey handoff §5 prompts, `Casey_C<NN>` replaced by `Kunlun_K<NN>` everywhere (slang file names included), plus
     the usual paragraph of local-language sources and sensitive histories, **dates never given from memory**. Outputs go to
     `Cities/Research_Logs/Kunlun_K<nn>_Inspiration_Place_Research_R<1|2>.md`. At most four agents at once; each unit's Round 2 as soon as
     its Round 1 is verified in the file.
  5. **After each return:** check the PROGRESS block and per-pick search lines yourself, grep the file for any Tepenian city name, tick the
     tracker, log the return (in the run's own logs, §4 below), and copy WANTED items to a **Documents wanted** list in the run's research
     log. **Never tick from an agent's report.**
  6. When the 93 rows are done, update the Kunlun rows of `_LAW_0-P_COVERAGE_TRACKER.md` (never ✅: that also needs the passes to read the
     whole list). **A thin unit is raised with the developer** (the Casey precedent: picks under ~30 searches are accepted when the empty
     angles are listed; a whole thin unit may go to a gap-fill).
- **Scale, so it is not a surprise:** Casey's two rounds cost **about 280–330 searches and about 1.1M agent tokens per six-row unit**. For
  ~16 units that is **roughly 4,500–5,000 searches and roughly 17–18M tokens** (by the developer's rule of thumb, ~1M ≈ 1% of the weekly
  allotment). These are the Casey run's measured rates applied to a new list: **estimates, not targets, and never a reason to thin
  anything.** The pick research alone will need **several sessions' worth of web budget**; that is expected and fine (`DR-146`).
- **Hours:** the pick-research units are ULM work in this run, so they run inside the 05:00–14:59 window like every other unit. Length is
  not a concern (`DR-146`).

### 2.2 The other new rulings (`DR-143` to `DR-145`), general items only

Carry these with the startup file's §4 list (which stops at `DR-142`). **Read only these general items; the rest of `DR-143` and `DR-145`
is another city's.**
- **`DR-143` item 4 (`DEC-700`, every city):** the national tower's name is a location name; readers and merge writers refer to it by its
  role, and copied source lines that carry it are marked EXEMPT.
- **`DR-144` items 1–4 and `DR-145` item 1:** LAW 0-P as in §2.1.
- **`DR-145` item 2:** **the ULM never uses the graph tool (graphify), warm or cold.** This supersedes the startup file's §3 wording
  ("warm run; `DR-6`"): the reason readers and the orchestrator ignore the graphify hook is now `DR-145` item 2.
- **`DR-145` item 3 (`DEC-1097`):** the memory files that name Kunlun **without** a band are addressed **before** the run: see §2.4.
- **`DR-145` item 6 (`DEC-1057`):** a Review Panel position that cannot be cast in the place may still be voiced, as an outsider archetype
  with opinions about the place without living there. Kept as data about **this** place only; it names no other city.
- **Not for this run:** the drafted method changes listed under `DEC-1102` (`M-417` and the rest) stay proposed; do not apply them.
  `DR-145` item 5's errata belong to another city's pass files; never open them.
- **`DR-146` (2026-11-25, every city):** all of the picks, not only the labeled ones (§2.1), and any ULM run may take as many sessions as
  the web-search allotment requires; right over quick.
- **Check for rulings after `DR-146`** with a heading search before Step −1; read any new general items.

### 2.3 The web budget (measured since the startup file was written)

- **The budget refills.** Measured on Casey's research (2026-11-20/21): about **1,000 at a session's start plus ~97 an hour**; the first
  refusal came at 1,528 searches 5 h 26 min in. A long session gives about 2,000. The startup file's **"above 850, stop"** rule is
  replaced by the Casey pacing rule: **capacity = 1,000 + ~97 × hours since the session started; dispatch a unit-round only when its
  worst case (270 searches for a pick unit) plus a ~100 reserve fits, with no credit for refill during its run.** When even that does not
  fit, **stop at the unit boundary, record exactly where the run stands, and continue in a fresh session** (or wait for the refill if the
  window has hours left). **A run that spans several sessions is normal and approved (`DR-146`).** Never thin, skip, merge or shorten a
  unit, a round or a list to fit a session.
  > **Developer, 2026-11-29 ~11:40 (session 2 of this run): the pacing worst case is 200 searches per pick unit-round, not 270.**
  > Measured so far this run: 81–170 searches per unit-round. So: dispatch a unit-round only when **used + each running unit-round's
  > worst remaining (200 minus its searches so far, never less than 30) + 200 + ~100 reserve ≤ capacity**; still no credit for refill
  > during a run. This changes only how many unit-rounds run at once; the prompts, the depth and the per-pick guidance are unchanged,
  > and a unit-round that goes past 200 is never cut short. If an agent hits the limit mid-unit, the STOP-note and resume rule above applies.
- **The counter:** `python3 Tools/web_quota_count.py --tasks <this session's tasks folder>`. On Casey's research the tool and the agents'
  own counts agreed within about 1%; trust the tool's figure when they differ. Its "quota/rate-limit" flags were false positives every
  time (fishing quotas, the word "quotation", HTTP 429 from websites, the project's own "There is no search budget" line): inspect before
  believing one.
- ⚠ **A second kind of stop: the account's 5-hour usage limit** (first met 2026-11-21, while another session was also running). It reaches
  agents as a WebSearch refusal: *"You've hit your 5-hour limit · resets …"*. **Handle it like a budget refusal:** the agent writes a STOP
  note; stop dispatching; after the reset, send a fresh agent the same prompt plus a resume line naming the STOP note (on 2026-11-21 the
  resume took 12 minutes). The error's time zone (America/Vancouver) differs from the machine's clock (MST). The counter does not flag
  this text, so read every STOP note.
- **Sites that refuse every automated fetch:** CBC (all pages) and gov.nu.ca; facts sourced only there stay UNVERIFIED.

### 2.4 The readiness check gains the memory classification (`DEC-1097`; developer, 2026-11-25)

Before Step −1, inside the readiness check (startup §2.3):
- **Fresh readers classify every memory file that names Kunlun and carries no `CONTAMINATION BAND — KUNLUN` line**, the way the
  previous check classified the thirteen (characterization, significance or vision-session shape → band; attribute-only → leave).
  **The orchestrator never opens those files or their lines**: it gives the readers the file list (found by a name search that prints
  file names only) and receives file names and verdicts. Include **the 29 lines the previous check could not classify** (its `REQ-289`).
- Band the files the readers agree on (a line under the header, as the thirteen carry), add them to the run's banned list in
  `RUN_PROGRESS_Kunlun.md`, and record the check. Ask the developer about any split verdict, banding it meanwhile (the cautious reading).
- Memory files written since 2026-11-18 that name Kunlun only as a schedule item (for example the Casey pause note) are expected to be
  attribute-only; the readers decide.

### 2.5 The morning-job prompt (replaces the startup file's §0.2)

Use this wording for every 05:02 one-shot job, so each morning reads this file as well:
> It is a morning window for the Kunlun ULM run. First run `date '+%Y-%m-%d %H:%M'` to confirm the clock is inside the 05:00-14:59 operating
> window (do not start a new piece after 14:00; if outside the window, stop and say so). Then read in full
> `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/HANDOFF_Kunlun_ULM_2026-11-29.md`
> and then `STARTUP_Kunlun_ULM_2026-11-29.md` beside it, and follow them (the handoff governs where they differ). Read
> `RUN_PROGRESS_Kunlun.md` beside them if it exists and resume from the next unfinished piece; otherwise begin with the startup file's
> Section 1, then Section 2. One piece at a time, each written to file and recorded before the next. Auto mode: do the work and ask only
> what blocks it. No commit, no push, never edit a pass file outside its own run, never compare any city with another, never declare
> anything complete, never start another city. When the window closes, update the progress file and the tracker, and give the developer a
> short plain-language summary of what ran, what is open, and what is next. Then run `CronList`: unless Step 10 is recorded or a job for
> tomorrow's 05:02 already exists, create ONE one-shot job for 05:02 tomorrow with this same prompt, word for word, and log its ID in the
> progress file.

**One job at a time, chained (developer, 2026-11-29 ~13:15; replaces the startup file's §7 and the earlier "seven mornings" rule).** There
is only ever **one** morning job: a one-shot job at **05:02 the next morning**, whatever date that is. Each morning's session creates the
next morning's job at its close (the last sentence of the prompt above), so the run picks up each day wherever the previous day left off,
for as many mornings as it takes, without a stack of pre-made jobs. **Rules:** run `CronList` before creating one, and never create a
second; the job is `recurring: false`, cron `2 5 <tomorrow's day> <tomorrow's month> *`; log its ID and date in the progress file. **A
session that hands off to a fresh session deletes its job first** (session-only jobs fire only in the session that made them, so two open
sessions with jobs would both start the run); **the session that stays open overnight is the one that holds the job.** When Step 10 is
recorded, delete the job and create no other.

## 3 · Method lessons from the Ariun Nuur run (procedure only, no content)

- **The readiness check is a check, not a T8 unit.** Ariun Nuur's Step 10 failed its handoff for calling it one. Record it as a check.
- **"Round 2 UNANIMOUS"** must say when a unit first failed Round 2 and passed only after repair; the bare word overstated five units
  (`DEC-1080`, `DR-145` item 7).
- **The whole-list pick research was bolted on at Phase 10** (the law arrived mid-run, 2026-11-19), in three sub-units at one round. That
  is why this run does it first, in its own units, at full depth (§2.1).
- **A mid-run fresh session for web quota** happened once; it resumed from the progress file. Same rule here: the progress file and the
  readers' staging folders are the state; never resume from memory.
- **Orchestrator helpers** from that run are saved as new files in `Tools/Orchestrator_Helpers_Ariun_Nuur_2026-11/` (for example
  `tokrow.py`, `save_reply.py`, `insert_rows.py`, `anchor_sweep.py`, `file_decs.py`, `exact_fields.py`, and brief templates for Steps 7–10).
  **Read each one before using it**; they were written for that run, and a template may carry its city's wording, so check every line
  that goes into a Kunlun brief. Never edit them; copy and adapt in a scratch folder.
- **Decisions file numbering:** the highest number on 2026-11-25 was **DEC-1105**; check again before filing (startup §3).

## 4 · Logs for the pick-research units

The run's own logs take these too (no separate city log): each dispatch and return as a line in `RUN_PROGRESS_Kunlun.md` (time, unit,
round, agent ID; on return: picks ticked, searches, `subagent_tokens`, tool uses, duration, snags); each notification as a row in
`TOKEN_LOG_Kunlun.md`; research notes, refused sites and the **Documents wanted** list in `Cities/Research_Logs/Kunlun_Research_Log.md`.
**No reader is ever given the progress file** (startup §6).

## 5 · After Step 10

- Everything in the startup file's §2 item 11 (record files, the tracker line, delete the cron jobs, the closing meter reading, the token
  totals into `ULM_Token_Measurements.md`, the developer's summary). **Kunlun is not declared complete; start no other city.**
- **What comes next (developer, 2026-11-25), each in its own fresh session, only on the developer's word:**
  1. **Casey's pick research resumes** from `Reference/Real-World/Inspiration_Place_Research/HANDOFF_Casey_Full_Pick_Research_Day2.md`
     (C18 R2, C19 R2, C20, then the gap-fill).
  2. **Then the whole-list pick research for the other remaining Mirny cities.** Kunlun's whole list is covered by this run (§2.1);
     the coverage tracker shows which cities remain.

## 6 · Do not

Everything in the startup file's §3 holds. Also: never open a Casey, Ariun Nuur or Relung Panen file of any kind during this run (the
only exception is Casey's pick-research handoff at its §3, §5 and §6, for procedure; the shared protocol files in that folder are not any
city's); never run Casey's or any
other city's research in this session; no commit or push unless the developer asks.
