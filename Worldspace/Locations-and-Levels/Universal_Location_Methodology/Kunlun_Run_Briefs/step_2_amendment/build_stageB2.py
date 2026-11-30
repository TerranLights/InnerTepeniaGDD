#!/usr/bin/env python3
"""Build the Stage B2 (the amendment proper) reading list, spec and frozen brief for Kunlun's Step 2 amendment
(DEC-1149 (a), DEC-1205 (a) and its addendum, DR-147 'Consequence for the run').
usage: build_stageB2.py            builds the list, spec and brief; stops if any of the six group profiles is missing
       build_stageB2.py --dry      prints the list and its size (characters per entry) without writing, skipping missing groups
Each group profile is admitted at every section EXCEPT its provenance sections ('Canon opened', 'Found by / confirmed by',
'Splits settled'), computed from its own '## ' headings, as in Stage B1."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_stageB1 import spans  # same provenance-excluding span rule

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = PASS + '02.2_Step2_Amendment.md'

FIXED_HEAD = [
    (ULM + '00_RUNBOOK.md', '2540-2568,2614-2624', "the runbook's Step 2 and Step 3 items 3.3 to 3.5"),
    (ULM + '02_Generators_Capability_and_Symbols.md', '106-124,208-220,240-309,357-636',
     "the generator stack, G4 (founding condition), G7, the four-quadrant capability frame, the shapes and the address axis, the rule of three and the both-are-true test"),
    (PASS + '02_Spine.md', None, "Kunlun's spine, the step this amendment amends; it is not rewritten"),
]
FIXED_TAIL = [
    (PASS + '00.0c_Quick_Reference_Back_Check_2026-11-29.md', '120-121,148,152-153,164,172-174,176,198,232-247,334-339',
     "the quick-reference back-check: the table header, its seven rows handed to this amendment (27, 38, 46, 47, 48, 50, 72), its section 3a, and REQ-6 and REQ-7"),
    (CITIES + 'Division_of_Industry/16_Per_City_Three_Tier_Run.md', '247-248,286,2256-2348',
     "the industry sheet: Half B's table header and Kunlun's row (the national accounting), and section 22, Kunlun's own DETERMINED section, which governs (DR-147 item 1)"),
    (ULM + 'Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md', '38-46',
     "the reliability sheet's rows that state the first-pass rule (Half B's split is the first pass; a city's own DETERMINED section supersedes it)"),
    (ULM + 'Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md', '1-50',
     "the robot sheet's opening and its cold lines (back-check REQ-6; rows 27 and 46 to 50)"),
    (WL + '../Robot_Biology_and_Culture/Robot_Cold_Physiology.md', None, "the cold-physiology file, whole (back-check REQ-6)"),
    (CITIES + 'Specs/Mirny subnet/Kunlun.md', '91,179,191',
     "three spec lines DR-147 names: L91 (the altitude and 'no human population has survived'), L179 (the founding-population line and its constraint sentence) and L191 (the protective ban)"),
    (ULM + 'DEVELOPER_RULINGS_LOG.md', '2095-2121', "rulings DR-147 to DR-149 (Kunlun's own: the labor figure, the early humans, the reserve on how these robots handle death)"),
]

TASK = """## 3 · The task — write Kunlun's Step 2 amendment (Stage B2) — the real content, not a description of it
**What this piece is.** Kunlun's spine (entry 3) profiled G7, the real-world inspiration generator, provisionally, from the official picks'
names and notes only. Every pick on the whole list has since been researched in two rounds (`DR-144`, `DR-146`); Stage A wrote one G7
profile per research unit, and Stage B1 synthesized those into six group profiles (entries GROUP_ENTRIES; `DEC-1205` (a) and its addendum,
PROVISIONAL). **This piece is the amendment proper** (`DEC-1149` (a)): it reads the six group profiles beside the spine, the back-check's
seven handed rows, the industry sheet's section 22 at its source, and `DR-147` to `DR-149`, and writes one amendment appended beside the spine.
**The spine is not rewritten; you change no file but your own output. Do not research** (no web search, no fetch).

