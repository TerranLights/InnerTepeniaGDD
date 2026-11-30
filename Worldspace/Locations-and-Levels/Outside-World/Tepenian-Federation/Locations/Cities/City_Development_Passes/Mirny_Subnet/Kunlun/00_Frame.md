# Kunlun — ULM Step 0: the frame

> **Unit:** Kunlun ULM Step 0 (the frame), 2026-11-29. T8 merge, written by the merge rule (`M-246`,
> `PRE-TRIP_INSPECTION_RECIPE_TRIAL.md` L670–692).
> **Run mode:** WARM (no graph tool, `DR-145` item 2).
> **Readers:** A, B and C, working independently to the frozen brief
> `Universal_Location_Methodology/Kunlun_Run_Briefs/step_0/T8_brief_Step0.md`, on the 14-entry list `.t8_required_00_Step0.txt`.
> **Round 2:** UNANIMOUS — CLEARED TO WRITE (`Tools/triple_read_verify.py`, first run, no repair).
> **Round 3:** six cross-verdicts, all CONSISTENT.
> **Status: PROPOSED; not declared complete.** Every result below is Proposed. Every recommended answer is PROVISIONAL until
> the developer rules.
>
> **Numbering.** Each series runs in one sequence, in order of first appearance: Gate 0 rows `G0-n`, provisional assumptions
> `AS-n`, reserved findings `RF-n`, datasheet differences `DD-n`, requests `REQ-n`, questions `Q-n`, splits `SP-n`. The
> source column or note gives each item's reader numbers: A's 1–100, B's 101–200, C's 201–300. An item of the Step −1
> contract's own is written "contract RF-2", "contract Q-2" and so on. The spec reaches this step only through the
> contract's line dispositions; "contract L…" cites the contract's own line.

---

## 1 · Canon opened

| Entry | File | Span | Status | Readers |
|--:|---|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2455–2522 (68 lines) | ✅ OPENED, one Read | A, B, C |
| 2 | `Universal_Location_Methodology/06_Worked_Example_Provenance.md` | FULL, 1–441 | ✅ OPENED; the subject check was run first, before entry 3 | A, B, C |
| 3 | `Universal_Location_Methodology/01_Frame_Typology_and_Inheritance.md` | FULL, 1–590 | ✅ OPENED | A, B, C |
| 4 | `Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md` | FULL, 1–180 | ✅ OPENED | A, B, C |
| 5 | `Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` | FULL, 1–507 | ✅ OPENED | A, B, C |
| 6 | `TepenianUniverseTimeline/Reference/Repo_Scope.md` | FULL, 1–32 | ✅ OPENED | A, B, C |
| 7 | `TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/README.md` | FULL, 1–70 | ✅ OPENED | A, B, C |
| 8 | `TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/Timeline.md` | FULL, 1–825 | ✅ OPENED | A, B, C |
| 9 | `Cities/Official_Population_Census.md` | 1–41, 444–452, 529, 562 (52 lines) | ✅ OPENED, one Read per span | A, B, C |
| 10 | `Universal_Location_Methodology/Extent_and_Density_Per_City.md` | 522–540, 601–604, 627 (24 lines) | ✅ OPENED, one Read per span | A, B, C |
| 11 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 96–109 (14 lines) | ✅ OPENED | A, B, C |
| 12 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 203–252, 386–417, 437–481, 486–533, 538–553 (191 lines) | ✅ OPENED, one Read per span | A, B, C |
| 13 | `…/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, in three contiguous Reads (the tool's size cap); no line skipped | A, B, C |
| 14 | `…/Mirny_Subnet/Kunlun/Datasheets/Step_0.md` | FULL, 1–29 | ✅ OPENED | A, B, C |

**Opened by the merge writer, to settle splits at their source (each inside its entry's admitted span):** entry 3, L554–587
(the §6 block format); entry 4, L130–145 (the §5 run-mode lines); entry 5, L84–91 and L375–380; entry 7, L45–58; entry 9,
L14–23 and L529; entry 13, L40–59, L108–145, L240–252 and L374–379; entry 14, whole (1–29). Nothing else was opened.

- **REFUSED:** nothing on the list.
- **The `06` subject check (run first, by all three readers):** the manifest has **no section and no row for this subject**,
  so nothing is quarantined for it. Recorded with `06`'s own caution (L346–350): the manifest is a durable record, not the
  front-line check, so the result is "no manifest entry", not "no exposure". (A, B, C)
- **Not opened** (each is named by a listed file and is not on the list): the spec itself (its lines reach this step only
  through the contract's dispositions, contract §5); the Founding Register; the companion cold-physiology file named at
  physiology L11–16; the census outside its four spans, including the Section B header over L529; the extent file's
  density-band line cited by the datasheet at extent L84, and its other lines; the language-set files the datasheet cites
  at DS L26 (each of these is requested in section 9); the `Disciplines/` files `00b`, `00d` and `00f` (the orchestrator's read for Step
  0.2, by `DR-14`'s split, rulings L496); the city's own culture, robot-culture, personality, megasheet and vision files and
  its prior full extrapolation (read last, at Step 5, as a check); the symbol files; the infrastructure and relationship
  files; `Test_Runs/`; the memory folder; the graph output. (A, B, C)
- **Exposure inside an admitted span:** rulings L414–416 (inside span 386–417) carry one symbol token tied to this city's
  later datasheets, at L415. Read because it sits inside the span; not reproduced, not cited, not used (`DR-8`, rulings
  L397). The Step −1 contract asked that later briefs end that span at L413 (contract REQ-1, L530); this list did not
  (requested in section 9). (A, B, C)
- **Lines in listed files that name other locations** (the `06` manifest, `01` L80–84, physiology L281–283 and L409–438,
  README L51–53, the timeline, census L3 and L529's note, extent L524, and several rulings lines) were read as method or
  national canon only. Nothing about another location is carried here. (C, with A and B)
- **Graph tool:** not used. The hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6`. (A, B, C)

**Process notes (recording law).**
1. **The brief's §2 and §4 were reused from the Step −1 brief.** So brief §2's "Founders come only from the Founding
   Register (entry 5)" and several "on your list" remarks in brief §4 do not match this list: entry 5 is the robot
   physiology file, and the Register is not on the list. Of the rulings brief §4 calls "on your list", only `DR-12` and
   `DR-16` fall inside entry 12's five spans; `DR-24` to `DR-26`, `DR-34` (L780), `DR-94` (L1612), `DR-100`, `DR-144` and
   `DR-146` do not. That was the orchestrator's error; the list governs. Every such ruling is used here only as brief §4
   states it, never as read (REQ-1, REQ-2). All three readers found and reported it (A 1–2, B 101–102, C 201–202).
2. **Reader A ran one `awk` command on entry 5** (on L240–254, looking for carriage returns, while locating the file's real
   last line). It returned nothing and nothing from it is used. The brief forbids `awk`; A recorded it in its own reading
   log, and Round 3 (B, C) noted it.
3. **Positional slips corrected before handback, from `sed -n`:** A (the `06` middle line; the physiology line count, 507
   not 508); B (the `06` middle line; the physiology middle line); C (the `06` middle line; the timeline middle line). Round
   3 found every PROOF field consistent.
4. **Two small citation slips, settled from the brief's own text:** A's list of "on your list" rulings included `DR-145`,
   and C's included `DR-28`; brief §4 item 11 gives `DR-145` item 1 with its own source line (:2081) and does not call it on
   the list, and brief §4 never names `DR-28` (see Splits settled).

---

## 2 · 0.1 The declaration block

```
## Frame Declaration

**Location:**        Kunlun — the working designation; the official in-fiction name is reserved
                     [contract L43; contract row 33, L210]
**Type:**            Settlement + (none declared)   [`01` L100, L117–119; contract L113]
                     PROPOSED, not adopted: Restricted, on the human prohibition only (Q-1)
                     [`01` L138; physiology L379, L408]
**Population band:** 4 (Urban), approx. 148,497 — Census I: 0 humans / 148,497 robots / 148,497 total
                     [census L529; `01` L180; `DR-4`, rulings L211–212, L216–218]
**Extent band:**     4, by construction, not measured — required area 15 km² at 10,000/km²,
                     21 km² at 7,000/km²   [extent L603, L627; method extent L529–530]
                     148,497 ÷ 15 = 9,899.8 per km² · 148,497 ÷ 21 = 7,071.3 per km²
                     [no divergence from the population band can be declared here (Q-2)]
**Status:**          Living   [`01` L286; census L529, L562]
**Temporal frame:**  The Second Interwar Period, 2564–2812 — the default frame, declared
                     [README L1–5; timeline L1; `01` L355–361, L382–385]
                     At the city's height, as an overall average where there are several peaks;
                     no earlier-state comparison in-run   [brief §4 item 10]
                     The spec straddles the war; this pass is on the pre-war side only   [contract L50]
                     Act: INFERRED — Act 2 (Q-3)   [README L26–28; `01` L400–404]
                     One threshold open: the orbital threshold (Q-4)   [census L17; README L51; contract L49]
                     Epistemic horizon: see line 6 below   [contract L51–58]
**Parent:**          The Mirny subnet, within the Federation   [census L529; extent L627; contract L46]
                     [unwritten as far as admitted lines show — see provisional assumptions below]
**Children:**        none in-run; the Band 4 decomposition is deferred by ruling
                     [`DR-4`, rulings L234, L237, L244–251; `01` L211–214, L543–550]
**Sibling set:**     none in-run — the Mirny subnet's other cities are a relation only, never read or compared;
                     substitutes used: real-world comparables (Step 3) and the generator-conflict method
                     [`01` L455–462, L502–505, L512–514; run-modes L105, L124–127; `DR-15`, rulings L506]
**Written:**         ALONE (default)   [`01` L538, L572; contract L134]
**Configuration:**   EXCEPTIONAL — in four ways; see the typicality declaration
                     [`01` L573–576; contract L135–143]
**Run mode:**        WARM   [contract L7; run-modes L28–32, L137]
**Other cities:**    CLOSED for the whole pass; differentiation is a terminal check   [run-modes L52–53, L99–109, L138]
**Own culture material read at:**  not read at Step 0; scheduled at Step 5 (read-order item 6), as a CHECK
                     [run-modes L64–74, L139; runbook L2510–2511]
**If COLD:**         not applicable   [run-modes L140]

**Provisional assumptions about the parent:**   [`01` L429–447; section 0.6]
1. AS-1 — Language: the national language dominant; the supporting tier unverified
2. AS-2 — Currency and calendar: national, form unknown
3. AS-3 — The human prohibition: physical ground first; enforcement not assumed
4. AS-4 — Siligel arrives by shipment unless the city's own geography says otherwise
5. AS-5 — At least one fabrication chamber is installed in the city
6. AS-6 — Power: the demand and its physical constraint; the source not assumed
7. AS-7 — The subnet supplies network position only
8. AS-8 — Act 2: national identity, origin as ancestry
9. AS-9 — National robot physiology is Determined for every resident
10. AS-10 — National baselines are inherited and inflected, not re-derived
11. AS-11 — The orbital exit at ~2688 is national context, never a differentiator
12. AS-12 — The national mortuary question stays open

**Generators available:** G2 present · G3 present · G8 present (downstream of G3) · G4 PARTIAL ·
                          G5 PARTIAL · G6 absent ("none is sited here") · G7 deferred to Step 3 ·
                          G1 deferred to Phase 10   [contract L244–251; `DR-8`, rulings L397–399]
**Generators selected:**  G2, G3, G4 as the three independent anchors; G5 and G8 in support,
                          G8 counted once, as downstream of G3   [contract L245–247, L251]
**Reserved decisions this pass must not foreclose:** section 0.5, RF-1 to RF-26, and the contract's
                          reserved rows 32–48 and contract RF-1 to RF-24   [contract L209–225, L499–524]
```

