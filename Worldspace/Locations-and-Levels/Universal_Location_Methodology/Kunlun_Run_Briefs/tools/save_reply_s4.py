#!/usr/bin/env python3
"""v2 (2026-11-30): reads session 4's tasks folder (47bf393e…); otherwise identical to save_reply.py. Save an agent's latest SubagentHandback message to a file. usage: save_reply.py <agent_id> <dest> <header line>"""
import json, sys
T='/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/tasks/'
aid, dest, head = sys.argv[1], sys.argv[2], sys.argv[3]
last=None
for l in open(T+aid+'.output'):
    try: d=json.loads(l)
    except Exception: continue
    m=d.get('message'); c=m.get('content') if isinstance(m,dict) else None
    if isinstance(c,list):
        for b in c:
            if b.get('type')=='tool_use' and b.get('name')=='SubagentHandback': last=b['input'].get('message')
open(dest,'w').write(head+'\n\n'+last.rstrip()+'\n')
v=[x for x in last.split('\n') if x.strip().startswith('VERDICT')][:2]
print(dest.split('/')[-1], len(last.split('\n')), 'lines;', ' | '.join(x.strip()[:40] for x in v))
