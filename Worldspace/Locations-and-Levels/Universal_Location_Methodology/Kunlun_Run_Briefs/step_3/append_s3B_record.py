#!/usr/bin/env python3
"""Append Stage 3B's (Step 3 proper) T8 round record to 03b_T8_Rounds_Step_3.md (the Pre-Trip's round-record name; created with a header if absent).
Written 2026-12-01 (session 5) from append_s3_record.py; same contract.
usage: append_s3B_record.py <spec.json>
spec: bundle, title, readers {A,B,C}, merge_id, brief_sha, entries, reader_lines {A,B,C}, merged_lines, round1_note, round3_note, checks_note, date, web_note
Pastes WHOLE: round2_run1.txt (and round2_run2.txt if present), checks_run1.txt (and run2 if present), qaudit_run1.txt.
Round 3 verdict lines are the first two VERDICT lines of each saved reply. Nothing is summarized from the files."""
import json, os, sys, subprocess
U = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology'
P = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/'
REC = P + '03b_T8_Rounds_Step_3.md'
s = json.load(open(sys.argv[1])); E = P + '.t8_Step3_readers/'
def rd(f): return open(f).read().rstrip()
def v(t): return subprocess.run(['git', '-C', U, 'log', '-1', '--format=%cs %h', '--', t], capture_output=True, text=True).stdout.strip()
o = []
if not os.path.exists(REC):
    o.append("# Kunlun — Step 3: T8 round record of Step 3 proper (Stage 3B)\n\n"
             "Step 3 ran in two stages (`DEC-1243` (a) and its addendum, PROVISIONAL): seven bundle research units (Stage 3A; their records are in "
             "`03.1b_T8_Rounds_Step3_Bundles.md`), then Step 3 proper, one three-reader unit with no new searching, which writes `03_Research.md` "
             "(PROPOSED; not declared complete). Run mode WARM; no graph tool (`DR-145` item 2). Reader outputs, raw checks and the merge prompt are kept "
             "in `.t8_Step3_readers/`; Round 3 replies in `.t8_Step3_round3_reader{A,B,C}.md`.\n")
r = s['readers']
o.append(f"\n## Step 3 proper ({s['date']})\n")
o.append(f"**Writes:** `03_Research.md` ({s['merged_lines']} lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_3/T8_brief_03_Step3.md` "
         f"(sha256[:16] {s['brief_sha']}, frozen at dispatch). **List:** `.t8_required_03_Step3.txt` ({s['entries']} entries). **Readers (opus):** A `{r['A']}` · B `{r['B']}` · C `{r['C']}`. "
         f"**Merge writer:** `{s['merge_id']}`.\n")
L = s['reader_lines']
o.append(f"### Round 1\nOutput lines: A {L['A']} · B {L['B']} · C {L['C']}. {s.get('round1_note','')}\n\n**Web calls:** {s.get('web_note','')}\n")
o.append(f"### Round 2 — `Tools/triple_read_verify.py` (last commit {v('Tools/triple_read_verify.py')}), raw output whole\n```\n" + rd(E + 'round2_run1.txt') + "\n```")
if os.path.exists(E + 'round2_run2.txt'):
    o.append("Second run, after a field repair (`DR-117` item 2), raw output whole:\n```\n" + rd(E + 'round2_run2.txt') + "\n```")
o.append("\n### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)\n| Reader | Verdict lines |\n|---|---|")
for x in 'ABC':
    t = open(P + f'.t8_Step3_round3_reader{x}.md').read().split('\n')
    vl = [l.strip() for l in t if l.strip().startswith('VERDICT')][:2]
    o.append(f"| {x} | " + ' · '.join(z.replace('|', '/') for z in vl) + " |")
o.append('\n' + s.get('round3_note', '') + '\n')
o.append("### Checks on the merged file (raw output whole)\n`checks.py` (pre-check, spelling, names):\n```\n" + rd(E + 'checks_run1.txt') + "\n```")
if os.path.exists(E + 'checks_run2.txt'):
    o.append("Second run, after the fixes named below:\n```\n" + rd(E + 'checks_run2.txt') + "\n```")
o.append(f"`Tools/quotation_audit.py --own-pass` (last commit {v('Tools/quotation_audit.py')}):\n```\n" + rd(E + 'qaudit_run1.txt') + "\n```")
o.append('\n' + s.get('checks_note', '') + '\n')
open(REC, 'a').write('\n'.join(o) + '\n')
print('appended Step 3 proper to', os.path.basename(REC))
