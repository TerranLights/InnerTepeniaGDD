#!/usr/bin/env python3
"""v4 (2026-12-01): spec key "parts" may name another brief-parts JSON (default brief_parts.json beside this file); otherwise identical to v3. v3 (2026-11-30): the frozen date comes from spec key "date" (default 2026-11-29); otherwise identical to make_brief.py. Build a frozen T8 Round 1 brief for one Kunlun ULM unit. usage: make_brief.py <spec.json> <out.md>
spec keys: unit_title, list_name, notes (dict entry_no -> extra note), task (str, the §3 body), handback_counts (str), writes (abs path)
The entry list and every count are computed from the list file; §1, §2, §4 come from brief_parts.json (list-neutral)."""
import json,sys,os
K=os.path.dirname(os.path.abspath(__file__))
P='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
sp=json.load(open(sys.argv[1])); parts=json.load(open(sp.get('parts',K+'/brief_parts.json')))
L=[l.strip() for l in open(P+sp['list_name']) if l.strip()]
desc=[]
for i,l in enumerate(L,1):
    if ' :: ' in l:
        p,r=l.split(' :: ',1); n=len(r.split(',')); d=f"entry {i} is `{os.path.basename(p)}` at {n} admitted span{'s' if n>1 else ''} ({r})"
    else: d=f"entry {i} is `{os.path.basename(l)}`, whole"
    if str(i) in sp.get('notes',{}): d+=f" ({sp['notes'][str(i)]})"
    elif '/Datasheets/' in l: d+=" (Kunlun's citation-only datasheet for this step: READ IT FIRST, before the primary sources; it never replaces a primary read; where it differs from a live source, the live source governs and you record the difference)"
    elif '/Corpus_Reference_Sheets/' in l: d+=" (a shared quick-reference sheet, identical for every city: READ IT FIRST, before the primary sources; validate it as it stands today, see the sheet-validation section of §3)"
    desc.append(d)
N=len(L)
s0=f"""# T8 Round 1 brief — Kunlun, ULM {sp['unit_title']} — FROZEN at dispatch, {sp.get("date","2026-11-29")}

You are one of three independent readers (A, B, C). You will not see the others' work until Round 3. This brief is final; no part of it
will be amended while you work (`00_RUNBOOK.md` L933–951). If anything in it cannot be satisfied, say so in your output; do not guess past it.

## 0 · Before anything else
1. **Create your output file first**, at the path given in your dispatch message (your own private staging folder; nobody else writes
   there), **with the Write tool**, and write to it only with Write and Edit. Create and delete no other file anywhere, temporary copies
   included; write intermediate notes inside your output file.
2. Start it with a `## 0 · Reading log`. Log each list entry as you finish reading it. If you are cut off, resume from your log.
3. The reading list is `{sp['list_name']}` in the pass folder `{P}`.
   **The list has {N} entries (computed from the list file):** {'; '.join(desc)}.
   Read the list file itself with Read before you begin. You may use `wc -l` and `sed -n 'Np'` on a listed file, inside its admitted
   range, only to check a count or a positional line. **No `grep`, `awk` or other command on any file, your own output file included.**
   Where this brief and the list disagree about what is on the list, **the list governs**; say so in your output.

"""
sheets=[os.path.basename(l.split(' :: ')[0]) for l in L if '/Corpus_Reference_Sheets/' in l]
val=''
if sheets:
    val=("\n- **Sheet validation (standing rule: the shared quick-reference sheets are validated in every city's run, as they stand that day):** "
         "for each shared sheet on your list (" + ', '.join('`'+x+'`' for x in sheets) + "), check every line you USE against the live "
         "source line the sheet cites (open that source with Read at the cited lines only, and log each opening in your reading log; a cited "
         "line that names another location is read as national canon only). One row per check: the sheet and its line, the cited source and "
         "line, MATCHES / DIFFERS (what differs) / SOURCE MOVED (where it now is) / NOT CHECKABLE (why). A difference is recorded, never "
         "silently corrected; the live source governs. **Do NOT open a cited line in `DEVELOPER_RULINGS_LOG.md` that is a multi-city "
         "rulings row** (a row that carries items about more than one location): mark that check NOT CHECKABLE, reason 'multi-city "
         "rulings row: checked by the orchestrator', and move on. Do not list or search folders to find a cited source; if the sheet gives "
         "no path, mark it NOT CHECKABLE (run log KL-05, 2026-11-29).")
s3=sp['task'].rstrip()+val+"""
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

"""
s5=f"""## 5 · Hand back
Your final message to the orchestrator is a **receipt only**: your output file's path, its line count, {sp['handback_counts']}, and
`MANIFEST: read <k> of {N} entries; not reached — <entries or "none">`. Nothing else: no summary of findings. The file this unit writes,
after the merge, is `{sp['writes']}`.
"""
out=s0+parts['s1']+parts['s2']+s3+parts['s4']+s5
os.makedirs(os.path.dirname(sys.argv[2]),exist_ok=True); open(sys.argv[2],'w').write(out)
print(os.path.basename(sys.argv[2]),len(out.splitlines()),'lines;',N,'entries')
