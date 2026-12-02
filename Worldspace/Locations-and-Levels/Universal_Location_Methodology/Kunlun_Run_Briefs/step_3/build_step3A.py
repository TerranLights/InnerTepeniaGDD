#!/usr/bin/env python3
"""Build the reading list, spec and frozen brief for one Stage 3A bundle unit of Kunlun's ULM Step 3 (DEC-1243 (a), PROVISIONAL).
usage: build_step3A.py <bundle number 1-7> [--dry]
  --dry   prints the list and each entry's size in characters, writes nothing.
Each bundle is one row the Step 2 amendment hands to Step 3 (02.2_Step2_Amendment.md rows 226-231), with the spine's own Step 3 rows
(02_Spine.md rows 65 and 68) folded into the bundles they match. Row 66 (the whole pick list) was run as the pick research and the
Step 2 amendment; row 67 (the Unrecognized Instrument) is bundle 5. Row 231 is split across bundles 6 and 7 for size (2026-12-01; DEC-1243 addendum). The task text points the readers at the rows by number and does not
restate their content, so that no paraphrase of the rows enters the brief.
Written 2026-12-01 (session 5). Placeholders are braced ({{ROWS}} etc.) since 2026-12-01: the bare token ROWS also matched inside the label NARROWS and garbled §3 item 4 in the briefs of bundles 1 to 6 (found by a bundle 5 reader). The brief generator is tools/make_brief_v4.py with step_3/brief_parts_step3.json."""
import json, os, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
WL = ROOT + 'Worldspace/Locations-and-Levels/'
ULM = WL + 'Universal_Location_Methodology/'
CITIES = WL + 'Outside-World/Tepenian-Federation/Locations/Cities/'
INFRA = WL + 'Outside-World/Tepenian-Federation/Locations/Infrastructure/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), 'tools')

CORE = [
    (PASS + 'Datasheets/Step_3.md', None, None),  # note supplied by make_brief (datasheet first)
    (ULM + '00_RUNBOOK.md', '2569-2661', "the runbook's Step 3, whole: LAW 0-R and items 3.1 to 3.7"),
    (PASS + '02_Spine.md', None, "Kunlun's spine; its HANDED FORWARD rows 65 to 68 are Step 3's own"),
    (PASS + '02.2_Step2_Amendment.md', None, "the Step 2 amendment, whole: the top of the whole-list chain (DR-151) and the six rows it hands to Step 3, 226 to 231"),
    (CITIES + 'Research_Logs/README.md', None, "the research-log convention: what a complete log carries"),
    (ULM + 'DEVELOPER_RULINGS_LOG.md', '2095-2121', "rulings DR-147 to DR-149 (Kunlun's own: the labor figure, the early humans and the early communications node, the reserve on how these robots handle death)"),
]
LOG = CITIES + 'Research_Logs/Kunlun_Research_Log.md'
SPEC = CITIES + 'Specs/Mirny subnet/Kunlun.md'
COLD = WL + '../Robot_Biology_and_Culture/Robot_Cold_Physiology.md'
RPQR = ULM + 'Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md'
DOIQR = ULM + 'Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md'
READER = ROOT + 'Reference/Real-World/Climate Data/READER/Kunlun.md'
GEN = ULM + '02_Generators_Capability_and_Symbols.md'
GROUPS = [(PASS + '02.2_G7_Group_%d.md' % g, r) for g, r in
          [(1, '41-176,202-217'), (2, '56-218,244-260'), (3, '45-197,224-239'), (4, '49-214,242-258'), (5, '53-214,239-251'), (6, '42-183,216-227')]]
# Bundle 6's spans (2026-12-01): each group's quadrant profile and convergence section, and its cautions, computed from its own '## ' headings
# (profile start to the line before 'What the group would move'; 'Cautions carried' to the next heading), trailing blanks and rules cut.

