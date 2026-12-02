#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for Stage 3B of Kunlun's ULM Step 3: Step 3 proper (DEC-1243 (a) and its addendum,
PROVISIONAL). One three-reader unit, no new searching, writing 03_Research.md.
usage: build_step3B.py [--dry]     (--dry prints each entry's size in characters and writes nothing; stops if a bundle file is missing)
Each bundle file is admitted at its research content: from '## Questions researched' to the line before '## Search log', and from
'## Findings' to the line before '## Found by' (computed from its own '## ' headings). Its search log and provenance tables stay in the
bundle file, which the research log's pointer entries name. Written 2026-12-01 (session 5); brief generator tools/make_brief_v4.py with
step_3/brief_parts_step3_B.json (the Step 3 parts, with the web-research rule replaced by 'no new searching')."""
import json, os, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')
TITLES = {1: "the observing physics and the site's radio and geomagnetic position", 2: "the relay's form", 3: 'supply', 4: 'site physics',
          5: 'the Unrecognized Instrument (Step 3.6)', 6: 'checks and verification across the groups', 7: 'deep cold and the archive'}


def spans(path):
    L = open(path).read().split('\n')
    h = [(i + 1, l) for i, l in enumerate(L) if l.startswith('## ')]
    def st(t): return [i for i, l in h if l.startswith(t)][0]
    a, b = st('## Questions researched'), st('## Search log') - 1
    c, d = st('## Findings'), st('## Found by') - 1
    for x in (b, d):
        pass
    while L[b - 1].strip() in ('', '---'): b -= 1
    while L[d - 1].strip() in ('', '---'): d -= 1
    return f'{a}-{b},{c}-{d}'


ENTRIES = [
    (PASS + 'Datasheets/Step_3.md', None, None),
    (ULM + '00_RUNBOOK.md', '2569-2661', "the runbook's Step 3, whole: LAW 0-R and items 3.1 to 3.7, the governing text for this piece"),
    (ULM + '02_Generators_Capability_and_Symbols.md', '357-570', "the generator file's capability frame (§3), shapes (§4), the address axis (§4.1) and the Unrecognized Instrument (§4.2)"),
    (PASS + '02_Spine.md', None, "Kunlun's spine, whole: the deficits Step 3 is aimed at, and its HANDED FORWARD rows 65 to 68"),
    (PASS + '02.2_Step2_Amendment.md', None, "the Step 2 amendment, whole: the whole-list G7 profile (the top of the whole-list chain, DR-151) and the rows it hands to Step 3, 226 to 231"),
    (CITIES + 'Research_Logs/README.md', None, "the research-log convention"),
    (ULM + 'DEVELOPER_RULINGS_LOG.md', '2095-2121', "rulings DR-147 to DR-149 (Kunlun's own)"),
]


def main():
    dry = '--dry' in sys.argv
    entries = list(ENTRIES)
    for n in range(1, 8):
        p = PASS + f'03.1_Step3_Bundle_{n}.md'
        if not os.path.exists(p):
            if dry: print('missing', os.path.basename(p)); continue
            sys.exit(f'missing {p}')
        entries.append((p, spans(p), f"Stage 3A bundle {n} ({TITLES[n]}), at its questions, findings, chains, divergences, dead ends, open threads, documents wanted, refused sites, handed-forward rows and questions (its search log and provenance tables are not admitted)"))
    lines, notes = [], {}
    for i, (p, r, note) in enumerate(entries, 1):
        p = os.path.normpath(p); assert os.path.exists(p), p
        lines.append(p + (' :: ' + r if r else ''))
        if note: notes[str(i)] = note
    if dry:
        tot = 0
        for l in lines:
            p, _, r = l.partition(' :: ')
            if r:
                src = open(p).read().split('\n'); c = 0
                for s in r.split(','):
                    a, _, b = s.partition('-'); b = b or a
                    c += len('\n'.join(src[int(a) - 1:int(b)]))
            else:
                c = os.path.getsize(p)
            tot += c; print(f'{c:>8}  {os.path.basename(p)} {r}')
        print(f'{tot:>8}  TOTAL'); return
    list_name = '.t8_required_03_Step3.txt'
    open(PASS + list_name, 'w').write('\n'.join(lines) + '\n')
    task = open(os.path.join(HERE, 'task_step3B.md')).read()
    spec = dict(date='2026-12-01', parts=os.path.join(HERE, 'brief_parts_step3_B.json'), unit_title='Step 3, Stage 3B: Step 3 proper',
                list_name=list_name, notes=notes, task=task,
                handback_counts=('the counts of deficit findings, substitute institutions, convergences (with the count that claims least), '
                                 'divergences and cuts, Unrecognized Instrument candidates, cross-bundle reconciliations, proposed spine or '
                                 'amendment changes, handed-forward rows, and consolidated questions, reserved findings and requests'),
                writes=PASS + '03_Research.md')
    sp = os.path.join(HERE, 'spec_step3B.json'); json.dump(spec, open(sp, 'w'), indent=1)
    out = os.path.join(HERE, 'T8_brief_03_Step3.md')
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, out], check=True)


if __name__ == '__main__':
    main()
