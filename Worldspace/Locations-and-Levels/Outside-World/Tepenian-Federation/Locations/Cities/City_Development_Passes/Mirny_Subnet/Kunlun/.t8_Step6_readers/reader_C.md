# Kunlun — ULM Step 6, differentiate (WRITE-ONLY) — T8 Round 1, reader C (items from 201)

## 0 · Reading log
- (started) brief read in full. List file read: 17 entries (matches the brief's count; the brief and the list agree on every entry and span).
- E1 `Datasheets/Step_6.md` FULL, wc 31. first L1 "# Kunlun — Datasheet · Step 6"; middle L16 "> | 1 | Capability shape"; last L31 "own fresh output, not namable". Ten sections + columns at L16–L25.
- E2 `Differentiation_Instrument_Quick_Reference.md` FULL, wc 167. first L1 "# Differentiation Instrument — Quick"; middle L84 "4. **After completing a location"; last L167 "  corpus is 38 cities". Lines used: L106–L114 (III.4), L135, L149–L151, L155.
- E3 `00_RUNBOOK.md` 2897–2935 (39 lines). first 2897 "# Step 6 — Differentiate"; middle 2916 ">" (bare quote marker); last 2935 blank (sed-checked).
- E4 `04_QA_Gates…` 454–529 (76 lines). first 454 "## III.0 ⚠"; middle 491 "   next pass; **write the comparison"; last 529 blank (sed-checked).
- E5 `02_Generators…` 425–636 (212 lines). first 425 "# 4. Shapes — reading"; middle 530 ">" (bare quote marker); last 636 blank (sed-checked). Used: §4 shape table L460–469, §4.1 address L497–552, §5.3 L610–625.
- E6 `02_Spine.md` 1–23, 89, 95–500 (23+1+406 = 430). first L1 "# Kunlun — ULM Step 2: the spine"; middle pos 215 = L285 "  thing that can be cut without"; last L500 blank (sed-checked). Used: rows 51–52 (shape W/F), row 62 (address count), row 64 (named axis), §2 table L256–261, CF-1 to CF-9.
- E7 `03_Research.md` 1–471 (471). first L1 "# Kunlun — ULM Step 3: Research"; middle L236 "| 120 | Natural cold used"; last L471 "B7 HF-1 to HF-5. (C)" (sed-checked). Used: §1 rows 1–49 (comparables), §4.1 divergences rows 86–106, §8 rows 223–264.
- E8 `04_Phase_02` 82,142–169,173–207,239,282–296 (1+28+35+1+15 = 80). first L82 "(L244) deferred to Phase 10"; middle pos 40 = L183 "| 66 | **Born here (made here)**"; last L296 "B "launched core, pulled arrivals"". Used: rows 62–74 (modes, mix), row 107 (axis, PROVISIONAL, Phase 2 Q-21).
- E9 `04_Phase_03` 81,96,302–315,340–362,394,408 (1+1+14+23+1+1 = 41). first L81 "- **G1** (L244): deferred"; middle pos 21 = L344 "| 151 | **General-population discipline"; last L408 "| Q-2 | The concept-art folder". Used: rows 130–139 (worst point), 151, 158. **Phase 3's own differentiation-axis row is not inside these spans** (Q-202; REQ-201).
- E10 `04_Phase_04` 84,179–187,352–357 (1+9+6 = 16). first L84 "**G1** symbol pair (L244)"; middle pos 8 = L185 "| 78 | **What the day is made of"; last L357 "| 179 | **Peer-free test". Used: row 178 (axis, PROVISIONAL, Phase 4 Q-18), rows 77–80.
- E11 `04_Phase_05` 64,105,126–147,277–307,311–316,374 (1+1+22+31+6+1 = 62). first L64 "**Generators used:** **G5**"; middle pos 31 = L283 "| 79 | **Heat through ~131 sunless days**"; last L374 "| 135 | **Phase 10** | Places to name". Used: row 101 (axis, PROVISIONAL, Phase 5 Q-10), rows 1–13, 79–100.
- E12 `04_Phase_06` 90,97,157–196,257–272,291–299,314–319,390,528 (1+1+40+16+9+6+1+1 = 75). first L90 "| 3 | Spine (25) | L494"; middle pos 38 = L192 "| 38 | **A DEBT, undiscussed"; last L528 "| 47 | Spine L494's row targets". Used: row 40, rows 70–79, rows 90–94, row 99 (axis, PROVISIONAL, Phase 6 Q-22).
- E13 `04_Phase_07` 100,164,251–310,312–328,330–344,366–380,446 (1+1+60+17+15+15+1 = 110). first L100 "| S-4 | spine | L494"; middle pos 55 = L303 "| 52 | **Human presence is forbidden"; last L446 "| 136 | **Phase 10** | Places to name". Used: rows 43–51, 60, 73, 79, 94 (axis, PROVISIONAL, Phase 7 Q-21).
- E14 `04_Phase_08` 82,85,89–90,98,178–287,313–334,415 (1+1+2+1+110+22+1 = 138). first L82 "deferred to Phase 10 (L244"; middle pos 69 = L241 "| 46e | Arc and signal"; last L415 "| 130 | **Phase 10** | Places and things". Used: rows 18–20, 54–56, 72–79, 92 (axis, PROVISIONAL, Phase 8 Q-16).
- E15 `04_Phase_09` 77,127,129,149,153,163–172,244–270,354–376,424 (5×1+10+27+23+1 = 66). first L77 "inspiration (L250), carried from Step 3"; middle pos 33 = L261 "| 64 | **Residents and the launch neighbor's staff**"; last L424 "| 97 | **Phase 10** | Places, populations". Used: row 1 (lens), row 54, row 74 (axis, PROVISIONAL, Phase 9 Q-10).
- E16 `04_Phase_10` 1,5,30,127,129,132,134–135,142,146–147,162,269,274–610,726,728–733,800,880 (13 + 337 + 1 + 6 + 1 + 1 = 359). first L1 "# Kunlun — ULM Step 4, Phase 10"; middle pos 180 = L440 "| 249 | darkening shutters for rest"; last L880 "| 543 | Phase 10 is mandatory". **Self-correction:** I first printed the thirteen short-span lines (L1–L269) with `sed -n 'Np'`, which the brief allows only for a count or a positional check; I then re-read each of those spans with Read, one Read per span, and work only from the Read. Used: row 493 (axis, PROVISIONAL, Phase 10 Q-8). L269 and L800 carry a symbol cell: not used or reproduced here.
- E17 `05_Reconciliation.md` FULL, wc 1069. first L1 "# Kunlun — ULM Step 5, Stage A"; middle L535 "| RF-10 | The axis's free half" (sed-checked; my first count put RF-11 there, corrected before writing); last L1069 "| 27 | Out-of-frame line lists". Used: SA §1 rows 1–98, §2 rows 1–29 (row 23: two roots), §3 row 2, §7, Q-6; Stage B §6, row 45, row 68, HF 162.
- Sheet-validation openings: every cited source line I checked lies inside E3 (runbook 2897–2935) or E4 (`04` 454–529), already open; no other file opened. PROOF fields compared read-only against the sources before hand-back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Kunlun/Datasheets/Step_6.md` | FULL (31), read first | ✅ OPENED |
| 2 | `Corpus_Reference_Sheets/Differentiation_Instrument_Quick_Reference.md` | FULL (167), read second | ✅ OPENED |
| 3 | `00_RUNBOOK.md` | 2897–2935 (39) | ✅ OPENED |
| 4 | `04_QA_Gates_and_Differentiation.md` | 454–529 (76) | ✅ OPENED |
| 5 | `02_Generators_Capability_and_Symbols.md` | 425–636 (212) | ✅ OPENED |
| 6 | `Kunlun/02_Spine.md` | 1–23, 89, 95–500 (430) | ✅ OPENED |
| 7 | `Kunlun/03_Research.md` | 1–471 (471) | ✅ OPENED |
| 8 | `Kunlun/04_Phase_02_Composition_and_Arrival.md` | 82, 142–169, 173–207, 239, 282–296 (80) | ✅ OPENED |
| 9 | `Kunlun/04_Phase_03_Surface_and_Texture.md` | 81, 96, 302–315, 340–362, 394, 408 (41) | ✅ OPENED |
| 10 | `Kunlun/04_Phase_04_Ordinary_Life.md` | 84, 179–187, 352–357 (16) | ✅ OPENED |
| 11 | `Kunlun/04_Phase_05_Relation_and_Geometry.md` | 64, 105, 126–147, 277–307, 311–316, 374 (62) | ✅ OPENED |
| 12 | `Kunlun/04_Phase_06_Meaning.md` | 90, 97, 157–196, 257–272, 291–299, 314–319, 390, 528 (75) | ✅ OPENED |
| 13 | `Kunlun/04_Phase_07_Order.md` | 100, 164, 251–310, 312–328, 330–344, 366–380, 446 (110) | ✅ OPENED |
| 14 | `Kunlun/04_Phase_08_Making.md` | 82, 85, 89–90, 98, 178–287, 313–334, 415 (138) | ✅ OPENED |
| 15 | `Kunlun/04_Phase_09_Populations.md` | 77, 127, 129, 149, 153, 163–172, 244–270, 354–376, 424 (66) | ✅ OPENED |
| 16 | `Kunlun/04_Phase_10_Catalog.md` | 1, 5, 30, 127, 129, 132, 134–135, 142, 146–147, 162, 269, 274–610, 726, 728–733, 800, 880 (359) | ✅ OPENED |
| 17 | `Kunlun/05_Reconciliation.md` | FULL (1069; Stage A and Stage B) | ✅ OPENED |

**Not opened:** the city differentiation table, any other location's file, the culture, robot-culture, personality, megasheet and vision files, the symbol files, `Test_Runs/`, the memory folder, the graph output. No web research.

**Where the datasheet (entry 1) differs from a live source** (the live source governs):

| # | Datasheet line | Live line | Difference |
|--:|---|---|---|
| 201 | L6: "In-run: III.4's four substitutes are the ordinary path." | `04` L525–526; runbook L2914 | Live: run substitutes 3 and 4 only; record 1 as deferred to after the pass; do not run 2. The datasheet is dated (Q-201) |
| 202 | L30–31: the axis "not namable until Step 4's phases are written" | Phases 2–10 and Step 5 now exist | Dated only; no correction needed for this step's use |

**Sheet validation** (`Differentiation_Instrument_Quick_Reference.md`, every line I use):

| # | Sheet line | Cited source, line | Result |
|--:|---|---|---|
| 203 | L106 (substitute 1 deferred) | `04` L518 | MATCHES |
| 204 | L107–108 (substitute 2 not run) | `04` L519–520 | MATCHES |
| 205 | L109 (substitute 3) | `04` L521 | MATCHES |
| 206 | L110–111 (substitute 4) | `04` L522–523 | MATCHES |
| 207 | L113–114 (say so in the pass; 3 and 4 only) | `04` L525–526 | MATCHES |
| 208 | L42–L84 (III.0 to III.2) | `04` L454–496 | MATCHES (word for word; offset 412 lines throughout) |
| 209 | L4, "Part III (L423–L526; Part IV begins at L530)" | `04` L423–453, L530 | NOT CHECKABLE: outside my admitted span (454–529); the part inside it matches |
| 210 | L5, "§Step 6 (L2897–L2934; Step 7 begins at L2936)" | runbook L2897–2934 | MATCHES for L2897–2934 (sheet L118–155); L2936 NOT CHECKABLE (outside span); L2935 is blank, consistent |
| 211 | L135 (the substitutes row) | runbook L2914 | MATCHES |
| 212 | L149–151 (cells hold the axis; keep the narrowest cell) | runbook L2928–2930 | MATCHES |
| 213 | L155 (write the row blind) | runbook L2934 | MATCHES |
| 214 | L108, L114, L135: `Run_Modes_Warm_and_Cold.md` L127 | — | NOT CHECKABLE: the sheet gives no path, and the file is not on this list |
| 215 | L106, L108, L114: `DR-142` item 2 | — | NOT CHECKABLE: the sheet gives no line in the rulings log (not opened) |
| 216 | L161 (city table one ROW per city), citing runbook L3012–3014 | runbook L3012–3014 | NOT CHECKABLE at the cited lines (outside span); the same rule stands in span at runbook L2915 ("the city table holds one row per city") |
| 217 | L166 ("The 37 cities" is the source's wording) | runbook L2924 | MATCHES (the source says "The 37 cities") |

## 1 · The no-sibling statement (`04` III.4)

**218 ·** This pass ran with **no sibling read**: no other location's row, file or pass was opened at any step of this unit, and the
table was never opened (`04` L485–486; runbook L2911). **Nothing pushed back on Kunlun from outside it, so the pass is at elevated risk of
reading like the author's defaults** (`04` L525). Substitutes 3 and 4 were run below; substitute 1 is deferred; substitute 2 is not run.

The findings I judge most exposed, and why:

| # | Finding | Why it is exposed to the defaults |
|--:|---|---|
| 219 | **The phase axes converge on one property.** Eight of ten phase axes rest on CF-1 (the cold keeps; the keepers cost); Phases 2 and 5 rest on the lethal edge (SA §2 row 23) | A city whose every category answers to one idea is the shape a single strong image produces. Nothing in-run tests whether the cold is doing the work of eight categories or only naming them. The terminal check should (RF-201) |
| 220 | **The sealed town on a store** (P3 row 136; P9 lens row 1; P10 row 494) | The wintering station on its laid-in store is the stock picture of a polar outpost. Its warmth half is open (P5 Q-3; SA §2 row 1): if heat is delivered by grid, the picture is a default, not a finding |
| 221 | **The warm charging hour and the clock-kept night** (P4 row 178; P7 row 94) | The hearth that everyone gathers at is a default for any cold place. The night is open at the general-population scale (SA §1 row 30), and an out-of-frame vision line contradicts it (Stage B row 45, Q-1) |
| 222 | **Keeping as meaning** (P6 rows 40, 99) | An observatory or archive town read as a place of devotion to the record is a familiar frame. P6 guards it (never promoted into a creed, row 40), but the guard is the pass's own |
| 223 | **The lethal edge's absence leg** (SA §7) | "No living human of any kind inside the edge" rests on an absence; Stage B found it silent, not proven, at the visitor scale (Stage B §1) |

## 2 · Substitute 3: real-world comparables, with the divergence stated

*Only comparables the pass researched (Step 3, entry 7). Each is a source, never a specification (Step 3 L18). Places are written by role.*

| # | Axis | Comparable the pass researched (Step 3 row) | Where Kunlun departs, and why |
|--:|---|---|---|
| 224 | **Spine (row 64): the cold keeps what lies still for nothing; the keepers cost** | Natural cold as a store with no machinery: a snow cave holding ice cores near −52 °C; ice cellars (rows 55, 120, counted once with G2); kept seed still ages (row 37); only dry, orthodox seed keeps frozen (row 38) | The comparables are station-scale and keep a few things; Kunlun is a city of 148,497 keeping its holdings beside itself (row 104). Its free half narrows to dry matter at rest below the surface (SA §1 row 17); genebank set points do not carry: its buried cold is about −58 °C without power (row 96). Real sites run unattended winters; Kunlun's keepers are resident and mend in the dark (row 98) |
| 225 | **Phase 2 (row 107): drawn robots, buried humans** | Places closed for the excluded people's own safety (row 19); the early deaths rest on a real pressure-altitude gradient, about 4,390–4,540 m (row 18) | Real closures answer hazards that may end and keep holdouts, patrols or contests; Kunlun's rests on lethality, keeps its whole robot population and needs no running enforcement (rows 19, 101). Every human attendance form (crews, rotations, shifts) does not carry (row 88) |
| 226 | **Phase 3 (worst point and texture)** | Plateau stations stocked for nine months; a store that fails by exhaustion, late, on a date anyone could read (row 3); every crossing into warmth waits out condensation, 8–24 hours (row 43); some instruments stop in winter (row 42) | Every real case has an open season and a closed one; Kunlun cannot close (row 3), so the dark is lived wholly on what was laid in. Station figures are never transferred (row 144) |
| 227 | **Phase 4 (row 178): the warm charging hour** | Observatory crews sleep by day; the night duty passed inside one family of institutions (row 17) | Where the sky alternates, rest is pushed into the day; at Kunlun the polar night leaves no day to push it into (row 17). The residents are permanent robots who all stop for overnight recharging (row 88) |
| 228 | **Phase 5 (row 101): a shared door and a lethal edge** | A roadless territory held by scheduled carriers; a capital reached only by ferry and air, contested for decades (row 28); a high, cold place heated from outside along one line (rows 6, 115, count 3); a seasonal bulk window with a store (row 114, count 3) | Where others must travel to the member, the tie draws a contest; no one must travel to Kunlun, so it holds quietly (row 28). Each heated-from-outside case has winter sun, an open season, or can close; Kunlun has none of the three (row 6) |
| 229 | **Phase 6 (row 99): keeping what the cold cannot** | Unordered keepings carried by a rite, a trade's need, a wager, recognized tenure (row 29); how such keepings lapse (row 30) | None of those carriers is on Kunlun's lines (row 29). Rites and wagers wait (row 99, `DR-140`); real keepings run fifteen generations by family custom, while Kunlun's keepers live for centuries: the mechanism transfers, the timescale does not (row 100) |
| 230 | **Phase 7 (row 94): order follows warmth, clock and closure** | In a shortfall, warmth and power kept first, other uses shed, emergency fuel held back (rows 8, 52); a remote watch paging a hand (row 57); safety-closure forms (row 76) | Real-world law is not Tepenian law; law waits for the DCI (rows 106, 139). Only forms carry, never reasons or models |
| 231 | **Phase 8 (row 92): matter mended, record made** | Running parts kept only by heat, design or a named daily trade, some left to stop; spares decide winter (row 42); records plus a test rebuild a practice (row 21); delivered fuel costs a multiple of its price (row 7) | Fuels, engines and kWh figures carry as forms only; a robot's charge stays electric charge from the supply (row 91, `DR-140` item 4). Human supply communities' food half does not carry (row 137) |
| 232 | **Phase 9 (row 74): warmth through the closed dark** | Winter crews bond at real remote stations (P9 row 75, citing Step 3 rows 3, 17) | Real crews are posted and rotate; Kunlun's residents have no senescence and none is posted, so cohorts accumulate (Ph2 row 74; the posting half an absence, SA RF-7). Scale: no comparable settles a city (row 104) |
| 233 | **Phase 10 (row 493): warm to rest, cold to keep** | Natural cold as the store (row 55); heat-making equipment moved to a separate building (row 56); a seed custody's base and active collections (row 35) | Real habitation stands at a distance from the instrument; Kunlun inverts it: the summit is the town (row 105) |

**234 ·** No phase axis lacks a researched comparable on this list; I record no null under substitute 3. Step 5 asks that "Phase 5's null"
be recorded where the substitutes add nothing (SA §3 row 2, Q-6); I cannot identify that null on my admitted lines (Q-203).

## 3 · Substitute 4: the generator-conflict method (`02` §5)

*Generator table: spine §2 (L256–261); conflicts CF-1 to CF-9 (L275–314); Step 5's reconciliations as cited. What each conflict produces that no single generator would.*

| # | Conflict (generators) | What it produces | Source |
|--:|---|---|---|
| 235 | **CF-1** (G2's strength against G2's cost, with G3's archive) | **The named axis:** the city spends on itself to keep things that cost nothing to keep. G2 alone gives a cold place; G3 alone gives an archive | sp. L275–278, row 64; SA §1 row 17 narrows the free half |
| 236 | **CF-2** (G2 against G3: the dark) | **The inverted year:** the best observing season is the costliest; the record is the one thing a lean winter can cut. Narrowed to a month-long visible-light core at midwinter | sp. L279–285; SA §1 row 15; Step 3 row 246 |
| 237 | **CF-3** (G2's stillness against G2's tolerance, sharpened by G3) | **The still watcher who pays:** the place rewards stillness in everything except its residents; its tag lifted for the cold-file portion | sp. L286–290; SA §1 row 68 |
| 238 | **CF-4** (G3 against itself: need against mandate) | Narrowed by §22: **three standings, imposed (warmth), owed (the booked halves), given (relay and archive, which can only lapse)**; the remainder open | sp. L291–299; SA §1 rows 1, 3, 5, 6 |
| 239 | **CF-5** (G2 against G4) | **The seam:** the site keeps records; the founding kept no practice, so authority on methods rests on documents and the sky, not elders | sp. L300–302; SA §1 rows 39, 41 |
| 240 | **CF-7** (G4's L179 against G2's L91), open at Step 2 | **Closed by canon into two objects:** the node period's humans (bound; many died) and the robots (altitude costs nothing). This produced the lethal-edge root | sp. L306–309; SA §1 row 8 |
| 241 | **CF-8, CF-9** (inside G5; row 40 against row 32) | **Ties run to where the work goes, not to the parent's coast; the city sends out what it makes and keeps what it is given** | sp. L310–314; SA §1 rows 61–62 |
| 242 | **Across the phases: one site property on two bodies** | **The two roots:** the dome's altitude and cold charge a robot's warmth (P3, P4, P6–P10) and kill a human (P2, P5, the human halves of P6 and P9). From that pairing comes the pass's strongest finding, the human split, which no single generator states | SA §2 row 23, §7; RF-9 there |
| 243 | **A night not kept is gone, against lean-dark shedding** | **Under scarcity, given work yields to the imposed cost:** the record is kept by disposition until warmth runs short | SA §1 row 94; P7 row 49 |

## 4 · Substitutes 1 and 2

**244 · Substitute 1 (its own earlier states): deferred to after the pass.** A pass captures a place at its height (`04` L518; SA §3 row 3).
**245 · Substitute 2 (the nearest analogous location at another scale): not run.** It reads another location, so it belongs to the terminal check (`04` L520; SA §3 row 4).

## Table rows

*Ten sections, in the datasheet's order (E1 L16–L25), with exactly its columns. Each cell names the axis, never the content; the narrowest
reading the source's own wording gives; bold where `04` L494 asks. Every phase axis cited is PROVISIONAL at its source.*

### §1 · Capability shape & deficit address (5 columns: City · Subnet · Shape · Deficit address · Pass)

| Cell | Value | Source |
|---|---|---|
| City | Kunlun | — |
| Subnet | Mirny | sp. row 29 (L22) |
| Shape | **W net-negative · F cost-dominant**, each with its input set (`02` L447) | sp. rows 51–52 (L357–358); Step 3 row 264 (no count moves) |
| Deficit address | **nowhere at all ×3 · in the parent ×2 (one provisional) · diffuse ×1 (provisional)** | sp. row 62 (L422–423); Step 3 row 264 |
| Pass | ULM, 2026-12-02 (PROPOSED) | brief §3 item 5 |

```
| Kunlun | Mirny | **W net-negative** (G2, G4, G5's attribute lines) **· F cost-dominant** (plus G3, G5, G8, the industry row) | **nowhere at all ×3 · in the parent ×2 (one provisional) · diffuse ×1 (provisional)** | ULM, 2026-12-02 (PROPOSED) |
```

### §2 · Phase 2 — Composition & Arrival (3 columns: City · Arrival mode-mix · The organizing axis)

| Cell | Value | Source |
|---|---|---|
| Arrival mode-mix | one founding launch (institutional in form); drawn by the function; made here (provisional); posted, fled, sentenced, stopped-passing: none sited; inherited: the dead only | Ph2 row 74 (L192–202); rows 62–72; SA §2 row 5 (posting half an absence) |
| Organizing axis | **drawn robots, buried humans** | Ph2 row 107 (L284); SA §2 row 3 ("every" to Step 7's watch) |

```
| Kunlun | one founding launch (institutional in form) · drawn by the function · made here (provisional); posted, fled, sentenced, stopped-passing: none sited; inherited: the dead only | **drawn robots, buried humans** |
```

### §3 · Phase 3 — Surface & Texture (3 columns: City · Axis · Seasonal worst point)

| Cell | Value | Source |
|---|---|---|
| Axis | **the warm room and the short crossing, not the instruments' cold** | P3 row 151 (L344); row 158 (L351); SA §2 row 23 (P3 on CF-1). *Phase 3's own axis row is off this list: Q-202, REQ-201* |
| Seasonal worst point | **late August: the coldest month at the dark's end; a level falling, not an event** (the store provisional) | P3 rows 130, 132 (L306, L308); SA §2 row 1 |

```
| Kunlun | **the warm room and the short crossing, not the instruments' cold** | **late August: the coldest month at the dark's end; a level falling, not an event** (the store provisional) |
```

### §4 · Phase 4 — Ordinary Life (2 columns: City · Axis)

| Cell | Value | Source |
|---|---|---|
| Axis | **the warm charging hour** | P4 row 178 (L356); SA §8 (a plain-language hold, not a breach); one night open at the general scale (SA §1 row 30) |

```
| Kunlun | **the warm charging hour** |
```

### §5 · Phase 6 — Meaning (5 columns: City · The unnamed load-bearing thing · Observance axis · Death & the dead · Phase axis)

| Cell | Value | Source |
|---|---|---|
| Unnamed load-bearing thing | **the keeping, not the kept** | P6 row 40 (L194) |
| Observance axis | held: `DR-140` item 2 | P6 row 90 (L295: null by ruling) |
| Death & the dead | **the dead of a population it can never admit**; form held: `DR-148`, `DR-149` | P6 row 79 (L270); rows 70–71 |
| Phase axis | **keeping what the cold cannot** | P6 row 99 (L318) |

```
| Kunlun | **the keeping, not the kept** | held: `DR-140` item 2 | **the dead of a population it can never admit**; form held: `DR-148`, `DR-149` | **keeping what the cold cannot** |
```

### §6 · Phase 7 — Order (5 columns: City · Governance: what is UNADMINISTRABLE · Transmission · Counterculture axis · Phase axis)

| Cell | Value | Source |
|---|---|---|
| Unadministrable | **a limit on time outdoors: the reserve is private**; government held: `DR-137` item 11 | P7 row 43 (L289); L253 |
| Transmission | **beside someone, at the work** | P7 row 60 (L316) |
| Counterculture axis | **inside each person; nobody to organize** | P7 row 79 (L340); row 73(d): none sited in canon |
| Phase axis | **order follows warmth, clock and closure** | P7 row 94 (L368) |

```
| Kunlun | **a limit on time outdoors: the reserve is private**; government held: `DR-137` item 11 | **beside someone, at the work** | **inside each person; nobody to organize** | **order follows warmth, clock and closure** |
```

### §7 · Phase 8 — Making (5 columns: City · Food axis · Dress axis · Language / speech marker · Phase axis)

| Cell | Value | Source |
|---|---|---|
| Food axis | **eating is warming**; dishes held: `DR-140` item 2 | P8 rows 18–19 (L186–187) |
| Dress axis | **dressed to move, not to wait**; styles held: `DR-140` item 2 | P8 rows 54–55 (L252–253) |
| Language / speech marker | held: `DR-140` item 2 | P8 rows 72, 79 (L280, L287). *The narrowest cell; the function candidate (the clock's hour, row 75–76) is not inserted* |
| Phase axis | **matter mended, record made** | P8 row 92 (L315) |

```
| Kunlun | **eating is warming**; dishes held: `DR-140` item 2 | **dressed to move, not to wait**; styles held: `DR-140` item 2 | held: `DR-140` item 2 | **matter mended, record made** |
```

### §8 · Phase 5 — Relation & Geometry (3 columns: City · Named relational axis · What it refuses to develop, and who supplies it)

| Cell | Value | Source |
|---|---|---|
| Named relational axis | **a shared door and a lethal edge** | P5 row 101 (L315). The hub clause in its gloss is not used (SA §1 row 64; RF-202) |
| Refuses to develop / supplier | **its own heat and charge in the dark**: the nation, by category only; no supplier named | P5 rows 1, 79 (L132, L283); SA §1 row 65 (open) |

```
| Kunlun | **a shared door and a lethal edge** | **its own heat and charge in the dark**: the nation, by category only; no supplier named |
```

### §9 · Phase 9 — Populations (3 columns: City · Lens · Is there a category here that matters MORE than kind?)

| Cell | Value | Source |
|---|---|---|
| Lens | **a shared constraint: warmth, the clock and the closure** | P9 row 1 (L167); SA §2 row 1 (store half open, so not written) |
| More than kind | **yes: the closure shared** (candidate); kind cannot divide a one-kind city | P9 row 54 (L251) |

```
| Kunlun | **a shared constraint: warmth, the clock and the closure** | **yes: the closure shared** (candidate); kind cannot divide a one-kind city |
```

### §10 · Phase 10 — Catalog (3 columns: City · Catalog axis · Pass)

| Cell | Value | Source |
|---|---|---|
| Catalog axis | **warm to rest, cold to keep** | P10 row 493 (L732) |
| Pass | ULM, 2026-12-02 (PROPOSED) | brief §3 item 5 |

```
| Kunlun | **warm to rest, cold to keep** | ULM, 2026-12-02 (PROPOSED) |
```

## 6 · Agreement with Step 5

**246 ·** No row departs from Step 5's reconciliation. Checked: the shape and address stand (Step 3 row 264; SA §7 does not move them);
Phase 2's mode-mix keeps the posting half as "none sited", an absence (SA §2 row 5, RF-7); §3's worst point and §9's lens leave the store's
warmth half open (SA §2 row 1); §4 and §6 use wordings SA §8 lists as plain-language holds and do not settle one night (SA §1 row 30); §8
uses the axis name without the hub route (SA §1 row 64; Stage B row 68); §5's death cell writes no form (SA §1 row 32); §5 to §7's held cells
follow `DR-140` and `DR-137` item 11; the two roots (SA §2 row 23) are recorded in substitute 4, not in the cells. **Two narrowings I made
against the sources' longer wordings,** not departures: §3's store marked provisional; §9's lens drops "on one store". Nothing read here
reopens Stage A or Stage B (Stage B §6, HF 162).

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| 247 | **Step 7** | Gate 3 on the ten rows once the phase axis wordings are ruled (Ph2 Q-21, P4 Q-18, P5 Q-10, P6 Q-22, P7 Q-21, P8 Q-16, P9 Q-10, P10 Q-8); re-read §3, §4, §6 and §9 after P5 Q-3 and Stage B Q-1 |
| 248 | **Step 7** | §3's Axis cell checked against Phase 3's own axis row before insertion (REQ-201) |
| 249 | **Step 8** | None handed from this unit |
| 250 | **Step 9** | Insert the ten rows blind, in the same commit (runbook L2934; E1 L27) |
| 251 | **Terminal check** | The reading half: the ten rows against the corpus; RF-201 (eight axes on one property); substitute 2; the exposed findings of row 219–223 |

## Questions for the developer (Q)

| Q | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-201 | The Step 6 datasheet (L6) still says III.4's four substitutes are the ordinary path; the live sources run 3 and 4 only. Correct it? | Yes, after the run with the other datasheet corrections: "substitutes 3 and 4 in-run; 1 after the pass; 2 at the terminal check" |
| Q-202 | Phase 3's own differentiation-axis row is not on this list, so §3's Axis cell is drawn from P3 rows 151 and 158 and SA §2 row 23. Use it? | Hold the cell until the orchestrator checks it against Phase 3's axis row; if they differ, Phase 3's row governs |
| Q-203 | Step 5 asks Step 6 to "record Phase 5's null where they add nothing" (SA §3 row 2, Q-6). Which null is meant? | Read it as: wherever substitutes 3 and 4 add nothing to a phase's own peer-free test, record a null for that phase. On this list every phase axis has a researched comparable, so none is recorded |
| Q-204 | Should §1's Shape cell carry both readings and their input sets, though the cell is short? | Yes: `02` §4.0 rule 1 forbids a shape without its input set |
| Q-205 | The sheet-validation rule says to open cited source lines, while the brief forbids reading outside the list; one cited line (runbook L3012–3014) lies outside it. How should future briefs handle this? | Put every line the shared sheet cites onto the reading list, so validation never needs an off-list read |

## Reserved findings (RF)

| RF | Reserved finding | Standing |
|---|---|---|
| RF-201 | Eight of ten phase axes rest on one site property (CF-1), two on the lethal edge (SA §2 row 23): a single-property city may be the author's default. Only the terminal check can test it | not adopted; for the terminal check |
| RF-202 | P5's axis gloss routes signal out through the subnet's hub, which SA holds not adopted until ruled (§1 row 64; Stage B row 68, Q-2); §8's cell uses the axis name only | recorded |
| RF-203 | §4's and §6's axes lean on a made night open at the general scale (SA §1 row 30) and contradicted by an out-of-frame vision line (Stage B Q-1) | recorded |

## Requests (REQ)

| REQ | To | Request |
|---|---|---|
| REQ-201 | Orchestrator | Phase 3's own differentiation-axis row (outside entry 9's spans), to check §3's Axis cell before the blind insert |
| REQ-202 | Orchestrator | Carry Q-201's datasheet correction to the after-run docket |

## PROOF blocks

*Note: entry 11's block comes first because its positional last line names a second highway (a relation in Kunlun's own lines, marked EXEMPT
as a precaution, Stage B Q-8), and its EXEMPT line must follow it. The other sixteen follow in list order.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md
LRANGE: 64,105,126-147,277-307,311-316,374
LINES: 62
L1: **Generators used:** **G5** network position (contract L248), the primary generator of this phase: the road, the airfield, the subnet, the orbital relay · **G3** function and purpose (L246): what the nation needs, the booked half, the relay · **G4** founding condition (L247): the launch along Hwy 37 · **G2** physical (L245): the lethal edge for humans, the dark-season closure, the landlocked site · **G8** (L251): none new, carried from Phase 2 · **G7** (L250): none new, carried from Step 3 (real-world comparables only: Step 3 rows 28, 32, 33, 58, 244) · **G6** (L249): absent, "none is sited here" · **G1** (L244): deferred to Phase 10 (`DR-8`); nothing written toward it. *(G7 wording: split S-21.)*
LMID: | 79 | **Heat through ~131 sunless days** | **By national category:** every non-geothermal city's heat "is a national service, delivered, and interruptible" (Geothermal L98), on the grid the national tower ran (L90–91); option (C)'s plateau heat unapplied (L215). The pass's own reading of the dark season is a store laid in by road (Phase 3 row 141, candidate). **Two forms, not reconciled here** (Q-3; REQ-2) | **Named nationally, as a category** (the geothermal file: heat is the variable that kills fastest, L102–103); **never for the city:** its own lines name no supplier (spine row 44) | **A shadow at the city's scale, politics at the nation's.** The ordinary resident meets warmth in the charging places, never where it comes from (spine row 8), unless the store's falling level makes it visible (Step 3 row 173, candidate) | A 37, B 140, C 326 |
LLAST: | 135 | **Phase 10** | Places to name, no names written: the road's edge at the city on each side; the store; the airfield's stopping place as the corridor's one stop and the hitchhiker's door; the dual-junction as the city's link to Hwy 22; the signal hardware facing up and out (rows 14, 18, 20, 62, 66, 72) | rows as listed | A 74, B 173, C 366 |
QUOTE: | 101 | **The axis: "a shared door and a lethal edge."**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_6.md
LRANGE: FULL
LINES: 31
L1: # Kunlun — Datasheet · Step 6 (Differentiate — WRITE-ONLY)
LMID: > | 1 | Capability shape & deficit address | Subnet · Shape · Deficit address · Pass |
LLAST: own fresh output, not namable until Step 4's phases are written (no Step 9 dependency).
QUOTE: > ⛔ **A completed Step 6 must add a row to ALL TEN, in the same commit.** Fewer than ten is an under-fill,

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Differentiation_Instrument_Quick_Reference.md
LRANGE: FULL
LINES: 167
L1: # Differentiation Instrument — Quick Reference
LMID: 4. **After completing a location, add its row in the same commit.**
LLAST:   corpus is 38 cities, as this sheet's header says. The destination file is the same.
QUOTE: > **A location with no siblings is at elevated risk of reading like the author's defaults**, because nothing is

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2897-2935
LINES: 39
L1: # Step 6 — Differentiate — ⭐ **WRITE-ONLY, as of 2026-09-06**
LMID: >
LLAST: 
QUOTE: > ⛔ **CELLS HOLD THE AXIS, NEVER THE CONTENT.** *"Different content is not differentiation; a different

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 454-529
LINES: 76
L1: ## III.0 ⚠ "Noticed somewhere" is not "available where it is needed"
LMID:    next pass; **write the comparison as a table on at least four axes**, and include the **tense** axis — *where
LLAST: 
QUOTE: 3. **Real-world comparables**, with divergence stated explicitly per the source-not-specification rule.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 425-636
LINES: 212
L1: # 4. Shapes — reading the profile's structure, not just its content
LMID: >
LLAST: 
QUOTE: > 1. **Never report a shape without reporting the input set that produced it.** *"This location is

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-471
LINES: 471
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 120 | Natural cold used as free storage | B4 F21, (c); B7 F35, F36, F48; B5 F29, F57 | all on G2's root; the mine archive and seed sites share a custody root | **Counted once with G2**, never an independent generator; B7 writes 2 on G2's root; am. 102 stands as written | A63 · B208 · C279 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: Every finding is a real-world comparable or site physics, never a Kunlun fact, and none is adopted here.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 82,142-169,173-207,239,282-296
LINES: 80
L1: (L244) deferred to Phase 10, not opened (`DR-8`). `00_RUNBOOK.md` §C.8c-i is cited by the contract and the spine for this line; it is not
LMID: | 66 | **Born here (made here)** | **PROVISIONAL on frame AS-5:** a fabrication chamber was installed in almost every city (physiology L432; frame AS-5, Q-9; the one named exception is another location: not used). A robot is built at a local community's initiative, for a local interest or need (L424); her build and senses lean to that community's needs (L424, L448); her vernacular tracks "the dominant local culture and the community who had her built — robot, human, or both" (L426); part of her personality is randomized by law, so that no maker holds power over her (L422). **She did not choose the dome; she was made for a need she did not choose.** **The one internal renewal route** in a robot-only city (spine rows 35, 40). Her share of the 148,497 is not written. Whether the chambers that reach Kunlun came by the shared airport is not written (Step 1 row 77). Q-13; REQ-6 | PROVISIONAL | A-13, B-173, C-220 |
LLAST: B "launched core, pulled arrivals"; C as written. See the Splits table.* *(A-39, B-200, C-248.)*
QUOTE: **107 · Drawn robots, buried humans.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 81,96,302-315,340-362,394,408
LINES: 41
L1: - **G1** (L244): deferred to Phase 10 and not opened (`DR-8`).
LMID: | 151 | **General-population discipline (`00b`), arithmetic test** (`00b` L195–196; am. rows 176–180; Phase 2 row 109): astronomy is about 41.9% of residents, on flat national working values, and the baseline is 30.2%. **The observatory's cold, dark interior is not the city's general texture** (the phase's named failure mode, phase spine L526). The general register is the warm rest room and the short outdoor crossing, and the commonest working texture is upkeep | **Done:** a Kunlun day written for an ordinary resident opens on upkeep and a crossing, not on the eyepiece; a day's first sight is warmth kept, not a telescope | A56, B201, C343, C346 |
LLAST: | Q-2 | The concept-art folder is empty. Should the developer's own images or notes be added before Phase 10 names places? | Yes, if any exist. Until then, every built form stays a candidate | C Q-204 |
QUOTE: **So the coldest month, the leanest store and the end of the dark arrive together.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 84,179-187,352-357
LINES: 16
L1: **G1** symbol pair (L244): deferred to Phase 10, not opened (`DR-8`).
LMID: | 78 | **What the day is made of instead:** a warm rest at a clock-set hour; crossings between warm rooms; upkeep against a cold that stiffens every running thing; a personal reserve of charge and siligel budgeted against the way back to warmth; and time that belongs to nobody. Every resident's day ends at a warmed charging place at an hour the sky does not mark for ~264 days. **The headline's work happens between these, not instead of them.** By the phase's third-order rule (phase spine L581–583), what Phase 1 says the place cannot do (give warmth, or a day's edges) costs an ordinary resident something between one hour and the next | spine rows 4, 7–8, 10, 12; cold L23–51, L87–104; physiology L356–358 | canon; Proposed | A62 · C283 |
LLAST: | 179 | **Peer-free test: could this be true anywhere?** In parts, yes: nightly recharging is national (physiology L334–338); a clock-kept polar night is true at real high-latitude stations (comparable only); any robot in deep cold must charge warm (cold L23–37). **What could not be true just anywhere is the conjunction this place's own lines give:** a population with no breath, no meals and no human half, for whom altitude costs nothing and cold costs charge (cold L12–14; physiology L379); every monthly mean below −34 °C, so **every** rest of the year must be warm, never only a winter's (spine §1.1); 264 days without a sunrise and a sunset, so the hour is an agreement (spine row 4); a dome where stopping is the dangerous act and no weather stops outdoor work (cold L87–97; spec L103, L114), so **the only thing that ends an outdoor day is the private reserve, and the only thing that ends the city's day is an agreement about warmth**; and a warmth supply the site cannot give, laid in from outside and drawn down through a sealed dark (provisional). Delete every other place's name from the sentence and the claim stands. Real-world comparables (Step 3 rows 3, 17) differ by their alternating sky or open season, not by a sibling | A139 · B218 · C345 |
QUOTE: Every resident's day bends toward getting back into warmth to charge, and for most of the year the clock, not the light, says when.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
LRANGE: 90,97,157-196,257-272,291-299,314-319,390,528
LINES: 75
L1: | 3 | Spine (25) | L494 | Row 77: G1 deferred | The row's target is **Phase 10**; its text names "Phases 1–9" and carries no Phase 6 item (checked by B with `sed`, confirmed by A in Round 3). **Taken up as a guard only:** nothing here is written toward a symbol; DS L45's symbol line is not used or reproduced (`DR-8`) | A3, B107, C L494 |
LMID: | 38 | **A DEBT, undiscussed (candidate): the unnamed supply** | The city's warmth and charge through about 131 sunless days come from a supply its own lines never name (spine row 44); by national category, heat is a delivered, interruptible service (Phase 5 rows 79, 97). No resident proposition is written: an undiscussed debt is, by definition, unspoken. **Hooked:** a resident learns that her warmth arrives by a service she has never heard named (Phase 5 row 100) | spine row 44; Phase 5 rows 79, 97, 100; contract REQ-18 | **candidate**; the supplier unwritten (Q-13) | C216 |
LLAST: | 47 | Spine L494's row targets Phase 10 and names "Phases 1–9" | sweep row 3 | B (`sed` check) | A |
QUOTE: | 99 | **Meaning here is organized around: keeping what the cold cannot.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 100,164,251-310,312-328,330-344,366-380,446
LINES: 110
L1: | S-4 | spine | L494 | Row 77: G1 deferred to Phase 10; "Phases 1–9" | No Phase 7 item; a guard only: nothing written toward a symbol |
LMID: | 52 | **Human presence is forbidden: a prohibition, not a tolerance.** The ground is physical: altitude and cold together would kill a human (physiology L379); humans are kept out "the way people keep each other out of a minefield, not the way a closed club keeps people out" (L379). The early deaths are the experience behind it; it stays a safety measure, not a memorial or a punishment, and its legal form waits for the DCI (`DR-148` item 3, rulings L2111). As a policy it forbids presence, not only residence (Step 1 Q-3, provisional). It needs no running enforcement against residents, a stated divergence; no pick's or real closure is its model, only the kind of ground (am. Q-20; Step 3 rows 19, 76, 262, Q-33). Where a mixed party parts is not written. **Its author is held with its legal form** (Q-14) | physiology L379, L408; rulings L2100, L2111; am. rows 124, 194 | canon (ban, ground, history); author held | A29 · B214 · C239 |
LLAST: | 136 | **Phase 10** | Places to name, no names written: the warmed charging places; the store, its level and the reserve; the instruments' ring; the go/no-go point on the city's stretch of Hwy 37; the shared outpost at Mountain Pass Airport, the one place the city decides with another party (rows 22–23, 29, 31, 42) | A84 · B284 · C307 |
QUOTE: **94 · This place's order is organized around: ORDER FOLLOWS WARMTH, CLOCK AND CLOSURE.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md
LRANGE: 82,85,89-90,98,178-287,313-334,415
LINES: 138
L1: deferred to Phase 10 (L244; `DR-8`), not opened. *No generator is new to this phase.*
LMID: | 46e | Arc and signal (L47, L57) | electrical and network maintenance; diagnostics | **Present:** the relay and the hub link (Phase 5 rows 25, 34) | A-31e; B-161; C-236 |
LLAST: | 130 | **Phase 10** | Places and things to name, no names written: the siligel and coolant store (its warmth open); the warm rooms where intake, shared sound, play and downtime gather; the set-down place where carried things wait; the kept-cold record rooms; the spares and tool stores; the chamber room (provisional); the chamber outpost at Mountain Pass Airport as the place the city's one non-thematic thing was made; the log at each instrument (candidate) | rows 19–21, 30, 36, 39, 42–43, 52, 59, 65 | A-105; B-228; C-307 |
QUOTE: **92 · This place's making is organized around: MATTER MENDED, RECORD MADE.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md
LRANGE: 77,127,129,149,153,163-172,244-270,354-376,424
LINES: 66
L1: inspiration (L250), carried from Step 3 as comparables only · **G6** absent (L249): "none is sited here" · **G1** deferred to Phase 10
LMID: | 64 | **Residents and the launch neighbor's staff** | A working partnership met at the shared airfield (Phase 5 rows 23, 59): equipment, reagents and modeling both ways, with staff from two cities at one bench (Phase 5 row 120); the one place the city decides with another party present (Phase 7 row 42). **The only population that works beside another city's robots is outside the city's edge.** A relation only; the other city's people are not characterized | Phase 5 rows 23, 59, 120; Phase 7 row 42 | canon (tie) | A51 · C231 |
LLAST: | 97 | **Phase 10** | Places, populations and roles to name, no names written: the warm rooms where trades and cohorts of the dark meet at rest; the company of a dark as a unit (candidate); the mentor pairing as a role; the made-here native who hears the ground; the unplaced resident; the shared airfield and the outpost bench where the launch neighbor's staff are met; the Watchers' congregation point (place unwritten); the chamber room (provisional); the burial ground (form reserved, `DR-149`). G1 stays deferred (`DR-8`); nothing here was written toward it. The Zodiac Lens's person-shaped results come back to this phase as a Step 5 amendment, per the close-pass docket (spine L264). No invented person names | rows 18, 38, 41, 44, 46, 52, 54, 57, 61, 64 | A80 · B · C279 |
QUOTE: Kind cannot divide a one-kind city; origin does not (row 2); Gen does not (row 48).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md
LRANGE: 1,5,30,127,129,132,134-135,142,146-147,162,269,274-610,726,728-733,800,880
LINES: 359
L1: # Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2
LMID: | 249 | darkening shutters for rest | B138 | — | **held** (DEC-1470, DEC-1622) | rA 83 · rB 158 · rC 347 |
LLAST: | 543 | Phase 10 is mandatory for a Band 4 Settlement (E4 L127) | row 492 | rB | — |
QUOTE: Almost every named place is a warm room where the general population rests and gathers, or a kept-cold room or field where the city's holdings keep themselves; the city's texture lives on the crossing and its doors between them, and the road, the clock and the store decide when either is entered.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md
LRANGE: FULL
LINES: 1069
L1: # Kunlun — ULM Step 5, Stage A, the synthesis (the head of 05_Reconciliation.md)
LMID: | RF-10 | The axis's free half is narrowed on three sides (time, access, object), all inside "what lies still" (§2 row 24) | not adopted; the axis stands | C RF-202 |
LLAST: | 27 | Out-of-frame line lists | Each reader listed by reading; the lists differ slightly | The union (rows 117–118); the orchestrator's search counts (34 and 37) govern | No dispute in Round 3; no search allowed |
QUOTE: P3, P4 and P6–P10 rest on CF-1 (the cold keeps; the keepers cost); P2 and P5, and the human halves of P6 and P9, rest on the lethal edge.
