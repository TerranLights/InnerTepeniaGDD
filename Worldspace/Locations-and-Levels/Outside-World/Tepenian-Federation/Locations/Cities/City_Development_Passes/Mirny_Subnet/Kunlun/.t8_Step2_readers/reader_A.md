# Reader A — Kunlun ULM Step 2 (the spine: Phase 1, constraint and capability)

**Status: PROPOSED; not declared complete.** Every finding below is Proposed; every recommended answer is PROVISIONAL until
the developer rules. Reader A numbers every series from 1.

## 0 · Reading log

- Brief read in full (`T8_brief_Step2.md`, 137 lines). Output file created first, with Write.
- List file `.t8_required_02_Step2.txt` read with Read: 14 entries; `wc -l` gives 14 (the Read display showed an empty line 15,
  the phantom final line). **The brief and the list agree** on all 14 entries and every span.
- The graph hook fired on most Reads (one notice called itself MANDATORY). Disregarded under `DR-145` item 2, with `DR-6`, as
  the brief's standing line 3 directs. No graph tool, no `grep`, no `awk` was used on any file; `wc -l` and `sed -n 'Np'` only,
  inside admitted ranges, to check counts and positional lines.
- Entry 1, runbook 2540–2568, one Read (offset 2540, limit 29). 29 lines. First line 2540 "# Step 2 — Build the spine";
  middle (15th) line 2554 "   > once on the full one.* **1.** The shape…" (confirmed by `sed -n`; the Read display had
  suggested the line before it); last line 2568 blank (confirmed by `sed -n`).
- Entry 2, `02_Generators_Capability_and_Symbols.md`, whole. `wc -l` 806. First "# Generators, the Capability Frame…";
  middle (403rd) line 403 blank (confirmed); last line 806 "> 📎 **Derivation Mechanisms (line added…".
- Entry 3, phase spine 321–400, one Read (offset 321, limit 80). 80 lines. First "# PHASE 1 — CONSTRAINT & CAPABILITY…";
  middle (40th) line 360 blank (confirmed); last line 400 blank (confirmed). The MUST OPEN block (L326–352) was opened before
  any writing.
- Entry 4, the spec, whole. `wc -l` 261. First "# Kunlun"; middle (131st) "| Jun | −56.9 | −79 |…"; last L261 "- **Vosora
  Lashár Tanslock's connection…". Used only through the contract's dispositions (entry 5 §5).
