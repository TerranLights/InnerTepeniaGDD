#!/usr/bin/env python3
"""Generic close for one Kunlun T8 unit (Steps 6 to 10; written 2026-12-02 from the Step 5 scripts, same contract).
usage: unit_finish.py --checks-only <spec.json>   (copies the evidence, runs the close checks, prints their key lines)
       unit_finish.py <spec.json>                 (the same, then appends the round record and files the questions)
spec keys: scratch (dir under t8/), list (list name), brief (absolute path), out (output name), evidence (dir name in the pass folder),
           record (record file name), record_head (header written if the record file is new), label (the unit's name), date,
           readers {A,B,C}, merge_id, round1_note, round3_note, checks_note, web_note (optional), qlabel (label for the decisions file)
The record pastes WHOLE: round2_run1.txt (and run2 if present), checks_run1.txt (and run2 if present), qaudit_run1.txt; Round 3 verdict
lines are the first two VERDICT lines of each saved reply."""
import json, os, re, subprocess, sys
U = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/'
P = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
SP = '/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/'


def close(s):
    W = SP + 't8/' + s['scratch'] + '/'; E = P + s['evidence'] + '/'
    os.makedirs(E, exist_ok=True)
    for x in 'ABC':
        subprocess.run(['cp', W + f'{x}/reader_{x}.md', E])
        subprocess.run(['cp', W + f'r3_reply_{x}.md', P + f".{s['evidence'].strip('.').replace('_readers', '')}_round3_reader{x}.md"])
    for f in ('round2_run1.txt', 'round2_run2.txt', 'merge_prompt.txt'):
        if os.path.exists(W + f): subprocess.run(['cp', W + f, E])
    if not os.path.exists(E + 'checks_run1.txt'):
        subprocess.run(['bash', 'Kunlun_Run_Briefs/tools/close_checks.sh', s['out'], s['list'], s['brief'], s['evidence'], 'run1'], cwd=U, capture_output=True)
    c = open(E + 'checks_run1.txt').read(); q = open(E + 'qaudit_run1.txt').read()
    miss = [l.strip()[6:][:60] for l in c.split('\n') if l.strip().startswith('MISS:')]
    out = [f'MISS {len(miss)}: ' + '; '.join(miss)]
    out += [l[:400] for l in c.split('\n') if 'British-form' in l or 'other-location' in l or 'tower-name' in l]
    m = re.search(r'NOT FOUND in corpus: (\d+)', q); out.append(f"qaudit not found: {m.group(1) if m else '?'}")
    L = open(P + s['out']).read().split('\n')
    out.append(f'merged lines {len(L) - (1 if L[-1] == "" else 0)}; Q rows {sum(1 for l in L if re.match(r"[|] Q-[0-9]+", l))}')
    return '\n'.join(out)


def record(s):
    W = SP + 't8/' + s['scratch'] + '/'; E = P + s['evidence'] + '/'; REC = P + s['record']
    rd = lambda f: open(f).read().rstrip()
    v = lambda t: subprocess.run(['git', '-C', U, 'log', '-1', '--format=%cs %h', '--', t], capture_output=True, text=True).stdout.strip()
    sha = subprocess.run(['sha256sum', s['brief']], capture_output=True, text=True).stdout[:16]
    ents = sum(1 for l in open(P + s['list']) if l.strip())
    rl = {x: sum(1 for _ in open(W + f'{x}/reader_{x}.md')) for x in 'ABC'}
    o = []
    if not os.path.exists(REC): o.append(s['record_head'] + '\n')
    r = s['readers']
    o.append(f"\n## {s['label']} ({s['date']})\n")
    o.append(f"**Writes:** `{s['out']}` ({sum(1 for _ in open(P + s['out']))} lines). **Brief:** `{s['brief'].replace(U, 'Universal_Location_Methodology/')}` (sha256[:16] {sha}, frozen at dispatch). "
             f"**List:** `{s['list']}` ({ents} entries). **Readers (opus):** A `{r['A']}` · B `{r['B']}` · C `{r['C']}`. **Merge writer:** `{s['merge_id']}`.\n")
    o.append(f"### Round 1\nOutput lines: A {rl['A']} · B {rl['B']} · C {rl['C']}. {s.get('round1_note', '')}\n\n**Web calls:** {s.get('web_note', 'none (no web research at this step).')}\n")
    o.append(f"### Round 2 — `Tools/triple_read_verify.py` (last commit {v('Tools/triple_read_verify.py')}), raw output whole\n```\n" + rd(E + 'round2_run1.txt') + "\n```")
    if os.path.exists(E + 'round2_run2.txt'):
        o.append("Second run, after a field repair (`DR-117` item 2), raw output whole:\n```\n" + rd(E + 'round2_run2.txt') + "\n```")
    o.append("\n### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)\n| Reader | Verdict lines |\n|---|---|")
    tag = s['evidence'].strip('.').replace('_readers', '')
    for x in 'ABC':
        t = open(P + f'.{tag}_round3_reader{x}.md').read().split('\n')
        vl = [l.strip() for l in t if l.strip().startswith('VERDICT')][:2]
        o.append(f"| {x} | " + ' · '.join(z.replace('|', '/') for z in vl) + " |")
    o.append('\n' + s.get('round3_note', '') + '\n')
    o.append("### Checks on the merged file (raw output whole)\n`checks.py` (pre-check, spelling, names):\n```\n" + rd(E + 'checks_run1.txt') + "\n```")
    if os.path.exists(E + 'checks_run2.txt'): o.append("Second run, after the fixes named below:\n```\n" + rd(E + 'checks_run2.txt') + "\n```")
    o.append(f"`Tools/quotation_audit.py --own-pass` (last commit {v('Tools/quotation_audit.py')}):\n```\n" + rd(E + 'qaudit_run1.txt') + "\n```")
    o.append('\n' + s.get('checks_note', '') + '\n')
    open(REC, 'a').write('\n'.join(o) + '\n')
    print('appended', s['label'], 'to', s['record'])
    rr = subprocess.run([sys.executable, 'file_qs_table.py', P + s['out'], s['qlabel'], SP + f"DECISIONS_backup_before_{s['scratch']}.md"],
                        cwd=U + 'Kunlun_Run_Briefs/tools', capture_output=True, text=True)
    print(rr.stdout.strip() or rr.stderr.strip()[-400:])


if __name__ == '__main__':
    if sys.argv[1] == '--checks-only':
        print(close(json.load(open(sys.argv[2]))))
    else:
        s = json.load(open(sys.argv[1])); print(close(s)); record(s)