**Each line, with its source.** (Every line is shared by A, B and C unless a reader is named.)

1. **Location.** "Kunlun" is the working designation (census L444, L529; extent L627; contract L43). Whether it is the
   official in-fiction name is reserved; the pass neither decides nor reopens it (contract row 33, L210). People's names
   are reserved too (contract row 32, L209).
2. **Type: Settlement.** People live here as their home (`01` L100); the residents are a census population (census L529);
   arrivals were drawn by the site's function (contract L73) (A). **Not an Installation:** no city is typed Installation
   because a real station stood at its coordinates (`01` L117–119; contract L113). **Modifiers:** the contract declared
   none (contract L113), after weighing Ruined (which would rest on the excluded post-war `Status:`, contract L281),
   Contested and Seasonal. It did not weigh **Restricted** (`01` L138: *"Who may not enter, who decides, and what does
   exclusion cost the excluded?"*). Human presence here is forbidden as a protective safety measure (physiology L379,
   L408; brief §4 item 2; contract rows 23 and 26): humans are kept out "the way people keep each other out of a
   minefield, not the way a closed club keeps people out" (physiology L379). The modifier's first question has a settled
   answer (humans may not enter); its second is law and waits for the DCI (brief §4 item 12; contract RF-7); its third is
   open (section 0.5). The "sacred" half of the modifier's name is not invoked, because faith waits (brief §4 item 12). All
   three readers propose the modifier; it is written **PROPOSED, not adopted**, because the contract still says "none"
   (split: A "PROPOSED, not adopted" / B "Settlement + Restricted (PROPOSED)" / C "Settlement + Restricted"; see Splits
   settled). Put to the developer as Q-1.
3. **Population band: 4.** Census I: 0 humans / 148,497 robots / 148,497 total (census L529; contract L45). Census I
   governs (`DR-4`, rulings L211–212, L216–218). Band 4 spans ~50,000–1M (`01` L180). The row's own notes check by hand:
   123,449 + 11,777 = 135,226; 135,226 + 13,271 = 148,497 (census L529) (B, C). **Deferred by ruling, and said so:** the
   3→4 obligation to decompose into sub-locations (`01` L211–214) is suspended until all 38 cities finish ULM + CST + RWBEM
   (rulings L234, L237, L244–246); the pass writes base-level facts and declares the band without performing the deferred
   analysis (rulings L248–251). The Band 5 distributional analysis does not arise, since the figure is below ~1M, and the
   same ruling defers it where it would (rulings L235) (A). The column reading of L529 (humans / robots / total) is read
   from the row and its "+0 H / +11,777 R" note; the table's header is outside the span (REQ-3).
4. **Extent band and the one division.** The extent row: Census I 148,497; required area 15 km² at the `@10k` column and
   21 km² at the `@7k` column; site Dome A (extent L603, L627). For these inland sites "there is no denominator", so the
   method inverts: "population ÷ band = REQUIRED area" (extent L529–530). **Population ÷ extent:**
   - 148,497 ÷ 15 km² = **9,899.8 per km²**
   - 148,497 ÷ 21 km² = **7,071.3 per km²**

   (The row itself, by hand: 148,497 ÷ 10,000 = 14.85 → 15; 148,497 ÷ 7,000 = 21.21 → 21.) No interpretation is drawn from
   the division. One method fact only: the area was computed from the population, so the division returns the density the
   area was computed from, and the extent band cannot diverge from the population band at this step. The extent file's
   check "only has teeth where there is a coastline" (extent L534) (B). `01` §2.1 defines the bands by population only and
   gives no area thresholds (`01` L167–183), and its divergence test (`01` L167–170) cannot run on admitted lines. So the
   extent band is declared 4 by construction, and the definition question goes to the developer (Q-2).
5. **Status: Living** (`01` L286). Only one snapshot exists: there is no Census II row for this city (census L562 records
   its absence from a humans-only table; contract L34, L58, via row 26). The two national redistributions that raised the
   figure are "Arithmetic, NOT a migration" (census L529; brief §4 item 3), so the migration-versus-decline test (`01`
   L297–309) has nothing to run on, and neither Growing nor Declining is declarable. The Census I → II change is history,
   not an in-run input (`DR-16`, rulings L522). **Not Resettled:** a real station's people are never the first population
   (`01` L137, L295) (A).
6. **Temporal frame.** The Second Interwar Period, 2564–2812 (README L1; timeline L1–4), which the README names as the
   default frame for worldbuilding a location of this nation, before the war and before the national tower's destruction
   (README L3–5, paraphrased: its wording carries a demonym and the tower's name). It is also `01`'s neutral default, the
   last fully functioning era (`01` L355–361), stated explicitly even when it is the default (`01` L382–385).
   **Why it holds here:**
   - nothing in the city's admitted lines makes its identity a post-war formation; the spec's post-war `Status:`, Current
     Status, Legacy and connection sections are not inputs (brief §2; contract L281);
   - the pass captures the city at its height, as an overall average where there are several peaks, with no earlier-state
     comparison in-run (brief §4 item 10);
   - Census I is the size the city must be built to hold, a design maximum, not a date (rulings L216–218);
   - the frame is post-treaty and pre-war (contract row 5; contract L50); the war (2812; timeline L672–681) and the
     national tower's loss are outside it, with no countdown framing (`01` L375–378) (C);
   - founding dates and histories come after the ULM (`DR-16`, rulings L512–523).

   **Act.** The era "SPANS BOTH ACTS AND IS MOSTLY ACT 2" (README L26), and `01` §5.1 warns that every inheritance call is
   made for an unstated Act unless the Act is named (`01` L400–404). A pass written at the height, as an overall average,
   sits mostly in Act 2, where origin is ancestry, not identity (README L20). **Inferred, provisional: Act 2** (AS-8), not
   adopted as a ruling (Q-3). README L19 calls Act 1's end "a hazy range" whose exact dates come later (Gate 0) (A).

   **One threshold stays open.** The census labels Census I "Pre-Orbital" (census L17); the README places the national
   tower's completion, the opening of the orbital tier and the Census I → II boundary at ~2688 (README L49–53), a date the
   timeline holds at ±~20 years (timeline L47–52); and the city's second function is a relay to orbital structures
   (contract G3, L246; contract L49). No admitted line says orbital structures came only after that tier opened, so the
   relay does not by itself place the height after ~2688 (split: A, B read the relay as placing the height on the Act 2
   side of ~2688 / C keeps it conditional; see Splits settled). Q-4.

   **Epistemic horizon** (contract L51–58): residents know the sky over the dome, the orbital structures they keep in
   contact with, the station records, research, equipment and techniques they took up, the ice-core record, the seed
   archive, the highway and the airport outpost. They do not yet know the war, or the end of the national tower's supply
   to the outpost. Because residents are robots, who live for centuries (timeline L181–184), an individual resident's
   horizon can reach back to the city's founding (B, C; reserved in section 0.5).
7. **Parent.** The Mirny subnet (census L529; extent L627; contract L46), within the Federation. The subnet's nickname is
   geographic only and does no characterizing work (`DR-13`, rulings L479–480); it is not reproduced. No admitted line
   shows a written pass for the subnet; national canon is partly written (the era files, the physiology file). The
   subnet's own pass, if any, would be another location's conclusion and closed (run-modes L99–109) (B), so the parent is
   treated as unwritten, and section 0.6 applies (`01` §5.2).
8. **Children.** None in-run. The city's known features (the observatory, the ice-core drill site, the seed archive, the
   inherited station infrastructure; contract L85–90, rows 18–20) are features, not sub-location passes. The per-category
   Uniform / Patterned / Delegated declaration that a Band 4+ pass owes its children (`01` L543–550) waits with the
   decomposition (A). The chamber outpost at Mountain Pass Airport is a shared thing with the one neighbor on the highway,
   a relation, not a child (contract L89, row 21; brief §4 item 9).
9. **Sibling set.** The other cities of the Mirny subnet, named only as a relation; none is read or compared (brief §2;
   `01` L455–462, L512–514; run-modes L52–53, L99–107). In-run substitutes, as `01` asks a pass to say (`01` L466–508):
   real-world comparables through Step 3's own research (`01` L502–503; `DR-15`, rulings L506) and the generator-conflict
   method (`01` L504–505; run-modes L124–127). **Not run in-pass:** the city's own earlier states (deferred to after the
   pass, `01` L471, L483) and the nearest analogous location at another scale (`01` L500–501), which reads another
   location.
10. **Written: ALONE** (`01` L538, L572; contract L134). No co-write.
11. **Run mode: WARM** (contract L7; run-modes L28–32). **It keeps:** the anti-convergence job, binding in both modes
    (run-modes L19–24); every other city's conclusions closed for the whole pass, with differentiation a terminal check
    (L52–53, L99–109); this city's own culture material read last, and only as a check (L64–74); the circularity rule,
    all seventeen gates and LAW 0 (L167–175) (B); `06` still applies (L91–93) (C). **It drops:** the memory blackout, the
    reader briefs as a requirement, the pre-contamination review, the pins and the skip ranges (L60). Dropping a
    requirement does not forbid the instrument: this unit still uses three readers, by `DR-14`'s split (rulings L496) (A,
    B). It gives up the independence evidence class (run-modes L57, L158) (C). **Own culture material:** the format's text
    says "Step 0.4 item 6, as a CHECK" and asks the pass to state where it was actually read (run-modes L139); it has not
    been read, and it is scheduled at Step 5 (C). The ULM never uses the graph tool, warm or cold (`DR-145` item 2, as the
    brief gives it).
12. **Composition, stated flatly as stock** (`DR-12`: the tiers and the total are the information, rulings L472–474):
    Primary, the Sinian Federation alone, as a founding-wave nation; Significant, 14 rows, two of them founding-wave;
    Notable, 9 rows; 24 rows in all, counted by hand (census L446–450; brief §4 item 4). Robot-only, so "founding nation"
    is the robots' learned origin (brief §4 item 1; `DR-11`, rulings L450–458). Composition names the stock; time and
    place produce the culture (README L69–70) (A).
