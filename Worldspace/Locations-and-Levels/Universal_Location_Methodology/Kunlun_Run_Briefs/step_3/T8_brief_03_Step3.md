# T8 Round 1 brief — Kunlun, ULM Step 3, Stage 3B: Step 3 proper — FROZEN at dispatch, 2026-12-01

You are one of three independent readers (A, B, C). You will not see the others' work until Round 3. This brief is final; no part of it
will be amended while you work (`00_RUNBOOK.md` L933–951). If anything in it cannot be satisfied, say so in your output; do not guess past it.

## 0 · Before anything else
1. **Create your output file first**, at the path given in your dispatch message (your own private staging folder; nobody else writes
   there), **with the Write tool**, and write to it only with Write and Edit. Create and delete no other file anywhere, temporary copies
   included; write intermediate notes inside your output file.
2. Start it with a `## 0 · Reading log`. Log each list entry as you finish reading it. If you are cut off, resume from your log.
3. The reading list is `.t8_required_03_Step3.txt` in the pass folder `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/`.
   **The list has 14 entries (computed from the list file):** entry 1 is `Step_3.md`, whole (Kunlun's citation-only datasheet for this step: READ IT FIRST, before the primary sources; it never replaces a primary read; where it differs from a live source, the live source governs and you record the difference); entry 2 is `00_RUNBOOK.md` at 1 admitted span (2569-2661) (the runbook's Step 3, whole: LAW 0-R and items 3.1 to 3.7, the governing text for this piece); entry 3 is `02_Generators_Capability_and_Symbols.md` at 1 admitted span (357-570) (the generator file's capability frame (§3), shapes (§4), the address axis (§4.1) and the Unrecognized Instrument (§4.2)); entry 4 is `02_Spine.md`, whole (Kunlun's spine, whole: the deficits Step 3 is aimed at, and its HANDED FORWARD rows 65 to 68); entry 5 is `02.2_Step2_Amendment.md`, whole (the Step 2 amendment, whole: the whole-list G7 profile (the top of the whole-list chain, DR-151) and the rows it hands to Step 3, 226 to 231); entry 6 is `README.md`, whole (the research-log convention); entry 7 is `DEVELOPER_RULINGS_LOG.md` at 1 admitted span (2095-2121) (rulings DR-147 to DR-149 (Kunlun's own)); entry 8 is `03.1_Step3_Bundle_1.md` at 2 admitted spans (41-54,269-542) (Stage 3A bundle 1 (the observing physics and the site's radio and geomagnetic position), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 9 is `03.1_Step3_Bundle_2.md` at 2 admitted spans (44-54,317-659) (Stage 3A bundle 2 (the relay's form), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 10 is `03.1_Step3_Bundle_3.md` at 2 admitted spans (54-73,320-618) (Stage 3A bundle 3 (supply), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 11 is `03.1_Step3_Bundle_4.md` at 2 admitted spans (57-74,315-588) (Stage 3A bundle 4 (site physics), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 12 is `03.1_Step3_Bundle_5.md` at 2 admitted spans (49-66,312-638) (Stage 3A bundle 5 (the Unrecognized Instrument (Step 3.6)), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 13 is `03.1_Step3_Bundle_6.md` at 2 admitted spans (37-50,269-493) (Stage 3A bundle 6 (checks and verification across the groups), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)); entry 14 is `03.1_Step3_Bundle_7.md` at 2 admitted spans (46-60,339-666) (Stage 3A bundle 7 (deep cold and the archive), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)).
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
- **No new searching in this piece.** Stage 3A's seven bundle units did this step's web research (entries 8 to 14). Use no
  WebSearch and no WebFetch: work from the bundle files' findings, with their sources and standings exactly as written there. A
  finding's standing (VERIFIED, ONE SOURCE, UNVERIFIED) is never raised here; where two bundles give one fact different standings,
  say so and keep the narrower until a source settles it.
- **The site, not the operator** (`DR-19`, `DR-24`): measurements and physical facts of the real site (the high dome, its air, ice, sky
  and radio environment) are site physics and admissible. The real station's operator, its national program, its history, governance
  and staffing are never a cause, identity, founder or tie for Kunlun; log such sources as not used, with the reason.
- **Real-world names** of stations, observatories and places in your sources are real-world facts only. A real-world place whose name is
  also a Tepenian location's name is written only as the real-world place, marked "(real-world)".
- **Not inputs, by ruling:** developer-vision notes (`DR-10`), the CST and RWBEM (`DR-14`), the spec's post-war `Status:` field and its
  `## Current Status / Destruction`, `## Connection to Concordia` and `## Legacy` sections (`00_RUNBOOK.md` §C.8a; their absence is never a
  gap), the symbol assignment (`DR-8`: not opened, not cited before Phase 10).
- **The national tower** (completed ~2688) is referred to by its role only, never by its name, anywhere in your output, your reading log
  included (`DR-143` item 4). A positional PROOF line that carries the name is copied and marked EXEMPT (standing line 5).
- **No forced fit:** an empty slot is a result ("none is sited here", never "none is possible here").
- **Census I governs the band** (`DR-4`); the Band-5 distributional analysis and sub-location decomposition are deferred by ruling. **Write the place at its height** (§4 item 10). **No demonyms** for nations or places in your text. **American English** in everything you write
  (only "judgement" kept), no exception for names or quotations except URLs and the search strings you log verbatim (a quotation from a source that uses another spelling is rewritten unquoted). **Plain language.** Never declare anything complete or ready.
- **Number your items in your own range:** reader A from 1, reader B from 101, reader C from 201 (every series alike). The merge renumbers.
- **A positional last line (LLAST) can be blank:** check the range's last line with `sed -n 'Np'` before writing it.
## 3 · The task — write Kunlun's Step 3 (Stage 3B, Step 3 proper) — the real content, not a description of it
**What this piece is.** Step 3 researches what Step 2 named (entry 2). Its research ran as seven bundle units (Stage 3A, entries 8 to 14;
`DEC-1243` (a) and its addendum, PROVISIONAL), each on rows the spine (entry 4, rows 65 to 68) and the Step 2 amendment (entry 5, rows
226 to 231) hand to Step 3. **This piece is Step 3 proper:** it reads the seven bundles beside the spine and the amendment and writes
Kunlun's Step 3 file, item by item as the runbook's Step 3 states it (entry 2). The spine and the amendment are not rewritten. **Do not
research** (no web search, no fetch); you change no file but your own output.

**What it takes up, in the runbook's order (entry 2):**
1. **3.1 Research the deficit.** For each deficit the spine names (its §4 addresses and the conflicts it carries, as the amendment amends
   them), what the bundles found: the real cultures and practices that have the missing thing, and the contrast each one writes. Cite
   the bundle and its finding row (`B3 F12`), and keep each finding's standing exactly as its bundle gives it.
2. **3.2 Substitute institutions:** the real workarounds the bundles found for a missing formal capacity, each cited.
3. **3.3 Prioritization:** say which bundles and findings weigh most for Kunlun and why, by difference, not tier; state that the whole
   pick list was researched (LAW 0-P; the amendment is the whole-list chain, `DR-151`) and that tiers set prominence, never depth.
4. **3.4 The source is not a specification:** the divergences the bundles record, where Kunlun need not follow a source; and
   **independent convergence across the bundles** (`DR-141` item 3; entry 2 L2620): practices that unconnected places share for the
   same reason, the connection checked from what the bundles record, a shared root counted once, and where bundles counted differently
   the count that claims least, with the split named.
5. **3.5 The two failure modes:** the transcription risks and the vivid details the bundles cut or that you cut, each with its reason.
6. **3.6 The Unrecognized Instrument** (entry 3 §4.2; bundle 5): what the city may already hold that it does not recognize, written as
   candidates with their bundle rows, never adopted.
7. **Cross-bundle reconciliation:** every point where two bundles disagree (a fact, a figure, a standing, a count), with each bundle's
   row and source, settled at the reading that claims least or left open with both sides given.
8. **Proposed amendments to the spine and to the Step 2 amendment:** what the research moves, narrows, adds or leaves standing in a named
   spine row or amendment row, with its bundle rows; written as proposals beside them, never as rewrites.
9. **3.7 The research log:** a short note that the search strings and sources are in the bundle files, which the research log's
   pointer entries name.
10. **HANDED FORWARD:** targets written `| **Phase N** |`, `| **Step 5** |`, `| **Step 7** |` or `| **After the run** |`, each with its
    bundle rows; carry every bundle's handed-forward row to its target, merged where two bundles hand the same thing.
11. **Questions for the developer, consolidated across the seven bundles:** merge the bundles' questions that ask the same thing; each
    names the bundle questions it merges (for example `B2 Q-4; B5 Q-1`), keeps a recommended answer, and is marked PROVISIONAL. Then the
    reserved findings and requests, consolidated the same way. Number from 1, 101 or 201 by your reader letter.

**Names.** Real-world places, stations and institutions are named freely as real-world facts; a real-world place whose name is also a
Tepenian location's name is written only as the real-world place, marked "(real-world)". Never compare Kunlun with any Tepenian city.

**Your output, after the reading log (aim for 500 to 750 lines; compact tables; no long quotation), has:** `## Canon opened` (each
entry OPENED with its span, and a `Generators used:` line, the contract's rows as the spine cites them); then one section per item 1 to
11 above, in that order.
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
Your final message to the orchestrator is a **receipt only**: your output file's path, its line count, the counts of deficit findings, substitute institutions, convergences (with the count that claims least), divergences and cuts, Unrecognized Instrument candidates, cross-bundle reconciliations, proposed spine or amendment changes, handed-forward rows, and consolidated questions, reserved findings and requests, and
`MANIFEST: read <k> of 14 entries; not reached — <entries or "none">`. Nothing else: no summary of findings. The file this unit writes,
after the merge, is `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md`.
