#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for Kunlun's ULM Phase 10, Stage 10B (2026-12-02, session 5, day 4).
usage: build_p10b.py <1|2> [--dry]
  1 = Stage 10B-1, the consolidation: the nine Stage 10A catalog files whole, with the phase's rules and Kunlun's spine at its content,
      merged into one process-B catalog (no new content; no web).
  2 = Stage 10B-2, the phase itself (built after 10B-1 is recorded): see PH2 below.
Brief generator: ../../tools/make_brief_v4.py with ../../tools/brief_parts.json (the standard no-web parts). The 'writes' key is the
OUTPUT path (lesson of 2026-12-01: the 10A specs named the brief's own path there)."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'p10a'))
from build_p10a import content  # the file's content span, receipts cut, plus every line addressed to Phase 10

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools')
OUT = {'1': '04.10B1_Catalog_Consolidation.md', 'A': '04.10BA_Process_A_Catalog.md', '2': '04_Phase_10_Catalog.md'}
SPEC = CITIES + 'Specs/Mirny subnet/Kunlun.md'
ROBOT = ROOT + 'Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md'
PHN = {3: '04_Phase_03_Surface_and_Texture.md', 4: '04_Phase_04_Ordinary_Life.md', 5: '04_Phase_05_Relation_and_Geometry.md',
       6: '04_Phase_06_Meaning.md', 7: '04_Phase_07_Order.md', 8: '04_Phase_08_Making.md', 9: '04_Phase_09_Populations.md'}
# questions already filed from the 10A files: unit -> (first DEC number, count); Q-k of unit n is DEC-(first + k - 1)
FILED = {1: (1461, 19), 2: (1480, 24), 3: (1504, 21), 4: (1525, 22), 5: (1547, 21), 6: (1568, 19), 7: (1615, 19), 8: (1587, 28), 9: (1634, 18)}


def entries_1():
    e = [(PASS + 'Datasheets/Phase_10.md', None, None),
         (ULM + '00_RUNBOOK.md', '2662-2758', "the runbook's Step 4 (writing the phases), to its end"),
         (ULM + '03_The_Phase_Spine.md', '82-272,1101-1188', "the phase spine's general part and Phase 10 (catalog), whose process B this unit consolidates"),
         (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole (its object-colonization rule binds a catalog)"),
         (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content: the generators, the shape, the named axis")]
    for n in range(1, 10):
        e.append((PASS + f'04.10A_Catalog_Unit_{n}.md', None, f"Stage 10A catalog unit {n}, whole (the merged file of three readers; its questions are filed as DEC-{FILED[n][0]} to DEC-{FILED[n][0] + FILED[n][1] - 1})"))
    return e


def entries_A():
    """Process A (spine Phase 10 item A): every implied-but-unnamed place, thing, person and setting in Phases 3 to 8, before inventing
    anything. Independent of 10B-1, so it runs beside it (DR-107: only dependent work waits)."""
    e = [(PASS + 'Datasheets/Phase_10.md', None, None),
         (ULM + '00_RUNBOOK.md', '2662-2758', "the runbook's Step 4 (writing the phases), to its end"),
         (ULM + '03_The_Phase_Spine.md', '82-272,1101-1188', "the phase spine's general part and Phase 10 (catalog), whose process A this unit runs"),
         (ROBOT, None, "the general robot file, whole (`00_RUNBOOK.md` §C.10: it binds every phase)"),
         (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole (its object-colonization rule binds a catalog)"),
         (ULM + 'Disciplines/00d_Shadow_Proportion_Discipline.md', None, "the shadow-proportion discipline, whole"),
         (SPEC, '211-224', "Kunlun's spec at its Notable Locations and Notable Figures sections (canon; the two figure names are placeholders and are never used: role-archetypes only)"),
         (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content: the generators, the shape, the named axis")]
    for k in range(3, 9):
        e.append((PASS + PHN[k], content(PASS + PHN[k]), f"Phase {k}, at its content (receipt sections not admitted), plus every line addressed to Phase 10"))
    return e


TLW = '/home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Characters/'
SYM = CITIES + 'City_Symbolic_Substrate/'
QR = ULM + 'Corpus_Reference_Sheets/'


def p10_lines(path):
    """Every line of a pass file addressed to Phase 10 (the phase builder's names_phase test, line wraps joined)."""
    sys.path.insert(0, os.path.dirname(HERE)); import build_phase as bp
    L = open(path).read().split('\n'); hits = []
    for j, l in enumerate(L, 1):
        t = re.sub(r'[*_`]', '', l)
        if bp.names_phase(t, 10): hits.append(j)
        elif j < len(L) and re.search(r'Phases?$', t.rstrip()) and re.match(r'10\b', re.sub(r'[*_`]', '', L[j]).lstrip()): hits.append(j)
    return hits


def sections(path, pats, extra=()):
    """The spans of the '## ' sections whose heading matches one of pats (heading to the line before the next '## '), plus every line
    addressed to Phase 10 and any extra lines, joined into sorted spans."""
    L = open(path).read().split('\n'); keep = set(extra) | set(p10_lines(path))
    heads = [i for i, l in enumerate(L, 1) if l.startswith('## ')] + [len(L) + 1]
    for a, b in zip(heads, heads[1:]):
        if any(re.search(p, L[a - 1]) for p in pats):
            e = b - 1
            while e > a and L[e - 1].strip() in ('', '---'): e -= 1
            keep.update(range(a, e + 1))
    ks = sorted(keep); out = []; st = pv = None
    for j in ks:
        if st is None: st = pv = j
        elif j == pv + 1: pv = j
        else: out.append((st, pv)); st = pv = j
    if st is not None: out.append((st, pv))
    return ','.join(f'{a}-{b}' if a != b else str(a) for a, b in out)


def entries_2():
    """The phase itself: process A (10B-A's file), process B (10B-1's file), B2 the zodiac lens, B3 the symbol determination (the symbol
    files LAST on the list, opened only after the reader has written its own reading of the city), C, D; the significant local events and
    notable figures. The pass at the spine's content, each phase's axis and HANDED FORWARD sections, Phase 9's populations, and every line
    of the pass addressed to Phase 10."""
    AX = [r'differentiation axis', r'D . The axis', r'HANDED FORWARD']
    e = [(PASS + 'Datasheets/Phase_10.md', None, None),
         (QR + 'Zodiac_Signs_Quick_Reference.md', None, None),
         (ULM + '00_RUNBOOK.md', '1738-1828,2662-2758', "the runbook's symbol-system register (§C.7: the rule that keeps the symbol files closed until Phase 10, and the determination's place) and its Step 4 (writing the phases), to its end"),
         (ULM + '03_The_Phase_Spine.md', '82-272,1101-1188', "the phase spine's general part and Phase 10 (catalog) with its MUST OPEN block"),
         (ROBOT, None, "the general robot file, whole (`00_RUNBOOK.md` §C.10: it binds every phase)"),
         (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole"),
         (ULM + 'Disciplines/00d_Shadow_Proportion_Discipline.md', None, "the shadow-proportion discipline, whole"),
         (TLW + 'README.md', None, "MUST OPEN (U): the characters canon, at its index"),
         (TLW + 'Dolls/Calethina/README.md', '56', "MUST OPEN (U): the characters canon, the one admitted line of this character file that names the city as a relation (the joint venture where her chamber was built); her file's other lines are not admitted (the datasheet carries the build-chain stage)"),
         (TLW + 'Dolls/Vosora Lashár Tanslock/README.md', '67', "MUST OPEN (U): the characters canon, the one line of this character file that names the city"),
         (ROOT + 'Worldspace/Characters/Enneagram_Character_Index.md', None, "MUST OPEN (P): the Enneagram character index, whole"),
         (ROOT + 'Reference/Real-World/Zodiac_Signs_Full_Attributes.md', None, "MUST OPEN: the zodiac lens's source, the twelve signs' full attributes, whole (§B2; its framing lines name another location's out-of-fiction scheme, read as method only)"),
         (ULM + 'DEVELOPER_RULINGS_LOG.md', '386-413,2095-2121', "the symbol-deferral ruling (`DR-8`, `DR-8a`) and Kunlun's own `DR-147` to `DR-149` (the early humans; the post-mortem apparatus; death reserved)"),
         (PASS + '00.1_Step_MINUS-1_Input_Contract.md', sections(PASS + '00.1_Step_MINUS-1_Input_Contract.md', [r'The generator table']), "the Step -1 contract at its generator table (for the 'Generators used' line), plus every line addressed to Phase 10"),
         (PASS + '00_Frame.md', sections(PASS + '00_Frame.md', []), "the frame, at every line addressed to Phase 10"),
         (PASS + '02_Spine.md', content(PASS + '02_Spine.md'), "Kunlun's spine, at its content: the generators, the shape, the named axis (the established character the zodiac lens and the symbol determination read)"),
         (PASS + '02.2_Step2_Amendment.md', sections(PASS + '02.2_Step2_Amendment.md', []), "the Step 2 amendment, at every line addressed to Phase 10"),
         (PASS + '03_Research.md', sections(PASS + '03_Research.md', []), "Step 3, at every line addressed to Phase 10")]
    for k in range(2, 10):
        pth = PASS + (PHN[k] if k in PHN else '04_Phase_02_Composition_and_Arrival.md')
        pats = AX + ([r'The lens decision', r'A . The populations present'] if k == 9 else []) + ([r'Every finding pushed'] if k == 3 else []) + ([r'The Naming technique'] if k == 6 else [])
        e.append((pth, sections(pth, pats), f"Phase {k}, at its axis and HANDED FORWARD sections{', its lens decision and populations' if k == 9 else ''}{', its naming section' if k == 6 else ''}{' (it has no axis section: its closing expressions section stands in)' if k == 3 else ''}, plus every line addressed to Phase 10"))
    e += [(PASS + OUT['A'], None, "Stage 10B-A, process A, whole (what Phases 3 to 8 imply)"),
          (PASS + OUT['1'], None, "Stage 10B-1, process B, whole (the pick research's catalog, merged)"),
          (SYM + 'Planetary_Symbols.md', '1-108,110-204', "B3 ONLY, step 2 (open after your own reading of the city is written): the planetary symbols' member terms, whole but for one line that names another location's assignment"),
          (SYM + 'Robot_Elementals.md', '1-257,259-299', "B3 ONLY, step 2: the robot elementals' member terms, whole but for one line that names a location"),
          (PASS + 'Datasheets/Phase_6.md', '45', "B3 ONLY, step 3 (open after your reserved alternatives are written): the one datasheet row that transcribes an earlier draft's value for the city's element"),
          (SYM + 'City_Symbol_Assignments.md', '1,5-9,11-13,17-18,61-70,73-79,106,108-109,113', "B3 ONLY, step 3: the symbol assignments at the file's header and status, its frame rule, the element column's hold rule, the subnet table's header and Kunlun's own row (the incumbent); every other city's pair is cut out")]
    return e


def main():
    u = sys.argv[1]; dry = '--dry' in sys.argv
    ents = {'1': entries_1, 'A': entries_A, '2': entries_2}.get(u, lambda: None)()
    if ents is None: sys.exit('10B-2 is built after 10B-1 is recorded')
    paths = [p for p, _, _ in ents]; assert len(paths) == len(set(paths)), 'a file is listed twice'
    missing = [p for p in paths if not os.path.exists(p)]
    if missing and not dry: sys.exit(f'missing: {missing}')
    ents = [x for x in ents if os.path.exists(x[0])] if dry else ents
    tot = 0
    for p, r, _ in ents:
        L = open(p).read().split('\n')
        c = sum(len(x) + 1 for x in L) if r is None else sum(sum(len(x) + 1 for x in L[int(a) - 1:int(b or a)]) for a, _, b in (s.partition('-') for s in r.split(',')))
        tot += c
        if dry: print(f'{c:8d}  {os.path.basename(p)} {r or ""}')
    if dry: print(f'{tot:8d}  TOTAL ({len(ents)} entries)'); return
    list_name = f'.t8_required_04_Phase_10B{u}.txt'
    open(PASS + list_name, 'w').write('\n'.join(p if r is None else f'{p} :: {r}' for p, r, _ in ents) + '\n')
    task = open(os.path.join(HERE, f'task_p10b{u}.md')).read()
    if u == '2':
        tag = {'Zodiac_Signs_Quick_Reference.md': 'E_ZQR', '00_RUNBOOK.md': 'E_RUN', '03_The_Phase_Spine.md': 'E_SPINE', 'Robot_Physiology_and_Cultural_Practices.md': 'E_ROBOT',
               '00b_General_Population_Discipline.md': 'E_00B', '00d_Shadow_Proportion_Discipline.md': 'E_00D', 'Enneagram_Character_Index.md': 'E_ENN',
               'Zodiac_Signs_Full_Attributes.md': 'E_ZFA', 'DEVELOPER_RULINGS_LOG.md': 'E_RUL', '00.1_Step_MINUS-1_Input_Contract.md': 'E_CON', '02_Spine.md': 'E_KSPINE',
               OUT['A']: 'E_A', OUT['1']: 'E_B', 'Phase_6.md': 'E_DS6', 'City_Symbol_Assignments.md': 'E_CSA', 'Planetary_Symbols.md': 'E_PS', 'Robot_Elementals.md': 'E_RE',
               '04_Phase_09_Populations.md': 'E_P9', '04_Phase_06_Meaning.md': 'E_P6'}
        k2 = {}
        for i, (p, r, _) in enumerate(ents, 1):
            t = tag.get(os.path.basename(p))
            if t and not (t == 'E_ZQR' and '/Corpus_' not in p): k2[t] = str(i)
        k2['E_CHR'] = ', '.join(str(i) for i, (p, _, _) in enumerate(ents, 1) if p.startswith(TLW))
        pi = [i for i, (p, _, _) in enumerate(ents, 1) if '/City_Development_Passes/' in p and '/Datasheets/' not in p and not os.path.basename(p).startswith('04.10B')]
        k2['PASS_RANGE'] = f'{pi[0]} to {pi[-1]}'
        rows = []
        for i, (p, r, _) in enumerate(ents, 1):
            if '/City_Development_Passes/' in p and '/Datasheets/' not in p and not os.path.basename(p).startswith('04.10B'):
                h = p10_lines(p)
                if h: rows.append(f"{os.path.basename(p)} (entry {i}) " + ', '.join(f'L{x}' for x in h))
        k2['SWEEP_ROWS'] = ' · '.join(rows)
    else:
        k2 = {}
    k2['FILED2'] = open(os.path.join(HERE, 'filed_for_10B2.txt')).read().strip() if u == '2' else ''
    keys = {**k2, 'FILED': ' · '.join(f'unit {n}: Q-1 to Q-{c} = DEC-{a} to DEC-{a + c - 1}' for n, (a, c) in FILED.items()),
            'OUT': OUT[u]}
    for _ in range(2):
        for k, v in keys.items(): task = task.replace('{{' + k + '}}', v)
    assert '{{' not in task, re.findall(r'\{\{\w+\}\}', task)
    notes = {str(i): note for i, (_, _, note) in enumerate(ents, 1) if note}
    spec = dict(unit_title={'1': 'Phase 10, Stage 10B-1 (consolidation of the nine Stage 10A catalogs)', 'A': 'Phase 10, Stage 10B-A (process A: what Phases 3 to 8 imply)', '2': 'Phase 10 (catalog), Stage 10B-2'}[u],
                list_name=list_name, notes=notes, task=task, date='2026-12-02', parts=os.path.join(TOOLS, 'brief_parts.json'),
                handback_counts=({'1': "the rows in each section of §3, the candidates by heading, the merges across units, the conflicts settled, the held items, and the new questions, reserved findings and requests",
                                  'A': "the rows in each section of §3, the items by heading and by phase, the held items, and the questions, reserved findings and requests"}.get(u, "the rows in each section of §3, and the questions, reserved findings and requests")),
                writes=PASS + OUT[u])
    sp = os.path.join(HERE, f'spec_p10b{u}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, os.path.join(HERE, f'T8_brief_04_Phase_10B{u}.md')], check=True)


if __name__ == '__main__':
    main()
