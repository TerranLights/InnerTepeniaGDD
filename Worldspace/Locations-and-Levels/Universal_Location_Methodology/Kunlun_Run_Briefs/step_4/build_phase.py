#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one Step 4 phase of Kunlun's ULM run (T8 unit; no web research).
usage: build_phase.py <phase number> [--dry]
The list starts from the project's draft generator (Tools/make_t8_required_list.py, phase:N, standard entries), with the datasheet and the
matching shared quick-reference sheets first (the standing rule), then the phase's MUST OPEN canon at the spans the Step -1 contract
admits, then the pass's own earlier files (the earlier phases whole; the Step 2 amendment and Step 3 at their content, provenance tables
not admitted). Each phase's config (extra entries, task file) is in PHASES below; the task text is task_phase<N>.md beside this file.
Written 2026-12-01 (session 5). Brief generator: tools/make_brief_v4.py with tools/brief_parts.json (the standard no-web parts)."""
import json, os, re, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
TL = '/home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/'
QR = ULM + 'Corpus_Reference_Sheets/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')


def content_span(path, stop='## Found by'):
    """From line 1 to the line before the first heading starting with `stop`, trailing blanks and rules cut."""
    L = open(path).read().split('\n')
    if stop == 'FOUNDBY':  # any '## [n · ]Found by' heading (2026-12-01)
        end = [i for i, l in enumerate(L, 1) if re.match(r'## (\d+ · )?Found by', l)][0] - 1
    else:
        end = [i for i, l in enumerate(L, 1) if l.startswith(stop)][0] - 1
    while L[end - 1].strip() in ('', '---'): end -= 1
    return f'1-{end}'


def pass_files(upto):
    """The pass's own earlier files, in write order, up to and including Step `upto` (3 = Step 3; then phases 2..N-1)."""
    out = [(PASS + '00.1_Step_MINUS-1_Input_Contract.md', None, "the Step -1 input contract, whole (its line dispositions decide which spans of a source are admitted)"),
           (PASS + '00_Frame.md', None, "the frame (Step 0, Phase 0), whole"),
           (PASS + '01_Inherited.md', None, "the inherited audit (Step 1), whole"),
           (PASS + '02_Spine.md', None, "the spine (Step 2, Phase 1), whole"),
           (PASS + '02.2_Step2_Amendment.md', content_span(PASS + '02.2_Step2_Amendment.md'), "the Step 2 amendment, at its content (its provenance tables are not admitted)"),
           (PASS + '03_Research.md', content_span(PASS + '03_Research.md'), "Step 3, at its content (its provenance tables are not admitted)")]
    return out