13. **Generators** (contract §4, L244–251): G2 present (the physical record); G3 present (astronomy first, the orbital
    relay second, ice-core science, the seed archive, the outpost's chambers); G8 present and downstream of G3 (contract
    RF-3); G4 PARTIAL (founders from the Register's row as the contract copied it; never the real station's operator,
    `DR-19`, rulings L552); G5 PARTIAL (subnet, highway, outpost; volume missing); G6 absent, "none is sited here"
    (contract L249); G7 deferred to Step 3, a full generator for every city (brief §4 item 11); G1 deferred to Phase 10
    (`DR-8`, rulings L397–399). Selected: G2, G3 and G4 as the three independent anchors, with G5 and G8 in support. (A,
    B, C)

---

## 3 · The typicality declaration

**EXCEPTIONAL** (`00_RUNBOOK.md`, "THE UNIT IS ONE LOCATION"; `01` L573–576), in four ways. The first three are the
contract's (contract L135–138); the fourth was found by all three readers, each from a different side, and is written as
their union.

| # | Exceptional property | Source | Readers |
|--:|---|---|---|
| 1 | **A robot-only city, with human presence forbidden by settled protective policy.** 0 humans at Census I. The prohibition is "a genuine safety measure" (physiology L379): the altitude and cold together would kill a human, and robots are unaffected by that combination. "Founding nation" here is the robots' learned origin. | census L529, L562; physiology L379, L408; brief §4 items 1–3; `DR-11`, rulings L450–458 | A 1, B 101, C §3 item 1 |
| 2 | **A composition selected by real-world space, astronomy and communications heritage rather than population weighting**, with the Sinian Federation alone in the Primary tier and two founding-wave nations in the Significant tier. The 24 rows are weighting, not traits; the selection rule is how rows were chosen, never a trait of residents. | census L446–452; brief §4 item 4; contract G8, L251; contract RF-10; `DR-12`, rulings L472–474 | A 2, B 102, C §3 item 2 |
| 3 | **The dome summit:** ~4,093 m, mean annual −54 °C, calm air, polar night ~131 days, stated flatly; every ranking against other places is held for the terminal check. A continental site with no hard edge, so its extent is derived only. | contract L138, L104; extent L529–537 | A 3, B 103, C §3 item 3 |
| 4 | **No human half to the national pairing.** Seen three ways: there is **no human general population at all**, so the general-population discipline applies to a single species (A); **every resident is subject to the national robot universals at once**: overnight recharging, siligel as energy, coolant, build and senses weighted by local need, death that is episodic rather than continuous, a lifespan of centuries (B); and it is **a restricted settlement inside a nation founded by sorting people according to whom they loved**, so every national practice framed as a robot–human pairing has no co-resident human half here: the shared night, the leisure history, the mixed ossuary, the human-robot baseline (C). | physiology L80–93, L103–107, L142–155, L240–247, L273–275, L334–338, L350–362, L377, L424, L448; physiology L86–90; timeline L181–183 | A 4, B 104, C §3 item 4 |

**Later findings that will depend on the exceptional property**, so a later reader can tell which technique transfers:

- every **general-population** finding: the general population is entirely robot, so every phase question about the
  majority population is a question about robots (runbook L2476–2478) [properties 1, 4] (C);
- every **daily-life and daily-rhythm** finding: the night is a charging night for every resident, and the polar night of
  ~131 days falls on a population that is all resting together (physiology L334–338, L450–457; contract L342)
  [properties 1, 3, 4] (A, B, C);
- every **household, partnership and kinship** finding: robot kinship runs on shared experience (physiology L418), and a
  resident's human partner cannot live here [properties 1, 4] (C);
- every **relations** finding, including the `Restricted` modifier's three questions if the developer adopts it (Q-1)
  [property 1] (A, B);
- every **capability and hazard** finding: altitude does not bind a robot's body (no respiratory system, physiology L9),
  but cold does, as preparation, as energy cost and as a threshold hazard, never as a gate (physiology L11–23, L40–57,
  L484–491, L495–507) [property 3] (A, B, C; Q-5);
- every **supply** finding: siligel must be mined, processed and shipped (physiology L471–482), and warmth costs siligel
  (L489–491) [property 3] (A);
- every **composition-based** finding, which is downstream of the function (contract RF-3 and RF-10) [property 2] (A, B, C);
- every finding on **death and disposal**, which is reserved (contract row 34) [properties 1, 4] (A, B, C);
- the **extent**, which cannot diverge from the population band on admitted lines [property 3] (C).

**Which technique transfers** (B): a finding that depends on property 1 or 4 does not transfer to a mixed city, and the
finding that uses it must say so. A finding that depends on property 3 transfers only to an equally high, cold and calm
site. A finding that rests on property 2 is construction from G3 and counts once (brief §4 item 15, by analogy).

---

## 4 · 0.3 Gate 0

Gate 0 reconciles each completion claim against the file it describes, in both directions, and each open-questions list
against what has since been resolved (QA L102–106). It also reads scope words and forward references, not only completion
marks (QA L108). One row per claim or open item; each row says what the file holds, not a summary. "Checkable" means
checkable inside the admitted set.