**What it takes up** (`DR-147`, "Consequence for the run", entry LAST_ENTRY):
1. **The whole-list G7 profile.** For each quadrant of Kunlun's capability frame (STRENGTH, DEFICIT, STANDING COST, GRUDGING TOLERANCE),
   the whole list's contributions to Kunlun, merged where groups give the same mechanism, each citing its group rows (`G3 row 12`) and, through
   them, the unit rows. Keep each contribution's standing exactly as the group gives it (finding, candidate, conditional, provisional, does not
   apply); never promote a candidate; an UNVERIFIED line stays marked. Convergence counts across groups only where the places are unconnected
   and the reason is the same (`DR-141` item 3; entry 1 L2620): check the connection from what the group files record, count a shared root
   once, and where two groups counted differently write the count that claims least and name the split.
2. **The spine re-read.** Against the spine's list (a)–(g), rows 24–27, the shape (rows 51–52), the named axis and the deficit addresses:
   what the whole list moves, adds, narrows or leaves standing, each with its grounds; then the shape and the axis re-read whole (entry 2 §4
   and §4.1). Write each as a proposed amendment to a named spine row, never a rewrite of the spine.
3. **The seven handed rows** (entry BACKCHECK_ENTRY: back-check rows 27, 38, 46, 47, 48, 50, 72): take up each, with its source lines
   (the robot sheet and the cold file for rows 27 and 46 to 50, entries ROBOT_ENTRIES), and write its disposition.
