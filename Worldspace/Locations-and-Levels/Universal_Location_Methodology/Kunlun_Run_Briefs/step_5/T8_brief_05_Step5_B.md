# T8 Round 1 brief — Kunlun, ULM Step 5, Stage B (the read-last check) — FROZEN at dispatch, 2026-12-02

You are one of three independent readers (A, B, C). You will not see the others' work until Round 3. This brief is final; no part of it
will be amended while you work (`00_RUNBOOK.md` L933–951). If anything in it cannot be satisfied, say so in your output; do not guess past it.

## 0 · Before anything else
1. **Create your output file first**, at the path given in your dispatch message (your own private staging folder; nobody else writes
   there), **with the Write tool**, and write to it only with Write and Edit. Create and delete no other file anywhere, temporary copies
   included; write intermediate notes inside your output file.
2. Start it with a `## 0 · Reading log`. Log each list entry as you finish reading it. If you are cut off, resume from your log.
3. The reading list is `.t8_required_05_Step5_B.txt` in the pass folder `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/`.
   **The list has 21 entries (computed from the list file):** entry 1 is `Step_5.md`, whole (Kunlun's citation-only datasheet for this step: READ IT FIRST, before the primary sources; it never replaces a primary read; where it differs from a live source, the live source governs and you record the difference); entry 2 is `00_RUNBOOK.md` at 1 admitted span (2760-2895) (the runbook's Step 5 (reconciliation and the close pass), live lines (the Pre-Trip's L2753-2885 is stale)); entry 3 is `02_Generators_Capability_and_Symbols.md` at 1 admitted span (610-633) (REQUIRED READING: `02` §5.3, the both-are-true test); entry 4 is `05_The_Input_Contract.md` at 2 admitted spans (468-649,662-741) (REQUIRED READING: `05` §6.1 (the circularity rule) and §6.3 (ratification, a separate axis)); entry 5 is `04_QA_Gates_and_Differentiation.md` at 1 admitted span (156-212) (REQUIRED READING: `04`, Gate 6 and the note under it (the both-are-true test governs pass-against-canon conflict too)); entry 6 is `03_The_Phase_Spine.md` at 1 admitted span (232-270) (the phase spine's §0.4, the close-pass docket (draft order is not close order)); entry 7 is `DEVELOPER_RULINGS_LOG.md` at 4 admitted spans (1527-1528,1602,1612,2095-2121) (hard canon: Kunlun's own rulings (`DR-85` item 5, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`)); entry 8 is `02_Spine.md` at 3 admitted spans (1-23,89,95-500) (Kunlun's spine, at its content); entry 9 is `04_Phase_02_Composition_and_Arrival.md` at 3 admitted spans (82,239,282-296) (Phase 2, at its axis section (the strongest-finding check reads every phase's axis)); entry 10 is `04_Phase_03_Surface_and_Texture.md` at 5 admitted spans (81,96,340-362,394,408) (Phase 3, at its axis section (the strongest-finding check reads every phase's axis)); entry 11 is `04_Phase_04_Ordinary_Life.md` at 2 admitted spans (84,352-357) (Phase 4, at its axis section (the strongest-finding check reads every phase's axis)); entry 12 is `04_Phase_05_Relation_and_Geometry.md` at 4 admitted spans (64,105,311-316,374) (Phase 5, at its axis section (the strongest-finding check reads every phase's axis)); entry 13 is `04_Phase_06_Meaning.md` at 5 admitted spans (90,97,314-319,390,528) (Phase 6, at its axis section (the strongest-finding check reads every phase's axis)); entry 14 is `04_Phase_07_Order.md` at 4 admitted spans (100,164,366-380,446) (Phase 7, at its axis section (the strongest-finding check reads every phase's axis)); entry 15 is `04_Phase_08_Making.md` at 6 admitted spans (82,85,89-90,98,313-334,415) (Phase 8, at its axis section (the strongest-finding check reads every phase's axis)); entry 16 is `04_Phase_09_Populations.md` at 10 admitted spans (77,127,129,149,153,163-172,176-208,212-240,354-376,424) (Phase 9, at its lens decision, populations, per-population culture and axis (the zodiac lens's person-shaped results amend it here)); entry 17 is `04_Phase_10_Catalog.md` at 17 admitted spans (1,5,30,127,129,132,134-135,142,146-147,162,197-219,221-272,726,728-733,781-790,800,880) (Phase 10, at its zodiac lens, symbol determination, axis and HANDED FORWARD sections); entry 18 is `05_Reconciliation.md`, whole (Stage A's result, whole (SEALED by the orchestrator before this unit: sha256 and a byte copy; it is the record you check the read-last files against; its last paragraph names the leg to check)); entry 19 is `Kunlun.md`, whole (READ LAST, AS A CHECK, NEVER AN INPUT: the city's own culture file, opened here for the first time); entry 20 is `Kunlun.md`, whole (READ LAST, AS A CHECK, NEVER AN INPUT: the city's own robot-culture file, opened here for the first time); entry 21 is `Kunlun.md`, whole (READ LAST, conclusion-tier: a prior personality read of the city, opened here for the first time).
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
## 3 · The task — Step 5, Stage B (the read-last check): the city's own read-last files, opened for the first time, as a check — the real content, not a description of it
**What this piece is.** Stage A of Step 5 is written and sealed (`05_Reconciliation.md`, on your list): the pass reconciled, the
strongest finding named, and **the one leg a later-read file could contradict** named before any read-last file was opened. **This unit
opens the city's own culture file, its robot-culture file and a prior personality read (the last three entries) for the first time,
as a check against everything already written, never as an input.** Your output is appended by the orchestrator to the sealed file as
its Stage B section; it never rewrites Stage A. You change no file but your own output. Do not research. Never compare Kunlun with any
other city.

**Read the list in order: the last three entries only after the rest, and log the moment you open them.** §2's line "not the city's culture, robot-culture, personality … files (read-last or withheld)" holds until then; at that point
the last three entries are on your list, whole.

**What to write:**
1. **The named leg, checked first:** quote Stage A's named leg; say whether the read-last files support it, contradict it, or are silent,
   with the line.
2. **Every point of contact** between a read-last file and the pass: `| # | Read-last file, line | The pass (file, row) | Agrees · differs · silent | Resolution |`.
   Run the **both-are-true test** on every difference (`02` §5.3, and the note under Gate 6 in `04`: a difference with a culture file is
   very often a scale mismatch, public and private, mainstream and counterculture, an older generation and a newer one, a legal fact and
   a narrative one). **Never kill or soften a pass finding because a read-last file says otherwise:** these files are tier 3 at most
   (derived; the personality read is conclusion-tier); where the pass is right, the result is a row in the proposed-correction docket.
3. **Material only the read-last files carry:** list it, each with whether the pass would have reached it on its own inputs. Admit
   nothing into the pass from them: a thing worth having is a question for the developer, never a finding.
4. **Out of frame:** **every read-last line that names or compares another location is never used** (the one-location law; the orchestrator
   counted 34 and 37 such lines in the culture and robot-culture files by a name search that printed line numbers only): a claim about
   Kunlun that rests on a comparison with another place is marked out of frame, never reproduced with the other place's name, and never
   carried into the pass. Also out of frame: any read-last line that rests only on excluded material (post-war status, vision notes, test runs, faith or holiday
   forms held by `DR-140`, death and the early humans held by `DR-147` to `DR-149`) is marked out of frame.
5. **The proposed-correction docket, Stage B rows:** one row per real difference where the pass's finding is the better-grounded one:
   the read-last file and line, the pass's finding, the proposed change, a confidence. Proposed, never applied.
6. **Does anything here reopen Stage A?** Only a genuine contradiction that the both-are-true test cannot resolve does; name it and route
   it to Step 7 (Gate 6's note) or to the developer. Otherwise say "Stage A stands."

**Your output, after the reading log (aim for 300 to 500 lines; compact tables, one line per row; no long quotation), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span, the moment the last three were opened recorded.
2. One section per item 1 to 6 above, in that order.
3. **`## HANDED FORWARD`**: rows written `| **Step 6** |`, `| **Step 7** |` or `| **Step 8** |`.
4. **Questions for the developer (Q)**, each with a recommended answer, PROVISIONAL; then **reserved findings (RF)** and **requests (REQ)**.
   Number from 1, 101 or 201 by your reader letter.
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
Your final message to the orchestrator is a **receipt only**: your output file's path, its line count, the rows in each section of §3, and the questions, reserved findings and requests, and
`MANIFEST: read <k> of 21 entries; not reached — <entries or "none">`. Nothing else: no summary of findings. The file this unit writes,
after the merge, is `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05.2_Step5_StageB_ReadLast_Check.md`.