| # | File and line | Claim or open item | Checked against | Result | Readers |
|---|---|---|---|---|---|
| G0-1 | Contract L12 | "PROPOSED; not declared complete." | The contract's 660 lines: §1 canon opened; §2 the pre-flight checklist; §3 57 rows in four categories; §4 the G1–G8 table; §5 the spec's line dispositions, L1–261, ending with a no-gaps coverage line (L448); §6 provenance rows 58–74; §7 datasheet differences rows 75–86; §8 its own RF-1 to RF-24, REQ-1 to REQ-19 and Q-1 to Q-23; §9 single-reader finds; §10 splits | **Holds.** Every produced row is Proposed (L174); every question is PROVISIONAL (L552); nothing claims completion. | A 1, B 101, C 201 |
| G0-2 | Contract L9–10 | Round 2 "UNANIMOUS — CLEARED TO WRITE"; Round 3 six cross-verdicts, all CONSISTENT | The reader and Round 3 files of Step −1 (not on this list) | **Not checkable here;** recorded as the contract's claim. | B 102, C 202 |
| G0-3 | Contract L168 | Verdict: every Tier 0 input is present; "proceed" | Census L529 (0 / 148,497 / 148,497; subnet Mirny); extent L627 (same figure and subnet) | **Holds** for the population and parent inputs, now checked at a primary source. The verdict states inputs present, not completion. | A 2, C 201 |
| G0-4 | Contract REQ-17 (L546); DS L11 | The census cross-check is missing; the datasheet asserts an exact match | Census L529 | **Resolved at this step:** 0 / 148,497 / 148,497 matches the figures the contract carries (L45). The datasheet's claim is confirmed. | A 3, B 103, C 203 |
| G0-5 | Contract REQ-8 (L537), contract Q-7 (L560), and L142 | What altitude and cold do to robots is missing; the contract's reading: altitude and cold bind "equipment, supply and visitors, never residents' bodies" (L142) | Physiology L9 (no respiratory system; can operate in vacuum); L11–16 (cold's costs, summarized from a companion file not on this list: capacity loss when recharging below freezing, capacity at 50–60% by −20 °C, embrittlement and solidifying lubricants below −40 °C; safer moving than resting); L18–23 and L47–51 (cold is a preparation problem, as it is for humans); L40–57 (coats and gloves; insulation against dexterity; a gradient across locations, never a gate); L379 (unaffected by the altitude-and-cold combination that would kill a human); L489–491 (warmth costs siligel); L497–507 (cold can probably kill past the threshold of irreversible damage) | **Partly resolved; the contract's wording fails in one direction.** Altitude does not bind a robot's body. Cold does bind it, as preparation, energy cost and a threshold hazard, never as a gate; write that a robot left in the cold can die, never how or below what temperature (L506–507). The companion cold file is not on this list (REQ-4). Q-5. | A 4, B 104, C 204 |
| G0-6 | Contract REQ-2 (L531) | The language supporting tier is missing, "to be computed at Step 0" | DS L26 | **Partly addressed, unverified.** The datasheet carries a five-group set dated 2026-11-03, built from two research-log files not on this list; its nation-to-language mapping is "recalled general knowledge, not verified" (DS L26); the two largest groups' ranges overlap, so the set is unstable at one boundary (section 0.5; REQ-5). Q-6. | A 5, B 105, C 207 |
| G0-7 | Contract REQ-18 (L547) | The city's own pre-war power source is missing | Physiology L63–65 (engine power), L245–247 (siligel is energy first); brief §4 item 12 (a robot's charge is electric charge from the supply) | **Open.** No admitted line names the city's supply (REQ-6). | A 6, C 206 |
| G0-8 | Contract Q-1 (L554) | Naming the highway neighbor | Brief §2's carve-out; the rulings spans (none bears) | **Open.** The brief's wording is unchanged; this frame names no neighbor. | A 7, B 115 |
| G0-9 | Contract Q-2 (L555), contract RF-2 (L502) | The orbital threshold | Census L17 ("Pre-Orbital"); README L49–53 (~2688: the tower's completion, the orbital tier's opening, the Census I → II boundary); brief §4 item 10 (height; overall average) | **Open; sharpened and widened.** It is also the Act question. The frame follows the contract's recommended answer, provisionally (Q-3, Q-4). | A 8, B 106 |
| G0-10 | Contract Q-5 (L558), contract RF-6 (L506) | Were there ever humans at the founding? | Physiology L379: "no humans live there, by settled protective policy, not by ambiguous attrition"; brief §4 items 1–2 | **Open, narrowed.** L379 settles the present, not the past; the robot-only founding stands on brief §4's `DR-34` statement. L379's wording confirms that the spec once framed a human community, which supports reading the spec's human-founding lines as revisit items. The past-human question stays the developer's (`DR-16`). | A 9, B 107, C 205 |
| G0-11 | Contract Q-9 (L562) | The ±3 window against the Notable rows | Rulings L540–541, L551 (`DR-19`: the window gates the Notable tier only); census L450 (9 Notable rows) | **Open.** No exemption appears in the admitted spans; brief §4 item 4 names two exemptions for this composition, neither of them the window. | A 10, C 208 |
| G0-12 | Contract Q-18 (L571) | The launching community's name | The rulings spans (L780 and L807 are not admitted here) | **Open;** not checkable on this list. | A 11 |
| G0-13 | Contract REQ-1 (L530) | End rulings span 386–417 at L413 in later briefs | This list, entry 12 | **Not applied.** The list still carries 386–417, and the exposure at L415 recurred; the token was not reproduced or used (REQ-7). | B 114, C 214 |
| G0-14 | Contract §1 row 4 (L29); brief §4 | The contract's rulings entry had fourteen spans (including L780, L807, L1612); brief §4 marks `DR-24`–`26`, `DR-34`, `DR-94`, `DR-100`, `DR-144` and `DR-146` "on your list" | This list's entry 12: five spans, 203–553 only | **Fails (brief against list).** The brief's §4 was reused from the Step −1 brief (process note 1); the list governs. Those rulings are used only as the brief states them (REQ-2). | A 12 |
| G0-15 | Physiology L379 | "This closes what `Specs/Kunlun.md` had previously framed as an open, uncertain question" | Census L529 (0 humans); the contract's §5 dispositions of the spec's human-population lines (L158 EXCLUDED as superseded; L91, L191 ADMITTED; residue noted at L91, L158, L179, L215, contract L321, L366, L381, L411) | **Holds in canon,** and the spec's residue lines are already dispositioned by the contract (split: A read the spec as not yet updated / B read it as consistent; see Splits settled). | A 13, B 121 |
| G0-16 | Physiology L59–60 | Open: whether robots feel cold as discomfort | Physiology L446–448 (`DR-137`: it varies by robot, weighted by the community's needs) | **Resolved within the file.** | A 14 |
| G0-17 | Physiology L73, L495–507 | Cold can kill: "settled in part"; how cold damages a gel brain and an energy cell is open (L506) | L506–507: write that a robot left in the cold can die, never how or below what temperature | **Open (research);** binding as written. | A 15, B 120 |
| G0-18 | Physiology L142–170 | The mortuary question (two mortality curves) is deferred | Contract row 34 (disposal of the dead reserved) | **Open;** consistent (reserved in section 0.5). | A 16, B 120 |
| G0-19 | Physiology L249–250, L252–271, L493 | Siligel's classes and composition are not yet ruled | L469–491 (supply chain and heat ruled, `DR-137`) | **Supply and heat resolved; classes and composition open.** No finding may rest on the composition. | A 17, B 120 |
| G0-20 | Physiology L408 | Whether other extreme-environment locations carry the same prohibition | — | **Open,** and not this city's question. | A 18, B 120 |
| G0-21 | Physiology L436 | The chamber questions | Admitted lines | **Still open;** its bearing here is reserved in section 0.5. | B 120 |
| G0-22 | Physiology L60, L73, L187, L250, L334, L424 | Pointers: "settled … see Rulings of 2026-11-15" | Physiology L442–507 | **Consistent.** Each pointer has its appended section (L446–448, L450–466, L469–493, L495–507). | B 119 |
| G0-23 | Census L452 (note) | The note gives the city's population as 123,449, entirely robot | Census L529 (148,497, with "+11,777 R" from `DR-68` and "+13,271 R" from `DR-90`) | **Fails: the note is stale against its own table row.** L452's figure is the pre-`DR-68` total. The row governs (`DR-4`). Q-7. | A 19, B 109, C 210 |
| G0-24 | Census L452, L529, L562 | A "19"-nation population (L452's note; "a curated 19-nation" at L529 and L562) | Census L446–450 (1 Primary + 14 Significant + 9 Notable = 24 rows, counted by hand) | **Fails: a stale count in three lines,** in the census file as well as the spec (contract RF-21 and contract Q-19). The table rows govern (brief §4 item 8). Q-7. | A 19–20, B 108, C 209 |
| G0-25 | Census L529 (notes) | The redistribution arithmetic | Hand sum | **Consistent:** 123,449 + 11,777 + 13,271 = 148,497. | B 110, C 210 |
| G0-26 | Census L4–5 | Figures reflect the last complete census taken before the outbreak of hostilities | Census L21–23 ("Census I is the peak; Census II is post-orbital-migration"); census L562 and contract L58 (no Census II for this city) | **Consistent for this city:** its only census is Census I. Recorded because the header line, read alone, would suggest a later census governs. | A 21, B 112, C 211 |
| G0-27 | Extent L539 | The extent run is "COMPLETE"; no remaining Gate 11 work on the 25 | Extent L601 (the table, all 25); L627: the live Census I 148,497; 15 and 21 km², hand-checked | **Holds for this row.** The row has been updated since the datasheet's snapshot (section 8). By L534 the check cannot fail for an inland site. | A 22, B 111, C 212 |
| G0-28 | Rulings L414–416 (`DR-8`) | "Already applied" to this city's datasheet set (symbol citations flagged PROVISIONAL) | The one datasheet on this list (Step 0, L1–29) | **Holds for what is visible:** the Step 0 datasheet carries no symbol line. The other datasheets named there are not on this list and are not checkable here. | A 23, B 113, C 219 |
| G0-29 | Rulings L508 (`DR-15`) | Follow-on `DR-15a`: `01` L500 "still defines the substitute as running via" the RWBEM file | `01` L502–503: "via the ULM's own Step 3 research (`00_RUNBOOK.md` Step 3; `DR-15`)" | **Resolved in the live file;** the line has moved to L502. | A 24, B 116, C 216 |
| G0-30 | Rulings L445–446 (`DR-10`) | "Confirm if narrower" → `DR-10a` | No admitted line gives the outcome; contract row 72 (no developer-vision note in this spec) | **Open as far as this list shows;** no effect here. | A 25, B 117, C 218 |
| G0-31 | Rulings L461 (`DR-11`) | Follow-ons → `DR-11a` | Not in the admitted spans | **Open;** not checkable. | A 26 |
| G0-32 | Rulings L237, L246 (`DR-4`) | The 3→4 and 4→5 obligations are suspended until all 38 cities finish | — | **In force;** the frame declares Band 4 and the deferral (declaration line 3). | A 27 |
| G0-33 | Rulings L494 (`DR-14`) | "`00_RUNBOOK.md` Step 0.2 still listed both files" | Runbook L2479–2483 (both now marked NOT read in a ULM pass) | **Resolved since,** as rulings L495 records. | C 217 |
| G0-34 | Rulings L531–532 (`DR-17`) | The treaty's regional framework comes "after the ULM is finished" | — | **Open by ruling;** reserved (section 0.5; contract row 45). | A 28, B 118 |
| G0-35 | Run-modes L31–32 | "The city run beginning 2026-09-06 is WARM throughout" | Contract L7; this frame's run-mode line | **Holds.** | A 29, B 123 |
| G0-36 | Run-modes L53, L99, L109; §4 L117–118 | Other cities closed "for the whole pass" (corrected 2026-11-19 from "until Step 6"); §4 still says Gate 6 runs late, at Step 7, with a note that its against-siblings half has moved to the terminal check | Both statements, and the note between them | **Consistent as annotated.** No in-run sibling read follows from either. | C 221 |
| G0-37 | Runbook L2464–2466 | The physiology file "was never added to 0.2's own list until now" | Runbook L2476–2478 (now listed in 0.2) | **Resolved in the file.** | A 30 |
| G0-38 | Runbook L2467 | "`Disciplines/` *(five files, listed below)*" | Runbook 0.2, L2473–2486: `00b`, `00d`, `00f` to read, plus the physiology file (not in `Disciplines/`); two more files named as NOT read (removed by `DR-14`, rulings L493–495) | **Stale count:** three `Disciplines/` files are read now, not five. Q-8. | C 215 |
| G0-39 | Runbook 0.2 (L2473–2478) | The disciplines and the physiology file are read at Step 0 | Rulings L496 (`DR-14`'s split) | **Consistent by split:** the physiology file is read here (entry 5); `00b`, `00d` and `00f` are the orchestrator's read. | B 126 |
| G0-40 | Runbook L2502–2508 | The six-item order restates run-modes §2 | Run-modes L83: item 4 carries "founders from `Founding_Register.md` only" and "never the Background-Lore vignettes or Course of Events"; the runbook's item 4 (L2506–2507) omits both | **The restatement is shorter than its source.** The source governs, as the runbook itself says (open the run-modes file rather than trusting the paraphrase). Used in section 0.4. | C 222 |
| G0-41 | Runbook L2512–2513 | Check `06` for the subject before Step 0.2, not after | The readers' reading logs | **Run first, by all three readers;** result in section 1. | B 127 |
| G0-42 | `01` L471, L483–485, L501; run-modes L126–127 | The own-eras and nearest-analog substitutes are not run in-pass | Each other | **Consistent.** | A 31 |
| G0-43 | `06` L55–56 | Add your worked examples to the manifest in the same commit | The `06` manifest | **No section for this subject exists;** the obligation applies at Step 10 only if this pass writes a worked example into a rule file. | B 122 |
| G0-44 | `06` L429–437, L439 | The manifest's per-location entries | This subject | **No entry for this subject** (the subject check's result). | A 36 |
| G0-45 | DS L3, L28–29 | "Kunlun's own ULM pass has NOT started; no Step 0 declaration exists"; none of the declaration "exists until Kunlun's own Step 0 actually runs" | Contract L5–6, L12 (Step −1 ran 2026-11-29); this step | **Fails against the live state (dated);** true when written (section 8). | A 32, B 124, C 213 |
| G0-46 | DS L7 | MUST-OPEN coverage "**3 of 3**" addresses | The field guide it counts against (not on this list) | **Not checkable here.** | A 33, B 125, C 220 |
| G0-47 | README L19 | Act 1's end is "a hazy range"; exact dates come later | — | **Open;** bears on Q-3. | A 34 |
| G0-48 | Timeline L47–61 | The national tower's date resolved at ~2688 ±~20 years; one other repository still open | — | **Holds as dated;** the other repository's question is not this city's. | A 35 |

---

## 5 · 0.4 The read order

The order is run-modes §2's (L76–85), restated at runbook L2506–2508; where they differ, the run-modes wording governs
(G0-40). For each item, the admitted file that serves it at this step:

| # | Item | Served at Step 0 by | Readers |
|--:|---|---|---|
| 1 | Specs and physical facts | The spec is **not** on this list; its admitted and flagged lines reach this step only through the contract's line dispositions (contract §4–5, L240–448) and its G2 row (L245). The frame rests on no line the contract excludes. Physical constraint on the residents: the robot physiology file, the governing document for the majority population (entry 5; runbook L2464–2466). The site row: extent L627 ("Dome A"). The climate monthly means: DS L25, citation-only (the datasheet is DEMOTED, contract row 67). | A, B, C |
| 2 | Symbol assignment | **Deferred:** not opened, not cited, not corroboration before Phase 10 (`DR-8`, rulings L386–402, L397–399). The one token inside rulings L415 is read and quarantined. | A, B, C |
| 3 | Composition, census, and population change across snapshots | Census L33–38 (tier definitions; the founding-wave tag), L444–452 (Section A), L529 (Census I), L562 (absent from the humans-only table); `DR-12` (rulings L463–475); contract G8 (L251); brief §4 items 3, 4, 7, 8. **Change across snapshots: none.** No Census II row exists for this city; the two redistributions are arithmetic, not migration; the Census I → II change is history, after the ULM (rulings L522); no earlier-state comparison runs in-run (brief §4 item 10). | A, B, C |
| 4 | Founding (founders from the Founding Register only) and events (never the Background-Lore vignettes or Course of Events) | The Register is **not** on this list (REQ-1). Founders are taken only from brief §4 items 1, 4 and 5 and the contract's account of the Register's row (contract L46, G4 L247, row 69 L467). The real station's operator is a coordinate only (`DR-19`, rulings L552). Events: national, from the era README and timeline (entries 7, 8); the city's own G6 is absent, "none is sited here" (contract L249); histories and founding dates come after the ULM (`DR-16`, rulings L510–524). Both qualifiers come from run-modes L83 (G0-40). | A, B, C |
| 5 | The sibling set's differentiation instrument | Not on this list and not read. For a city pass the table is **write-only** in-run: the pass adds its own column at the step that writes it and never reads another's (run-modes L105; `01` L512–514). | A, B, C |
| 6 | **Last of all: this city's own culture material** | **Named, not opened.** Read at **Step 5, as a CHECK, never as an input** (runbook L2510–2511; run-modes L64–74): a match is corroboration, and a mismatch is a place to look for a finding. It covers the city's prior full extrapolation (contract L66, row 15), the spec's culture lines the contract excluded (contract L148–155, L385–395), and the city's local-culture, robot-culture, personality, megasheet and vision files (brief §2). | A, B, C |

---

## 6 · 0.5 Reserved decisions, as reserved findings

The Step −1 contract's reserved rows 32–48 (contract L209–225) and its contract RF-1 to RF-24 (contract L499–524) **carry
forward unchanged** (A, B, C; listed by C as RF 218). Each finding below states what was found, what it would decide, and
that it is **not adopted here**.

**What would foreclose them** (C): writing any of these as a finding before its ruling or stage (faith, law, dishes and
music before their stages; the symbol before Phase 10; the decomposition before all 38 cities finish ULM, CST and RWBEM,
rulings L237); building the pass's spine on one of them (`01` L439–441); or stating a figure for one that no admitted line
gives (for cold, a temperature; for siligel, a source).

- **RF-1 — The Band 4 decomposition.** *Found:* Band 4 requires sub-location passes and a Uniform / Patterned / Delegated
  call per category (`01` L211–214, L543–550); `DR-4` suspends both (rulings L234, L237, L244–251). *Would decide:* the
  city's internal variation. **Not adopted;** the pass writes the city whole and says the decomposition was deferred by
  ruling. (A 1, B 108, C 218)
- **RF-2 — The symbol pair.** *Found:* `DR-8` defers G1 to Phase 10 (rulings L397–399); one token sits inside the admitted
  span at L415, and the exposure recurred (G0-13). *Would decide:* the city's symbols. **Not adopted;** not reproduced;
  Phase 10 reconciles it on its own reading. (A 2, B 109, C 218)
- **RF-3 — Founding dates and histories, and the own-eras set.** *Found:* "post-treaty" is an era only (contract RF-17);
  dates are not knowable for any city at this stage (rulings L514–516, L523); the own-eras substitute runs after the pass
  (`01` L471, L483). **Not adopted.** (A 3, B 107, C 218)
- **RF-4 — Living memory of the founding.** *Found:* robots have no senescence and no background attrition (physiology
  L104–105); those present at the founding "live for centuries" and are still fully active about 50 years on (timeline
  L181–184); a robot built early in the era and one built late do not carry the same culture, even in the same city
  (physiology L215). So a robot-only city's founding generation can still be resident at its height. *Would decide:*
  whether the founding is living memory here, and how the Act 1 → Act 2 consolidation reads inside one life. **Not
  adopted;** histories wait (`DR-16`), and the own-eras comparison is deferred (`01` L471). (B 111, C 205)
- **RF-5 — Names.** *Found:* the official in-fiction name was kept, a naming fact only (contract row 33); people's names
  are placeholders, excluded (contract rows 32, 58). *Would decide:* the city's official name and who its notable
  residents are. *Foreclosed by:* naming any resident. **Not adopted.** (A 7, B 101–102, C 218)
- **RF-6 — Faith and holidays.** *Found:* the spec's pilgrimage and observance material (contract RF-16); they wait for the
  stage after the cultural synthesis (brief §4 item 12). **Not adopted.** The `Restricted` modifier (Q-1) is proposed on
  the protective prohibition alone, so it does not foreclose this. (A 4, B 104, C 218)
- **RF-7 — Dishes, music, dress, games, slang and the drinking scene.** *Found:* the physiology file sets a national robot
  drinking framework, a variety-against-potency axis on which "specific cities can be placed anywhere along it"
  (physiology L285); clothing is ordinary and functional, including the full cold-weather register (L38–57); smoking,
  coolant and glitch-coolant are national institutions with local variation (L273–325; the city examples on that axis are
  other locations' lines and are not used) (C). *Would decide:* this city's place on that axis, and its dress. **Not
  adopted;** these wait for the cultural synthesis (brief §4 item 12). (A 5, B 105, C 215, C 218)
- **RF-8 — Courtship and sexuality.** *Found:* customs differ city to city; the meaning does not (physiology L393). *Would
  decide:* a local custom. **Not adopted;** phase material. (C 217)
- **RF-9 — Government, justice and law, including who enforces the human prohibition and how.** *Found:* the prohibition is
  settled (physiology L379); who decides is the `Restricted` modifier's second question (`01` L138; contract RF-7). *Would
  decide:* the enforcement mechanism. **Not adopted;** waits for the DCI (brief §4 item 12). (A 6, B 106, C 218)
- **RF-10 — The `Restricted` modifier.** *Found:* declaration line 2. *Would decide:* whether `01` L138's three questions
  become obligatory for the pass. **Not adopted;** Q-1. (A 11, B 121)
- **RF-11 — What exclusion costs the excluded (the modifier's third question).** *Found:* humans are kept out "the way
  people keep each other out of a minefield" (physiology L379); the nation was founded by sorting people according to
  whom they loved (physiology L87–89). Two candidate bearings were named: on visitors (A) and on the humans bound to
  residents, and on residents themselves (B, C). *Would decide:* the cost of the prohibition and to whom it falls. **Not
  adopted, and not answered at Step 0:** no admitted line says what it costs or to whom (split: A "bears only on
  visitors" / B, C "also on the humans bonded to residents"; see Splits settled). A phase question, and partly law (the
  DCI). (C 203, B 117; A declaration line 2)
- **RF-12 — The national human-robot baseline has no co-present form here.** *Found:* the national baseline is
  "egalitarian, skewed in favor of robots" (physiology L377); this city is the stated exception, by protective policy
  (L379); here the baseline can apply only in relation (the outpost, the neighbor, visitors who cannot enter). *Would
  decide:* how the national baseline is inflected in a place where it cannot be lived day to day. An empty slot is a
  result: daily human-robot co-presence, **none is sited here**. **Not adopted.** (B 117, C 212)
- **RF-13 — Disposal of the dead.** *Found:* the national ossuary is mixed, robots with the humans who loved them
  (physiology L80–93); robot death is episodic, many at once or none for a long while (L103–107); the mortuary question
  is deferred nationally (L142–170); this city has no humans (census L529; physiology L379). *Would decide:* what the city
  does with its dead, whether its robots' dead stay here, and whether a resident's human partner can ever rest beside her.
  *Foreclosed by:* inventing a disposition. **Not adopted;** reserved (contract row 34). (A 8, B 103, C 201)
- **RF-14 — Build and senses.** *Found:* a robot's body type and sensory specification are statistically weighted by the
  needs of the community and setting she comes from (physiology L424, L446–448); "which way a place's robots' senses lean
  is that place's own finding, from its own needs, written as a tendency" (L448). *Would decide:* the residents' physical
  tendencies, from the city's own functions (astronomy, the relay, ice-core science). **Not adopted;** a phase finding,
  never an identity marker. (A 9, B 112, C 210)
- **RF-15 — What cold costs a resident.** *Found:* G0-5; the mean is −54 °C (contract L138). *Would decide:* where the
  capability profile's deficit address sits for hazard findings, and much of daily life. **Not adopted** as a correction to
  the contract (Q-5); the companion cold file is not on this list (REQ-4). Binding write rule carried into the pass: a
  robot left in the cold can die; never write how or below what temperature (physiology L506–507). (A 13, B 118, C 204)
- **RF-16 — The night.** *Found:* robots stop for overnight recharging, and a charging robot dreams (physiology L334,
  L450–457); the polar night falls on a population that is all resting together (L336–338); the city's polar night runs
  ~131 days (contract L342). *Would decide:* the city's daily and seasonal rhythm. **Not adopted;** a phase finding. (A 14,
  B 116, C 206)
- **RF-17 — The city's place in the siligel chain.** *Found:* siligel is mined, then synthesized in processing cities, then
  shipped (physiology L471–482): "Which cities mine or process is each city's own question, from its own geography"
  (L482). The admitted site lines give very old, deep ice (contract G2) and no exposed rock; no admitted line gives the
  ice thickness under the dome. *Would decide:* whether the city receives, processes or mines. **Not adopted;** Step 3 and
  the physical phases (AS-4; REQ-6). (A 10, B 113, C 214)
- **RF-18 — Whether robots are made in the city.** *Found:* a functional fabrication chamber "had already been shipped to
  and installed in almost every city in the country" (physiology L432), with one named exception that is another location
  (not used); no admitted line says this city lacks one. The city's own scientists and engineers co-staffed the airport
  outpost that built chambers (contract L401, row 21). A robot's vernacular tracks the dominant local culture and the
  community who had her built (physiology L426). *Would decide:* how a robot-only city renews itself from within, and
  whether a robot can be "from" the city by build as well as by immersion. **Not adopted;** written meanwhile as AS-5 (Q-9).
  (A 15, B 114, C 209)
- **RF-19 — Leisure.** *Found:* leisure is a condition of a robot's sanity, granted by loving partners before the exile and
  a fact of life in this era (physiology L340–362); its city-by-city share of a working life rests on a file not on this
  list (L364–371). *Would decide:* what a robot-only city does with time that belongs to nobody. **Not adopted.** (A 16,
  C 211)
- **RF-20 — The extent is not independent.** *Found:* the required area is computed from the population (extent L529–530),
  so population ÷ extent returns the assumed density (declaration line 4). *Would decide:* whether any extent-band
  divergence finding is possible at this stage (`01` L167–170). **Not adopted;** Q-2. (A 12, C 207)
- **RF-21 — The Act of every inheritance call.** *Found:* the inheritance instrument is act-blind, and Determined widens in
  Act 2 (`01` L400–404); README L26–28. *Would decide:* whether composition reads as identity (Act 1) or ancestry (Act 2),
  and which elements are Determined by the parent. **Not adopted as findings;** AS-8 sets the default; Q-3. (B 119, C 216)
- **RF-22 — The orbital threshold.** *Found:* G0-9 and declaration line 6. *Would decide:* which side of ~2688 the height
  sits on. **Not adopted;** Q-4. (B 120, C 202)
- **RF-23 — The language supporting tier, and its one unstable boundary.** *Found:* DS L26's set, unverified. By range
  mid-points the largest group sits at 18.4, a second group overlapping it at 17.95, and the fifth group at 7.3, which is
  11.1 points below the largest and inside the 12-point rule. If the overlapping group stood at its upper end (20.8) and
  were the largest, the fifth group would fall 13.5 points below and out of the tier; the cutoff is 19.3 (7.3 + 12). The
  groups are named at DS L26. *Would decide:* which group is largest, and whether the fifth group is in the tier: which
  languages beyond the national one business and social talk can assume. **Not adopted;** Q-6, REQ-5. (B 115, C 208)
- **RF-24 — What the observatory has recorded.** *Found:* a required DLC deliverable (contract RF-15). **Not adopted;** the
  pass writes around its contents. (B 110, C 218)
- **RF-25 — A real-site skiway.** *Found:* DS L24 cites a real-world airstrip list giving a skiway at the site (the source is
  not on this list; the datasheet is DEMOTED). Inherited station infrastructure is admissible as such (contract L54,
  `DR-24`), and only as inherited infrastructure under the GPS law (`DR-19`). *Would decide:* air access (G5). **Not
  adopted;** Step 3 to verify. (C 213)
- **RF-26 — The treaty's regional framework.** *Found:* rulings L526–532 (`DR-17`). **Not adopted;** after the ULM. (A 17,
  C 218)

---

## 7 · 0.6 Provisional assumptions about an unwritten parent

The parent (the Mirny subnet, and the Federation above it) has no written pass on this list. Per `01` L429–447: each
assumption is stated, findings that rest on one carry its tag (L433–435), physical constraint is preferred wherever the
choice exists (L436–438: "the ice sheet will not be retconned"), and the assumptions are registered where the parent's
eventual pass will see them (L442–443). **Physical constraints that need no assumption:** the site's climate, altitude and
ice (contract G2, L245) are the city's own and determined by physics, not by a parent (`01` L413). (A, B, C)

- **AS-1 — Language.** The national language is dominant everywhere (brief §4 item 6; canon, not provisional). The
  supporting tier is the datasheet's set (DS L26, Tier C), unverified (RF-23). *Overturned by:* a verified `DR-100`
  computation that differs. (A 1, B 101, C 201)
- **AS-2 — Currency and calendar** are supplied by the Federation and Determined (`01` L413); their form has no admitted
  line (contract REQ-3), and the pass writes no local variant and builds no finding on them. *Overturned by:* parent canon
  that gives the city its own, or makes either one Inflected. (A 2, B 102, C 202)
- **AS-3 — The human prohibition rests on a physical fact first, on law second.** The fact (a human would die there;
  physiology L379) is a physical constraint and is used as one; its legal locus, and who enforces it and how, is not
  assumed and waits for the DCI (RF-9; contract RF-7). *Overturned by:* DCI findings, or a ruling that makes the
  prohibition a local ordinance with a local author (Originated rather than physically grounded); the physical ground
  stands either way. (A 3, B 103, C 203)
- **AS-4 — Siligel arrives by shipment** (physiology L481) unless the city's own geography gives it a mining or processing
  role; nothing is assumed about which. This is the assumption that claims least: it invents no mine. *Overturned by:*
  Step 3's geology finding rock or workable sources within reach (REQ-6). (A 4, B 106, C 206)
- **AS-5 — At least one fabrication chamber is installed in the city,** because almost every city has one and the one named
  exception is another location (physiology L432; not used). *Overturned by:* canon placing none here (Q-9). (A 5, C 205;
  B holds it as RF-18 only)
- **AS-6 — Power.** A robot's charge is electric charge from the supply (brief §4 item 12), and the city's residents
  recharge overnight (physiology L334), so the demand is physical. **The physical constraint:** whatever the supply is, it
  must carry a robot-only population of 148,497 through ~131 days without sun at a mean of −54 °C (contract G2). Its source
  is not assumed (contract REQ-18). The outpost's draw on the national tower's grid (contract L403, row 22) is not extended
  to the city. *Overturned by:* an admitted line on the city's supply (REQ-6). (A 6, B 105, C 204)
- **AS-7 — The subnet supplies network position only:** membership, Hwy 37, and the chamber outpost at Mountain Pass
  Airport (contract G5, row 21). The subnet's network reaches the city ("Access type: ON", a label whose meaning no admitted
  line gives; contract L283, contract REQ-11) (A). No subnet-level culture is assumed (one-location law; the nickname is
  geographic only, `DR-13`). *Overturned by:* the label's definition, or a subnet pass whose network facts differ,
  reconciled at Gate P (`01` L445–447). (A 7, B 104, C 210)
- **AS-8 — Act 2.** At the city's height, written as an overall average, the national layer it inherits is the Act 2 layer:
  residents are of the Federation, and origin is ancestry, not identity (README L20, L26–28, L67–68). Every inheritance
  call is tagged with its Act (`01` L400–404). *Overturned by:* a developer answer to Q-3 that places the height in Act 1,
  or a finding that needs an Act 1 reading (which must then say so). (A 8, B 107, C 207)
- **AS-9 — National robot physiology is Determined for every resident,** not provisional: no respiration (physiology L9),
  overnight recharging and dreaming (L334, L456), siligel (L240–247), coolant (L273–275), clothing. Listed so that no
  finding treats it as local; how each is lived locally is Inflected and is the pass's work. *Overturned by:* nothing at
  this level; it is national canon. (A 9, B 108)
- **AS-10 — National baselines are inherited and inflected, not re-derived:** human-robot relations (physiology L377),
  leisure as a fact of life (L356–358), kinship by shared experience (L418), sex as the highest form of trust (L389–393),
  and personality, build and language set at fabrication (L420–426). *Overturned by:* a national ruling changing a
  baseline. (C 209)
- **AS-11 — The orbital exit at ~2688 is national context, never a differentiator.** The structure whose completion
  solidified a shared national identity is also the structure through which people left; that is national context, true
  everywhere, and what differentiates is how hard a given place used that exit (README L55–57). *Overturned by:* nothing at
  the frame; the orbital question is RF-22. (C 208; wording settled at the source, see Found by / confirmed by)
- **AS-12 — The national mortuary question stays open** (physiology L142–170); the pass assumes no national disposal custom.
  *Overturned by:* a national ruling. (C 211)

**No finding at this step rests on a provisional assumption,** and the spine must not (`01` L439–441) (A). A minimal parent
stub for the Mirny subnet is needed only if a spine finding comes to depend on the parent (REQ-8). Registration is the
orchestrator's (REQ-9).

---

## 8 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs | Readers |
|---|---|---|---|---|
| DD-1 | DS L3, L28–29: the city's ULM pass "has NOT started"; no Step 0 declaration exists | Contract L5–6, L12: Step −1 ran 2026-11-29; this is Step 0 | Live; the datasheet is dated (it was true when written). | A 1, B 101, C 201, C 214 |
| DD-2 | DS L3–4: the shared pointer text sits in the middle of a sentence, so the line reads "This is 📎 *Files cited…* … bibliographic/census fact only" | The pointer convention puts it at the very end of a file (`06` L441, `01` L590, run-modes L180) | A formatting defect in the datasheet; no fact is changed. | C 202 |
| DD-3 | DS L5: excluded sections, "see `Step_-1.md`" | Contract rows 75–85 (L480–490): the Step −1 datasheet's section addresses are offset by +11 against the live spec | Live: the contract's §5 dispositions. | A 7 |
| DD-4 | DS L11: the composition is described as re-resolved 2026-07-06 by heritage, with no mention of the 2026-11-02 re-ruling; it quotes a superseded single-origin wording | Census L448–452: the Sinian Federation alone in Primary, the founding wave added (`DR-85` Option A; brief §4 item 4). Census L529 agrees on the figures | Live. The figures agree; the quoted wording is not used. | B 102, C 203 |
| DD-5 | DS L12: the Census II absence is cited to census "L675, L677" | Census L562 (admitted) records the city's absence from a humans-only table; L675 and L677 are outside the admitted spans | The absence stands (contract row 26); the datasheet's addresses are unverified here (REQ-10). | A 4, B 103, C 204 |
| DD-6 | DS L14: the extent row as a 2026-09-05 snapshot: Census I 123,449; 12 km² at `@10k`; 18 km² at `@7k` | Extent L627: 148,497; 15; 21 | Live; the extent table now carries the live Census I. | A 2, B 104, C 205 |
| DD-7 | DS L14: its own arithmetic on the live figure: "148,497 ÷ 10,000 = **13.5 km²**; 148,497 ÷ 7,000 = **19.3 km²**" | By hand: 148,497 ÷ 10,000 = 14.85; 148,497 ÷ 7,000 = 21.21 (extent L627 rounds to 15 and 21). The datasheet's figures are 135,226 ÷ 10,000 = 13.52 and 135,226 ÷ 7,000 = 19.32, where 135,226 = 123,449 + 11,777, the total after the first redistribution (census L529) | Live; the datasheet's arithmetic used the intermediate total and labeled it 148,497. Q-10. | A 3, B 105, C 206 |
| DD-8 | DS L14: cites the density band at extent L84, the live-census note at L631, and other lines at L249, L578, L587 | All outside the admitted spans | Unverified here (REQ-11). | A 9, C 207 |
| DD-9 | DS L15: names the real station and its operator as the "real-world basis" | `DR-19`, rulings L552: a station's builder or operator is a coordinate only, never a cause, identity, founder or tie (contract L44) | Live; only the coordinates are used, and they match contract L44. The operator is not reproduced. | A 8, C 208 |
| DD-10 | DS L16: the era, from a quick-reference sheet not on this list | README L1; timeline L1: 2564–2812 | Agrees. | C 209 |
| DD-11 | DS L17: the subnet, with its nickname | `DR-13`, rulings L477–480: the nickname is geographic only | Agrees; the nickname is not reproduced. | C 210 |
| DD-12 | DS L20: the altitude-and-cold combination is "harmless to a robot" | Physiology L379 (robots are unaffected by the combination that would kill a human) and L9 (no respiration), but also L11–16, L489–491, L497–507 (cold costs capacity and siligel, and can probably kill) | Live. "Harmless" holds only in the sense that the combination is not lethal to a robot the way it is to a human; it does not hold against the file's cold costs. | B 106 (A, C in Round 3) |
| DD-13 | DS L21: the human-presence rule, corroborated by a quick-reference sheet | Physiology L379, L408 (the file itself) | Live; the content agrees. | A 6, C 211 |
| DD-14 | DS L25: the record-period annual mean "−53.9"; "every full year 1991–2025" beside "21–21 years per month" | The datasheet's own twelve monthly means sum to −647.5 and average −53.96, which rounds to −54.0 (by hand); the spec's mean is −54 °C (contract L138, L245, L330) | Not a contradiction of substance; the datasheet gives no averaging basis for −53.9, and its year-count wording is internally unclear. The spec's figure, through the contract, governs. | A 5, B 107, C 212 |
| DD-15 | DS L26: the language supporting tier, set 2026-11-03 | Contract REQ-2 (L531): to be computed at Step 0; the datasheet's sources are not on this list | Unverified here (RF-23; REQ-5). | C 213 (A AS-1, B REQ 104) |

*Rows that match the live sources* (A): DS L11 (Census I figures) against census L529; DS L17–19 (subnet, access type,
population field) against contract L46, L283, L286; DS L22 (repository scope) against Repo_Scope L5–18, L23.

---

## 9 · Reserved findings, requests and questions for the developer

**Reserved findings:** RF-1 to RF-26, in section 0.5. The contract's RF-1 to RF-24 carry forward.

### Requests (REQ)

- **REQ-1 — To the orchestrator: the Founding Register is cited as "entry 5" in brief §2.** Entry 5 on this list is the
  robot physiology file, and the Register is not on the list. *Holds back:* read-order item 4's own primary read; it rests
  on the contract's copy of the Register's row. *Did instead:* founders taken from brief §4 items 1 and 4 and the contract
  (L46, L247, L467) only. *Sensitivity:* founders come only from the Register, so a changed row would matter. Add the
  Register's row to the next list. (A 2, B 101, C 201)
- **REQ-2 — To the orchestrator: rulings that brief §4 marks "on your list" are not on it.** `DR-24` to `DR-26`, `DR-34`
  (L780), `DR-94` (L1612), `DR-100`, `DR-144` and `DR-146` sit outside entry 12's five spans; only `DR-12` and `DR-16` are
  inside. *Holds back:* nothing at Step 0; they were used only as the brief states them. *Sensitivity:* a later reader may
  believe they were read. Add the spans, or reword the brief. (A 1, B 102, C 202)
- **REQ-3 — The census Section B header over L529.** The column reading (humans / robots / total) is read from the row and
  its "H / R" note. *Holds back:* nothing; the reading agrees with the contract (L45). *Sensitivity:* low. (A 4, C 208)
- **REQ-4 — The companion cold-physiology file** (`Robot_Cold_Physiology.md`, cited at physiology L11–16). *Holds back:*
  Phase 1 (capability) and every hazard finding (RF-15). *Did instead:* used only what the main file states; wrote no
  threshold. *Sensitivity:* high for a city at −54 °C. (A 3, B 107, C 203)
- **REQ-5 — The language-set sources** (the two research-log files DS L26 cites) **and the spec's per-nation rows
  (L54–77)**, to compute or verify the supporting tier before Phase 2 relies on it (contract REQ-2). *Holds back:* Phase 2.
  *Did instead:* nothing computed; the boundary is recorded (RF-23). *Sensitivity:* moderate; one group's membership turns
  on the mapping. (B 104, C 204)
- **REQ-6 — The city's supply: power and siligel.** Carries contract REQ-18, with physiology L478–482 (each city's place in
  the siligel chain is its own question), and Step 3's research on the ice thickness under the dome and any exposed rock
  within reach. *Holds back:* AS-4, AS-6, RF-17. *Sensitivity:* high; a robot-only city at −54 °C stands on its supply.
  (B 108, C 209; A G0 6)
