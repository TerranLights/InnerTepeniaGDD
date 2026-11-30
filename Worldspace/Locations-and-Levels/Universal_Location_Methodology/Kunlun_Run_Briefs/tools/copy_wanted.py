#!/usr/bin/env python3
"""Copy a pick-research file's WANTED items verbatim into the Kunlun research log. usage: copy_wanted.py <unit> <round> <time>"""
import re,sys
RL='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/'
u,r,t=sys.argv[1:4]; f=f'{u}_Inspiration_Place_Research_R{r}.md'
L=open(RL+f).read().split('\n'); w=[i for i,l in enumerate(L) if re.match(r'#+ \W*WANTED',l)] or [i for i,l in enumerate(L) if re.match(r'#+ .*WANTED',l)]  # v4: a heading that BEGINS with WANTED first or [i for i,l in enumerate(L) if re.match(r'\*\*[^*]*WANTED[^*]*\*\*',l)]  # v3: a real heading first; a bold line only if its bold label names WANTED
items=[]
if w:
    for l in L[w[0]+1:]:
        if l.startswith('#') or l.startswith('**'): break
        if l.strip(): items.append(l)
log=RL+'Kunlun_Research_Log.md'; s=open(log).read(); a="\n## Sites that refused automated fetches"
blk=f"\n**From `{u}` Round {r} ({t}; `{f}` L{w[0]+1 if w else '—'}–), copied verbatim:**\n"+('\n'.join(items) if items else '*(no WANTED section)*')+"\n"
assert s.count(a)==1; open(log,'w').write(s.replace(a,blk+a)); print(len(items),'WANTED lines copied')