B = {
 1: dict(title='the observing physics and the site\'s radio and geomagnetic position',
         rows='the Step 2 amendment\'s row 226',
         extra=[(LOG, '27-64,591-593', "Kunlun's research log: Entry 2 (the developer's background to DR-147 item 2, the early communications node, with the physics point it raises for Step 3) and the list of sites that refused automated fetches"),
                (SPEC, '173,258', "two spec lines on the relay to orbital structures (admitted lines, as the spine read them)"),
                (READER, None, "the dome's climate record (the READER file), whole")],
         notes="Entry 2's physics point (a geomagnetic position computed from a recalled pole, and the candidate reasons the site served communications) is a set of questions to check, never facts: verify every one."),
 2: dict(title='the relay\'s form',
         rows='the Step 2 amendment\'s row 227',
         extra=[(LOG, '27-64,591-593', "Kunlun's research log: Entry 2 (the developer's background to DR-147 item 2, the early communications node) and the list of sites that refused automated fetches"),
                (SPEC, '173,258', "two spec lines on the relay to orbital structures (admitted lines, as the spine read them)")],
         notes="Research real forms of a remote relay or ground station at a cold, high, isolated site: how such a station is attended, how it hands its traffic onward, and how it lives beside instruments that need quiet. The relay's form in Kunlun is not decided here; write the real forms side by side with their sources."),
 3: dict(title='supply',
         rows='the Step 2 amendment\'s row 228, with the spine\'s row 65 (its supply part: the ambient wind and solar resource checked, not assumed; a real culture that heats a still, cold, high place from outside) and row 68 (the calm air as little usable wind, RF-8; the skiway and its season, RF-5)',
         extra=[(RPQR, '1-50', None), (DOIQR, '38-46', None),
                (INFRA + 'Highways.md', '154-182', "the highway file's section on Hwy 37, the road Kunlun sits on (a shared thing Kunlun is named in)"),
                (INFRA + 'Airports.md', '48-56', "the airport file's list of the cities that host an airport, and its note on real-world airstrips"),
                (COLD, None, "the cold-physiology file, whole (what deep cold costs a robot)"),
                (CITIES + 'Division_of_Industry/16_Per_City_Three_Tier_Run.md', '247-248,286,2256-2348', "the industry sheet: Half B's table header and Kunlun's row (the national accounting), and section 22, Kunlun's own DETERMINED section, which governs (DR-147 item 1)")],
         notes="The airport file's list is canon for which cities host an airport; research the real site's skiway and its season as site physics only, and say plainly where canon and the real site differ."),
 4: dict(title='site physics',
         rows='the Step 2 amendment\'s row 229, with the spine\'s row 68 (the surface keeps traces, RF-7; the design-grade accumulation, its coefficient\'s basis and a snow density, REQ-6; the READER data period, RF-4; the satellite cold figure stays held, contract REQ-15)',
         extra=[(RPQR, '1-50', None),
                (READER, None, "the dome's climate record (the READER file), whole"),
                (COLD, None, "the cold-physiology file, whole (what deep cold costs a robot)")],
         notes="The satellite cold figure stays held (contract REQ-15): you may research it, but write what you find as a finding to check, never as a replacement for the held figure."),
 5: dict(title='the Unrecognized Instrument (Step 3.6), with the deficit research of spine row 65',
         rows='the Step 2 amendment\'s row 230 (Step 3.6, the Unrecognized Instrument), with the spine\'s row 67 and row 65 (its other parts: a real case of relearning a practice from records alone, row 59; a real case of membership without a road, row 60; a real culture that keeps a record it is not required to keep, or whose institutions work by disposition, not order, and how it avoids lapse, CF-4)',
         extra=[(GEN, '497-570', "the generator file's address axis (§4.1) and the Unrecognized Instrument (§4.2), the method this bundle runs")],
         notes="Run the Unrecognized Instrument as the generator file's §4.2 states it, after the profile (the spine and the amendment), never before. Research real cases for each question; the result is what the city may already hold, written as candidates with their sources, never adopted."),
 6: dict(title='checks and verification across the groups',
         rows="the Step 2 amendment's row 231, its checks that need the group files: the observatory night shift's possible diffusion; the roots (the science-foundation root, the network root, G4's agency family and G3's funder); the unchecked pairs inside each group; a real closure grounded only in the excluded category's safety; and the UNVERIFIED lines (its other parts, deep cold and the archive, are bundle 7)",
         extra=[(p, r, "the Stage B1 G7 synthesis of group %d, at its quadrant profile, its convergence section and its cautions (where the roots, pairs and UNVERIFIED lines the row asks you to check are written)" % (i + 1)) for i, (p, r) in enumerate(GROUPS)],
         notes="Each check is written as checked, with its sources: a root or a diffusion confirmed, disproved or still open; an UNVERIFIED line verified, corrected or still unverified. Count a shared root once (DR-141 item 3). The developer has supplied no documents from the Documents wanted list since the three files of unit K11, so that part of row 231 is not run here."),
 7: dict(title='deep cold and the archive',
         rows="the Step 2 amendment's row 231, its other parts: deep cold's cost to instruments and keepers beyond the cold file's section 3; and Kunlun's archive on its own terms (custody or active bank; testing; outflow; any living or cryogenic strand; copies kept elsewhere) (its checks across the groups are bundle 6)",
         extra=[(RPQR, '1-50', None),
                (COLD, None, "the cold-physiology file, whole (its section 3 is the baseline the row asks you to go beyond)"),
                (CITIES + 'Division_of_Industry/16_Per_City_Three_Tier_Run.md', '247-248,286,2256-2348', "the industry sheet: Half B's table header and Kunlun's row (the national accounting), and section 22, Kunlun's own DETERMINED section, which governs (DR-147 item 1)")],
         notes="Research the archive as a real kind of thing (seed and living-material banks, cold archives at high, dry, cold sites): how such archives are kept, tested and drawn on, and what cold does to what they hold. The archive's form in Kunlun is not decided here; write the real forms side by side with their sources."),
}