- **REQ-7 — To the orchestrator: apply contract REQ-1.** End the rulings span 386–417 at L413 in later briefs; this brief
  still carries the symbol token at L415, and so puts a symbol before every reader ahead of Phase 10. (A 7, B 103, C 205)
- **REQ-8 — A minimal parent stub for the Mirny subnet** (`01` L439–443), if any spine finding comes to depend on the
  parent (currency, calendar, law, power). *Holds back:* nothing yet. (A 5)
- **REQ-9 — Register the provisional assumptions** AS-1 to AS-12 where the subnet's and the nation's eventual passes will
  see them (`01` L442–443); the orchestrator holds where that register is. *Holds back:* Gate P later. (B 109, C 206)
- **REQ-10 — The census context of L562 and the datasheet's L675 and L677.** Which table L562 sits in (its header is
  outside the admitted span). *Holds back:* stating whether the city's one-snapshot condition is structural (a humans-only
  table) or a missing figure. *Did instead:* recorded "one snapshot only". (B 105)
- **REQ-11 — The extent file's density basis:** the 7,000–10,000/km² band the datasheet cites at extent L84, and the
  "different question" that follows L540. *Holds back:* stating which density the band uses, and its basis; no admitted line
  states it (Round 3, all three). *Did instead:* gave both columns' divisions. (A 6, B 106; C's datasheet row 207; DD-8)
