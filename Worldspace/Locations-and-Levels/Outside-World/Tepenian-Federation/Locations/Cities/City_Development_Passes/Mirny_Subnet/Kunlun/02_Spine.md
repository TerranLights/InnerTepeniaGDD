# Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)

**Unit:** Kunlun ULM Step 2 (the spine: Phase 1, constraint and capability), 2026-11-29.
**Run mode:** WARM (no graph tool, `DR-145` item 2).
**Written by:** the T8 merge writer, from three independent readers (A, B, C) working to the frozen brief
`Kunlun_Run_Briefs/step_2/T8_brief_Step2.md`, merged by the rule in `PRE-TRIP_INSPECTION_RECIPE_TRIAL.md` L670–692
(contradiction → the most conservative post-Round-3 view, split named; no contradiction → union, credited).
**Round 2** (`Tools/triple_read_verify.py`): **UNANIMOUS — CLEARED TO WRITE**, on its first run, with no repair.
**Round 3:** all six cross-verdicts **CONSISTENT**.
**Status: PROPOSED; not declared complete.** Every finding is Proposed; every recommended answer is PROVISIONAL until the developer
rules.

**How to read this file.** Spec lines are cited as "L…" and are used only as the Step −1 contract's §5 disposes them. "Contract",
"frame" and "Step 1" name this pass's own Proposed files (`00.1_Step_MINUS-1_Input_Contract.md`, `00_Frame.md`, `01_Inherited.md`),
never inherited canon; an ID with one of those prefixes (for example "frame Q-5", "contract REQ-18") belongs to that file's series,
not to this one. **[DoI derivation]** marks the industry sheet's project-internal figures. **Provisional** marks G7 and anything
resting on a frame reading or assumption the developer has not ruled. Every series below (rows, CF, RF, REQ, Q, SP) is this file's
own. The **Readers** column gives each item's source: A's numbers 1–100, B's 101–200 (B's own labels where B numbered, else its
section and quadrant), C's 201–300. The national tower is referred to by its role only. The write rule holds throughout: **a robot
left in the cold can die; never how or below what temperature** (frame L451).

---

## Canon opened

