#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one unit of Kunlun's ULM Step 7 (QA: the seventeen gates).
usage: build_s7.py <Q1|Q2|Q3|Q4> [--dry]
Written 2026-12-02 (session 5, day 4), after the Ariun Nuur run's split (its template, read and adapted: no other city's wording carried).
The gates run over the whole pass, more than one reader holds, so: Q1 (the Step -1 contract, the frame, Step 1, the spine, the Step 2
amendment, Step 3, Phases 2-3), Q2 (Phases 4-8), Q3 (Phase 4 again for Gate 3, Phases 9-10, Steps 5-6); then Q4, the synthesis, which
writes 07_QA_Gates.md from the three sub-unit files. Every unit carries the runbook's Step 7, `04` Parts I-II, the gates' full-text sheet,
the Step 7 and Phase 7 datasheets, the extent row, Kunlun's own rulings, the spine and the orchestrator's mechanical sweeps (raw output).
Pass files are admitted at their content through HANDED FORWARD, their Canon opened receipts kept (Gates 0, 1 and C read them).
Brief generator: ../tools/make_brief_v4.py with ../tools/brief_parts.json. 'writes' is the OUTPUT path."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10a'))
import build_phase as bp
from build_p10a import content
ULM = bp.ULM; PASS = bp.PASS
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
OUT = {'Q1': '07.1_Step7_Gates_Q1.md', 'Q2': '07.1_Step7_Gates_Q2.md', 'Q3': '07.1_Step7_Gates_Q3.md', 'Q4': '07_QA_Gates.md'}
SCOPE = {'Q1': 'the Step -1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3',
         'Q2': 'Phases 4 to 8', 'Q3': 'Phase 4 again (Gate 3 reads Ordinary Life last), Phases 9 and 10, Step 5 and Step 6',
         'Q4': 'the synthesis of Q1, Q2 and Q3'}
FILES = {'Q1': ['00.1_Step_MINUS-1_Input_Contract.md', '00_Frame.md', '01_Inherited.md', '02.2_Step2_Amendment.md', '03_Research.md',
                '04_Phase_02_Composition_and_Arrival.md', '04_Phase_03_Surface_and_Texture.md'],
         'Q2': ['04_Phase_04_Ordinary_Life.md', '04_Phase_05_Relation_and_Geometry.md', '04_Phase_06_Meaning.md', '04_Phase_07_Order.md', '04_Phase_08_Making.md'],
         'Q3': ['04_Phase_09_Populations.md', '04_Phase_10_Catalog.md', '05_Reconciliation.md', '06_Differentiation.md', '04_Phase_04_Ordinary_Life.md']}


def span(name):
    p = PASS + name
    if not os.path.exists(p): return None
    L = open(p).read().split('\n')
    if name in ('05_Reconciliation.md', '06_Differentiation.md'): return None
    stops = [i for i, l in enumerate(L, 1) if re.match(r'## (\d+ · )?(Questions|Reserved findings, requests and questions|Found by)', l)]
    end = (stops[0] - 1) if stops else len(L)
    while L[end - 1].strip() in ('', '---'): end -= 1
    return f'1-{end}'


