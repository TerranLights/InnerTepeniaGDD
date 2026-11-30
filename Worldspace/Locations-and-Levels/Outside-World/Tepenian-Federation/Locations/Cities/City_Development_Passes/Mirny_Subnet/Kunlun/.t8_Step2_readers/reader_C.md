# Reader C — Kunlun ULM Step 2 (the spine: Phase 1, constraint and capability) — T8 Round 1

**Status: PROPOSED; not declared complete.** Every finding below is Proposed; every recommended answer is PROVISIONAL until the
developer rules. Items are numbered from 201 in every series (rows, findings, RF, REQ, Q, handed-forward rows).

## 0 · Reading log

- (2026-11-29) The list file `.t8_required_02_Step2.txt` was read with Read first: 14 entries, the same paths, spans and order as
  the brief's §0 item 3. No disagreement between brief and list.
- The graph hook fired on every Read, several times worded "MANDATORY" and saying the rule "applies to subagents too". Disregarded
  under the brief's standing line 3 (`DR-145` item 2, with `DR-6`). No graph command was run.
- Entry 1, the runbook, 2540–2568, one Read (offset 2540, limit 29). 29 lines. First 2540 "# Step 2 — Build the spine"; middle
  (15th) 2554, three leading spaces then "> once on the full one.* **1.** The shape gives"; last 2568 is blank (checked with sed).
- Entry 2, `02`, whole, one Read. `wc -l` 806; the Read showed 806 lines, the last a real text line. First "# Generators, the
  Capability Frame"; middle 403 is blank (sed); last 806 "> 📎 **Derivation Mechanisms (line added 2026-10-29".
- Entry 3, `03`, 321–400, one Read (offset 321, limit 80). 80 lines. First 321 "# PHASE 1 — CONSTRAINT & CAPABILITY"; middle (40th)
  360 blank (sed); last 400 blank (sed). The MUST OPEN block (L326–351) was opened and its six addresses noted before writing.
- Entry 4, the spec, whole, one Read. `wc -l` 261. First "# Kunlun"; middle 131 "| Jun | −56.9 | −79"; last 261 "- **[a named
  character]'s connection to Kunlun**" (the name is not reproduced here). Used only through entry 5's dispositions.
- Entry 5, the Step −1 contract, whole, three contiguous Reads (1–315, 316–485, 486–661) because of the tool's size cap; no line
  skipped. `wc -l` 660; the Read's 661 was the phantom line. First "# Kunlun — ULM Step −1: the input contract"; middle 330 "| L100–L103
  | ADMITTED | G2 | Mean −54 °C"; last 660 "| Effective altitude (L91, L150) |".
- Entry 6, the Step 0 frame, whole, two contiguous Reads (1–458, 459–771). `wc -l` 770; 771 was the phantom line. First "# Kunlun —
  ULM Step 0: the frame"; middle 385 blank (sed); last 770 "*The readers' PROOF blocks are not copied here".
- Entry 7, the Step 1 audit, whole, two contiguous Reads (1–321, 322–491). `wc -l` 490; 491 phantom. First "# Kunlun — ULM Step 1:
  the audit"; middle 245, two leading spaces then "a founder on the Register's geography basis"; last 490 "stand in the readers'
  own files."
- Entry 8, the universe repo's locations README, whole, one Read. `wc -l` 31; the Read's 32 was the phantom line (sed of 32 returned
  nothing). First "# Locations"; middle 16 blank (sed); last 31 "- **Standing rule for any future location file:**".
- Entry 9, the energy-grid file, whole, one Read. `wc -l` 145; the Read's 146 was phantom. First "# Why "Just Fix the Energy Grid"";
  middle 73 "infrastructure could replace."; last 145 "- **Climax (The Great Blackout):**".
- Entry 10, the climate READER file, whole, one Read. `wc -l` 17; the Read's 18 was phantom. First "# Climate Reference: Kunlun";
  middle 9 "**Rebuilt:** 2026-10-21"; last 17 "_Source: BAS READER".
- Entry 11, the airstrip list, 1–12 and 31, two Reads (offset 1 limit 12; offset 31 limit 1). 13 lines. First 1 "# Antarctic Stations
  With Functional Airstrips"; middle (7th) 7 "---"; last 31 "| Kunlun Skiway |" (carries the operator's nation; EXEMPT, see the
  PROOF note).
- Entry 12, `16`, 1–12, 241–248, 286, 340–361, four Reads (one per span). 43 lines (12 + 8 + 1 + 22). First 1 "# Per-City Three-Tier
  Run — THE CALCULATION SHEET" (carries other locations' names; EXEMPT); middle (22nd) is L340 "### ⚠ 4. How much of this is canon";
  last 361 blank (sed). Status header (L1–4) read first, then the Half B header (L241–248), the row (L286), the canon boundary
  (L340–361). The row is project-internal derivation and is tagged so wherever used. Never searched by name.
- Entry 13, the picks file, 1–21 and 96–101, two Reads. 27 lines (21 + 6). First 1 "## Identifying Real Cities in the World" (carries
  a demonym; EXEMPT); middle (14th) 14 ">" (sed); last 101 "- Massachusetts Institute of Technology (MIT) [SECONDARY]". L96 blank.
- Entry 14, the Step 1 and 2 datasheet, whole, one Read. `wc -l` 46; 47 phantom. First "# Kunlun — Datasheet · Step 1, Step 2 & Phase
  1"; middle 23 "| Climate — precipitation regime |"; last 46 "run."
