#!/usr/bin/env python3
"""(Step 5 copy of the p10b script, 2026-12-02: units A1, A2, A3, A4, B; record 05b_T8_Rounds_Step_5.md. Earlier note: p10b copy, 2026-12-02; units '1', 'A', '2' as strings.) Close one Stage 10B unit: run close_p10b.sh (copies evidence, runs the close checks), print the checks' key lines, append the
round record (append_p10a_record.py) and file the unit's questions (file_qs_table.py). Written 2026-12-01 (session 5, day 3).
usage: finish_p10a.py <spec.json>   spec: unit, readers {A,B,C}, merge_id, round1_note, round3_note, checks_note, r2 (run label)
The orchestrator writes the notes after reading the check output this script prints first with --checks-only."""
import json, os, re, subprocess, sys
U = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/'
P = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
H = os.path.dirname(os.path.abspath(__file__))
OUTF = {'A1': '05.1_Step5_Bundle_1.md', 'A2': '05.1_Step5_Bundle_2.md', 'A3': '05.1_Step5_Bundle_3.md', 'A4': '05_Reconciliation.md', 'B': '05.2_Step5_StageB_ReadLast_Check.md'}
SP = '/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/'


def checks(n):
    subprocess.run(['bash', os.path.join(H, 'close_s5.sh'), str(n)], cwd=U, capture_output=True, text=True)
    E = P + f'.t8_Step5_{n}_readers/'
    c = open(E + 'checks_run1.txt').read(); q = open(E + 'qaudit_run1.txt').read()
    miss = [l.strip()[6:][:60] for l in c.split('\n') if l.strip().startswith('MISS:')]
    out = [f'MISS {len(miss)}: ' + '; '.join(miss)]
    out += [l[:400] for l in c.split('\n') if 'British-form' in l or 'other-location' in l or 'tower-name' in l]
    m = re.search(r'NOT FOUND in corpus: (\d+)', q); out.append(f"qaudit not found: {m.group(1) if m else '?'}")
    F = P + OUTF[str(n)]; L = open(F).read().split('\n')
    out.append(f'merged lines {len(L) - (1 if L[-1] == "" else 0)}; Q rows {sum(1 for l in L if re.match(r"[|] Q-[0-9]+", l))}')
    return '\n'.join(out)


def main():
    if sys.argv[1] == '--checks-only':
        print(checks(sys.argv[2])); return
    s = json.load(open(sys.argv[1])); n = str(s['unit'])
    F = P + OUTF[n]
    W = SP + f't8/s5{n}/'
    rl = {x: sum(1 for _ in open(W + f'{x}/reader_{x}.md')) for x in 'ABC'}
    brief = U + f'Kunlun_Run_Briefs/step_5/T8_brief_05_Step5_{n}.md'
    sha = subprocess.run(['sha256sum', brief], capture_output=True, text=True).stdout[:16]
    ents = sum(1 for l in open(P + f'.t8_required_05_Step5_{n}.txt') if l.strip())
    spec = dict(unit=n, out=os.path.basename(F), date='2026-12-02', readers=s['readers'], merge_id=s['merge_id'], brief_sha=sha,
                entries=ents, reader_lines=rl, merged_lines=sum(1 for _ in open(F)), round1_note=s['round1_note'],
                web_note='none: no web research at this unit (no search allowance).', round3_note=s['round3_note'],
                checks_note=s['checks_note'])
    sp = SP + f'rec_s5_{n}.json'; json.dump(spec, open(sp, 'w'), ensure_ascii=False)
    print(subprocess.run([sys.executable, os.path.join(H, 'append_s5_record.py'), sp], capture_output=True, text=True).stdout.strip())
    r = subprocess.run([sys.executable, 'file_qs_table.py', F, f'Step 5 unit {n}', SP + f'DECISIONS_backup_before_S5_{n}.md'],
                       cwd=U + 'Kunlun_Run_Briefs/tools', capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip()[-400:])


if __name__ == '__main__':
    main()
