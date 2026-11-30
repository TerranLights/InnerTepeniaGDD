#!/usr/bin/env python3
"""File a merged unit's questions (lines starting '- **Q-n') into the decisions file, verbatim. usage: file_qs.py <merged file> <unit label>
Numbers from the next DEC after the highest in the file; inserts above '## Answered'."""
import re,sys
D='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md'
f,label=sys.argv[1],sys.argv[2]; L=open(f).read().split('\n')
qs=[(i,l) for i,l in enumerate(L) if re.match(r'- \*\*Q-\d+\b',l)]
nums=[int(re.match(r'- \*\*Q-(\d+)',l).group(1)) for _,l in qs]; assert nums==list(range(1,len(qs)+1)),nums
s=open(D).read(); top=max(int(x) for x in re.findall(r'DEC-(\d+)',s)); start=top+1
rel=f.split('/Cities/')[-1]
out=[f"**DEC-{start+k} · Kunlun {label}, Q-{k+1}** (`{rel}` L{i+1}, verbatim): "+l[2:]+"\n" for k,(i,l) in enumerate(qs)]
a="\n## Answered"; assert s.count(a)==1; open(D,'w').write(s.replace(a,"\n"+"\n".join(out)+a))
print(f'filed DEC-{start}..DEC-{start+len(qs)-1} ({len(qs)} questions)')
