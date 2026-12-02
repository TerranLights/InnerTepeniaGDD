#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for Kunlun's ULM Step 6 (differentiate, WRITE-ONLY). usage: build_s6.py [--dry]
Written 2026-12-02 (session 5, day 4). The readers write 06_Differentiation.md: substitutes 3 and 4 of `04` III.4 run, substitute 1
recorded as deferred, substitute 2 not run, and Kunlun's ten rows for the city differentiation table (cells hold the axis, never the
content). Readers never open the table; its ten headers come from the Step 6 datasheet and the shared sheet. The orchestrator inserts the
rows blind after the merge (backup, header and column-count asserts, diff). Each phase is admitted at the sections its table cells draw on.
Brief generator: ../tools/make_brief_v4.py with ../tools/brief_parts.json. 'writes' is the OUTPUT path."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10a'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4', 'p10b'))
import build_phase as bp
from build_p10a import content
from build_p10b import sections
ULM = bp.ULM; PASS = bp.PASS
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
OUT = '06_Differentiation.md'
PH = [(2, '04_Phase_02_Composition_and_Arrival.md', [r'1 · A', r'2 · B', r'differentiation axis']),
      (3, '04_Phase_03_Surface_and_Texture.md', [r'5 · E', r'Every finding pushed']),
      (4, '04_Phase_04_Ordinary_Life.md', [r'1 · A', r'differentiation axis']),
      (5, '04_Phase_05_Relation_and_Geometry.md', [r'1 · The core move', r'5e', r'differentiation axis']),
      (6, '04_Phase_06_Meaning.md', [r'A . The Naming', r'C . Death', r'E . Observance', r'differentiation axis']),
      (7, '04_Phase_07_Order.md', [r'7b', r'7c', r'7d', r'differentiation axis']),
      (8, '04_Phase_08_Making.md', [r'B . Function before', r'D . The axis']),
      (9, '04_Phase_09_Populations.md', [r'The lens decision', r'C . Inter-population', r'differentiation axis']),
      (10, '04_Phase_10_Catalog.md', [r'axis', r'C · ', r'catalog'])]


def entries():
    e = [(PASS + 'Datasheets/Step_6.md', None, None),
         (ULM + 'Corpus_Reference_Sheets/Differentiation_Instrument_Quick_Reference.md', None, None),
         (ULM + '00_RUNBOOK.md', '2897-2935', "the runbook's Step 6 (differentiate, WRITE-ONLY), live lines (the Pre-Trip's L2886-2921 is stale)"),
         (ULM + '04_QA_Gates_and_Differentiation.md', '454-529', "REQUIRED READING: `04` Part III (III.0 to III.4): the differentiation instrument and the no-sibling substitutes"),
         (ULM + '02_Generators_Capability_and_Symbols.md', '425-636', "`02` §4 (shapes; §4.1 the address axis; for the table's shape and deficit-address cells) and §5 (the rule of three and the generator-conflict method, substitute 4)"),
         (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content (the shape, the deficit address, the named axis, the generator table)"),
         (PASS + '03_Research.md', bp.content_span(PASS + '03_Research.md', '## 11 · Questions'), "Step 3, at its content through HANDED FORWARD (the real-world comparables for substitute 3)")]
    for k, n, pats in PH:
        e.append((PASS + n, sections(PASS + n, pats), f"Phase {k}, at the sections its table cells draw on, plus every line addressed to Phase 10"))
    e.append((PASS + '05_Reconciliation.md', None, "Step 5, whole (Stage A and the appended Stage B): the reconciled pass the rows must agree with"))
    return e


def main():
    dry = '--dry' in sys.argv
    E = entries()
    paths = [p for p, _, _ in E]; assert len(paths) == len(set(paths))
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
    list_name = '.t8_required_06_Step6.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in E) + '\n')
    task = open(os.path.join(HERE, 'task_s6.md')).read()
    assert '{{' not in task
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1) if note}
    spec = dict(unit_title='Step 6, differentiate (WRITE-ONLY)', list_name=list_name, notes=notes, task=task, date='2026-12-02',
                parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts="the rows in each section of §3, the ten table rows (one per section), and the questions, reserved findings and requests",
                writes=PASS + OUT)
    sp = os.path.join(HERE, 'spec_s6.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, 'T8_brief_06_Step6.md')], check=True)


if __name__ == '__main__':
    main()
