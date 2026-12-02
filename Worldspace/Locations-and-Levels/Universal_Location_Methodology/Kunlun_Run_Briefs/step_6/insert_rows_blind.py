#!/usr/bin/env python3
"""Insert Kunlun's ten rows into the cities' differentiation table, BLIND (runbook Step 6; startup §2 item 5; written 2026-12-02).
usage: insert_rows_blind.py <file holding the ten ready-to-insert lines, in section order> [--dry]
Never prints another row's cells: it prints only section headings, header first cells, column counts and line numbers. For each of the
ten sections (the '# N.' headings), it finds that section's table, asserts the header's first cell is 'City' and its column count equals
the new line's, asserts no row's first cell is already Kunlun, and inserts the new line after the table's last row. A backup is written
first; afterward the script diffs against the backup and asserts that only the ten inserted lines differ."""
import re, shutil, subprocess, sys
T = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Cross_City_Culture_Differentiation_Table.md'
SP = '/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/'
new = [l.rstrip('\n') for l in open(sys.argv[1]) if l.startswith('| Kunlun |')]
assert len(new) == 10, f'expected 10 Kunlun lines, found {len(new)}'
cols = lambda l: len(l.strip().strip('|').split('|'))
L = open(T).read().split('\n')
heads = [i for i, l in enumerate(L) if re.match(r'# (\d+)\. ', l)]
assert len(heads) == 10, f'expected 10 numbered sections, found {len(heads)}'
plan = []
for k, h in enumerate(heads):
    end = heads[k + 1] if k + 1 < len(heads) else len(L)
    rows = [i for i in range(h, end) if L[i].startswith('|')]
    hdr = rows[0]; c0 = L[hdr].split('|')[1].strip()
    assert c0 == 'City', f'section {k + 1}: header first cell is not City'
    assert cols(L[hdr]) == cols(new[k]), f'section {k + 1}: header has {cols(L[hdr])} columns, new line has {cols(new[k])}'
    assert not any(L[i].split('|')[1].strip().strip('*') == 'Kunlun' for i in rows), f'section {k + 1}: a Kunlun row already exists'
    plan.append((rows[-1], new[k]))
    print(f'section {k + 1}: heading line {h + 1}; header {hdr + 1} (City, {cols(L[hdr])} columns); last table line {rows[-1] + 1}; insert after it')
if '--dry' in sys.argv: sys.exit(0)
bk = SP + 'Cross_City_Culture_Differentiation_Table_backup_before_Kunlun.md'
shutil.copy(T, bk)
for after, line in sorted(plan, reverse=True):
    L.insert(after + 1, line)
open(T, 'w').write('\n'.join(L))
d = subprocess.run(['diff', bk, T], capture_output=True, text=True).stdout.split('\n')
added = [x for x in d if x.startswith('> ')]; removed = [x for x in d if x.startswith('< ')]
assert len(added) == 10 and not removed and all(x[2:].startswith('| Kunlun |') for x in added), 'diff is not exactly the ten Kunlun lines'
print(f'inserted 10 lines; diff against the backup: {len(added)} added, {len(removed)} removed; backup {bk}')