- **REQ-12 — A definition of the extent band.** `01` §2.1 defines bands by population only, with no area thresholds.
  *Did instead:* set the extent band equal to the population band, by construction (declaration line 4; Q-2). (C 207)
- **Carried open from the contract** (B): contract REQ-3 to REQ-7, REQ-9 to REQ-16 and REQ-18 (contract L532–547); contract
  REQ-2 partly answered (G0-6); contract REQ-8 partly answered (G0-5); contract REQ-17 resolved (G0-4).

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.** The orchestrator files them.

- **Q-1 — Does Kunlun carry the `Restricted` modifier?** The contract wrote "Modifiers: none" (contract L113) without
  weighing it. `01` L138's three questions fit the protective human prohibition: who may not enter (humans, settled; physiology
  L379), who decides (law, after the DCI), and what exclusion costs the excluded (open, RF-11). **Recommended answer
  (PROVISIONAL):** yes, `Settlement + Restricted`, on the protective prohibition alone; the "sacred" half of the modifier is
  not invoked until faith's stage; the second question waits for the DCI and the third is live material for the relations
  phases. The contract's "none" would then be amended. *(All three readers; Round 3 (c) from A, B and C. Sources: A Q 1,
  B Q 101, C Q-201.)*
- **Q-2 — How is the extent band declared for an inland city whose extent is derived from its population?** **Recommended
  answer (PROVISIONAL):** declare it equal to the population band, "by construction", and say so, because the required area
  is population ÷ an assumed density (extent L529–534); claim no divergence finding until a site footprint exists that does
  not come from dividing the population by a density (a measured footprint waits for the deferred decomposition, `DR-4`).
  `01` §2 could add one line saying so (REQ-12). *(A Q 3, B Q 104, C Q-202.)*
