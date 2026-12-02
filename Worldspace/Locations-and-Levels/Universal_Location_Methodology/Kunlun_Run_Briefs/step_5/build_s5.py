#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one unit of Kunlun's ULM Step 5 (reconciliation and the close pass).
usage: build_s5.py <A1|A2|A3|A4|B> [--dry]
Written 2026-12-02 (session 5, day 4). The whole pass at content runs past one reader's list, so Stage A runs as three bundle units
(A1: the early files and Phase 2; A2: Phases 3-6; A3: Phases 7-10), then a synthesis (A4) that writes the head of 05_Reconciliation.md;
the orchestrator seals it (sha256 and a byte copy); Stage B (B) opens the three read-last files for the first time, as a check, and its
merge is appended by the orchestrator (startup §2 item 5). Each bundle carries the step's required reading at live spans (the Pre-Trip's
lines are stale), the spine at content, Kunlun's own rulings, and its own phases' datasheets for the proposed-correction docket.
Brief generator: ../tools/make_brief_v4.py with ../tools/brief_parts.json (the standard no-web parts). 'writes' is the OUTPUT path."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10a'))
import build_phase as bp
from build_p10a import content

ROOT = bp.ROOT; ULM = bp.ULM; PASS = bp.PASS; CITIES = bp.CITIES
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
DS = PASS + 'Datasheets/'
OUT = {'A1': '05.1_Step5_Bundle_1.md', 'A2': '05.1_Step5_Bundle_2.md', 'A3': '05.1_Step5_Bundle_3.md',
       'A4': '05_Reconciliation.md', 'B': '05.2_Step5_StageB_ReadLast_Check.md'}
TITLE = {'A1': 'Step 5, Stage A, bundle 1 (the early files and Phase 2)', 'A2': 'Step 5, Stage A, bundle 2 (Phases 3 to 6)',
         'A3': 'Step 5, Stage A, bundle 3 (Phases 7 to 10)', 'A4': 'Step 5, Stage A, the synthesis (the head of 05_Reconciliation.md)',
         'B': 'Step 5, Stage B (the read-last check)'}
BUNDLE = {'A1': ['00.1_Step_MINUS-1_Input_Contract.md', '00_Frame.md', '01_Inherited.md', '02.2_Step2_Amendment.md', '03_Research.md',
                 '04_Phase_02_Composition_and_Arrival.md'],
          'A2': ['04_Phase_03_Surface_and_Texture.md', '04_Phase_04_Ordinary_Life.md', '04_Phase_05_Relation_and_Geometry.md', '04_Phase_06_Meaning.md'],
          'A3': ['04_Phase_07_Order.md', '04_Phase_08_Making.md', '04_Phase_09_Populations.md', '04_Phase_10_Catalog.md']}
SHEETS = {'A1': ['Step_-1.md', 'Step_0.md', 'Step_1_and_2.md', 'Step_3.md', 'Phase_2.md'], 'A2': ['Phase_3.md', 'Phase_4.md', 'Phase_5.md', 'Phase_6.md'],
          'A3': ['Phase_7.md', 'Phase_8.md', 'Phase_9.md', 'Phase_10.md']}
RULES = [(ULM + '00_RUNBOOK.md', '2760-2895', "the runbook's Step 5 (reconciliation and the close pass), live lines (the Pre-Trip's L2753-2885 is stale)"),
         (ULM + '02_Generators_Capability_and_Symbols.md', '610-633', "REQUIRED READING: `02` §5.3, the both-are-true test"),
         (ULM + '05_The_Input_Contract.md', '468-649,662-741', "REQUIRED READING: `05` §6.1 (the circularity rule) and §6.3 (ratification, a separate axis)"),
         (ULM + '04_QA_Gates_and_Differentiation.md', '156-212', "REQUIRED READING: `04`, Gate 6 and the note under it (the both-are-true test governs pass-against-canon conflict too)"),
         (ULM + '03_The_Phase_Spine.md', '232-270', "the phase spine's §0.4, the close-pass docket (draft order is not close order)"),
         (ULM + 'DEVELOPER_RULINGS_LOG.md', '1527-1528,1602,1612,2095-2121', "hard canon: Kunlun's own rulings (`DR-85` item 5, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`)")]


def pass_span(name):
    """A pass file at its content, the way the phase builder trims it for Phase 10 (receipts and provenance cut); Phase 10 by content()."""
    if name == '04_Phase_10_Catalog.md': return content(PASS + name)
    for p, r, note, key in bp.pass_files_through(10):
        if os.path.basename(p) == name: return r
    raise KeyError(name)


