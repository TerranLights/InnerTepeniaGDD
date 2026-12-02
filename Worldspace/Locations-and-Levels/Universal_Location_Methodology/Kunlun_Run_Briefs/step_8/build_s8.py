#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one unit of Kunlun's ULM Step 8 (the Review Panel). usage: build_s8.py <R1|R2|R3|R4> [--dry]
Written 2026-12-02 (session 5, day 4). The panel reads the finished pass, more than one reader holds: R1 (the frame, the spine, Phases 2-4),
R2 (Phases 5-8), R3 (Phases 9-10, Steps 5 and 6); then R4, the synthesis, which writes 08_Review_Panel.md. Every unit carries the runbook's
Step 8, the Review Panel method (two lines naming other places cut), its full-text sheet, the Step 8 datasheet, the position-coverage ledger,
Step 7's errata (facts: the panel runs on the corrected statements) and the spine at content. Task text written fresh for Kunlun.
Brief generator: ../tools/make_brief_v4.py with ../tools/brief_parts.json. 'writes' is the OUTPUT path."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10a'))
import build_phase as bp
from build_p10a import content
ULM = bp.ULM; PASS = bp.PASS
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
OUT = {'R1': '08.1_Step8_Panel_R1.md', 'R2': '08.1_Step8_Panel_R2.md', 'R3': '08.1_Step8_Panel_R3.md', 'R4': '08_Review_Panel.md'}
SCOPE = {'R1': 'the frame, the spine, Phases 2 to 4', 'R2': 'Phases 5 to 8', 'R3': 'Phases 9 and 10, Step 5 and Step 6', 'R4': 'the synthesis of R1, R2 and R3'}
FILES = {'R1': ['00_Frame.md', '04_Phase_02_Composition_and_Arrival.md', '04_Phase_03_Surface_and_Texture.md', '04_Phase_04_Ordinary_Life.md'],
         'R2': ['04_Phase_05_Relation_and_Geometry.md', '04_Phase_06_Meaning.md', '04_Phase_07_Order.md', '04_Phase_08_Making.md'],
         'R3': ['04_Phase_09_Populations.md', '04_Phase_10_Catalog.md', '05_Reconciliation.md', '06_Differentiation.md']}
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10b'))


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
    def sections(path, pats):
        """The '## ' sections whose heading matches (heading to the line before the next '## ', trailing blanks cut). Written
        2026-12-02: build_p10b's picker also admits every line addressed to Phase 10, which here added 12 stray lines."""
        L = open(path).read().split('\n'); heads = [i for i, l in enumerate(L, 1) if l.startswith('## ')] + [len(L) + 1]; out = []
        for a, b in zip(heads, heads[1:]):
            if any(re.search(p, L[a - 1]) for p in pats):
                e = b - 1
                while e > a and L[e - 1].strip() in ('', '---'): e -= 1
                out.append(f'{a}-{e}')
        return ','.join(out)
    q = PASS + '07_QA_Gates.md'
    return [(PASS + 'Datasheets/Step_8.md', None, None),
            (ULM + 'Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md', None, None),
            (ULM + '00_RUNBOOK.md', '2978-3005', "the runbook's Step 8 (the Review Panel), live lines (the Pre-Trip's L2962-2985 is stale)"),
            (ULM + 'Disciplines/00f_Review_Panel.md', '1-2,4-85,87-834', "the Review Panel method, whole but for two lines naming other places (pin re-verified first, per its own demand)"),
            (PASS + '00.2_Position_Coverage_Ledger.md', None, "the position-coverage ledger (bookkeeping: which phase rows cover which panel position)"),
            (q, sections(q, [r'Errata']) if os.path.exists(q) else None, "Step 7's errata: FACTS for this step; the panel runs on the corrected statements"),
            (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content (what the whole place is claimed to be)")]


def entries(u):
    if u == 'R4':
        e = [(PASS + 'Datasheets/Step_8.md', None, None),
             (ULM + '00_RUNBOOK.md', '2978-3005', "the runbook's Step 8, live lines"),
             (ULM + 'Disciplines/00f_Review_Panel.md', '1-2,4-85,87-834', "the Review Panel method (two lines naming other places cut)"),
             (PASS + '06_Differentiation.md', None, "Step 6, whole")]
        e += [(PASS + OUT[q], None, f"Step 8 sub-unit {q} ({SCOPE[q]}), whole") for q in ('R1', 'R2', 'R3')]
        e.append((PASS + '.t8_Step8_orchestrator_facts.md', None, "the orchestrator's verified facts for Step 8 (00f's pin; the unmet ground at source; the Pre-Trip's section K; Phase 6 row 136's place; and fact 5, the workforce figures' mixed basis, which corrects Step 7's basis wording and the sub-units' copies of it)"))
        return e
    e = common()
    seen = {os.path.basename(p) for p, _, _ in e}
    for n in FILES[u]:
        if n in seen: continue
        e.append((PASS + n, span(n), f"this sub-unit's pass file, at its content through HANDED FORWARD (Canon opened kept; questions, filed with the developer, and provenance tables not admitted)" if span(n) else "this sub-unit's pass file, whole"))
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
    list_name = f'.t8_required_08_Step8_{u}.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in E) + '\n')
    task = open(os.path.join(HERE, 'task_s8_R4.md' if u == 'R4' else 'task_s8.md')).read()
    gates = ''
    for k, v in {'UNIT': u, 'SCOPE': SCOPE[u], 'GATES': gates}.items(): task = task.replace('{{' + k + '}}', v)
    assert '{{' not in task, re.findall(r'\{\{\w+\}\}', task)
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1) if note}
    spec = dict(unit_title=f'Step 8 (the Review Panel), {"the synthesis" if u == "R4" else "sub-unit " + u}', list_name=list_name, notes=notes,
                task=task, date='2026-12-02', parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts="the positions run and the counts by disposition (accepted, noted, rejected, refereed, unmet, declined), the late Lover-faculty verdict, and the questions, reserved findings and requests",
                writes=PASS + OUT[u])
    sp = os.path.join(HERE, f'spec_s8_{u}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, f'T8_brief_08_Step8_{u}.md')], check=True)


if __name__ == '__main__':
    main()
