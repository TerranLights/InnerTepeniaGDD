# Kunlun, ULM Step 2 (the spine: Phase 1, constraint and capability) — reader B, T8 Round 1

**Status: PROPOSED; not declared complete.** Every finding below is Proposed. Every recommended answer is PROVISIONAL until the
developer rules. Items are numbered from 101 in every series (reader B). "Spec L…" is read only through the Step −1 contract's §5
dispositions (entry 5); "contract", "frame" and "Step 1" name this pass's own Proposed files (entries 5, 6, 7), never inherited canon.
`[DoI]` tags a figure that is project-internal derivation from the industry sheet (entry 12).

## 0 · Reading log

- Brief read in full (`T8_brief_Step2.md`).
- List file `.t8_required_02_Step2.txt` read: 14 entries; the Read tool showed a 15th, empty display line (the phantom). The brief's §0.3
  enumeration and the list agree on all 14 entries and their spans.
- Entry 1 `00_RUNBOOK.md` 2540-2568 read, one Read (29 lines). First "# Step 2 — Build the spine"; middle (2554, the 15th) "   > once on
  the full one.* **1.** The shape gives"; last (2568) blank.
- Entry 2 `02_Generators_Capability_and_Symbols.md` whole read (806 lines). First "# Generators, the Capability Frame"; middle (403)
  blank (402 holds "to work **with everyone acting"; corrected from my first note by `sed -n`); last (806) "> 📎 **Derivation Mechanisms
  (line added".
- Entry 3 `03_The_Phase_Spine.md` 321-400 read, one Read (80 lines). First "# PHASE 1 — CONSTRAINT & CAPABILITY"; middle (360, the 40th)
  blank; last (400) blank. The MUST OPEN block (L326-351) was opened before writing: six addresses.
- Entry 4 spec `Kunlun.md` whole read (261 lines). First "# Kunlun"; middle (131) "| Jun | −56.9 | −79 | −63.4"; last (261) "- **Vosora
  Lashár Tanslock's connection". Used only through entry 5's dispositions.
- Entry 5 `00.1_Step_MINUS-1_Input_Contract.md` whole read (660 lines, one Read). First "# Kunlun — ULM Step −1: the input contract";
  middle (330) "| L100–L103 | ADMITTED | G2 | Mean −54 °C"; last (660) "| Effective altitude (L91, L150) | carried".
- Entry 6 `00_Frame.md` whole read (770 lines; two contiguous Reads, 1-439 and 440-770, the tool's size cap; no line skipped). First
  "# Kunlun — ULM Step 0: the frame"; middle (385) blank (384 holds "that it is **not adopted here**."; corrected by `sed -n`); last
  (770) "*The readers' PROOF blocks are not copied here".
- Entry 7 `01_Inherited.md` whole read (490 lines; two contiguous Reads, 1-321 and 322-490; no line skipped). First "# Kunlun — ULM
  Step 1: the audit"; middle (245) "  a founder on the Register's geography basis"; last (490) "stand in the readers' own files."
- Entry 8 universe `Locations/README.md` whole read (31 lines; the Read display showed a phantom 32nd). First "# Locations"; middle (16)
  blank; last (31) "- **Standing rule for any future location file:**".
- Entry 9 `Energy_Grid_Failure_Rationale.md` whole read (145 lines). First "# Why \"Just Fix the Energy Grid\""; middle (73) "infrastructure
  could replace."; last (145) "- **Climax (The Great Blackout):**".
- Entry 10 `READER/Kunlun.md` whole read (17 lines). First "# Climate Reference: Kunlun"; middle (9) "**Rebuilt:** 2026-10-21"; last
  (17) "_Source: BAS READER".
- Entry 11 `Antarctic_Stations_With_Airstrips.md` read at 1-12 and 31, one Read per span (13 lines). First (1) "# Antarctic Stations
  With Functional"; middle (7, the 7th) "---"; last (31) the skiway row (carries the operator column; EXEMPT below).
- Entry 12 `16_Per_City_Three_Tier_Run.md` read at 1-12, 241-248, 286, 340-361, one Read per span (43 lines). Status header (L1-12)
  read first. First (1) "# Per-City Three-Tier Run — THE CALCULATION SHEET" (carries other locations' names; EXEMPT below); middle (340,
  the 22nd) "### ⚠ 4. How much of this is canon"; last (361) blank.
- Entry 13 `Inspirational-Influences.md` read at 1-21 and 96-101, one Read per span (27 lines). First (1) "## Identifying Real Cities"
  (carries a demonym; EXEMPT below); middle (14, the 14th) ">"; last (101) "- Massachusetts Institute of Technology (MIT)".
- Entry 14 `Datasheets/Step_1_and_2.md` whole read (46 lines). First "# Kunlun — Datasheet · Step 1, Step 2"; middle (23) "| Climate —
  precipitation regime |"; last (46) "run."
- **Commands used (recording law).** `wc -l` on the whole-file entries; `sed -n 'Np'` on positional lines inside each admitted range. Two
  deviations, both recorded: (1) one `wc -l` was run on the whole of `03_The_Phase_Spine.md` and `00_RUNBOOK.md` (a line count only; no
  content shown); (2) some `sed -n` output was piped through `cut -c` (to shorten the display) or `wc -c` (to test a line for blankness).
  No `grep`, no `awk`, no search of any file. No file outside the list was opened. The graph hook that fired on most Reads was
  disregarded under `DR-145` item 2 (with `DR-6`).

---

## Canon opened

**MUST OPEN, Phase 1 (`03` L326-340), one line per address:**

- ✅ **U — Location canon** (universe repo `Worldspace/Locations/`): OPENED `README.md`, whole (entry 8, L1-31). The folder itself is
  not on this list; only its README is (REQ-106). **Opened and empty for this city:** the README says the repo does not duplicate
  city-level geography and culture (L3) and holds one dedicated location file, for another location (L29: not used); everything else is
  "Referenced only" (L30). The city appears only as a member of the Mirny subnet (L20). Its standing rule (L31) restates the GPS law.
  Datasheet L14 records the folder's enumeration (four files, one naming the city, the README at L20); that agrees with what I read.
- ✅ **P — `Specs/`, with its `Access type:` token**: OPENED `Specs/Mirny subnet/Kunlun.md`, whole (entry 4, L1-261), used only through
  the contract's §5. `Access type: ON` (spec L23) is a label whose meaning no admitted line gives (contract L283, REQ-11).
- ✅ **P — `Energy_Grid_Failure_Rationale.md`**: OPENED, whole (entry 9, L1-145). **No line names the city, its airport outpost or
  Mountain Pass Airport** (read line by line, not searched). Entry #11 (L55-115), which spec L205 cites, gives a pre-war national
  mechanism: the national tower worked as a continent-scale flywheel that regulated the whole grid (L61-73, L107-110). Read by role only
  (`DR-143` item 4). Everything else in the file is post-war or about another location's grid: not used, except L42's statement of a
  robot population's energy profile, read as national (Q-104).
- ✅ **CLIMATE — READER**: OPENED `READER/Kunlun.md`, whole (entry 10, L1-17). Alias check: the file carries the city's name and the
  station record `Dome_A` (L1, L3, L5); no false negative. Monthly means (L15) match the spec's measured Mean column (spec L126-137).
- ✅ **Stations**: OPENED `Antarctic_Stations_With_Airstrips.md` at its two admitted spans (entry 11, L1-12, L31). Background only: a
  skiway at the dome, ice surface (L31). The operator column is a coordinate, never a founder, identity or tie (`DR-19`; README L31). The
  source calls itself a starting reference to verify before use (L5). The folder's other files are not on this list (REQ-107).
- ✅ **`16_Per_City_Three_Tier_Run.md` Half B — the G3 figures**: OPENED at four admitted spans (entry 12, L1-12, L241-248, L286,
  L340-361), status header first. The city's row (L286): D 2.70 · Workforce 148,497 · base% 30.2% · MAND% 0.0% · FREE% 69.8% · src
  `–` ("no national mandate", L245). The row is not among the ten H-flagged judgment rows (L348-356). Status: the header's "Results not
  yet computed" (L3-4) is older than L1's two refresh notes (2026-10-28 and 2026-11-03), which state that Half B's cells were refreshed
  and the robot-keyed term added; the narrative was not rewritten (L1). Tagged `[DoI]` wherever used.
- **REFUSED:** nothing.
- **n/a:** none of the six addresses is inapplicable to this city.
- **Other list entries:** entries 1-3 (method) ✅; 5-7 (this pass's own contract, frame, audit) ✅; 13 (official picks, names and notes
  only) ✅; 14 (datasheet, DRAFT Tier C, citation-only) ✅.
- **Not opened:** the symbol files (G1 deferred, `DR-8`); the candidate pick list; the census, extent, physiology and cold-physiology
  files; the highway, airport and relationship files; the city's culture, personality, megasheet and prior full-extrapolation files
  (read last, at Step 5); `Test_Runs/`; the memory folder; the graph output.
- **Exposure:** the picks file's L99 note mentions the city's megasheet; the megasheet was not opened. Entry 12 L353 pairs another
  location with a seed-archive and ice-core role: read as method, not used, not carried.

**Generators used:** G2 (contract §4 row G2, L245, present) · G3 (L246, present; Half B row added from entry 12) · G4 (L247, PARTIAL)
· G5 (L248, PARTIAL) · G8 (L251, present, downstream of G3, counted once) · G7 (L250, deferred → profiled here **provisionally** from
entry 13's names and notes, brief §3) · G6 (L249, absent: "none is sited here") · G1 (L244, deferred to Phase 10, not opened). Selection
follows the frame (frame L142-143): **G2, G3, G4 as the independent anchors; G5 and G8 in support.**

---

## 1 · Independence of the generators

| Pair | Independent? | Why |
|---|---|---|
| G2 – G3 | **Partly.** | The astronomy and ice-core strands of G3 sit where they do because of G2's air and ice (spec L89's physical qualities, L214). Where G2 and G3 agree about the sky or the ice, that is **one root, counted once**. G3's other strands (the archive by developer ruling, L3; the orbital relay, L173; the outpost, L203; the Half B figures) do not descend from G2. |
| G2 – G4 | Yes. | G4 rests on the Register (via Step 1 rows 15-17) and the inheritance rulings (Step 1 rows 26-32); G2 on the physical record. |
| G2 – G5 | Mostly. | Distance (L24) is network, not climate. |
| G3 – G4 | Mostly. | The inherited research (rulings L645, L661 via Step 1 row 27) feeds G3's ice-core and observing strands; the founding stock and the agreement do not. |
| G4 – G5 | **Partly.** | The founding launch from the one neighbor on the highway, via Hwy 37 (Register L64 via Step 1 row 16), is a root both share. |
| G3 – G5 | **Partly.** | The orbital relay and the outpost appear in both; counted once. |
| G8 – G3, G4 | **No.** | "Who else is represented" was chosen for the function (contract RF-3); the top tier and the founding wave come from G4 and `DR-85`. G8 is counted once. |
| G7 – all | Not judgeable yet. | The picks were chosen for structural and thematic parallel (picks L3-7), most likely with the function, so G7 probably shares G3's root; only Step 3's research can tell. |

---

## 2 · The four-quadrant profiles, each run separately

### 2.1 G2 — physical and environmental constraint (anchor)

**Inputs:** spec L20, L25 (altitude clause), L89 (physical clauses), L91 (admitted clauses), L99-104, L108-111 (L110-111
design-grade), L114 (admitted part), L117-120, L126-137 (measured columns only), L145, L150-153 (admitted parts), L214, as the contract
disposes them (contract L245 and §5); READER L8, L15; energy L42 (read as national); frame G0-5 (Proposed) for what cold does to a
robot; frame AS-9 (national physiology, Determined).

**The four questions (`02` §2, G2):**
- *Gives freely:* still air (winds 3-5 m/s, a wind minimum at the summit, L103); dry, stable air (L89, L151); "the air is essentially
  devoid of moisture" (L153); ~131 days of unbroken dark (Apr 18 → Aug 26, L117) and ~133 of unbroken light (Oct 17 → Feb 26, L118);
  very old, deep ice (L214); cold enough that the dome is the highest and coldest site on the continent (L5-7, admitted clause); snow that
  stays where it falls ("what falls, stays", L114; ~18 mm/yr lands, design-grade, L110).
- *Withholds absolutely:* the sun, for ~131 days; moisture; survivable conditions for a human ("at or beyond the ceiling of sustained
  human habitation", L25; a human would die, L91).
- *Demands continuously:* energy against cold. Mean about −54 °C (L100); monthly means from −34.9 °C (January) to −64.2 °C (August)
  (READER L15; spec Mean column). Every resident recharges overnight from the supply (brief §4 item 12; frame AS-9), and a robot
  population needs "stable, high-density" power (energy L42, read as national; Q-104). Cold costs a robot capacity and siligel (frame
  G0-5, Proposed).
- *Permits but punishes:* being outside, and staying out.

**Hand checks.** Polar night: Apr 18-30 (13) + May (31) + Jun (30) + Jul (31) + Aug 1-26 (26) = 131 days. Midnight sun: Oct 17-31 (15) +
Nov (30) + Dec (31) + Jan (31) + Feb 1-26 (26) = 133 days. Days with a daily cycle: 365 − 131 − 133 = 101. Mean of May-Aug (all in polar
night): (−62.4 − 63.4 − 63.7 − 64.2) ÷ 4 = −63.4 °C. Mean of Nov-Jan (all in midnight sun): (−44.3 − 35.7 − 34.9) ÷ 3 = −38.3 °C.
Difference: 25.1 °C.

| Quadrant | Entry | Source lines | One consequence, run to the third order |
|---|---|---|---|
| **STRENGTH** | **Stillness that holds things unchanged:** air that does not move, snow that stays, ice that stays old, cold that keeps. | L89, L103, L110-114, L151, L153, L214; L5-7 | (1) Nothing on the dome is moved by weather. (2) What changes there was changed by someone. (3) The place keeps, without effort, whatever is put into it, and that includes its own traces (RF-104: inference, Step 3). |
| **STRENGTH** | **A dark, calm, dry sky for ~131 days running.** | L89, L117, L151 | Observing by light needs a dark sky; the dark season gives it continuously, not night by night. *(G2–G3 share this root; counted once in §3.)* |
| **DEFICIT** | **No sun for ~131 days, and those are the coldest days.** | L117; READER L15 | The months that need most energy (May-Aug, −63.4 °C) are the months in which ambient light gives none; the months that need least (Nov-Jan, −38.3 °C) have light around the clock. The year is inverted against the city's demand. |
| **DEFICIT** | **No human can live here.** | L25, L91 | Every contact between a resident and a human happens outside the city (Step 1 RF-3, the narrower reading). *(The ban itself is a prohibition, Phase 7; here only the physical fact.)* |
| **DEFICIT** | **No moisture in the air.** | L153 | Recorded; no consequence drawn here (no admitted line says what the city needs water for; robots' needs are not on this list). |
| **STANDING COST** | **Energy, one category, never finished:** keeping 148,497 robots charged and warm enough to work, through a year whose mean is −54 °C and ~131 sunless days. | L100, L117; brief §4 item 12; frame AS-6 (the physical constraint, not the source), AS-9; energy L42 | *Who pays:* everyone, invisibly; every resident recharges overnight. *First to fail if it lapses for a week:* in the dark months, the charge itself, for every resident at once. *Is it seen as a cost?* No: it is the condition of being here. **And what is missing from the quadrant:** snow clearance (~18 mm/yr retained, design-grade) and wind (3-5 m/s, no whiteout under a clear sky). The usual polar upkeep is close to zero here; the cost quadrant is **one item, total.** |
| **GRUDGING TOLERANCE** | **Being out in the cold, and staying out.** | L103, L114; frame G0-5 (Proposed) | Nobody forbids a resident to go out. (1) Weather never stops outdoor work: no wind, no whiteout under a clear sky. (2) So the only limit on time outside is each robot's own reserve. (3) That limit is private: nobody else can see how near a worker is to it, so staying out too long reads as **a personal choice, not a hazard of the place**, which is `02` §3.2's stronger answer. Write rule carried: a robot left in the cold can die; never write how or below what temperature (frame RF-15). |

**G2 is cost-heavy by weight and thin by count:** one standing cost, and everything else on the dome is either a gift of the same still
cold or a lack of the same dark.

### 2.2 G3 — function and purpose (anchor)

**Inputs:** spec L3, L5, L9, L13, L173, L201, L203, L213-214, L258 (capability clause), as disposed; brief §4 item 5; entry 12 L1 (the
robot-keyed term), L243-245 (column codes), L286 (the row), L340-361 (the canon boundary) `[DoI]`.

**The split question (`02` §2, G3):**
- *What is it for, on its own terms?* Observing and recording: astronomy first, and a relay to orbital structures second, using the thin,
  stable air (L173); ice-core science (L201, L214); one of the nation's two deep seed archives, kept for scientific cataloging (L5, L9;
  "The seeds are one more catalog", L13; the reason is tagged possibly self-originated, contract RF-11); engineering, at the chamber
  outpost at Mountain Pass Airport, jointly with the one neighbor on the highway (L203).
- *What does the parent need from it?* On admitted lines: contact with orbital structures (L258, stated flatly), the archive (one of the
  nation's two, L5), and chambers for cities across the region (L203). **In the national three-tier accounting:** MAND% **0.0%**, src
  `–`, "no national mandate" (L286, L245) `[DoI]`.
- **Where they diverge (the generator, `02` §2):** the parent relies on services the national accounting does not book. The whole of
  the city's function is done inside the **69.8%** of its working time the accounting leaves free (L286) `[DoI]`. In national terms,
  the observing, the relay and the archive are not owed; they are chosen (CF-102; Q-102, Q-103).

**Hand checks `[DoI]`.** 30.2 + 0.0 + 69.8 = 100.0. 30.2% × 148,497 ≈ 44,846 (the datasheet's 44,809 is 30.17%). The robot-keyed
term, 15.75 per 1,000 robots (L1): 15.75 × 148.497 = 2,338.8 workers, 1.575 points. 30.175 − 1.575 = 28.6 points of the baseline come
from terms not on this list (RF-107, REQ-102).

| Quadrant | Entry | Source lines | One consequence |
|---|---|---|---|
| **STRENGTH** | **Keeping a record of what it observes:** the sky (the observatory, L213), the ice (the cores, L214), the seeds (the archive, L5, L9, L13). | L5, L9, L13, L173, L201, L213-214 | What others route to it is things to keep and a line to keep open: seeds to hold, contact with orbit to maintain. *(The sky and ice strands share G2's root.)* |
| **STRENGTH** | **Reach to orbit** (the relay), stated flatly. | L173, L258 | The city is where the nation's contact upward is held (the "only" is held for the terminal check, contract RF-9). |
| **STRENGTH** | **Engineering that leaves the city:** chambers built at the shared outpost and shipped across the region; no robots made there. | L203 | What the city's people make is used elsewhere. |
| **DEFICIT** | **Its function feeds nothing the city itself consumes.** Its economy is astronomy, ice-core science "and whatever the extreme altitude and isolation could support in terms of self-sufficiency." | L201 | Self-sufficiency is bounded by the site: the city is supplied from outside (D-101). |
| **DEFICIT** | **Its national service is unbooked:** no mandated share in the national accounting. | L286, L245 `[DoI]` | Nothing the city gives is recorded as owed, so nothing it needs can be claimed on that ground (D-106). |
| **STANDING COST** | **The baseline:** 30.2% of the workforce (≈ 44,800 of 148,497) before any of the city's own work. | L286, L1 `[DoI]` | Three in ten working hours go to keeping the city running. What that baseline consists of, for a city with no humans, is not on this list (REQ-102). |
| **STANDING COST** | **Continuity of what it keeps:** a relay is a relay only while in contact; an archive is a record only while kept; "one more catalog" is a category of work that regenerates as soon as it is done. | L9, L13, L173 | *Who pays:* the named trades (astronomy, the relay, ice-core science), not everyone. *First to fail in a lapsed week:* **the two fail with opposite signals.** A lapsed relay is noticed at its far end at once; a lapsed archive is noticed by nobody for a long time. |
| **GRUDGING TOLERANCE** | **Being a resident whose time is not given to the function.** | L286 `[DoI]`; spec L179 (admitted part); Step 1 RF-6, row 74 | 69.8% of working time is free (≈ 103,700 workers); the admitted lines give a place only to specialists drawn by the function, a pull with no refusal (Step 1 row 74). Nobody forbids other work; nothing provides for it. From inside, not working at the function reads as a personal choice. *(No share of residents is stated; no finding reads the selection rule as a trait, contract RF-10.)* |

### 2.3 G4 — founding condition (anchor; PARTIAL)

**Inputs:** Register L64 and rulings L780, L807, L541-543, L552, L625-632, L645-646, L661-663, L685-689, as Step 1 rows 11, 15-18, 20,
26-32 carry them; spec L169, L179 (admitted parts); brief §4 items 1, 4, 5. **The date waits (`DR-16`); "under what constraint" stays
open (contract Q-7).**

- *Who:* robot founders; "founding nation" is their learned origin (brief §4 item 1): the founding stock of the one neighbor on the
  highway (Künnarantaiga and Mongolia), plus the Sinian Federation, on relation and geography (Step 1 rows 15-16). The Sinian Federation
  leads because the city was set up in part through a joint agreement by it (`DR-85`; brief §4 item 4), never because of the station
  (Step 1 RF-1).
- *With what:* the station's infrastructure "provided it's maintained, or at least not-degraded"; its records, logs, journals, manifests
  and maps; its research (data, results, ongoing datasets), equipment and techniques, carried on as the city's own (Step 1 row 27).
- *Without what:* a tradition. A tradition passes person to person, and no one carried one across the gap (Step 1 row 28; rulings L646).
  No admitted line names any other founding lack (contract L247).

| Quadrant | Entry | Source lines | One consequence |
|---|---|---|---|
| **STRENGTH** | **A complete written inheritance:** instruments, data, techniques, maps, records. | Step 1 row 27 (rulings L645, L661) | The city began with its archive already started. |
| **STRENGTH** | **Founders the altitude does not endanger.** | spec L91 ("a robot is unaffected", in the lethal sense); brief §4 item 1 | The site's human ceiling (L25) never bound the founding. *(Whether altitude constrained the founders is open: L179 against L91, contract Q-7; CF-105.)* |
| **DEFICIT** | **No living practice came with the papers.** Techniques were inherited as written method, never as a tradition. | rulings L646, L661-663 (Step 1 rows 27-29) | The city's observing program begins with the city (Step 1 RF-5). Its continued datasets carry **a seam at the founding**: the entries before it were made by a practice the city never saw done, and only the record itself can show where the seam lies. |
| **STANDING COST** | **The inheritance holds only while it is maintained.** | rulings L626-627 (Step 1 row 27; row 71 one-sided) | An inherited structure is an inheritance only for as long as it is kept up; what it costs and who pays is not written (Step 1 REQ-4). |
| **GRUDGING TOLERANCE** | **Silent.** | — | Considered and not filled: the lead by an agreement whose terms are unwritten (Step 1 RF-4) is law and history, not a permitted-but-punished practice. |

### 2.4 G5 — network position (support; PARTIAL)

**Inputs:** spec L22, L23, L24 (relation clauses), L173, L203, L205 (pre-war first sentence; contract Q-6), L258 (approach clause);
energy L61-73, L107-110 (by role); Step 1 rows 5-7, 39-40, 62, 79.

- *Direction and volume (`02` §2, G5):* **up** to orbital structures (L173); **along the plateau** on Hwy 37, between two direct
  neighbors, one of them reached through the Mountain Pass Airport waypoint (L24); **out** to cities across the region (chambers, L203);
  **not down:** the highway does not reach the coast of the city's own subnet, ~1,200 km+ away (L24). **In:** not written; the volume of
  anything arriving is missing (contract REQ-12).
- *The outpost's power:* "residual overflow" from the national grid (L205), a grid the national tower regulated as a whole (energy
  L61-73, L107-110).

| Quadrant | Entry | Source lines | One consequence |
|---|---|---|---|
| **STRENGTH** | **Reach upward and along the plateau.** | L24, L173, L203, L258 | The city's working ties run to orbit and to its highway neighbors. |
| **DEFICIT** | **No road down to its own subnet's coast:** membership without the road. | L22-24; Step 1 RF-9 | Its subnet is a label it holds without a route to use it (D-105). |
| **STANDING COST** | **Holding links open:** the relay (shared with G3, counted once); the outpost's supply, last in line on the national grid. | L173; L205; Step 1 RF-8 (provisional on contract Q-6) | The outpost worked only when the grid had a surplus. |
| **GRUDGING TOLERANCE** | **Leaving, and arriving.** | L24, L258; Step 1 row 74 | The highway is an exit, not a route back; the way in runs through the one neighbor on the highway (L258, approach clause). |

**Asymmetry (G5's yield):** the city sends up and out, and what comes in along its one road is unwritten. Nothing reaches it from its
own subnet's coast.

### 2.5 G8 — demographic composition (support; counted once with G3 and G4)

**Inputs:** spec L26, L33-34, L36-40, L42, L46, L54-77 (ADMITTED-DEMOTED), L79, L82 (amendment clause); brief §4 items 1, 3, 4, 7, 8.
Act 2 stamp: inheritance calls are "as of Act 2" (frame AS-8, provisional; `02` §2 G8 banner).

| Quadrant | Entry | Source lines |
|---|---|---|
| **STRENGTH** | One species, 148,497 robots, every resident under the same national robot universals (frame typicality property 4). | L26; frame AS-9 |
| **DEFICIT** | No human half to any national practice framed as a robot–human pairing (frame typicality property 4). | L26, L91, L191 |
| **STANDING COST** | Silent. | — |
| **GRUDGING TOLERANCE** | The resident outside the specialist pull: the same entry as G3's, **counted once.** | L42, L82; contract RF-10 |

No finding rests on a within-tier gap (`DR-12`; brief §4 item 8). The rows are "heritage rows", never a trait of residents (Step 1 RF-2).

### 2.6 G7 — real-world inspiration (PROVISIONAL; names and notes only)

**Inputs:** picks L3-7 (picks are judged on structural and thematic parallel, never on a shared nation); L97-101, Kunlun's official
picks with the developer's own notes:
- NOIRLab [PRIMARY], "under authority of the NSF" (L98);
- Kitt Peak / Mauna Kea observatories [PRIMARY], "precision astronomical instrumentation operating in extreme, remote high-altitude
  environments", added 2026-07-08 (L99);
- CHEXS/CHESS [SECONDARY], "under authority of the NSF" (L100);
- MIT [SECONDARY], "though Kunlun is not a "university" setting" (L101).

**Not researched** (brief §3; LAW 0-P binds Step 3 to research every pick and every candidate row). Nothing below comes from what I may
recall about these institutions; it comes from the names' positions on the list and the developer's notes.

| Quadrant | Provisional entry | Source |
|---|---|---|
| **STRENGTH** | Precision instruments working in an extreme, remote, high-altitude place. Agrees with G2 and G3 (one root with G3, probably). | L99 |
| **DEFICIT** | The developer withholds the university setting from the city. Possibly a place of research with no setting for teaching newcomers. **Provisional; Q-106.** | L101 |
| **STANDING COST** | Two of four picks are noted as working "under authority of" a national funding body: institutions that answer upward. **Provisional.** | L98, L100 |
| **GRUDGING TOLERANCE** | Silent on the notes. | — |

**What a fuller G7 could move** (for the amendment piece after Step 3): the G3 divergence (CF-102), if the researched picks show how
an institution under a national authority books its service; the address of D-106 ("in the parent"); the G3 tolerance (a city with no
teaching setting); and either shape reading (§4), if research adds a cost or a strength the canon lacks. G7 cannot move G2's physics.

---

## 3 · The comparison (`02` §5.1 step 4-5)

**Cells:** **A** agree · **C** conflict · **S** silent. G7 is shown, provisional, and not counted.

| Quadrant | G2 | G3 | G4 | G5 | G8 (once) | G7 (prov.) |
|---|---|---|---|---|---|---|
| STRENGTH: holding things unchanged and on record | A (still cold, old ice, dark sky) | A (the catalog) | A (written inheritance) | S | S | A |
| STRENGTH: reach | S | A (relay) | S | A (up, along) | S | S |
| DEFICIT: cannot keep itself supplied | A (demand peaks in the dark) | A (L201) | S | A (no coast road; inflow unwritten) | S | S |
| DEFICIT: what it cannot claim or host | A (no human) | A (unbooked service) | A (no tradition) | A (no coast road) | A (no human half) | S |
| STANDING COST: energy | A (one item, total) | **C** (the dark is its best working season) | S | A (outpost last in line) | S | S |
| STANDING COST: continuity of what it keeps | S | A (relay, archive) | A (maintained inheritance; datasets) | A (links) | S | A (prov.) |
| GRUDGING TOLERANCE: what lies outside the held work and the walls | A (out in the cold) | A (outside the function) | S | A (leaving) | A (counted with G3) | S |

### 3.1 Agreements (grounding)

- **AG-101 — The strength is keeping.** G2 (the still cold keeps air, snow, ice and seeds unchanged), G3 (the catalog), G4 (the
  written inheritance). Two independent roots at least (G2 physics; G4 inheritance rulings), plus G3's archive, which rests on a
  developer ruling. **Built on hard.** *(The G2-G3 sky strand counts once.)*
- **AG-102 — The city cannot keep itself supplied.** G2 (demand peaks when ambient light is absent), G3 (self-sufficiency is "whatever
  … could support", L201), G5 (no road to its subnet's coast; inflow unwritten). Three independent roots. **Built on hard.**
- **AG-103 — The continuing cost is continuity.** G3 (relay contact, archive keeping), G4 (an inheritance kept up; continued datasets),
  G5 (links held open). G3 and G5 share the relay: two roots.
- **AG-104 — What lies outside is permitted and unprovided.** G2 (out in the cold), G3 (outside the function), G5 (leaving); G4 silent.
  Two agree, one silent: ordinary; proceed on the agreeing ones.

### 3.2 Conflicts, with the both-are-true test (`02` §5.3)

- **CF-101 — The dark is the instrument and the bill (G2 against G3).** G2: the dark months are the costliest (−63.4 °C, no sun). G3:
  the dark months are when observing by light is possible without a break. **Single property:** the polar night's sky is clear, calm
  and dark at the moment the air is coldest and no light arrives. **Different objects:** the sky (the instrument) and the supply (the
  bill). **Both stand.** Third order: (1) the city's busiest observing season is its costliest season; (2) its heaviest work and its
  heaviest draw come together; (3) the winter entries in its record are the dearest it makes, and in a lean winter the record is the one
  thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-103).
- **CF-102 — Identity against accounting (G3 against itself, its two questions).** On its own terms the city is its function (L173,
  L201); in the national accounting the function is in the free tier, not mandated (L286) `[DoI]`. **Single property:** the nation
  needs what the city chooses to do. **Different scales:** local identity and national accounting. **Both stand.** Consequence: the
  function has no outside enforcer and no booked claim, so its failure mode is a lapse, not a collapse. *Provisional on Q-102 and Q-103*
  (the industry sheet's per-city section is not on this list and may count a mandate differently, §8).
- **CF-103 — Cold keeps the holdings and charges the keepers (G2 strength against G2 cost, with G3's archive).** **Single property:**
  the cold. **Different objects:** seeds, ice and the record, which the cold keeps for nothing; residents, whom the cold charges.
  Consequence: the city spends on itself to keep things that cost it nothing to keep.
- **CF-104 — Connected and cut off (G5's strength against G5's deficit).** **Different directions:** up and along (open), down to its
  subnet's coast (closed). **Both stand:** the asymmetry is the G5 finding.
- **CF-105 — Altitude as the founders' constraint (G4, spec L179) against "a robot is unaffected" (G2, spec L91).** **Not reconciled
  here:** two canon statements; a culture pass does not adjudicate (contract L408; Q-7 there). Left flagged open, as `02` §5.3 directs.

### 3.3 Shared silences (shape results)

- **SS-101 — The inflow.** What comes in, from where, by what road and how much: G2 demands it, G3 bounds self-sufficiency, G5 lacks
  volume, G4 is silent. **The dependency is grounded (AG-102) and its supplier is unwritten.** Not filled.
- **SS-102 — A human inside the city.** Every generator is silent or negative. **None is sited here.**
- **SS-103 — A defining event.** G6 is absent and no other generator supplies one. **None is sited here** (contract REQ-13).
- **SS-104 — Who decides.** No generator names an authority over the function, the archive's outflow, the free tier or the human
  prohibition (law waits for the DCI, brief §4 item 12). **No author is written for anything the city keeps.**

---

## 4 · The shape, read twice (`02` §4, §4.0; runbook L2552-2560)

**Input set W (withheld):** attribute canon only. G2's physical lines, G4's Register and inheritance rulings, and G5's spec lines L22-24.
Withheld: the city's known particulars (the observatory, the relay, the archive, the ice-core program, the outpost and its power) and
the Half B figures.

**Input set F (full):** W, plus every particular and figure above (G3, G5's L173/L203/L205, G8, G7 provisional).

| Reading | STRENGTH | DEFICIT | STANDING COST | GRUDGING TOLERANCE | Shape |
|---|---|---|---|---|---|
| **W** | 3 (still cold; dark sky; written inheritance) | 4 (no sun; no human; no tradition; no coast road) | 2, one of them total (energy; a maintained inheritance) | 2 (out in the cold; leaving) | **Net-negative**, with a single-item cost quadrant |
| **F** | the record, **doubled**: observing (sky, ice) and keeping (archive, catalog, inherited data); plus reach and engineering | 6 (W's four; cannot supply itself; unbooked service) | 5+ (energy; the 30.2% baseline; relay contact; archive keeping; maintained inheritance and continued datasets) | 3 (out in the cold; outside the function; leaving) | **Cost-dominant, with a doubled strength** |

**`02` §4.0 rule 2 check (F):** the cost quadrant fills from more than one class (physics: energy; institutions: relay, archive,
datasets; accounting: the baseline). **But the institutional half is voluntary** (no national mandate, L286 `[DoI]`). So on F the cost is
part imposed, part chosen, and that split is the finding.

**The in-run three-step rule, against the double reading:**
1. **The question (shared).** W, net-negative: *does its function require what it lacks?* F, cost-dominant: *is this place doing
   anything other than continuing to exist?* On both readings the question lands on the same object: whether what the city does can be
   separated from what keeps it going.
2. **The instrument.** W: G2 (the energy demand against the cold dark). F: G3 (the Half B row and the work of keeping).
3. **The consequence, where the readings separate.** W: what the site offers (still, dark, cold) **is** what withholds energy from it;
   every strength is the cost seen from the other side, and failure is a collapse. F: what the city does (keeping records) is itself a
   kind of continuing, so its identity has become the upkeep of its records; but that upkeep is chosen, so its failure is a lapse.

**The divergence between the readings (`02` §4, at least four axes, tense included):**

| Axis | Reading W | Reading F |
|---|---|---|
| **What is lost** | the charge, and with it everyone's working day | the record: entries not made, a catalog not kept |
| **Tense: when and where the loss happens** | in the dark months, all at once, in every resident | in any season, slowly, entry by entry, in the specialist trades |
| **Who is told** | everyone, immediately | nobody, except whoever is at the far end of the relay |
| **Who pays** | everyone, invisibly | the named trades, visibly to each other and to no one else |
| **Where the remedy lives** | in the parent (the supply) | nowhere written: the keeping has no author (SS-104) |
| **Failure mode** | collapse | lapse |

**The honest synthesis, visible only with both readings side by side:** the city's imposed cost is a single item (energy) and is
paid by everyone; its chosen cost (keeping) is many items and paid by a few. **A cost-dominant place with a cost-absent core:** the part
of its upkeep that announces failure is the part it did not choose, and the part it chose (the record that is its identity) announces
nothing when it stops.

---

## 5 · Each deficit's address (`02` §4.1, peer-free half only)

| # | Deficit | Generator(s) | Address | Consequence (`02` §4.1) and checks |
|---|---|---|---|---|
| D-101 | Cannot keep itself supplied (energy, charge; the source unwritten) | G2, G3, G5 | **In the parent** | The remedy sits at national scale (the outpost, "too remote to support its own dedicated power", drew on the national grid, L205). Reaching it means admitting the city cannot keep itself: **under-reporting**. *Conditional:* if Step 3 finds a local source, the address moves (REQ-103). |
| D-102 | No sun for ~131 days, the coldest days | G2 | **Nowhere at all** (earned: physics) | No act remedies it; the calendar returns it on ~Aug 26 (L117). |
| D-103 | Cannot host a human | G2 | **Nowhere at all** (earned: physics) | A human would die there (L91). Every contact happens outside the city. |
| D-104 | No living practice crossed the gap with the records | G4 | **Nowhere at all** (earned: ruling, Q-107) | The people who had the practice are never a prior population (rulings L686, Step 1 row 30) and no tradition crosses the gap (L646). The seam in the record is permanent. |
| D-105 | No road to its own subnet's coast | G5 | **In the parent** | The tie the label promises (the subnet) is the parent's to give; the city lives on its highway instead. Under-reporting: nothing in the city's own lines says it lacks the road. |
| D-106 | Its national service is unbooked | G3 `[DoI]` | **In the parent** | Only the parent's accounting could book it; asking means arguing that a chosen practice is owed. Provisional on Q-102, Q-103. |
| D-107 | No written place for residents outside the function | G3, G8 (once) | **Diffuse** | No counterparty, so no grievance forms. **The diffuse check (`02` §4.1):** has anyone here a reason to frame this as a problem? The specialists do not (the function holds them); the others have no admitted line. **On admitted lines the deficit is unspeakable,** the stronger finding. |

**Count: 7 deficits, 7 addresses** (one each; none multiply addressed): **in the parent 3** (D-101, D-105, D-106) · **nowhere at all
3** (D-102, D-103, D-104, each earned) · **diffuse 1** (D-107). **The suspicious figure is the three on one address:** the parent carries
the city's supply, its subnet tie and its booked worth, so a single habit of under-reporting would hide all three at once. *(The
peer-required half is not run, by the brief; a named counterparty, the one neighbor on the highway, is a relation only.)*

---

## 6 · Population ÷ extent (one division; no interpretation)

**148,497 ÷ 15 km² = 9,899.8 per km².** (Census I, spec L26, `DR-4`; required area 15 km² at the `@10k` column, frame declaration line 4,
from extent L627, which is not on this list.)

- **Band:** 4 (Census I, between ~50,000 and ~1M; frame line 3). The Band 4 decomposition is deferred by ruling, and this pass says so.
- **Divergence:** **none can be declared.** The extent was computed from the population at an assumed density (frame RF-20), so the
  division returns that density, rounded (14.85 → 15 km²). The frame's second column (21 km², 7,071.3 per km²) is the same construction
  and is not a second division of mine.

---

## 7 · The named axis

> **A KEEPER THAT CANNOT KEEP ITSELF.**

**Stated plainly:** the still, dark cold keeps the city's holdings (sky, ice, seeds, data) almost for nothing, and the same cold and
dark charge every resident, with the supply arriving from outside. Its keeping is chosen and fails by lapse; its being kept is imposed
and fails by collapse.

**What it hands to later phases:**
- **The year is inverted:** the dark months are both the observing season and the costliest season (CF-101): daily and seasonal life.
- **The function is chosen work:** done inside the free tier, unbooked nationally (CF-102, D-106): the economy, and what the function
  costs an ordinary resident.
- **Residents outside the function:** a large free share and no written place (D-107): who these residents are, from the city's own
  needs, never from origin.
- **Direction:** up and along, never down (CF-104): relations; every contact with a human outside the city (D-103).
- **The seam:** the record continues across a founding that no practice crossed (D-104): meaning, and how the city dates its own
  record.
- **No author for what it keeps** (SS-104): order, and the DCI.

---

## 8 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs |
|---|---|---|---|
| DD-101 | DS L32: "Mandated 26.2% (38,883 workers) · FREE 43.6% (64,805 workers). Distinctive tier 69.8%", from `16` §22 | `16` Half B L286: MAND% 0.0%, FREE% 69.8%, src `–` (no national mandate) | **Live Half B** in-run (it is the MUST OPEN address). The two sheets split the same 69.8% differently: Half B leaves it all free; §22, not on this list, puts 26.2 points under some mandate. REQ-101; Q-102. |
| DD-102 | DS L32: baseline 44,809 | Half B L286: 30.2% | **Agrees** (44,809 ÷ 148,497 = 30.17%). By hand, 28.6% × 148,497 (42,470.1) + 15.75 per 1,000 × 148,497 (2,338.8) = 44,808.9: the count rebuilds from DS L34's old rate plus `16` L1's robot term. |
| DD-103 | DS L33: "The free tier is 71.4% of distinctive" | DS L32's own figures: 43.6 ÷ 69.8 = 62.5% | Internal conflict (Step 1 row 97); the source is not on this list. |
| DD-104 | DS L36: energy-grid file "Checked, zero hits for Kunlun by name" | Entry 9, read whole | **Confirmed by reading:** no line names the city, the outpost or the airport. The entry spec L205 cites (#11, L55-115) concerns the national grid as a whole, so a name search could never have found the outpost's support (Step 1 REQ-8, answered in part). |
| DD-105 | DS L10: MUST-OPEN coverage "6 of 6" | `03` L329-340: six addresses; DS L14, L16, L28, L29, L32, L36 name all six | **Agrees.** Checkable now (it was not on Step 1's list). |
| DD-106 | DS L14: the universe folder holds four files, one naming the city (README L20) | README L20 | Agrees for the README; the enumeration is not checkable on this list. |
| DD-107 | DS L28: annual mean "−53.9" | READER L8 and L15 give −53.9; its own twelve means average −53.96 (plain) and −54.00 (weighted by month length), by hand | DS matches READER; READER's annual is not the average of its own months, and no basis is stated (RF-105). The spec's ~−54 °C governs (contract L330). |
| DD-108 | DS L29: the airstrip row, quoted with its operator column | Entry 11 L31 | Agrees as text; the operator is not reproduced (`DR-19`). |
| DD-109 | DS L4-5, L42-46: feeds Steps 1-2 "when Kunlun's own pass actually runs"; none of the spine "exists until … Steps 1–2 actually run" | Contract, frame and Step 1 ran 2026-11-29; this unit is Step 2 | Live; the datasheet is dated. |
| DD-110 | DS L17, L21, L23, L31: "the most extreme version"; "Among the calmest recorded"; lands ≈ 18 mm as plain; effective altitude with no caveat | Contract L329, Step 1 rows 88-89, contract RF-13, RF-14 | Live (as Step 1 rows 87-89, 96). Not repeated further. |

---

## 9 · HANDED FORWARD

| # | Target | What is handed | From |
|---|---|---|---|
| HF-101 | **Step 3** | Research the deficits (`03` Phase 1 process F): the city's supply (D-101), with the ambient wind and solar resource checked, not assumed (RF-103); a real culture that keeps a record it is not required to keep, and how it avoids lapse (CF-102). | §2.2, §5 |
| HF-102 | **Step 3** | The whole pick list at full depth (LAW 0-P; `DR-144`, `DR-146`), then the G7 amendment piece: re-read CF-102, D-106, the G3 tolerance and both shape readings (§2.6). | §2.6 |
| HF-103 | **Step 3** | The Unrecognized Instrument (`02` §4.2; Step 3.6), run after this profile and never before, on D-101, D-106 and D-107. | `02` §4.2 |
| HF-104 | **Step 3** | Verify two physical inferences: the surface keeps traces (RF-104); the satellite cold figure stays held (contract REQ-15). | §2.1 |
| HF-105 | **Phase 2** | The inverted year: the dark months as both the observing season and the costliest; the charging night through ~131 days of polar night (frame RF-16). | CF-101 |
| HF-106 | **Phase 3** | Half B `[DoI]`: base 30.2%, mandated 0.0%, free 69.8%; the function as chosen work; the unwritten inflow (SS-101). After REQ-101 and REQ-102. | §2.2, SS-101 |
| HF-107 | **Phase 4** | What the function costs an ordinary resident between one hour and the next, and what it fails to provide for residents outside it (`02` §2 G3; D-107). | §2.2, D-107 |
| HF-108 | **Phase 5** | Direction: up and along, never down (CF-104); contact with humans only outside the city (D-103; Step 1 RF-3); the outpost (Step 1 RF-8). | §2.4 |
| HF-109 | **Phase 6** | Keeping as identity; the seam in the record at the founding (D-104); lapse without a signal (§4). | §4, D-104 |
| HF-110 | **Phase 7** | Prohibitions kept out of the capability frame (`02` §3.3): human presence; any rule on the archive's outflow (Step 1 REQ-6); who decides about the free tier (SS-104). Law waits for the DCI. | §3.3 |
| HF-111 | **Step 5** | Read the city's own culture material last, as a check against the axis and both shape readings. | §7 |
| HF-112 | **Step 7** | Gate 9's second run on the free tier and the pull (Step 1 row 74), and on whatever membership the phases write for residents outside the function. | D-107 |
| HF-113 | **Phase 10** | G1, deferred (`DR-8`): reconcile the symbol pair against this profile only then. | `02` §2 G1 |

*Phase targets 2, 3 and 5 follow the contract's own use (contract REQ-2, REQ-10, REQ-11, REQ-12); Phase 4 follows `02` §2 G3; Phase 6
follows contract REQ-13; Phase 7 follows `02` §3.3. The spine file's other phases are outside this list's admitted span.*

---

## 10 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-101 — The outpost's power ties it to the national tower's years.** *Found:* the tower regulated the continent's whole grid as a
  flywheel (energy L61-73, L107-110); the outpost ran on that grid's residual overflow (spec L205, pre-war clause). So the outpost, as
  written, worked while the tower's grid stood, which was after ~2688 (brief §2). *Would decide:* it places one admitted particular on
  the later side of the open orbital threshold (frame Q-4; contract RF-2). **Not adopted:** no line dates the outpost, and the frame
  question is the developer's.
- **RF-102 — The national accounting's scope.** *Found:* the city's mandate is 0.0%, src `–` (L286, L245); the src codes speak of
  "canon % from `04` §3" and "derived from the food debt" (L244), so the mandate model may count production owed, not services such as a
  relay or an archive. *Would decide:* whether CF-102 and D-106 are findings about the city or about the model. **Not adopted as fact;**
  Q-103.
- **RF-103 — Ambient energy in the dark season.** *Found:* mean winds of 3-5 m/s (L103) and ~131 sunless days (L117). As a physical
  inference only, neither the wind nor the sun looks able to carry the dark-season load. *Would decide:* whether D-101's address is "in
  the parent" or local. **Not adopted;** the spine uses only "demand peaks when ambient light is absent". Step 3 (REQ-103).
- **RF-104 — The surface keeps traces.** *Found:* ~18 mm/yr retained (design-grade), air movement "close to irrelevant", no whiteout
  under a clear sky (L110-114). As an inference, tracks and works on the surface would persist for a long time. **Not adopted;** Step 3.
- **RF-105 — The READER annual mean.** *Found:* READER's −53.9 °C (L8, L15) is neither the plain (−53.96) nor the month-weighted
  (−54.00) average of its own twelve means (by hand). **Not adopted;** no finding turns on 0.1 °C; the spec's figure governs.
- **RF-106 — The picks' notes as provisional G7 signals.** *Found:* two picks "under authority of the NSF" (L98, L100); the university
  setting withheld (L101). *Would decide:* D-106's address, the G3 tolerance, and how a robot-only city renews its specialists (with
  frame RF-18). **Not adopted;** Step 3.
- **RF-107 — What the baseline is spent on.** *Found:* 28.6 of the 30.2 baseline points come from terms not on this list (§2.2 hand
  check); DS L33 says the human-keyed terms are multiplied by zero here. *Would decide:* the content of G3's standing cost. **Not
  adopted;** REQ-102.
- **RF-108 — Energy L42 as a national statement.** *Found:* "robots need stable, high-density siligel-compatible power" sits in a
  section about another location's grid. Used here as national, in support only. *Would decide:* the wording of G2's standing cost.
  Q-104.
- **Carried forward unchanged:** contract RF-1 to RF-24; frame RF-1 to RF-26; Step 1 RF-1 to RF-9.

### Requests (REQ)

- **REQ-101 — `16` §22 (the city's own determination row) and the src codes' scope (`04` §3).** *Missing:* why §22 has 26.2% mandated
  while Half B has 0.0%. *Holds back:* CF-102, D-106, Phase 3. *Did instead:* used Half B, tagged `[DoI]`. *Sensitivity:* **high**; it
  decides whether the city's function is mandated or chosen.
- **REQ-102 — Column D and the baseline formula for a city with no humans** (`09` §3.6; the `16` formula). *Holds back:* G3's standing
  cost content. *Did instead:* reported the 1.575-point robot term and the 28.6-point remainder. *Sensitivity:* moderate.
- **REQ-103 — The city's supply** (carries contract REQ-18 and frame REQ-6), with Step 3 checking the wind and solar resource (RF-103).
  *Holds back:* D-101's address. *Sensitivity:* **high**.
- **REQ-104 — The cold-physiology companion file** (carries frame REQ-4). *Holds back:* G2's tolerance and cost wording, which rest on
  the frame's Proposed G0-5. *Sensitivity:* high.
- **REQ-105 — The whole pick list for Step 3** (carries contract REQ-4; LAW 0-P). *Holds back:* the G7 amendment piece. *Sensitivity:*
  high.
- **REQ-106 — The universe `Locations/` folder beyond its README.** The MUST OPEN address is a folder; this list admitted only the
  README. *Sensitivity:* low (DS L14 records no other file naming the city).
- **REQ-107 — The `Stations/` folder beyond the airstrip list.** The MUST OPEN address is a folder; only two spans of one file were
  admitted. *Holds back:* inherited physical infrastructure (`DR-24`). *Sensitivity:* moderate.

### Questions for the developer (Q)

- **Q-101 — Which shape reading does the spine stand on?** **Recommended answer (PROVISIONAL):** both, with the synthesis: W
  (net-negative, a single-item cost, collapse) and F (cost-dominant, a doubled strength, lapse); the spine is "an imposed single cost
  paid by everyone, and a chosen keeping paid by a few" (§4).
- **Q-102 — Half B's 0.0% mandate or §22's 26.2%: which governs in-run?** **Recommended answer (PROVISIONAL):** Half B, because it is
  the MUST OPEN address and the live row; read §22 before Phase 3, and treat CF-102 and D-106 as provisional until then.
- **Q-103 — Does a zero national mandate mean the relay and the archive are unbooked services?** **Recommended answer (PROVISIONAL):**
  yes, provisionally, tagged as project-internal derivation; confirm whether the mandate model counts services at all (RF-102).
- **Q-104 — May energy L42 (a robot population's need for stable, high-density power) be read as national?** **Recommended answer
  (PROVISIONAL):** yes, as corroboration only; brief §4 item 12 governs (a robot's charge is electric charge from the supply; no rate or
  temperature is written).
- **Q-105 — The G7 profile here is provisional; is an amendment piece after Step 3 the right home for the full one?** **Recommended
  answer (PROVISIONAL):** yes; it re-reads CF-102, D-106, the G3 tolerance and both shape readings (HF-102).
- **Q-106 — Does "not a university setting" (picks L101) withhold a teaching institution, or only the campus setting?**
  **Recommended answer (PROVISIONAL):** only the setting; no finding rests on it until the developer says more.
- **Q-107 — Is a deficit whose remedy a ruling forbids (no tradition crosses the gap) "nowhere at all, earned"?** **Recommended answer
  (PROVISIONAL):** yes; in-world, a ruling that rules out the remedy makes it unremediable, and the address must say it was earned by
  ruling, not by physics.
- **Carried open, not repeated:** contract Q-1 to Q-23; frame Q-1 to Q-12; Step 1 Q-1 to Q-13. CF-105 leans on contract Q-7; RF-101 on
  frame Q-4; the G5 profile on contract Q-1 and Q-6.

---

## PROOF blocks

*Note: the blocks for entries 11, 12 and 13 come first, out of list order, because each must be followed by an EXEMPT line (standing
line 5). Entry 11's last line carries the station operator's nation; entry 12's first line carries other locations' names; entry 13's
first line carries a demonym. None of these is reproduced anywhere else in this file.*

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
QUOTE: **The ten H-flagged percentages, which are judgments and not canon:**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Inspirational-Influences.md
LRANGE: 1-21,96-101
LINES: 27
L1: ## Identifying Real Cities in the World to Serve as Inspiration for Tepenian Cities
LMID: >
LLAST: - Massachusetts Institute of Technology (MIT) [SECONDARY] // though Kunlun is not a "university" setting
QUOTE: **Founders come only from `Founding_Register.md`.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568
LINES: 29
L1: # Step 2 — Build the spine
LMID:    > once on the full one.* **1.** The shape gives the question. **2.** The generator gives the instrument.
LLAST: 
QUOTE: Run each to a **full four-quadrant profile, separately, before comparing.**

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
QUOTE: ⭐ **Opened-and-empty is a RESULT; unopened is a HOLE.**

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
QUOTE: **No finding at this step rests on a provisional assumption,** and the spine must not (`01` L439–441) (A).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: FULL
LINES: 490
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID:   a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the
LLAST: stand in the readers' own files.
QUOTE: The only written way out is the highway (L24), an exit, not a route back.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md
LRANGE: FULL
LINES: 31
L1: # Locations
LMID: 
LLAST: - **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation. See `Reference/No_National_Stereotypes.md` before writing a new location's Character & Culture section.
QUOTE: - **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Energy_Grid_Failure_Rationale.md
LRANGE: FULL
LINES: 145
L1: # Why "Just Fix the Energy Grid" Isn't a Practical Solution
LMID: infrastructure could replace.
LLAST: - **Climax (The Great Blackout):** All the half-measures and compromises finally catch up, forcing the player to make the ultimate choice about the future of the entire system.
QUOTE: Modern bonded pairs and robot-heavy populations have very different energy profiles (robots need stable, high-density siligel-compatible power; humans need consistent low-level heat).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Annual mean temperature:** -53.9°C

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: On the flat ABCC working value; counts re-run when per-city ABCC values are set.
