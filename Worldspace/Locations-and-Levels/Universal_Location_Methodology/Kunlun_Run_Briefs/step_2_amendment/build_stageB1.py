#!/usr/bin/env python3
"""Build a Stage B1 (group synthesis) reading list, spec and frozen brief for Kunlun's Step 2 amendment (DEC-1205 (a) and its addendum).
usage: build_stageB1.py <group number 1-6>
Each unit profile is admitted at the spans of every section EXCEPT its provenance sections ('Canon opened', 'Found by / confirmed by',
'Splits settled'); spans are computed from the file's own '## ' headings and printed. Stops if a group's unit file is missing."""
import json, os, re, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
ULM = ROOT + 'Worldspace/Locations-and-Levels/Universal_Location_Methodology/'
PASS = ROOT + 'Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
HERE = os.path.dirname(os.path.abspath(__file__))
GROUPS = {1: ['Kunlun', 'Kunlun_K01', 'Kunlun_K02'], 2: ['Kunlun_K03', 'Kunlun_K04', 'Kunlun_K05'], 3: ['Kunlun_K06', 'Kunlun_K07', 'Kunlun_K08'],
          4: ['Kunlun_K09', 'Kunlun_K10', 'Kunlun_K11'], 5: ['Kunlun_K12', 'Kunlun_K13', 'Kunlun_K14'], 6: ['Kunlun_K15', 'Kunlun_K16']}
EXCL = ('canon opened', 'found by', 'splits settled')


def spans(path):
    L = open(path).read().split('\n')
    if L and L[-1] == '':
        L = L[:-1]
    hs = [i for i, l in enumerate(L) if l.startswith('## ')]
    keep = []
    for k, i in enumerate(hs):
        j = hs[k + 1] if k + 1 < len(hs) else len(L)
        t = re.sub(r'^[0-9]+\s*·\s*', '', L[i][3:]).lower()  # v2: a numbered heading ('## 9 · Found by') is matched on its text
        if not any(t.startswith(x) for x in EXCL):
            keep.append((i + 1, j))  # 1-indexed inclusive start, end = line before next heading
    merged = []
    for a, b in keep:
        if merged and merged[-1][1] + 1 == a:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    # trim a trailing blank line from each span so positional LLAST lines are content where possible
    out = []
    for a, b in merged:
        while b > a and L[b - 1].strip() == '':
            b -= 1
        out.append(f'{a}-{b}')
    return ','.join(out)


TASK = """## 3 · The task — write one group synthesis (Stage B1) for Kunlun's Step 2 amendment — the real content, not a description of it
**What this piece is.** Kunlun's spine (entry 3) profiled G7, the real-world inspiration generator, provisionally. Every pick on the whole
list was researched in two rounds, and Stage A wrote one G7 profile per research unit (three readers each, the usual rounds). Those
profiles are too large to read together, so the amendment runs in two levels (`DEC-1205` (a) and its addendum, PROVISIONAL): **this piece is
Stage B1 for GROUP_LABEL** — it reads that group's unit profiles (entries UNIT_ENTRIES) and writes one compact group profile. Stage B2
then reads the six group profiles beside the spine and writes the amendment itself. **The spine is not rewritten; you change no file but
your own output. Do not research** (no web search, no fetch): the unit profiles and the spine are your evidence.

**What the unit profiles are.** Each was written by a merge writer from three readers' work and carries contributions per pick and
quadrant, convergence inside the unit, what the unit could move in the spine, cautions, handed-forward rows, reserved findings, requests
and questions. Their provenance tables (Canon opened, Found by / confirmed by, Splits settled) are not on your list; their admitted spans
are everything else. Each row cites research lines (R1, R2 of that unit) and spine rows; keep those citations when you carry a row, in the
form `<unit> row N` (for example `K05 row 12`), with the research line where the row gives one.

**How to synthesize.** Follow the generator file's G7, capability-frame and rule-of-three sections (entry 2) and the runbook's Step 2 and
Step 3 items 3.3–3.5 (entry 1). For each quadrant of Kunlun's capability frame (STRENGTH, DEFICIT, STANDING COST, GRUDGING TOLERANCE),
gather the group's contributions: **where two or more units give the same mechanism for Kunlun, write it once and cite every unit row
that gives it; where they differ, keep each, with its unit row.** Keep each contribution's standing exactly as its unit file gives it
(finding, candidate, conditional, provisional, does not apply); never promote a candidate. A contribution that rests on an UNVERIFIED
research line stays marked so. Independent convergence counts only where the places are unconnected and the reason is the same
(`DR-141` item 3; entry 1 L2620); check the connection from what the unit files record, count a shared root once, and say which you did.
**The early humans** (`DR-147` item 2, `DR-148`, `DR-149`, entry LAST_ENTRY): carry pointers only; invent no mechanism, rite, layout or
monument. **Names:** the real-world inspiration places are named freely; a real-world place whose name is also a Tepenian location's name
is written only as the real-world place, marked "(real-world)"; never compare Kunlun with any Tepenian city (§2).

**Your output, after the reading log (aim for 300 to 450 lines; compact tables; no long quotation), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span, with a **`Generators used:`** line (G7, citing the Step −1 contract's
   G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it).
2. **`## Group G7 profile by quadrant`**: four tables (STRENGTH, DEFICIT, STANDING COST, GRUDGING TOLERANCE). Columns: the contribution to
   Kunlun (as the unit files write it, merged where the same); its standing; the unit rows that give it; the spine rows it bears on and
   how (SUPPORTS / ADDS / CONTRADICTS / NARROWS). Then one line per quadrant listing the "does not apply" entries by unit row.
3. **`## Convergence across the group`**: practices that units of this group share for the same reason, with the connection checked
   (independent, or a shared root counted once), and the unit-internal convergences carried with their counts.
4. **`## What the group would move in the spine`**: against the spine's list (a)–(g), rows 24–27, the shape (rows 51–52), the named axis
   and the deficit addresses: the group's proposals, where its units agree, and where they conflict (both sides, with unit rows). A
   proposal for Stage B2, never a rewrite.
5. **`## Cautions carried`**: transcriptions, vivid details that do not follow, sensitive histories, UNVERIFIED lines a contribution leans
   on, figures whose basis is unstated, and WANTED documents, consolidated, each with its unit rows.
6. **HANDED FORWARD**: consolidated rows with targets written `| **Step 2 amendment** |`, `| **Step 3** |` or `| **Phase N** |`, each with
   its unit rows.
7. **Questions, consolidated**: merge the units' developer questions that ask the same thing; each consolidated question names the unit
   questions it merges (for example `K03 Q-4; K05 Q-2`), keeps a recommended answer, and is marked PROVISIONAL. Number them from 1, 101 or
   201 by your reader letter. Then the reserved findings and requests, consolidated the same way."""