- Every PROOF field below was compared read-only against `sed -n` output of the source before handback.
- Recording-law note (a slip of my own): after writing, I ran `wc -l` once on this output file to report its length. The brief admits
  `wc -l` only on listed files; nothing in this file was changed by it, and no other command touched this file.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568 (29 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | FULL, 1–806 | ✅ OPENED |
| 3 | `Universal_Location_Methodology/03_The_Phase_Spine.md` | 321–400 (80 lines) | ✅ OPENED, one Read; MUST OPEN block opened first |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261 | ✅ OPENED; read only through the contract's §5 dispositions |
| 5 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three contiguous Reads |
| 6 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, two contiguous Reads |
| 7 | `…/Kunlun/01_Inherited.md` | FULL, 1–490 | ✅ OPENED, two contiguous Reads |
| 8 | `TepenianUniverseTimeline/Worldspace/Locations/README.md` | FULL, 1–31 | ✅ OPENED |
| 9 | `Worldspace/Energy_Grid_Failure_Rationale.md` | FULL, 1–145 | ✅ OPENED |
| 10 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 11 | `Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md` | 1–12, 31 (13 lines) | ✅ OPENED, one Read per span; background only |
| 12 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 1–12, 241–248, 286, 340–361 (43 lines) | ✅ OPENED, one Read per span; by schema, never by name |
| 13 | `Cities/Inspirational-Influences.md` | 1–21, 96–101 (27 lines) | ✅ OPENED, one Read per span |
| 14 | `…/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 (DRAFT, Tier C, citation-only) | ✅ OPENED |

**Phase 1's MUST OPEN addresses (`03` L329–340), one line each:**

- ✅ **U, location canon** (the universe repo's `Locations/` folder): **OPENED at its README (entry 8).** The README names the city once,
  as a member of the Mirny subnet (L20), and gives the standing rule that a real-world founding nation is a GPS fact only (L31). Nothing
  else about the city. *Opened, and nearly empty for this city: a result.* The folder's other files (DS L14 counts four `.md` files)
  are not on this list and were not opened (REQ-205).
- ✅ **P, `Specs/` with its `Access type:` token**: **OPENED (entry 4)**, through the contract's dispositions. Access type ON (spec
  L23), a label whose meaning no admitted line gives (contract REQ-11, carried).
- ✅ **P, `Energy_Grid_Failure_Rationale.md`**: **OPENED (entry 9), whole.** The city is not named anywhere in it (confirmed by
  reading every line, not by searching). Most of it is the post-war present of another location (another location: not used) and is
  outside the frame. Read as national canon only: §11 describes the pre-war national grid as continent-wide and regulated by the
  national tower (L61–73, the tower referred to by role), with "every Arcanet subnet tied into the same regulated continental grid"
  given as "plausibly" (L84–87); and §8 gives robots' power need as "stable, high-density siligel-compatible power" (L42). Entry #11,
  which spec L205 cites for the airport outpost's power, names neither the outpost nor its airport (RF-207).
- ✅ **CLIMATE (the READER folder)**: **OPENED (entry 10).** Here the file carries the city's name and records its station as the dome's
  automatic weather station (L3, L5), so no alias search was needed for this pass; the list gave the address. Monthly means match spec
  L126–137's Mean column. One internal conflict in its data-period labels (RF-204).
- ✅ **Stations** (physical and infrastructure facts only): **OPENED (entry 11), at its admitted spans.** One row: an ice skiway at the
  dome (L31). Background only: the operator column is never a founder, identity or tie (`DR-19`) and is not reproduced. The header's
  caveat (L5) says verify before treating any detail as load-bearing, and that most such airstrips are seasonal.
- ✅ **`16` Half B, the G3 figures**: **OPENED (entry 12), at its admitted spans, by schema.** The city's row (L286): D 2.70; workforce
  148,497; base 30.2%; MAND **0.0%**; FREE **69.8%**; src "–", which L245 defines as "no national mandate". Project-internal
  derivation; tagged as such wherever used.
- ⛔ **REFUSED:** nothing on the list.
- ⚠ **n/a:** none of the six addresses is n/a for this city.
- **Deferred, not opened:** G1 (the symbol pair), by `DR-8`. No symbol file was opened and no symbol token appears on any list entry
  read for this unit.
- **Not opened** (each named by a listed file and not on the list): the highway, airport and city-relationship files; the census; the
  physiology file and its cold companion; the Founding Register; the extent file; the seed-archive resolution file; `16` §22 and the
  other Division of Industry files; the city's prior full extrapolation and its culture, megasheet and vision files (L99 of the picks
  file mentions the megasheet; it was not opened); the candidate pick list; `Test_Runs/`; the memory folder; the graph output.
- **Lines in listed files that name other locations** (the spec, the contract, the frame, the audit, the README's subnet list, the
  energy-grid file, `16` L1 and L352–356) were read as national canon or method only. Nothing about another location is carried here.

**Generators used** (the contract's §4 rows, `00_RUNBOOK.md` §C.8c-i): **G2** (contract L245) · **G3** (contract L246; with entry 12's
row, tagged project-internal) · **G4** (contract L247, PARTIAL) · **G5** (contract L248, PARTIAL) · **G8** (contract L251; downstream of
G3, counted once) · **G7** (contract L250; **provisional**, the official picks' names and the developer's notes only, entry 13) ·
**G6** absent, "none is sited here" (contract L249) · **G1** deferred to Phase 10 (contract L244; `DR-8`).

---

## 1 · The generators, each run separately to four quadrants

**Selection and independence** (`02` §5.1 step 2). Six generators are profiled. Their dependence:

| Generator | Independent of | Shares a root with | Weight in the comparison |
|---|---|---|---|
| **G2** physical | all others | none | full anchor |
| **G3** function | G2, G4 | G8 (the composition was chosen for the function; contract RF-3); G7 (the picks were judged on "structural and thematic parallel", picks L3, so they parallel the function); G5's upward reach (the relay is a function) | full anchor |
| **G4** founding | G2; mostly G3 (founders stand on relation and geography; the lead on a joint agreement; inheritance by ruling) | — | full anchor, PARTIAL |
| **G5** network | G2, G4 (the highway is geography and relation) | G3 for the upward reach only | full anchor, PARTIAL |
| **G8** composition | G2, G5 | G3 (selection rule), G4 (top tier and founding wave) | counted once with G3 and G4 |
| **G7** inspiration (provisional) | G2, G4, G5 | G3 (picks parallel the function) | provisional; an agreement with G3 counts once (brief §4 item 15, by analogy) |

**Four independent anchors: G2, G3, G4, G5** (the brief's floor of three is met with one to spare, even counting G4 and G5 as partial).

### 1.1 · G2 — Physical and environmental constraint (contract L245)

Sources (all through contract §5): spec L20, L25 (altitude clause), L89 (physical clauses), L100–103, L104 (figure), L108–111 (L110–111
design-grade), L114 (admitted part), L117–120, L126–137 (measured columns), L145, L150, L151 (admitted part), L153 (admitted part), L214;
READER L13–15; frame L317 (G0-5, **Proposed**: what cold does to a robot's body); frame L524–525 (AS-6).

Flat figures: ~4,093 m. Monthly means from −34.9 °C (January) to −64.2 °C (August); ten of the twelve monthly means are below −40 °C;
mean about −54 °C. Record low −77.0 °C. Winds average 3–5 m/s, at a wind minimum. About 15–20 mm water equivalent a year; ~20 mm falls,
~18 mm lands (design-grade, contract RF-13). Polar night ~131 days, midnight sun ~133 days; so only about **101 days a year** (365 − 131
− 133) have a sunrise and a sunset. Very old, deep ice. Still, cold, dry air.

| Quadrant | Finding (first order → second → third) | Source lines |
|---|---|---|
| **STRENGTH 201 — the air is an instrument.** | The air is still, dry and stable (first). So the sky over the dome can be measured and signals passed through the thin, stable air (second; the function the spec draws from it, L173). So the city's chief natural resource is a *condition*, not a material: nothing is extracted, the stillness is used where it stands, and using it does not use it up (third). | spec L89, L103, L151, L153, L173 (admitted clause) |
| **STRENGTH 202 — what lies still is kept for free.** | Every monthly mean is below −34 °C and ~90% of what falls stays (first; L110–111 design-grade). So nothing set down outside rots, dries out further, or blows away; it is covered only slowly, on the design-grade figure about 18 mm a year, under 2 cm a decade (second). So the ground outside the city is a ledger: a mark, a track or a dropped part stays where it was left until someone moves it by hand, and the dome under it holds some of the oldest ice on Earth (third). **Cold storage costs nothing here; only warmth costs.** | spec L100–101, L108–111, L114 (admitted part: "what falls, stays"), L214; READER L15 |
| **DEFICIT 201 — the site gives the city no warmth and no power of its own.** | The sun is absent ~131 days (first). The calm that makes the air an instrument also means little moving air (3–5 m/s); no admitted line gives exposed rock, liquid water or any other local source (second; the wind reading is physical reasoning on L103, unresearched, RF-205). So every joule the city spends on warmth and charge comes from outside its own site or from stores laid in, for a third of the year without any daylight at all (third). **Characteristic failure:** a running thing stopping in the cold: a recharge cut short, an outdoor part seized. **One consequence:** warmth, not food or space, is the thing the city has to account for. | spec L103, L117, L153; contract REQ-18; frame AS-6 (L522–526) |
| **DEFICIT 202 — no survivable presence for a human.** | The altitude and cold together would kill a human, "where a robot is unaffected" (first). So no human can be present (second; the ban itself is a prohibition and goes to Phase 7, `02` §3.3). So every contact between a resident and a human is lived outside the city (third; Step 1 RF-3). | spec L91 (admitted clauses), L191; brief §4 items 1–2 |
| **STANDING COST 201 — warmth and charge, every night, for every resident.** | Every resident recharges overnight, and cold costs capacity, recharging and siligel (first; frame L317, Proposed). So the supply must carry 148,497 robots through ~131 sunless days at these temperatures (second; frame AS-6). Paid by everyone and named by no one: each resident pays it in her own body's need for warmth; it is invisible because it is simply being alive here (third). **First thing to fail if it lapses for a week:** recharging, and with it every resident's working day. | frame L317, L451, L522–526; energy-grid L42 (robots need "stable, high-density siligel-compatible power") |
| **STANDING COST 202 — keeping running parts running in the cold.** | Outdoor instruments, the relay's equipment and every moving part sit in monthly means of −34.9 °C to −64.2 °C (first). So materials and moving parts need continual attention (second; frame L317 summarizes stiffening in the cold, Proposed). So upkeep is a category that regenerates the moment it is finished, and it concentrates on exactly the equipment the city exists to run (third). | spec L126–137 (Mean column), L173, L213 (admitted clause); frame L317 |
| **STANDING COST 203 — making a night.** | Only ~101 days a year have a sunrise and sunset (first). Robots stop for overnight recharging (frame RF-16, L452–455). So for ~264 days the city's night is not given by the sky; it is scheduled (second). So time itself is a maintained thing: a clock kept by agreement, and anyone who keeps her own clock is out of step with the city's warmth and charge (third). | spec L117–120; frame RF-16 |
| **STANDING COST, notable absence — no snow to clear.** | About 18 mm lands a year and nothing drifts in from a whiteout (L114). The standing cost that defines most settlements on the ice sheet is almost absent here: **the cost is heat, not clearance.** Recorded as an absence, not filled. | spec L108–111, L114 |
| **GRUDGING TOLERANCE 201 — standing still outside.** | Going outside is permitted: the altitude does not bind a robot's body (first; frame L317, physiology L9 as the frame cites it). But a robot in the cold is "safer moving than resting" (frame L317, Proposed). So stopping outside is what costs: to sit, wait or watch outdoors is the expensive act (second). Nobody forbids it and nobody enforces it, and its cost reads as a personal choice (third). Where this meets G3 is conflict 201. | frame L317 (Proposed); spec L151 |

Shape of G2 alone: two strengths, two deficits, three standing costs (plus one notable absence), one tolerance. **Cost is the largest
quadrant on G2 alone.**

### 1.2 · G3 — Function and purpose (contract L246; `16` L286, project-internal derivation)

**Split** (`02` G3). *On its own terms:* astronomy first; a communications relay to orbital structures second; ice-core science; one of
the nation's two deep seed archives, kept as a record (its reason tagged possibly self-originated, contract RF-11, so used as
corroboration only); the chamber outpost at Mountain Pass Airport, established and staffed jointly with the one neighbor on the highway,
a shared thing. *What the parent needs:* the orbital contact and the archive are national needs (contract L246); the region took the
outpost's chambers (spec L203). *What the parent mandates:* in the national labor accounting, **nothing**: MAND 0.0%, src "–" = "no
national mandate" (`16` L245, L286). The divergence is conflict 202.

| Quadrant | Finding | Source lines |
|---|---|---|
| **STRENGTH 203 — it watches and it records.** | The city observes and catalogs: a sky record, an ice-core record, a seed record (first). What others route to it: contact with orbital structures, and a national archive (second). What it may not notice it is good at: keeping a series unbroken over long spans (third; frame RF-4 notes the founding generation can still be resident at the height, so one life can span the whole record; reserved, not adopted). | spec L5 (admitted clause), L9, L173, L201, L213, L214, L258 (capability clause) |
| **DEFICIT 203 — the function makes nothing the city runs on.** | Its outputs are signal and records (first; the chambers were built at the outpost, not in the city, and shipped away, L203). Its inputs are warmth, charge and siligel (second). So the work that defines the city cannot feed the cost that keeps it alive (third). **Characteristic failure:** dependence: the city can be excellent at its function and still stop. **One consequence:** "whatever the extreme altitude and isolation could support" (L201) is the whole of its self-sufficiency, and the admitted lines do not say what that is. | spec L201, L203; contract REQ-18 |
| **STANDING COST 204 — continuity of the record.** | A record is only a record while it is unbroken (first). A night not observed cannot be observed later; a relay that is down is not a relay (second). So the city's failures show up as gaps in its own logs, after the fact, and stay there (third). ⚠ This cost is **function-derived**, so it is checked against `03` L396 (cost is not function): it is a cost *of* the function, not the function itself, and it is listed separately so §4.0 rule 2 can test it. | spec L173, L201, L213 |
| **STANDING COST 205 — the relay's uptime.** | The relay serves contact with orbital structures (first). That contact is a national need with no national mandate behind it (second). So keeping it up is paid from the city's own unmandated share (third; project-internal). | spec L173, L258; `16` L286 |
| **GRUDGING TOLERANCE 202 — the resident the function does not hold.** | No admitted line refuses anyone (Step 1 RF-6). The function draws specialists (a pull, L179). So a resident outside the function is permitted and has no written place (second). On `16` L286 (project-internal), 69.8% of the workforce is FREE of baseline and national mandate, so the city's own work is chosen, not assigned; a resident who chooses none of it costs nobody anything and is placed nowhere (third). | spec L179 (admitted part); Step 1 RF-6; `16` L286 |
| **GRUDGING TOLERANCE 203 — watching the sky with one's own eyes.** | The city's own purpose is to watch the sky (G3), and G2 punishes standing still outside. Permitted, unforbidden, and expensive. Conflict 201. | spec L213; frame L317 |

### 1.3 · G4 — Founding condition (contract L247, PARTIAL)

Who: the founding stock of the one neighbor on the highway (two nations, the founding wave) plus the Sinian Federation; robot-only, so
"founding nation" is the robots' learned origin. Basis: relation (launched from the one neighbor, via Hwy 37) and geography. Why the
Sinian Federation leads: the city was set up in part through a joint agreement by it (`DR-85`), never because of the station. With what:
the station's infrastructure, records, research, equipment and techniques (`DR-24` to `DR-26`). Without what: no admitted line names a
lack (contract REQ-10). When: after the treaty; the date waits (`DR-16`).

| Quadrant | Finding | Source lines |
|---|---|---|
| **STRENGTH 204 — it began with data older than itself.** | The city took up the station's datasets, results, equipment and techniques as its own (first). So it began on a site already proven for the sky and the ice, with records reaching back before the city existed (second). So its data are older than its people's practice (third; with weakness 204). | spec L169 (admitted part); rulings via Step 1 rows 26–27 (L625–627, L631, L645, L661, L663); brief §4 item 5 |
| **STRENGTH 205 — a founding by relation.** | It was launched from the one neighbor on the highway (first). The bond runs both ways: the two cities' scientists and engineers later established and staffed the outpost together (second; Step 1 row 62). So the city's oldest tie is a working tie, not a supply line (third). | Register L64 via contract L247; spec L203 |
| **DEFICIT 204 — no inherited practice.** | No tradition crosses the gap; the observing program is the city's own, begun with the city (first; Step 1 RF-5). So every technique was relearned from paper and equipment, not from a teacher (second). So the city's knowledge has a hard edge at its founding: everything after can be remembered by residents who were there (frame RF-4, reserved); everything before exists only as the station's documents (third). **Characteristic failure:** a technique misread from a record and repeated faithfully. **One consequence:** the city's authority on its own methods rests on documents, not on elders. | rulings L646, L661–663 via Step 1 rows 27–29; Step 1 RF-5; frame RF-4 |
| **STANDING COST 206 — inheritance is conditional on upkeep.** | Infrastructure outlasts its founders "provided it's maintained, or at least not-degraded" (first). So the inherited infrastructure is the city's only so long as it keeps it (second). So the founding gift is also a debt that never closes (third). | rulings L626–627 via Step 1 row 27 and row 71 |
| **GRUDGING TOLERANCE** | **Silent.** No admitted founding line describes something permitted and made expensive. The joint agreement's terms are unwritten (Step 1 RF-4) and no finding may rest on tier gaps (`DR-12`). | — |

### 1.4 · G5 — Network position (contract L248, PARTIAL)

| Quadrant | Finding | Source lines |
|---|---|---|
| **STRENGTH 206 — reach upward and along.** | The city keeps contact with orbital structures (first), and sits on Hwy 37 between two direct neighbors, one of them through the Mountain Pass Airport waypoint (second). So its links run upward to orbit and along the road to the outpost it co-staffed, which is where its work goes (third). A real-site ice skiway is a Step 3 lead only (entry 11 L31; frame RF-25). | spec L24 (relation clauses), L173, L203, L258 (capability clause); entry 11 L31 (background) |
| **DEFICIT 205 — membership without a road.** | The city is in the Mirny subnet (L22), but the highway does not reach the subnet's coast, ~1,200 km+ away (L24) (first). So its membership has no road under it (second; Step 1 RF-9). So the city's working ties lie along Hwy 37, while its subnet tie is a label whose meaning (ON) no admitted line gives (third). **Characteristic failure:** a tie to the subnet that goes slack without anyone deciding it. | spec L22–24; contract REQ-11, REQ-12 |
| **STANDING COST 207 — the line must keep running.** | Anything heavy the city needs comes along one road (first; siligel arrives by shipment, frame AS-4, provisional). So the road and whatever moves on it must keep moving (second). So the city's continuance is exposed at a single linear link (third). Volume is not written (contract REQ-12). | spec L24; frame AS-4 |
| **GRUDGING TOLERANCE 204 — building far from your own power.** | The outpost ran on "residual overflow" from the national grid (first; pre-war clause, contract Q-6). So it drew only what the grid had left after its other demands and stood last in line (second; Step 1 RF-8). So the city's one shared industry was permitted at the margin and paid in waiting, with no remedy written (third). | spec L205 (first sentence); Step 1 RF-8; energy-grid L61–73 (national regulation, by role) |

**G5's asymmetry** (direction, not adjacency, `02` G5): **matter comes in; signal and records go out.** Heavy things (siligel; whatever
else supply brings) arrive along the road (provisional, frame AS-4); weightless things (contact with orbit, catalogs) leave. The one
heavy export in the admitted lines, the chambers, was made at the outpost, not in the city, and ended with the outpost's power. Volume:
not written (contract REQ-12).

### 1.5 · G8 — Demographic composition (contract L251; downstream of G3; counted once)

Act stamp (`02` G8, `M-157`): composition is an Act 1 inheritance; the frame infers Act 2 at the height (frame AS-8), so the rows are
ancestry, not identity.

| Quadrant | Finding | Source lines |
|---|---|---|
| **STRENGTH** | 24 origin rows; the largest, the Sinian Federation's, is 15.09% of the city's own robots. No origin row is a majority. So no stock can serve as the city's default culture, and the culture has to be the city's own (composition names the stock; time and place produce the culture). A row's own figure, stated flatly; no tier gap used. | spec L54 (row's own figure), L38–40; brief §4 items 7–8 |
| **DEFICIT 206 — no human half.** | Robot-only; no co-resident human half for any national practice framed as a robot–human pairing (frame typicality property 4). Same root as DEFICIT 202. | spec L26, L91; frame L276 |
| **STANDING COST** | **Silent** on admitted lines. Renewal (fabrication, arrivals) rests on frame AS-5 and RF-18 (provisional, reserved). | — |
| **GRUDGING TOLERANCE** | Same as G3's tolerance 202 (the selection rule chose census rows, not residents; contract RF-10). Counted once with G3. | — |

### 1.6 · G7 — Real-world inspiration (contract L250; **PROVISIONAL**, names and the developer's notes only)

Admitted at this step (picks L97–101): **NOIRLab** [PRIMARY], "(under authority of the NSF)"; **Kitt Peak / Mauna Kea observatories**
[PRIMARY], "precision astronomical instrumentation operating in extreme, remote high-altitude environments" (added retroactively);
**CHEXS/CHESS** [SECONDARY], "(under authority of the NSF)"; **MIT** [SECONDARY], "though Kunlun is not a 'university' setting". The
picks are judged on structural and thematic parallel alone, never on a shared nation (picks L3–7). **No research was done; nothing is
recalled about these places.** The whole candidate list is not on this list (`DR-144`, `DR-146`). Pick names are written as admitted
list entries (brief §3), never as locations of this universe.

| Quadrant | Provisional finding, from the notes only | Source |
|---|---|---|
| **STRENGTH** | Precision instruments operated in an extreme, remote, high place: agrees with G2's strength 201 and G3's strength 203 (counts once with G3: the picks parallel the function). | picks L99 |
| **DEFICIT** | The developer's own note says the city is "not a 'university' setting". Read provisionally: what this pick brings is not teaching. That touches G4's deficit 204 (no inherited practice): the remedy is **not** a school. Provisional. | picks L101 |
| **STANDING COST** | "operating in extreme, remote … environments" names an operating burden; agrees in kind with G2's standing cost 202. Provisional. | picks L99 |
| **GRUDGING TOLERANCE** | Two picks carry the note "under authority of" a national funding body: science done under an outside authority. Read provisionally against G3's conflict 202 (a national need with no national mandate). Silent until researched. | picks L98, L100 |

**What a fuller G7 could move** (the later amendment piece, once the whole list is researched): (a) **conflict 202** and the **address of
DEFICIT 201**, through how the picked facilities stand to their funding authority; (b) **DEFICIT 204's remedy** (how a practice forms
where there is no teaching institution); (c) **STANDING COST 202** (what operating precision instruments in an extreme place costs, from
real cases); (d) the **tolerance quadrant**, the thinnest on G4 and G8; (e) possibly **the shape**, if research adds strengths that are
not costs. Any G7 finding that only restates the function counts once with G3.

---

## 2 · The comparison (`02` §5.1 steps 4–5)

| Quadrant | G2 | G3 | G4 | G5 | Mark |
|---|---|---|---|---|---|
| **STRENGTH** | the air an instrument; still things kept for free | watches and records | data older than itself; a founding by relation | reach upward and along | **AGREE, all four** (agreement 201) |
| **DEFICIT** | no warmth or power of its own; no human presence | makes nothing it runs on | no inherited practice | membership without a road | **G2, G3, G5 AGREE** (agreement 202: it cannot supply itself); **G4 CONFLICTS in object** (conflict 203) |
| **STANDING COST** | warmth and charge; running parts; a made night | record continuity; relay uptime | upkeep as the condition of inheritance | the line must keep running | **AGREE, all four, in kind** (agreement 203: whatever runs must be kept running) |
| **GRUDGING TOLERANCE** | standing still outside | the unplaced resident; watching with one's own eyes | **silent** | the outpost last in line | **G2 × G3 CONFLICT** (conflict 201); **G2, G5 AGREE** that what is permitted is paid in stopping and waiting (agreement 204); **G4 silent** |

G8 counts with G3 and G4 throughout; G7 (provisional) agrees on strength and standing cost and counts once with G3.

### 2.1 · Agreements (grounding)

- **Agreement 201 — the site and the work are both about keeping.** G2 keeps physically (still air, cold, what falls stays, old ice);
  G3 keeps by record; G4 began with records older than the city; G5 reaches up to where signals go. **The G2–G3 agreement does not rest on
  the seed archive's tagged reason** (contract RF-11): it stands on the climate lines and the ice, which are independent of any earlier
  character read. Build hard on it.
- **Agreement 202 — the city cannot supply itself.** Three independent generators reach it from three sides: no local warmth or power
  (G2), a function whose outputs feed nothing at home (G3), a single road and a coast out of reach (G5).
- **Agreement 203 — whatever runs must be kept running.** Warmth, charge, parts, a made night, an unbroken record, the relay, the
  inherited infrastructure, the supply line: every cost on every generator is a running thing.
- **Agreement 204 — permission at the margin is paid in stopping and waiting.** The watcher outside pays for standing still (G2); the
  outpost paid by waiting for surplus (G5).

### 2.2 · Conflicts, and the both-are-true test (`02` §5.3)

- **Conflict 201 — the sky invites watching; the cold punishes the watcher.** *Single property:* stillness, both of the air and of the
  observer. *Different objects:* the instruments watch, outdoors and continuously; the residents move, and watch indoors through the
  instruments. **Both stand:** the act the city exists for is done by instruments, and the one person who does it with her own eyes,
  standing still outside, pays most for it. Nobody forbids it. That is the shadow (`02` §3.2), and it is provisional on frame Q-5 (the
  cold reading is the frame's Proposed G0-5).
- **Conflict 202 — a national need with no national mandate.** The orbital contact and the archive are national needs (contract L246);
  the national labor accounting mandates nothing (`16` L286, "–"). *Single property:* the city's own purpose already coincides with what
  the nation needs, so nothing has to be imposed. *Different objects:* the need is content; the mandate is labor. **Both stand,
  provisionally** (the row is project-internal derivation): the national service is carried in the city's own chosen share, so the
  nation holds no claim on it, and nothing written would hold it if the city's own interest moved. RF-201, Q-203.
- **Conflict 203 — the site keeps everything; the founding kept no practice.** *Single property:* the dome preserves what lies still.
  *Different objects:* things and records (kept) against practice, which lives only while it is being done (not kept; `DR-25`). **Both
  stand,** and together they give the named axis (§5).
- **Conflict 204 (inside G5) — linked along and upward, cut off from its own subnet's coast.** *Different objects:* the city's work links
  (orbit; the outpost on its highway) and its membership link (the subnet). **Both stand:** its ties run to where its work goes, not to
  where its parent's coast is.

**Unresolved: none.** Each conflict resolves to different objects; none is decided unilaterally.

### 2.3 · Shared silences (a shape result; not filled)

- **Silence 201 — where the city's warmth comes from.** Every generator names the demand (G2 warmth, G3 relay, G4 upkeep, G5 the line)
  and none names the source. The city's own pre-war supply has no admitted line (contract REQ-18; frame AS-6). The cost quadrant has a
  hole where its payer should be. **Not filled.**
- **Silence 202 — what residents do outside the function.** G2, G4 and G5 say nothing; G3 has only the unwritten side of the pull.
  `16` L286's FREE 69.8% (project-internal) is a share, not a content.
- **Silence 203 — a defining event at the height.** G6 is absent; no other generator supplies an in-frame event. "None is sited here."
- **Silence 204 — the inside of the city.** No generator gives a layout: where the warm interior is, where the instruments stand, how
  far between (contract REQ-5).
- **Silence 205 — the dead.** Reserved (contract row 34); no generator speaks.

---

## 3 · The shape (`02` §4), read twice on two input sets (`02` §4.0)

| Quadrant | **Reading A — attribute canon only** (G2, G4, G5, G8; no institutional particulars: no observatory, relay, ice-core site, seed archive, outpost, industry row) | **Reading B — full admitted set** (A plus G3's particulars, the industry row tagged, G7 provisional) |
|---|---|---|
| STRENGTH | 3 (the air; still things kept; data older than itself) | 5 (+ watches and records; + reach upward) |
| DEFICIT | 3 (no warmth of its own; no human presence; no inherited practice) + membership without a road = 4 | 5 (+ makes nothing it runs on) |
| STANDING COST | 4 (warmth and charge; running parts; a made night; upkeep as the condition of inheritance) + the line = 5 | 7 (+ record continuity; + relay uptime) |
| GRUDGING TOLERANCE | 1 (standing still outside) | 4 (+ the unplaced resident; + watching with one's own eyes; + the outpost last in line) |

*(Reading A cannot hold "reach upward" or "the outpost last in line": both are institutional particulars.)*

- **Reading A: BALANCED, leaning cost.** All four quadrants are populated; cost is largest by one, and tolerance is thin. *Matching
  question:* **what does the balance cost?** *Instrument (G2):* warmth. *Consequence:* the balance is paid in heat, every night, by
  everyone; when it fails it fails **now**, in the cold, as a stopped recharge.
- **Reading B: COST-DOMINANT.** Standing cost is the largest quadrant. *Matching question:* **is this place doing anything other than
  continuing to exist?** *Instrument (G3):* the record. *Consequence:* its work *is* a continuity (an unbroken sky record, an unbroken
  relay), so doing its work and staying alive are the same act, **not stopping**, and a failure appears **afterward**, as a gap in the
  log that can never be filled.
- **§4.0 rule 2 check:** the cost quadrant fills from several generator classes in both readings (physical G2, founding G4, network G5),
  so the city's cost is **imposed**, not voluntary. Reading B adds costs that are **chosen** (record continuity and the relay, both
  unmandated, conflict 202). **Synthesis:** the city's imposed cost is warmth; its chosen cost is continuity. In the full reading the
  chosen cost is what tips the shape to cost-dominant, and because it is chosen and unmandated, it is the cost that could lapse without
  anything breaking at once.

**The divergence between the two readings** (`02` §4: at least four axes, including tense):

| Axis | Reading A (balanced) | Reading B (cost-dominant) |
|---|---|---|
| **What is lost** | warmth, charge, a working part | a night of the record; a window of contact |
| **Tense: when and where the loss happens** | **now**, outdoors and at night, in the sunless season | **afterward**: found later in the log, and permanent |
| **Who notices** | the resident whose recharge falls short, at once | whoever reads the record, later; maybe no one living at the time |
| **Recoverable?** | yes, once warmth returns | **no**: last night's sky cannot be observed again |
| **Who pays** | everyone, invisibly | the observing and relay staff, visibly, as a gap with their shift on it |
| **Imposed or chosen** | imposed (physics) | chosen (unmandated, conflict 202) |

The step-3 consequences differ under the two readings, so the input set is doing real work here (`02` §4.0).

---

## 4 · Each deficit's address (`02` §4.1, the peer-free half only)

| Deficit | Address | Why | Consequence |
|---|---|---|---|
| **201 — no warmth or power of its own** (G2, G3, G5) | **In the parent** | Siligel is mined, processed and shipped nationally (frame AS-4, provisional); the only admitted grid line is national (energy-grid §11; spec L205, the outpost only). The remedy lives at a scale above the city. | Reaching it means admitting the city cannot keep itself warm alone: **under-reporting** is the expected shadow. Provisional on REQ-203. |
| **204 — no inherited practice** (G4) | **Nowhere at all, for the practice** | Earned by ruling: no tradition crosses the gap (`DR-25`, rulings L646, via Step 1 row 28). No living teacher exists anywhere. The *capacity* survives in the records the city holds; that half belongs to the Unrecognized Instrument, run later (Step 3.6), never here. | A loss no one can be blamed for or petition about; the city relearns from paper. |
| **205 — membership without a road** (G5) | **In the parent** | A road to the subnet's coast, or the meaning of ON, would come from the subnet's scale (contract REQ-11, REQ-12). | The tie goes slack without a grievance; under-reported for the same reason as 201. |
| **202 / 206 — no human presence** (G2, G8, one root) | **Nowhere at all** | Earned by physics: a human would die there (spec L91). | Contact with humans is exported outside the city (Step 1 RF-3); no remedy can be brought in. |

**Count:** four deficits; **four addresses read; two kinds** (in the parent ×2; nowhere at all ×2). **Diffuse: none**; the
diffuse-witness check (`02` §4.1) does not arise. ⚠ "Nowhere at all" twice should raise suspicion (`02` L515: "**Rare, and must be
earned**"). Each is earned on a cited ground, one by ruling and one by physics (Q-205).

---

## 5 · Population ÷ extent

**148,497 ÷ 15 km² = 9,899.8 per km² · 148,497 ÷ 21 km² = 7,071.3 per km²** (extent figures as the frame carries them, frame L174–178).
**Band 4** by Census I (frame L94–95). **Divergence: none can be declared:** the area was computed from the population, so the division
returns the density it was computed from (frame Q-2, RF-20). One division; no interpretation.

---

## 6 · The named axis

> ## **STILL THINGS KEEP; RUNNING THINGS COST.**

The dome keeps for free whatever lies still: cold, records, ice, seeds, marks on the ground, the calm air itself. It keeps nothing that has
to be kept going: warmth, charge, a scheduled night, a practice, an unbroken record, a relay, a supply line. Every strength the generators
found is inert; every cost is something running. The city lives at the boundary between a free archive and paid motion.

**What it hands to later phases:**

- **Daily life:** warmth as the city's scarce thing; a night made by agreement for ~264 days a year; outdoors as a place you cross, not
  one you stay in.
- **Exchange:** matter in, signal and records out; the city's work feeds nothing at home.
- **Meaning:** loss here is mostly a gap, found afterward and permanent, so continuity carries weight.
- **Order:** who allocates warmth and charge is a real question for Phase 7, as is the human prohibition, stated there as a policy.
- **Shadow:** the still watcher outside, unforbidden and paying (conflict 201).
- **Relations:** ties run along the road to where the work goes, and up to orbit; the subnet tie has no road.

---

## 7 · HANDED FORWARD

| # | Row | Target |
|--:|---|---|
| 201 | Research each deficit (`03` Phase 1 F): a real culture that heats a still, cold, high place from outside; a real case of relearning a practice from records alone; a real case of membership without a road | **Step 3** |
| 202 | Research the whole pick list, every row and tier (`DR-144`, `DR-146`); then amend G7's provisional profile and the five points it could move (§1.6) | **Step 3** |
| 203 | Verify the physical readings this spine leans on: the calm air as little usable wind (RF-205); the design-grade accumulation (contract RF-13); the READER data period (RF-204); the skiway (frame RF-25) | **Step 3** |
| 204 | The Unrecognized Instrument: does the city already hold, in its records, the practice it cannot inherit (deficit 204)? Run only after the profile, never before (`02` §4.2) | **Step 3.6** |
| 205 | Warmth as the scarce thing; the made night (~101 days with a sunrise); outdoors as a place crossed, not stayed in; what the function costs an ordinary resident between one hour and the next | **Phase 4** |
| 206 | Matter in, signal out; the city's work feeds nothing at home; the FREE share (project-internal) as the city's chosen work (the phase number as contract REQ-12 cites it) | **Phase 3** |
| 207 | The supply line along Hwy 37; the outpost last in line; the subnet tie without a road; contact with humans outside the city | **Phase 5** |
| 208 | Loss as a permanent gap in the record; continuity as the city's way of continuing | **Phase 6** |
| 209 | Who allocates warmth and charge; the human prohibition as a policy (not a capability, `02` §3.3); the place, if any, of the resident the function does not hold | **Phase 7** |
| 210 | Gate 9 on the mechanisms this spine writes: warmth allocation, the made night, the record's continuity, the unplaced resident | **Step 7** |
| 211 | Check this spine against the city's own culture material, as a check only | **Step 5** |
| 212 | G1, the symbol pair, still deferred; reconcile only once Phases 1–9 exist | **Phase 10** |
| 213 | The language supporting tier (contract REQ-2; frame Q-6) is untouched by this spine | **Phase 2** |

---

## 8 · Reserved findings, requests and questions

### Reserved findings (RF): found, not adopted

- **RF-201 — The national service is unmandated.** *Found:* `16` L286 gives MAND 0.0% with "–" (no national mandate, L245), while the
  relay and archive are national needs (contract L246). *Would decide:* whether the nation holds any claim on the relay and the archive.
  **Not adopted;** the row is project-internal derivation, and `16` L340–361 marks its own mandate figures as partly judgment (the
  city is not among the ten H rows; its "–" is a different source class). Q-203.
- **RF-202 — The status header of `16` contradicts its own body.** *Found:* L3–4 say "Results not yet computed — this file currently
  holds the INPUT REGISTER and the procedure", while L1 records two refreshes of computed results and Half B holds them (L241–248, L286).
  L1 also says "all 35 city sections" while L241 calls Half B "the 37-city run". *Would decide:* nothing here; the row is read as dated
  in L1. Q-206.
- **RF-203 — Two meanings of "free".** *Found:* `16` L286's FREE 69.8% equals what the datasheet (DS L32, citing `16` §22, not on this
  list) calls the "distinctive tier", which §22 splits into "Mandated 26.2%" and "FREE 43.6%". So the Half B column and the city section
  use "free" and "mandated" in different senses, and §22's mandated share cannot be the national one, which L286 gives as 0.0%.
  *Would decide:* how much of the city's own work is assigned within the city. **Not adopted;** REQ-202.
- **RF-204 — The READER data period is mislabeled.** *Found:* READER L6 gives "every full year 1991–2025", L7 "Full data range:
  2005–2026", L9 "Years per month in the normal: 21–21". Twenty-one years fits 2005–2025, not 1991–2025. Spec L145 (admitted) and DS
  L27–28 repeat "1991–2025". *Would decide:* the stated period of the monthly means; the means themselves are unaffected. Q-202.
- **RF-205 — The calm withholds wind.** *Found:* the 3–5 m/s average at a wind minimum (spec L103) suggests little usable wind energy.
  Physical reasoning only, not researched. *Would decide:* part of deficit 201. **Not adopted** until Step 3 checks it.
- **RF-206 — No snow to clear.** *Found:* spec L108–111, L114. Recorded as a notable absence in the cost quadrant, not filled.
- **RF-207 — Energy-grid entry #11 names neither the city nor the outpost.** *Found:* read whole (entry 9): §11 (L55–115) describes the
  national tower's pre-war regulation of a continent-wide grid, and its subnet clause is hedged "plausibly" (L84–87). Spec L205 cites #11
  for "residual overflow from … continent-wide regulated grid"; #11 supports the grid's existence and regulation, not the outpost's
  residual draw. This partly answers Step 1 REQ-8 and confirms DS L36's zero-hit claim on a full read. **Not extended to the city's own
  supply** (frame AS-6).
- **RF-208 — The keeping agreement does not need the archive's reason.** *Found:* agreement 201 stands on G2's climate and ice lines;
  the seed archive's "record" motive (contract RF-11) is corroboration only and is not load-bearing here.
- **RF-209 — The shadow rests on a Proposed reading.** *Found:* conflict 201 and tolerance 201 use frame G0-5 ("safer moving than
  resting", frame L317), which is Proposed, not canon (Step 1 Q-5). *Would decide:* whether the still-watcher shadow stands. Carried
  with frame Q-5.
- **Carried forward unchanged:** contract RF-1 to RF-24; frame RF-1 to RF-26; Step 1 RF-1 to RF-9.

### Requests (REQ)

- **REQ-201 — The physiology file and its cold companion** (carries frame REQ-4). *Holds back:* standing cost 201–202 and tolerance 201.
  *Did instead:* used only the frame's Proposed summary, with no temperature written for any effect on a robot.
- **REQ-202 — `16` §22 (the city's own section) and `04` §3** (what "mandate" means; whether §22's mandated share is local).
  *Holds back:* conflict 202, RF-201, RF-203. *Did instead:* used L286 only, tagged.
- **REQ-203 — The city's pre-war power and siligel supply** (carries contract REQ-18, frame REQ-6). *Holds back:* deficit 201's
  address, shared silence 201. *Sensitivity:* high; the spine's axis turns on where warmth comes from.
- **REQ-204 — A physical layout** (carries contract REQ-5). *Holds back:* tolerance 201 and conflict 201 (how far the instruments stand
  from the warm interior).
- **REQ-205 — The universe repo's other `Locations/` files** (DS L14 counts four). Only the README was on this list; the MUST OPEN address
  is the folder.
- **REQ-206 — To the orchestrator: the graph hook's wording.** On this unit it fired as "MANDATORY … applies to subagents too". Disregarded
  under `DR-145` item 2; recorded so the carve-out stays visible.
- **Carried open:** contract REQ-3 to REQ-7, REQ-9 to REQ-16, REQ-18; frame REQ-3 to REQ-6, REQ-8 to REQ-12; Step 1 REQ-1 to REQ-11
  (REQ-8 now partly answered, RF-207).

### Questions for the developer (Q)

- **Q-201 — Which shape reading does the spine carry forward?** **Recommended answer (PROVISIONAL):** carry both, as written: build on
  Reading B (cost-dominant, the full set), and keep Reading A (balanced) beside it, because the difference between them is the finding:
  the imposed cost is warmth, the chosen cost is continuity.
- **Q-202 — The READER data period (RF-204).** **Recommended answer (PROVISIONAL):** correct READER L6, spec L145 and DS L27–28 to the
  period the file's own L7 and L9 imply (2005–2025); leave the means as they stand.
- **Q-203 — Is the relay (and the archive) a national mandate?** **Recommended answer (PROVISIONAL):** confirm the Half B reading, no
  national mandate, and let the pass write the relay as the city's own choice that happens to serve the nation (conflict 202). If the
  developer intends a mandate, `16` needs a mandate row for the city.
- **Q-204 — May real-world pick names be written in a pass?** **Recommended answer (PROVISIONAL):** yes, as G7 list entries only, never
  as locations of this universe and never as a comparison with another city; the brief admits entry 13 "as names".
- **Q-205 — Two "nowhere at all" addresses.** **Recommended answer (PROVISIONAL):** accept both, because each is earned on a cited
  ground (a ruling, physics), and record that the practice deficit's capacity half is handed to Step 3.6.
- **Q-206 — `16`'s status header (RF-202).** **Recommended answer (PROVISIONAL):** amend L3–4 to say the results are computed and
  dated by L1, and reconcile "35" with "37".
- **Carried open, not repeated:** contract Q-1 to Q-23; frame Q-1 to Q-12; Step 1 Q-1 to Q-13. This spine leans on frame Q-5 (the cold
  reading), contract Q-6 (L205's clause) and frame Q-2 (the extent band).

---

## 9 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| 201 | DS L10: MUST-OPEN coverage "6 of 6" | `03` L329–340 lists six addresses | **Agrees** (checkable now) |
| 202 | DS L28: READER "L1–18" | READER has 17 lines (`wc -l` 17) | Live; off by one |
| 203 | DS L27–28: "every full year 1991–2025" | READER L7, L9: data range 2005–2026; 21 years per month | Live; the datasheet copies the label conflict (RF-204) |
| 204 | DS L32: §22 "Mandated 26.2% … FREE 43.6% … Distinctive 69.8%" | `16` L286: MAND 0.0%, FREE 69.8%, "–" | Not a contradiction of figures: two definitions of "free" (RF-203); §22 not on this list |
| 205 | DS L36: energy-grid file "zero hits for Kunlun by name", "Re-verified this turn" | Entry 9 read whole: the city is not named; entry #11 names neither the outpost nor its airport | **Agrees**, on a full read (RF-207) |
| 206 | DS L15: README L20, a multi-city list | README L20 names the city in the Mirny subnet's list | **Agrees** |
| 207 | DS L29: the airstrip row, quoted with its operator column | Entry 11 L31 | Agrees as text; the operator is a coordinate only and is not reproduced (`DR-19`) |
| 208 | DS L42–46: "none of this exists until Kunlun's own Steps 1–2 actually run" | Step 1 ran (entry 7); this is Step 2 | Live; the datasheet is dated |

---

**Note on the PROOF blocks.** The blocks for entries 11, 12 and 13 come first because each must be followed by an EXEMPT line (standing
line 5): entry 11's last line carries the station operator's nation, entry 12's first line carries other locations' names, and entry
13's first line carries a demonym. The remaining blocks follow in list order, so nothing follows the final QUOTE line.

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
QUOTE: > estimate, MINE, needs ruling · `–` = no national mandate.**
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
QUOTE: 2. Run each to a **full four-quadrant profile, separately, before comparing.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: FULL
LINES: 806
L1: # Generators, the Capability Frame, and Symbol Binding
LMID: 
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/02_Generators_Capability_and_Symbols.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **Rare, and must be earned** — most apparent cases are actually "in its own past" or "diffuse."

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 321-400
LINES: 80
L1: # PHASE 1 — CONSTRAINT & CAPABILITY *(the spine)*
LMID: 
LLAST: 
QUOTE: - Filling the STANDING COST quadrant with function. They are different questions (`02` §3.1).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Dome A contains some of the oldest ice on Earth; the cores extracted here are a scientific record of extraordinary depth

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: **Sensitivity:** high; a robot-only city at −54 °C stands on its supply.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: Altitude does not bind a robot's body.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: FULL
LINES: 490
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID:   a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the
LLAST: stand in the readers' own files.
QUOTE: **One-sided.** The shape is completed here as a reserved finding (RF-6): no refusal is written, so the mechanism is a pull, not a gate, and its unwritten side has no written place.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Worldspace/Locations/README.md
LRANGE: FULL
LINES: 31
L1: # Locations
LMID: 
LLAST: - **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation. See `Reference/No_National_Stereotypes.md` before writing a new location's Character & Culture section.
QUOTE: **Standing rule for any future location file:** a city's real-world founding nation is a GPS fact only — never a source of inherited culture, faction conflict, or in-world explanation.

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
QUOTE: Years per month in the normal: 21–21.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: Checked, **zero hits for Kunlun** by name
