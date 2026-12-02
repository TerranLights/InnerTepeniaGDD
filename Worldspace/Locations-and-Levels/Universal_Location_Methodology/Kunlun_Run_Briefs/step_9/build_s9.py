#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for Kunlun's ULM Step 9 (record; 9.5 the recording law). usage: build_s9.py [--dry]
Written 2026-12-02 (session 5, day 4). One three-reader unit writes 09_Record.md: the QA block and the Review Panel block, the confirmation
that the city's own row is in the differentiation table (the orchestrator's insertion record is given as a fact), the tracker lines to
write (one line plus a pointer each; Gate 0 outward), methodology changes PROPOSED, the stale-anchor sweep's result, every deferral to the
close discharged, and the proposed M- entries for the shared observations log, drawn from the run's recording-law log (09.5_Log.md).
The orchestrator then writes the tracker lines and appends the M- entries (append-only). Readers never get the progress file.
Brief generator: ../tools/make_brief_v4.py with ../tools/brief_parts.json. 'writes' is the OUTPUT path."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'step_4'))
import build_phase as bp
ULM = bp.ULM; PASS = bp.PASS
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
OUT = '09_Record.md'


def entries():
    n_obs = sum(1 for _ in open(ULM + 'Test_Runs/OBSERVATIONS_and_Methodology_Findings.md'))
    return [(PASS + 'Datasheets/Step_9.md', None, None),
            (ULM + '00_RUNBOOK.md', '3006-3079', "the runbook's Step 9 and §9.5 (the recording law), live lines (the Pre-Trip's L2986-3056 is stale)"),
            (ULM + 'Test_Runs/OBSERVATIONS_and_Methodology_Findings.md', f'{n_obs - 39}-{n_obs}', "the shared observations log, its last 40 lines only (the entry form and the next M- number; METHOD findings, open during the ULM)"),
            (PASS + '09.5_Log.md', None, "the run's recording-law log, whole (KL-01 onward; the source of the proposed M- entries)"),
            (PASS + '07_QA_Gates.md', None, "Step 7, whole (the QA block)"),
            (PASS + '08_Review_Panel.md', None, "Step 8, whole (the Review Panel block)"),
            (PASS + '06_Differentiation.md', None, "Step 6, whole (the ten rows the orchestrator inserted)"),
            (PASS + 'README.md', '1-36,39-43,45', "the pass folder's README (three lines naming other locations cut): its completion claims, for Gate 0 outward"),
            (ULM + 'MASTER_Process_Tracker.md', '598-599,603', "the master tracker's process table: its header and Kunlun's own row"),
            (ULM + 'ULM_Run_Progress.md', '369-370,374', "the ULM progress table: its header and Kunlun's own row"),
            (PASS + '.t8_Step9_anchor_sweep.txt', None, "the orchestrator's stale-anchor sweep (Step 9 item 5), raw output: files changed since the run's base commit, with every citation to them at or past the first shift")]


def main():
    dry = '--dry' in sys.argv
    E = entries()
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
    list_name = '.t8_required_09_Step9.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in E) + '\n')
    task = open(os.path.join(HERE, 'task_s9.md')).read()
    assert '{{' not in task
    notes = {str(i): note for i, (_, _, note) in enumerate(E, 1) if note}
    spec = dict(unit_title='Step 9, record (with §9.5, the recording law)', list_name=list_name, notes=notes, task=task, date='2026-12-02',
                parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts="the rows in each section of §3, the proposed M- entries (count and numbers), the tracker lines proposed, and the questions, reserved findings and requests",
                writes=PASS + OUT)
    sp = os.path.join(HERE, 'spec_s9.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, 'T8_brief_09_Step9.md')], check=True)


if __name__ == '__main__':
    main()