def entries(u):
    e = [(DS + 'Step_5.md', None, None)]
    if u in BUNDLE:
        e += [(DS + s, None, f"Kunlun's datasheet for {s[:-3].replace('_', ' ')} (a derived, tier-3 sheet: the proposed-correction docket's object; it never outranks the pass)") for s in SHEETS[u]]
        e += RULES
        e.append((PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content (every bundle reconciles against it)"))
        e += [(PASS + n, pass_span(n), "this bundle's pass file, at its content (its receipt and provenance sections, and its questions filed with the developer, not admitted)") for n in BUNDLE[u]]
    elif u == 'A4':
        e += RULES
        e.append((PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content"))
        sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10b'))
        from build_p10b import sections
        for k, n in [(2, '04_Phase_02_Composition_and_Arrival.md')] + [(k, bp_name) for k, bp_name in [(3, '04_Phase_03_Surface_and_Texture.md'), (4, '04_Phase_04_Ordinary_Life.md'), (5, '04_Phase_05_Relation_and_Geometry.md'), (6, '04_Phase_06_Meaning.md'), (7, '04_Phase_07_Order.md'), (8, '04_Phase_08_Making.md')]]:
            e.append((PASS + n, sections(PASS + n, [r'differentiation axis', r'D . The axis', r'Every finding pushed' if k == 3 else r'^$']), f"Phase {k}, at its axis section (the strongest-finding check reads every phase's axis)"))
        e.append((PASS + '04_Phase_09_Populations.md', sections(PASS + '04_Phase_09_Populations.md', [r'differentiation axis', r'The lens decision', r'A . The populations present', r'B . Per-population']), "Phase 9, at its lens decision, populations, per-population culture and axis (the zodiac lens's person-shaped results amend it here)"))
        e.append((PASS + '04_Phase_10_Catalog.md', sections(PASS + '04_Phase_10_Catalog.md', [r'B2', r'B3', r'axis', r'HANDED FORWARD']), "Phase 10, at its zodiac lens, symbol determination, axis and HANDED FORWARD sections"))
        e += [(PASS + OUT[b], None, f"Stage A bundle {b[1]}, whole") for b in ('A1', 'A2', 'A3')]
    elif u == 'B':
        e = entries('A4')
        e = [x for x in e if not os.path.basename(x[0]).startswith('05.1_Step5_Bundle_')]
        e.append((PASS + OUT['A4'], None, "Stage A's result, whole (SEALED by the orchestrator before this unit: sha256 and a byte copy; it is the record you check the read-last files against; its last paragraph names the leg to check)"))
        LC = CITIES + 'Local_Cultures/Mirny_Subnet/Kunlun.md'; LR = CITIES + 'Local_Robot_Culture/Mirny_Subnet/Kunlun.md'; PE = CITIES + 'City_Enneagram_Personalities/Mirny_Subnet/Kunlun.md'
        e += [(LC, None, "READ LAST, AS A CHECK, NEVER AN INPUT: the city's own culture file, opened here for the first time"),
              (LR, None, "READ LAST, AS A CHECK, NEVER AN INPUT: the city's own robot-culture file, opened here for the first time"),
              (PE, None, "READ LAST, conclusion-tier: a prior personality read of the city, opened here for the first time")]
    return e


def main():
    u = sys.argv[1]; dry = '--dry' in sys.argv
    E = entries(u)
    paths = [p for p, _, _ in E]; assert len(paths) == len(set(paths)), 'a file is listed twice'
    for p, r, _ in E:
        if not os.path.exists(p):
            if dry: print('   (missing yet)', os.path.basename(p)); continue
            sys.exit(f'missing: {p}')
        n = sum(1 for _ in open(p))
        if r:
            hi = max(int(x.partition('-')[2] or x.partition('-')[0]) for x in r.split(','))
            assert hi <= n, f'{os.path.basename(p)}: span ends at {hi}, file has {n} lines (lesson of 2026-12-02)'
    if dry:
        tot = 0
        for p, r, _ in E:
            if not os.path.exists(p): continue
            L = open(p).read().split('\n')
            c = os.path.getsize(p) if not r else sum(len('\n'.join(L[int(a) - 1:int(b or a)])) for a, _, b in (s.partition('-') for s in r.split(',')))
            tot += c; print(f'{c:8d}  {os.path.basename(p)} {r or ""}')
        print(f'{tot:8d}  TOTAL ({len(E)} entries)'); return
    list_name = f'.t8_required_05_Step5_{u}.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in E) + '\n')
    task = open(os.path.join(HERE, 'task_s5_A.md' if u in BUNDLE else f'task_s5_{u}.md')).read()
    keys = {'BUNDLE': TITLE[u], 'FIRST_PASS': str(len(E) - len(BUNDLE.get(u, [])) + 1) if u in BUNDLE else '', 'LAST': str(len(E)),
            'NSHEETS': f"2 to {1 + len(SHEETS.get(u, []))}" if u in SHEETS else '', 'OUT': OUT[u]}
    for k, v in keys.items(): task = task.replace('{{' + k + '}}', v)
    assert '{{' not in task, re.findall(r'\{\{\w+\}\}', task)
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1) if note}
    spec = dict(unit_title=TITLE[u], list_name=list_name, notes=notes, task=task, date='2026-12-02', parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts="the rows in each section of §3, and the questions, reserved findings and requests", writes=PASS + OUT[u])
    sp = os.path.join(HERE, f'spec_s5_{u}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, f'T8_brief_05_Step5_{u}.md')], check=True)


if __name__ == '__main__':
    main()
