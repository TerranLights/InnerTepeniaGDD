#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one Stage 10A catalog unit of Kunlun's ULM Phase 10 (process B: the whole pick list's
research, read for catalog material). usage: build_p10a.py <unit 1-9> [--dry]
Written 2026-12-01 (session 5, day 3), after the developer's answers of 12:3x (no allotment pause; Phase 10 mostly processes research already
on file, with a small search allowance). Each unit reads the raw research files of one or two pick-research units (R1, R2 and any gap-fill
files), with a compact Kunlun context: the spine and Phases 3, 4, 7 and 8 at their content (receipt sections not admitted), every line of
the pass addressed to Phase 10 kept. The pick rows and their suggested tiers come from the orchestrator's reading of the candidate list
(readers never read it); rows are handed in reading order, lower tiers first (the spine's Phase 10 B).
Brief generator: ../../tools/make_brief_v4.py with brief_parts_p10a.json beside this file."""
import json, os, re, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
RL = CITIES + 'Research_Logs/'
IPR = ROOT + 'Reference/Real-World/Inspiration_Place_Research/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools')

UNITS = {1: ['Kunlun', 'Kunlun_K01'], 2: ['Kunlun_K02', 'Kunlun_K03'], 3: ['Kunlun_K04', 'Kunlun_K05'], 4: ['Kunlun_K06', 'Kunlun_K07'],
         5: ['Kunlun_K08', 'Kunlun_K09'], 6: ['Kunlun_K10', 'Kunlun_K12'], 7: ['Kunlun_K11'], 8: ['Kunlun_K13', 'Kunlun_K14'],
         9: ['Kunlun_K15', 'Kunlun_K16']}


def research_files(u):
    pre = u + '_Inspiration_Place_Research_'
    fs = sorted(f for f in os.listdir(RL) if f.startswith(pre))
    return [RL + f for f in fs]


def rows_of(u):
    if u == 'Kunlun': return [1, 2, 3, 4]  # the official picks: candidate rows 1-4 ([EXISTING]); their input file lists them by name, not number
    t = open(IPR + 'inputs/' + u + '.md').read()
    return [int(x) for x in re.findall(r'^- \*\*#(\d+)\*\*', t, re.M)] or [int(x) for x in re.findall(r'#(\d+)', t.split('\n', 3)[-1])[:6]]


def tiers():
    out = {}
    for l in open(IPR + 'candidates/Kunlun.md'):
        m = re.match(r'\| (\d+) \|', l)
        if m:
            c = [x.strip() for x in l.split('|')]
            out[int(m.group(1))] = re.sub(r'\*', '', c[5])
    return out


def content(path, extra_stop=()):
    """The file's span up to its questions or provenance tables, without its receipt sections; plus every line addressed to Phase 10."""
    L = open(path).read().split('\n')
    stops = [i for i, l in enumerate(L, 1) if re.match(r'## (\d+ · )?(Questions|Reserved findings, requests and questions|Found by)', l)]
    end = (stops[0] - 1) if stops else len(L)
    keep, on = [], False
    for j in range(1, end + 1):
        l = L[j - 1]
        if l.startswith('## '):
            on = bool(re.match(r'## (\d+ · )?(Canon opened|Where the datasheet|Sheet validation)', l))
        if not on: keep.append(j)
    for j, l in enumerate(L, 1):
        t = re.sub(r'[*_`]', '', l)
        if j not in keep and (re.search(r'\bPhase 10\b', t) or re.search(r'\bPhases\s+[0-9, and–-]*\b10\b', t)): keep.append(j)
    keep = sorted(set(keep)); spans = []; st = pv = None
    for j in keep:
        if st is None: st = pv = j
        elif j == pv + 1: pv = j
        else: spans.append((st, pv)); st = pv = j
    spans.append((st, pv))
    return ','.join(f'{a}-{b}' if a != b else str(a) for a, b in spans)


def main():
    n = int(sys.argv[1]); dry = '--dry' in sys.argv
    us = UNITS[n]; tr = tiers()
    rows = []
    for u in us: rows += rows_of(u)
    order = {'SUPPORTING': 0, 'SECONDARY': 1, 'PRIMARY': 2}
    rows_sorted = sorted(rows, key=lambda r: (order.get(tr.get(r, ''), 3), r))
    ents = [(PASS + 'Datasheets/Phase_10.md', None, None),
            (ULM + '00_RUNBOOK.md', '2662-2752', "the runbook's Step 4 (writing the phases)"),
            (ULM + '03_The_Phase_Spine.md', '82-272,1101-1188', "the phase spine's general part and Phase 10 (catalog), whose process B this unit serves"),
            (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole (its object-colonization rule binds a catalog)"),
            (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content: the generators, the shape, the named axis"),
            (PASS + '04_Phase_03_Surface_and_Texture.md', content(PASS + '04_Phase_03_Surface_and_Texture.md'), "Phase 3 (surface and texture), at its content"),
            (PASS + '04_Phase_04_Ordinary_Life.md', content(PASS + '04_Phase_04_Ordinary_Life.md'), "Phase 4 (ordinary life), at its content"),
            (PASS + '04_Phase_07_Order.md', content(PASS + '04_Phase_07_Order.md'), "Phase 7 (order), at its content"),
            (PASS + '04_Phase_08_Making.md', content(PASS + '04_Phase_08_Making.md'), "Phase 8 (making), at its content")]
    for u in us:
        for f in research_files(u):
            ents.append((f, None, f"the whole-list pick research for unit `{u}`, whole (raw research; read in full)"))
    list_name = f'.t8_required_04_Phase_10A_{n}.txt'
    lines = [p if r is None else f'{p} :: {r}' for p, r, _ in ents]
    paths = [p for p, _, _ in ents]; assert len(paths) == len(set(paths))
    tot = 0
    for p, r, _ in ents:
        L = open(p).read().split('\n')
        if r is None: c = sum(len(x) + 1 for x in L)
        else:
            c = 0
            for sp in r.split(','):
                a, _, b = sp.partition('-'); c += sum(len(x) + 1 for x in L[int(a) - 1:int(b or a)])
        tot += c
        if dry: print(f'{c:8d}  {os.path.basename(p)} {r or ""}')
    if dry:
        print(f'{tot:8d}  TOTAL ({len(ents)} entries); rows {rows_sorted}'); return
    open(PASS + list_name, 'w').write('\n'.join(lines) + '\n')
    rowtxt = ' · '.join(f'#{r} ({tr.get(r, "tier not set").lower()})' for r in rows_sorted)
    nfirst = len(ents) - sum(len(research_files(u)) for u in us) + 1
    task = open(os.path.join(HERE, 'task_p10a.md')).read()
    keys = {'UNITS': ' and '.join(f'`{u}`' for u in us), 'ROWS': rowtxt, 'NROWS': str(len(rows)), 'RES_RANGE': f'{nfirst} to {len(ents)}',
            'N': str(n)}
    for k, v in keys.items(): task = task.replace('{{' + k + '}}', v)
    assert '{{' not in task, re.findall(r'\{\{\w+\}\}', task)
    notes = {str(i): note for i, (_, _, note) in enumerate(ents, 1) if note}
    spec = dict(unit_title=f'Phase 10, Stage 10A catalog unit {n} (research units {", ".join(us)})', list_name=list_name, notes=notes,
                task=task, date='2026-12-01', parts=os.path.join(HERE, 'brief_parts_p10a.json'),
                handback_counts="the rows in each section of §3, the pick rows covered (every one of yours, by number), the catalog candidates by heading, the searches run (with their count), and the questions, reserved findings and requests",
                writes=os.path.join(HERE, f'T8_brief_04_Phase_10A_{n}.md'))
    sp = os.path.join(HERE, f'spec_p10a_{n}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, spec['writes']], check=True)


if __name__ == '__main__':
    main()
