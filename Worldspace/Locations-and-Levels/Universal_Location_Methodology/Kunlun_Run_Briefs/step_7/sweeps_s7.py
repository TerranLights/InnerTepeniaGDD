#!/usr/bin/env python3
"""Step 7's mechanical sweeps over Kunlun's pass files (written 2026-12-02, session 5, day 4), raw output for the gate readers. Writes
`.t8_Step7_sweeps.md` in the pass folder. A hit is not a defect; the readers judge each in context. Sweeps:
 1. station-builder scan (assertions AND denials; runbook Step 7): the real station's operator terms, every hit with its line;
 2. generator-vocabulary sweep (translation discipline): file:line:term only;
 3. American English sweep (checks.py's own pattern), every pass file;
 4. other-location name scan: line numbers per file only (names never printed);
 5. the national tower's name: count per file;
 6. Gate 11's density sub-check: the extent row (hand-checked) and the arithmetic.
Pass files: every .md in the pass folder except the Pre-Trip, the README, the round records (*b_T8_Rounds_*), hidden files and the datasheets."""
import glob, os, re, sys
U = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/'
P = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
files = sorted(f for f in glob.glob(P + '*.md') if not re.search(r'(00\.0_Pre-Trip|README|b_T8_Rounds_|00\.2_Position)', os.path.basename(f)))
src = open(U + 'Kunlun_Run_Briefs/tools/checks.py').read()
brit = eval(re.search(r'brit = (re\.compile\(.*?\))\n', src).group(1))
names = re.findall(r"'([^']+)'", re.search(r"names = \[(.*?)\]", src, re.S).group(1))
names = [n for n in names if n not in ('Kunlun', 'Mirny')]
OP = re.compile(r'\b(China|Chinese|CHINARE|PRIC|Polar Research Institute|operator|builder|built the station|station[- ]builder|the station|station\'s|real station)\b', re.I)  # run 2 (2026-12-02): 'the station' forms added after a Q1 reader showed denials worded that way were missed
GEN = ['generator', 'capability', 'standing cost', 'grudging tolerance', 'deficit address', 'signature instance',
       'operating system', 'unbooked', 'freedom margin'] + (['booked', 'the pull', 'imposed'] if '--run2' in sys.argv else [])  # 2026-12-02: the first run's list (with 'shape', 'pull', 'stake', 'booked' and G1-G8) gave 3,518 hits, mostly method and citation lines; the common words are left to the readers' reading
o = ['# Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)\n', f'Pass files swept ({len(files)}): ' + ', '.join(os.path.basename(f) for f in files) + '\n']
o.append('## 1 · Station-builder scan (assertions and denials; every hit, the line to 220 characters)\n```')
n1 = 0
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if OP.search(l): n1 += 1; o.append(f'{os.path.basename(f)}:{i}: {l.strip()[:220]}')
o.append(f'TOTAL {n1} lines\n```')
o.append('## 2 · Generator-vocabulary sweep (file:line:term; word boundaries; a hit inside a bracketed citation or a method line is not a defect)\n```')
n2 = 0
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for t in GEN:
            if re.search(r'\b' + re.escape(t) + r'\b', l, re.I): n2 += 1; o.append(f'{os.path.basename(f)}:{i}:{t}')  # run 2: case-insensitive
o.append(f'TOTAL {n2} hits\n```')
o.append("## 3 · American English sweep (checks.py's pattern)\n```")
n3 = 0
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in brit.finditer(l): n3 += 1; o.append(f'{os.path.basename(f)}:{i}:{m.group(0)}')
o.append(f'TOTAL {n3} hits\n```')
o.append('## 4 · Other-location name scan (line numbers only; names never printed; relation lines are legal)\n```')
for f in files:
    hits = [i for i, l in enumerate(open(f, encoding='utf-8'), 1) if any(re.search(r'\b' + re.escape(n) + r'\b', l) for n in names)]
    if hits: o.append(f'{os.path.basename(f)}: {len(hits)} lines: {hits}')
o.append('```')
o.append("## 5 · The national tower's name (count per file; a positional PROOF line or an EXEMPT-marked quotation is legal)\n```")
tt = 0
for f in files:
    c = sum(1 for l in open(f, encoding='utf-8') if re.search(r'Amundsen Tower', l))
    tt += c
    if c: o.append(f'{os.path.basename(f)}: {c}')
o.append(f'TOTAL {tt} lines in the pass files')
ctrl = U + '../Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md'
cc = sum(1 for l in open(ctrl, encoding='utf-8') if re.search(r'Amundsen Tower', l))
o.append(f'POSITIVE CONTROL (run 2): the same pattern over the city spec, a file known to carry the name: {cc} lines (a nonzero count proves the scan can find a hit)')
o.append('```')
X = open(U + 'Extent_and_Density_Per_City.md').read().split('\n')
row = X[626]; assert row.startswith('| **Kunlun**'), row
o.append("## 6 · Gate 11's density sub-check (hand-checked row: `Extent_and_Density_Per_City.md` L603, L627)\n```")
o.append('L603: ' + X[602]); o.append('L627: ' + row)
pop = 148497
o.append(f'{pop:,} ÷ 15 km² = {pop / 15:,.0f} per km² (the @10k column) · {pop:,} ÷ 21 km² = {pop / 21:,.0f} per km² (the @7k column)')
o.append('```')
open(P + ('.t8_Step7_sweeps_run2.md' if '--run2' in sys.argv else '.t8_Step7_sweeps.md'), 'w').write('\n'.join(o) + '\n')
print(f'wrote .t8_Step7_sweeps.md: {len(files)} files; station-builder {n1}; generator {n2}; British {n3}')