TASK = """## 3 · The task — Kunlun's Step 3, Stage 3A, bundle {{BUNDLE_NO}}: {{BUNDLE_TITLE}} — research, then write the real content
**What this piece is.** Step 3 researches what Step 2 named (entry 2). Kunlun's spine (entry 3) and the Step 2 amendment (entry 4)
hand Step 3 its questions. This unit is one of seven bundles (`DEC-1243` (a) and its addendum, PROVISIONAL): **your bundle is {{ROWS}}.** Read those rows at
their source, with every spine row, group row and source line they cite that your list admits, and research **every question they
name**. {{NOTES}}
**This is web research (LAW 0-R, entry 2).** Search, do not recall. Research the site and the real world, never Kunlun itself: Kunlun is
fictional, so nothing about it is on the web; what you find are real facts, real places and real practices that bear on Kunlun's
questions. You change no file but your own output.

**How to research each question** (entry 2; entry 5):
- Query it from more than one angle; a question is not spent because it was searched once; go back to a question already covered when a
  later source opens it again. Prefer primary and technical sources (papers, station and site-testing reports, agency pages) over
  summaries; where two sources disagree, give both.
- For every source you use: did it CHANGE a finding or a row, or ORNAMENT one? Say which.
- For each finding that changes something, ask "and what does that cause?" up to three times, and write the chain as a research
  consequence for Step 3B and the phases, never as a phase finding.
- Independent convergence (entry 2 L2620; `DR-141` item 3): where unconnected real places do the same thing for the same reason, that is
  evidence; places sharing a root count once; check the connection, never assume it.
- The source is not a specification (entry 2, items 3.4 and 3.5): state where Kunlun need not follow a source, and cut any detail whose
  only argument is that it is interesting.

**Your output, after the reading log (aim for 300 to 500 lines; compact tables), has:**
1. **`## Canon opened`**: ✅ each list entry OPENED with its span, and a **`Generators used:`** line (the contract's rows, as the spine
   cites them).
2. **`## Questions researched`**: the bundle's questions, numbered, each with the row (and spine row) it comes from. Name them in your
   own words, briefly; cite the row rather than copying it.
3. **`## Search log`**: one row per search, numbered, in the order run: the search string VERBATIM · the question it served · what came back
   (used, or not used and why) · DEAD END where it was one, marked QUERY, SOURCES or TOOL. Then one row per page you fetched that you used
   or tried to use: URL · what it gave · CHANGES / ORNAMENT / NOT USED (why). Near-duplicate searches you ran are logged as such.
4. **`## Findings`**: one row per finding: the question · the finding, plainly · its source(s) (URL; the page's own date where it gives
   one) · standing (**VERIFIED** = two independent sources; **ONE SOURCE**; **UNVERIFIED** = not confirmed) · the spine or amendment rows it
   bears on and how (SUPPORTS / ADDS / CONTRADICTS / NARROWS) · CHANGES (what) or ORNAMENT.
5. **`## What it causes`**: the chains (item above), for the findings that change something.
6. **`## Divergences, cautions and convergence`**: where Kunlun need not follow a source; vivid details cut; independent convergence with
   the connection checked; any source whose only use would be the real station's operator, program or history (written as not used).
7. **`## Dead ends`**, **`## Open threads`** (each with what it might yield), **`## Documents wanted`** (URL and what it would answer),
   **`## Sites that refused`**.
8. **`## HANDED FORWARD`**: targets written `| **Step 3B** |` or `| **Phase N** |`, each with its finding rows.
9. **Questions for the developer (Q)**, each with a recommended answer, PROVISIONAL; then **reserved findings (RF)** and **requests (REQ)**.
   Number from 1, 101 or 201 by your reader letter."""