- Entry 5, the Step −1 contract, whole, in three contiguous Reads (1–315, 316–485, 486–661; the tool's size cap; no line
  skipped). `wc -l` 660. First "# Kunlun — ULM Step −1…"; middle (330th) "| L100–L103 | ADMITTED | G2 | Mean −54 °C…"; last
  L660 "| Effective altitude (L91, L150) |…" (the display's line 661 was the phantom line).
- Entry 6, the frame, whole, two contiguous Reads (1–458, 459–771). `wc -l` 770. First "# Kunlun — ULM Step 0: the frame";
  middle (385th) blank (confirmed); last L770 "*The readers' PROOF blocks are not copied here…".
- Entry 7, Step 1, whole, two contiguous Reads (1–321, 322–491). `wc -l` 490. First "# Kunlun — ULM Step 1: the audit…";
  middle (245th) "  a founder on the Register's geography basis…" (wrapped list item; confirmed by `sed -n`); last L490 "stand in
  the readers' own files.".
- Entry 8, the universe repo's locations README, whole. `wc -l` 31. First "# Locations"; middle (16th) blank (confirmed); last
  L31 "- **Standing rule for any future location file:**…".
- Entry 9, the energy-grid rationale, whole. `wc -l` 145. First "# Why "Just Fix the Energy Grid"…"; middle (73rd)
  "infrastructure could replace."; last L145 "- **Climax (The Great Blackout):**…". Read to the end; no line names the city or
  the airport outpost.
- Entry 10, the READER climate file, whole. `wc -l` 17. First "# Climate Reference: Kunlun"; middle (9th) "**Rebuilt:**
  2026-10-21…"; last L17 "_Source: BAS READER…".
- Entry 11, the airstrip list, two Reads (offset 1 limit 12; offset 31 limit 1). 13 lines. First L1 "# … Stations With
  Functional Airstrips…"; middle (7th) L7 "---"; last L31, the city's skiway row. Background only.
- Entry 12, the industry sheet, four Reads (1–12; 241–248; 286; 340–361). 43 lines. First L1 "# Per-City Three-Tier Run — THE
  CALCULATION SHEET…"; middle (22nd) L340 "### ⚠ 4. How much of this is canon…"; last L361 blank (confirmed). Status header
  (L1–12) read first, as the brief asks.
- Entry 13, the picks file, two Reads (1–21; 96–101). 27 lines. First L1 "## Identifying Real Cities…"; middle (14th) L14
  ">"; last L101 "- Massachusetts Institute of Technology (MIT) [SECONDARY]…".
- Entry 14, the datasheet, whole. `wc -l` 46. First "# Kunlun — Datasheet · Step 1, Step 2 & Phase 1…"; middle (23rd) "|
  Climate — precipitation regime |…"; last L46 "run.".
- Every PROOF field below was compared read-only against the `sed -n` output before hand-back.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568 (29 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | FULL, 1–806 | ✅ OPENED |
| 3 | `Universal_Location_Methodology/03_The_Phase_Spine.md` | 321–400 (80 lines) | ✅ OPENED, one Read |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261, read only through the contract's §5 | ✅ OPENED |
| 5 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED (three contiguous Reads) |
| 6 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED (two contiguous Reads) |
| 7 | `…/Kunlun/01_Inherited.md` | FULL, 1–490 | ✅ OPENED (two contiguous Reads) |
| 8 | `TepenianUniverseTimeline/Worldspace/Locations/README.md` | FULL, 1–31 | ✅ OPENED |
| 9 | `Worldspace/Energy_Grid_Failure_Rationale.md` | FULL, 1–145 | ✅ OPENED |
| 10 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 11 | `Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md` | 1–12, 31 (13 lines) | ✅ OPENED, one Read per span; background only |
| 12 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 1–12, 241–248, 286, 340–361 (43 lines) | ✅ OPENED, one Read per span |
| 13 | `Cities/Inspirational-Influences.md` | 1–21, 96–101 (27 lines) | ✅ OPENED, one Read per span |
| 14 | `…/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 (DRAFT, Tier C, citation-only) | ✅ OPENED |

**Phase 1's MUST OPEN addresses** (phase spine L329–340), one line each:
- ✅ **U — Location canon** (`…/TepenianUniverseTimeline/Worldspace/Locations/`): OPENED through its README (entry 8). It names
  the city once, in the Mirny subnet's member list (L20; the line names other locations, which are not used), and carries the
  standing rule that a city's real-world founding nation is a GPS fact only (L31). **Result: membership corroborated; no
  capability fact.** The folder's other files are not on this list and were not opened; the datasheet's count of them (DS L14)
  is not checkable here.
- ✅ **P — `Specs/`, with its `Access type:` token**: OPENED (entry 4), through the contract's dispositions. `Access type: ON`
  (L23), a label whose meaning no admitted line gives (contract REQ-11).
- ✅ **P — `Energy_Grid_Failure_Rationale.md`**: OPENED, read whole. **Opened and empty for this city:** no line names the city
  or its airport outpost. Entry #11 (L55–115) describes the national tower (by role) as a continent-scale regulating flywheel
  for the whole grid (L61–73) and the loss that followed its destruction; the spec cites #11 for the outpost's power (L205), and
  #11 does not mention the outpost. Every other section is the game's post-war present in another location (not used). One
  national line is used, as national canon only: robots "need stable, high-density siligel-compatible power" (L42; the line's
  setting is another location's grid, not carried).
- ✅ **CLIMATE** (`…/Climate Data/READER/`): OPENED (entry 10). The station record is filed under the city's name; the monthly
  means match the spec's measured column, and the annual mean is −53.9 °C (L8, L15).
- ✅ **Stations** (`…/Real-World/Stations/`): OPENED at the two admitted spans (entry 11). A skiway on ice at the real site (L31),
  with the file's own caveat that it must be verified (L5). **The operator column is a coordinate only (`DR-19`), not
  reproduced.**
- ✅ **`16_Per_City_Three_Tier_Run.md` Half B — the `G3` figures**: OPENED at its four spans (entry 12), status header first.
  The city's row (L286), tagged **[DoI derivation]** wherever used: difficulty 2.70; workforce 148,497; baseline 30.2%;
  national mandate 0.0%; free 69.8%; src "–", which L244–245 define as "no national mandate".
- **REFUSED:** nothing on the list. **n/a:** none of the six addresses.

**Generators used:** G2 (contract §4 row, L245) · G3 (L246) · G4 (L247) as the three independent anchors, per the frame's
selection (frame L142–143) · G7, provisional, from the official picks only (contract L250; brief §3; `DR-138` item 2) · G5 (L248)
and G8 (L251) in support, G8 counted zero (item 27) · G6 absent, "none is sited here" (L249) · G1 deferred, not opened (L244;
`DR-8`). The contract's row for the profile itself is row 49 (contract L226), "PRODUCED · Proposed"; for the generator table,
row 7 (L184).

**Exposure and quarantine notes.** No symbol token was on this list. Lines in listed files that name other locations (the spec,
the README's subnet lists, the energy file's sections, the industry sheet's header and its H-list at L352–356, including a role
line at L353 that belongs to another location) were read as method or national canon only and are not carried. The national
tower is referred to by its role only. The real station's operator appears in entries 4, 10, 11 and 14 and is never used as a
cause. Brief §4 item 13 (the treaty draft) was not needed; no treaty article is used.

---

## 1 · The generators, each to a full four-quadrant profile, separately

**How the sources are tagged.** Spec lines are cited by their spec number and are used only as the contract admits them. **(frame)**
or **(Step 1)** marks this pass's own Proposed outputs, never inherited canon. **[DoI derivation]** marks the industry sheet's
project-internal figures (entry 12). **Provisional** marks G7 and anything resting on a frame reading the developer has not yet
ruled. The national robot physiology reaches this step only through the frame: altitude does not bind a robot's body; cold binds
it as preparation, energy cost and a threshold hazard, never as a gate (frame G0-5, L317, Proposed, frame Q-5); and every
resident stops for overnight recharging (frame AS-9, L536–539, which the frame marks Determined, "not provisional"). The write
rule holds throughout: **a robot left in the cold can die; never how or below what temperature** (frame L451).

**Independence.** G2 (the physical record) stands on nothing else. G4 (the Register's row, the inheritance rulings `DR-24` to
`DR-26`, `DR-85`) is independent of G2 and of G3. G3 is independent of G4, but its astronomy and its relay rest partly on G2,
since both use the dome's thin, stable air (L173), so an agreement between G2 and G3 about *seeing* counts once; G3's
parent-need half, its archive, and its industry row do not rest on G2. G7 at names-only shares G3's root (astronomy,
instruments) except for two developer notes (item 21; item 20). G5 is partly independent (the highway's route) and partly
downstream of G2 and G3 (the orbital reach). G8 is wholly constructed from the others (item 27).

### G2 — Physical and environmental constraint (anchor)

*Inputs: spec L20, L25 (altitude clause), L89 and L91 (physical clauses), L99–104 (admitted parts), L108–111 (L110–111
design-grade), L114 (admitted part), L117–120, L126–137 (measured columns), L150, L151 and L153 (admitted parts), L214, all as
contract L245 and §5 admit them; READER L8, L15 (entry 10); the frame's physiology reading above.*

**1 · STRENGTH — the site keeps whatever is set down on it.** Winds of 3–5 m/s on a wind minimum (L103); snow that is "a deposit,
not weather", most of which lands and stays (L108–111; the regime is admitted, the ~90% figure design-grade, contract RF-13); no
whiteout under a clear sky (L114); some of the oldest ice on Earth (L214); still, cold, dry air (L89, L151, L153); and a cold
that the spec itself ties to the archive's quality "by temperature" (L5–7; the ranking clause is not used).
- *And what does that cause?* (1) Nothing on the site is moved by weather: the air carries nothing off, and the snow does not
  drift away. (2) So whatever is placed here (a seed, a core, an instrument's line of sight) stays as it was placed; the
  place's default state is preservation. (3) So what others route to it is whatever must be kept unchanged: the nation keeps
  one of its two deep seed archives here (L5).
- *What it does not notice it is good at:* honesty of record. "When visibility closes, something is actually falling" (L114):
  the sky does not misreport itself.

**2 · STRENGTH — the altitude costs the residents nothing.** At ~4,093 m (L25) altitude does not bind a robot's body (frame
G0-5), while it bars every human (L91). *Provisional on frame Q-5.* The site is therefore open to exactly one population, at no
bodily cost to it.

**3 · DEFICIT — the sky withholds the day's edges.** Polar night runs ~Apr 18 → Aug 26 (~131 days) and the midnight sun ~Oct 17
→ Feb 26 (~133 days) (L117–118). **By hand: 131 + 133 = 264 days of 365 (72.3%) with no sunrise and no sunset; only ~101 days
(Feb 27 – Apr 17, 50 days; Aug 27 – Oct 16, 51 days) have both.**
- (1) For most of the year the sky sets no rhythm at all. (2) Every resident stops for overnight recharging (frame AS-9), and
  here that night cannot be read from the light; for 264 days a year **the city's night is kept by the clock, an agreement
  rather than a sky.** (3) A night held by agreement can be held differently by different people (the relay, the observing
  work; items 12, 28), and the place itself never settles the difference. *Who keeps the clock is an Order question, not
  answered here.*

**4 · DEFICIT — the site withholds human presence, absolutely.** Altitude and cold together would kill a human, "where a robot is
unaffected" (L91, L191; brief §4 item 2). Whatever the city's people share with humans (colleagues, contacts, any partner) is
shared outside its bounds or not at all (Step 1 RF-3, not adopted; who travels to meet whom is not written, Step 1 Q-4).

**5 · DEFICIT — the site withholds removal.** No wind to carry anything away; snow that stays (L103, L108, L114).
- (1) Anything to be removed must be removed by someone. (2) Clearing is always deliberate work, so on this site nothing is lost
  by accident and nothing is let go without somebody deciding to. (3) **Its characteristic failure is accumulation,** and it is
  the same property as item 1 read on a different object (§5.3): the place that keeps everything cannot shed anything by
  itself.

**6 · STANDING COST — warmth and rest for 148,497 residents.** Mean about −54 °C (L100); monthly means from −34.9 to −64.2 °C
(READER L15; L126–137, measured column); ~131 sunless days (L117). Cold costs a resident energy (warmth costs siligel) and is a
threshold hazard (frame G0-5, Proposed); the frame records capacity loss when recharging below freezing (frame G0-5, summarizing
a companion file not on this list).
- **02 §3.1's three questions.** *The maintenance that never ends:* every rest must be taken warm, so every resident's every
  rest is paid for in heat; the task regenerates each night. *Who pays, and is it visible:* everyone, by resting, so it is
  distributed and invisible: nobody can name it as their work. *What fails first if it lapses for a week:* rest itself, and
  past the threshold the resident (write rule above).
- **The supply that pays it is unwritten** (contract REQ-18; frame AS-6 states the demand only, and the spine does not rest on
  it). This is the spine's largest cost with no source (REQ-3).

**7 · STANDING COST — burial by deposit.** About 18 mm water equivalent lands and stays each year (L110–111, design-grade). Every
surface the city keeps clear must be cleared, without end. Who pays is not written. Its size waits for Step 3 to set the
coefficient's basis (contract REQ-14).

**8 · GRUDGING TOLERANCE — stillness outdoors.** The air is still; a resident cannot afford to be. A robot in the cold is "safer
moving than resting" and loses capacity recharging below freezing (frame G0-5's summary of a companion file; Proposed, not
adopted; frame REQ-4).
- Nobody forbids standing still outside; the place simply charges for it. (1) Residents outdoors keep moving or go in.
  (2) **The place's own virtue, stillness, is the one thing its people may not practice in the open.** (3) Who does it anyway:
  whoever's work is outdoors and slow (an instrument, a long observation, the drill site). The cost lands on them and reads as
  a feature of the job rather than a cost, which is 02 §3.2's stronger answer and so the likelier shadow. *Provisional on frame
  Q-5.*

*G2 by quadrant: STRENGTH 1, 2 · DEFICIT 3, 4, 5 · STANDING COST 6, 7 · GRUDGING TOLERANCE 8.*

### G3 — Function and purpose (anchor)

*Inputs: spec L3, L5, L9, L13 ("The seeds are one more catalog."), L173, L201, L203, L213–214, L258 (capability clause), as
contract L246 admits them; brief §4 item 5; entry 12 L244–245, L286 [DoI derivation]. The archive's reason is tagged possibly
self-originated and is used as corroboration only (contract RF-11).*

**9 · THE SPLIT (02 §3, G3's first move): what the place is for on its own terms, against what its parent needs from it.**
- **On its own terms:** astronomy first; a communications relay to orbital structures second (L173); ice-core science (L201,
  L214); the observatory program as its main scientific output (L201); keeping the archive as a catalog (L9, L13).
- **What the parent needs** (contract L246): the orbital contact (L173, L258) and the archive (L5) are national needs; the
  region takes the chambers (L203); no other admitted line. **[DoI derivation]** The industry sheet attaches **no national
  labor mandate** to the city (L286: MAND 0.0%, src "–"; L244–245), counts its whole population as workforce (148,497) and
  gives 69.8% of it as the free tier.
- **The divergence is the generator** (02 L200–202). The city's *first* purpose, astronomy, has no admitted parent need; the
  parent's admitted needs fall on its *second* purpose and on the archive; and the parent attaches no labor mandate to either.
  (1) The city understands itself first as an observatory; the nation needs it as a relay and a vault. (2) So the work the
  city ranks first is the work nobody above it asks for, and the work the nation needs is the work the city ranks second.
  (3) **And the nation's need is met, if it is met, from time the industry sheet counts as the city's own:** a permanent,
  blameless, low-grade divergence, with no one at fault and no mandate to point to. *The datasheet copies a different
  "mandated" figure from a section not on this list (RF-2, Q-1); this reading holds for the national mandate only.*

**10 · STRENGTH — observing, recording and making contact upward.** Astronomy, ice-core science and a relay to orbital structures
(L173, L201, L213–214, L258, capability stated flatly); engineers able to establish and staff a manufacturing outpost jointly with
the one neighbor on the highway (L203).
- *What it does not notice it is good at:* **every product of its work is a record or a link** (data, cores, a catalog, contact,
  and chambers that leave for the region), something that is kept or passed on, never something consumed.

**11 · DEFICIT — its work produces nothing it runs on.** The economy is "whatever the extreme altitude and isolation could
support in terms of self-sufficiency" (L201). None of the function's outputs (item 10) is warmth, power, or a robot's supply.
- (1) The city can excel at its work and still be unable to keep itself. (2) So the work's success tells the city nothing about
  its survival, and its survival tells it nothing about its work. (3) The two ledgers never meet inside the city: **a good
  observing year and a hard supply year can be the same year,** and nothing in the function will register the second.

**12 · STANDING COST — contact must be kept.** A relay is a relay only while it holds contact (L173, L258).
- (1) The cost regenerates every hour. (2) Unlike item 6, it is carried by the people who run it: a named work, visible. (3) In
  a population that stops for overnight recharging (frame AS-9), keeping contact through every clock-kept night (item 3) means
  someone is not resting when the city rests: **the relay is the one function written for the city that may break its shared
  night.** *Whether the relay needs continuous attention is not written (REQ-6, Q-2); provisional.*

**13 · STANDING COST — the catalog regenerates.** "The seeds are one more catalog" (L13); the cores are a record (L214); the
observing program is the main output (L201). A catalog is the textbook category of task that regenerates when finished (02
§3.1, question 1). **But the archive's keeping is done by the cold, free (item 1); only the cataloging costs.**

**14 · GRUDGING TOLERANCE — living outside the function.** Arrivals were drawn by the function (L179, a pull; no refusal
written, Step 1 row 74). A resident whose work the function does not need is not forbidden; she simply has no written place
(Step 1 RF-6). The cost is most likely read as her own choice, not as the city's shape: 02 §3.2's stronger answer, and a shadow
with no author. *Provisional; the place for such residents stays reserved (Step 1 Q-9).*

*G3 by quadrant: STRENGTH 10 · DEFICIT 11 · STANDING COST 12, 13 · GRUDGING TOLERANCE 14 (and the split, item 9).*

### G4 — Founding condition (anchor)

*Inputs: Register L64 as Step 1 rows 15–16 carry it; rulings L626–627, L631–632, L645–646, L661–663 as Step 1 rows 26–30
carry them; spec L169, L179 (admitted parts); brief §4 items 1, 4, 5. Founders come only from the Register; the real station's
operator is never a cause (`DR-19`).*

**15 · STRENGTH — begun with a working instrument set and a dataset, and begun already connected.** The founders took up the
station's infrastructure, records, research, equipment and techniques as the city's own (Step 1 row 27). The founding wave was
launched from the one neighbor on the highway, via Hwy 37 (Step 1 row 16), and the city was set up in part through a joint
agreement (`DR-85`; brief §4 item 4). *What it does not notice:* **its oldest records are older than the city.**

**16 · DEFICIT — without the practice.** No tradition crossed the gap; a tradition passes person to person, and no one carried it
(Step 1 row 28; `DR-25`). The observing program is the city's own, begun with the city (Step 1 RF-5).
- (1) The founders had the instruments and the data, and no one who had ever done the work. (2) So the city's inherited records
  are older than every practice it has; residents *read* them and can never *remember* making them. (3) Robots live for
  centuries (frame RF-4, reserved), so **the city's own practices may all lie inside living memory, while its inherited record
  lies wholly outside it.**
- **Its characteristic failure is what the deficit was supposed to prevent** (02 §3, the DEFICIT row). The gap rule exists to
  stop a continuity claim; the characteristic failure is claiming a lineage, treating records as an inherited practice. **The
  spec's own wording commits it** ("astronomy/comms-heritage population", L11; "space-heritage nations", L179; Step 1 RF-2)
  (RF-3).

**17 · STANDING COST — keeping the inheritance usable.** Infrastructure outlasts its founders "provided it's maintained, or at
least not-degraded" (rulings L626–627, through Step 1 row 27 and row 71). The founding capital is conditional on upkeep that
never ends. Who pays is not written, and the state of the infrastructure at settlement is not written (Step 1 REQ-4).

**18 · GRUDGING TOLERANCE — silent.** No admitted line writes a founding-born cost that is permitted but punished. "Under what
constraint" stays open (contract L247: L179 against L91), and the joint agreement's terms are unwritten (Step 1 RF-4). **A null
from an available generator is data** (02 §5.1).

*G4 by quadrant: STRENGTH 15 · DEFICIT 16 · STANDING COST 17 · GRUDGING TOLERANCE silent (18).*

### G7 — Real-world inspiration (PROVISIONAL: the official picks only, as names and the developer's notes)

*Inputs: entry 13 L3–7 (picks are judged on structural and thematic parallel: local industry, economy, arts and music scene,
work/life culture) and L97–101 (the city's four picks). No research; nothing recalled about what the picks are is used (LAW 0-R:
a recalled fact is a guess). The candidate list is not on this list. Under `DR-138` item 2 the picks are a full generator; this
profile is a placeholder for the amendment piece that profiles the whole list once it is researched (REQ-4). The picks are named
only as G7 sources, as entry 13 gives them: pick 1, NOIRLab [PRIMARY]; pick 2, the two mountain observatories named at L99
[PRIMARY]; pick 3, CHEXS/CHESS [SECONDARY]; pick 4, MIT [SECONDARY].*

**19 · STRENGTH (provisional) — precision kept where conditions are worst.** The developer's note on pick 2: "precision
astronomical instrumentation operating in extreme, remote high-altitude environments" (L99). Pick 4 adds research and engineering
capacity (L101).

**20 · DEFICIT (provisional) — the parallel leaves out the teaching body.** The note on pick 4, "though Kunlun is not a
'university' setting" (L101), takes the research and engineering and excludes the university side. So G7 supplies no institution
through which the next practitioners are formed. *This is a statement about the parallel, never a claim that the city has no
learning.*

**21 · STANDING COST (provisional) — the work held under an authority above the place.** Picks 1 and 3 carry the same note,
"(under authority of the NSF)" (L98, L100). The parallel places the work under a national science authority: a standing relation
that has to be kept up. What keeping it costs is Step 3's to find.

**22 · GRUDGING TOLERANCE — silent at names-only.**

**Which parts of the spine a fuller G7 could move:**
- **(a) The grudging-tolerance quadrant**, silent in G4, G5 and G7: the picks' work/life culture (the picks file's own criteria,
  L3–6) is the likeliest source of a permitted-but-punished practice.
- **(b) Item 20's address:** where a research-and-instrument community forms its next practitioners.
- **(c) Item 9's divergence:** if the "under authority" parallel holds, the observatory itself answers to the nation, and the
  own-terms / parent-need split moves.
- **(d) The named axis's cost side:** whether keeping instruments in an extreme site is a named, visible trade or a distributed
  one.
- **(e) The shared-root check:** picks 1 and 3 carry the same authority note; whether any picks share a root is Step 3's to
  establish, and places sharing a root count once (`DR-141` item 3; brief §4 item 15).
- **(f) The shape:** G7 at names-only adds one entry to three quadrants and none to the thinnest; a researched G7 is the
  generator most able to change the shape (02 §2: highest surprise).

*G7 by quadrant (provisional): STRENGTH 19 · DEFICIT 20 · STANDING COST 21 · GRUDGING TOLERANCE silent (22).*

### G5 — Network position (support; PARTIAL)

*Inputs: spec L22–24, L173, L203, L205 (first clause), L258 (route and capability clauses); entry 9 L61–73; entry 11 L5, L31
(background only).*

**23 · STRENGTH — reach upward and along.** Contact with orbital structures (L173, L258); a place on Hwy 37 between two direct
neighbors, one reached through the Mountain Pass Airport waypoint (L24); the outpost there, shared with the one neighbor on the
highway (L203). *Background only:* the real site carries a skiway on ice (entry 11 L31), on a list its compiler says to verify
(L5); admissible later only as inherited infrastructure, after Step 3 verifies it (frame RF-25) (RF-6).

**24 · DEFICIT — membership without the subnet's road.** The city is in the Mirny subnet (L22), but ~1,200 km+ from the subnet's
nearest coastal city, which its highway does not reach (L24; Step 1 RF-9).

**25 · STANDING COST — the outpost stood last in line for power.** It ran on "residual overflow" from the national tower's
continent-wide regulated grid (L205, first clause; Step 1 RF-8; provisional on contract Q-6). Entry 9 confirms what that grid
was: regulated as one system by the national tower (L61–73, by role). It does not mention the outpost (RF-4).

**26 · GRUDGING TOLERANCE — silent.** Volume (what moves, how much) is missing (contract REQ-12).

*Direction and volume (02 §G5):* the city sends out what it makes (contact upward; chambers to the region, L203). **What it
receives, from where and how much, is not written on any admitted line.**

### G8 — Demographic composition (support; counted zero)

**27 · G8 carries no signal independent of the three anchors at this step.** Robot-only stands on a ruling (brief §4 item 1;
Register) and on physics (L91, item 4). The top tier and the founding wave stand on G4 and `DR-85`. Who else is represented stands
on G3's selection rule (contract RF-3). Profiled for completeness, counted zero:
- *Strength:* one body to build for. Every resident shares the national robot needs, and robots "need stable, high-density
  siligel-compatible power" (entry 9 L42, a national statement; its setting is not carried). The city's supply serves a single
  energy profile.
- *Deficit:* no human half (frame property 4). The national practices framed as a robot–human pairing have no co-present form
  here (frame RF-12, not adopted).
- *Standing cost:* holding a population that came by choice; "a population assembled by attraction is a population that has
  already demonstrated willingness to move" (02 L352–353).
- *Grudging tolerance:* a resident's bond with a human. No admitted line says any resident has one (frame SP-2); reserved (frame
  RF-11).

---

## 2 · The comparison

**The table** (02 §5.1 step 4: one row per quadrant, one column per generator; each cell marked).

| Quadrant | G2 | G3 | G4 | G7 (provisional) | G5 (support) |
|---|---|---|---|---|---|
| STRENGTH | keeps what is set down; altitude free (1, 2) — **agree** | records and links (10) — **agree** | inherited records and instruments (15) — **agree** | precision in the worst conditions (19) — **agree** (shares G3's root) | reach up and along (23) — agree |
| DEFICIT | no day's edges; no humans; no removal (3, 4, 5) — **conflict** with G3 on 3 | produces nothing it runs on (11) — **agree** (renewal) | without the practice (16) — **agree** (renewal) | no teaching body (20) — **agree** (renewal) | no road to its own coast (24) — silent on renewal |
| STANDING COST | warmth and rest; burial (6, 7) — **agree** | contact; the catalog (12, 13) — **agree** | upkeep of the inheritance (17) — **agree** | the authority relation (21) — agree | outpost last in line (25) — agree |
| GRUDGING TOLERANCE | stillness outdoors (8) — **conflict** with G2's own strength | living outside the function (14) | **silent** (18) | **silent** (22) | **silent** (26) |

### Agreements (grounding)

**28 · Agreement A — the place keeps.** G2 (item 1: weather moves nothing; cold keeps), G3 (item 10: every product is a record or
a link; item 13: the catalog), G4 (item 15: begun with records older than the city). Independent roots: physics, purpose and
founding rulings. G2 and G3 agree on *seeing* through one root (the air, L173), which counts once; they agree on *keeping*
(archive, cores, snow) through separate roots. **Build hard on it.**

**29 · Agreement B — a standing cost in every anchor, and none of them is the function.** G2 (warmth and rest; burial), G3 (the
relay's continuity; the catalog), G4 (upkeep of the inheritance). Phase 1's failure mode, filling the cost quadrant with function,
is checked: each entry is what must be paid *regardless* of the work's success (02 §3.1).

**30 · Agreement C — every deficit that is not physical concerns renewal.** G3 (the work makes nothing the city runs on), G4 (the
practice was not handed down), G7 provisional (no teaching body), G8 (a population held by attraction, no written renewal),
with Step 1's one-sided rows on the same side: the archive is written only from the deposit side (Step 1 row 75, RF-7) and the
pull only from the arrival side (row 74). **The place takes in and keeps; what renews it is not in it, or is not written.**

### Conflicts (each run through the both-are-true test, 02 §5.3)

**31 · Conflict 1 — the cold: free for the record, charged to the keeper.** G3's archive and G2's item 1 say the cold keeps the
seeds and the ice for nothing; G2's item 6 says the cold charges every resident for every rest. *Single property:* the site's
cold. *Different objects:* what is kept, and who keeps it. **Both stand.** The archive's keeping costs nothing; only its
cataloging costs (item 13).

**32 · Conflict 2 — the dark: a deficit for the residents, a working condition for the observatory.** G2's item 3 withholds the
day's edges for 264 days; G3's item 10 puts astronomy first, and an optical observatory works in the dark (an inference from the
admitted polar night, L117, and the observatory's use of the stable air, L213; no research). *Single property:* the latitude's
night. *Different objects:* the residents' rhythm and supply, against the instruments' sky. **Both stand.**

**33 · Conflict 3 — stillness: the place's gift, and its punished act.** G2's item 1 (still air) against G2's item 8 (a resident
must not be still outdoors), sharpened by G3's item 12 (the relay may keep someone from resting when the city rests). *Single
property:* the site's calm and cold. *Different objects:* air and instruments, against bodies. **Both stand: the place rewards
stillness in everything except its residents.**

**34 · Conflict 4 — the nation needs the city's second purpose, and mandates nothing.** G3's item 9: national needs (relay,
archive) against no national labor mandate [DoI derivation]. *Single property:* the city does what the nation needs by its own
disposition rather than by an order. *Different scales:* a need at the scale of the nation; a mandate at the scale of the
workforce. **Left flagged as open**, because a section not on this list may mandate the city's own work (RF-2, Q-1); if it does,
the property becomes "the city mandates itself", and the conflict moves inside the city.

**35 · Conflict 5 — the city keeps everything, yet things leave it.** Agreement C (keeps, does not shed) against G5's item 23
(contact relayed up; chambers shipped out). *Different objects:* **the city sends out what it makes and keeps what it is given.**
Both stand, and the resolution sharpens Agreement C.

**36 · Conflict 6 — "heritage".** The composition's selection rule uses the word (L25, L42, L82; G8) against G4's item 16 (no
practice crossed). *Different objects:* census rows, against residents (Step 1 RF-2). Both stand as Step 1 wrote them; the spec's
application of the word to people is G4's characteristic failure (RF-3).

### Shared silences (shape results)

**37 · Silence 1 — grudging tolerance is the thinnest quadrant.** G4, G7 and G5 are silent; G2's entry rests on a Proposed frame
reading (item 8), and G3's entry is the unwritten side of a mechanism, not a written cost (item 14). **Where 02 §3.2 says the
shadow lives is the least written part of the city.** Not filled here.

**38 · Silence 2 — who pays the distributed costs.** No generator names the payer of warmth (item 6), of clearing (item 7), or of
the inheritance's upkeep (item 17).

**39 · Silence 3 — supply and volume.** No generator says where the city's power or a robot's supply comes from, or what moves on
Hwy 37 and how much (contract REQ-12, REQ-18). Every generator is silent on the city's intake of what it runs on.

---

## 3 · The shape — read twice (02 §4.0)

**40 · The two input sets.**
- **Reading W, the withheld-institution set:** G2 and G4 alone, with the national physiology as the frame carries it. The city's
  known institutional particulars (the observatory, the relay, the archive, the drill site, the outpost), the industry row and
  the picks are withheld. Items 1–8 and 15–18.
- **Reading F, the full set:** W plus G3 (items 9–14), G7 provisional (19–22) and G5 (23–26); G8 counted zero.

| Quadrant | Reading W | Reading F (anchors only: G2, G3, G4) | Reading F (with G7 and G5) |
|---|--:|--:|--:|
| STRENGTH | 3 (1, 2, 15) | 4 | 6 |
| DEFICIT | 4 (3, 4, 5, 16) | 5 | 7 |
| STANDING COST | 3 (6, 7, 17) | 5 | 7 |
| GRUDGING TOLERANCE | 1 (8) | 2 | 2 |

**41 · Reading W: NET-NEGATIVE** (deficits 4 against strengths 3), with grudging tolerance thinnest. *"This location reads
net-negative on G2 and G4, with its known institutions withheld."*

**42 · Reading F: COST-DOMINANT, tied with deficit** (standing cost 5 and deficit 5 on the anchors; 7 and 7 with support), with
grudging tolerance thinnest. *"This location reads cost-dominant, tied with deficit, on G2, G3 and G4 plus its known
institutions, the industry row [DoI derivation] and the official picks (provisional)."* The institutions add two costs and one
deficit: **the standing cost is the quadrant the institutions grow.**

**43 · The in-run three-step rule** (runbook L2552–2555; 02 L478–485).
1. **The shape gives the question, shared by both readings.** Both read deficit at or above strength, so the shared question is
   the net-negative one: ***does its function require what it lacks?*** F adds the cost-dominant one: *is this place doing
   anything other than continuing to exist?*
2. **The generator gives the instrument.** In W, the only instruments are physics and founding; the function is withheld. In F,
   the instrument is G3: the function itself, and the industry row.
3. **The instrument gives the consequence, and here the readings separate.**
   - **W:** the question cannot be answered from inside W, because the function is what W withheld. The place reads as a set of
     lacks with no stated reason to bear them; continuing to exist is all W can see.
   - **F: yes, the function requires exactly what the residents lack.** The observatory needs the dark the residents cannot
     read the day by (Conflict 2), the stillness they cannot practice (Conflict 3), and the cold that keeps the archive for nothing
     and charges them for every rest (Conflict 1). **The city's deficits are its function's working conditions, and its residents
     pay, as standing cost, for the conditions their work needs.** On the cost-dominant question: the city does more than
     continue to exist, but **everything it does beyond existing is, on the national scale, unmandated** [DoI derivation; Q-1].

**44 · The divergence between the two readings, on five axes, tense included** (02 L487–491).

| Axis | Reading W | Reading F |
|---|---|---|
| What the cost is | warmth and rest; burial; upkeep of the inheritance (6, 7, 17) | the same, plus holding contact and keeping the catalog (12, 13) |
| Who pays, and is it visible | everyone, by resting; invisible (6) | the people who run the relay and the catalog; a named work, visible (12, 13) |
| What enforces it | physics | nothing at the national scale (no national mandate; Q-1) |
| Failure signal | immediate: a resident's rest fails, and past the threshold the resident | **none:** the record stops growing, and nothing breaks |
| **Tense: where and when the loss happens** | **now, in the night, in a body** | **later, as a gap in the record, found by whoever reads it afterward** |

**45 · What the two readings show set side by side** (02 §4.0 rule 3). The standing cost is two costs of opposite kinds. The
imposed half (warmth) announces its own failure at once; the chosen half (the watch, the catalog) fails by **lapse, not collapse**
(02 §4's cost-absent row, here inside a cost-dominant shape). **And the record already kept cannot be lost by neglect, because
the cold holds it (item 1); only its continuation can.** The city's past is safe without anyone; its present record depends on
work nothing above it orders. 02 §4.0 rule 2 is answered: the standing cost does not fill from one generator class (physics,
founding and function all fill it), and the finding is that **part of it is imposed and part is voluntary.**

---

## 4 · Each deficit's address (02 §4.1, the peer-free half only)

| # | Deficit | Address | Why, and its consequence |
|--:|---|---|---|
| 46 | Item 3: the day's edges | **Nowhere at all** (earned: the latitude, L117–118) | No remedy exists; the rhythm becomes an internal agreement (the clock), which is an Order matter |
| 47 | Item 4: human presence (and item 27's "no human half", the same root, counted once) | **Nowhere at all** (earned: physics, L91) | The remedy for *contact* needs a counterparty outside the city, a peer-required address, not run in-run |
| 48 | Item 5: removal | **Diffuse** (every surface) | Has anyone a reason to formulate it as a problem? Yes: burial is visible. So it is unaddressed, not unspeakable |
| 49 | Item 11: its work makes nothing it runs on | **In the parent** (provisional: the supply's source is unwritten, REQ-3) | Reaching the remedy means admitting the city cannot keep itself, which produces under-reporting (02 L513). Candidate only |
| 50 | Item 16: the practice was not handed down | **Nowhere at all** for the handed-down form (earned: `DR-25`, no one carried it) | The substitute, rediscovery from the records, lives in records the city already holds: a candidate for the Unrecognized Instrument, which runs after the profile, never before (02 §4.2; Step 3) |
| 51 | Item 20: no teaching body (provisional) | **Diffuse** (provisional) | The unspeakable check: if residents arrive already formed (fabrication and immersion, frame AS-10, itself provisional), nobody may ever have had reason to name this as a lack. Candidate only, not adopted |
| 52 | Item 24: no road to its own subnet's coast | **In the parent** (the subnet) | Membership is a label; the working tie runs along the highway instead |

**53 · The count.** **Seven deficits, six firm and one provisional; three address kinds: nowhere at all ×3 (items 46, 47, 50),
diffuse ×2 (48, 51, the second provisional), in the parent ×2 (49 provisional, 52).** *In its own past:* none applies, and no
earlier-state comparison runs in-run. *In a neighbor's present:* not run, because it would need another location's lines.
**Three "nowhere at all" addresses is a count to distrust** (02 L515: "rare, and must be earned"); each is earned on a stated
ground (latitude, physics, a ruling), and item 50's carries a substitute that may yet be the city's own unrecognized answer.

---

## 5 · Population ÷ extent (one division; no interpretation)

**54 ·** 148,497 ÷ 15 km² = **9,899.8 per km²** (the extent row's `@10k` area; frame L174–178). The row's second area gives
148,497 ÷ 21 km² = **7,071.3 per km²**. Both checked by hand. **Band: 4** (Census I, 148,497; `DR-4`). **Divergence: none can be
declared,** because the extent was computed from the population (frame RF-20, Q-2), so the division returns the density the area
was computed from. Band variance at Phase 1: the profile above is written of the whole city; the Band 4 decomposition is deferred
by ruling (`DR-4`), and this pass says so.

---

## 6 · The named axis

**55 · THE COLD KEEPS THE RECORD FOR NOTHING AND CHARGES THE KEEPER.**

What is set down here (seed, ice, data, the sky's own record) is held by the cold, the stillness and the dark at no cost to
anyone, while the 148,497 residents who keep it pay continuously for warmth, for rest, and for every night they keep by the
clock. The place's deficits are its function's working conditions. Its standing cost comes in two kinds: an imposed half that
announces its own failure at once, and a chosen half (the watch, the catalog) that nothing above the city orders, which can only
lapse. **The city's past cannot be lost by neglect; its present record can.**

**What it hands to later phases:**
- the economy of rest and warmth, as the daily life of every resident (items 6, 8);
- the clock-kept night, and who sets it (item 3);
- the function done by disposition, not by order, and what it costs an ordinary person between one hour and the next (items 9,
  12, 14);
- the city that ranks first the work nobody above it asks for (item 9);
- the keepers' relation to records older than any of them (item 16);
- the shadow: lapse without a signal, and the resident with no written place (items 14, 45).

---

## 7 · HANDED FORWARD

| # | Row handed forward | From | Target |
|--:|---|---|---|
| 56 | The named axis, and the two-kind standing cost: what each costs an ordinary person between one hour and the next | items 6, 12, 13, 45, 55 | **Phase 4** |
| 57 | The function done by disposition with no national mandate; test it against §22 before writing (Q-1) | items 9, 34 | **Phase 4** |
| 58 | The clock-kept night (264 days without the day's edges): who keeps the clock; the relay that may break the shared night | items 3, 12 | **Phase 7** |
| 59 | The parent-need divergence: the nation needs the relay and the vault; the city ranks astronomy first | item 9 | **Phase 5** |
| 60 | Contact with humans happens outside the city; the outpost as the city's human-facing edge | items 4, 23, 47 | **Phase 5** |
| 61 | What moves on Hwy 37, and how much; what the city receives | items 26, 39 | **Phase 3** |
| 62 | Keeping versus being kept: what "record" means to keepers whose oldest records predate them | items 16, 28, 31 | **Phase 6** |
| 63 | Research the deficits: a real culture that rediscovered a practice from records alone; one whose institutions work by disposition, not order; then the whole pick list (`DR-144`, `DR-146`) and the G7 amendment piece | items 16, 19–22, 34 | **Step 3** |
| 64 | The Unrecognized Instrument, run after the profile: does the city already rediscover practice from its records somewhere (item 50), or keep something going without an order that would carry the watch (item 45)? | items 45, 50 | **Step 3** |
| 65 | Check the axis against the withheld prior extrapolation and culture files, as a check, never as an input | item 55 | **Step 5** |
| 66 | Gate 9's second run on the resident the function does not need, and on stillness outdoors | items 8, 14 | **Step 7** |
| 67 | The symbol pair stays deferred; nothing here was written toward it | — | **Phase 10** |

---

## 8 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-1 — G8 is wholly constructed at this step** (item 27). *Would decide:* that G8 carries no weight in the comparison until a
  composition finding appears that none of G2, G3 and G4 produces. **Not adopted as a rule;** Q-3.
- **RF-2 — Two "mandated" figures for one city in one file.** Half B (L286) gives a national mandate of 0.0% and free 69.8%;
  the datasheet copies, from the city's §22 (not on this list), "Mandated 26.2% … FREE 43.6% … Distinctive tier 69.8%" (DS L32).
  Half B's free figure equals §22's distinctive tier (both 69.8% = 100 − 30.2), so the two may measure different objects (a
  national mandate against the city's own mandated share inside its distinctive tier). *Would decide:* whether item 9's "no order
  from above" is also "no order at all". **Not adjudicated;** Q-1, REQ-1.
- **RF-3 — The spec's "heritage" wording performs G4's characteristic failure** (item 16; L11, L173, L179). *Would decide:* the
  writing rule for every later phase (Step 1 RF-2, Step 1 Q-2). **Not adopted;** recorded as evidence for Step 1 Q-2.
- **RF-4 — The energy file's #11 does not concern the outpost by name.** It describes the continent's grid as regulated by the
  national tower (L61–73) and says every subnet "tied into" that grid "plausibly" took a shock at the collapse (L84–87). That is
  a post-war event, worded as plausible, and gives no pre-war line on the city's own supply. *Would decide:* part of Step 1 REQ-8
  (the datasheet's zero-hit claim, DS L36, holds on a full reading) and a lead for REQ-3. **Not adopted** as the city's power
  source.
- **RF-5 — The industry sheet's status header is stale against its own computed table.** L3–4 say "Results not yet computed —
  this file currently holds the INPUT REGISTER and the procedure", while Half B is computed (L241–286), and L1 records refreshes
  on 2026-10-28 and 2026-11-03. L1 also says narrative sentences quoting older percentages were not rewritten. *Would decide:*
  nothing here; the row is used as a [DoI derivation] only. **Recorded.**
- **RF-6 — A skiway at the real site** (entry 11 L31; frame RF-25). Background only; admissible later as inherited
  infrastructure, after Step 3 verifies it and its season (L5). **Not adopted.**
- **RF-7 — The relay and observing may both run against the national overnight rhythm.** Item 12 (contact) and Conflict 2
  (observing needs the dark) both sit in the hours a resting population rests. *Would decide:* how the city's night is divided.
  **Not adopted;** whether either needs continuous attention is not written (Q-2).

### Requests (REQ)

- **REQ-1 — The city's own §22 in the industry sheet** (with Step 1 REQ-11). *Missing:* what the 26.2% "mandated" share is, and
  who mandates it. *Holds back:* item 9's third order, Conflict 4, and the shape consequence in item 43. *Did instead:* read Half
  B's national mandate only, tagged. *Sensitivity:* high for the axis; it decides whether the chosen half of the cost is chosen.
- **REQ-2 — The companion cold-physiology file** (frame REQ-4, carried). *Holds back:* items 2, 6 and 8, which rest on the frame's
  summary of it. *Sensitivity:* high; the grudging-tolerance quadrant's main entry rests on it.
- **REQ-3 — The city's power and supply source** (contract REQ-18; frame REQ-6, carried). *Holds back:* item 6's payer, item 49's
  address, Silence 3. *Did instead:* stated the demand only. *Sensitivity:* high.
- **REQ-4 — The whole pick list, researched, for the G7 amendment piece** (contract REQ-4; `DR-144`, `DR-146`). *Holds back:*
  items 19–22, the grudging-tolerance quadrant, and the shape (item 22's list, a–f). *Sensitivity:* high.
- **REQ-5 — The retention coefficient's basis** (contract REQ-14, carried). *Holds back:* item 7's size.
- **REQ-6 — What the relay physically requires:** continuous attention, or contact at intervals. *Holds back:* item 12's third
  order and RF-7. *Sensitivity:* moderate.

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**

- **Q-1 — Which figure is the city's labor mandate: Half B's national 0.0%, or §22's 26.2%?** **Recommended answer
  (PROVISIONAL):** both, on different objects: Half B's 0.0% is the national mandate (L244–245 define "–" so), and §22's 26.2%,
  if it is the city's own determination, is a share the city mandates for itself. Confirm from §22 (REQ-1) before any phase
  writes the function as unordered.
- **Q-2 — Does the relay need continuous attention?** **Recommended answer (PROVISIONAL):** write only that contact must be kept,
  as a standing cost of the function, until the relay's physical form is set (REQ-6); write no staffing pattern.
- **Q-3 — Is G8 counted as zero independent generators at Step 2?** **Recommended answer (PROVISIONAL):** yes, and say so;
  G8 re-enters as an instrument where a later phase needs the composition's own particulars (Borrowed Form, 02 L321).
- **Q-4 — May the note on pick 4 ("not a 'university' setting") be read as a deliberate absence in the parallel?**
  **Recommended answer (PROVISIONAL):** yes, as the developer's exclusion of the university side of that pick only, never as a
  claim that the city lacks learning; item 20 stays provisional until Step 3.
- **Q-5 — Is the shared question of the double reading the net-negative one, given that Reading F ties deficit with standing
  cost?** **Recommended answer (PROVISIONAL):** yes. Both readings have deficit at or above strength, so the net-negative question
  is the one they share, and the cost-dominant question is run on F as well (item 43).

---

## 9 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| 68 | DS L32: "Mandated 26.2% … FREE 43.6% … Distinctive tier 69.8%", from §22 | Half B L286: MAND 0.0%, FREE 69.8%, src "–" (no national mandate) | Live Half B for the national mandate; §22 is not on this list (RF-2, Q-1) |
| 69 | DS L36: the energy-grid file has "zero hits for Kunlun" | Entry 9, read whole: no line names the city or the outpost; #11 does not mention the outpost | **Agrees** on a full reading (RF-4) |
| 70 | DS L28: the READER file cited as "L1–18" | Entry 10 has 17 lines (`wc -l`); the monthly means and the annual −53.9 match | Live line count; the content agrees |
| 71 | DS L10: "6 of 6" MUST-OPEN addresses | Phase spine L329–340 lists six addresses | **Agrees** |
| 72 | DS L15: the README's city line at L20 | Entry 8 L20 is the Mirny subnet's member list | **Agrees**; the line is not copied |
| 73 | DS L29: the skiway row | Entry 11 L31 | **Agrees**; the operator column is not reproduced |
| 74 | DS L42–46: the spine and the profile do not exist "until Kunlun's own Steps 1–2 actually run" | This unit is Step 2 | Live; the datasheet is dated |

*Rows already recorded by Step 1 (DS L16, L17, L21, L23, L24, L26, L27, L30, L31, L33–35, L37–40) are carried, not repeated.*

---

## PROOF blocks

**Note on order.** The blocks for entries 10, 11, 12 and 13 come first, because a positional line in each carries a name this
brief forbids (a place-derived adjective, an operator nation, other locations, a national demonym), so each must be followed by an
EXEMPT line. The other blocks follow in list order, ending with entry 14.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Annual mean temperature:** -53.9°C
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md
LRANGE: 1-12,31
LINES: 13
L1: # Antarctic Stations With Functional Airstrips / Aircraft Ground Infrastructure
LMID: ---
LLAST: | Kunlun Skiway | East Antarctica (Dome A) | China | Ice |
QUOTE: Verify any specific detail before treating it as load-bearing fact.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md
LRANGE: 1-12,241-248,286,340-361
LINES: 43
L1: # Per-City Three-Tier Run — THE CALCULATION SHEET *(2026-10-28, `DR-68`: refreshed the Workforce, base%, MAND% and FREE% cells of Half B for the cities whose population changed (mandate shares held; D unchanged), from the adopted Santa Luce population scenario; rows for cities whose population did not change are untouched. The per-city determinations further down and the national food balance in files 04 and 13 were NOT recomputed.)* *(2026-11-03, `DR-97`: the robot-keyed baseline term (B3 maintenance 12.5 + B4 sustenance 3.25 = 15.75 per 1,000 robots, as `09` §3.6 defines it) is now part of the formula and of every count and percentage below, in Half B and in all 35 city sections; shares held; Abowasa and Princess Elisabeth's hypothetical row recounted on the current population. Before-and-after table: `Research_Logs/Robot_Term_Added_To_16_Before_After_2026-11-03.md`. Narrative sentences that quote older percentages (for example the register rows, the Half B discussion and ranges) were not rewritten.)*
LMID: ### ⚠ 4. How much of this is canon and how much is mine
LLAST:
QUOTE: | **Kunlun** | Mirny | 2.70 | 148,497 | 30.2% | **0.0%** | **69.8%** | – |
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Inspirational-Influences.md
LRANGE: 1-21,96-101
LINES: 27
L1: ## Identifying Real Cities in the World to Serve as Inspiration for Tepenian Cities
LMID: >
LLAST: - Massachusetts Institute of Technology (MIT) [SECONDARY] // though Kunlun is not a "university" setting
QUOTE: precision astronomical instrumentation operating in extreme, remote high-altitude environments
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568
LINES: 29
L1: # Step 2 — Build the spine
LMID:    > once on the full one.* **1.** The shape gives the question. **2.** The generator gives the instrument.
LLAST:
QUOTE: Read each deficit's **address**, and **count the addresses.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: FULL
LINES: 806
L1: # Generators, the Capability Frame, and Symbol Binding
LMID:
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/02_Generators_Capability_and_Symbols.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **Never report a shape without reporting the input set that produced it.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 321-400
LINES: 80
L1: # PHASE 1 — CONSTRAINT & CAPABILITY *(the spine)*
LMID:
LLAST:
QUOTE: Filling the STANDING COST quadrant with function.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Astronomy, ice core science, and whatever the extreme altitude and isolation could support in terms of self-sufficiency.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: The pass should test where function and parent-need disagree.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID:
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: Cold does bind it, as preparation, energy cost and a threshold hazard, never as a gate; write that a robot left in the cold can die, never how or below what temperature (L506–507).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: FULL
LINES: 490
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID:   a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the
LLAST: stand in the readers' own files.
QUOTE: What the city could not inherit: a tradition, which passes person to person and which no one carried across the gap; and the station's operator as a reason for its founders, identity, culture or ties

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md
LRANGE: FULL
LINES: 31
L1: # Locations
LMID:
LLAST: - **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation. See `Reference/No_National_Stereotypes.md` before writing a new location's Character & Culture section.
QUOTE: a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Energy_Grid_Failure_Rationale.md
LRANGE: FULL
LINES: 145
L1: # Why "Just Fix the Energy Grid" Isn't a Practical Solution
LMID: infrastructure could replace.
LLAST: - **Climax (The Great Blackout):** All the half-measures and compromises finally catch up, forcing the player to make the ultimate choice about the future of the entire system.
QUOTE: Modern bonded pairs and robot-heavy populations have very different energy profiles (robots need stable, high-density siligel-compatible power; humans need consistent low-level heat).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: Checked, **zero hits for Kunlun** by name
