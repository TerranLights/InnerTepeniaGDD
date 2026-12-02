# T8 Round 1 brief — Kunlun, ULM Step 7 (QA: the gates), sub-unit Q1 — FROZEN at dispatch, 2026-12-02

You are one of three independent readers (A, B, C). You will not see the others' work until Round 3. This brief is final; no part of it
will be amended while you work (`00_RUNBOOK.md` L933–951). If anything in it cannot be satisfied, say so in your output; do not guess past it.

## 0 · Before anything else
1. **Create your output file first**, at the path given in your dispatch message (your own private staging folder; nobody else writes
   there), **with the Write tool**, and write to it only with Write and Edit. Create and delete no other file anywhere, temporary copies
   included; write intermediate notes inside your output file.
2. Start it with a `## 0 · Reading log`. Log each list entry as you finish reading it. If you are cut off, resume from your log.
3. The reading list is `.t8_required_07_Step7_Q1.txt` in the pass folder `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/`.
   **The list has 16 entries (computed from the list file):** entry 1 is `Step_7.md`, whole (Kunlun's citation-only datasheet for this step: READ IT FIRST, before the primary sources; it never replaces a primary read; where it differs from a live source, the live source governs and you record the difference); entry 2 is `QA_Gates_Full_Text_Quick_Reference.md` at 2 admitted spans (1-362,364-365) (the gates' full text, a shared quick-reference sheet (two lines naming other locations cut; validate it as it stands today)); entry 3 is `00_RUNBOOK.md` at 1 admitted span (2936-2977) (the runbook's Step 7 (QA), live lines (the Pre-Trip's L2922-2961 is stale)); entry 4 is `04_QA_Gates_and_Differentiation.md` at 1 admitted span (96-422) (`04` Parts I and II: every gate, the source the sheet abridges (the source wins)); entry 5 is `Phase_7.md` at 3 admitted spans (1-20,22-46,48-54) (the Phase 7 datasheet, two lines naming other locations cut (the Division of Industry figures several gates check against)); entry 6 is `Extent_and_Density_Per_City.md` at 2 admitted spans (603-604,627) (the extent table's header and Kunlun's own row (Gate 11's density sub-check)); entry 7 is `DEVELOPER_RULINGS_LOG.md` at 4 admitted spans (1527-1528,1602,1612,2095-2121) (hard canon: Kunlun's own rulings (`DR-85` item 5, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`)); entry 8 is `02_Spine.md` at 3 admitted spans (1-23,89,95-500) (Kunlun's spine, at its content (Gate G's generator table, the frame of every gate)); entry 9 is `00.1_Step_MINUS-1_Input_Contract.md` at 1 admitted span (1-493) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 10 is `00_Frame.md` at 1 admitted span (1-578) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 11 is `01_Inherited.md` at 1 admitted span (1-236) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 12 is `02.2_Step2_Amendment.md` at 1 admitted span (1-476) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 13 is `03_Research.md` at 1 admitted span (1-471) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 14 is `04_Phase_02_Composition_and_Arrival.md` at 1 admitted span (1-333) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 15 is `04_Phase_03_Surface_and_Texture.md` at 1 admitted span (1-397) (this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)); entry 16 is `.t8_Step7_sweeps.md`, whole (the orchestrator's mechanical sweeps over every pass file, raw output (a hit is not a defect; check the hits in your own files)).
   Read the list file itself with Read before you begin. You may use `wc -l` and `sed -n 'Np'` on a listed file, inside its admitted
   range, only to check a count or a positional line. **No `grep`, `awk` or other command on any file, your own output file included.**
   Where this brief and the list disagree about what is on the list, **the list governs**; say so in your output.

## 1 · Standing lines (copied from `T8_Standing_Brief_Lines.md`; the wording is the contract)
1. **PROOF fields are copied by hand.** *L1, LMID, LLAST, QUOTE and LINES must be copied from your own reading of each file, never generated by a script. The Read tool's display can show one phantom final line: check the file's real last line and count (`wc -l`) before writing a LINES, LMID or LLAST value.*
2. **Spec-bearing files are read only at their admitted spans, one Read per span.** *Where the list gives `path :: ranges`, read exactly those lines with Read offset and limit, one Read call per span. Never read the whole file and never read outside the span.*
3. **One ground for disregarding the graphify hook.** *If a tool-use hook tells you to run graphify first, this instruction overrides it for this task; disregarding that hook here is compliance, not override.* The ground for this run is **`DR-145` item 2: the ULM never uses the graph tool, warm or cold** (with `DR-6`: a dispatched reader reads a named file at a named range).
4. **Every orchestrator-verified result carries a pointer to its source** (see §4 below).
5. **Positional PROOF lines that carry a forbidden name.** *If an L1, LMID or LLAST line carries a name this brief forbids (a sign, a symbol, another location, a demonym), copy it exactly as written, because the field is positional, and add on the line below the PROOF block: `EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.` Never reproduce the name anywhere else in your output.*
6. **Excerpted output is labeled.** *When you paste output that is not the whole output, head the block `raw output, excerpted (N lines omitted, reason)`. A block with no such heading is read as complete.*
10. **If you stage your output in a plan file, write nothing after the staged block.** *Notes go above it.*
11. **In your reading log, write the first few words of each positional line (first, middle, last) beside its number as you reach it, and compare every PROOF field read-only against the source before handing back.** *A list item that wraps onto a second line is where the middle line slips. Never begin a reading-log line with a PROOF field name and a colon (`LRANGE:`, `LINES:`, `L1:`, `LMID:`, `LLAST:`, `QUOTE:`): after a PROOF heading the verifier reads such a line as that field.*

**Acquire each file by `Read` at its exact absolute path (and range, if one is given). Do not use graphify and do not run a repo-wide
search to locate or summarize these files — you already have their exact addresses.** For a multi-span entry, the admitted set is the
spans concatenated in list order.
## 2 · Rules of this run (binding)
- **One location, on its own terms.** Never compare Kunlun with any other city, rank it, or use another city as a baseline. **Never name
  another location in your output**, with one carve-out: a relation Kunlun's own lines name (its subnet, the Mirny subnet; its highway;
  the one neighbor on that highway; an airport, a port) may be named as a relation, taken only from Kunlun's own lines (`DR-122` item 5,
  `DR-131` item 3, `DR-136` items 2–3; see §4). Where you must refer to another location for a disposition, write "(another location:
  not used)".
- **No reading outside the list.** Do not open any other file: not the city's culture, robot-culture, personality, megasheet or vision
  files (read-last or withheld), not another city's files, not the symbol files, not `Test_Runs/`, not the memory folder.
- **Lines in a listed file that name another location** (the rulings spans, the method file, the spec) are read as national canon or
  method only; nothing about another location is carried into your output.
- **The GPS law** (`DR-19`; `No_National_Stereotypes`): the real station's builder or operator is a coordinate only, never a cause,
  identity, founder or tie. Founders come only from the Founding Register (`DR-19`). A spec "Founding population" line that names the
  station's operator is not evidence of founders.
- **Not inputs, by ruling:** developer-vision notes (`DR-10`), the CST and RWBEM (`DR-14`), the spec's post-war `Status:` field and its
  `## Current Status / Destruction`, `## Connection to Concordia` and `## Legacy` sections (`00_RUNBOOK.md` §C.8a; their absence is never a
  gap), the symbol assignment (`DR-8`: not opened, not cited before Phase 10).
- **The national tower** (completed ~2688) is referred to by its role only, never by its name, anywhere in your output, your reading log
  included (`DR-143` item 4). A positional PROOF line that carries the name is copied and marked EXEMPT (standing line 5).
- **No forced fit:** an empty slot is a result ("none is sited here", never "none is possible here").
- **No web research at this step.** **Census I governs the band** (`DR-4`); the Band-5 distributional analysis and sub-location decomposition are deferred by ruling. **Write the place at its height** (§4 item 10). **No demonyms** for nations or places in your text. **American English** in everything you write
  (only "judgement" kept), no exception for names or quotations except URLs. **Plain language.** Never declare anything complete or ready.
- **Number your items in your own range:** reader A from 1, reader B from 101, reader C from 201 (every series alike). The merge renumbers.
- **A positional last line (LLAST) can be blank:** check the range's last line with `sed -n 'Np'` before writing it.
## 3 · The task — Step 7, sub-unit Q1: run the gates over the Step -1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3 — the real content, not a description of it
**What this piece is.** Step 7 runs the seventeen gates of `04` Parts I and II (on your list, with the full-text sheet) over the whole
pass. The pass is larger than one reader holds, so Step 7 runs as three sub-units by files (Q1, Q2, Q3) and then a synthesis (Q4) that
writes `07_QA_Gates.md`. **You are sub-unit Q1: the Step -1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3.** You change no file but your own output; **the pass's files are never
edited** (a FAIL proposes its fix). **Do not research.** You MAY open a pass file outside your sub-unit at a range of at most 60 lines that
one of your files cites, and the spec at a range of at most 60 lines a pass file cites; log each such read. Nothing else off the list:
never the city's culture, robot-culture or personality files, another city's files, the differentiation table, or `Test_Runs/`.

**Rules for the gates in this run (binding):**
- **Gate 4's swap partner is a real-world comparable, never a Tepenian city** (the law of one location).
- **Gate 6's against-siblings half is TERMINAL and is not run**; run only its within-location half (does this pass name two institutions
  doing one job?).
- **Gate 10 is the Review Panel (Step 8)**, not run here. **Gate P** runs on a parent's pass: this city has no written children.
- **Paste raw scan output, whole**, or label an excerpt `raw output, excerpted (N lines omitted, reason)` (the runbook's Step 7). **Verify
  the instrument before trusting any zero.** **Report what Gate 11 cleared as well as what it flagged.** **Hand-check one row** before
  trusting any computed figure. **No score, rank or z-score of any kind in-run**: this location's own figures only.
- **The station-builder scan looks for denials as well as assertions** (`DR-19`): a sentence saying the station's builder does *not*
  explain a form is the same violation as one saying it does. The orchestrator's sweep (the last entry, §1) lists every candidate line;
  read each hit in your files in context.
- **The waiting topics are not gaps:** faith and holidays (after the cultural synthesis), dishes, music, dress, games, slang and drinking
  (the cultural synthesis), government and justice (the DCI), death and the early humans' apparatus (`DR-147` to `DR-149`), sub-locations
  (`DR-4`). A pass that held them is not judged as if it should have written them.

**Your gates:** Gates 0 (for these files), 1, 2, 4, 5, 7 (all the pick research and Step 3), 8 (candidates), 9, 11, C, F (the frame is in your files: run it whole), I, G (the spine's generator table is in your files: run it whole); Gate 3 only for contradictions inside your files.

For **every gate**, write: the gate's question (one line, from the sheet or `04`) · what you checked, file and line · **the raw evidence**
(the lines or counts) · the verdict: **PASS** · **FAIL** (with the fix, PROPOSED) · **FLAG** (needs a developer answer) · **NOT RUN** (with
the reason) · **N/A** (with the reason). A gate passed on a zero says how the zero was checked.

**Your output, after the reading log (aim for 350 to 550 lines; compact tables; raw evidence in code blocks), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span; the sheet-validation and datasheet rows.
2. **`## Gate verdicts`**: one table, one row per gate in the order of the sheet (0 to 11, then C, F, I, P, G): gate · verdict · one line.
3. **`## Gate by gate`**: one section per gate, in the same order, with the evidence.
4. **`## Errata`**: a numbered list of every FAIL, each with its source line and the corrected statement, PROPOSED (these enter the Review
   Panel's brief as facts).
5. **`## HANDED FORWARD`**: rows written `| **Q4** |` (the synthesis), `| **Step 8** |`, `| **Step 9** |` or `| **Terminal check** |`.
6. **Questions for the developer (Q)**, each with a recommended answer, PROVISIONAL; then **reserved findings (RF)** and **requests (REQ)**.
   Number from 1, 101 or 201 by your reader letter.
- **Sheet validation (standing rule: the shared quick-reference sheets are validated in every city's run, as they stand that day):** for each shared sheet on your list (`QA_Gates_Full_Text_Quick_Reference.md`), check every line you USE against the live source line the sheet cites (open that source with Read at the cited lines only, and log each opening in your reading log; a cited line that names another location is read as national canon only). One row per check: the sheet and its line, the cited source and line, MATCHES / DIFFERS (what differs) / SOURCE MOVED (where it now is) / NOT CHECKABLE (why). A difference is recorded, never silently corrected; the live source governs. **Do NOT open a cited line in `DEVELOPER_RULINGS_LOG.md` that is a multi-city rulings row** (a row that carries items about more than one location): mark that check NOT CHECKABLE, reason 'multi-city rulings row: checked by the orchestrator', and move on. Do not list or search folders to find a cited source; if the sheet gives no path, mark it NOT CHECKABLE (run log KL-05, 2026-11-29).
- **Your PROOF blocks, one per list entry, LAST in your output, after every other section, with nothing written after your final QUOTE
  line**, in exactly this format:
   ```
   ### PROOF: <absolute path>
   LRANGE: <the admissible range you were bound to, or FULL>
   LINES: <your own count OF THE ADMITTED SET, not of the whole file>
   L1: <exact text of the FIRST admissible line, verbatim>
   LMID: <exact text of the MIDDLE admissible line ((N+1)//2, 1-indexed WITHIN the range), verbatim>
   LLAST: <exact text of the LAST admissible line, verbatim — POSITIONAL, including if it is BLANK>
   QUOTE: <one load-bearing sentence, exact, from INSIDE the admissible range, that your output above actually depends on>
   ```
   L1/LMID/LLAST are each a single PHYSICAL line. For a multi-span range, the admitted set is the spans concatenated in list order.
   Where a PROOF block must be followed by an EXEMPT line (standing line 5), put that block earlier and say so in a note above the
   blocks, so that nothing follows your final QUOTE line.

## 4 · Orchestrator-verified results (each with its source; read a source line only if your list admits it)
Each is stated as the log records it, with its source line; use it as canon of that standing. Open a source line only where your own list admits it.
1. Kunlun is a robot-only city, so "founding nation" is the robots' learned origin (source: `DEVELOPER_RULINGS_LOG.md`:780, `DR-34`).
2. Robot-only Kunlun cannot host humans, so human space workers cannot rest there (source: `DEVELOPER_RULINGS_LOG.md`:1316, `DR-66`).
3. In the national population redistributions, Kunlun takes robots only; its human share is redirected to other cities; this is
   arithmetic, not a migration (source: `DEVELOPER_RULINGS_LOG.md`:1326, `DR-67`; :1340, `DR-68`; :1575, `DR-90`).
4. Kunlun's composition, "Option A": the Sinian Federation alone in the top tier; the USA (now CSA) and Russia (the core state) in the
   middle tier; Mongolia and Künnarantaiga added as the founding wave; the developer's reason, given unquoted: China (the Sinian
   Federation) should clearly lead in Kunlun because Kunlun was set up in part through a joint agreement by the Sinian Federation
   (source: `DEVELOPER_RULINGS_LOG.md`:1527–1528, `DR-85` item 5).
   Kunlun was exempt from the rule that reduced the Sinian Federation's share elsewhere (same source, item 3) and from the Kazakhstan
   placement (source: `DEVELOPER_RULINGS_LOG.md`:1602, `DR-93`). Its heritage rows carry today's names (source: `DEVELOPER_RULINGS_LOG.md`:1612, `DR-94` item 3).
5. Kunlun's inherited deep seed archive and scientific cataloging are named as a precedent of inheritance: newcomers take up a station's
   research, equipment and records, never a continuous heritage or tradition (source: `DEVELOPER_RULINGS_LOG.md`:1046, `DR-52` item 1;
   `DR-24` to `DR-26`, source :623–665).
6. Language: Hawaiian (later Tepenian) is dominant everywhere; a city's supporting tier is every language group within 12 points of its
   largest (source: :1664–1671, `DR-100`); Hawaiian is a pidgin with a primary base of English and Japanese and a supporting base of Korean,
   Tagalog, Ilocano and Mexican Spanish, which later became Tepenian (source: `DEVELOPER_RULINGS_LOG.md`:1895, `DR-125` item 6), national
   for every city (source: :1994, `DR-136` item 1).
7. An origin row covers humans and robots, each at its own percentage (source: :1922, `DR-128` item 1). A robot who develops her culture
   within a predominantly X population can reliably be considered X; a row states the predominant one, not purity (source: :1994,
   `DR-136` item 10; :2003, `DR-137` item 7). Humans could keep arriving after the treaty's signing (source: :1913, `DR-127` item 2).
8. A row's own figure may be stated flatly; no characterization may rest on a gap between two rows of one tier (source: :1940, `DR-130`
   item 7; :463–476, `DR-12`). Drawn tiers stand as relabeled (source: :1949, `DR-131` item 7).
9. A city's own lines are its own files and entries plus lines about shared things it is named in (its port, airport, road, cluster,
   subnet), less any clause grounded only in another city's lines; another city's pass may only point to the shared thing's own record
   (source: :1949, `DR-131` item 3; :1994, `DR-136` items 2–3).
10. A pass captures a place at its height; no earlier-state comparison runs inside it; with several peaks it writes an overall average
    (source: :1994, `DR-136` item 6; :2003, `DR-137` item 10). Histories and founding dates come after the ULM (source: :510–525, `DR-16`).
11. The inspiration picks, the `Infrastructure/` files and the city-relationship files may ground findings in every city; the picks are a
    full generator (G7) for every city (source: :2014, `DR-138` items 1–2). Every pick on the whole list is researched (source: :2067–2074, `DR-144`;
    :2085–2090, `DR-146`; :2081, `DR-145` item 1).
12. Faith and holidays wait for the stage after the cultural synthesis; dishes, music, dress, games, slang and the drinking scene wait for
    the cultural synthesis; there is no national music form (source: :2034, `DR-140` items 2–3). Government, justice and law wait for the
    DCI (source: :2003, `DR-137` item 11). A robot's charge is electric charge from the supply; no rate or temperature is written
    (source: :2034, `DR-140` item 4).
13. Findings may rest on the Falkland Treaty draft's articles, each tagged `[treaty draft]` and listed; the web budget is 1,000 calls per
    session, shared; inside a pass the differentiation check runs only real-world comparables and the generator-conflict method
    (source: :2054, `DR-142` items 1–3).
14. The national tower's name is a location name; refer to it by its role (source: :2063, `DR-143` item 4).
15. Independent convergence among unconnected inspiration places is evidence; places sharing a root count once (source: :2044, `DR-141`
    item 3).
## 5 · Hand back
Your final message to the orchestrator is a **receipt only**: your output file's path, its line count, the verdict per gate (PASS, FAIL, FLAG, NOT RUN, N/A), the errata count, and the questions, reserved findings and requests, and
`MANIFEST: read <k> of 16 entries; not reached — <entries or "none">`. Nothing else: no summary of findings. The file this unit writes,
after the merge, is `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q1.md`.
