#!/bin/bash
# usage: close_checks.sh <output file name in pass folder> <list name> <brief path> <evidence dir name> <run tag>
# Runs checks.py (pre-check, spelling, names) and quotation_audit.py --own-pass, then triages the audit fragments (connective vs quoted).
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
O="$1"; LIST="$2"; BR="$3"; E="$P/$4"; R="$5"; mkdir -p "$E"
python3 -I "$U/Kunlun_Run_Briefs/tools/checks.py" "$P/$O" "$P/$LIST" "$BR" > "$E/checks_$R.txt" 2>&1
( cd "$U" && python3 Tools/quotation_audit.py "$P" --files "$O" --own-pass ) > "$E/qaudit_$R.txt" 2>&1
python3 -I - "$P/$O" "$E/qaudit_$R.txt" "$E/qaudit_triage_$R.txt" <<'PY'
import re,sys
o,a,t=sys.argv[1:4]; base=o.split('/')[-1]
def n(s): return re.sub(r'\s+',' ',re.sub(r'[*_`]','',s.replace('–','-').replace('—','-').replace('’',"'"))).strip().lower()
L=open(o).read().split('\n'); out=[]
for l in open(a):
    m=re.match(r'\s*\['+re.escape(base)+r':(\d+)\]\s*(\[CELL\])?\s*(.*)',l)
    if not m: continue
    no,frag=int(m.group(1)),m.group(3).strip(); line=L[no-1]; pos=[i for i,c in enumerate(line) if c=='"']
    q=[n(line[pos[k]+1:pos[k+1]]) for k in range(0,len(pos)-1,2)]; h=n(frag)[:40]
    out.append(f"L{no}: {'QUOTED STRING' if any(x.startswith(h) or h in x for x in q) else 'CONNECTIVE (between quotes)'}")
open(t,'w').write('\n'.join(out)+'\n'); print('triage:',len(out),'fragments;',sum('QUOTED' in x for x in out),'quoted-string fragments')
PY
head -1 "$E/checks_$R.txt"; grep -A40 'not found' "$E/checks_$R.txt" | grep 'MISS' | cut -c1-110; tail -3 "$E/checks_$R.txt" | cut -c1-200; grep -A3 '=== QUOTATION AUDIT' "$E/qaudit_$R.txt"; grep 'INSTRUMENT VALID' "$E/qaudit_$R.txt"
