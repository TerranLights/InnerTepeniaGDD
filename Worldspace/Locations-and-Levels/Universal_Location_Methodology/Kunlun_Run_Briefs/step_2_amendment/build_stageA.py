#!/usr/bin/env python3
"""Build the Stage A (G7 unit) reading lists, specs and frozen briefs for Kunlun's Step 2 amendment (DEC-1149, DEC-1205 (a)).
usage: build_stageA.py <unit> [<unit> ...]     unit = Kunlun | Kunlun_K01 .. Kunlun_K16
Writes, per unit: the list  <pass>/.t8_required_02.1_G7_<unit>.txt
                  the spec  step_2_amendment/spec_<unit>.json
                  the brief step_2_amendment/T8_brief_02.1_G7_<unit>.md  (via tools/make_brief_v3.py)
A K-unit's research files must both exist (both rounds done); a third round file (R3, a gap-fill) is added if present.
Every listed path is checked to exist; the script stops on any missing path."""
import json, os, re, subprocess, sys

ROOT = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/'
ULM = ROOT + 'Worldspace/Locations-and-Levels/Universal_Location_Methodology/'
CITIES = ROOT + 'Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/'
PASS = CITIES + 'City_Development_Passes/Mirny_Subnet/Kunlun/'
RL = CITIES + 'Research_Logs/'
INP = ROOT + 'Reference/Real-World/Inspiration_Place_Research/inputs/'
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '2026-11-30'

TASK = """## 3 · The task — write one research unit's G7 profile for Kunlun's Step 2 amendment — the real content, not a description of it
**What this piece is.** Kunlun's spine (entry 3, `02_Spine.md`) profiled G7, the real-world inspiration generator, **provisionally**, from
the official picks' names and notes only (its §1.4, rows 24–27, and its list (a)–(g) of what a fuller G7 could move). Every pick on the
whole list has now been researched in two rounds (`DR-144`, `DR-146`). The list is too large for one reader, so the amendment runs in two
stages (`DEC-1205`, PROVISIONAL (a)): **this piece is Stage A for ONE research unit, UNIT_LABEL** (entry 4 lists its picks and each pick's
"claim to test"; entries 5 onward are its research rounds). Stage B later reads every unit's profile beside the spine and writes the
amendment itself. **The spine is not rewritten; you change no file but your own output.**

**Read** the runbook's Step 2 and Step 3 items 3.3–3.5 (entry 1); the generator file's stack, G7, capability-frame and rule-of-three /
both-are-true sections (entry 2); the spine (entry 3) in full; the unit's input (entry 4); every research round in full (entries 5 onward);
and rulings `DR-147` to `DR-149` (entry LAST_ENTRY: the labor figure, the early humans, and the reserve on how these robots handle death).
**Do not research** (no web search, no fetch): the rounds are your evidence.

**How to profile.** Under `DR-138` item 2 (§4 item 11) every pick may be drawn on as a generator, **each adjusted to this place's own
geology, geography, culture and practical use; some may not apply at all.** For every pick, ask what it would contribute to each of the
four quadrants of Kunlun's capability frame (`02` §3: STRENGTH, DEFICIT, STANDING COST, GRUDGING TOLERANCE), **as a statement about
Kunlun, adjusted to Kunlun** (a robot-only city at its height, Census I; its physics, function, founding and network as the spine states
them), with the research lines that ground it. The source is not a specification (`00_RUNBOOK.md` Step 3.4): a pick may give one mechanism
and diverge everywhere else, and divergence stated is stronger than resemblance implied. Name a **transcription** (a costumed copy of the
real place) or a **vivid detail that does not follow** (Step 3.5) where you see one, and do not carry it. Tiers are the developer's and
decide only how prominently a pick figures, never how thoroughly it is read; you are not given them and do not judge them.

**Names.** The real-world inspiration places, their people and institutions are named freely: they are the picks. A real-world station
or place in the research whose name is also the name of a Tepenian location is named only as the real-world place, marked "(real-world)",
and nothing about any Tepenian location is carried. Never compare Kunlun with any Tepenian city (§2). A real site's builder or operator is
a coordinate only (`DR-19`).

**The early humans** (`DR-147` item 2, `DR-148`, `DR-149`): where a pick bears on burial, memorials, the dead, or a place closed to a
category of people, say which spine row or ruling it bears on, and **invent no mechanism, rite, layout or monument**: how these robots
handle death, and so the early humans' post-mortem apparatus and any monument, is reserved until after the DCI. A pick may be recorded
as bearing on the reserved question, as a pointer for that later work, never as an answer.

**Your output, after the reading log, has:**
1. **`## Canon opened`** at the head: ✅ each list entry OPENED, with its span · REFUSED and why · n/a and why, with a
   **`Generators used:`** line (G7, citing the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it).
2. **`## Claims tested`**: one row per pick: row number, place, the claim to test (from entry 4), and what the rounds found
   (CONFIRMED / NARROWED / CORRECTED / NOT SETTLED), with the round and lines.
3. **`## G7 by pick and quadrant`**: one table per pick. Rows: STRENGTH, DEFICIT, STANDING COST, GRUDGING TOLERANCE. Columns: the
   contribution to Kunlun, adjusted to Kunlun (or "does not apply here, because …", or "silent in the research"); the research lines it
   rests on (file R<n> and line numbers); the spine row(s) or list item (a)–(g) it bears on, and how (SUPPORTS / ADDS / CONTRADICTS /
   NARROWS); and its third-order consequence for the place ("and what does that cause?" asked three times, LAW 0), where the research
   carries it that far. **Every contribution cites research lines; a contribution with no line is not written.**
4. **`## Convergence inside this unit`**: practices that two or more of this unit's picks share **for the same reason**, each with the
   connection checked from the research (independent, or a shared root, which counts once; `DR-141` item 3). Convergence across units is
   Stage B's, not yours.
5. **`## What the unit could move in the spine`**: against the spine's list (a)–(g) and its rows 24–27, 51–52 (the shape), the named axis
   and the deficit addresses: what this unit's research would move, add or leave standing, each with its grounds. A proposal for Stage B,
   never a rewrite.
6. **`## Cautions`**: transcriptions, vivid details that do not follow, sensitive histories (as the rounds report them), facts the
   rounds left UNVERIFIED that a contribution leans on, and the WANTED documents that would change a contribution.
7. **HANDED FORWARD:** rows handed to Stage B, Step 3 or a later phase, with the target written `| **Step 2 amendment** |`,
   `| **Step 3** |` or `| **Phase N** |`.
8. **Reserved findings** (RF), **requests** (REQ) and **questions for the developer** (Q), each question with a recommended answer;
   number from 1, 101 or 201 by your reader letter."""