**Opened by the readers** (all three, every entry, at the admitted span, one Read per span; the same 14 entries in brief and list):

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568 (29 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | FULL, 1–806 | ✅ OPENED |
| 3 | `Universal_Location_Methodology/03_The_Phase_Spine.md` | 321–400 (80 lines); the MUST OPEN block opened before writing | ✅ OPENED |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261, read only through the contract's §5 | ✅ OPENED |
| 5 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED |
| 6 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED |
| 7 | `…/Kunlun/01_Inherited.md` | FULL, 1–490 | ✅ OPENED |
| 8 | `TepenianUniverseTimeline/Worldspace/Locations/README.md` | FULL, 1–31 | ✅ OPENED |
| 9 | `Worldspace/Energy_Grid_Failure_Rationale.md` | FULL, 1–145 | ✅ OPENED |
| 10 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 11 | `Reference/Real-World/Stations/Antarctic_Stations_With_Airstrips.md` | 1–12, 31 (13 lines); background only | ✅ OPENED |
| 12 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 1–12, 241–248, 286, 340–361 (43 lines); status header first | ✅ OPENED |
| 13 | `Cities/Inspirational-Influences.md` | 1–21, 96–101 (27 lines) | ✅ OPENED |
| 14 | `…/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 (DRAFT, Tier C, citation-only) | ✅ OPENED |

**Opened by the merge writer, to settle contradictions at their source, inside admitted spans only:** entry 2 L350–354, L425–556
(the shape table and the address axis); entry 4 L3–13, L20–26, L89–91, L100–120, L173, L179, L201–205, L213–214, L258; entry 5
L242–252 (the generator rows); entry 6 L140–144, L315–318, L449–456, L500–556 (the selection, G0-5, the assumptions and the
provisional-assumption line); entry 9 L42; entry 10 L13–15; entry 12 L243–246, L286; entry 13 L96–101. Nothing else was opened.

**Phase 1's MUST OPEN addresses** (phase spine L329–340), one line each:
- ✅ **U — Location canon** (the universe repo's `Locations/` folder): OPENED at its README (entry 8). The README names the city once,
  as a member of the Mirny subnet (L20; the line names other locations, not used), says the repo does not duplicate city-level
  geography and culture (L3), holds one dedicated location file, for another location (L29, not used), and restates the GPS law (L31).
  **Opened and nearly empty for this city: a result.** The folder's other files are not on this list (REQ-1).
- ✅ **P — `Specs/`, with its `Access type:` token**: OPENED (entry 4), through the contract's dispositions. `Access type: ON` (L23), a
  label whose meaning no admitted line gives (contract REQ-11).
- ✅ **P — `Energy_Grid_Failure_Rationale.md`**: OPENED, read whole, line by line, not searched. **No line names the city, its airport
  outpost or Mountain Pass Airport.** Entry #11 (L55–115), which L205 cites for the outpost's power, describes the pre-war national grid
  as one system regulated by the national tower as a continent-scale flywheel (L61–73, L107–110) and gives the subnets' tie to it as
  "plausibly" (L84–87); it does not mention the outpost (RF-1). The rest is post-war or about another location's grid (not used),
  except one national line, used as national canon in support only: "robots need stable, high-density siligel-compatible power"
  (L42; its setting is another location's grid, not carried) (RF-2, Q-1).
- ✅ **CLIMATE** (the READER folder): OPENED (entry 10). The file carries the city's name and the dome's station record (L1, L3, L5), so
  no alias search was needed. Its monthly means (L15) match the spec's measured Mean column (L126–137). Its annual mean, −53.9 °C, is
  neither the plain (−53.96 °C) nor the month-weighted (−54.00 °C) average of its own twelve means (RF-3), and its data-period labels
  disagree with one another (RF-4). The spec's ~−54 °C governs (contract L330).
- ✅ **Stations** (physical and infrastructure facts only): OPENED at its two admitted spans (entry 11). One row: an ice skiway at the
  real site (L31), on a list whose compiler says to verify any detail before treating it as load-bearing (L5). **The operator column
  is a coordinate only (`DR-19`) and is not reproduced** (RF-5). The folder's other files are not on this list (REQ-2).
- ✅ **`16_Per_City_Three_Tier_Run.md` Half B — the G3 figures**: OPENED at its four spans (entry 12), status header first. The city's
  row (L286), **[DoI derivation]**: difficulty 2.70 · workforce 148,497 · baseline 30.2% · national mandate **0.0%** · free **69.8%** ·
  src "–", which L245 defines as "no national mandate". The row is not among the H-flagged judgment rows (L348–356). The header is
  stale against its own body (RF-6).
- **REFUSED:** nothing on the list. **n/a:** none of the six addresses.
- **Not opened** (named by listed files, not on this list): the symbol files (G1 deferred, `DR-8`); the candidate pick list; the census,
  extent, physiology and cold-physiology files; the Founding Register; the highway, airport and city-relationship files; `16` §22 and the
  other industry files; the city's prior full extrapolation and its culture, megasheet and vision files (picks L99 mentions the megasheet;
  it was not opened); `Test_Runs/`; the memory folder; the graph output.
- **Exposure and quarantine.** No symbol token was on this list. Lines that name other locations (the spec, the contract, the frame,
  Step 1, the README's subnet lists, the energy file, `16` L1 and L352–356, including a role line at L353 that belongs to another
  location) were read as method or national canon only; nothing about another location is carried. The real station's operator appears
  in entries 4, 10, 11 and 14 and is never a cause. No treaty article is used. The graph hook fired on most tool calls, several times
  worded "MANDATORY" and "applies to subagents too"; it was disregarded under `DR-145` item 2, with `DR-6` (REQ-3).

**Generators used** (the contract's §4 rows, `00_RUNBOOK.md` §C.8c-i): **G2** (contract L245, present) · **G3** (L246, present; with
entry 12's row, [DoI derivation]) · **G4** (L247, PARTIAL) as the **three independent anchors**, per the frame's selection (frame
L142–143) · **G5** (L248, PARTIAL) and **G8** (L251, present; "counted once, as downstream of G3", frame L143) **in support** (Q-2) ·
**G7** (L250, deferred to Step 3 in the contract; profiled here **provisionally** from the official picks' names and the developer's
notes only, entry 13; brief §3; `DR-138` item 2) · **G6** (L249) absent, **"none is sited here"** · **G1** (L244) deferred to Phase 10,
not opened (`DR-8`). The contract's row for the profile itself is row 49 (contract L226, "PRODUCED · Proposed"); for the generator
table, row 7 (contract L184).

---

## 1 · The generators, each run to a full four-quadrant profile, separately

**Independence.** G2 (the physical record) stands on nothing else. G4 (the Register's row and the inheritance rulings `DR-24` to
`DR-26`, with `DR-85`) is independent of G2, and mostly of G3: the inherited research feeds G3's ice and observing strands, the
founding stock and the agreement do not. **G2 and G3 share one root** where both use the dome's still, dry, stable air and its ice
(L89, L173, L214): an agreement between them about *seeing* or *the ice* counts once; G3's archive, relay, outpost and industry row do
not rest on G2. **G4 and G5 share a root** in the founding launch from the one neighbor on the highway, via Hwy 37 (Step 1 row 16).
**G3 and G5 share** the orbital relay and the outpost, counted once. **G8 is downstream** of G3 (the selection rule was derived from the
function, contract RF-3) and of G4 (the top tier and the founding wave), so it is counted once and adds no independent weight (Q-2).
**G7 at names-only most likely shares G3's root** (the picks are judged on structural and thematic parallel, picks L3–7), except for
the developer's notes on picks 2 and 4; only Step 3's research can tell. (A §1, B §1, C §1.)

The national robot physiology reaches this step only through the frame: altitude does not bind a robot's body; cold binds it as
preparation, energy cost and a threshold hazard, never as a gate (frame G0-5, L317, **Proposed**, frame Q-5); every resident stops for
overnight recharging (frame AS-9, which the frame marks Determined, "not provisional"). **The spine must not rest on a provisional
assumption (frame L551):** where an entry below leans on one (frame AS-4, siligel by shipment), it is written as provisional and its
finding is grounded on admitted lines instead.

### 1.1 · G2 — Physical and environmental constraint (anchor; contract L245)

*Inputs (all through contract §5):* spec L20, L25 (altitude clause), L89 and L91 (physical clauses), L99–104, L108–111 (L110–111
design-grade, contract RF-13), L114 (admitted part), L117–120, L126–137 (measured columns), L145, L150–153 (admitted parts), L214;
READER L8, L13–15; energy L42 (national, in support); frame G0-5 (L317, Proposed), AS-6 (L522–526), AS-9.

*Flat figures:* ~4,093 m. Mean about −54 °C (L100). Monthly means from −34.9 °C (January) to −64.2 °C (August); ten of the twelve are
below −40 °C, February through November (READER L15). Record low −77.0 °C. Winds 3–5 m/s, at a wind minimum (L103). About 15–20 mm water
equivalent a year; ~20 mm falls and ~18 mm lands and stays (design-grade). Polar night ~Apr 18 → Aug 26 (~131 days); midnight sun
~Oct 17 → Feb 26 (~133 days). **By hand: 131 + 133 = 264 days of 365 (72.3%) with no sunrise and no sunset; only ~101 days have both
(Feb 27 – Apr 17, 50 days; Aug 27 – Oct 16, 51 days).** May–August, all inside the polar night, average −63.4 °C; November–January, all
inside the midnight sun, average −38.3 °C; the difference is 25.1 °C (plain averages of measured monthly means).

| # | Quadrant | Finding (first order → second → third) | Source lines | Readers |
|--:|---|---|---|---|
| 1 | **STRENGTH — what lies still is kept, for free.** | Still air, snow that is "a deposit, not weather" and stays ("what falls, stays", L114), some of the oldest ice on Earth (L214), and a cold in which every monthly mean is below −34 °C, on the highest and coldest site on the continent (L5–7, that clause only; the vault-ranking clause is not admitted, contract L272). (1) Nothing on the dome is moved by weather: the air carries nothing off and the snow does not drift away. (2) So whatever is set down here (a seed, a core, an instrument's line of sight, a mark on the ground) stays as it was placed, covered only slowly: on the design-grade figure about 18 mm water equivalent a year, **about 180 mm water equivalent a decade** (snow depth cannot be computed from admitted lines: no density is given). (3) So the place's default state is preservation, and the ground outside is a ledger: what changes there was changed by someone (RF-7). **Cold storage costs nothing here; only warmth costs** (CF-1). *What it does not notice it is good at:* honesty of record: "when visibility closes, something is actually falling" (L114); the sky does not misreport itself. **Its other face is accumulation:** the place that keeps everything cannot shed anything by itself; anything to be removed must be removed by someone, deliberately (Q-3). | L5–7 (admitted clause), L89, L103, L108–111, L114, L151, L153, L214; READER L15 | A 1, 5 · B §2.1 S1 · C S202 |
| 2 | **STRENGTH — the air is an instrument, and the dark is continuous.** | The air is still, dry and stable, "essentially devoid of moisture" (L153), and the polar night gives ~131 days of unbroken dark (L117). (1) Observing by light needs a dark, calm sky, and here the dark season gives it continuously, not night by night. (2) The city's chief natural resource is a *condition*, not a material: nothing is extracted. (3) Using the stillness does not use it up. *(Shares its root with G3's observing; counted once in the comparison.)* | L89, L103, L117, L151, L153, L173 (admitted clause) | B §2.1 S2 · C S201 |
| 3 | **STRENGTH — the altitude costs the residents nothing.** | At ~4,093 m, "at or beyond the ceiling of sustained human habitation" (L25), the combined altitude and cold would kill a human "where a robot is unaffected" (L91). (1) The site is open to exactly one population, at no bodily cost from the altitude. (2) The site's human ceiling never bound the founding (row 20). *The frame's wider cold reading is Proposed (frame G0-5, frame Q-5; REQ-4); this row rests on L91 alone.* | L25, L91 | A 2 · B §2.3 S2 |
| 4 | **DEFICIT — the sky withholds the day's edges, through the coldest stretch of the year.** | 264 days a year without a sunrise and a sunset; the polar night covers the coldest stretch: its whole months, May–August, average −63.4 °C, and only September (−62.9 °C), outside it, is colder than May (−62.4 °C). (1) For most of the year the sky sets no rhythm at all. (2) Every resident stops for overnight recharging (frame AS-9), and here that night cannot be read from the light. (3) **The months of greatest cold arrive with no ambient light; the months of least cold have light around the clock: the year runs against the city's demand** (CF-2). | L117–120; READER L15; frame AS-9 | A 3 · B §2.1 D1 · C (folded into D201, SC203) |
| 5 | **DEFICIT — no survivable presence for a human, absolutely.** | Altitude and cold together would kill a human, "where a robot is unaffected" (L91, L191; brief §4 item 2). Every contact between a resident and a human happens outside the city (Step 1 RF-3, the narrower reading); who travels to meet whom is not written (Step 1 Q-4). *The ban itself is a prohibition and goes to Phase 7 (`02` §3.3); here only the physical fact.* | L25, L91, L191 | A 4 · B §2.1 D2 · C D202 |
| 6 | **DEFICIT — no moisture in the air.** | "The air is essentially devoid of moisture" (L153). Recorded; no consequence is drawn, because no admitted line says what the city needs water for. | L153 | B §2.1 D3 |
| 7 | **DEFICIT — the site gives the city no warmth and no power of its own.** | (1) The sun is absent ~131 days. (2) The calm that makes the air an instrument also means little moving air (3–5 m/s; physical reasoning on L103, unresearched, RF-8), and no admitted line gives any other local source. (3) So, on admitted lines, every unit of the city's warmth and charge comes from beyond its own site or from stores laid in. *Characteristic failure:* a running thing stopping in the cold (a recharge cut short, an outdoor part seized). *Consequence:* warmth, not food or space, is the thing the city has to account for. The supply's source is unwritten (contract REQ-18; REQ-5). | L103, L117, L153; contract REQ-18; frame AS-6 | C D201 |
| 8 | **STANDING COST — warmth and charge, every rest, for 148,497 residents.** | Every resident recharges overnight (frame AS-9); cold costs a resident capacity, recharging and siligel (frame G0-5, Proposed), and a robot population needs "stable, high-density siligel-compatible power" (energy L42, national, in support; Q-1). **`02` §3.1's three questions.** *The maintenance that never ends:* every rest must be taken warm, so the task regenerates each night. *Who pays, and is it visible:* everyone, by resting; distributed and invisible, because it is simply being alive here; nobody can name it as their work. *What fails first if it lapses for a week:* in the dark months, the charge itself, for every resident at once; past the threshold, the resident (write rule). **The supply that pays it is unwritten** (contract REQ-18; frame AS-6 states the demand only): the spine's largest cost has no written source (REQ-5). | L100, L117; READER L15; brief §4 item 12; frame AS-6, AS-9, G0-5; energy L42 | A 6 · B §2.1 SC · C SC201 |
| 9 | **STANDING COST — keeping running parts running in the cold.** | Outdoor equipment and every moving part sit in monthly means of −34.9 to −64.2 °C. (1) Materials and moving parts need continual attention (frame G0-5 summarizes stiffening in the cold, Proposed). (2) Upkeep regenerates the moment it is finished. (3) It concentrates on the equipment the city exists to run. *Rests on a Proposed frame reading; written separately from row 8, against reader B's one-item reading (Q-4).* | L126–137 (Mean column), L173, L213 (admitted clauses); frame L317 | C SC202 |
| 10 | **STANDING COST — making a night.** | (1) For ~264 days the city's night is not given by the sky. (2) **It is kept by the clock, an agreement rather than a sky**, and must be kept (the deficit is row 4; keeping the clock is this row's cost, on a different object). (3) A night held by agreement can be held differently by different people (the relay, the observing work; rows 17–18); anyone who keeps her own clock is out of step with the city's warmth and charge. *Who keeps the clock is an Order question, not answered here.* | L117–120; frame AS-9, frame RF-16 | A 3 · C SC203 |
| 11 | **STANDING COST, in kind; size undetermined — the deposit.** | About 18 mm water equivalent lands and stays each year (design-grade), about 180 mm a decade; nothing removes it except someone's work, so any surface the city keeps clear must be cleared without end. **What is certainly absent** is the wind-driven drift and the whiteout under a clear sky (L114): the usual polar clearance upkeep of drift is near zero here. Whether clearing the deposit is a material standing cost cannot be decided from admitted lines: its size waits on the retention coefficient's basis and a snow density (REQ-6). Who pays is not written. *Neither declared absent nor sized* (Splits settled; Q-3). | L104, L108–111, L114 | A 7 · B §2.1 SC (absence) · C SC "notable absence", RF-206 |
| 12 | **GRUDGING TOLERANCE — stillness outdoors.** | Going outside is permitted; nobody forbids it. But a robot in the cold is "safer moving than resting" (frame L317, G0-5, Proposed). (1) Weather never stops outdoor work: no wind, no whiteout under a clear sky (L103, L114). (2) So the only limit on time outside, and on standing still there, is each resident's own reserve, and that limit is private: nobody else can see how near a worker is to it. (3) **The place's own virtue, stillness, is the one thing its people may not practice in the open**, and whoever does (an instrument's tending, a long observation, the drill site, watching the sky with her own eyes) pays, in a cost that reads as **a personal choice or a feature of the job, not a hazard of the place**: `02` §3.2's stronger answer, and the likelier shadow (CF-3). *Provisional on frame Q-5* (RF-9). | L103, L114, L151; frame L317 | A 8 · B §2.1 GT · C GT201, GT203 |

*G2 by quadrant: STRENGTH 1–3 · DEFICIT 4–7 · STANDING COST 8–11 · GRUDGING TOLERANCE 12.*

### 1.2 · G3 — Function and purpose (anchor; contract L246)

*Inputs:* spec L3, L5 (admitted clause), L9, L13 ("The seeds are one more catalog."), L173, L201, L203, L213–214, L258 (capability
clause), as contract L246 admits them; brief §4 item 5; entry 12 L1 (the robot-keyed term), L243–245, L286, L340–361 [DoI
derivation]. The archive's reason is tagged possibly self-originated and is used as corroboration only (contract RF-11).

| # | Quadrant | Finding | Source lines | Readers |
|--:|---|---|---|---|
| 13 | **THE SPLIT (`02` §2, G3's first move).** | **On its own terms:** astronomy first; a communications relay to orbital structures second, using the thin, stable air (L173); ice-core science (L201, L214); the observatory program as its primary scientific output (L201); one of the nation's two deep seed archives, kept as a catalog (L5, L9, L13); and engineering at the chamber outpost at Mountain Pass Airport, established and staffed jointly with the one neighbor on the highway (L203). **What the parent needs** (contract L246): the orbital contact (L173, L258) and the archive (L5); the region takes the chambers (L203); no other admitted line. **[DoI derivation]** The national labor accounting attaches **no national mandate** (L286: 0.0%, src "–"; L245), counts the whole population as workforce (148,497) and leaves 69.8% of it free. **The divergence is the generator** (`02` L200–202): (1) **the city's first purpose, astronomy, has no admitted parent need;** the parent's admitted needs fall on its second purpose and on the archive. (2) So the work the city ranks first is the work nobody above it asks for, and the work the nation needs is the work the city ranks second. (3) And on the national accounting the nation's need is met, if it is met, from time counted as the city's own: no one at fault and no mandate to point to (CF-4). *A different "mandated" figure exists in a section not on this list (RF-10); and the mandate model's scope is unsettled (RF-11); this reading holds for the national mandate only (REQ-7; Q-5).* | L5, L9, L13, L173, L201, L203, L258; contract L246; `16` L245, L286 | A 9 · B §2.2 split · C §1.2 split |
| 14 | **STRENGTH — observing, recording and making contact upward; engineering that leaves the city.** | The city watches and catalogs: a sky record (L213), an ice-core record (L214), a seed record (L5, L9, L13); it holds contact with orbital structures (L173, L258, stated flatly); its engineers built chambers at the shared outpost that were shipped across the region, and no robots were made there (L203). (1) What others route to it is things to keep and a line to keep open. (2) *What it does not notice it is good at:* **every product of its work is a record or a link** (data, cores, a catalog, contact, chambers that leave), something kept or passed on, never consumed. (3) And keeping a series unbroken over long spans: the founding generation can still be resident at the height, so one life can span the whole record (frame RF-4, reserved). *(The sky and ice strands share G2's root; the relay is counted once with G5.)* | L5, L9, L13, L173, L201, L203, L213–214, L258 | A 10 · B §2.2 S1–S3 · C S203 |
| 15 | **DEFICIT — its work produces nothing it runs on.** | Its economy is "whatever the extreme altitude and isolation could support in terms of self-sufficiency" (L201), and none of the function's outputs is warmth, power or a resident's supply. (1) The city can excel at its work and still be unable to keep itself running: self-sufficiency is **bounded, not absent** (L201). (2) So the work's success tells the city nothing about its survival. (3) **A good observing year and a hard supply year can be the same year**, and nothing in the function will register the second. *Characteristic failure:* dependence. | L201, L203; contract REQ-18 | A 11 · B §2.2 D1 · C D203 |
| 16 | **STANDING COST — the baseline [DoI derivation].** | 30.2% of the workforce (by hand: 30.2% × 148,497 ≈ 44,846; the datasheet's 44,809 is 30.17%) goes to keeping the city running before any of its own work. Of those points, the robot-keyed term (15.75 per 1,000 robots, `16` L1) gives 2,338.8 workers, 1.575 points; the remaining 28.6 points come from terms not on this list (RF-12; REQ-8). It is upkeep paid regardless of function. | `16` L1, L286; DS L32–34 | B §2.2 SC1 |
| 17 | **STANDING COST — continuity of what it keeps.** | A record is a record only while it is unbroken; "one more catalog" (L13) is a task that regenerates as soon as it is done (`02` §3.1). *Who pays:* the named trades (astronomy, the relay, ice-core science), not everyone; a named, visible work. **But the archive's keeping is done by the cold, for free (row 1); only the cataloging costs.** *What fails first in a lapsed week:* **the two halves fail with opposite signals:** a lapsed relay is noticed at its far end at once; a lapsed catalog or observing record is noticed by nobody for a long time, and a night not observed cannot be observed later. *This cost is a cost **of** the function, not the function (phase spine L396); listed separately so `02` §4.0 rule 2 can test it.* | L9, L13, L173, L201, L213–214 | A 13 · B §2.2 SC2 · C SC204 |
| 18 | **STANDING COST — contact must be kept.** | A relay is a relay only while it holds contact (L173, L258). (1) The cost regenerates every hour. (2) It is a national need with no national mandate behind it, so on the national accounting it is paid from the city's own share [DoI derivation]. (3) In a population that stops for overnight recharging, keeping contact through every clock-kept night means someone is not resting when the city rests: **the relay is the one function written for the city that may break its shared night** (RF-13). *Whether the relay needs continuous attention is not written (REQ-9; Q-6); provisional.* | L173, L258; `16` L286; frame AS-9 | A 12 · B §2.2 SC2 · C SC205 |
| 19 | **GRUDGING TOLERANCE — the resident the function does not hold.** | Arrivals were drawn by the function (L179, a pull; no refusal written, Step 1 row 74). A resident whose time is not given to the function is not forbidden; she simply has no written place (Step 1 RF-6). On the national accounting 69.8% of working time is free (≈ 103,700 workers) [DoI derivation]: the city's own work is chosen, not assigned, and a resident who chooses none of it costs nobody anything and is placed nowhere. From inside, it reads as her own choice, not as the city's shape: `02` §3.2's stronger answer, a shadow with no author. *Note (B's diffuse check):* has anyone here a reason to frame this as a problem? On admitted lines, no: the specialists are held by the function and the others have no line, so on admitted lines the matter is unspeakable. *No share of residents is stated; no finding reads the selection rule as a trait (contract RF-10). The place for such residents stays reserved (Step 1 Q-9).* | L179 (admitted part); `16` L286; Step 1 RF-6, row 74 | A 14 · B §2.2 GT, D-107 (withdrawn to here) · C GT202 |

*G3 by quadrant: STRENGTH 14 · DEFICIT 15 · STANDING COST 16–18 · GRUDGING TOLERANCE 19 (and the split, row 13).*

### 1.3 · G4 — Founding condition (anchor, PARTIAL; contract L247)

*Inputs:* Register L64 as Step 1 rows 15–16 carry it; rulings L626–627, L631–632, L645–646, L661–663, L685–689 as Step 1 rows 26–32
carry them; spec L169, L179 (admitted parts); brief §4 items 1, 4, 5. Founders come only from the Register; the real station's
operator is never a cause (`DR-19`). The date waits (`DR-16`).

*Who:* robot founders, so "founding nation" is their learned origin (brief §4 item 1): the founding stock of the one neighbor on the
highway (Künnarantaiga and Mongolia), plus the Sinian Federation, on relation and geography (Step 1 rows 15–16). The Sinian Federation
leads because the city was set up in part through a joint agreement by it (`DR-85`; brief §4 item 4), never because of the station
(Step 1 RF-1). *(Origin material: demoted to who the stock is, never a trait of residents.)* *With what:* the station's infrastructure
"provided it's maintained, or at least not-degraded", its records, research, equipment and techniques, carried on as the city's own
(Step 1 row 27). *Without what:* a tradition: a tradition passes person to person, and no one carried one across the gap (Step 1 row
28; `DR-25`). No admitted line names any other founding lack (contract REQ-10). *Under what constraint:* open (row 23).

| # | Quadrant | Finding | Source lines | Readers |
|--:|---|---|---|---|
| 20 | **STRENGTH — begun with a working instrument set and a dataset older than itself, and begun already connected.** | (1) The founders took up the station's infrastructure, records, research, equipment and techniques as the city's own, on a site already proven for the sky and the ice. (2) It was launched from the one neighbor on the highway, via Hwy 37, and the two cities' scientists and engineers later established and staffed the outpost together (L203; Step 1 row 62): **its oldest tie is a working tie, not a supply line.** (3) *What it does not notice:* **its oldest records are older than the city.** | Step 1 rows 15–16, 27 (rulings L645, L661); spec L169, L203; brief §4 items 4–5 | A 15 · B §2.3 S1 · C S204, S205 |
| 21 | **DEFICIT — the papers without the practice.** | No tradition crossed the gap; the observing program is the city's own, begun with the city (Step 1 RF-5). (1) Every technique was relearned from paper and equipment, not from a teacher: the founders had the instruments and the data, and no one who had ever done the work. (2) So **the city's continued datasets carry a seam at the founding:** the entries before it were made by a practice the city never saw done, and only the record itself can show where the seam lies. (3) Robots live for centuries (frame RF-4, reserved), so **the city's own practices may all lie inside living memory, while its inherited record lies wholly outside it**: its authority on its own methods rests on documents, not on elders. *Characteristic failures:* a technique misread from a record and repeated faithfully; and claiming a lineage, treating records as an inherited practice, **which the spec's own wording commits** ("astronomy/comms-heritage population", L11; "space-heritage nations", L179) (CF-5, CF-6; RF-14). | rulings L646, L661–663 (Step 1 rows 27–29); Step 1 RF-2, Step 1 RF-5; frame RF-4; L11, L179 | A 16 · B §2.3 D · C D204 |
| 22 | **STANDING COST — the inheritance holds only while it is kept up.** | Infrastructure outlasts its founders "provided it's maintained, or at least not-degraded" (rulings L626–627, through Step 1 row 27, row 71 one-sided). The founding gift is also a debt that never closes. Who pays, and the infrastructure's state at settlement, are not written (Step 1 REQ-4). | rulings L626–627 | A 17 · B §2.3 SC · C SC206 |
| 23 | **GRUDGING TOLERANCE — silent.** | No admitted founding line writes a cost that is permitted but punished. The agreement's terms are unwritten (Step 1 RF-4) and no finding may rest on tier gaps (`DR-12`). Under what constraint the founders came stays open: L179 against L91 (CF-7). **A null from an available generator is data** (`02` §5.1). | contract L247 | A 18 · B §2.3 GT · C §1.3 GT |

*G4 by quadrant: STRENGTH 20 · DEFICIT 21 · STANDING COST 22 · GRUDGING TOLERANCE silent (23).*

### 1.4 · G7 — Real-world inspiration (PROVISIONAL: the official picks only, as names and the developer's notes)

*Inputs:* picks L3–7 (picks are judged on structural and thematic parallel: local industry, economy, arts and music scene, work and
life culture; never on a shared nation) and L97–101, the city's four official picks, named here only as G7 list entries (Q-7):
pick 1, NOIRLab [PRIMARY], "(under authority of the NSF)" (L98); pick 2, the two mountain observatories named at L99 [PRIMARY],
"precision astronomical instrumentation operating in extreme, remote high-altitude environments" (added retroactively, L99); pick 3,
CHEXS/CHESS [SECONDARY], "(under authority of the NSF)" (L100); pick 4, MIT [SECONDARY], `though Kunlun is not a "university" setting`
(L101). **No research was done, and nothing recalled about what the picks are is used** (LAW 0-R: a recalled fact is a guess). The
whole candidate list is not on this list. Under `DR-138` item 2 the picks are a full generator; **this profile is a placeholder** for
the amendment piece that profiles the whole researched list before Step 3 (the orchestrator's plan, DEC-1149, PROVISIONAL; REQ-10;
RF-15).

| # | Quadrant | Provisional finding, from the notes only | Source | Readers |
|--:|---|---|---|---|
| 24 | **STRENGTH** | Precision instruments kept working where conditions are worst (pick 2's note); research and engineering capacity (pick 4). Agrees with rows 2 and 14; counts once with G3. | L99, L101 | A 19 · B §2.6 S · C §1.6 S |
| 25 | **DEFICIT** | Pick 4's note takes the research and engineering and leaves out the university setting. So this parallel supplies no setting through which the next practitioners are formed; it touches row 21: the remedy for the missing practice is **not** a school, on this parallel. *A statement about the parallel only, never a claim that the city lacks learning* (Q-8). | L101 | A 20 · B §2.6 D · C §1.6 D |
| 26 | **STANDING COST** | "Operating in extreme, remote … environments" names an operating burden, in kind with row 9 (C). Picks 1 and 3 carry the same note, "(under authority of the NSF)": science done under a national authority, a relation that may have to be kept up (A, B). **The authority note's quadrant is not settled** (A and B: standing cost; C: grudging tolerance, silent until researched); it is held here as a provisional signal, unplaced (Splits settled; Q-9). | L98–100 | A 21 · B §2.6 SC · C §1.6 SC, GT |
| 27 | **GRUDGING TOLERANCE** | Silent at names-only. | — | A 22 · B §2.6 GT · C §1.6 GT |

**Which parts of the spine a fuller G7 could move** (union of the three readers' lists; Q-10):
- **(a) The grudging-tolerance quadrant**, the thinnest (silent in G4 and G7, partial in G5): the picks' work and life culture (the
  picks file's own criteria, L3–6) is the likeliest source of a permitted-but-punished practice. (A a · C d)
- **(b) CF-4 and row 13's divergence:** how a facility under a national authority books its service; if the "under authority"
  parallel holds, the observatory itself answers to the nation, and the own-terms / parent-need split moves. (A c · B · C a)
- **(c) The supply's address** (row 56): through how the picked facilities stand to their funding authority. (B · C a)
- **(d) Row 21's remedy and row 25's address:** how a practice forms where there is no teaching institution. (A b · B · C b)
- **(e) Row 9 and row 26:** what keeping precision instruments in an extreme place costs, from real cases, and whether it is a named,
  visible trade or a distributed one (which touches the named axis's cost side). (A d · C c)
- **(f) The shape** (rows 51–52), if research adds a strength that is not a cost or a cost the canon lacks: G7 is the generator most
  able to change it (`02` §2, highest surprise). (A f · B · C e)
- **(g) The shared-root check:** picks 1 and 3 carry the same authority note; whether any picks share a root is Step 3's to establish,
  and places sharing a root count once (`DR-141` item 3). Any G7 finding that only restates the function counts once with G3. (A e · C)
- **G7 cannot move G2's physics.** (B)

*G7 by quadrant (provisional): STRENGTH 24 · DEFICIT 25 · STANDING COST 26 · GRUDGING TOLERANCE silent (27).*

### 1.5 · G5 — Network position (support, PARTIAL; contract L248)

*Inputs:* spec L22, L23, L24 (relation clauses), L173, L203, L205 (pre-war first sentence; contract Q-6), L258 (route and capability
clauses); energy L61–73, L107–110 (by role); entry 11 L5, L31 (background only); Step 1 rows 5–7, 39–40, 62, 74, 79.

| # | Quadrant | Finding | Source lines | Readers |
|--:|---|---|---|---|
| 28 | **STRENGTH — reach upward and along.** | **Up:** contact with orbital structures (L173, L258; counted once with row 14). **Along:** on Hwy 37 between two direct neighbors, one reached through the Mountain Pass Airport waypoint (L24); the outpost there, shared with the one neighbor on the highway (L203). So the city's working ties run to orbit and along the road to where its work went. *Background only:* a skiway on ice at the real site (entry 11 L31), on a list its compiler says to verify (L5); admissible later only as inherited infrastructure, after Step 3 verifies it (frame RF-25; RF-5). | L24, L173, L203, L258 | A 23 · B §2.4 S · C S206 |
| 29 | **DEFICIT — membership without the subnet's road.** | The city is in the Mirny subnet (L22), but ~1,200 km+ from the subnet's nearest coastal city, which its highway does not reach (L24; Step 1 RF-9). Its membership has no road under it; its subnet tie is a label whose meaning (ON) no admitted line gives (contract REQ-11). *Characteristic failure:* a tie that goes slack without anyone deciding it (CF-8). | L22–24; contract REQ-11, contract REQ-12 | A 24 · B §2.4 D · C D205 |
| 30 | **STANDING COST (PROVISIONAL) — the line must keep running.** | *On admitted lines:* the only road the city's lines give it is Hwy 37 (L24), and its self-sufficiency is bounded (L201, row 15), so whatever the city needs from beyond its site and arrives by road arrives along that one line; what moves on it, and how much, is not written (contract REQ-12). *The fuller reading, that siligel and other heavy supply arrive by shipment along it, rests on frame AS-4, which the frame marks provisional; it is not a ground of this spine (frame L551).* | L24, L201; contract REQ-12; frame AS-4 (provisional) | C SC207 |
| 31 | **GRUDGING TOLERANCE — the outpost stood last in line for power.** | (1) The outpost was "too remote to support its own dedicated power infrastructure" and ran on "residual overflow" from the national tower's continent-wide regulated grid (L205, first sentence; Step 1 RF-8; provisional on contract Q-6). (2) So it drew only what the grid had left after its other demands. (3) **The city's one shared industry was permitted at the margin and paid in waiting**, with no remedy written. Entry 9 confirms what that grid was (L61–73, by role) and does not mention the outpost (RF-1, RF-16). *Placed as a tolerance, not a standing cost: it is not a cost the city pays to remain itself (Splits settled; Q-11).* | L205 (first sentence); energy L61–73, L107–110 | A 25 · B §2.4 SC · C GT204 |
| 32 | **Direction and volume (`02` §2, G5).** | **Up** to orbital structures; **along** the plateau on Hwy 37; **out** to cities across the region (chambers, L203, while the outpost ran); **not down:** no road reaches the coast of the city's own subnet. **The way in runs through the one neighbor on the highway** (L258, approach clause). **The city sends out what it makes** (contact, records, chambers) (CF-9). **What it receives, from where and how much, is not written on any admitted line** (contract REQ-12). *The reading "matter comes in; signal and records go out" rests on frame AS-4 for its first half and is held provisional.* | L22–24, L173, L203, L258 | A 23, 26 · B §2.4 · C §1.4 asymmetry |

*G5 by quadrant: STRENGTH 28 · DEFICIT 29 · STANDING COST 30 (provisional) · GRUDGING TOLERANCE 31 · direction 32.*

### 1.6 · G8 — Demographic composition (support; counted once, as downstream of G3 and G4; contract L251)

*Inputs:* spec L26, L33–34, L36–40, L42, L46, L54–77 (ADMITTED-DEMOTED), L79, L82 (amendment clause); brief §4 items 1, 3, 4, 7, 8.
Act stamp: composition is an Act 1 inheritance; the frame infers Act 2 at the height (frame AS-8, provisional), so the rows are
ancestry, not identity. No finding rests on a within-tier gap (`DR-12`; brief §4 item 8). The rows are "heritage rows", never a trait
of residents (Step 1 RF-2). **G8 carries no signal independent of the three anchors at this step** (RF-17).

| # | Quadrant | Finding | Source lines | Readers |
|--:|---|---|---|---|
| 33 | **STRENGTH** | One body to build for: 148,497 robots, every resident under the same national robot universals (frame typicality property 4), so the city's supply serves a single energy profile (energy L42, national). And 24 origin rows, the largest, the Sinian Federation's, 15.09% of the city's own robots (a row's own figure, stated flatly): no origin row is a majority, so no stock can serve as the city's default culture, and the culture has to be the city's own (composition names the stock; time and place produce the culture). | L26, L38–40, L54; frame AS-9; energy L42 | A 27 · B §2.5 S · C §1.5 S |
| 34 | **DEFICIT** | No human half for any national practice framed as a robot–human pairing (frame typicality property 4; frame RF-12, not adopted). Same root as row 5, counted once. | L26, L91, L191 | A 27 · B §2.5 D · C D206 |
| 35 | **STANDING COST** | Holding a population that came by choice: on the method's own general statement, "a population assembled by attraction is a population that has already demonstrated willingness to move" (`02` L352–353). *A method line, not a city line; B and C found the quadrant silent on admitted city lines, and renewal (fabrication, arrivals) rests on frame AS-5 and RF-18, provisional.* | `02` L352–353; L179 | A 27 · B §2.5 SC (silent) · C §1.5 SC (silent) |
| 36 | **GRUDGING TOLERANCE** | The resident outside the specialist pull: the same entry as row 19, counted once. And a resident's bond with a human: no admitted line says any resident has one (frame SP-2); reserved (frame RF-11). | L42, L82; contract RF-10; frame RF-11 | A 27 · B §2.5 GT · C §1.5 GT |

---

## 2 · The comparison (`02` §5.1 steps 4–5)

**The table** (one row per quadrant, one column per generator; G8 counted with G3 and G4; G7 shown provisional; **A** agree ·
**C** conflict · **S** silent).

| Quadrant | G2 | G3 | G4 | G7 (prov.) | G5 (support) |
|---|---|---|---|---|---|
| STRENGTH | keeps what lies still; air an instrument; altitude free (1–3): **A** | records and links (14): **A** | records older than the city; a working tie (20): **A** | precision in the worst conditions (24): A, one root with G3 | reach up and along (28): A |
| DEFICIT | no day's edges; no human; no moisture; no warmth of its own (4–7): **A** on supply; **C** with G3 on the dark (CF-2) | produces nothing it runs on (15): **A** (supply; renewal) | the papers without the practice (21): **A** (renewal); **C** in object with G2 (CF-5) | no university setting (25): A (renewal) | no road to its own coast (29): A |
| STANDING COST | warmth and charge; running parts; a made night; the deposit (8–11): **A** | baseline; continuity; contact (16–18): **A** | upkeep of the inheritance (22): **A** | operating burden; authority note unplaced (26): A | the line, provisional (30) |
| GRUDGING TOLERANCE | stillness outdoors (12): **C** with G2's own strength and G3's purpose (CF-3) | the resident outside the function (19): A with G2 | **S** (23) | **S** (27) | the outpost last in line (31): A with G2 |

### 2.1 · Agreements (grounding)

| # | Agreement | Generators and roots | Readers |
|--:|---|---|---|
| 37 | **The place keeps.** G2 keeps physically (still air, cold, what falls stays, old ice); G3 keeps by record (the catalog; every product a record or a link); G4 began with records older than the city. Independent roots: physics, purpose and founding rulings. G2 and G3 agree on *seeing* through one root (the air), which counts once; they agree on *keeping* through separate roots. **The agreement does not rest on the archive's tagged reason** (contract RF-11): it stands on the climate lines and the ice (RF-18). **Build hard on it.** | G2 · G3 · G4 (· G7, one root with G3) | A 28 · B AG-101 · C Ag201 |
| 38 | **The city's self-sufficiency is bounded, and its supplier is unwritten.** G2: no warmth or power of its own, and demand peaks when ambient light is absent; G3: self-sufficiency is "whatever … could support" (L201), and the work makes nothing the city runs on; G5: one road, no road to its own coast, inflow unwritten. Three independent roots. **The dependency is grounded; its supplier is a shared silence** (row 44). *Narrower than "cannot keep itself": L201 says self-sufficiency is limited, not absent.* | G2 · G3 · G5 | B AG-102 · C Ag202 |
| 39 | **A standing cost in every anchor; none of them is the function; whatever runs must be kept running.** G2 (warmth and charge, running parts, a made night), G3 (the baseline, continuity, contact), G4 (upkeep of the inheritance), G5 (the line, provisional). Phase 1's failure mode, filling the cost quadrant with function, is checked: each entry is what must be paid *regardless* of the work's success (`02` §3.1). G3 and G5 share the relay: counted once. | G2 · G3 · G4 (· G5) | A 29 · B AG-103 · C Ag203 |
| 40 | **Every deficit that is not physical concerns renewal.** G3 (the work makes nothing the city runs on), G4 (the practice was not handed down), G7 provisional (no university setting), G8 (a population held by attraction, no written renewal), with Step 1's one-sided rows on the same side: the archive is written only from the deposit side (Step 1 row 75, RF-7) and the pull only from the arrival side (row 74). **The place takes in and keeps; what renews it is not in it, or is not written.** | G3 · G4 · G7 (prov.) · G8 | A 30 |
| 41 | **What lies outside the held work is permitted, unprovided, and paid in stopping and waiting.** The watcher outside pays for standing still (G2, row 12); the resident outside the function is placed nowhere (G3, row 19); the outpost paid by waiting for surplus (G5, row 31). G4 silent. Two or more agree, one silent: proceed on the agreeing ones. | G2 · G3 · G5 | B AG-104 · C Ag204 |

### 2.2 · Conflicts, each run through the both-are-true test (`02` §5.3)

- **CF-1 — The cold: free for the holdings, charged to the keepers** (G2 strength against G2 cost, with G3's archive). *Single property:*
  the site's cold. *Different objects:* seeds, ice and the record, which the cold keeps for nothing; residents, whom the cold charges for
  every rest. **Both stand:** the city spends on itself to keep things that cost it nothing to keep; the archive's keeping is free and
  only its cataloging costs (row 17). *Found independently by all three readers: the core of the named axis.* (A 31 · B CF-103 · C S202)
- **CF-2 — The dark: the instrument and the bill** (G2 against G3). G2: the dark months are the coldest stretch and get no light; G3:
  astronomy is first, and the dark months are when observing by light is possible without a break (an inference from the admitted
  polar night, L117, and the observatory's use of the stable air, L213; no research). *Single property:* the polar night's sky is clear,
  calm and dark at the time the air is coldest and no light arrives. *Different objects:* the instruments' sky; the residents' rhythm
  and supply. **Both stand.** Third order: (1) the city's best observing season is its costliest season; (2) its heaviest work and its
  heaviest draw come together; (3) the winter entries in its record are the dearest it makes, and in a lean winter the record is the one
  thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
- **CF-3 — Stillness: the place's gift, and its punished act** (G2's row 1 and row 2 against G2's row 12, sharpened by G3's purpose and
  row 18). *Single property:* the site's calm and cold, both of the air and of the observer. *Different objects:* air and instruments,
  against bodies. **Both stand:** the act the city exists for is done by instruments; the one who does it with her own eyes, standing
  still outside, pays most for it, and nobody forbids it. **The place rewards stillness in everything except its residents.** That is
  the shadow (`02` §3.2), provisional on frame Q-5 (RF-9). (A 33 · C 201, GT203)
- **CF-4 — A national need with no national mandate** (G3 against itself, its two questions). The orbital contact and the archive are
  national needs (contract L246); the national labor accounting mandates nothing (`16` L286, "–") [DoI derivation]. *Single property:*
  the city's own purpose already coincides with what the nation needs, so nothing has to be imposed; the city does it by disposition, not
  by order. *Different scales or objects:* a need at the scale of the nation, about content; a mandate at the scale of the workforce,
  about labor. *Consequence, provisionally:* the function has no outside enforcer and no booked claim, so its failure mode is a lapse,
  not a collapse; nothing written would hold it if the city's own interest moved. **Left flagged as open:** `16` §22, not on this list,
  gives a different "mandated" share (RF-10); and the mandate model may count production owed, not services such as a relay or an
  archive (RF-11). If §22's share is the city's own, the property becomes "the city mandates itself", and the conflict moves inside the
  city (REQ-7; Q-5). (A 34 · B CF-102, D-106 (withdrawn to here) · C 202, RF-201)
- **CF-5 — The site keeps everything; the founding kept no practice** (G2 against G4). *Single property:* the dome preserves what lies
  still. *Different objects:* things and records (kept), against practice, which lives only while it is being done (not kept; `DR-25`).
  **Both stand,** and together they give the named axis's second half (row 64). (C 203)
- **CF-6 — "Heritage."** The composition's selection rule uses the word (L25, L42, L82; G8) against row 21 (no practice crossed).
  *Different objects:* census rows, against residents (Step 1 RF-2). **Both stand** as Step 1 wrote them; the spec's application of the
  word to people is G4's characteristic failure (RF-14). (A 36)
- **CF-7 — Altitude as the founders' constraint** (G4, L179: the founders "discovered almost immediately that the altitude was going to
  be the defining constraint of everything they did") **against "a robot is unaffected"** (G2, L91). **Not reconciled here:** two canon
  statements; a culture pass does not adjudicate (contract L408; contract Q-7). Left flagged open, as `02` §5.3 directs. (B CF-105 ·
  A 18)
- **CF-8 — Connected and cut off** (inside G5). *Different directions and objects:* the city's work links (orbit; the outpost on its
  highway), open; its membership link (the subnet's coast), closed. **Both stand:** its ties run to where its work goes, not to where
  its parent's coast is. (B CF-104 · C 204)
- **CF-9 — The city keeps everything, yet things leave it** (row 40 against row 32). *Different objects:* **the city sends out what it
  makes and keeps what it is given.** Both stand, and the resolution sharpens row 40. (A 35)

**Open after the test:** CF-4 (pending `16` §22) and CF-7 (two canon statements). Every other conflict resolves to different objects;
none is decided unilaterally.

### 2.3 · Shared silences (shape results; not filled)

| # | Silence | Readers |
|--:|---|---|
| 42 | **Grudging tolerance is the thinnest quadrant.** G4 and G7 are silent; G2's entry rests on a Proposed frame reading (row 12); G3's entry is the unwritten side of a mechanism, not a written cost (row 19); G5's is historical (row 31). **Where `02` §3.2 says the shadow lives is the least written part of the city.** | A 37 |
| 43 | **Who pays the distributed costs.** No generator names the payer of warmth (row 8), of clearing (row 11) or of the inheritance's upkeep (row 22). | A 38 |
| 44 | **The supply and the inflow.** What comes in, from where, by what road and how much: G2 demands it, G3 bounds self-sufficiency, G5 lacks volume, G4 is silent. The city's own pre-war supply has no admitted line (contract REQ-18, contract REQ-12; frame AS-6). **The cost quadrant has a hole where its payer should be.** | A 39 · B SS-101 · C 201 |
| 45 | **A human inside the city.** Every generator is silent or negative. **None is sited here.** | B SS-102 |
| 46 | **A defining event at the height.** G6 is absent and no other generator supplies one. **None is sited here** (contract REQ-13). | B SS-103 · C 203 |
| 47 | **Who decides.** No generator names an authority over the function, the archive's outflow, the free tier or the human prohibition (law waits for the DCI, brief §4 item 12). **No author is written for anything the city keeps.** | B SS-104 |
| 48 | **What residents do outside the function.** G2, G4 and G5 say nothing; G3 has only the unwritten side of the pull; the free 69.8% [DoI derivation] is a share, not a content. | C 202 |
| 49 | **The inside of the city.** No generator gives a layout: where the warm interior is, where the instruments stand, how far between (contract REQ-5; REQ-11). | C 204 |
| 50 | **The dead.** Reserved (contract row 34); no generator speaks. | C 205 |

---

## 3 · The shape, read twice (`02` §4, §4.0; runbook L2552–2560)

**The two input sets.**
- **Reading W, the withheld-institution set (attribute canon only):** G2 (rows 1–12), G4 (rows 20–23, its Register and inheritance
  lines), and G5's attribute lines L22–24 (row 29); G8 counted once adds no independent entry. **Withheld:** the city's known
  institutional particulars (the observatory, the relay, the archive, the ice-core program, the outpost and its power), the industry
  row and the picks.
- **Reading F, the full admitted set:** W plus G3 (rows 13–19), G5's L173 / L203 / L205 / L258 (rows 28, 31, 32), G8 once, and G7
  provisional (rows 24–27), shown separately.

**Counting rule (Q-12):** one merged row is one entry; rows sharing a root are counted once (rows 5 and 34; the relay in rows 14, 18 and
28); a row resting only on a provisional frame assumption is not counted (row 30); row 6 (no moisture) is counted as a withholding.

| Quadrant | Reading W | Reading F (without G7) | Reading F (with G7, provisional) |
|---|--:|--:|--:|
| STRENGTH | 4 (rows 1, 2, 3, 20) | 6 (+ 14, 28) | 7 (+ 24) |
| DEFICIT | 6 (rows 4, 5, 6, 7, 21, 29) | 7 (+ 15) | 8 (+ 25) |
| STANDING COST | 5 (rows 8, 9, 10, 11, 22) | 8 (+ 16, 17, 18) | 9 (+ 26) |
| GRUDGING TOLERANCE | 1 (row 12) | 3 (+ 19, 31) | 3 |

| # | Reading | Finding | Readers |
|--:|---|---|---|
| 51 | **W: NET-NEGATIVE** | Deficits (6) outweigh strengths (4), with grudging tolerance the thinnest quadrant. *This location reads net-negative on G2 and G4 with G5's attribute lines, its known institutions withheld.* On the narrower W of reader A (G2 and G4 only) the label is the same on A's own counts. | A 41 · B §4 W · C Reading A (corrected; Splits settled) |
| 52 | **F: COST-DOMINANT** | Standing cost is the largest quadrant (8, against deficit 7 and strength 6; 9 against 8 and 7 with G7), with grudging tolerance thinnest. *This location reads cost-dominant on G2, G3 and G4, with G5 and G8 in support, its known institutions, the industry row [DoI derivation] and, separately, the official picks (provisional).* **The institutions add three costs, two strengths and one deficit: the standing cost is the quadrant the institutions grow.** No qualifier is attached (Splits settled). | A 42 · B §4 F · C Reading B |

**`02` §4.0 rule 2 check.** The cost quadrant fills from more than one generator class in both readings (physics: warmth, running
parts, the made night, the deposit; founding: the inheritance; on F, institutions and accounting: continuity, contact, the baseline), so
**the city's cost is imposed**, not voluntary. **But F's institutional half is chosen** (no national mandate, CF-4, provisional): on F
the cost is part imposed and part chosen, and that split is the finding. In the full reading it is the chosen cost that tips the shape
to cost-dominant, and because it is chosen and unmandated, it is the cost that could lapse without anything breaking at once.
(A 45 · B §4 · C §3)

**53 · The in-run three-step rule** (runbook L2552–2555; `02` L478–485), against the double reading.
1. **The shape gives the question.** W, net-negative: ***does its function require what it lacks?*** F, cost-dominant: ***is this place
   doing anything other than continuing to exist?*** Both readings have deficit at or above strength, so the net-negative question is
   the one they share, and the cost-dominant question is run on F as well (Q-13). On both readings the question lands on one object:
   whether what the city does can be separated from what keeps it going.
2. **The generator gives the instrument.** W: G2 (warmth, against the cold dark) and G4; the function is withheld. F: G3 (the record,
   and the industry row).
3. **The instrument gives the consequence, and here the readings separate.**
   - **W:** the question cannot be answered from inside W, because the function is what W withheld; the place reads as a set of lacks
     with no stated reason to bear them. What the site offers (still, dark, cold) **is** what withholds warmth from it: every strength is
     the cost seen from the other side, and failure is a **collapse**, now, in the cold, as a stopped recharge.
   - **F: yes, the function requires exactly what the residents lack.** The observatory needs the dark the residents cannot read the
     day by (CF-2), the stillness they cannot practice (CF-3), and the cold that keeps the archive for nothing and charges them for every
     rest (CF-1). **The city's deficits are its function's working conditions, and its residents pay, as standing cost, for the
     conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
     relay), so doing its work and staying alive are the same act, not stopping; **everything it does beyond existing is, on the national
     accounting, unmandated** [DoI derivation; Q-5], so its failure is a **lapse**, found afterward as a gap in the log.

**54 · The divergence between the two readings** (`02` L487–491; at least four axes, tense included; union of the readers' tables):

| Axis | Reading W (net-negative) | Reading F (cost-dominant) |
|---|---|---|
| **What is lost** | warmth, charge, a working part, and with them everyone's working day | the record: a night not observed, a window of contact, a catalog not kept |
| **Tense: where and when the loss happens** | **now**, in the night, in a body, in the dark months, all at once | **afterward**: in any season, slowly, entry by entry; found later by whoever reads the record |
| **Who is told** | everyone, at once: the resident whose recharge falls short | nobody, except whoever is at the far end of the relay; perhaps no one living at the time |
| **Who pays, and is it visible** | everyone, invisibly | the observing and relay trades, visibly to each other: a gap with their shift on it |
| **What enforces it** | physics | nothing at the national scale (no national mandate; Q-5) |
| **Where the remedy lives** | in the parent (the supply) | nowhere written: the keeping has no author (row 47) |
| **Recoverable?** | yes, once warmth returns | **no:** last night's sky cannot be observed again |
| **Imposed or chosen** | imposed (physics) | chosen (unmandated, CF-4) |
| **Failure mode** | collapse | lapse |

**55 · What the two readings show set side by side** (`02` §4.0 rule 3; all three readers reached it independently). The standing cost
is two costs of opposite kinds. **The imposed half (warmth) is one category paid by everyone and announces its own failure at once; the
chosen half (the watch, the catalog) is many items paid by a few and fails by lapse, not collapse** (`02` §4's cost-absent row, here
inside a cost-dominant shape). **And the record already kept cannot be lost by neglect, because the cold holds it (row 1); only its
continuation can.** The city's past is safe without anyone; its present record depends on work nothing above it orders. (A 45 · B §4
synthesis · C §3 synthesis)

---

## 4 · Each deficit's address (`02` §4.1, the peer-free half only)

| # | Deficit | Address | Why, and its consequence | Readers |
|--:|---|---|---|---|
| 56 | **Supply: the site gives no warmth or power of its own, and the work makes nothing the city runs on** (rows 7 and 15; G2, G3, G5) | **In the parent** (PROVISIONAL) | Grounded on L201 (bounded self-sufficiency) and L205 (the outpost, "too remote to support its own dedicated power infrastructure", drew on the national grid), **not on frame AS-4**. Reaching the remedy means admitting the city cannot keep itself running alone: **under-reporting** is the expected shadow (`02` L513). *Conditional:* if Step 3 finds a local source, the address moves (REQ-5). | A 49 · B D-101 · C 201 |
| 57 | **The day's edges, and the sun through the coldest stretch** (row 4) | **Nowhere at all** (earned: the latitude, L117–118) | No act remedies it; the calendar returns it (~Aug 26). The rhythm becomes an internal agreement, the clock (row 10), which is an Order matter. Its consequence for supply lives in the parent (row 56). | A 46 · B D-102 |
| 58 | **Human presence** (rows 5 and 34, one root, counted once) | **Nowhere at all** (earned: physics, L91) | A human would die there. Contact with humans happens outside the city (Step 1 RF-3); a remedy for *contact* needs a counterparty outside the city, a peer-required address, not run in-run. | A 47 · B D-103 · C 202/206 |
| 59 | **The practice was not handed down** (row 21) | **Nowhere at all, for the handed-down form** (earned: ruling, `DR-25`; no one carried it, and the people who had the practice are never a prior population, rulings L686, Step 1 row 30) | A loss no one can be blamed for or petition about; the seam in the record is permanent. **The capacity half** (rediscovery from records the city already holds) is a candidate for the Unrecognized Instrument, which runs after the profile, never before (`02` §4.2; Step 3) (Q-14). | A 50 · B D-104 · C 204 |
| 60 | **No road to its own subnet's coast** (row 29) | **In the parent** (the subnet) | A road to the subnet's coast, or the meaning of ON, would come from the subnet's scale (contract REQ-11, contract REQ-12). The tie goes slack without a grievance: under-reported, since nothing in the city's own lines says it lacks the road. Its working tie runs along the highway instead. | A 52 · B D-105 · C 205 |
| 61 | **No university setting in the parallel** (row 25; PROVISIONAL, G7) | **Diffuse** (provisional; candidate only, not adopted) | *The unspeakable check:* if residents arrive already formed (fabrication and immersion, frame AS-10), nobody may ever have had a reason to name this as a lack. Provisional until Step 3 (Q-8). | A 51 · B (no address) · C (a, provisional) |

*Not addressed:* row 6 (no moisture), which has no consequence on admitted lines. *Not deficits after Round 3:* "removal" (row 1's other
face), the unbooked national service (open conflict CF-4) and the resident outside the function (a tolerance, row 19).

**62 · The count.** **Six deficits addressed, five firm and one provisional; three address kinds: nowhere at all ×3 (rows 57, 58, 59),
in the parent ×2 (rows 56, provisional, and 60), diffuse ×1 (row 61, provisional).** None is multiply addressed. *In its own past:* none
applies, and no earlier-state comparison runs in-run. *In a neighbor's present:* not run, because it would need another location's
lines. **Three "nowhere at all" addresses is a count to distrust** (`02` L515: "**Rare, and must be earned**"); each is earned on a
stated ground (latitude, physics, a ruling), and row 59's carries a capacity half that may yet be the city's own unrecognized answer
(Q-14). **The two "in the parent" addresses carry the city's supply and its subnet tie, so a single habit of under-reporting would hide
both at once.** *(The peer-required half is not run, by the brief; the one neighbor on the highway is a relation only.)* (A 53 · B
count · C count)

---

## 5 · Population ÷ extent (one division; no interpretation)

**63 ·** 148,497 ÷ 15 km² = **9,899.8 per km²** (the extent row's `@10k` area, as the frame carries it, frame L174–178). The row's
second area gives 148,497 ÷ 21 km² = **7,071.3 per km²**, the same construction. Both checked by hand by all three readers. **Band: 4**
(Census I, 148,497; `DR-4`). **Divergence: none can be declared,** because the extent was computed from the population at the band's
raw assumed densities (10,000 and 7,000 per km², no site factor; frame RF-20, frame Q-2), so the division returns the density the area
was computed from (14.85 → 15 km²). The profile above is written of the whole city; the Band 4 decomposition is deferred by ruling
(`DR-4`), and this pass says so. (A 54 · B §6 · C §5)

---

## 6 · The named axis

**64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

*This wording is the merge's recommendation, put to the developer as Q-15.* It is the wording, of the three the readers proposed in
Round 3, that claims least and stands on admitted lines only: **it names no supplier** (the supply's source is unwritten, row 44), **it
names no payer** (who pays the distributed costs is unwritten, row 43), and **it rests on no tagged reason** (it does not need the
archive's possibly self-originated motive, contract RF-11; "what lies still" stands on still air, retained snow, old ice and cold, L103,
L108–114, L214). Its core is CF-1, found independently by all three readers.

**Stated plainly.** What is set down here (seed, ice, data, the sky's own record, a mark on the ground) is held by the cold, the
stillness and the dark at no cost to anyone. What must be kept going (warmth, charge, a scheduled night, a practice, an unbroken record,
a relay, the inheritance's upkeep) is not kept by the place at all. The place's deficits are its function's working conditions. Its
standing cost comes in two kinds: an imposed half that announces its own failure at once, and a chosen half that nothing above the city
orders, which can only lapse. **The city's past cannot be lost by neglect; its present record can.**

**What it hands to later phases** (union):
- **Daily life:** warmth and rest as every resident's economy; warmth, not food or space, as the scarce thing; a night made by agreement
  for ~264 days a year, and who sets it; outdoors as a place crossed, not one stayed in (rows 8, 10, 12).
- **The inverted year:** the dark months as both the observing season and the costliest season (CF-2).
- **Exchange:** the function done by disposition, not by order; the city's work feeds nothing at home; it sends out what it makes and
  keeps what it is given (rows 13, 15, 32; CF-4, CF-9).
- **The city that ranks first the work nobody above it asks for** (row 13).
- **Meaning:** the keepers' relation to records older than any of them; the seam in the record at the founding; loss as a gap found
  afterward and permanent, so continuity carries weight (rows 21, 55).
- **Order:** who keeps the clock; who allocates warmth and charge; who decides about the free tier; no author for what the city keeps
  (rows 10, 47).
- **Relations:** ties run along the road to where the work goes and up to orbit; the subnet tie has no road; every contact with a human
  is outside the city (rows 28, 29, 58).
- **The shadow:** lapse without a signal; the still watcher outside, unforbidden and paying; the resident with no written place (rows
  12, 19, 55).

---

## 7 · HANDED FORWARD

| # | Target | Row handed forward | From | Readers |
|--:|---|---|---|---|
| 65 | **Step 3** | Research the deficits (phase spine Phase 1, process F): the city's supply, with the ambient wind and solar resource checked, not assumed (row 56; RF-8); a real culture that heats a still, cold, high place from outside; a real case of relearning a practice from records alone (row 59); a real case of membership without a road (row 60); a real culture that keeps a record it is not required to keep, or whose institutions work by disposition, not order, and how it avoids lapse (CF-4). | rows 56–60; CF-4 | A 63 · B HF-101 · C 201 |
| 66 | **Step 3** | The whole pick list, every row and tier, at full depth (LAW 0-P; `DR-144`, `DR-146`); then the G7 amendment piece, before Step 3's later work, re-reading the parts a fuller G7 could move (§1.4 list a–g) and both shape readings. | rows 24–27, 51–52 | A 63 · B HF-102 · C 202 |
| 67 | **Step 3** | The Unrecognized Instrument (Step 3.6; `02` §4.2), run after this profile and never before: does the city already hold, in its records, the practice it cannot inherit (row 59)? Does it keep something going without an order that would carry the watch (row 55)? And on the supply (row 56), the unbooked service (CF-4) and the resident outside the function (row 19). | rows 19, 55, 56, 59; CF-4 | A 64 · B HF-103 · C 204 |
| 68 | **Step 3** | Verify the physical readings this spine leans on: the calm air as little usable wind (RF-8); the surface keeps traces (RF-7); the design-grade accumulation, its coefficient's basis and a snow density (REQ-6); the READER data period (RF-4); the skiway and its season (RF-5; frame RF-25); the satellite cold figure stays held (contract REQ-15). | rows 1, 7, 11, 28 | B HF-104 · C 203 |
| 69 | **Phase 2** | The inverted year: the dark months as both the observing season and the costliest; the charging night through ~131 days of polar night (frame RF-16). The language supporting tier (contract REQ-2; frame Q-6) is untouched by this spine. | CF-2; row 4 | B HF-105 · C 213 |
| 70 | **Phase 3** | Half B [DoI derivation]: base 30.2%, national mandate 0.0%, free 69.8%; the function as chosen work; what moves on Hwy 37 and how much; what the city receives (the unwritten inflow). After REQ-7 and REQ-8. | rows 13, 16, 30, 32, 44 | A 61 · B HF-106 · C 206 |
| 71 | **Phase 4** | The named axis and the two-kind standing cost: what each costs an ordinary person between one hour and the next; warmth as the scarce thing; the made night; outdoors as a place crossed; what the function fails to provide for residents outside it; the function done by disposition, tested against `16` §22 before it is written as unordered (Q-5). | rows 8, 10, 12, 17–19, 55, 64; CF-4 | A 56, 57 · B HF-107 · C 205 |
| 72 | **Phase 5** | Direction: up and along, never down (CF-8); the line along Hwy 37 (row 30, provisional); the outpost (Step 1 RF-8); the parent-need divergence: the nation needs the relay and the vault, the city ranks astronomy first (row 13); contact with humans only outside the city (row 58; Step 1 RF-3). | rows 13, 28–32, 58 | A 59, 60 · B HF-108 · C 207 |
| 73 | **Phase 6** | Keeping as identity; keeping versus being kept: what "record" means to keepers whose oldest records predate them; the seam in the record at the founding; loss as a permanent gap; lapse without a signal. | rows 21, 37, 55; CF-1, CF-5 | A 62 · B HF-109 · C 208 |
| 74 | **Phase 7** | The clock-kept night and who keeps it; the relay that may break the shared night (RF-13); prohibitions kept out of the capability frame (`02` §3.3): human presence, stated there as a policy; any rule on the archive's outflow (Step 1 REQ-6); who decides about the free tier; who allocates warmth and charge; the place, if any, of the resident the function does not hold. Law waits for the DCI. | rows 5, 10, 18, 19, 47 | A 58 · B HF-110 · C 209 |
| 75 | **Step 5** | Read the city's own culture material and the withheld prior extrapolation last, as a check against the axis and both shape readings, never as an input. | rows 51–55, 64 | A 65 · B HF-111 · C 211 |
| 76 | **Step 7** | Gate 9's second run on the mechanisms this spine writes: the resident the function does not hold and the pull (Step 1 row 74); stillness outdoors; warmth allocation; the made night; the record's continuity. | rows 10, 12, 17, 19 | A 66 · B HF-112 · C 210 |
| 77 | **Phase 10** | G1, the symbol pair, stays deferred (`DR-8`); reconcile it against this profile only once Phases 1–9 exist. Nothing here was written toward it. | `02` §2 G1 | A 67 · B HF-113 · C 212 |

*Phase targets 2, 3 and 5 follow the contract's own use (contract REQ-2, contract REQ-10, contract REQ-11, contract REQ-12); Phase 4 follows `02` §2 G3; Phase 6
follows contract REQ-13; Phase 7 follows `02` §3.3. The phase spine's other phases are outside this list's admitted span.*

---

## 8 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-1 — The energy file's entry #11 names neither the city nor the outpost.** It describes the continent's grid as regulated by the
  national tower (L61–73) and says the subnets tied into it "plausibly" took a shock at the collapse (L84–87): a post-war event, hedged,
  with no pre-war line on the city's own supply. #11 supports the grid's existence and regulation, not the outpost's residual draw. The
  datasheet's zero-hit claim (DS L36) holds on a full read, and Step 1 REQ-8 is answered in part. **Not adopted** as the city's power
  source (frame AS-6). (A RF-4 · B DD-104 · C RF-207)
- **RF-2 — Energy L42 as a national statement.** "Robots need stable, high-density siligel-compatible power" sits in a section about
  another location's grid; used here as national, in support only. *Would decide:* the wording of row 8. Q-1. (B RF-108)
- **RF-3 — The READER annual mean has no stated basis.** −53.9 °C (L8, L15) is neither the plain (−647.5 ÷ 12 = −53.96 °C) nor the
  month-weighted (−19,708.5 ÷ 365 = −54.00 °C) average of its own twelve means (recomputed by all three in Round 3). No finding turns on
  0.1 °C; the spec's figure governs. **Not adopted.** (B RF-105)
- **RF-4 — The READER data period is mislabeled.** L6 gives "every full year 1991–2025", L7 "Full data range: 2005–2026", L9 "Years per
  month in the normal: 21–21"; twenty-one years fits 2005–2025, not 1991–2025. Spec L145 (admitted) and DS L27–28 repeat "1991–2025". The
  means themselves are unaffected. Q-16. (C RF-204; confirmed by A and B)
- **RF-5 — A skiway at the real site** (entry 11 L31; frame RF-25). Background only; admissible later as inherited infrastructure, after
  Step 3 verifies it and its season (L5). **Not adopted.** (A RF-6)
- **RF-6 — The industry sheet's status header is stale against its own body.** L3–4 say "Results not yet computed", while Half B is
  computed (L241–286) and L1 records refreshes on 2026-10-28 and 2026-11-03; L1 also says narrative sentences quoting older percentages
  were not rewritten; and L1 says "all 35 city sections" while L241 says "THE 37-CITY RUN". *Would decide:* nothing here; the row is used
  as a [DoI derivation], dated by L1. Q-17. (A RF-5 · C RF-202)
- **RF-7 — The surface keeps traces.** ~18 mm a year retained (design-grade), air movement "close to irrelevant" (L114), no whiteout
  under a clear sky: as an inference, tracks and works on the surface would persist a long time. **Not adopted;** Step 3. (B RF-104 ·
  C S202)
- **RF-8 — The calm withholds wind, and the dark withholds sun.** Mean winds of 3–5 m/s at a wind minimum (L103) and ~131 sunless days
  (L117): as physical inference only, neither looks able to carry the dark-season load. *Would decide:* row 56's address. **Not adopted;**
  the spine uses only "demand peaks when ambient light is absent"; Step 3. (B RF-103 · C RF-205)
- **RF-9 — The shadow rests on a Proposed reading.** Row 12 and CF-3 use frame G0-5 ("safer moving than resting", frame L317), Proposed,
  not canon. *Would decide:* whether the still-watcher shadow stands. Carried with frame Q-5. (C RF-209 · A 8)
- **RF-10 — Two "mandated" figures for one city, and two meanings of "free".** Half B (L286) gives a national mandate of 0.0% and free
  69.8%; the datasheet copies, from `16` §22 (not on this list), "Mandated 26.2% … FREE 43.6% … Distinctive tier 69.8%" (DS L32). Half B's
  free figure equals §22's distinctive tier (both 69.8% = 100 − 30.2), so the two sheets measure different objects, and §22's mandated
  share cannot be the national one. *Would decide:* whether row 13's "no order from above" is also "no order at all". **Not
  adjudicated;** REQ-7, Q-5. (A RF-2 · B DD-101 · C RF-203)
- **RF-11 — The national accounting's scope.** The src codes speak of "canon % from `04` §3" and "derived from the food debt" (L244), so
  the mandate model may count production owed, not services such as a relay or an archive. *Would decide:* whether CF-4 is a finding about
  the city or about the model. **Not adopted as fact;** Q-5. (B RF-102 · C RF-201)
- **RF-12 — What the baseline is spent on.** 28.6 of the 30.2 baseline points come from terms not on this list; DS L33 says the human-keyed
  terms are multiplied by zero here, and the counts use the flat national working value, not the city's own factor (DS L32). *Would decide:*
  row 16's content. **Not adopted;** REQ-8. (B RF-107; confirmed by A and C)
- **RF-13 — The relay and the observing may both run against the national overnight rhythm.** Row 18 (contact) and CF-2 (observing needs
  the dark) both sit in the hours a resting population rests. *Would decide:* how the city's night is divided. **Not adopted;** Q-6.
  (A RF-7)
- **RF-14 — The spec's "heritage" wording performs G4's characteristic failure** (row 21; L11, L173, L179). *Would decide:* the writing
  rule for every later phase (Step 1 RF-2, Step 1 Q-2). **Not adopted;** recorded as evidence for Step 1 Q-2. (A RF-3)
- **RF-15 — The picks' notes as provisional G7 signals.** Two picks "(under authority of the NSF)" (L98, L100); the university setting
  left out (L101). *Would decide:* CF-4, row 61's address, row 19, and how a robot-only city renews its specialists (with frame RF-18).
  **Not adopted;** Step 3. (B RF-106)
- **RF-16 — The outpost's power ties it to the national tower's years.** The tower regulated the continent's grid (energy L61–73,
  L107–110); the outpost ran on that grid's residual overflow (L205, pre-war clause); so the outpost, as written, worked while the tower's
  grid stood, which was after ~2688. *Would decide:* it places one admitted particular on the later side of the open orbital threshold
  (frame Q-4; contract RF-2). **Not adopted:** no line dates the outpost, and the frame question is the developer's. (B RF-101; A and C (a))
- **RF-17 — G8 is wholly constructed at this step** (rows 33–36). *Would decide:* that G8 carries no weight in the comparison until a
  composition finding appears that none of G2, G3 and G4 produces. **Not adopted as a rule;** Q-2. (A RF-1)
- **RF-18 — The keeping agreement does not need the archive's reason.** Row 37 stands on G2's climate and ice lines; the seed archive's
  "record" motive (contract RF-11) is corroboration only. (C RF-208)
- **Carried forward unchanged:** contract RF-1 to RF-24; frame RF-1 to RF-26; Step 1 RF-1 to RF-9.

### Requests (REQ)

- **REQ-1 — The universe repo's `Locations/` folder beyond its README.** The MUST OPEN address is a folder; this list admitted only the
  README (DS L14 counts four files and records no other naming the city). *Sensitivity:* low. (B REQ-106 · C REQ-205)
- **REQ-2 — The `Stations/` folder beyond the airstrip list.** Only two spans of one file were admitted. *Holds back:* inherited physical
  infrastructure (`DR-24`). *Sensitivity:* moderate. (B REQ-107)
- **REQ-3 — To the orchestrator: the graph hook's wording.** It fired as "MANDATORY … applies to subagents too"; disregarded under
  `DR-145` item 2; recorded so the carve-out stays visible. (C REQ-206)
- **REQ-4 — The physiology file and its cold companion** (carries frame REQ-4). *Holds back:* rows 3, 8, 9 and 12 and CF-3, which rest on
  the frame's Proposed summary. *Did instead:* used only that summary, with no temperature written for any effect on a robot.
  *Sensitivity:* high; the grudging-tolerance quadrant's main entry rests on it. (A REQ-2 · B REQ-104 · C REQ-201)
- **REQ-5 — The city's pre-war power and siligel supply** (carries contract REQ-18 and frame REQ-6), with Step 3 checking the wind and
  solar resource (RF-8). *Holds back:* row 8's payer, row 56's address, row 44. *Did instead:* stated the demand only. *Sensitivity:*
  **high**. (A REQ-3 · B REQ-103 · C REQ-203)
- **REQ-6 — The retention coefficient's basis, and a snow density** (carries contract REQ-14). *Holds back:* row 11's size, and whether
  clearing is a material cost. (A REQ-5; Round 3, all three)
- **REQ-7 — `16` §22 (the city's own section) and `04` §3** (what "mandate" means; whether §22's 26.2% is local, and who mandates it).
  *Holds back:* row 13's third order, CF-4, RF-10, RF-11, Phase 3. *Did instead:* read Half B's national mandate only, tagged.
  *Sensitivity:* **high**; it decides whether the chosen half of the cost is chosen. (A REQ-1 · B REQ-101 · C REQ-202)
- **REQ-8 — Column D and the baseline formula for a city with no humans** (`09` §3.6; the `16` formula). *Holds back:* row 16's content.
  *Did instead:* reported the 1.575-point robot term and the 28.6-point remainder. *Sensitivity:* moderate. (B REQ-102)
- **REQ-9 — What the relay physically requires:** continuous attention, or contact at intervals. *Holds back:* row 18's third order and
  RF-13. *Sensitivity:* moderate. (A REQ-6)
- **REQ-10 — The whole pick list, researched, for the G7 amendment piece** (carries contract REQ-4; LAW 0-P; `DR-144`, `DR-146`).
  *Holds back:* rows 24–27, the grudging-tolerance quadrant and the shape (§1.4 list). *Sensitivity:* high. (A REQ-4 · B REQ-105)
- **REQ-11 — A physical layout** (carries contract REQ-5). *Holds back:* row 12 and CF-3 (how far the instruments stand from the warm
  interior). (C REQ-204)
- **Carried open:** contract REQ-3 to REQ-7, REQ-9 to REQ-16, REQ-18; frame REQ-3 to REQ-6, REQ-8 to REQ-12; Step 1 REQ-1 to REQ-11
  (REQ-8 now partly answered, RF-1).

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.** The orchestrator files them.

- **Q-1 — May energy L42 (a robot population's need for stable, high-density power) be read as national?** **Recommended answer
  (PROVISIONAL):** yes, as corroboration only; brief §4 item 12 governs (a robot's charge is electric charge from the supply; no rate or
  temperature is written). (B Q-104)
- **Q-2 — How is G8 weighted at Step 2: zero independent generators, or once with G3 and G4?** **Recommended answer (PROVISIONAL):** use
  the frame's wording, "counted once, as downstream of G3" (frame L143), and say that it adds no independent weight; the two readings are
  the same substance in different words. G8 re-enters as an instrument where a later phase needs the composition's own particulars
  (Borrowed Form, `02` L321). (A Q-3; Round 3, A (c))
- **Q-3 — The deposit and its removal: a standing cost, a near-absence, or the other face of a strength?** **Recommended answer
  (PROVISIONAL):** as written: the retention is row 1's strength, accumulation its other face (no separate "removal" deficit, since its
  finder withdrew it); clearing is a standing cost in kind whose size is undetermined (row 11) until the coefficient's basis and a snow
  density are known (REQ-6); no address is run for removal until then. (Round 3: A (a) others, B (a) A in kind, C (c))
- **Q-4 — Is G2's standing cost one item (energy) or several (warmth and charge; running parts; the made night)?** **Recommended answer
  (PROVISIONAL):** several, as written (rows 8–11), each on its own object; row 9 is flagged as resting on the frame's Proposed cold
  reading, and the split is a presentation choice that does not change the shape's label. (Round 3, C (c))
- **Q-5 — Which figure is the city's labor mandate, Half B's national 0.0% or §22's 26.2%; and is the relay and archive a national
  mandate, an unbooked service, or the city's own choice?** **Recommended answer (PROVISIONAL):** both figures stand, on different objects:
  Half B's 0.0% is the national mandate (L244–245 define "–" so) and governs in-run, since it is the MUST OPEN address; §22's 26.2%, if it
  is the city's own determination, is a share the city mandates for itself. Write the relay and the archive as the city's own choice that
  serves the nation (CF-4), keep CF-4 open, and read §22 (REQ-7) and the model's scope (RF-11) before any phase writes the function as
  unordered; if the developer intends a national mandate, `16` needs a mandate row for the city. (A Q-1 · B Q-102, Q-103 · C Q-203;
  Round 3, A (c), B (c), C (c))
- **Q-6 — Does the relay need continuous attention?** **Recommended answer (PROVISIONAL):** write only that contact must be kept, as a
  standing cost of the function, until the relay's physical form is set (REQ-9); write no staffing pattern. (A Q-2)
- **Q-7 — May real-world pick names be written in a pass?** **Recommended answer (PROVISIONAL):** yes, as G7 list entries only, never as
  locations of this universe and never as a comparison; a pick whose name is itself a place (pick 2) is cited by its position on the
  list, as this file does. (C Q-204)
- **Q-8 — Does the note on pick 4 (`though Kunlun is not a "university" setting`) withhold a teaching institution, or only the campus
  setting; and where does row 61 sit?** **Recommended answer (PROVISIONAL):** read it as the developer's exclusion of the university
  setting of that pick only, never as a claim that the city lacks learning; row 61 stays a diffuse, provisional candidate, and no finding
  rests on it until Step 3. (A Q-4 · B Q-106; Round 3, A (c), B (c))
- **Q-9 — Is the picks' "(under authority of the NSF)" note a standing cost or a grudging tolerance?** **Recommended answer
  (PROVISIONAL):** hold it unplaced, as row 26 does, until Step 3's research shows what the authority relation costs or permits.
  (Round 3, A (c), B (c))
- **Q-10 — Is an amendment piece after the whole list is researched the right home for the full G7 profile?** **Recommended answer
  (PROVISIONAL):** yes; it re-reads the parts listed in §1.4 (a–g) and both shape readings (row 66). (B Q-105)
- **Q-11 — Is the outpost's last-in-line power a standing cost or a grudging tolerance?** **Recommended answer (PROVISIONAL):** a grudging
  tolerance, as written (row 31): it was permitted at the margin and paid in waiting, not a cost the city pays to remain itself. (Round 3,
  C (c); A (a) C)
- **Q-12 — How are quadrant entries counted for the shape?** **Recommended answer (PROVISIONAL):** by the rule stated in §3 (one merged
  row is one entry; shared roots count once; a row resting only on a provisional assumption is not counted), and the labels reported with
  that rule; under it, W reads net-negative and F cost-dominant, and B's withdrawn "doubled strength" is not used. (Round 3, A (c))
- **Q-13 — Which shape reading does the spine stand on, and is the shared question the net-negative one?** **Recommended answer
  (PROVISIONAL):** both readings, with the synthesis of row 55 (an imposed single cost paid by everyone, which collapses; a chosen keeping
  paid by a few, which lapses); build on F, keep W beside it, because the difference between them is the finding; the shared question is
  the net-negative one, and the cost-dominant one is run on F as well. (A Q-5 · B Q-101 · C Q-201)
- **Q-14 — Is a deficit whose remedy a ruling forbids "nowhere at all, earned", and are three such addresses acceptable?** **Recommended
  answer (PROVISIONAL):** yes, each earned on a cited ground (latitude, physics, a ruling), with the address saying it was earned by ruling,
  not by physics; record that the practice deficit's capacity half is handed to Step 3.6. (B Q-107 · C Q-205)
- **Q-15 — The named axis: which wording?** The three Round 1 axes were A, "The cold keeps the record for nothing and charges the keeper";
  B, "A keeper that cannot keep itself"; C, "Still things keep; running things cost". In Round 3 each reader proposed a near-identical
  single wording (Splits settled). **Recommended answer (PROVISIONAL):** ***"The cold keeps what lies still for nothing; the keepers, and everything
  that must keep running, cost."*** (C's Round 3 wording), because it claims least: no unwritten supplier, no payer, no tagged reason.
  If the developer prefers a wording that names the payer, A's Round 3 form ("the keepers pay for everything that must keep running")
  is the next least, but it asserts a payer that row 43 finds unwritten. (Round 3, all three (c) or proposed)
- **Q-16 — The READER data period (RF-4).** **Recommended answer (PROVISIONAL):** correct READER L6, spec L145 and DS L27–28 to the
  period the file's own L7 and L9 imply (2005–2025); leave the means as they stand. (C Q-202)
- **Q-17 — `16`'s status header (RF-6).** **Recommended answer (PROVISIONAL):** amend L3–4 to say the results are computed and dated by
  L1, and reconcile "35" with "37". (C Q-206)
- **Q-18 — To the orchestrator: does a place-derived adjective on a positional PROOF line (entry 10's last line, a data-set title) count
  as a forbidden name needing an EXEMPT line?** **Recommended answer (PROVISIONAL):** mark it EXEMPT, the conservative form; it does no
  harm. The PROOF blocks are not copied into this file. (Round 3, A (c), B (c), C (c))
- **Carried open, not repeated:** contract Q-1 to Q-23; frame Q-1 to Q-12; Step 1 Q-1 to Q-13. This spine leans on frame Q-5 (the cold
  reading), contract Q-6 (L205's clause), contract Q-7 (CF-7), frame Q-2 (the extent band) and frame Q-4 (RF-16).

---

## 9 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs | Readers |
|--:|---|---|---|---|
| 78 | DS L32: "Mandated 26.2% … FREE 43.6% … Distinctive tier 69.8%", from §22 | Half B L286: national mandate 0.0%, free 69.8%, src "–" | Live Half B for the national mandate; not a contradiction of figures but two meanings of "free" (RF-10); §22 is not on this list | A 68 · B DD-101 · C 204 |
| 79 | DS L32: baseline 44,809 | Half B L286: 30.2% | **Agrees** (44,809 ÷ 148,497 = 30.17%); by hand, 28.6% × 148,497 (42,470.1) + 15.75 per 1,000 × 148,497 (2,338.8) = 44,808.9: the count rebuilds from DS L34's old rate plus `16` L1's robot term | B DD-102 |
| 80 | DS L33: "The free tier is 71.4% of distinctive" | DS L32's own figures: 43.6 ÷ 69.8 = 62.5% | Internal conflict (Step 1 row 97); the source is not on this list | B DD-103 |
| 81 | DS L36: the energy-grid file has "zero hits for Kunlun" | Entry 9, read whole: no line names the city, the outpost or the airport; #11 concerns the national grid as a whole | **Agrees** on a full read (RF-1) | A 69 · B DD-104 · C 205 |
| 82 | DS L28: READER cited as "L1–18"; annual "−53.9" | Entry 10 has 17 lines (`wc -l`); its annual matches; its basis is unstated (RF-3) | Live line count; the content agrees | A 70 · B DD-107 · C 202 |
| 83 | DS L27–28: "every full year 1991–2025" | READER L7, L9: data range 2005–2026; 21 years per month | Live; the datasheet copies the label conflict (RF-4) | C 203 |
| 84 | DS L10: "6 of 6" MUST OPEN addresses | Phase spine L329–340 lists six addresses | **Agrees** (checkable now) | A 71 · B DD-105 · C 201 |
| 85 | DS L14–15: the universe folder holds four files, one naming the city (README L20) | README L20, the Mirny subnet's member list | **Agrees** for the README; the enumeration is not checkable on this list; the line is not copied | A 72 · B DD-106 · C 206 |
| 86 | DS L29: the skiway row, quoted with its operator column | Entry 11 L31 | **Agrees** as text; the operator is a coordinate only and is not reproduced (`DR-19`) | A 73 · B DD-108 · C 207 |
| 87 | DS L4–5, L42–46: the spine and the profile do not exist "until Kunlun's own Steps 1–2 actually run" | The contract, frame and Step 1 ran 2026-11-29; this unit is Step 2 | Live; the datasheet is dated | A 74 · B DD-109 · C 208 |
| 88 | DS L17, L21, L23, L31: "the most extreme version"; "Among the calmest recorded"; lands ≈ 18 mm as plain; effective altitude with no caveat | Contract L329, Step 1 rows 88–89, contract RF-13, contract RF-14 | Live (as Step 1 rows 87–89, 96); not repeated further | B DD-110 |

*Rows already recorded by Step 1 (DS L16, L17, L21, L23, L24, L26, L27, L30, L31, L33–35, L37–40) are carried, not repeated.* (A)

---

## Found by / confirmed by (single-reader finds, written under union)

*"Confirmed" means another reader named the find as right, or recomputed it, in Round 3. A find with no confirmer stands on its
finder's citation, inside every reader's admitted range.*

| Find | Where written | Found by | Confirmed by |
|---|---|---|---|
| The sky does not misreport itself ("when visibility closes, something is actually falling", L114) | row 1 | A 1 | — |
| Accumulation as the other face of keeping | row 1 | A 5 | B, C (Round 3: the same property read as a strength) |
| The air as an instrument: a condition, not a material, not used up by use | row 2 | C S201 | B (dark-sky strength, same root) |
| No moisture in the air | row 6 | B §2.1 D3 | — |
| The site gives no warmth and no power of its own | row 7 | C D201 | A (Round 3: (a) both) |
| Keeping running parts running in the cold | row 9 | C SC202 | — |
| Ten of the twelve monthly means below −40 °C | §1.1 figures | C §1.1 | B (Round 3) |
| Season means: May–Aug −63.4 °C, Nov–Jan −38.3 °C, difference 25.1 °C | §1.1 figures; row 4 | B §2.1 hand checks | A, C (Round 3 recomputed) |
| Astronomy, the city's first purpose, has no admitted parent need | row 13 | A 9 | B (Round 3, (a)) |
| The baseline 30.2% as a standing cost [DoI derivation] | row 16 | B §2.2 SC1 | A (Round 3, (a)); C (recomputed) |
| The two halves of continuity fail with opposite signals (relay at once; catalog by nobody) | row 17 | B §2.2 SC2 | — |
| The relay may break the shared night | row 18; RF-13 | A 12 | — |
| The diffuse, unspeakable check on the resident outside the function | row 19 note | B D-107 | — |
| A founding by relation: the oldest tie is a working tie | row 20 | C S205 | A 15 ("begun already connected") |
| Characteristic failure: a technique misread from a record and repeated faithfully; authority on documents, not elders | row 21 | C D204 | — |
| The spec's own "heritage" wording commits G4's characteristic failure | row 21; CF-6; RF-14 | A 16, 36 | — |
| G7 standing cost: an operating burden named by pick 2's note | row 26 | C §1.6 SC | — |
| G7 cannot move G2's physics | §1.4 | B §2.6 | — |
| The line must keep running (provisional) | row 30 | C SC207 | — (Round 3: A and B flagged its provisional ground) |
| The way in runs through the one neighbor on the highway (L258) | row 32 | B §2.4 | — |
| No origin row is a majority; the culture has to be the city's own | row 33 | C §1.5 S | — |
| G8 standing cost: a population held by attraction (`02` L352–353) | row 35 | A 27 | B (Round 3 found the passage) |
| A resident's bond with a human, reserved | row 36 | A 27 | — |
| Every non-physical deficit concerns renewal | row 40 | A 30 | — |
| The site keeps everything; the founding kept no practice | CF-5 | C 203 | A (Round 3: "covers the widest set of findings") |
| The city sends out what it makes and keeps what it is given | CF-9 | A 35 | — |
| Altitude as the founders' constraint (L179) against L91, left open | CF-7 | B CF-105 | A 18; B (Round 3) against C's "Unresolved: none" |
| A human inside the city: none is sited here | row 45 | B SS-102 | — |
| Who decides: no author for anything the city keeps | row 47 | B SS-104 | — |
| The inside of the city; the dead | rows 49, 50 | C 204, 205 | — |
| Divergence axes "where the remedy lives" (B) and "recoverable?", "imposed or chosen" (C) | row 54 | B §4 · C §3 | A (Round 3, (a) both) |
| Two "in the parent" addresses would hide under one habit of under-reporting | row 62 | B §5 count | — |
| The energy file's L42 as a national statement | RF-2; Q-1 | B RF-108 | — |
| The industry sheet says "35" city sections at L1 and "37" at L241 | RF-6 | C RF-202 | A, B (Round 3) |
| The READER annual mean has no stated basis | RF-3 | B RF-105 | A, C (Round 3 recomputed) |
| The READER data period is mislabeled | RF-4 | C RF-204 | A, B (Round 3) |
| The national accounting's scope may exclude services | RF-11 | B RF-102 | — |
| 28.6 of the 30.2 baseline points come from terms not on this list | RF-12 | B RF-107 | A, C (Round 3) |
| The outpost's power ties it to the national tower's years | RF-16 | B RF-101 | A, C (Round 3, (a)) |
| The keeping agreement does not need the archive's reason | RF-18 | C RF-208 | — |
| The relay's physical requirement | REQ-9 | A REQ-6 | — |
| A physical layout | REQ-11 | C REQ-204 | — |
| The graph hook's wording, to the orchestrator | REQ-3 | C REQ-206 | — |
| Datasheet: the baseline rebuild; the 71.4% against 62.5% internal conflict | rows 79, 80 | B DD-102, DD-103 | A, C (Round 3 rebuild confirmed) |

---

## Splits settled

| # | Point | A's view | B's view | C's view | View written | Reason |
|--:|---|---|---|---|---|---|
| SP-1 | **Snow per decade** | ~180 mm water equivalent (Round 3) | ~180 mm water equivalent; 171 mm on the table's 19.0 mm (Round 3) | Round 1: "under 2 cm a decade"; **Round 3: corrected by C itself** to ~18 cm water equivalent; depth not computable | **About 180 mm water equivalent a decade on ~18 mm a year; depth cannot be computed from admitted lines (no density)** (row 1) | A slip C confirmed; 18 × 10 = 180 |
| SP-2 | **C's withheld-set shape label** | net-negative | net-negative (and cost-heaviest on C's counts) | Round 1: "balanced, leaning cost"; **Round 3: corrected by C itself** to net-negative on its own counts | **W: net-negative** (row 51) | A slip C confirmed: on C's own counts (strength 3, deficit 4) deficits outweigh strengths |
| SP-3 | **F's qualifier** | "tied with deficit" | "a doubled strength" (**withdrawn in Round 3**: it misapplied `02`'s "Doubled" row) | none (Round 3: both qualifiers supported by their own counts) | **F: cost-dominant, no qualifier** (row 52); on merged counts standing cost leads | B's withdrawal is evidence for the narrower reading; A's tie does not hold on merged counts (Q-12) |
| SP-4 | **The named axis** | R1: "The cold keeps the record for nothing and charges the keeper." R3: "The cold keeps still things for nothing; the keepers pay for everything that must keep running." | R1: "A keeper that cannot keep itself." R3: "The cold keeps whatever lies still for nothing; whatever must keep running, the keepers pay for." | R1: "Still things keep; running things cost." R3: "The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost." | **C's Round 3 wording** (row 64), put to the developer (Q-15) | Claims least: names no supplier (B's R1 rests on a silence) and no payer (A's and B's R3 assert one that row 43 finds unwritten), and needs no tagged reason (A's R1 "record" leans on the archive's motive, contract RF-11) |
| SP-5 | **Anchor count** | three (G2, G3, G4), G5 and G8 in support | three | four (G2, G3, G4, G5) | **Three anchors; G5 and G8 in support** | The frame's selection governs (frame L142–143); G5 shares roots with G3 (relay) and G4 (the launch along Hwy 37) |
| SP-6 | **G8's weight** | counted zero | counted once | counted once | **"Counted once, as downstream of G3"; adds no independent weight** (Q-2) | The frame's own wording (L143); same substance in different words |
| SP-7 | **"Removal"** | R1: a G2 deficit, diffuse; **R3: withdrawn** to the other face of the keeping strength | R3: agreed A's diffuse address | R3: (c), tied to the snow sizing | **Row 1's other face, accumulation; no separate deficit** (Q-3) | A's withdrawal is evidence for the narrower reading |
| SP-8 | **The deposit as a standing cost** | R1: a cost without end; R3: near-absent, not a cost entry | R1: close to zero; R3: A right in kind | R1: notable absence; R3: (c), sized at Step 3; its own absence claim weakened by SP-1 | **A standing cost in kind, size undetermined; neither declared absent nor sized** (row 11; Q-3) | The reading that claims least: what is certain (retention; no drift, no whiteout) is written; what needs a density and a basis is not |
| SP-9 | **The clock-kept night** | a deficit (no day's edges) | not profiled | a standing cost (making a night) | **Both, on different objects**: the absence a deficit (row 4), the clock a standing cost (row 10) | No contradiction once the objects are separated; all three agreed in Round 3 |
| SP-10 | **The outpost last in line for power** | R1: G5 standing cost; **R3: (a) C** | standing cost | grudging tolerance; R3: (c) | **Grudging tolerance** (row 31; Q-11) | Permitted at the margin, paid in waiting; not a cost the city pays to remain itself |
| SP-11 | **B's G5 tolerance, "leaving, and arriving"** | silent: no admitted line writes a cost for leaving | a tolerance | R3: (a) B | **Not written as a tolerance**; its admitted fact (the way in runs through the one neighbor, L258) is written under direction (row 32) | The reading that claims least: no admitted line puts a cost on leaving |
| SP-12 | **The resident outside the function** | grudging tolerance | R1: tolerance and diffuse deficit (D-107); **R3: withdrawn** to tolerance only | grudging tolerance | **Grudging tolerance** (row 19), B's unspeakable check kept as a note | B's withdrawal; permitted and unprovided is a tolerance, not a missing capability |
| SP-13 | **The unbooked national service** | an open conflict | R1: a deficit in the parent (D-106); **R3: withdrawn** to an open conflict | a conflict | **Open conflict CF-4** (Q-5) | B's withdrawal; pending `16` §22 |
| SP-14 | **G7's "under authority" note** | standing cost | standing cost | grudging tolerance, silent until researched | **Held unplaced, provisional** (row 26; Q-9) | Marked (c) by A and B; holding it claims least until Step 3 |
| SP-15 | **G2's standing cost: one item or several** | warmth and rest; burial | "one item, total" | warmth; running parts; a made night | **Several rows, each on its own object** (rows 8–11; Q-4) | Union; row 9 flagged Proposed; the shape's label does not turn on it |
| SP-16 | **No sun, and those are the coldest days (reader B's claim, in short)** | Round 3: September (−62.9 °C), outside the polar night, is colder than May (−62.4 °C) | as stated (R1) | — | **The polar night covers the coldest stretch; only September, outside it, is colder than May** (row 4) | The narrower reading fits READER L15 exactly |
| SP-17 | **The archive's quality "by temperature"** | used, with the ranking clause not used | — | Round 3: "by temperature" sits inside the ranking clause, which the contract does not use | **Only "the highest and coldest site on the continent" is used** (row 1) | The admitted clause only (contract L272) |
| SP-18 | **C's G5 line and its supply address on frame AS-4** | R3: should be grounded on L201 and L205 | R3: rests on a provisional assumption (frame L551) | labeled provisional, but counted | **Row 30 written provisional, grounded on L24 and L201, not counted in the shape; row 56 grounded on L201 and L205** | The spine must not rest on a provisional assumption (frame L551) |
| SP-19 | **Conflicts left open** | conflict 4 open; "under what constraint" open | CF-105 open | "Unresolved: none" | **CF-4 and CF-7 left open** | B (Round 3, (b)): C's count left out the L179/L91 conflict that the contract carries open (contract Q-7) |
| SP-20 | **The withheld input set** | G2 and G4 only | G2, G4 and G5's L22–24 | G2, G4, G5 and G8, no institutional particulars | **G2, G4 and G5's attribute lines L22–24; G8 once adds no entry** (§3) | The widest set that still withholds every institutional particular; the label is the same on A's narrower set |
| SP-21 | **Deficit and address counts** | 7 | 7 (R3: 5 after its withdrawals) | 4 (R3: union would hold 8 to 9) | **Six addressed (five firm, one provisional); row 6 recorded without an address** (row 62) | The placements above, applied: withdrawals removed, the supply counted once across G2 and G3 |
| SP-22 | **Naming the mountain-observatory pick** | by its position at L99 | by name | by name | **By its position at L99** (§1.4; Q-7) | Its name is itself a place; citing by position claims least |
| SP-23 | **Naming the founding stock** | not named | named | named | **Named once, in G4, as origin material, demoted to who the stock is** | Population-origin material goes to DEMOTED, never EXCLUDED (`00_RUNBOOK.md` §C.9c); the contract names them (L247) |
| SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