HANDBACK = ("the counts of contributions per quadrant, merged contributions (given by two or more units), convergences across the group, "
            "spine proposals and conflicts, consolidated questions, reserved findings and requests, and handed-forward rows")


def build(g):
    units = GROUPS[g]
    files = [PASS + f'02.1_G7_Unit_{u}.md' for u in units]
    for f in files:
        if not os.path.exists(f):
            sys.exit(f'MISSING: {f}')
    lst = [ULM + '00_RUNBOOK.md :: 2540-2568,2614-2624',
           ULM + '02_Generators_Capability_and_Symbols.md :: 106-124,240-309,357-424,571-636',
           PASS + '02_Spine.md'] + [f + ' :: ' + spans(f) for f in files] + [ULM + 'DEVELOPER_RULINGS_LOG.md :: 2095-2121']
    name = f'.t8_required_02.2_G7_Group{g}.txt'
    open(PASS + name, 'w').write('\n'.join(lst) + '\n')
    n = len(lst)
    notes = {'1': "the runbook's Step 2 and Step 3 items 3.3 to 3.5", '2': "the generator stack, G7, the four-quadrant capability frame, the rule of three and the both-are-true test",
             '3': "Kunlun's spine, the step this amendment amends; it is not rewritten", str(n): "rulings DR-147 to DR-149 (Kunlun's own: the labor figure, the early humans, the reserve on how these robots handle death)"}
    for k, u in enumerate(units, 4):
        notes[str(k)] = f"the Stage A G7 profile of unit {u}, at every section except its provenance tables"
    label = 'group ' + str(g) + ' (' + ', '.join('`' + u + '`' for u in units) + ')'
    ue = ', '.join(str(k) for k in range(4, 4 + len(units)))
    spec = {'date': '2026-11-30', 'unit_title': f'Step 2 amendment, Stage B1: the G7 synthesis of group {g}',
            'list_name': name, 'notes': notes,
            'task': TASK.replace('GROUP_LABEL', label).replace('UNIT_ENTRIES', ue).replace('LAST_ENTRY', str(n)),
            'handback_counts': HANDBACK, 'writes': PASS + f'02.2_G7_Group_{g}.md'}
    sp = os.path.join(HERE, f'spec_group{g}.json')
    json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    out = os.path.join(HERE, f'T8_brief_02.2_G7_Group{g}.md')
    r = subprocess.run(['python3', os.path.join(HERE, '..', 'tools', 'make_brief_v3.py'), sp, out], capture_output=True, text=True)
    print('group', g, '|', name, n, 'entries |', r.stdout.strip(), r.stderr.strip())
    for l in lst:
        print('  ', l.split('/')[-1])


if __name__ == '__main__':
    for a in sys.argv[1:]:
        build(int(a))
