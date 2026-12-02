## 3 · The task — Step 7, the synthesis: one gate record for the whole pass — the real content, not a description of it
**What this piece is.** Three sub-units ran the gates over the pass by files, each through three readers and a merge (the last three
entries). **You write `07_QA_Gates.md`: one verdict per gate for the whole pass**, from the three sub-unit files, with every FAIL, FLAG and
erratum carried and credited. You change no file but your own output; the pass's files are never edited. **Do not research.** Open nothing
off your list except, to settle a disagreement between sub-units, a pass file at a range of at most 60 lines that a sub-unit file cites
(log each such read).

**Rules:** a gate's whole-pass verdict is the narrowest of the sub-unit verdicts (one FAIL anywhere is a FAIL; a FLAG anywhere with no FAIL
is a FLAG; PASS only where every sub-unit that ran it passed); a gate one sub-unit did not run is credited to the one that did. Gate 6's
against-siblings half stays terminal; Gate 10 is Step 8; Gate P is not applicable. Raw evidence is cited by sub-unit and row, not pasted
again. No score, rank or comparison with any other city.

**Your output (aim for 300 to 500 lines; compact tables):**
1. **`## Canon opened`**: ✅ each list entry OPENED.
2. **`## Gate verdicts, whole pass`**: one table, one row per gate (0 to 11, then C, F, I, P, G): gate · whole-pass verdict · Q1 · Q2 · Q3 ·
   one line of why.
3. **`## Errata`**: every FAIL from the three sub-units, deduplicated, numbered, each with its source line and the corrected statement,
   PROPOSED, credited. **These enter the Review Panel's brief as facts.**
4. **`## Flags`**: every FLAG, with the developer question it needs (a question already filed is cited, not asked again).
5. **`## What Gate 11 cleared and what it flagged`**, and **`## The standout (Gate 8)`**: the pass's single strongest thing and why.
6. **`## Disagreements between sub-units`**: each, and how it was settled.
7. **`## HANDED FORWARD`**: rows written `| **Step 8** |`, `| **Step 9** |` or `| **Terminal check** |`.
8. **Questions for the developer (Q)**, each with a recommended answer, PROVISIONAL; then **reserved findings (RF)** and **requests (REQ)**.
   Number from 1, 101 or 201 by your reader letter.