HANDBACK = ("the counts of picks profiled, contributions per quadrant, 'does not apply' entries, convergence candidates, spine rows or "
            "items touched, handed-forward rows, reserved findings, requests and questions")


def unit_files(unit):
    if unit == 'Kunlun':
        rounds = [RL + 'Kunlun_Inspiration_Place_Research_R1.md', RL + 'Kunlun_Inspiration_Place_Research_R2.md']
        label = "`Kunlun` (the four official picks)"
    else:
        rounds = [RL + f'{unit}_Inspiration_Place_Research_R{r}.md' for r in (1, 2)]
        r3 = RL + f'{unit}_Inspiration_Place_Research_R3.md'
        if os.path.exists(r3):
            rounds.append(r3)
        for k in (1, 2, 3):  # v2 (2026-11-30): supplied-documents files (developer-obtained documents, read without web research)
            sk = RL + f'{unit}_Inspiration_Place_Research_S{k}.md'
            if os.path.exists(sk):
                rounds.append(sk)
        label = f"`{unit}` (candidate-list rows)"
    return INP + unit + '.md', rounds, label


def build(unit):
    inp, rounds, label = unit_files(unit)
    lst = [ULM + '00_RUNBOOK.md :: 2540-2568,2614-2624',
           ULM + '02_Generators_Capability_and_Symbols.md :: 106-124,240-309,357-424,571-636',
           PASS + '02_Spine.md',
           inp] + rounds + [ULM + 'DEVELOPER_RULINGS_LOG.md :: 2095-2121']
    for l in lst:
        p = l.split(' :: ')[0]
        if not os.path.exists(p):
            sys.exit(f'MISSING: {p}')
    name = f'.t8_required_02.1_G7_{unit}.txt'
    open(PASS + name, 'w').write('\n'.join(lst) + '\n')
    n = len(lst)
    notes = {'1': "the runbook's Step 2 and Step 3 items 3.3 to 3.5", '2': "the generator stack, G7, the four-quadrant capability frame, the rule of three and the both-are-true test",
             '3': "Kunlun's spine, the step this piece amends; it is not rewritten", '4': "the unit's input file: its picks and each pick's claim to test (unverified drafting guesses, not facts)"}
    for i, r in enumerate(rounds, 5):
        m = re.search(r'_(R|S)(\d)\.md$', r)
        notes[str(i)] = (f"research round {m.group(2)} of this unit, real-world facts about its picks" if m.group(1) == 'R' else
                         f"supplied-documents file S{m.group(2)} of this unit: developer-obtained documents read without web research, real-world facts about its picks, cited by page")
    notes[str(n)] = "rulings DR-147 to DR-149 (Kunlun's own: the labor figure, the early humans, the reserve on how these robots handle death)"
    spec = {'date': DATE, 'unit_title': f'Step 2 amendment, Stage A: the G7 profile of research unit {unit}',
            'list_name': name, 'notes': notes,
            'task': TASK.replace('UNIT_LABEL', label).replace('LAST_ENTRY', str(n)),
            'handback_counts': HANDBACK, 'writes': PASS + f'02.1_G7_Unit_{unit}.md'}
    sp = os.path.join(HERE, f'spec_{unit}.json')
    json.dump(spec, open(sp, 'w'), ensure_ascii=False, indent=1)
    out = os.path.join(HERE, f'T8_brief_02.1_G7_{unit}.md')
    r = subprocess.run(['python3', os.path.join(HERE, '..', 'tools', 'make_brief_v3.py'), sp, out], capture_output=True, text=True)
    print(unit, '|', name, n, 'entries |', r.stdout.strip(), r.stderr.strip())


if __name__ == '__main__':
    for u in sys.argv[1:]:
        build(u)
