#!/usr/bin/env python3
"""Classify checks.py MISS lines. usage: classify_misses.py <checks output> <list file> <reader dir> <round3 glob prefix> <output file>
Prints each miss with: READERS (in reader outputs or R3 replies) | LISTED-FILE (anywhere in a listed file, any span) | OUTPUT-ITSELF-ONLY | NOWHERE"""
import re,sys,glob
co,lst,rd,r3,out=sys.argv[1:6]
def n(s): return re.sub(r'\s+',' ',re.sub(r'[*_`"“”]','',s.replace('–','-').replace('—','-').replace('’',"'"))).strip().lower()
R=n(' '.join(open(f).read() for f in glob.glob(rd+'/reader_*.md')+glob.glob(r3+'*.md')))
F=n(' '.join(open(l.split(' :: ')[0].strip()).read() for l in open(lst) if l.strip()))
for l in open(co):
    if not l.startswith('  MISS:'): continue
    q=l[8:].rstrip('\n'); parts=[p for p in re.split(r'…|\.\.\.',q) if len(p.strip())>=4]; k=n(parts[0]) if parts else n(q)
    c='READERS' if k and k in R else ('LISTED-FILE' if k and k in F else 'NOWHERE')
    print(f'{c:12} | {q[:90]}')