4. **The labor figure** (`DR-147` item 1; back-check row 72 and REQ-7): read section 22 at its source (entry INDUSTRY_ENTRY) and the
   first-pass rule (entry RULE_ENTRY); quote section 22's figures beside Half B's national accounting and say which governs. Re-read CF-4, row
   13's third order, row 19's free share, reading F's "chosen" half, the plain statement under the named axis and the Phase 3 handoff against
   section 22; the axis sentence itself is not reopened by this item. Say what "mandated" counts there, and state the basis of every figure you
   use (raw national value or Kunlun's own factor); where no admitted line states it, say so.
5. **The early humans** (`DR-147` item 2, `DR-148`, `DR-149`): G4 gains admitted lines for "under what constraint" (the altitude, for the
   humans) and "without what" (supplies); CF-7 is re-read as two objects, the early humans and the robots; spec L91 and L179 (entry SPEC_ENTRY)
   are re-read as statements about the early humans rather than conflicts; the burial ground is a place in the city at its height; the
   protective ban gains a history behind it. **Invent no mechanism, rite, layout or monument**; how these robots handle death, and so the
   early humans' post-mortem apparatus and any monument, is reserved until after the DCI (`DR-149`). Dates, numbers, names and the detailed
   history wait for after the ULM (`DR-16`). A spec's founding-population line is not evidence of founders: founders come only from the
   Founding Register (`DR-19`).

**Names.** The real-world inspiration places, their people and institutions are named freely. A real-world place whose name is also a
Tepenian location's name is written only as the real-world place, marked "(real-world)". Never compare Kunlun with any Tepenian city (§2);
a city named in a source line you quote is written "(another location: not used)" unless the line states a relation of Kunlun's own.

**Your output, after the reading log (aim for 450 to 650 lines; compact tables; no long quotation), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span, with a **`Generators used:`** line (G7 and G4, citing the Step −1
   contract's rows as the spine cites them).
2. **`## Whole-list G7 profile by quadrant`**: four tables. Columns: the contribution to Kunlun; its standing; the group rows that give it;
   the spine rows it bears on and how (SUPPORTS / ADDS / CONTRADICTS / NARROWS). Then one line per quadrant listing "does not apply" entries.
3. **`## Convergence across the whole list`**: practices shared for the same reason across groups, connection checked, counted
   conservatively, with each group's internal counts carried.
4. **`## Proposed amendments to the spine`**: one row per spine row or item touched: the spine's present text (cited by line, not
   copied at length), the amendment proposed, its grounds (group rows, back-check rows, section 22, rulings), and whether the groups agree or
   conflict (both sides given). Then **the shape and the axis re-read**.
5. **`## The handed rows`**: rows 27, 38, 46, 47, 48, 50 and 72, each with its disposition and grounds.
6. **`## The labor figure`** and **`## The early humans`**: as items 4 and 5 above.
7. **`## Cautions carried`**, consolidated, each with its group rows.
8. **HANDED FORWARD**: targets written `| **Step 3** |` or `| **Phase N** |` (and `| **After the run** |` where a ruling says so), each
   with its group rows.
9. **Questions for the developer, consolidated across the six groups**: merge the groups' questions that ask the same thing; each names
   the group questions it merges (for example `G2 Q-14; G5 Q-3`), keeps a recommended answer, and is marked PROVISIONAL. Then the reserved
   findings and requests, consolidated the same way. Number from 1, 101 or 201 by your reader letter."""

HANDBACK = ("the counts of contributions per quadrant, merged contributions (given by two or more groups), convergences across the list, "
            "proposed spine amendments and conflicts, handed rows dispositioned, consolidated questions, reserved findings and requests, "
            "and handed-forward rows")


def entries(dry):
    out = []
    for path, span, note in FIXED_HEAD:
        out.append((path, span, note))
    for g in range(1, 7):
        f = PASS + f'02.2_G7_Group_{g}.md'
        if not os.path.exists(f):
            if dry:
                print(f'  (missing: group {g})')
                continue
            sys.exit(f'MISSING: {f}')
        out.append((f, spans(f), f'the Stage B1 G7 synthesis of group {g}, at every section except its provenance tables'))
    out += FIXED_TAIL
    for p, _, _ in out:
        if not os.path.exists(p):
            sys.exit(f'MISSING: {p}')
    return out


def size(path, span):
    L = open(path).read().split('\n')
    if not span:
        return sum(len(x) + 1 for x in L)
    n = 0
    for part in span.split(','):
        a, _, b = part.partition('-')
        a = int(a); b = int(b or a)
        n += sum(len(x) + 1 for x in L[a - 1:b])
    return n


def main():
    dry = '--dry' in sys.argv
    E = entries(dry)
    if dry:
        tot = 0
        for i, (p, s, _) in enumerate(E, 1):
            c = size(p, s); tot += c
            print(f'{i:2d} {c:8d}  {os.path.basename(p)} :: {s or "whole"}')
        print(f'total {tot} characters (about {tot // 4:,} tokens at 4 characters a token)')
        return
    lst = [os.path.normpath(p) + (f' :: {s}' if s else '') for p, s, _ in E]
    name = '.t8_required_02.2_Step2_Amendment.txt'
    open(PASS + name, 'w').write('\n'.join(lst) + '\n')
    n = len(lst)
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1)}
    idx = {os.path.basename(p): i for i, (p, _, _) in enumerate(E, 1)}
    groups = [str(idx[f'02.2_G7_Group_{g}.md']) for g in range(1, 7)]
    task = (TASK.replace('GROUP_ENTRIES', ', '.join(groups)).replace('LAST_ENTRY', str(n))
            .replace('BACKCHECK_ENTRY', str(idx['00.0c_Quick_Reference_Back_Check_2026-11-29.md']))
            .replace('ROBOT_ENTRIES', f"{idx['Robot_Physiology_Quick_Reference.md']} and {idx['Robot_Cold_Physiology.md']}")
            .replace('INDUSTRY_ENTRY', str(idx['16_Per_City_Three_Tier_Run.md']))
            .replace('RULE_ENTRY', str(idx['Division_of_Industry_Reliability_Quick_Reference.md']))
            .replace('SPEC_ENTRY', str(idx['Kunlun.md'])))
    spec = {'date': '2026-11-30', 'unit_title': 'Step 2 amendment, Stage B2: the amendment proper', 'list_name': name, 'notes': notes,
            'task': task, 'handback_counts': HANDBACK, 'writes': OUT}
    sp = os.path.join(HERE, 'spec_B2.json')
    json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    out = os.path.join(HERE, 'T8_brief_02.2_Step2_Amendment.md')
    r = subprocess.run(['python3', os.path.join(HERE, '..', 'tools', 'make_brief_v3.py'), sp, out], capture_output=True, text=True)
    print('B2 |', name, n, 'entries |', r.stdout.strip(), r.stderr.strip())


if __name__ == '__main__':
    main()
