#!/usr/bin/env python3
"""Sum one ULM run's logged agent tokens by Step and Phase (written 2026-12-02, at the developer's direction: keep track of how many
tokens each Step and each Phase uses, so the long-term pacing of the processes can be planned; see DR-152).

usage: ulm_token_by_step.py <TOKEN_LOG_<City>.md> [--markdown]

Reads ONLY the "## Per notification" table of a run's token log (time | label | role | agent id | cumulative | delta | tool uses | minutes)
and sums the DELTA column, so a resumed agent (Round 3, a repair) is counted once per notification and never twice. Labels are mapped to
the runbook's units below; a label no rule matches is printed as UNMAPPED, never silently dropped. It reads numbers and labels only: it
never prints a log's prose, so it can be run on any city's log without carrying that city's content anywhere.
Orchestrator tokens are not in any token log (no tool reports them); the developer's meter readings capture them."""
import re, sys
from collections import OrderedDict

ORDER = ['Readiness check (before the run)', 'Step −1 (input contract)', 'Step 0 (frame)', 'Step 1 (inherited)', 'Step 2 (spine)',
         'Quick-reference back-check', 'Pick-list research (every pick, LAW 0-P)', 'Step 2 amendment (whole pick list)',
         'Step 3 (research synthesis)'] + [f'Phase {n}' for n in range(2, 11)] + \
        ['Step 5 (reconciliation)', 'Step 6 (differentiation)', 'Step 7 (QA gates)', 'Step 8 (Review Panel)', 'Step 9 (record)',
         'Step 10 (readiness check)']
RULES = [(r'^Readiness check', 'Readiness check (before the run)'), (r'^Step −1|^Step -1', 'Step −1 (input contract)'),
         (r'^Step 0\b', 'Step 0 (frame)'), (r'^Step 1\b', 'Step 1 (inherited)'),
         (r'^Step 2 amendment|^Stage A,|^Stage B', 'Step 2 amendment (whole pick list)'), (r'^Step 2\b', 'Step 2 (spine)'),
         (r'^Sheet back-check|^Quick-reference', 'Quick-reference back-check'),
         (r'pick research|^Pick research|supplied documents', 'Pick-list research (every pick, LAW 0-P)'),
         (r'^Step 3', 'Step 3 (research synthesis)'), (r'^10A |^10B|^Phase 10', 'Phase 10'), (r'^Phase ([2-9])\b', None),
         (r'^Step 5', 'Step 5 (reconciliation)'), (r'^Step 6', 'Step 6 (differentiation)'), (r'^Step 7', 'Step 7 (QA gates)'),
         (r'^Step 8', 'Step 8 (Review Panel)'), (r'^Step 9', 'Step 9 (record)'), (r'^Step 10', 'Step 10 (readiness check)')]


def unit(label):
    for pat, name in RULES:
        m = re.search(pat, label)
        if m: return name or f'Phase {m.group(1)}'
    return None


def main():
    path = sys.argv[1]; md = '--markdown' in sys.argv
    L = open(path).read().split('\n')
    start = next(i for i, l in enumerate(L) if l.startswith('## Per notification'))
    end = next((i for i in range(start + 1, len(L)) if L[i].startswith('## ')), len(L))
    agg = OrderedDict((k, [0, set(), 0, 0.0, 0]) for k in ORDER); unmapped = []
    for l in L[start:end]:
        c = [x.strip() for x in l.split('|')]
        if len(c) < 9 or not re.match(r'^[\d,]+$', c[6] or ''): continue
        u = unit(c[2])
        if u is None: unmapped.append(c[2]); continue
        a = agg[u]; a[0] += int(c[6].replace(',', '')); a[1].add(c[4]); a[4] += 1
        try: a[2] += int(c[7]); a[3] += float(c[8])
        except ValueError: pass
    tot = sum(a[0] for a in agg.values())
    if md:
        print('| Unit | Agent tokens | Share | Agents | Notifications | Tool uses | Agent minutes |\n|---|--:|--:|--:|--:|--:|--:|')
    for k, a in agg.items():
        if not a[4]:
            if md: print(f'| {k} | not yet run | | | | | |')
            continue
        row = (k, f'{a[0]:,}', f'{100 * a[0] / tot:.1f}%', len(a[1]), a[4], a[2], f'{a[3]:.0f}')
        print('| ' + ' | '.join(map(str, row)) + ' |' if md else '  '.join(map(str, row)))
    print(f'| **Total** | **{tot:,}** | 100% | | | | |' if md else f'TOTAL {tot:,}')
    if unmapped: print('UNMAPPED labels:', sorted(set(unmapped)))


if __name__ == '__main__':
    main()
