# T8 Round 1 brief — Kunlun, ULM Step 4, Phase 2: composition and arrival — FROZEN at dispatch, 2026-12-01

You are one of three independent readers (A, B, C). You will not see the others' work until Round 3. This brief is final; no part of it
will be amended while you work (`00_RUNBOOK.md` L933–951). If anything in it cannot be satisfied, say so in your output; do not guess past it.

## 0 · Before anything else
1. **Create your output file first**, at the path given in your dispatch message (your own private staging folder; nobody else writes
   there), **with the Write tool**, and write to it only with Write and Edit. Create and delete no other file anywhere, temporary copies
   included; write intermediate notes inside your output file.
2. Start it with a `## 0 · Reading log`. Log each list entry as you finish reading it. If you are cut off, resume from your log.
3. The reading list is `.t8_required_04_Phase_02.txt` in the pass folder `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/`.
   **The list has 22 entries (computed from the list file):** entry 1 is `Phase_2.md`, whole (Kunlun's citation-only datasheet for this step: READ IT FIRST, before the primary sources; it never replaces a primary read; where it differs from a live source, the live source governs and you record the difference); entry 2 is `No_National_Stereotypes_Quick_Reference.md`, whole (a shared quick-reference sheet, identical for every city: READ IT FIRST, before the primary sources; validate it as it stands today, see the sheet-validation section of §3); entry 3 is `Founders_and_Renames_Quick_Reference.md`, whole (a shared quick-reference sheet, identical for every city: READ IT FIRST, before the primary sources; validate it as it stands today, see the sheet-validation section of §3); entry 4 is `Falkland_Treaty_Quick_Reference.md`, whole (a shared quick-reference sheet, identical for every city: READ IT FIRST, before the primary sources; validate it as it stands today, see the sheet-validation section of §3); entry 5 is `00_RUNBOOK.md` at 2 admitted spans (2090-2317,2662-2752) (the runbook's sequencing ruling, the identity it governs and the Acts (§C.9b to §C.9e), then Step 4 (writing the phases)); entry 6 is `03_The_Phase_Spine.md` at 2 admitted spans (82-272,401-470) (the phase spine's general part (why eleven, the mechanics that apply to every phase, the canon classes, close order) and Phase 2 with its MUST OPEN block); entry 7 is `Robot_Physiology_and_Cultural_Practices.md`, whole (the general robot file, whole (`00_RUNBOOK.md` §C.10: it binds every phase)); entry 8 is `00b_General_Population_Discipline.md`, whole (the general-population discipline, whole); entry 9 is `00d_Shadow_Proportion_Discipline.md`, whole (the shadow-proportion discipline, whole); entry 10 is `No_National_Stereotypes.md`, whole (MUST OPEN: the binding no-national-stereotypes law, whole); entry 11 is `Falkland_Treaty_Draft_v1.md`, whole (MUST OPEN: the founding instrument (the treaty draft), whole; a finding resting on an article is tagged [treaty draft] (DR-142)); entry 12 is `Scaffold.md`, whole (MUST OPEN (the treaty folder): its structural scaffold, whole); entry 13 is `Real_World_Influences.md`, whole (MUST OPEN (the treaty folder): its real-world influences record, whole (real-world treaties are sources, never a cause for Kunlun)); entry 14 is `Official_Population_Census.md` at 4 admitted spans (1-41,444-452,529,562) (MUST OPEN: the census at the spans the Step -1 contract admits (tier definitions, Kunlun's Section A entry, its Census I row, L562)); entry 15 is `Founding_Register.md` at 2 admitted spans (36-37,64) (the Founding Register's header lines and Kunlun's own row (DR-86 adds the city's own row to Phase 2; founders come only from the Register, DR-19)); entry 16 is `DEVELOPER_RULINGS_LOG.md` at 4 admitted spans (1527-1528,1602,1612,2095-2121) (rulings on Kunlun's composition (DR-85 item 5, DR-93, DR-94 item 3) and Kunlun's own DR-147 to DR-149); entry 17 is `00.1_Step_MINUS-1_Input_Contract.md`, whole (the Step -1 input contract, whole (its line dispositions decide which spans of a source are admitted)); entry 18 is `00_Frame.md`, whole (the frame (Step 0, Phase 0), whole); entry 19 is `01_Inherited.md`, whole (the inherited audit (Step 1), whole); entry 20 is `02_Spine.md`, whole (the spine (Step 2, Phase 1), whole); entry 21 is `02.2_Step2_Amendment.md` at 2 admitted spans (1-21,262-479) (the Step 2 amendment at its header and its proposed spine amendments, handed rows, labor figure, early humans, sheet validation, cautions and HANDED FORWARD (its whole-list G7 profile tables are not admitted for this phase)); entry 22 is `03_Research.md` at 1 admitted span (1-565) (Step 3, at its content (its provenance tables are not admitted)).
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
## 3 · The task — write Kunlun's Phase 2, composition and arrival — the real content, not a description of it
**What this piece is.** Step 4 writes the phases (entry 5's Step 4 span), Phase 2 first: *who is actually here, in what proportion, from
where, and by what route did they come to be here?* (entry 6, Phase 2). Write it from canon and from this pass's own earlier files
(entries 17 to 22), folding the generators in as you write. You change no file but your own output. **Do not research.**

**Before you write (the orchestrator has run the handoff sweep for you).** The pass's earlier files hand Phase 2 these rows; answer every
one in a sweep table (`| File | Line | Row | How this phase takes it up |`), and say when a row is taken up only in part:
contract (entry 17) L531 and L539 · frame (entry 18) L603 and L666 · spine (entry 20) L486 (its row 69) · Step 2 amendment (entry 21)
L468 (its row 232) · Step 3 (entry 22) L458. *(Found by a normalized search for "Phase 2" over those files, line wraps joined; the
orchestrator read no row's text to build this list.)*

**What to write, by the phase's own process (entry 6, Phase 2, items A to E):**
1. **A · The composition from canon.** The census at its admitted spans (entry 14) and the rulings (entry 16; §4 items 1 to 8 below):
   who is here and in what proportion, read from the source with its own stated limits (a weighted ranking is not a headcount; no
   finding rests on a decimal or on a gap between two rows of one tier). **Census I governs the band** (`DR-4`). Founders come only from
   the Founding Register (entry 15; `DR-19`); a spec line naming the station's operator is never evidence of founders. Robots and humans
   are each written as canon gives them (Kunlun is robot-only, §4 item 1; the early humans of `DR-147` item 2, entry 16, are a past
   presence, written only as the rulings state it).
2. **B · The arrival modes and their mix** (entry 6's table): which modes apply to whom, in what rough mix, with grounds; a mode with no
   ground in this pass's lines is written "none is sited here", never forced (the law of no forced fit).
3. **C · The native layer and the transplanted layer, separated explicitly.** Apply the sequencing ruling (entry 5, §C.9b): composition
   first, then the origin-ethnicities and ethnic-cultures it unlocks, as starting stock only; then the divergence operator (§C.9d:
   time, separation, local environment, local struggles, local goals, local habits; lead with the five that vary, never with elapsed
   time) and the Acts (§C.9e: most of the frame is Act 2, Tepenian in name and identity). For robots the inheritance is mediated by the
   city's own culture (§C.9b constraint 2; entry 7). Refusing all ethnic material is a misreading; transplanting a source culture intact
   is the named failure. No demonyms for nations or places in your text.
4. **D · Borrowed Form,** only where a later category comes up empty and the capability reading already predicted the gap.
5. **E · Who is not here,** and why, from this pass's lines (an absent population is as characterizing as a present one).
6. **Band variance** (entry 6): the band from Census I, and what the band requires of this phase's writing.
7. **The differentiation axis:** name the mode mix in three or four words, in bold, then the peer-free test: *could this be true
   anywhere?* Never read or name another city.
8. **Push every finding to a physical or behavioral expression** (entry 5, Step 4), and apply the general-population and shadow
   disciplines (entries 8 and 9) throughout.

**Your output, after the reading log (aim for 400 to 600 lines; compact tables; no long quotation), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span; the phase's MUST OPEN rows (entry 6) each marked OPENED, REFUSED (with why) or
   n/a (with why), opened-and-empty written as a result; a **`Generators used:`** line naming each generator this phase drew on and its row in
   the Step −1 contract (entry 17), or "none new — carried from Phase N" (`00_RUNBOOK.md` §C.8c-i is cited by the contract and spine); and
   the **handoff sweep table** above.
2. One section per item 1 to 8 above, in that order.
3. **`T4 - SHED:`** one line: what this phase's axis had no use for.
4. **`## HANDED FORWARD`**: targets written `| **Phase N** |` or `| **Step N** |`, each with its rows (entry 6 says Phase 2 feeds Phases 4, 5 and 9).
5. **Questions for the developer (Q)**, each with a recommended answer, PROVISIONAL; then **reserved findings (RF)** and **requests (REQ)**.
   Number from 1, 101 or 201 by your reader letter.
- **Sheet validation (standing rule: the shared quick-reference sheets are validated in every city's run, as they stand that day):** for each shared sheet on your list (`No_National_Stereotypes_Quick_Reference.md`, `Founders_and_Renames_Quick_Reference.md`, `Falkland_Treaty_Quick_Reference.md`), check every line you USE against the live source line the sheet cites (open that source with Read at the cited lines only, and log each opening in your reading log; a cited line that names another location is read as national canon only). One row per check: the sheet and its line, the cited source and line, MATCHES / DIFFERS (what differs) / SOURCE MOVED (where it now is) / NOT CHECKABLE (why). A difference is recorded, never silently corrected; the live source governs. **Do NOT open a cited line in `DEVELOPER_RULINGS_LOG.md` that is a multi-city rulings row** (a row that carries items about more than one location): mark that check NOT CHECKABLE, reason 'multi-city rulings row: checked by the orchestrator', and move on. Do not list or search folders to find a cited source; if the sheet gives no path, mark it NOT CHECKABLE (run log KL-05, 2026-11-29).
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
Your final message to the orchestrator is a **receipt only**: your output file's path, its line count, the counts of rows in each section of §3, the inbound handed rows answered, the handed-forward rows, and the questions, reserved findings and requests, and
`MANIFEST: read <k> of 22 entries; not reached — <entries or "none">`. Nothing else: no summary of findings. The file this unit writes,
after the merge, is `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md`.