COUNTS = ("the counts of searches run, pages fetched, findings (VERIFIED, ONE SOURCE, UNVERIFIED), findings that change something and "
          "ornaments, dead ends, open threads, documents wanted, questions, reserved findings and requests, and whether you wrote a STOP note")


def main():
    n = int(sys.argv[1]); dry = '--dry' in sys.argv
    b = B[n]
    entries = CORE + b['extra']
    lines, notes = [], {}
    for i, (p, r, note) in enumerate(entries, 1):
        p = os.path.normpath(p)  # 2026-12-01: a '..' segment in a list path broke Round 2's exact match (bundle 4)
        assert os.path.exists(p), p
        lines.append(p + (' :: ' + r if r else ''))
        if note: notes[str(i)] = note
    if dry:
        for l in lines:
            p, _, r = l.partition(' :: ')
            if r:
                spans = [s.split('-') for s in r.split(',')]
                src = open(p).read().split('\n')
                c = sum(len('\n'.join(src[int(s[0]) - 1:int(s[-1])])) for s in spans)
            else:
                c = os.path.getsize(p)
            print(f'{c:>8}  {os.path.basename(p)} {r}')
        return
    list_name = f'.t8_required_03.1_Bundle_{n}.txt'
    open(PASS + list_name, 'w').write('\n'.join(lines) + '\n')
    task = (TASK.replace('{{BUNDLE_NO}}', str(n)).replace('{{BUNDLE_TITLE}}', b['title']).replace('{{ROWS}}', b['rows'])
            .replace('{{NOTES}}', ('**Orchestrator note:** ' + b['notes']) if b['notes'] else ''))
    spec = dict(date='2026-12-01', parts=os.path.join(HERE, 'brief_parts_step3.json'),
                unit_title=f'Step 3, Stage 3A, bundle {n}: {b["title"]}', list_name=list_name, notes=notes, task=task,
                handback_counts=COUNTS, writes=PASS + f'03.1_Step3_Bundle_{n}.md')
    sp = os.path.join(HERE, f'spec_bundle{n}.json'); json.dump(spec, open(sp, 'w'), indent=1)
    out = os.path.join(HERE, f'T8_brief_03.1_Step3_Bundle_{n}.md')
    subprocess.run([sys.executable, os.path.join(TOOLS, 'make_brief_v4.py'), sp, out], check=True)


if __name__ == '__main__':
    main()