PHASES = {
 2: dict(title='Phase 2: composition and arrival', out='04_Phase_02_Composition_and_Arrival.md',
         entries=[
            (PASS + 'Datasheets/Phase_2.md', None, None),
            (QR + 'No_National_Stereotypes_Quick_Reference.md', None, None),
            (QR + 'Founders_and_Renames_Quick_Reference.md', None, None),
            (QR + 'Falkland_Treaty_Quick_Reference.md', None, None),
            (ULM + '00_RUNBOOK.md', '2090-2317,2662-2752', "the runbook's sequencing ruling, the identity it governs and the Acts (§C.9b to §C.9e), then Step 4 (writing the phases)"),
            (ULM + '03_The_Phase_Spine.md', '82-272,401-470', "the phase spine's general part (why eleven, the mechanics that apply to every phase, the canon classes, close order) and Phase 2 with its MUST OPEN block"),
            (ROOT + 'Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md', None, "the general robot file, whole (`00_RUNBOOK.md` §C.10: it binds every phase)"),
            (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole"),
            (ULM + 'Disciplines/00d_Shadow_Proportion_Discipline.md', None, "the shadow-proportion discipline, whole"),
            (TL + 'No_National_Stereotypes.md', None, "MUST OPEN: the binding no-national-stereotypes law, whole"),
            (TL + 'Falkland_Treaty/Falkland_Treaty_Draft_v1.md', None, "MUST OPEN: the founding instrument (the treaty draft), whole; a finding resting on an article is tagged [treaty draft] (DR-142)"),
            (TL + 'Falkland_Treaty/Scaffold.md', None, "MUST OPEN (the treaty folder): its structural scaffold, whole"),
            (TL + 'Falkland_Treaty/Real_World_Influences.md', None, "MUST OPEN (the treaty folder): its real-world influences record, whole (real-world treaties are sources, never a cause for Kunlun)"),
            (CITIES + 'Official_Population_Census.md', '1-41,444-452,529,562', "MUST OPEN: the census at the spans the Step -1 contract admits (tier definitions, Kunlun's Section A entry, its Census I row, L562)"),
            (CITIES + 'Founding_Register.md', '36-37,64', "the Founding Register's header lines and Kunlun's own row (DR-86 adds the city's own row to Phase 2; founders come only from the Register, DR-19)"),
            (ULM + 'DEVELOPER_RULINGS_LOG.md', '1527-1528,1602,1612,2095-2121', "rulings on Kunlun's composition (DR-85 item 5, DR-93, DR-94 item 3) and Kunlun's own DR-147 to DR-149"),
         ] + [e if not e[0].endswith('02.2_Step2_Amendment.md') else (e[0], '1-21,262-479', "the Step 2 amendment at its header and its proposed spine amendments, handed rows, labor figure, early humans, sheet validation, cautions and HANDED FORWARD (its whole-list G7 profile tables are not admitted for this phase)") for e in pass_files(3)],
         task='task_phase2.md'),
}


STD = lambda n, span: [
    (ULM + '00_RUNBOOK.md', '2662-2752', "the runbook's Step 4 (writing the phases)", 'RUNBOOK_E'),
    (ULM + '03_The_Phase_Spine.md', '82-272,' + span, f"the phase spine's general part (why eleven, the mechanics that apply to every phase, the canon classes, close order) and Phase {n} with its MUST OPEN block", 'PH_SPINE'),
    (ROOT + 'Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md', None, "the general robot file, whole (`00_RUNBOOK.md` §C.10: it binds every phase)", 'ROBOT_E'),
    (ULM + 'Disciplines/00b_General_Population_Discipline.md', None, "the general-population discipline, whole", '00B_E'),
    (ULM + 'Disciplines/00d_Shadow_Proportion_Discipline.md', None, "the shadow-proportion discipline, whole", '00D_E')]


def pass_files_through(phase):
    """The pass files through the phase before `phase`, each tagged; the Step 2 amendment trimmed as for Phase 2."""
    out = []
    for p, r, note in pass_files(3):
        key = {'00.1_Step_MINUS-1_Input_Contract.md': 'CONTRACT_E'}.get(os.path.basename(p), None)
        if p.endswith('02.2_Step2_Amendment.md'):
            r, note = '1-21,262-479', "the Step 2 amendment at its header and its proposed spine amendments, handed rows, labor figure, early humans, sheet validation, cautions and HANDED FORWARD (its whole-list G7 profile tables are not admitted)"
        out.append((p, r, note, key))
    names = {2: '04_Phase_02_Composition_and_Arrival.md', 3: '04_Phase_03_Surface_and_Texture.md', 4: '04_Phase_04_Ordinary_Life.md',
             5: '04_Phase_05_Relation_and_Geometry.md', 6: '04_Phase_06_Meaning.md', 7: '04_Phase_07_Order.md', 8: '04_Phase_08_Making.md',
             9: '04_Phase_09_Populations.md'}
    for k in range(2, phase):
        out.append((PASS + names[k], content_span(PASS + names[k], '## Questions'), f"Phase {k}, at its content through HANDED FORWARD (its questions, reserved findings and requests, filed with the developer, and its provenance tables are not admitted)", None))
    if phase >= 4:  # 2026-12-01: size; the four early pass files at their content without their provenance tables
        early = ('00.1_Step_MINUS-1_Input_Contract.md', '00_Frame.md', '01_Inherited.md', '02_Spine.md')
        out = [(p, content_span(p, 'FOUNDBY'), note.replace(', whole', ', at its content (its provenance tables are not admitted)'), key) if os.path.basename(p) in early else (p, r, note, key)
               for p, r, note, key in out]
    if phase >= 4:  # 2026-12-01: size; Step 3 through its HANDED FORWARD (its questions are filed as DEC-1244 to DEC-1288)
        out = [(p, content_span(p, '## 11 · Questions') if p.endswith('03_Research.md') else r,
                ("Step 3, at its content through HANDED FORWARD (its consolidated questions, filed with the developer, and its provenance tables are not admitted)" if p.endswith('03_Research.md') else note), key)
               for p, r, note, key in out]
    if phase >= 5:  # 2026-12-01: size; each earlier pass file without its receipt sections (canon opened, sheet validation, datasheet differences)
        def cut(p, r):
            L = open(p).read().split('\n'); keep = set()
            for sp in r.split(','):
                a, _, b = sp.partition('-'); keep.update(range(int(a), int(b or a) + 1))
            drop, on = set(), False
            for j, l in enumerate(L, 1):
                if l.startswith('## '):
                    on = bool(re.match(r'## (\d+ · )?(Canon opened|Where the datasheet|Sheet validation)', l))
                    if phase >= 7: on = on or bool(re.match(r'## \d+ · (The §7 pre-flight checklist|The provenance check|0\.4 The read order)', l))
                    if phase >= 8 and p.endswith('03_Research.md'): on = on or bool(re.match(r'## \d+ · (Cross-bundle reconciliation|Proposed amendments to the spine)', l))  # carried through Phases 2-7 (2026-12-01, size)  # procedural Step -1/0 sections (2026-12-01, size)
                if on: drop.add(j)
            ks = sorted(keep - drop); out = []; st = pv = None
            for j in ks:
                if st is None: st = pv = j
                elif j == pv + 1: pv = j
                else: out.append((st, pv)); st = pv = j
            if st is not None: out.append((st, pv))
            return ','.join(f'{a}-{b}' if a != b else str(a) for a, b in out)
        out = [(p, cut(p, r), (note or '') + '; without its receipt sections (canon opened, sheet validation, datasheet differences)', key) if r and '/City_Development_Passes/' in p else (p, r, note, key)
               for p, r, note, key in out]
    return out



def names_phase(text, n):
    """2026-12-01 (widened after Phase 4 reader B found 'Phases 3 and 4' missed): 'Phase N', or 'Phases' followed by a list of
    numbers joined by commas, 'and', 'or', '&', '+', or a range with '-', 'to' or an en dash, that includes N."""
    t = re.sub(r'[*_`]', '', text)
    if re.search(r'\bPhase %d\b(?!\d)' % n, t): return True
    for m in re.finditer(r'\bPhases\s+((?:\d+(?:\s*(?:,|and|or|&|\+|-|\u2013|to)\s*)?)+)', t):
        lst = m.group(1)
        for a, b in re.findall(r'(\d+)\s*(?:-|\u2013|to)\s*(\d+)', lst):
            if int(a) <= n <= int(b): return True
        if n in [int(x) for x in re.findall(r'\d+', lst)]: return True
    return False

def sweep(phase, entries):
    """Normalized search for 'Phase N' over the pass files on the list (line wraps joined); returns the brief's sweep text."""
    rows = []
    for i, (p, r, note, key) in enumerate(entries, 1):
        if '/City_Development_Passes/' not in p or '/Datasheets/' in p: continue
        L = open(p).read().split('\n')
        lo, hi = 1, len(L)
        if r:
            spans = [tuple(int(x) for x in (s.split('-') + s.split('-'))[:2]) for s in r.split(',')]
        else:
            spans = [(1, len(L))]
        hits = []
        for a, b in spans:
            for j in range(a, b + 1):
                n = re.sub(r'[*_`]', '', L[j - 1])
                if names_phase(n, phase): hits.append(j)
                if j < b and re.search(r'Phases?$', n.rstrip()) and re.match(r'%d\b' % phase, re.sub(r'[*_`]', '', L[j]).lstrip()): hits.append(j)
        if hits: rows.append(f"{os.path.basename(p)} (entry {i}) " + ', '.join(f'L{h}' for h in sorted(set(hits))))
    return ' · '.join(rows) if rows else 'none (no earlier file names this phase)'

PHASES[3] = dict(title='Phase 3: surface and texture', out='04_Phase_03_Surface_and_Texture.md', task='task_phase3.md',
    entries=[(PASS + 'Datasheets/Phase_3.md', None, None, None),
             (QR + 'Robot_Physiology_Quick_Reference.md', None, None, None)]
            + STD(3, '472-533')
            + [(ROOT + 'Reference/Real-World/Climate Data/READER/Kunlun.md', None, "MUST OPEN: the dome's climate record (the READER file), whole", 'READER_E'),
               (CITIES + 'Specs/Mirny subnet/Kunlun.md', None, "MUST OPEN: Kunlun's spec, whole, read through the Step -1 contract's line dispositions (its post-war sections are never inputs, `00_RUNBOOK.md` §C.8a)", 'SPEC_E'),
               (ROOT + 'Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md', None, "the cold-physiology file, whole (`00_RUNBOOK.md` §C.9 registers it for Phases 3 and 4)", 'COLD_E')]
            + pass_files_through(3))

DOI = CITIES + 'Division_of_Industry/'
PHASES[4] = dict(title='Phase 4: ordinary life', out='04_Phase_04_Ordinary_Life.md', task='task_phase4.md',
    entries=[(PASS + 'Datasheets/Phase_4.md', None, None, None),
             (QR + 'Robot_Physiology_Quick_Reference.md', None, None, None),
             (QR + 'Division_of_Industry_Reliability_Quick_Reference.md', None, None, None)]
            + STD(4, '534-614')
            + [(ROOT + 'Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md', None, "MUST OPEN: the cold-physiology file, whole (the narrow companion: read the general robot file first, `M-151`)", 'COLD_E'),
               (DOI + '16_Per_City_Three_Tier_Run.md', '1-12,241-248,286,2256-2348', "MUST OPEN: the industry sheet at its status header, Half B's table header and Kunlun's row (the national accounting), and section 22, Kunlun's own DETERMINED section, which governs (DR-147 item 1)", 'S16_E'),
               (DOI + '09_Per_City_Baseline_Run.md', '1-11,48-52,89,126-143', "MUST OPEN: the baseline run at its header, the results table's header and Kunlun's row, and §3.5 (the freedom margin) with its two qualifications; §3.5's comparison subsections rank cities and are not admitted (the law of one location)", 'S09_E'),
               (DOI + '11_Caloric_Rebuild_and_Livestock_Tier.md', '1-21,326,334,339', "MUST OPEN: the food-layer rebuild at its header and the lines that give Kunlun's row (a robot-only city: robots do not eat)", 'S11_E'),
               (CITIES + 'National_Medical_and_Care_Institutes.md', None, "MUST OPEN: national medical and care institutes, whole (locked canon)", 'MED_E'),
               (ROOT + 'Worldspace/National_Economy_and_Currency.md', None, "MUST OPEN: the national economy and currency, whole (the currency's backing is unsettled at every stage, `DR-3`: write no backing, unit, rate, mechanism or name)", 'ECON_E')]
            + pass_files_through(4))


INFRA = WL + 'Outside-World/Tepenian-Federation/Locations/Infrastructure/'
PHASES[5] = dict(title='Phase 5: relation and geometry', out='04_Phase_05_Relation_and_Geometry.md', task='task_phase5.md',
    entries=lambda: [(PASS + 'Datasheets/Phase_5.md', None, None, None),
             (QR + 'No_National_Stereotypes_Quick_Reference.md', None, None, None),
             (QR + 'Founders_and_Renames_Quick_Reference.md', None, None, None),
             (QR + 'Second_Interwar_Period_Quick_Reference.md', None, None, None)]
            + STD(5, '615-750')
            + [(ULM + '00_RUNBOOK.md', '491-583', "the runbook's ruling that RELATION is not COMPARISON: the one-sentence test, run on refusals too (`M-159`)", 'REL_E'),
               ('/home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md', None, "MUST OPEN: the universe repo's location canon. The orchestrator enumerated the folder: four .md files, and only this README names the city (at a multi-city list); the other three do not name it (opened-and-empty for this city, by the orchestrator's enumeration)", 'ULOC_E'),
               (INFRA + 'Highways.md', '1-72,154-182,285-303,354-397', "MUST OPEN: the highway file at its header, maintenance authority and endpoints, Hwy 37's own section, the junctions index and the hitchhiking rules (Hwy 37 is a shared thing the city is named in, `DR-131` item 3)", 'HWY_E'),
               (INFRA + 'Airports.md', '1-59', "MUST OPEN: the airport file at its confirmed airports (the waypoint airfield on Hwy 37), the served-not-host list and the no-air-access list; its closing cases concern other places and are not admitted", 'AIR_E'),
               (INFRA + 'Ports.md', '1-36,478-490,725-746,806-881', "MUST OPEN: the port file at its header, the landlocked list (5.5), the network roster by tier, and what it means for a city pass", 'PORT_E'),
               (INFRA + 'Geothermal_Heating.md', None, "MUST OPEN: geothermal heating, whole (the orchestrator's count: no line names the city; open it to confirm opened-and-empty)", 'GEO_E'),
               (CITIES + 'City_Cross_Subnet_Relationships.md', '1-133', "MUST OPEN: the cross-subnet file at its header, Part 1 (the highway and aviation connectivity map) and Part 2 (already-cataloged connections); Part 3 (a real-world historical connection) and Part 4 (shared founding nations) rest on the real site's history and the station's operator and are not inputs (`DR-19`, `DR-28`)", 'XSUB_E'),
               (CITIES + 'City_Relationship_Database.md', '1-60,276-287', "MUST OPEN: the relationship database at its header, the highway quick reference, the subnets, and the city's own entry", 'RELDB_E'),
               (CITIES + 'City_National_Connections.md', '1-33,266-267,317-330', "MUST OPEN: the national connections at their header (with its not-an-input note) and the city's own section (the file writes every connection in full at both cities' entries, so the city's own section is complete)", 'NATC_E')]
            + pass_files_through(5))


REL = ROOT + 'Worldspace/Factions/Robot_Religions/'
ICB = ROOT + 'Reference/Real-World/Ice-Cold_Buddhism_Research/'
PHASES[6] = dict(title='Phase 6: meaning', out='04_Phase_06_Meaning.md', task='task_phase6.md',
    entries=lambda: [(PASS + 'Datasheets/Phase_6.md', None, None, None),
             (QR + 'Robot_Religions_Roster_Quick_Reference.md', None, None, None),
             (QR + 'Robot_Physiology_Quick_Reference.md', None, None, None)]
            + STD(6, '752-838')
            + [(REL + 'Polydimensional_Animism/README.md', '1-11,141-145,183-184,205-214,536-540', "MUST OPEN: the robot-religion roster: Polydimensional Animism's README at its header and the passages that name the city (the denomination placement, human membership, the congregation point)", 'PA_E'),
               (REL + 'Polydimensional_Animism/Culture.md', None, "MUST OPEN: the roster: Polydimensional Animism, culture, whole", 'PAC_E'),
               (REL + 'Polydimensional_Animism/Rituals.md', None, "MUST OPEN: the roster: Polydimensional Animism, rituals, whole", 'PAR_E'),
               (REL + 'Cymatics_reverence/Cymatics_reverence.md', '1-40', "MUST OPEN: the roster: Cymatics Reverence at its header and placement (no home city)", 'CYM_E'),
               (ROOT + 'Worldspace/Factions/basis collection - robot religions/Analysis_Notes.md', '594-596', "the developer's correction the datasheet cites (the city is a city of science first)", 'CORR_E'),
               (ROOT + 'Worldspace/National_Holidays.md', None, "MUST OPEN: national holidays, whole", 'HOL_E'),
               (ICB + '00_Extraction_Checklist.md', '1-10,137-142', "MUST OPEN: the faith-research folder (placeholder name): the checklist's header (sacred sites) and its developer insights not yet synthesized", 'ICB0_E'),
               (ICB + '01_Metaphysics_of_Matter.md', '66-80', "MUST OPEN: the faith-research folder: the passage on study as a stage of the path", 'ICB1_E'),
               (ICB + '07_Zen_Aesthetics_and_Philosophy.md', '21-25', "MUST OPEN: the faith-research folder: the passage on a devout minority within a science-first city", 'ICB7_E'),
               (ICB + '08_Synthesis_Doctrine_Notes.md', '24-46', "MUST OPEN: the faith-research folder: the synthesis passage on the science-first city and its devout minority", 'ICB8_E'),
               (ROOT + 'Reference/Real-World/The_True_Believer_Extraction.md', None, "MUST OPEN: belief transmission and mass movements, whole (no line names the city)", 'TB_E'),
               (ROOT + 'Reference/Real-World/The_Meme_Machine_Extraction.md', None, "MUST OPEN: belief transmission, whole (no line names the city)", 'MM_E'),
               (ULM + 'DEVELOPER_RULINGS_LOG.md', '2029,2034,2095-2121', "the rulings that hold this phase's faith, holidays and death: `DR-140` (faith and holidays wait for the stage after the cultural synthesis) and Kunlun's own `DR-147` to `DR-149` (the early humans; the post-mortem apparatus; how the robots handle death waits for the full DCI)", 'RUL_E')]
            + pass_files_through(6))


SWEEP_F = CITIES + 'Division_of_Industry_Sweep_2026-08-31.md'
PHASES[7] = dict(title='Phase 7: order', out='04_Phase_07_Order.md', task='task_phase7.md',
    entries=lambda: [(PASS + 'Datasheets/Phase_7.md', None, None, None),
             (QR + 'Division_of_Industry_Reliability_Quick_Reference.md', None, None, None),
             (QR + 'Phase_7_Roster_and_Model_Files_Quick_Reference.md', None, None, None)]
            + STD(7, '841-951')
            + [(DOI + 'README.md', None, "MUST OPEN, FIRST: the industry folder's README, whole (its carve-outs before any figure)", 'DOIR_E'),
               (DOI + '16_Per_City_Three_Tier_Run.md', '1-12,241-248,286,2256-2348,3569', "MUST OPEN: the industry sheet at its status header, Half B's table header and Kunlun's row, Kunlun's own section 22 (which governs, `DR-147` item 1), and the register's item for Kunlun (L3569)", 'S16_E'),
               (SWEEP_F, '1-5,88-91,107-111,139-141,165,249-250', "MUST OPEN: the 2026-08-31 sweep at its header, its top-sector table header and Kunlun's row, the healthcare exception, the six-industry matrix's header and Kunlun's row, and the closing flag (read for Kunlun's own figures only; the sweep's assessments across cities are not used)", 'SWP_E'),
               (DOI + '01_Burden_Scoring_Model.md', '1-36,96-117,280-300', "MUST OPEN: the burden-scoring model, superseded by its folder README (L49): opened for the record of why the method changed; cite no figure from it", 'BURD_E'),
               (DOI + '08_Volume_Based_Requirement_Reference.md', '1-6,399-434,496-499,506,518,709-712,719', "MUST OPEN: the volume reference (a dated 2026-09-01 method record) at its header, the robot-keyed rates (9.2 to 9.4), the results table's header and Kunlun's row, its own reason line, and the difficulty table's header and Kunlun's row", 'VOL_E'),
               (CITIES + 'National_Medical_and_Care_Institutes.md', None, "MUST OPEN: national medical and care institutes, whole (locked canon)", 'MED_E'),
               (ROOT + 'Worldspace/National_Economy_and_Currency.md', None, "MUST OPEN: the national economy and currency, whole (the currency's backing is unsettled at every stage, `DR-3`: write no backing, unit, rate, mechanism or name)", 'ECON_E'),
               (ROOT + 'Worldspace/City_Logistics.md', '1-3,213,217-226', "MUST OPEN: one city's logistics reference, at its two general sections only (`M-152`): the currency pointer and the dual economy", 'LOG_E'),
               (ROOT + 'Worldspace/Factions/Hometown-based_Faction_Possibilities.md', '11-12', "MUST OPEN: the factions folder (the 7d canon check): the one archetype line that names the city's vicinity", 'FAC_E'),
               (ULM + 'DEVELOPER_RULINGS_LOG.md', '2003,2095-2121', "the rulings that hold this phase's government and justice (`DR-137` item 11: no pass writes a city's government form or its justice, law or law enforcement until the DCI is fully complete) and Kunlun's own `DR-147` to `DR-149`", 'RUL_E')]
            + pass_files_through(7))


RBC = ROOT + 'Worldspace/Robot_Biology_and_Culture/'
PHASES[8] = dict(title='Phase 8: making', out='04_Phase_08_Making.md', task='task_phase8.md',
    entries=lambda: [(PASS + 'Datasheets/Phase_8.md', None, None, None),
             (QR + 'Robot_Physiology_Quick_Reference.md', None, None, None)]
            + STD(8, '955-1022')
            + [(RBC + 'Robot_Cold_Physiology.md', None, "MUST OPEN: the robot biology folder: the cold file, whole (mandatory before any siligel or coolant claim; the general robot file above is the folder's main file)", 'COLD_E'),
               (RBC + 'Siligel_Composition_Research.md', None, "MUST OPEN: the robot biology folder: siligel composition, whole (mandatory before any siligel claim)", 'SIL_E'),
               (RBC + 'Sumerian_Language_in_Robot_Culture.md', None, "MUST OPEN: the robot biology folder: the language file, whole", 'SUM_E'),
               (ROOT + 'Worldspace/Weapons_and_Tools_Philosophy.md', None, "MUST OPEN: the weapons and tools philosophy, whole (no line names the city)", 'WTP_E'),
               (ULM + 'DEVELOPER_RULINGS_LOG.md', '2029,2034,2095-2121', "the ruling that holds this phase's forms (`DR-140` item 2: dishes, music, dress styles, games, slang and the drinking scene wait for the cultural synthesis, the pass writing only what the place's conditions require and allow, function first; a city's place on the glitch-coolant axis is the cultural synthesis's) and Kunlun's own `DR-147` to `DR-149`", 'RUL_E')]
            + pass_files_through(8))


RU = '/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Characters/Robot-specific/Robot_Universals/'
TLR = '/home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/'
PHASES[9] = dict(title='Phase 9: populations', out='04_Phase_09_Populations.md', task='task_phase9.md',
    entries=lambda: [(PASS + 'Datasheets/Phase_9.md', None, None, None),
             (QR + 'Robot_Physiology_Quick_Reference.md', None, None, None),
             (QR + 'Doll_Representation_Categories_Quick_Reference.md', None, None, None)]
            + STD(9, '1026-1098')
            + [(TLR + 'Laws_of_Robotics.md', None, "MUST OPEN: the Laws of Robotics, whole (binding)", 'LAWS_E'),
               (RU + 'README.md', None, "MUST OPEN: the robot universals, at their README", 'RU_E'),
               (RU + '3_-_Part_III_Robot_Cultural_Universals/11_Kinship_Clan_and_the_Mentor-Mentee_Institution/README.md', None, "MUST OPEN: the robot universals, chapter 11 (kinship and the mentor-mentee institution)", 'RU11_E'),
               (RU + '3_-_Part_III_Robot_Cultural_Universals/12_Cooperation_Morality_and_Emergent_Social_Convention/README.md', None, "MUST OPEN: the robot universals, chapter 12 (cooperation, morality and emergent convention)", 'RU12_E'),
               (RU + '3_-_Part_III_Robot_Cultural_Universals/13_City-Locality_as_the_Seat_of_Identity/README.md', None, "MUST OPEN: the robot universals, chapter 13 (city-locality as the seat of identity)", 'RU13_E'),
               (RU + '3_-_Part_III_Robot_Cultural_Universals/14_Generational_Identity_-_Gen-Mark_as_Real_but_Non-Hierarchical/README.md', None, "MUST OPEN: the robot universals, chapter 14 (Gen/Mark, real but not a hierarchy)", 'RU14_E'),
               (TLR + 'Doll_Representation_Categories.md', None, "MUST OPEN: the doll representation categories, whole", 'DOLL_E'),
               (ULM + 'DEVELOPER_RULINGS_LOG.md', '2029,2034,2095-2121', "the rulings this phase stands on: `DR-140` (forms wait for the cultural synthesis) and Kunlun's own `DR-147` to `DR-149` (the early humans; the post-mortem apparatus; death reserved)", 'RUL_E')]
            + pass_files_through(9))


def main():
    n = int(sys.argv[1]); dry = '--dry' in sys.argv
    ph = PHASES[n]
    lines, notes = [], {}
    E = ph['entries']() if callable(ph['entries']) else ph['entries']  # a later phase's list is built only when that phase is built
    ents = [e if len(e) == 4 else (e[0], e[1], e[2], None) for e in E]
    # 2026-12-01: a trimmed pass file keeps every line addressed to this phase (found over the whole file), added as single-line spans
    fixed = []
    for p, r, note, key in ents:
        if r and '/City_Development_Passes/' in p and '/Datasheets/' not in p:
            L = open(p).read().split('\n'); inside = set()
            for sp in r.split(','):
                a, _, b = sp.partition('-'); inside.update(range(int(a), int(b or a) + 1))
            extra = []
            for j in range(1, len(L) + 1):
                t = re.sub(r'[*_`]', '', L[j - 1])
                if names_phase(t, n) and j not in inside: extra.append(j)
            if extra:
                parts = r.split(',') + [str(j) for j in extra]
                r = ','.join(sorted(parts, key=lambda x: int(x.partition('-')[0]))); note = (note or '') + f"; plus the line(s) {', '.join('L%d' % j for j in extra)} outside that content, each addressed to this phase"
        fixed.append((p, r, note, key))
    ents = fixed
    # 2026-12-01 (Phase 5 Round 2): the verifier keys PROOF blocks by path, so a file listed twice cannot be checked; never list one twice
    paths = [e[0] for e in ents]; dup = sorted({p for p in paths if paths.count(p) > 1})
    assert not dup, f'a file is listed twice (merge its spans into one entry): {dup}'
    keys = {}
    for i, (p, r, note, key) in enumerate(ents, 1):
        if key: keys[key] = str(i)
    pi = [i for i, e in enumerate(ents, 1) if '/City_Development_Passes/' in e[0] and '/Datasheets/' not in e[0]]
    if pi: keys['PASS_RANGE'] = f'{pi[0]} to {pi[-1]}'
    for i, e in enumerate(ents, 1):
        m = re.match(r'04_Phase_(\d\d)_', os.path.basename(e[0]))
        if m: keys[f'P{int(m.group(1))}_E'] = str(i)
    for i, (p, r, note, key) in enumerate(ents, 1):
        p = os.path.normpath(p); assert os.path.exists(p), p
        lines.append(p + (' :: ' + r if r else ''))
        if note: notes[str(i)] = note
    if dry:
        tot = 0
        for l in lines:
            p, _, r = l.partition(' :: ')
            if r:
                src = open(p).read().split('\n'); c = 0
                for s in r.split(','):
                    a, _, b = s.partition('-'); b = b or a
                    c += len('\n'.join(src[int(a) - 1:int(b)]))
            else:
                c = os.path.getsize(p)
            tot += c; print(f'{c:>8}  {os.path.basename(p)} {r}')
        print(f'{tot:>8}  TOTAL ({len(lines)} entries)'); return
    list_name = f'.t8_required_04_Phase_{n:02d}.txt'
    open(PASS + list_name, 'w').write('\n'.join(lines) + '\n')
    task = open(os.path.join(HERE, ph['task'])).read()
    keys['SWEEP_ROWS'] = sweep(n, ents)
    for k, v in keys.items(): task = task.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{[A-Z0-9_]+\}\}', task); assert not left, left
    spec = dict(date='2026-12-01', parts=os.path.join(TOOLS, 'brief_parts.json'), unit_title=f'Step 4, {ph["title"]}',
                list_name=list_name, notes=notes, task=task,
                handback_counts=('the counts of rows in each section of §3, the inbound handed rows answered, the handed-forward rows, and the '
                                 'questions, reserved findings and requests'),
                writes=PASS + ph['out'])
    sp = os.path.join(HERE, f'spec_phase{n}.json'); json.dump(spec, open(sp, 'w'), indent=1)
    out = os.path.join(HERE, f'T8_brief_04_Phase_{n:02d}.md')
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, out], check=True)


if __name__ == '__main__':
    main()
