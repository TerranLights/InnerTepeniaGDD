#!/usr/bin/env python3
"""Write a T8 round record for one Kunlun unit. usage: make_round_record.py <spec.json>
spec: title, out (file name in pass folder), output_file, lines, brief, brief_sha, list, n_entries, readers {A:id,B:id,C:id}, merge_id,
evidence_dir, round1_table (markdown), notes_round1, round2_file, round2_note, round3_table, round3_note, checks_runs [[label, file, note]],
qaudit_file, triage_note, questions, tokens_text"""
import json,sys,subprocess
U='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology'
P='/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
s=json.load(open(sys.argv[1])); E=P+s['evidence_dir']+'/'
def v(t): return subprocess.run(['git','-C',U,'log','-1','--format=%cs %h','--',t],capture_output=True,text=True).stdout.strip()
r=s['readers']; o=[]
o.append(f"# Kunlun — {s['title']} T8 round record (2026-11-29)\n")
o.append(f"**Unit:** {s['title']} → `{s['output_file']}` (merged, {s['lines']} lines; PROPOSED; not declared complete).")
o.append(f"**Run mode:** WARM; no graph tool (`DR-145` item 2). **Brief:** `Universal_Location_Methodology/{s['brief']}` (sha256[:16] {s['brief_sha']}, frozen at dispatch). **List:** `{s['list']}` ({s['n_entries']} entries).")
o.append(f"**Readers (opus, private staging folders):** A `{r['A']}` · B `{r['B']}` · C `{r['C']}`. **Merge writer:** `{s['merge_id']}`.")
o.append(f"Reader outputs and every raw check are kept in `{s['evidence_dir']}/`; Round 3 replies in the pass folder's `.t8_{s['tag']}_round3_reader{{A,B,C}}.md`.\n")
o.append("## Round 1\n"+s['round1_table']+"\n"); 
if s.get('notes_round1'): o.append(s['notes_round1']+"\n")
o.append(f"## Round 2 — `Tools/triple_read_verify.py` (last commit {v('Tools/triple_read_verify.py')}), raw output whole\n```\n"+open(E+s['round2_file']).read().rstrip()+"\n```\n"+s['round2_note']+"\n")
o.append("## Round 3 — six cross-verdicts (replies saved verbatim)\n"+s['round3_table']+"\n\n"+s['round3_note']+"\n")
o.append("## Close checks")
for lab,fn,note in s['checks_runs']:
    o.append(f"**{lab}** (`Kunlun_Run_Briefs/tools/checks.py`), raw output whole:\n```\n"+open(E+fn).read().rstrip()+"\n```\n"+note+"\n")
qa=open(E+s['qaudit_file']).read().split('\n'); body=[l for l in qa if not l.lstrip().startswith('[')]; om=len(qa)-len(body)
o.append(f"**Quotation audit** (`Tools/quotation_audit.py`, last commit {v('Tools/quotation_audit.py')}; `--files {s['output_file']} --own-pass`; run before this record existed): raw output, excerpted ({om} fragment lines omitted here; the whole output is `{s['evidence_dir']}/{s['qaudit_file']}`):\n```\n"+'\n'.join(body).rstrip()+"\n```\n"+s['triage_note']+"\n")
o.append("## Questions filed\n"+s['questions']+"\n\n## Tokens (from the task notifications; `TOKEN_LOG_Kunlun.md`)\n"+s['tokens_text']+"\n")
open(P+s['out'],'w').write('\n'.join(o)); print(s['out'], len('\n'.join(o).split('\n')),'lines')