- **Q-3 — Which Act is the city's height in?** **Recommended answer (PROVISIONAL):** Act 2. The era is mostly Act 2 (README
  L26), and the height is written as an overall average; origin is ancestry, not identity, for robots as for humans
  (README L20; physiology L191–230). The orbital relay is consistent with an Act 2 height but does not by itself prove one
  (Q-4). Tag every inheritance call "as of Act 2" (`01` L400–404), and leave a founding cohort that spans both Acts (RF-4)
  to the histories. *(A Q 2, B Q 102; Round 3 (c) from B, and (c) from C on the reasoning.)*
- **Q-4 — The "Pre-Orbital" Census I and the orbital relay.** Census L17 labels Census I "Pre-Orbital"; README L49–53 puts
  the Census I → II boundary at ~2688, with the orbital tier's opening; the city relays to orbital structures (contract G3,
  L246). **Recommended answer (PROVISIONAL):** as the contract recommended (contract Q-2): one document at the city's
  height, as an overall average, with the orbital relay in frame. Census I fixes the size the city must hold, as a design
  maximum, not a date (`DR-4`, rulings L216–218), so "Pre-Orbital" names the census, not the pass, and the pass gives its
  height no year. If orbital structures existed only after the tier opened, say so, and the relay becomes a later-height
  feature inside the same document. *(B Q 103, C Q-203; A Q 2 in part.)*
- **Q-5 — Should the contract's hazard wording be corrected?** **Recommended answer (PROVISIONAL):** yes. Replace "never
  residents' bodies" (contract L142, L560) with: altitude never binds a resident's body; cold binds it as preparation
  (dress), as energy cost (siligel) and as a threshold hazard, never as a gate (physiology L9, L18–23, L40–57, L489–491,
  L497–507). Read "a robot is unaffected" (spec L91 via the contract; physiology L379) as "not endangered by the altitude,
  and not barred by the cold", with real costs to capacity, recharging, materials and siligel. A robot left in the cold can
  die; never write how or below what temperature (L506–507). Correct DS L20's "harmless to a robot" to match (DD-12). *(A
  Q 4, C Q-210; B in Round 3, (a).)*
- **Q-6 — Which language group is the city's largest, and is the fifth group in its supporting tier?** **Recommended answer
  (PROVISIONAL):** compute on range mid-points, as DS L26 does: the largest group is at 18.4, the overlapping group at
  17.95, and the fifth group at 7.3, 11.1 points below, inside the 12-point line. Record that at the overlapping group's
  upper end (20.8) the fifth group would fall out (13.5 points), with the cutoff at 19.3, and verify the nation-to-language
  mapping (recalled, not verified, by DS L26's own note) before Phase 2 relies on it (REQ-5). The groups are named at DS
  L26. *(C Q-209; B REQ 104.)*
- **Q-7 — The census file's stale text.** L452 gives 123,449 and 19 nations; L529 and L562 say "19-nation"; the table holds
  24 rows and the row 148,497. **Recommended answer (PROVISIONAL):** update all three passages at the next census edit
  (148,497; 24 rows), alongside the spec's (contract Q-19). The table rows govern meanwhile. *(A Q 5, B Q 106, C Q-206.)*
- **Q-8 — Runbook L2467's "five files".** **Recommended answer (PROVISIONAL):** amend to three files (`00b`, `00d`, `00f`),
  since `DR-14` removed two (G0-38). *(C Q-205; confirmed in Round 3 by A and B.)*
- **Q-9 — Does Kunlun hold a fabrication chamber?** **Recommended answer (PROVISIONAL):** yes, by physiology L432 (almost
  every city has one; the one named exception is another location: not used). Confirm, because a robot-only city's renewal
  rests on it. Meanwhile it is written both as an assumption (AS-5) and as a reserved finding (RF-18). *(C Q-208; Round 3
  (c) from A and C.)*
- **Q-10 — The datasheet's extent arithmetic (DS L14).** **Recommended answer (PROVISIONAL):** correct DS L14 to 14.85 km²
  and 21.21 km² (or 15 and 21, as extent L627 rounds them), and relabel the 2026-09-05 snapshot figures as history; nothing
  rests on 13.5 or 19.3. *(A Q 6, B Q 105, C Q-207.)*
- **Q-11 — The brief's two reference slips** ("the Founding Register (entry 5)" in §2, and several rulings "on your list" in
  §4). **Recommended answer (PROVISIONAL):** correct the next brief to match its own list, or add the spans (REQ-1, REQ-2);
  the orchestrator has recorded the slip as its own (process note 1). Nothing in this frame rests on a line not read,
  except through brief §4's orchestrator-verified statements and the contract. *(C Q-204; A REQ 1–2, B REQ 101–102.)*
