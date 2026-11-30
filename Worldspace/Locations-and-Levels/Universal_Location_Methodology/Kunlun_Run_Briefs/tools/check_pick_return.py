#!/usr/bin/env python3
"""Check one pick-research return (read-only). usage: check_pick_return.py <unit> <1|2>
Prints: line count, PROGRESS lines, per-pick WebSearch counts, picks under 30 with whether the 6 lines above the count mention the
empty angles, Tepenian-name hits with the matched word and 40 chars around, STOP/RESUMED lines, and the WANTED item count."""
import re,sys
RL='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/'
u,r=sys.argv[1],sys.argv[2]; f=RL+f'{u}_Inspiration_Place_Research_R{r}.md'
L=open(f).read().split('\n'); print(f.split('/')[-1], len(L)-1, 'lines')
prog=[l for l in L[:40] if re.match(r'- \[.\] ',l)]; print('PROGRESS:', ' | '.join(l[:40] for l in prog))
print('all ticked:', all(l.startswith('- [x]') for l in prog) and any('FINAL' in l for l in prog))
cnt=[(i,int(m.group(1))) for i,l in enumerate(L) for m in [re.search(r'WebSearch calls for this pick[^:]*:\D*(\d+)',l)] if m]  # v3: also '(first pass): N'
print('per-pick searches:', [c for _,c in cnt], 'sum', sum(c for _,c in cnt))
add=[(i,int(m.group(1))) for i,l in enumerate(L) for m in [re.search(r'WebSearch calls for (?:this|the) addendum[^:]*:\D*(\d+)',l)] if m]
if add: print('addenda searches:', [(f'L{i+1}',c) for i,c in add], 'sum with addenda', sum(c for _,c in cnt)+sum(c for _,c in add))
for i,c in cnt:
    if c<30:
        w=' '.join(L[max(0,i-8):i+1]).lower(); print(f'  L{i+1} {c} searches; empty-angles note nearby:', any(k in w for k in ('angle','tried','nothing new','came back','dead end')))
names=r"\b(Casey|Davis|Mirny|Shirayuki|Sinheung|Zhongshan|Ariun Nuur|Vostok|Relung Panen|Concordia|Amundsen|Dome Fuji|Janbogo|Zukelli|Mawson|Halley|Palmer|Marambio|Esperanza|Belgrano|Santa Luce|Utstein|Temirötkel|Neumayer|Byrd|McMurdo|Cape Adare|Denison|Signy|Puerto Abrigo|Pergamino|Contrapunto|Lazar|Kunlun|Tepenia|Tepenian)\b"
for i,l in enumerate(L):
    for m in re.finditer(names,l,re.I): print(f'  NAME L{i+1}: {m.group(0)} :: …{l[max(0,m.start()-40):m.end()+20]}…')
for i,l in enumerate(L):
    if re.search(r'\bSTOP\b|RESUMED|5-hour limit|usage limit',l): print(f'  STOP/RESUME L{i+1}: {l[:120]}')
w=[i for i,l in enumerate(L) if re.match(r'#+ .*WANTED',l)] or [i for i,l in enumerate(L) if re.match(r'\*\*[^*]*WANTED[^*]*\*\*',l)]  # v3: a real heading first; a bold line only if its bold label names WANTED
if w:
    n=0
    for l in L[w[0]+1:]:
        if l.startswith('#') or l.startswith('**'): break
        if re.match(r'\s*(\d+\.|-)\s',l): n+=1
    print('WANTED heading at L%d, items %d'%(w[0]+1,n))
else: print('WANTED heading: none')
