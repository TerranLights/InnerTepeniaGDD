# Kunlun, ULM Step 1, the audit of what is inherited: reader A

Reader A, Round 1, 2026-11-29. Run mode WARM. Graph tool not used; the hook that fired on every Read was disregarded under
`DR-145` item 2, with `DR-6` (brief standing line 3). Every result below is **Proposed**; nothing here is declared complete.
Numbering: reader A's range, from 1, in every series.

## 0 · Reading log

- Brief read in full (`T8_brief_Step1.md`, 131 lines). Output file created first.
- List file `.t8_required_01_Step1.txt` read with Read: 9 entries; `wc -l` = 9. Matches the brief's "9 entries" and the
  brief's description of each entry and span. No disagreement between brief and list.
- Entry 1, runbook 2523–2539 (one Read, 17 lines). First: "# Step 1 — Audit what is inherited". Middle (9th, L2531):
  blank (checked with `sed -n`). Last (L2539): blank (checked with `sed -n`). Done.
- Entry 2, QA file 221–242 (one Read, 22 lines). First: "**Gate 9 — Asymmetry.** For every finding". Middle (11th,
  L231): "> **The second pass works, and here". Last (L242): blank (checked with `sed -n`; the item ending "feels like it
  needs writing." is L241). Done.
- Entry 3, Gate 9 card, whole (one Read). `wc -l` = 81; the Read display's L82 was the phantom line; `sed -n '81p'` gives
  the real last line and the file ends with a newline after it. First: "# Gate 9 — Asymmetry". Middle (41st): "> has an
  extremely high hit rate". Last (L81): "> ☐ **Did I modify any file?**". Done.
- Entry 5, the Step −1 contract, whole (three contiguous Reads, L1–315, L316–485, L486–660: the tool's size cap; no line
  skipped). `wc -l` = 660 (L661 in the display was phantom). First: "# Kunlun — ULM Step −1: the input contract". Middle
  (330th): "| L100–L103 | ADMITTED | G2 | Mean −54 °C". Last (L660): "| Effective altitude (L91, L150) |". Done. (Read
  before entry 4 so that the spec is met through its dispositions.)
- Entry 4, the spec, whole (one Read). `wc -l` = 261 (L262 in the display was phantom). First: "# Kunlun". Middle (131st):
  "| Jun | −56.9 | −79". Last (L261): "- **Vosora Lashár Tanslock's connection". Read through the contract's §5 dispositions
  only; nothing below rests on an EXCLUDED line. Done.
- Entry 6, the Step 0 frame, whole (two contiguous Reads, L1–458, L459–770). `wc -l` = 770 (L771 phantom). First: "# Kunlun
  — ULM Step 0: the frame". Middle (385th): blank (checked with `sed -n`). Last (L770): "*The readers' PROOF blocks are not
  copied". Done.
- Entry 7, rulings, five spans, one Read per span: 538–553 (16), 623–689 (67), 780 (1), 807 (1), 1612 (1) = 86 lines.
  First (L538): "## `DR-19` · ✅ **THE ±3 WINDOW". Middle (43rd of the concatenated set = 27th line of span 623–689 =
  L649): "| **Research, equipment, techniques, results**". Last (L1612): "| **Item 3, Kunlun's heritage rows**". Done.
- Entry 8, Founding Register, two spans, one Read each: 36–37 (2), 64 (1) = 3 lines. First (L36): "| City | Subnet | Solar
  UTC". Middle (2nd = L37): "|---|---|". Last (L64): "| Kunlun | Mirny | +5 | ✅". Done.
- Entry 9, the datasheet `Step_1_and_2.md`, whole (one Read). `wc -l` = 46 (L47 phantom). First: "# Kunlun — Datasheet ·
  Step 1, Step 2". Middle (23rd): "| Climate — precipitation regime |". Last (L46): "run.". Done.
- Arithmetic checks run with `python3 -c` on figures typed by hand from my own reading (no command run on any file).
- PROOF fields compared read-only against `sed -n` output of each positional line before handback.

---

## 1 · Canon opened

| Entry | File | Span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2523–2539 (17 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 221–242 (22 lines) | ✅ OPENED, one Read |
| 3 | `Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md` | FULL, 1–81 | ✅ OPENED (navigation only; the QA file wins) |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261 | ✅ OPENED; used only through entry 5's dispositions |
| 5 | `…/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three contiguous Reads |
| 6 | `…/Mirny_Subnet/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, two contiguous Reads |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 538–553, 623–689, 780, 807, 1612 (86 lines) | ✅ OPENED, one Read per span |
| 8 | `Cities/Founding_Register.md` | 36–37, 64 (3 lines) | ✅ OPENED, one Read per span |
| 9 | `…/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 | ✅ OPENED (DRAFT, Tier C, citation-only) |

- **REFUSED:** nothing on the list.
- **Not opened:** every file a listed file points to (the census, the extent file, the robot-physiology file, the highway,
  airport, energy-grid and city-relationship files, the climate comparison and READER files, the Division of Industry
  files, the character files, the city's prior full extrapolation and culture files, the symbol files, `Test_Runs/`, the
  memory folder, the graph output).
- **Navigation difference, card against source.** The card (entry 3, L4) gives its origin as QA "lines 219–240"; the gate
  stands at QA L221–242 (entry 2, opened). The instruction text agrees word for word (card L36–56 against QA L221–241);
  the source wins (REQ-3).
- **The card's execution-log items do not apply here:** its rule 1 ("DO THIS STEP ONLY") and its "Did I modify any file? →
  `graphify update .`" box (card L81) are not followed in this unit; the ULM never uses the graph tool (`DR-145` item 2), and
  this reader edits no repo file.
- **The four-tier epistemic scale** (hard canon · authorial vision · derived datasheet material · test-run material) is
  named by the brief (§3 item 2) as "the runbook's". Its definitions are not inside the admitted runbook span (2523–2539).
  The tiers below use the brief's labels with the plainest reading of each, and the reason for every tier is stated (REQ-4).
- **Lines in listed files that name other locations** (rulings L541–553, L648–650, L664, L780, L807, L1612; Register L64;
  spec L5–7, L15–17, L24, L97, L99, L152–153, L157–163, L203, L207, L227–235, L256–258; several contract and frame lines)
  were read as method or national canon only. Nothing about another location is carried here.
- **The launching community's name:** rulings L780 and L807 name it one way, Register L64 and spec L179 another (another
  location: not used). The Register governs founders (`DR-19`); carried as contract Q-18. This file writes "the one neighbor
  on the highway", as the contract and frame do (contract L18; contract Q-1).

---

## 2 · The inheritance inventory

**What counts as inherited.** Only canon lines: the spec's ADMITTED lines and the admitted parts of its FLAGGED lines (by
the contract's §5), the Register's row (L64), the Kunlun lines of the rulings spans (L780, L807, L1612) and the national
rulings in those spans as applied to this site (L551–552, L631–632, L645–646, L661–663, L684–686), plus the
orchestrator-verified results in brief §4, used at that standing. The contract and the frame are **this pass's own Proposed
outputs**: they govern how the spec is read and what frame the pass sits in, but they are not inherited canon and are not
tiered below as findings. The datasheet (entry 9) is DRAFT, Tier C, citation-only (its L3).

**Tier key:** **HC** hard canon (developer rulings, the ratified spec root as dispositioned, the Register's ✅ row) · **AV**
authorial vision (never an input; none found, contract row 72) · **DS** derived datasheet material (citation-only; nothing
rests on it alone) · **TR** test-run material (closed; none on this list).

| # | Finding the place inherits | Source line(s) | Tier | Why this tier |
|--:|---|---|---|---|
| 1 | The working designation is "Kunlun"; "The name was kept." is a naming fact only | spec L1, L181; Register L64; rulings L684 (`DR-28` D2) | HC | Ratified spec root and the Register; L684 limits the kept name to a naming fact |
| 2 | Position ~80°25'S, 77°07'E; the real station named there is a coordinate only | spec L20; rulings L552 (`DR-19`), L631 (`DR-24`) | HC | Spec ADMITTED (contract L280); the station is never a cause |
| 3 | The dome summit at ~4,093 m, at or beyond the ceiling of sustained human habitation | spec L25 (admitted clause), L89 (physical clauses), L150 | HC | Admitted parts of FLAGGED lines (contract L285, L319) and ADMITTED L150 |
| 4 | An effective altitude "approaching 5,000 m" | spec L91, L150 | HC, carried with a caveat | Admitted, but no admitted line states the adjustment's basis (contract RF-14) |
| 5 | Parent: the Mirny subnet, within the Federation; its nickname is geographic only | spec L22; Register L64 | HC | ADMITTED (contract L282); `DR-13` via contract L46 |
| 6 | "Access type: ON", a label whose meaning no admitted line gives | spec L23 | HC (label only) | ADMITTED as a label (contract L283); meaning requested (contract REQ-11) |
| 7 | On Hwy 37, between two direct neighbors, one of them reached through the Mountain Pass Airport waypoint; ~1,200 km+ from its own subnet's nearest coastal city, which the highway does not reach | spec L24 (admitted relation part) | HC | Admitted as relation (contract L284); names of other points not used |
| 8 | Census I: 0 humans / 148,497 robots / 148,497 combined; Band 4; the decomposition deferred by ruling | spec L26, L33 (admitted part); frame L94–95, L166–172 | HC | `DR-4`; the band is the frame's Proposed declaration on canon figures |
| 9 | No Census II row exists for the city | spec L34 | HC | ADMITTED, a verified absence (contract L292) |
| 10 | Three tiers: the Sinian Federation alone in Primary (founding wave); 14 Significant rows, Mongolia and Künnarantaiga among them as the founding wave; 9 Notable rows; 24 rows in all | spec L38–40, L46, L82 (admitted clause), L93 (2026-11-02 parenthetical); rulings L1612; brief §4 item 4 | HC | Developer re-ruling (`DR-85` Option A; `DR-94` item 3); the tiers and total are the information (`DR-12`) |
| 11 | Per-nation figures; a row's own figure may be stated flatly; no finding rests on a within-tier gap | spec L54–77 | HC, ADMITTED-DEMOTED | Randomized within tiers (`DR-12`; contract L310; brief §4 item 8) |
| 12 | The heritage rows carry today's names, shares and counts unchanged | rulings L1612; spec L46 | HC | Developer ruling, `DR-94` item 3 |
| 13 | The rows were selected by real-world space, astronomy and communications heritage, which "still decides who else is represented" | spec L25, L42, L82 | HC as a selection rule only | A rule for choosing rows, never a trait of residents (contract RF-10; `DR-11`, `DR-25`, `DR-7`) |
| 14 | The city was set up in part through a joint agreement by the Sinian Federation, which therefore leads | spec L25, L82 (admitted clauses); brief §4 item 4 | HC | `DR-85` item 5, a developer ruling; never because of the station |
| 15 | Shares are percentages of the city's own robots, rounded | spec L79 (admitted clause) | HC | FLAGGED line's admitted part (contract L312) |
| 16 | Founders: the launching community's founding stock (Künnarantaiga and Mongolia) plus the Sinian Federation; robot-only, so "founding nation" is the robots' learned origin | Register L64 (✅); spec L179 (admitted part); rulings L780, L807; brief §4 item 1 | HC | Founders come only from the Register (`DR-19`); `DR-34`, `DR-11` |
| 17 | The founding's basis: relation (launched from the one neighbor on the highway, via Hwy 37) and geography (the coast the city faces is the Sinian Federation's nearest; "gap 1" undefined) | Register L64 | HC | The Register's Basis column; "gap 1" requested (contract REQ-9) |
| 18 | Solar UTC +5 | Register L64 | HC | The Register's row |
| 19 | Settled after the treaty, on the inherited station infrastructure | spec L169 (admitted part); rulings L631 | HC | `DR-24`: infrastructure that is maintained, or at least not degraded, can outlast its founders |
| 20 | What the station could hand on: records, logs, journals, manifests, maps; research, equipment, techniques, results. What it could not: a tradition, or its operator as a reason for founders, identity, culture or ties | rulings L631–632, L645–646, L661–663, L686 | HC | `DR-24` to `DR-26`, `DR-28` D4: national rulings applied to this site |
| 21 | The city holds one of the nation's two deep seed archives, kept as a record: scientific cataloging. "The seeds are one more catalog." | spec L3, L5 (admitted clause), L9, L13; brief §4 item 5 | HC, its reason tagged possibly self-originated | Developer ruling (CGRM path 6); contract RF-11 tags the reason, not the archive |
| 22 | Function: astronomy first; second, a communications relay to orbital structures, using the thin, stable air | spec L173 (admitted part) | HC | FLAGGED line's admitted part (contract L377) |
| 23 | The city's communications infrastructure can reach orbital structures (the "only" held for the terminal check) | spec L258 (capability clause) | HC, flat capability | Contract L443; RF-9 |
| 24 | Economy: astronomy, ice-core science, and self-sufficiency as far as the site allows; the observatory program the main scientific output; "Full detail TBD." | spec L201 | HC | ADMITTED (contract L399); the TBD is the pass's own work |
| 25 | The city's scientists and engineers, jointly with the one neighbor on the highway, established and staffed a chamber outpost at Mountain Pass Airport; chambers were built there and shipped to cities across the region; robots were never made there | spec L203 (admitted part) | HC | Developer-confirmed 2026-07-07; a shared thing (brief §4 item 9) |
| 26 | The outpost was too remote for its own dedicated power and ran on residual overflow from the national tower's continent-wide grid | spec L205, first sentence | HC, pre-war clause only, pending contract Q-6 | Contract L403 admits it; the destruction clause is excluded (later era) |
| 27 | The observatory, using the dome's stable air for deep-space observation; what it has recorded is reserved | spec L159 (admitted clause), L213 (admitted clause) | HC | FLAGGED lines' admitted parts (contract L367, L409); findings reserved (contract RF-15) |
| 28 | The ice-core drill site; some of the oldest ice on Earth | spec L214 | HC | ADMITTED; inherited research and equipment (`DR-26`) |
| 29 | Human presence is forbidden as a protective safety measure, not from anti-human sentiment: the altitude and cold together would kill a human, "where a robot is unaffected"; 0 humans "by settled protective policy" | spec L91 (admitted clauses), L191; brief §4 item 2 | HC | ADMITTED facts (contract L321, L391); "unaffected" read as not endangered by the altitude, with real cold costs (frame Q-5) |
| 30 | Human space workers cannot rest at the city | brief §4 item 2 (`DR-66`, rulings :1316) | HC at orchestrator-verified standing | Not on this list; used as the brief states it |
| 31 | In the national redistributions the city takes robots only; its human share goes elsewhere; arithmetic, not a migration | brief §4 item 3 | HC at orchestrator-verified standing | `DR-67`, `DR-68`, `DR-90`, not on this list |
| 32 | Climate: plateau polar desert; mean ~−54 °C; coldest months about −64 °C, warmest about −35 °C; records −31.2 / −77.0 °C (station-attributed, ~7 km away); winds 3–5 m/s, a wind minimum; ~15–20 mm water equivalent a year | spec L99 (admitted clause), L100–104 | HC (measured where measured) | ADMITTED or admitted parts (contract L329–331) |
| 33 | Snow is a deposit, not weather; ~20 mm/yr falls; ~18 mm/yr lands (~90% retention), ~2 mm/yr lost | spec L108–111 | HC; L110–111 design-grade | Contract L335–336, RF-13: the coefficient's basis is unstated |
| 34 | Cold and altitude are the hazard; air movement is close to irrelevant; no whiteout under a clear sky | spec L114 (admitted part) | HC | Contract L339; the katabatic wording conflicts internally (contract RF-22) |
| 35 | Polar night ~Apr 18 → Aug 26 (~131 days); midnight sun ~Oct 17 → Feb 26 (~133 days) | spec L117–120 | HC (computed) | ADMITTED (contract L342) |
| 36 | Monthly records and means (measured); daylight (computed); Avg High / Avg Low and the precipitation columns design-grade | spec L126–137, L139, L142, L145 | HC; part design-grade by the spec's own L145 | Contract L348; two notes conflict (contract RF-23) |
| 37 | Exceptional atmospheric stability; still, cold, dry air, essentially devoid of moisture | spec L151, L153 (admitted clauses) | HC | Contract L359, L361 |
| 38 | Arrivals: specialists drawn by the site's function, a pull | spec L179 (admitted part) | HC, a revisit item | Contract L381; never a professional lineage (contract RF-10) |
| 39 | The top-tier origin nation's lore is deliberately underdeveloped | spec L257 (admitted part) | HC, a stated limit | Contract L442; it may never characterize the city (contract RF-24) |
| 40 | A named character has a personal connection to the city, nature undetermined | spec L261 | HC, reserved | Contract L446; RF-4, Q-15 |
| 41 | "Additional locations: TBD" | spec L216 | HC, a recorded null | Contract L412 |
| 42 | The city's engineers turned a paper design into a buildable schematic | spec L207 | **DEMOTED: not inherited as a finding** | Provenance unchecked (contract L405; contract Q-4) |
| 43 | The ±3 solar-UTC window gates the Notable tier only; founding nations stand on geography and access, never on the station | rulings L551–552 (`DR-19`); Register L64 (+5) | HC, national | Applied here, the window runs +2 to +8; its fit to the Notable rows is open (contract Q-9) |
| 44 | Division of Industry rows: difficulty 2.70; baseline 30.2%, mandated 26.2%, free 43.6%; distinctive 69.8%; "Robots do not eat." | DS L32–35 | DS | The source files are not on this list; DS L8's citation gate binds; two internal conflicts (§4 rows 9–10) |
| 45 | A real-world skiway at the site | DS L29 | DS | Source not on this list; admissible only as inherited infrastructure (frame RF-25) |
| — | Authorial vision | — | AV: none | No developer-vision note in this spec (contract row 72); not an input at any step (`DR-10`) |
| — | Test-run material | — | TR: none | `Test_Runs/` is not on the list and is closed |

---

## 3 · The asymmetry check (Gate 9), on inherited material, before any new finding exists

The gate's question (QA L221–224): for every finding describing a threshold, gate, conversion, verdict, admission or status
change, *the mechanism runs both ways — did the file write both?* What happens to whoever it decides against, is that
outcome as durable, and is there any route back. **"A 'no route back' nobody has perceived as a problem is a textbook
shadow"** (QA L224). Per the gate's worked pattern, every membership, promotion or admission mechanism is run (QA L237–239).

| # | Inherited finding (inventory #) | Mechanism | Favorable direction written? | Against direction written? | Decides against | As durable? | Route back? | Disposition |
|--:|---|---|---|---|---|---|---|---|
| 1 | Human presence forbidden (#29, #30) | An admission gate: robots may be present, humans may not | Yes: robots are "unaffected" and make up the whole population (spec L91, L26) | **Yes, in part:** humans are forbidden and the reason is written (L91, L191); brief §4 item 2 adds that human space workers cannot rest there. **Not written:** whether the gate bars *presence* of any length (a visit, a sealed transit) or only residence, who decides, and what exclusion costs | Every human, including any human bound to a resident by relation (frame RF-11, RF-12) and human workers on the orbital side of the relay the city keeps (#22, #30) | **Yes, and more:** "settled protective policy" (L91); "outright forbidden" | **None for a human, by physics:** the altitude and cold would kill her (L91). A route back is not missing by neglect; the gate exists because there is no survivable side | **One-sided, completed here as a reserved finding** (RF-1) on the route; the presence-or-residence question and the cost **left open** (Q-1; frame RF-11; enforcement waits for the DCI, contract RF-7) |
| 2 | Specialists drawn by the function (#38, #13) | An admission by pull: arrivals "with the relevant professional lineage" came once the function took hold (L179); the heritage criterion "still decides who else is represented" (L25) | Yes: the drawn side (specialists arrive) | **No.** No admitted line says what happens to a robot the pull does not fit, whether any arrival was turned away, or what share of 148,497 the specialist function employs | Unwritten: if the pull is only a pull, nobody; if it is read as a gate, every non-specialist | — | — | **One-sided, completed here as a reserved finding** (RF-2): no admitted line writes a refusal, so the mechanism is a pull, not a gate, and its unwritten side is the city's non-specialist residents, who have no written place. Q-2 |
| 3 | The joint agreement by the Sinian Federation (#14) | A status: the agreement is why one origin nation alone holds the top tier and "clearly leads" | Yes: its effect on the tiering (L25, L82) | **No.** Its other parties ("joint" with whom), what it bound, and whether it could lapse are unwritten | Unwritten | Unwritten | Unwritten | **One-sided, left open** (RF-3; Q-3): an agreement has obligations both ways; its terms are law and history (DCI; `DR-16`), so nothing rests on them in-run |
| 4 | The founders' dependency (#16) | A canon status gate: rulings L780 says the city's founders "Depend[] on" the launching community's final ruling | Yes: the Register marks the row ✅ (L64) | **Yes:** L807 writes the follow-on, "Its stock follows" the launching community; so whatever that community's ruling is, the city's founders follow it | No in-world party; a canon dependency | — | Yes: L807 is the route both ways | **Holds.** The naming difference between L780/L807 and L64 stays open (contract Q-18) |
| 5 | Settlement on the station infrastructure (#19, #20) | A conversion: the station's material passes to the newcomers | Yes: records, research, equipment, techniques, results (L645, L661) | **Yes:** a tradition cannot pass, and the operator is never a reason (L632, L646, L662); occupancy is never a prior population (L686) | The station's operator, as a cause; no person | Yes | Not applicable | **Holds** at the national level, both sides written. One condition: infrastructure outlasts its founders "provided it's maintained, or at least not-degraded" (L626–627); no admitted line says what state this site's station was in at settlement. That is history and waits (`DR-16`); nothing rests on it |
| 6 | The founding launch (#16, #17) | A status change: a founding wave launched from the one neighbor on the highway, via Hwy 37 | Yes: the launch and its basis (L64) | **At the city level, yes:** the bond runs back. The city's and the neighbor's scientists and engineers jointly established and staffed the outpost (L203). **At the level of a founder, no:** whether a founding robot could return is unwritten | Unwritten | — | At the city level, the highway and the outpost | **Holds** for the relation; the individual's side waits on the arrival mode (contract REQ-10) and the histories (`DR-16`) |
| 7 | The deep seed archive kept as a record (#21) | A conversion and admission: seeds go into a catalog kept as a record | Yes: deposit and keeping (L5, L9, L13) | **No.** Withdrawal is unwritten: who may draw seeds out, when, and whether a record-motive archive ever releases anything | Any requester refused | Unwritten | Unwritten | **One-sided, left open as a request** (REQ-1): the spec points the archive's national arrangement to a Division of Industry resolution (L6), not on this list. RF-4 holds the shape |
| 8 | The chamber outpost (#25) | A conversion and allocation: chambers built at the outpost, shipped "to cities across the region"; robots never made there | Yes: production and shipment | **No.** Which cities received chambers, by what rule, and who did not are unwritten | Any city passed over | Unwritten | Unwritten | **One-sided, left open as a request** (REQ-2): the allocation rule belongs to the airport and chamber records, not on this list |
| 9 | The outpost's power (#26) | A threshold: the outpost drew only "residual overflow" from the national grid | Yes: it ran on the overflow | **No.** What happened when there was no overflow is unwritten | The outpost's production, in any period without surplus | Unwritten | When surplus returned | **One-sided, completed here as a reserved finding** (RF-5): power drawn from residual overflow puts the outpost last in line, so its work stopped whenever the grid had no surplus. Provisional on contract Q-6 (the clause's admission) |
| 10 | The census redistributions (#31) | A conversion in the national arithmetic: the city takes robots only; its human share goes to other cities | Yes | Yes: the human share is redirected (brief §4 item 3) | No one in-world: "arithmetic, not a migration" | — | — | **Holds.** Not an in-world mechanism, and nothing may be built on it as an event |
| 11 | The tier rule at 4.5% (#10, #15) | A threshold in the composition table: no row at 4.5% or more is Notable (L79) | Yes | The rule's text and the drawn labels disagree: six Significant rows sit below 4.5% (L63–68) | No one in-world | — | — | **Holds by ruling:** drawn tiers stand as relabeled (brief §4 item 8; rulings L1612 places the split rows in the middle tier); L79's wording stays contract Q-8 |
| 12 | The ±3 window (#43) | A threshold: the window gates the Notable tier (L551) | Yes, nationally | Unwritten for this city: no admitted line exempts its heritage-chosen Notable rows | No one in-world; a canon fit | — | — | **One-sided, left open** as contract Q-9; no new question |

**Count:** 12 rows; **7 one-sided** (rows 1, 2, 3, 7, 8, 9, 12): **3 completed here as reserved findings** (rows 1, 2, 9;
row 1 is also partly left open), **4 left open** (rows 3, 7, 8, 12); 5 hold (rows 4, 5, 6, 10, 11).

**Not run, and why:** the Band 4 deferral, the absence of Census II, and the excluded post-war `Status:` are statuses of the
record, not mechanisms that decide anything about anyone; G1 is deferred (`DR-8`). Gate 9 runs a second time at Step 7, on
what this pass writes (QA L225–228); this is the first run only.

---

## 4 · Where the datasheet (entry 9) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| 1 | DS L5: feeds `01_Inherited.md` and `02_Spine.md` "when Kunlun's own pass actually runs"; DS L42–46: none of the Gate 9 audit, classification, shape or profile "exists until Kunlun's own Steps 1–2 actually run" | Contract L5–6 and frame L3: Step −1 and Step 0 ran 2026-11-29; this unit is Step 1 | Live; the datasheet is dated (true when written) |
| 2 | DS L3–4: the shared pointer text sits mid-sentence ("Merged per … and Phase 1 📎 *Files cited…* … all draw on the identical …") | The pointer convention puts it at a file's very end (frame DD-2, L562) | A formatting defect; no fact changed |
| 3 | DS L6: "Excluded sections — see `Step_-1.md`" | Contract rows 75–85 (L480–490): that datasheet's section addresses are offset by +11 against the live spec; contract §5 (L266–448) gives the dispositions | Live: contract §5 |
| 4 | DS L16: Access type ON, "not yet tested for meaning in contract" | Contract L283: tested; admitted as a label only, its meaning not given (contract REQ-11) | Live; dated |
| 5 | DS L17: "the most extreme version" carried as the climate type | Contract L329: L99 FLAGGED; only "plateau polar desert" is admitted; "the most extreme version" is not used | Live |
| 6 | DS L21: winds "Among the calmest recorded" | Spec L103 scopes the same phrase to the continent, not to all records | Live wording; the datasheet's paraphrase widens the claim; neither form is a comparison the pass uses (the flat figure, 3–5 m/s, is what the pass carries) |
| 7 | DS L23: "Lands ≈ 18 mm/yr (≈ 90% retention)", no caveat | Contract L336, RF-13: L110–111 design-grade until Step 3 sets the coefficient's basis; on the table's own 19.0 mm it would give 17.1 mm | Live standing (design-grade) |
| 8 | DS L24: quotes L114 with an ellipsis that drops "(**persistent katabatic drainage**)" | Spec L114 carries the parenthetical; contract L339, RF-22 and Q-11 record the internal conflict | Live; the ellipsis hides the conflict |
| 9 | DS L26: the monthly table cited at "L125–137", "transcribe verbatim when needed" | Spec L124 is the header, L125 the separator, L126–137 the rows; contract L348 FLAGS all twelve rows (derived columns design-grade by L145; the notes at L132 and L136 conflict) | Live; transcription carries the flags |
| 10 | DS L28: annual mean "−53.9" from the READER folder | The twelve monthly means DS L28 itself lists sum to −647.5 and average −53.96, which rounds to −54.0 (by hand, checked); spec L100 gives −54 °C (contract L330) | Live (spec L100); the datasheet states no averaging basis for −53.9. The READER file is not on this list |
| 11 | DS L30: of L150–153, "a third heading, a superlative, is not carried" | L150–153 carry four headings; two of them (L152, L153) are comparisons. L153's admitted clause, "the air is essentially devoid of moisture" (contract L361), is not carried by the datasheet either | Live: contract L358–361 |
| 12 | DS L31: the effective altitude "approaching 5,000 m … due to polar atmospheric compression", no caveat | Contract L321, RF-14: no admitted line gives the adjustment's basis | Live standing (carried with a caveat) |
| 13 | DS L32: free tier 64,805, distinctive 103,688; its quoted mechanism note says "The free tier is 71.4% of distinctive" | DS L32's own figures give 64,805 ÷ 103,688 = 62.5% (and 43.6 ÷ 69.8 = 62.5%) (by hand) | Internal conflict; the source file is not on this list (REQ-5) |
| 14 | DS L34: required workforce 38,674 against residents 148,497 at "28.6%" | 38,674 ÷ 148,497 = 26.0%; 28.6% × 135,226 = 38,674.6 (by hand). The required workforce was computed on the intermediate total 135,226 (frame L168: 123,449 + 11,777), not the live 148,497 | Live Census I (148,497); the row is stale (REQ-5) |
| 15 | DS L36: the energy-grid file has "zero hits for Kunlun" | Spec L205 cites that file's item #11 for the outpost's power | Not a contradiction by itself (the item may name the outpost, not the city); unverified here (REQ-6) |
| 16 | DS L37: extent "148,497 ÷ 10,000 = 13.5 km²; 148,497 ÷ 7,000 = 19.3 km²", and a 2026-09-05 snapshot of 123,449 / 12 / 18 km² | Frame L96–98, DD-6, DD-7: live extent L627 gives 15 and 21 km²; 148,497 ÷ 10,000 = 14.85 and ÷ 7,000 = 21.21; the datasheet's figures come from 135,226 | Live (frame) |
| 17 | DS L38: founding "established by [the real station's operator] in 2009", citing "L167–169 (… as builder: L78)" | Spec L169 does not name the operator (it says "operational since 2009"); the operator appears at L20 and L89; spec L78 is blank. The operator is a coordinate only (rulings L552); L169's order-of-stations sentence is not used (contract L373) | Live; the builder citation's address is wrong, and the operator is never a cause |

*Rows that match the live sources:* DS L18–20 and L22 (spec L100–102, L104); DS L25 (spec L117–118); DS L39 (Register
L64; spec L179–181); DS L40 (spec L38–40, three tiers, 24 names). DS L40's "cross-verified … exact match" with the census is
not checkable on this list (the frame's G0-4 confirmed the Census I figure, not the tier list). DS L10's "6 of 6"
MUST-OPEN coverage and DS L14–15 (the universe repo's directory) are not checkable here.

---

## 5 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-1 — The prohibition has no route back, by design, and every contact with a human happens outside the city.**
  *Found:* Gate 9 row 1. The gate bars every human, for good, and there is no survivable side for a human to return to
  (spec L91). So the absence of a route back is the mechanism, not a shadow of neglect. What follows from the admitted lines
  alone: any relation between the city's robots and a human (a partner, a colleague from the one neighbor on the highway, a
  human space worker on the far end of the relay) takes place outside the city's bounds or not at all; human space workers
  "cannot rest there" (brief §4 item 2). *Would decide:* where the city's human-facing life is lived, and what the
  prohibition costs. *Not adopted:* where that contact happens is not written (the outpost's altitude and conditions are not
  on this list), and what it costs stays frame RF-11's open question. *Readers:* A.
- **RF-2 — The pull has an unwritten "not drawn" side.** *Found:* Gate 9 row 2. The heritage rule chose the census rows
  (L25, L42, L82); in-world, the only admitted mechanism is a pull on specialists (L179). No line writes a refusal, so
  nothing excludes a robot who is not a specialist; equally, no line gives such a robot a place, or says what share of
  148,497 the observatory, the relay and the ice-core work employ. *Would decide:* who the city's non-specialist majority or
  minority is and what they do. *Not adopted:* no finding may read the selection rule as a trait (contract RF-10), and no
  share is stated (the datasheet's tier figures are Tier C; §4 rows 13–14). Q-2.
- **RF-3 — The joint agreement's terms are unwritten.** *Found:* Gate 9 row 3. The agreement is written only as the reason
  one origin nation leads (L25, L82; brief §4 item 4). *Would decide:* what the city owes, to whom, and whether it could
  lapse. *Not adopted:* terms are law (the DCI) and history (`DR-16`). Q-3.
- **RF-4 — The seed archive is written from the deposit side only.** *Found:* Gate 9 row 7. "Kept as a record" (L9) says
  why seeds go in; nothing says whether any ever come out. *Would decide:* whether the archive is ever opened, and for whom,
  which is the side a refusal would fall on. *Not adopted;* REQ-1.
- **RF-5 — The outpost was last in line for power.** *Found:* Gate 9 row 9. "Residual overflow" (L205) is, by its own
  meaning, what is left after every other draw, so the outpost's chamber work stopped whenever the grid had no surplus and
  resumed when surplus returned. *Would decide:* the outpost's rhythm and how dependable the chamber supply to the region
  was. *Not adopted:* how often the grid ran short is unwritten, and the clause's admission still waits on contract Q-6.

### Requests (REQ)

Each gives what is missing, the phase it holds back, what this reader did instead, and the sensitivity.

- **REQ-1 — The national seed-archive arrangement** (spec L6 points at a Division of Industry resolution). *Missing:* the
  withdrawal rule. *Holds back:* Gate 9 row 7, and any finding on what the archive is for. *Did instead:* reserved (RF-4).
  *Sensitivity:* moderate; a record that never releases and an archive that does are different institutions.
- **REQ-2 — The chamber allocation rule** (the airport file, cited at spec L203). *Missing:* which cities received the
  outpost's chambers and by what rule. *Holds back:* Gate 9 row 8; relations (Phase 5). *Did instead:* left open.
  *Sensitivity:* moderate.
- **REQ-3 — To the orchestrator: re-extract the Gate 9 card.** Its origin note (card L4) gives QA "lines 219–240"; the
  gate stands at QA L221–242. *Holds back:* nothing; the source was read. *Sensitivity:* low; a later reader using the card
  to find the source lands two lines early.
- **REQ-4 — To the orchestrator: the four-tier epistemic scale.** The brief calls it "the runbook's"; its definitions are
  not inside the admitted runbook span. *Did instead:* used the brief's labels with the reason for each tier stated
  (§2). *Holds back:* nothing; a merge may find the readers tiering on different readings. *Sensitivity:* low to moderate.
- **REQ-5 — The Division of Industry figures behind DS L32–35** (`16_Per_City_Three_Tier_Run.md` §22;
  `09_Per_City_Baseline_Run.md` L89). *Missing:* a primary read to settle the "71.4% of distinctive" note against the sheet's
  own 62.5%, and the required workforce computed on 135,226. *Holds back:* any later step that cites these rows (they are
  Tier C and nothing here rests on them). *Sensitivity:* moderate for the capability profile.
- **REQ-6 — The energy-grid file's item #11** (cited at spec L205). *Missing:* whether it concerns the outpost, which would
  reconcile DS L36's "zero hits for Kunlun". *Holds back:* Gate 9 row 9 and RF-5. *Sensitivity:* low.
- **Carried from the contract and the frame, unchanged:** contract REQ-3 to REQ-16, REQ-18; frame REQ-1 to REQ-12 (the
  frame's REQ-7, end rulings span 386–417 at L413, did not arise on this list, which carries no part of that span).

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**

- **Q-1 — Does the prohibition bar any human presence, or human residence?** Spec L91 says "human presence is now outright
  forbidden"; L191 says the city "has no human population". **Recommended answer (PROVISIONAL):** presence. L91's own word is
  "presence", and the reason (a human would die there) holds for a visit as much as a residence. Any exception (a sealed or
  supervised entry) would be law, and law waits for the DCI (contract RF-7).
- **Q-2 — Is the specialists' arrival a pull only, or also a gate?** **Recommended answer (PROVISIONAL):** a pull only. No
  admitted line writes a refusal (L179), and the heritage criterion chose census rows, not residents (contract RF-10). The
  pass then owes the non-specialist residents a place of their own (RF-2), written from the city's own figures, never from
  origin.
- **Q-3 — The joint agreement by the Sinian Federation: who were its parties and what did it bind?** **Recommended answer
  (PROVISIONAL):** leave its terms to the DCI and the histories after the ULM (`DR-16`). In-run, write only that the city was
  set up in part through it, as the reason for the top tier (`DR-85`); rest no finding on its terms.
- *Carried, not repeated:* contract Q-1 to Q-23 and frame Q-1 to Q-12 stand as written; contract Q-6 bears on RF-5,
  contract Q-9 on Gate 9 row 12, and contract Q-18 on Gate 9 row 4.

---

## PROOF blocks

*Note:* the blocks for entries 7 and 8 come first, because each must be followed by an EXEMPT line (standing line 5): the
LLAST line of each carries names this brief forbids. The other blocks follow in list order, so that nothing follows the
final QUOTE line. Each L1, LMID and LLAST below is copied verbatim from the source, including a proper name's spelling.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 538-553,623-689,780,807,1612
LINES: 86
L1: ## `DR-19` · ✅ **THE ±3 WINDOW GATES NOTABLE ONLY; A FOUNDING NATION STANDS ON GEOGRAPHY, NEVER ON THE STATION**
LMID: | **Research, equipment, techniques, results** (`DR-26`) | Also inheritable — see `DR-26` |
LLAST: | **Item 3, Kunlun's heritage rows** | Renamed, shares and counts unchanged: USA is CSA; Russia is Russia (core state); Canada is Quebec; UK is the United Kingdom; South Korea is Korea; Argentina is Argentina (without Patagonia); Italy is split equally between Meridia (the space agency is in Rome) and Magna Lombardia (industry in Turin and Milan), 4,202 robots each; **Germany is split 70% Germany (3,725) and 30% Austro-Bavaria (1,596)**, both in the middle tier. Intermarium/Intermaria unchanged. Kunlun now has 24 rows. **Research behind Austro-Bavaria (the developer asked whether it is realistically consistent):** it is. The atlas gives Germany "without Bavaria" and Austro-Bavaria "Austria plus Bavaria". Kunlun's rows are chosen by space, astronomy and communications heritage. Bavaria holds the German Space Operations Center and the Columbus Control Centre at Oberpfaffenhofen (the operations center of Europe's ISS module, in service since the module's attachment in February 2008; the DLR site there has about 2,000 staff), the headquarters of the European Southern Observatory at Garching (an astronomy credential), and Airbus's Ottobrunn/Taufkirchen satellite works. Bavaria has about 38,000 of roughly 130,000 German aerospace jobs, near 30% (the developer's own arithmetic from two sources, aerospace-wide and not space-only; no clean space-only state split exists). Germany without Bavaria keeps the DLR headquarters and the European Astronaut Centre in Cologne, the German Space Agency in Bonn, the module builders in Bremen, and Baden-Württemberg's engine test site. Austria adds the Space Research Institute in Graz (the only Austrian builder of flight instruments at scale; MMS, Rosetta and Solar Orbiter roles), Austromir 1991 and membership of the European Space Agency since 1987. **The 70/30 split is a judgment rounded from that jobs figure.** Sources: DLR site pages (Oberpfaffenhofen, Cologne), ESA/DLR on the Columbus Control Centre, ESO's Garching address, FFG and IWF Graz pages, the BDLI and Börsen-Zeitung figures. |
QUOTE: | **Writing it** | *"inherited the station's research results, equipment and techniques"*, never *"the research heritage is continuous from the founding station"* |
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Founding_Register.md
LRANGE: 36-37,64
LINES: 3
L1: | City | Subnet | Solar UTC | Status | Founders | Basis | Source | Not founders |
LMID: |---|---|---|---|---|---|---|---|
LLAST: | Kunlun | Mirny | +5 | ✅ | **Ariun Nuur's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`) | Relation (launched from Ariun Nuur via Highway 37) and geography (the Prydz Bay coast it faces is the Sinian Federation's nearest; gap 1) | `DR-34`, `DR-35` | — |
QUOTE: a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`)
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2523-2539
LINES: 17
L1: # Step 1 — Audit what is inherited
LMID: 
LLAST: 
QUOTE: **Run the asymmetry check on existing findings before writing new ones.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 221-242
LINES: 22
L1: **Gate 9 — Asymmetry.** For every finding describing a **threshold, gate, conversion, verdict, admission or
LMID: > **The second pass works, and here is the shape it produced on a real test case, because the shape is
LLAST: 
QUOTE: **A "no route back" nobody has perceived as a problem is a textbook shadow.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md
LRANGE: FULL
LINES: 81
L1: # Gate 9 — Asymmetry
LMID: > has an extremely high hit rate against inherited material and has barely been tested against material written
LLAST: > ☐ **Did I modify any file?** → **`graphify update .`** *(`CLAUDE.md`.)*
QUOTE: ***If this file and the source ever disagree, THE SOURCE WINS.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Kunlun is 0 humans / 148,497 robots today by settled protective policy, not by ambiguous attrition.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: The admissible form is that arrivals were drawn by the site's function (a pull, L179), never that they carry a national professional lineage.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: "Harmless" holds only in the sense that the combination is not lethal to a robot the way it is to a human; it does not hold against the file's cold costs.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: | `16` §22 — mechanism note, quoted (own-value portion only) | *"With zero humans, the entire human-keyed term… is multiplied by zero. Difficulty only scales costs there is nobody to spend on. The free tier is 71.4% of distinctive because robots do not eat."* | `16_Per_City_Three_Tier_Run.md` §22 |