- **Q-12 — Does a treaty's title that carries a place name count as naming another location?** Reader C's timeline PROOF
  quoted the treaty's title; reader A avoided it; brief §4 item 13 uses it. **Recommended answer (PROVISIONAL):** no; the
  treaty's title may be written as it stands in the listed timeline (the Falkland Treaty), because it names an agreement,
  characterizes no place, and carries nothing about another location into the pass. *(Round 3 (c) from A.)*

---

## 10 · Found by / confirmed by — every single-reader find

Each item below was found by one reader in Round 1 and is written under union. "Confirmed by" names the Round 3 reply that
located the same passage or accepted the find; where none is named, the find sits inside every reader's admitted range and
was not contradicted (all six verdicts CONSISTENT).

| Item | Find | Found by | Confirmed by |
|---|---|---|---|
| Declaration line 4 | The extent check "only has teeth where there is a coastline" (extent L534) | B | C (Round 3) |
| Declaration line 5 | Not Resettled: a real station's people are never the first population (`01` L137, L295) | A | C (Round 3, q) |
| Declaration line 6 | No countdown framing: the war and the tower's loss are outside the frame (`01` L375–378) | C | — |
| Declaration line 7 | The subnet's own pass, if any, is another location's conclusion and closed (run-modes L99–109) | B | — |
| Declaration line 8 | The per-category Uniform / Patterned / Delegated declaration waits with the decomposition (`01` L543–550) | A | C (Round 3, g) |
| Declaration line 11 | The WARM run keeps the circularity rule, all seventeen gates and LAW 0 (run-modes L167–175) | B | — |
| Declaration line 11 | A WARM run gives up the independence evidence class (run-modes L57, L158); `06` still applies (L91–93) | C | — |
| Declaration line 12 | Composition stated flatly as stock in the frame (census L446–450; README L69–70) | A | — |
| Typicality, property 4 | Three sides of one property: no human general population (A); every resident under the national robot universals (B); a restricted settlement in a nation founded on robot-human bonds (C) | A, B, C, one side each | C (Round 3, c: merge as union); A, B (Round 3: same substance) |
| Typicality, dependencies | Household, partnership and kinship findings (physiology L418); the extent cannot diverge | C | — |
| Typicality, transfer rule | Summit findings transfer only to an equally high, cold and calm site; robot-only findings do not transfer to a mixed city | B | C (Round 3, d) |
| G0-12 | Contract Q-18 (the launching community's name) still open | A | B (Round 3) |
| G0-14 | Brief §4 against list entry 12, as a Gate 0 row | A | B, C (same point in their requests) |
| G0-16 | Cold discomfort resolved within the physiology file (L59–60 against L446–448) | A | C (Round 3, e) |
| G0-21 | The chamber questions at physiology L436 still open | B | — |
| G0-22 | The physiology file's "see Rulings of 2026-11-15" pointers each have their section | B | C (Round 3, e) |
| G0-31 | `DR-11a` follow-ons open, not checkable | A | — |
| G0-32 | `DR-4`'s suspended obligations in force | A | — |
| G0-33 | `DR-14`'s Step 0.2 follow-on resolved at runbook L2479–2483 | C | A, B (Round 3) |
| G0-36 | The run-modes Gate 6 annotation is consistent | C | B (Round 3) |
| G0-37 | Runbook L2464–2466 resolved at L2476–2478 | A | B, C (Round 3) |
| G0-38 | Runbook L2467's "five files" is stale | C | A, B (Round 3) |
| G0-39 | Runbook 0.2 consistent by `DR-14`'s split | B | — |
| G0-40 | The runbook's six-item restatement drops run-modes L83's two qualifiers | C | A, B (Round 3) |
| G0-41 | The `06` check was run before Step 0.2 | B | — |
| G0-42 | The own-eras and nearest-analog substitutes are consistently not run in-pass | A | — |
| G0-43 | `06` L55–56's manifest obligation applies only at Step 10 | B | C (Round 3, e) |
| G0-47 | README L19: Act 1's end is a hazy range | A | — |
| G0-48 | Timeline L47–61: the tower date at ~2688 ±~20 years | A | B (Round 3) |
| RF-7 (part) | Smoking, coolant and glitch-coolant as national institutions with local variation (physiology L273–325) | C | B (Round 3) |
| RF-8 | Courtship varies by city (physiology L393) | C | A, B (Round 3) |
| RF-11 | What exclusion costs the excluded, as its own reserved finding | C | B (Round 3) |
| RF-25 | The real-site skiway at DS L24, as a Step 3 lead | C | A (Round 3, provided it stays inherited infrastructure only), B (Round 3) |
| AS-6 (part) | The power assumption built on a physical constraint (~131 sunless days at −54 °C) | B | A, C (Round 3) |
| AS-7 (part) | "Access type: ON" as a network assumption whose label is undefined | A | B, C (Round 3) |
| AS-10 | National baselines inherited and inflected, not re-derived | C | — |
| AS-11 | The orbital exit is national context, never a differentiator (README L55–57). **Wording settled at the source:** C's line spoke of "the parent's tower-regulated grid and the orbital tier"; README L55–57 speaks of the structure through which people left, and says what differentiates is how hard a place used that exit, so it is written as the source states it | C | A, B (Round 3) |
| AS-12 | The national mortuary question stays open as an assumption | C | — |
| DD-2 | The datasheet's pointer text sits mid-sentence at DS L3–4 | C | A, B (Round 3) |
| DD-3 | DS L5's pointer to `Step_-1.md`, whose addresses are offset by +11 | A | C (Round 3, n) |
| DD-10 | DS L16's era agrees | C | — |
| DD-11 | DS L17's subnet nickname agrees and is not reproduced | C | — |
| DD-12 | DS L20's "harmless to a robot" is a difference, not a match | B | A, C (Round 3, a) |
| REQ-8 | A minimal parent stub, if the spine comes to depend on the parent | A | — |
| REQ-10 | The census context of L562 and the datasheet's L675, L677 | B | — |
| REQ-12 | A definition of the extent band | C | A (its Q 3 asks for the same line in `01` §2) |
| Q-8 | The runbook's stale "five files" put to the developer | C | A, B (Round 3) |
| Q-12 | Whether a treaty's title names a location | A (Round 3) | — |

---

## 11 · Splits settled

| # | Point | A | B | C | View written | Reason |
|---|---|---|---|---|---|---|
| SP-1 | The Type line's form | "Settlement + (PROPOSED, not adopted: Restricted)" | "Settlement + Restricted (PROPOSED)" | "Settlement + Restricted" | "Settlement + (none declared)", with Restricted PROPOSED, not adopted (Q-1) | The contract still says "Modifiers: none" (contract L113, opened). A's form claims least; B and C both accepted it for the merge in Round 3. The modifier itself is a developer question (all three, (c)). |
| SP-2 | The Restricted modifier's third question: whom exclusion costs | "bears only on visitors" | also the humans bonded to residents (physiology L87–89) | also the humans bound to residents, and residents themselves | Open; not answered at Step 0; both candidate bearings named, neither adopted (RF-11) | Opened physiology L84–91: L88–89 says the nation was founded by sorting people according to whom they loved. It does not say that any resident here has a human partner, or what the prohibition costs anyone. A's "only" and B's and C's widening both claim more than the line gives; the narrowest reading leaves the question open. |
| SP-3 | Whether the orbital relay places the height after ~2688 | yes: it places the height on the Act 2 side | yes: at or after the orbital tier's opening | conditional: no admitted line says orbital structures came only after the tier opened | Conditional (declaration line 6; Q-4); Act 2 rests on README L26 and the height as an overall average (Q-3) | Opened README L49–53 and contract L49: ~2688 is the opening of the orbital tier, and the city's function is a relay to orbital structures; neither line dates the structures. C's reading claims least. Round 3: (c) from B and C. |
| SP-4 | The fabrication chamber: an assumption, or a reserved finding only | AS (PA 5) and RF | RF only (RF 114) | AS (PA-205) and RF, with a question | Both: AS-5 and RF-18, with Q-9 | B accepted the assumption form in Round 3 ("a provisional assumption is provisional by definition"); A and C marked it (c), so it goes to the developer. |
| SP-5 | DS L20's "harmless to a robot": a match or a difference | listed DS L20 as matching | a difference | listed as matching | A difference (DD-12) | Opened physiology L375–380 and DS L20: L379 says robots are "unaffected" by the combination that would kill a human, so DS L20 matches that line; but the same file's L11–16, L489–491 and L497–507 give cold real costs. In Round 3 A and C both accepted B's row ((a)). |
| SP-6 | Which rulings the brief calls "on your list" | includes `DR-145` | `DR-24`–`26`, `DR-34`, `DR-94`, `DR-100`, `DR-144`, `DR-146` | includes `DR-28` | B's list | Brief §4 item 11 gives `DR-145` item 1 with its own source line (:2081) and does not call it on the list; brief §4 never names `DR-28`. |
| SP-7 | Naming the language groups in the text | not named | not named (several language names are also demonyms) | named, from DS L26 | Not named: "the largest group", "the overlapping group", "the fifth group", with "named at DS L26" | The orchestrator allows a language name only where a listed source names it and the readers carried it; DS L26 does name them, but the set is unverified and naming them adds nothing the positional form loses. The form that claims least is written. |
| SP-8 | The total behind DS L14's 13.5 and 19.3 | about 135,200 (123,449 + 11,777) | 135,226 | about 135,000 | 135,226 (DD-7) | 135,226 ÷ 10,000 = 13.52 and ÷ 7,000 = 19.32, from census L529 (opened). C accepted it in Round 3. |
| SP-9 | The source of the "Pre-Orbital" label | contract L291 | census L17 | census L17 | Census L17 | Opened census L14–23: L17 reads "Population Figures, Pre-Orbital — **Census I**". The primary source governs; A accepted it in Round 3. |
| SP-10 | The assumption about the human prohibition | its legal locus not assumed | physical ground first; enforcement after the DCI | physical ground first; Originated only if a ruling makes it a local ordinance | Physical ground first; legal locus and enforcement not assumed (AS-3) | No contradiction in substance: B's and C's form includes A's. `01` L436–438 prefers physical constraint. C noted in Round 3 that it is compatible with A. |
| SP-11 | The power assumption | source not assumed | the physical constraint: the supply must carry the city through ~131 sunless days at −54 °C | the demand assumed; the source not | B's form, which also assumes no source (AS-6) | B's line states a constraint without choosing a kind of supply, so it adds to A and C without contradicting them; A and C accepted it in Round 3 ((a)). |
| SP-12 | The declaration block's "If COLD" line | omitted | "not applicable" | "not applicable" | "not applicable" | Opened run-modes L136–141: the §5 format carries the line; the block follows that format. |
| SP-13 | Physiology L379's "this closes" claim against the spec | the claim holds in canon; the spec has not caught up | consistent: the contract excluded L158 as superseded | — | The claim holds in canon, and the spec's residue lines are already dispositioned by the contract (G0-15) | Both readings stand on the contract's §5 dispositions; written together, they claim nothing either reader denied. |

---

*The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