def common():
    return [(PASS + 'Datasheets/Step_7.md', None, None),
            (ULM + 'Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md', '1-362,364-365', "the gates' full text, a shared quick-reference sheet (two lines naming other locations cut; validate it as it stands today)"),
            (ULM + '00_RUNBOOK.md', '2936-2977', "the runbook's Step 7 (QA), live lines (the Pre-Trip's L2922-2961 is stale)"),
            (ULM + '04_QA_Gates_and_Differentiation.md', '96-422', "`04` Parts I and II: every gate, the source the sheet abridges (the source wins)"),
            (PASS + 'Datasheets/Phase_7.md', '1-20,22-46,48-54', "the Phase 7 datasheet, two lines naming other locations cut (the Division of Industry figures several gates check against)"),
            (ULM + 'Extent_and_Density_Per_City.md', '603-604,627', "the extent table's header and Kunlun's own row (Gate 11's density sub-check)"),
            (ULM + 'DEVELOPER_RULINGS_LOG.md', '1527-1528,1602,1612,2095-2121', "hard canon: Kunlun's own rulings (`DR-85` item 5, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`)"),
            (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content (Gate G's generator table, the frame of every gate)")]


def entries(u):
    if u == 'Q4':
        e = [(PASS + 'Datasheets/Step_7.md', None, None),
             (ULM + '00_RUNBOOK.md', '2936-2977', "the runbook's Step 7 (QA), live lines"),
             (ULM + '04_QA_Gates_and_Differentiation.md', '96-422', "`04` Parts I and II: every gate")]
        e += [(PASS + OUT[q], None, f"Step 7 sub-unit {q} ({SCOPE[q]}), whole") for q in ('Q1', 'Q2', 'Q3')]
        e.append((PASS + '.t8_Step7_sweeps_run2.md', None, "the orchestrator's sweeps, run 2 (2026-12-02, after the sub-units' requests: the station-builder terms widened to 'the station' forms, the vocabulary sweep case-insensitive with more terms, a total and a positive control on the tower-name scan), raw output"))
        return e
    e = common()
    seen = {os.path.basename(p) for p, _, _ in e}
    for n in FILES[u]:
        if n in seen: continue
        e.append((PASS + n, span(n), f"this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)" if span(n) else "this sub-unit's pass file, whole"))
    e.append((PASS + '.t8_Step7_sweeps.md', None, "the orchestrator's mechanical sweeps over every pass file, raw output (a hit is not a defect; check the hits in your own files)"))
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
            assert hi <= n, f'{os.path.basename(p)}: span ends at {hi}, file has {n} lines'
    if dry:
        tot = 0
        for p, r, _ in E:
            if not os.path.exists(p): continue
            L = open(p).read().split('\n')
            c = os.path.getsize(p) if not r else sum(len('\n'.join(L[int(a) - 1:int(b or a)])) for a, _, b in (s.partition('-') for s in r.split(',')))
            tot += c; print(f'{c:8d}  {os.path.basename(p)} {r or ""}')
        print(f'{tot:8d}  TOTAL ({len(E)} entries)'); return
    list_name = f'.t8_required_07_Step7_{u}.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in E) + '\n')
    task = open(os.path.join(HERE, 'task_s7_Q4.md' if u == 'Q4' else 'task_s7.md')).read()
    gates = {'Q1': 'Gates 0 (for these files), 1, 2, 4, 5, 7 (all the pick research and Step 3), 8 (candidates), 9, 11, C, F (the frame is in your files: run it whole), I, G (the spine\'s generator table is in your files: run it whole); Gate 3 only for contradictions inside your files.',
             'Q2': 'Gates 0 (for these files), 1, 2, 3 (Phase 4 is in your files: read it last, check Phases 5 to 8 against it), 4, 5, 6 (within-location half only), 8 (candidates), 9, 11, C, F (each phase against the frame\'s four declarations as the spine and your files carry them), I, G.',
             'Q3': 'Gates 0 (for these files), 1, 2, 3 (read Phase 4 last; check Phases 9 and 10 and Steps 5 and 6 against it), 4, 5, 6 (within-location half; Step 6 records the substitutes), 8 (the pass\'s standout, with Step 5\'s strongest finding), 9, 11, C, F, I, G; Gate P: not applicable (no written children; say so).'}.get(u, '')
    for k, v in {'UNIT': u, 'SCOPE': SCOPE[u], 'GATES': gates}.items(): task = task.replace('{{' + k + '}}', v)
    assert '{{' not in task, re.findall(r'\{\{\w+\}\}', task)
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1) if note}
    spec = dict(unit_title=f'Step 7 (QA: the gates), {"the synthesis" if u == "Q4" else "sub-unit " + u}', list_name=list_name, notes=notes,
                task=task, date='2026-12-02', parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts="the verdict per gate (PASS, FAIL, FLAG, NOT RUN, N/A), the errata count, and the questions, reserved findings and requests",
                writes=PASS + OUT[u])
    sp = os.path.join(HERE, f'spec_s7_{u}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, f'T8_brief_07_Step7_{u}.md')], check=True)


if __name__ == '__main__':
    main()
