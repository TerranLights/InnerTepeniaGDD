# Reader C — Kunlun ULM Step 0 (the frame) — T8 Round 1

## 0 · Reading log

- Brief read in full (138 lines).
- List file `.t8_required_00_Step0.txt` read with Read: 14 entries, as the brief says.
- Entry 1 (runbook Step 0, L2455–2522): read, one Read call. 68 lines. First line 2455 "# Step 0 — Frame"; middle line 2488 "**0.3 Run Gate 0** — reconcile any..."; last line 2522 is blank (checked with sed).
- Entry 2 (`06`, whole, 441 lines by wc): read. First line "# Worked-Example Provenance — which rules..."; middle line 221 "sessions — only this run's own output, listed here for the benefit..." (corrected on re-check: the line begins "sessions —"); last line 441 "> 📎 **Derivation Mechanisms (line added 2026-10-29...".
- Entry 3 (`01`, whole, 590 lines by wc): read. First line "# Frame, Typology, and Inheritance"; middle line 295 "| **Resettled** | What did the second population inherit and misread?..."; last line 590 "> 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected...".
- Entry 4 (run modes, whole, 180 lines by wc): read. First line "# RUN MODES — WARM and COLD, defined"; middle line 90 is blank (checked with sed); last line 180 "> 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected...".
- Entry 5 (robot physiology, whole, 507 lines by wc): read. First line "# Robot Physiology and Cultural Practices"; middle line 254 "> actually be, worked from what a robot is physically made of..."; last line 507 "> write that a robot left in the cold **can** die, never how...". Kunlun-bearing line: L379 (humans forbidden there as a safety measure, altitude plus cold). Also L408 (same, in Notes).
- Entry 6 (scope law, whole, 32 lines by wc; the Read display showed one phantom line): read. First line "# Repo Scope — A Binding Law"; middle line 16 "- **Questline/plot-branch structure** — the specific steps..."; last line 32 "Before adding or porting content here, ask:...".
- Entry 7 (era README, whole, 70 lines by wc): read. First line "# The Second Interwar Period — **2564–2812**"; middle line 35 carries the national tower's name (positional, EXEMPT; not written here); last line 70 "   environmental setting · local struggles and hardships...".
- Entry 8 (era timeline, whole, 825 lines by wc): read. First line "# The Second Interwar Period — Timeline (2564–2812)"; middle line 413 "    Midpoint. A B-Story that IS the start of..." (checked with sed; my first reading of the display was one line off and was corrected); last line 825 "  Reference.md` as beats are developed...". No line names Kunlun.
- Entry 9 (census, four spans, 41 + 9 + 1 + 1 = 52 lines): read, one Read call per span. First line 1 "# Federation of Tepenia — Official Population Census"; middle position 26 = line 26, blank (checked with sed); last line 562 "*Kunlun's population remains entirely robot after..." (carries a demonym; EXEMPT).
- Entry 10 (extent file, three spans, 19 + 4 + 1 = 24 lines): read, one Read call per span. First line 522 "# 10 · ⭐⭐⭐ THE OTHER 25 —..."; middle position 12 = line 533, blank (checked with sed); last line 627 "| **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |".
- Entry 11 (QA file, L96–109, 14 lines): read. First line 96 "# Part I — The carried gates"; middle position 7 = line 102 "**Gate 0 — Does the completion claim match the file?**..."; last line 109 blank (checked with sed).
- Entry 12 (rulings log, five spans, 50 + 32 + 45 + 48 + 16 = 191 lines): read, one Read call per span. First line 203 "## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE..."; middle position 96 = line 450 "**Developer, verbatim:** *"The robots definitely do carry a national origin..." (checked with sed); last line 553 carries other locations' names (EXEMPT). Exposure inside span 386–417: L414–416 again carry the symbol token for this city (at L415); not reproduced, not used.
- Entry 13 (Step −1 input contract, whole, 660 lines by wc; the Read tool reports 661 with a phantom line): read in three Read calls (1–315, 316–475, 476–660) because the tool capped one call. First line "# Kunlun — ULM Step −1: the input contract"; middle line 330 "| L100–L103 | ADMITTED | G2 | Mean −54 °C;..." (checked with sed); last line 660 "| Effective altitude (L91, L150) | carried, basis unstated |...".
- Entry 14 (Step 0 datasheet, whole, 29 lines by wc; phantom line 30 in the display): read. First line "# Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED"; middle line 15 "| Coordinates / real-world basis |..." (carries the real station's operator nation; EXEMPT); last line 29 "asymmetry check, reserved decisions — none of this exists...".
- **The `06` subject check, run after entry 2 and before entry 3 was opened** (this log line was written after entry 2 and moved below the entry list when the log was tidied): the manifest has no section and no row for Kunlun (sections run L67–439; none names this city). Nothing is quarantined for this subject by `06`. The file's own warning stands (L346–350): the manifest is a durable record, not the check itself, so the result is recorded as "no manifest entry", not as "no exposure".
- All 14 entries read. Nothing outside the list was opened. One phantom-line check per file was made with `wc -l`; positional lines were checked with `sed -n 'Np'` inside admitted ranges only.

---

## 1 · Canon opened

| Entry | File | Span | Status |
|---|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2455–2522 (68 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/06_Worked_Example_Provenance.md` | FULL, 1–441 | ✅ OPENED; subject check run before entry 3 |
| 3 | `Universal_Location_Methodology/01_Frame_Typology_and_Inheritance.md` | FULL, 1–590 | ✅ OPENED |
| 4 | `Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md` | FULL, 1–180 | ✅ OPENED |
| 5 | `Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` | FULL, 1–507 | ✅ OPENED |
| 6 | `TepenianUniverseTimeline/Reference/Repo_Scope.md` | FULL, 1–32 | ✅ OPENED |
| 7 | `TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/README.md` | FULL, 1–70 | ✅ OPENED |
| 8 | `TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/Timeline.md` | FULL, 1–825 | ✅ OPENED |
| 9 | `Cities/Official_Population_Census.md` | 1–41, 444–452, 529, 562 (52 lines) | ✅ OPENED, one Read per span |
| 10 | `Universal_Location_Methodology/Extent_and_Density_Per_City.md` | 522–540, 601–604, 627 (24 lines) | ✅ OPENED, one Read per span |
| 11 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 96–109 (14 lines) | ✅ OPENED |
| 12 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 203–252, 386–417, 437–481, 486–533, 538–553 (191 lines) | ✅ OPENED, one Read per span |
| 13 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED (three Read calls, because the tool capped one call; no line skipped) |
| 14 | `…/Kunlun/Datasheets/Step_0.md` | FULL, 1–29 | ✅ OPENED |

- **REFUSED:** nothing on the list.
- **`06` subject check:** no manifest entry for Kunlun; nothing quarantined for this subject by `06`.
- **Not opened (not on the list), each named by a listed file:**
  - the Founding Register. ⚠ The brief's §2 says founders come "from the Founding Register (entry 5)", but entry 5 on the list is the robot physiology file. The Register is not on this list. Founders are taken here from the orchestrator-verified results (brief §4 items 1 and 4) and from the Step −1 contract's account of Register L64 (contract L46, L247, L381). See REQ-201.
  - rulings lines the brief calls "on your list" but which sit outside the five admitted spans: `DR-24` to `DR-26`, `DR-28`, `DR-34` (L780), `DR-94` (L1612), `DR-100`, `DR-144`, `DR-146`. Only `DR-4`, `DR-8`, `DR-10` to `DR-17` and `DR-19` are inside the spans. These are used here only as the brief and the contract state them (REQ-202).
  - `Disciplines/00b`, `00d`, `00f` (Step 0.2): read by the orchestrator, not the readers, by the developer's split (`DR-14`, rulings L496).
  - `Robot_Cold_Physiology.md` (named at physiology L11–16); the spec itself (read at Step −1; dispositioned in the contract); the census column header for L529's table; the extent file's band line (L84) and its other Kunlun lines; the language-set files the datasheet cites; the climate READER file; every file the contract lists as not opened.
- **Exposure inside an admitted span:** rulings L414–416 (inside 386–417) carry this city's symbol token at L415, as at Step −1. Not reproduced, not cited, not used (`DR-8`, L397). The contract's REQ-1 (end that span at L413) was not applied to this brief (Gate 0 row G0-214).
- **Other locations' names inside admitted spans** (06 throughout; 01 L80–84; physiology L281–283, L379, L409–438; README L51–53; timeline throughout; census L3, L529's note; extent L524; rulings L220, L414, L442, L516, L523, L528, L541–553): read as method or national canon only. Nothing about another location is carried here.
- **Graph tool:** not used. The hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6`.

---

## 2 · 0.1 The declaration block

```
## Frame Declaration

**Location:**        Kunlun (working designation; the official in-fiction name is reserved)
**Type:**            Settlement + Restricted  (the Restricted modifier is reader C's proposal; see Q-201)
**Population band:** 4 (Urban), approx. 148,497 (Census I: 0 humans / 148,497 robots)
**Extent band:**     4, DERIVED, not measured: required area 15 km² at 10,000/km², 21 km² at 7,000/km²
                     [no divergence can be declared: the extent is population ÷ an assumed density]
**Status:**          Living
**Temporal frame:**  the Second Interwar Period (2564–2812), at the city's height, pre-war;
                     the default frame (the last fully-functioning era); mostly Act 2 (see below)
**Parent:**          the Mirny subnet, within the Federation   [unwritten as far as admitted lines show]
**Children:**        none in-run (the Band 4 decomposition is deferred by ruling)
**Sibling set:**     the Mirny subnet's other cities, named only as a relation; none read in-run —
                     substitutes used: real-world comparables (Step 3), the generator-conflict method
**Written:**         ALONE (default)
**Configuration:**   EXCEPTIONAL — see §3
**Run mode:**        WARM
**Other cities:**    CLOSED for the whole pass; differentiation is a terminal check
**Own culture material read at:**  not yet read; scheduled last, at Step 5, as a CHECK
**If COLD:**         not applicable

**Provisional assumptions about the parent:** see §7 (PA-201 to PA-211)

**Generators available:** G2 present · G3 present · G8 present · G4 PARTIAL · G5 PARTIAL ·
                          G6 absent · G7 deferred to Step 3 · G1 deferred to Phase 10
**Generators selected:**  G2, G3, G4 as the independent anchors; G5 and G8 in use, G8 counted as downstream of G3
**Reserved decisions this pass must not foreclose:** see §6 (RF-201 to RF-218) and the contract's rows 32–48
```

Every line, with its source:

1. **Location.** "Kunlun" (census L444, L529; extent L627; contract L1, L43). The official name is reserved: the pass neither decides nor reopens it (contract row 33, L210).
2. **Type: Settlement.** People live here as their home (`01` L100). Not an Installation: being sited where a real station stood is not "founded as an installation" (`01` L116–119; contract L113, `DR-28` D4). **Modifier: Restricted** (`01` L138: "Who may not enter, who decides, and what does exclusion cost the excluded?"). The ground is an admitted fact, not an interpretation: human presence at Kunlun is forbidden as a protective safety measure (physiology L379, L408; brief §4 items 1–2; contract rows 23 and 26). The contract declared "Modifiers: none" (L113) after testing Ruined, Contested and Seasonal; it did not test Restricted. The modifier's label also says "sacred"; that half is **not** invoked, because faith waits for the stage after the cultural synthesis (brief §4 item 12). The three questions the modifier forces are named here and not answered: who may not enter (humans, settled); who decides (law, which waits for the DCI; contract RF-7); what exclusion costs the excluded (open; RF-203). See Q-201.
3. **Population band: 4.** Census I = 148,497 (census L529: 0 / 148,497 / **148,497**; extent L627). Band 4 is ~50,000–1M (`01` L180). Census I governs (`DR-4`, rulings L211–212, L216–218). **The 3→4 obligation to decompose into sub-locations is deferred by ruling, not missed** (rulings L234, L237, L244–251); the pass declares Band 4 and does not perform the decomposition or any distributional analysis, and says so.
4. **Extent band: 4, derived.** The extent table gives Kunlun's required area at the band: **15 km²** at 10,000/km² and **21 km²** at 7,000/km² (extent L603–604 header, L627 row). For a site with no hard edge, "there is no denominator"; the method is "population ÷ band = REQUIRED area" (extent L529–530). **Arithmetic (population ÷ extent):**
   - 148,497 ÷ 15 km² = **9,899.8 per km²**
   - 148,497 ÷ 21 km² = **7,071.3 per km²**

   Each division returns the table's own assumed density (to rounding), because the extent figure was produced by dividing the population by that density. No independent extent exists on admitted lines, so `01` §2's divergence test (L167–170) cannot be run here: the extent band is set equal to the population band by construction, not by measurement. `01` gives no area thresholds for extent bands (Q-202, REQ-207).
5. **Status: Living** (`01` L286). Not Growing: the two later rises in the census row are arithmetic redistributions, "NOT a migration" (census L529; brief §4 item 3). Not Declining: there is no Census II row for Kunlun (census L562; contract L34 via row 26), and the Census I → II change is history, not an in-run input (`DR-16`, rulings L522). The spec's post-war `Status:` field is not an input (brief §2; contract L281).
6. **Temporal frame.** The era is **the Second Interwar Period, 2564–2812** (README L1; timeline L1–4), which the README calls the default frame for worldbuilding a location of the Federation, before the war and before the national tower's destruction (README L3–5, paraphrased: its wording carries a demonym and the tower's name). It is the default because `01` §4.1 sets the default at "the setting's LAST FULLY-FUNCTIONING ERA" (L355–357) and Kunlun's own identity is not a post-war formation (its admitted lines are pre-war; contract row 5). **Why it holds here:**
   - the pass captures the place **at its height**, as an overall average where there are several peaks, with no earlier-state comparison in-run (brief §4 item 10);
   - Census I is the size the city must be built to hold, a design maximum, not a date (rulings L216–218);
   - the frame is post-treaty and pre-war (contract row 5); the war (2812; timeline L672–674) and the national tower's loss are outside it (`01` L375–378: no countdown framing).
   - **Act:** the era "SPANS BOTH ACTS AND IS MOSTLY ACT 2" (README L26–28; physiology L229). A pass written at the height as an overall average sits mostly in Act 2, where origin is ancestry, not identity (README L20). `01` §5.1 warns that the inheritance instrument is act-blind and every call must say "as of WHICH ACT?" (L400–404). **This pass's default answer: Act 2**, unless a finding says otherwise (PA-207).
   - **One threshold stays open (carried from the contract's Q-2):** the census labels Census I "Pre-Orbital" (census L17), and the era README puts the Census I → II boundary at ~2688, together with the national tower's completion and the opening of the orbital tier (README L49–53). Yet the city's function relays to orbital structures (contract G3, spec L173). See RF-202 and Q-203.
   - **Epistemic horizon:** residents know their sky, their orbital contacts, the inherited station records and research, the ice-core record and the seed archive, their road and the airport outpost (contract L51–58). They do not know the war. Because residents are robots, who live for centuries (timeline L181–184; physiology L215), the horizon of an individual resident can reach back to the city's founding (RF-205, reserved).
7. **Parent: the Mirny subnet, within the Federation** (census L529 "Mirny"; extent L627; contract L46). The subnet's nickname is geographic only (`DR-13`, rulings L477–480). **Written?** No admitted line shows a subnet-level or national-level pass; treated as unwritten, so §7's provisional assumptions apply (`01` §5.2).
8. **Children: none in-run.** The Band 4 decomposition is deferred (rulings L234, L237). Named places in the city (the observatory, the ice-core drill site, the seed archive; contract rows 18–20) are particulars, not child locations with their own passes. The chamber outpost at the Mountain Pass Airport is a shared thing with the one neighbor on the highway, not a child (contract row 21; brief §4 item 9).
9. **Sibling set:** the other cities of the Mirny subnet, named only as a relation and **never compared** (brief §2; `01` §5.3a, L455–462; run modes §3 L105). In-run substitutes (`01` L469–507; run modes L124–127): **real-world comparables** through Step 3's own research (`DR-15`, rulings L500–507) and **the generator-conflict method** (`01` L504–505). Not run in-run: own earlier states (deferred after the pass, `01` L471; histories after the ULM, `DR-16`) and "the nearest analogous location at another scale" (`01` L500–501).
10. **Written: ALONE** (`01` L572; contract L134). No co-write.
11. **Run mode: WARM** (contract L7; run modes §1 L50–60, §5 L136–141). **Keeps:** the anti-convergence rule, binding in both modes (run modes L21–24); every other city's conclusion-tier material closed for the whole pass, differentiation a terminal check (L52–53, L99–109); this city's own culture material read last and only as a check (§2, L64–89); `06` still applies (L91–93). **Drops:** the memory blackout, the reader briefs as a cold requirement, the pre-contamination review, the pins and the skip ranges (L60). It gives up the independence evidence class (L57, L158). **Own culture material read at:** the format's template text says "Step 0.4 item 6" (L139) and asks the pass to state where it was actually read; it has not been read, and the brief schedules it at Step 5 (brief §3 item 5).

---

## 3 · The typicality declaration

**Configuration: EXCEPTIONAL**, in four ways (the first three as in the contract, L135–138; the fourth is reader C's):

1. **A robot-only city, by settled protective policy.** 0 humans at Census I (census L529, L562; physiology L379). Human presence is forbidden because the altitude and cold combination would kill a human; robots are unaffected by it (physiology L379; brief §4 items 1–3). "Founding nation" here is the robots' learned origin (brief §4 item 1; `DR-11`, rulings L450–458).
2. **A composition chosen for the city's function**, by real-world space, astronomy and communications heritage, with the Sinian Federation alone in the Primary tier (census L448, L452; brief §4 item 4). Its 24 rows (1 Primary, 14 Significant, 9 Notable; census L448–450, counted by hand) are weighting, not traits (`DR-12`, rulings L472–474).
3. **The dome summit:** ~4,093 m, mean annual −54 °C, calm air, polar night ~131 days (contract L138); a continental site with no hard edge, so its extent is derived only (extent L529–537).
4. **A restricted settlement inside a nation founded on bonds between robots and the humans who loved them** (physiology L86–90, L352–358). Every national baseline that assumes humans and robots living side by side (the human-robot relations baseline, L377; the mixed ossuary, L80–84; robots' leisure history, L352–362) has no co-resident human half here.

**Which later findings will depend on the exceptional property** (so a later reader can tell which technique transfers):
- every **general-population** finding: the general population is entirely robot, so every phase question about the majority population is a question about robots (runbook L2476–2478) [property 1];
- every **household, partnership and kinship** finding: robot kinship runs on shared experience (physiology L418), and a resident's human partner cannot live here [properties 1, 4];
- every **daily-rhythm** finding: overnight recharging gives the whole population a shared night (physiology L334–338), and the polar night falls on a population that is all resting [properties 1, 3];
- every **capability and hazard** finding: altitude binds visitors, never residents; cold is a preparation problem for robots, with real costs, never a gate (physiology L9, L38–57, L489–491, L497–507) [properties 1, 3];
- every **composition-based** finding, which is downstream of the function (contract RF-3, RF-10) [property 2];
- every finding on **death and disposal**, which is reserved (contract row 34; RF-201) [properties 1, 4];
- the **extent**, which cannot diverge from the population band on admitted lines [property 3].

A technique that works here because no humans live here does not transfer to a mixed city, and the finding that uses it must say so.

---

## 4 · 0.3 Gate 0 — completion claims and open questions, reconciled against the files

Gate 0 (QA L102–108): reconcile the completion claim against the file, and the file's open-questions list against what has been resolved since; read scope words and forward references too. Each row lists what the file actually contains.

| # | File and claim | What the file contains | Result |
|---|---|---|---|
| G0-201 | Contract L12: "PROPOSED; not declared complete." | 660 lines: §1 canon opened; §2 the pre-flight checklist; §3 57 rows in four categories; §4 the G1–G8 table; §5 the spec's line dispositions, L1–261, ending "COVERAGE: Kunlun.md 1-261, no gaps, no overlaps" (L448); §6 provenance rows 58–74; §7 datasheet differences rows 75–86; §8 RF-1 to RF-24, REQ-1 to REQ-19, Q-1 to Q-23; §9 single-reader finds; §10 splits settled. | **Matches.** Nothing in it claims completion. Its verdict "proceed" (L168) states inputs present, not completion. |
| G0-202 | Contract L9: Round 2 "UNANIMOUS — CLEARED TO WRITE". | A tool result; the tool and its output are not on this list. | **Not checkable here.** Recorded as a claim, not verified. |
| G0-203 | Contract REQ-17 (L546): the census cross-check is missing. | Census L529 now read: 0 / 148,497 / 148,497; extent L627 reads 148,497. | **RESOLVED since:** the census row matches the spec's Census I and the datasheet's "exact match" (DS L11). |
| G0-204 | Contract REQ-8 (L537): what altitude and cold do to robots. | Physiology L9 (no respiration; vacuum-capable), L379 (unaffected by the altitude and cold that would kill a human), L11–16 (cold's costs: permanent capacity loss from recharging below freezing; capacity 50–60% by −20 °C; embrittlement and solidifying lubricants below −40 °C; safer moving than resting), L38–57 (clothing as preparation; a gradient, never a gate), L489–491 (warmth costs siligel), L497–507 (cold can kill where it degrades the gel brain or energy cell; never write how or below what temperature). | **PARTLY RESOLVED.** Altitude: no effect on residents. Cold: real costs, handled as preparation. The detail sits in the companion cold file, not on this list (REQ-203). The contract's reading "constraints on equipment, supply and visitors, never residents' bodies" (L142) needs one amendment: cold does bear on robots' bodies, as preparation and cost, not as a gate (Q-210). |
| G0-205 | Contract Q-5 and RF-6: were there ever humans at the founding? | Physiology L379: the answer "that no humans live there, by settled protective policy, not by ambiguous attrition" closes an earlier spec question about whether a human community "has survived". | **Not resolved.** L379 settles the present, not the past. The founding question stays the developer's (`DR-16`). L379's wording confirms the spec once framed a human community, which supports reading the human-founding lines as revisit items. |
| G0-206 | Contract REQ-18 (L547): the city's own pre-war power source. | Physiology L63–65 ("Engine power"); brief §4 item 12 (charge is electric charge from the supply). No line names Kunlun's supply. | **Open.** |
| G0-207 | Contract REQ-2 (L531): the language supporting tier, to be computed at Step 0. | DS L26 gives a set computed 2026-11-03 (English, Mandarin, Russian, French, Japanese) from two research-log files not on this list. | **Open at this step.** The figures cannot be verified from admitted lines, and the set is unstable at one boundary (RF-208; Q-209; REQ-204). |
| G0-208 | Contract Q-9 (L562): the ±3 window and the Notable rows. | Rulings L551 (`DR-19`): the window "Gates the **Notable** tier only." Census L450 lists 9 Notable rows. | **Open.** Brief §4 item 4 names two exemptions for Kunlun's composition, neither of them the window. |
| G0-209 | Contract RF-21 / Q-19: the nation count. | Census L452 says the population draws from 19 nations (its wording carries a demonym and is not quoted); L529 "curated 19-nation"; L562 "curated 19-nation population"; the rows L448–450 hold 24 nations. | **Still stale, now in three more lines** (the census note and two census cells as well as the spec). The rows govern. Q-206. |
| G0-210 | Census L452 note: "Kunlun's population (123,449, entirely robot)". | Census L529: 148,497, with "+11,777 R" (`DR-68`) and "+13,271 R" (`DR-90`). Checked by hand: 123,449 + 11,777 = 135,226; 135,226 + 13,271 = 148,497. | **Stale note** against its own table row. The row governs (`DR-4`). Q-206. |
| G0-211 | Census L5: "figures reflect the last complete census taken before the outbreak of hostilities", against L21–23: "Census I is the peak; Census II is post-orbital-migration." | Both are in the header block; Kunlun has no Census II row (L562). | **For Kunlun, consistent:** its only census is Census I. Recorded because the header line, read alone, would suggest a later census governs. |
| G0-212 | Extent L539: "the extent run is COMPLETE, not 30% done ... There is no remaining Gate 11 work on the 25." | L601 "THE TABLE — required area at the band, all 25"; L627 Kunlun's row at 148,497 / 15 / 21. | **Matches for Kunlun:** the row is present and carries the live Census I figure. |
| G0-213 | DS L3: "Kunlun's own ULM pass has NOT started; no Step 0 declaration exists." | Contract L5, L12: Step −1 ran 2026-11-29; this is Step 0. | **Stale** (understates progress). Live state governs. DD-201. |
| G0-214 | Contract REQ-1 (L530): end rulings span 386–417 at L413 in later briefs. | This brief's list again admits 386–417, and L415 again carries the symbol token. | **Not applied.** Recorded; the token was not reproduced or used. REQ-205. |
| G0-215 | Runbook L2467: "`Disciplines/` *(five files, listed below)*". | 0.2 (L2473–2486) lists `00b`, `00d`, `00f` to read, plus the physiology file (not in `Disciplines/`), and names two more files as NOT read (removed by `DR-14`, rulings L493–495). | **Stale count:** three `Disciplines/` files are read now, not five. Q-205. |
| G0-216 | `DR-15` follow-on (rulings L508): "`01` L500 still defines the substitute as running via the RWBEM file → `DR-15a`". | `01` L502–503 now reads "Real-world comparables, via the ULM's own Step 3 research (`00_RUNBOOK.md` Step 3; `DR-15`)". | **RESOLVED since** (and the line has moved from L500 to L502). |
| G0-217 | `DR-14` (rulings L494): "`00_RUNBOOK.md` Step 0.2 still listed both files". | Runbook L2479–2483 now marks both as NOT read in a ULM pass. | **RESOLVED since**, as L495 records. |
| G0-218 | `DR-10` (rulings L445–446): "Confirm if narrower. → `DR-10a`." | No admitted line gives `DR-10a`'s outcome. | **Open as far as this list shows;** no developer-vision line is used either way (contract row 72). |
| G0-219 | `DR-8` (rulings L414–416): "Already applied" to this city's datasheet set (Phase 6, 7 and 10 sheets flagged PROVISIONAL). | Those sheets are not on this list. | **Not checkable here.** |
| G0-220 | DS L7: "MUST-OPEN coverage ... **3 of 3** addresses". | The field guide it counts against is not on this list. | **Not checkable here.** |
| G0-221 | Run modes L53, L99, L109: other cities closed "for the whole pass" (corrected 2026-11-19 from "until Step 6"); §4 L117–118 still says Gate 6 "runs LATE, at Step 7", with a note that its against-siblings half has moved to the terminal check. | Both statements are in the file; the note reconciles them. | **Consistent as annotated.** No in-run sibling read follows from either. |
| G0-222 | Runbook L2502–2504 says its six-item order restates run modes §2. | Run modes item 4 (L83) adds "founders from `Founding_Register.md` only" and "never the Background-Lore vignettes or Course of Events"; the runbook's item 4 (L2506–2507) omits both qualifiers. | **The restatement is shorter than its source.** The source governs, as the runbook itself says ("open that file rather than trusting the six items below as a paraphrase"). Used in §5. |

---

## 5 · 0.4 The read order

The order is run modes §2's (L76–85), restated at runbook L2506–2508; the source's wording governs where they differ (G0-222).

| # | Item | Which admitted file serves it at this step |
|---|---|---|
| 1 | Specs and physical facts | The spec is not on this list; its lines reach Step 0 through the Step −1 contract's line dispositions (entry 13, §5 L255–448) and G2 row (L245). Physical facts of the population: the robot physiology file (entry 5). The physical extent: the extent file's row (entry 10, L627). The datasheet (entry 14) is DEMOTED, citation-only (contract row 67). |
| 2 | Symbol assignment | **Not opened, by ruling** (`DR-8`, rulings L386–402): deferred to Phase 10 (L399). The exposure at L415 is not used. |
| 3 | Composition, census, and population change across snapshots | The census at its four spans (entry 9: tiers L35–38, Kunlun's tiers L444–450, its note L452, its Census I row L529, its humans-only note L562); `DR-12` (rulings L463–475); brief §4 items 3, 4, 7, 8. **Change across snapshots:** Kunlun has no Census II row (L562); the two later rises on L529 are arithmetic, not migration (brief §4 item 3); no earlier-state comparison runs in-run (brief §4 item 10). |
| 4 | Founding (founders from the Founding Register only) and events (never the Background-Lore vignettes or Course of Events) | The Register is **not on this list** (REQ-201); founders are taken from brief §4 items 1 and 4 and the contract's account of Register L64 (G4, L247). The real station's operator is a coordinate only (`DR-19`, rulings L552). Events: national, from the era README and timeline (entries 7, 8); Kunlun's own G6 is absent (contract L249); histories and founding dates come after the ULM (`DR-16`, rulings L510–524). |
| 5 | The sibling set's differentiation instrument, if one exists | **Write-only in-run** (run modes L105; `01` L512–514): the pass adds its own column at its end and reads no other column. Not opened. |
| 6 | **LAST: this location's own completed culture material**, as a CHECK, never as an input | **Named, not opened:** the city's prior full extrapolation (contract L66, citing spec L222–223, L259–260), its local-culture, robot-culture, personality, megasheet and vision files (brief §2). Read at **Step 5**, after the pass has produced its own findings: "A match is corroboration. A mismatch is a finding site." (run modes L72–74). |

---

## 6 · 0.5 Reserved decisions, as numbered reserved findings

Each: what was found, what it would decide, and that it is **not adopted here**. The contract's reserved rows 32–48 and RF-1 to RF-24 stand; these are new or sharpened at Step 0.

- **RF-201 — Disposal of the dead in a robot-only city.** **Found:** a national ossuary is mixed, the bones of robots and of "THE HUMANS WHO'D LOVED THOSE ROBOTS" (physiology L80–84); robot death is episodic, "many at once, or none for a long while" (L103–107); the mortuary question is deferred nationally (L142–170). Kunlun has no humans (L379). **Would decide:** what Kunlun does with its dead, and whether a resident's human partner can ever rest beside her. **Not adopted;** disposal of the dead is reserved (contract row 34).
- **RF-202 — The orbital threshold, sharpened.** **Found:** the census itself labels Census I "Pre-Orbital" (census L17); the README puts the Census I → II boundary at ~2688, with the national tower's completion and the orbital tier's opening (L49–53); the timeline allows ±~20 years on that date (L47–51); the city relays to orbital structures (contract G3). **Would decide:** whether the city's height sits before or after the orbital tier opened. **Not adopted;** Q-203.
- **RF-203 — What exclusion costs the excluded (the Restricted modifier's third question).** **Found:** humans are kept out "the way people keep each other out of a minefield" (physiology L379); the nation was "founded by sorting people according to whom they loved" (L87–89). **Would decide:** the cost of the prohibition to the humans tied to Kunlun's residents, and to residents themselves. **Not adopted;** a phase question, and partly law (DCI).
- **RF-204 — What cold costs a resident.** **Found:** physiology L11–16 (capacity, recharging, materials below −40 °C), L489–491 (warmth costs siligel), L497–507 (death threshold, write rule). Kunlun's mean is −54 °C (contract L138). **Would decide:** the capability profile's deficit address and much of daily life. **Not adopted;** the companion cold file is not on this list (REQ-203). Binding write rule carried into the pass: a robot left in the cold **can** die; never write how or below what temperature (L506–507).
- **RF-205 — Living memory of the founding.** **Found:** robots "live for centuries" and those present at the founding are "still fully active" ~50 years on (timeline L181–184); "a single individual spans more of the divergence" (physiology L215). **Would decide:** whether residents at the height include robots who remember the city's beginning, and how the Act 1 → Act 2 consolidation reads inside one life. **Not adopted;** founding dates and histories come after the ULM (`DR-16`, rulings L512–523).
- **RF-206 — A shared night under the polar night.** **Found:** overnight recharging, so "the polar night falls on a population that is *all* resting, together" (physiology L334–338); a charging robot dreams (L456–457); polar night ~131 days (spec L117–120, via contract L342). **Would decide:** the daily and seasonal rhythm. **Not adopted;** phase material.
- **RF-207 — The extent is not independent.** **Found:** extent L529–530; §2 line 4 above. **Would decide:** whether any extent-band divergence finding is possible for Kunlun. **Not adopted;** Q-202.
- **RF-208 — The language supporting tier is unstable at one boundary.** **Found:** DS L26: English 17.8–19.0 is "largest" at mid-points, Mandarin 15.1–20.8 overlaps it, Japanese is 7.3. Japanese is within 12 points only while the largest group is at or below 19.3; at Mandarin's upper end (20.8) it would fall out. **Would decide:** whether Japanese is in the supporting tier, and which group is largest. **Not adopted;** Q-209, REQ-204.
- **RF-209 — Robots born at Kunlun.** **Found:** a functional fabrication chamber "had already been shipped to and installed in almost every city in the country", with one named exception that is not Kunlun (physiology L432; the exception at L409). The city's scientists and engineers co-staffed the outpost that built chambers (contract row 21). **Would decide:** how a robot-only city renews itself, and whether a robot can be "from" Kunlun by build as well as by immersion. **Not adopted;** PA-205, Q-208.
- **RF-210 — Build and senses lean toward the community's needs.** **Found:** body type is statistically weighted by local economic character (physiology L424); senses follow the same rule; which way a place's robots' senses lean "is that place's own finding, from its own needs, written as a tendency" (L448). **Would decide:** a statistical tendency in residents' build and senses. **Not adopted;** a phase finding, never an identity marker.
- **RF-211 — Leisure as the proof that leaving worked.** **Found:** physiology L352–362 (leisure was granted by loving partners before the exile; in the Federation it is a fact of life); L364–371 (the share of a working life not spoken for by survival varies by city; Kunlun's own figure is in a file not on this list). **Would decide:** what a robot-only city does with time that belongs to nobody. **Not adopted.**
- **RF-212 — The national human-robot baseline has no in-residence form here.** **Found:** "egalitarian, skewed in favor of robots" is the national default (physiology L377); at Kunlun it can apply only in relation (the outpost, the neighbor, visitors who cannot enter). **Would decide:** how Kunlun's residents relate to humans at all. **Not adopted.**
- **RF-213 — A real-site skiway.** **Found:** DS L24 cites a real-world airstrip list giving a skiway at the site (source not on this list; DS DEMOTED). Inherited station infrastructure is admissible as such (contract L54, `DR-24`). **Would decide:** air access (G5). **Not adopted;** Step 3 to verify.
- **RF-214 — Siligel supply.** **Found:** siligel is mined, then synthesized in cities with processing plants, then shipped; "Which cities mine or process is each city's own question, from its own geography" (physiology L471–482). No admitted line gives the ice thickness under the dome or any exposed rock. **Would decide:** whether Kunlun receives, processes or mines. **Not adopted;** PA-206, REQ-209.
- **RF-215 — Smoking, coolant and glitch-coolant are national institutions with local variation** (physiology L273–325). **Would decide:** nothing at Step 0. **Not adopted;** the drinking scene waits for the cultural synthesis (brief §4 item 12). The physiology file's city examples on that axis are other locations' lines and are not used.
- **RF-216 — The Act of every inheritance call.** **Found:** `01` L400–404 (the instrument is act-blind; Determined widens in Act 2). **Would decide:** which elements are Determined by the parent rather than Inflected or Originated. **Not adopted as findings;** PA-207 sets the default.
- **RF-217 — Courtship and sexuality vary by city** (physiology L393: customs differ city to city; the meaning does not). **Would decide:** a local custom. **Not adopted;** phase material.
- **RF-218 — The Step −1 reserved rows stand unchanged:** names of people; the official name; disposal of the dead; faith and holidays; dishes, music, dress, games, slang and drinking; government, justice and law (including enforcement of the prohibition); founding dates and histories; the Band 4 decomposition; the symbol pair; the observatory's record; the cold record; the named character's connection; reachability and DLC design; the treaty's regional framework (`DR-17`, rulings L526–532); a robot's charge; the human-founding lines; developer-vision notes (contract rows 32–48).

**What would foreclose them:** writing any of these as a finding before its ruling or stage (for faith, law, dishes and music: before their stages; for the symbol: before Phase 10; for the decomposition: before all 38 cities finish ULM, CST and RWBEM, rulings L237); building the pass's spine on one of them (`01` L439–441); or stating a figure for them that no admitted line gives (for cold: a temperature; for siligel: a source).

---

## 7 · 0.6 Provisional assumptions about an unwritten parent

Physical constraint is preferred over provisional inheritance wherever the choice exists (`01` L436–438: "the ice sheet will not be retconned"). Each is numbered, with what would overturn it. A finding that rests on one must carry its tag (`01` L433–435).

- **PA-201 — Language: Determined.** The parent supplies the dominant language (Hawaiian, later the national language) everywhere; the city's supporting tier comes from the 12-point rule (brief §4 item 6). *Overturned by:* nothing expected (national rulings); the supporting tier itself is open (RF-208).
- **PA-202 — Currency and calendar: Determined, form unknown.** `01` L413 lists them as things a parent fixes. No admitted line gives either. The pass assumes they are national and invents no local version. *Overturned by:* a parent pass giving a local variant (unlikely by `01` L413).
- **PA-203 — The human prohibition rests on a physical fact first, on law second.** The fact (a human would die; physiology L379) is a physical constraint and is used as such; who enforces it waits for the DCI (contract RF-7). *Overturned by:* a ruling that makes the prohibition a local ordinance with a local author, which would make it Originated rather than physically grounded.
- **PA-204 — Power.** The national grid existed and carried overflow to the airport outpost (contract row 22); a robot's charge is electric charge from the supply (brief §4 item 12); 148,497 residents recharge overnight (physiology L334). The pass assumes the city's demand (physical) and assumes nothing about its source. *Overturned by:* REQ-18 / G0-206 answered.
- **PA-205 — Kunlun has at least one fabrication chamber,** because almost every city does and the one named exception is elsewhere (physiology L409, L432). *Overturned by:* a developer ruling that Kunlun is a second exception (Q-208).
- **PA-206 — Siligel arrives by shipment** unless Kunlun's own geography gives it workable sources (physiology L471–482). This is the claims-least assumption: it invents no mine. *Overturned by:* Step 3 finding rock or workable ice-covered quarries within reach (REQ-209).
- **PA-207 — Act 2 by default.** At its height, written as an overall average, the city sits mostly in Act 2: residents are of the Federation; origin is ancestry, not identity (README L20, L26–28). *Overturned by:* the developer placing Kunlun's height in Act 1, or a finding that needs an Act 1 reading (it must then say so).
- **PA-208 — The parent's tower-regulated grid and the orbital tier are national context, never differentiators** (README L55–57). *Overturned by:* nothing at the frame; the orbital question is RF-202.
- **PA-209 — National baselines are inherited and inflected, not re-derived:** human-robot relations (physiology L377), robot leisure as a fact of life (L356–358), kinship by shared experience (L418), sex as the highest form of trust (L389–393), Personality, Build and Language set at fabrication (L420–426). *Overturned by:* a national ruling changing the baseline.
- **PA-210 — The subnet supplies the road (Hwy 37) and the network around the city** (contract G5); the subnet's own character is not assumed (one-location law; its nickname is geographic only, `DR-13`). *Overturned by:* a subnet pass whose network facts differ (Gate P, `01` L445–447).
- **PA-211 — The national mortuary question stays open** (physiology L142–170); the pass assumes no national disposal custom. *Overturned by:* a national ruling.

**Registration:** these assumptions should be registered where the parent's eventual pass will see them (`01` L442–443); the orchestrator holds where that register is (REQ-206).

---

## 8 · Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs |
|---|---|---|---|
| DD-201 | DS L3: "Kunlun's own ULM pass has NOT started; no Step 0 declaration exists." | Contract L5, L12: Step −1 ran 2026-11-29; Step 0 is now running. | Live (the datasheet is dated). |
| DD-202 | DS L3–4: the shared pointer text sits in the middle of a sentence, so the line reads "This is 📎 *Files cited...* ... bibliographic/census fact only". | The pointer convention elsewhere puts it at the very END of a file (`06` L441, `01` L590, run modes L180). | A formatting defect in the datasheet; no fact is changed. |
| DD-203 | DS L11: Census I 0 H / 148,497 R / 148,497, "cross-verified ... exact match"; it also quotes a superseded single-origin wording. | Census L529: 0 / 148,497 / 148,497. | **Agrees** on the figures; the quoted wording is not used. |
| DD-204 | DS L12: Census II absent, cited to census L675, L677. | Those lines are outside the admitted spans. Census L562 (admitted) says Kunlun does not appear in a humans-only table. | The absence stands (contract row 26); the datasheet's citation could not be checked here. |
| DD-205 | DS L14: extent row as a "2026-09-05 snapshot": Census I 123,449; **12 km²** at 10,000/km²; **18 km²** at 7,000/km². | Extent L627: 148,497; **15**; **21**. | **Live.** The extent table now carries the live Census I. |
| DD-206 | DS L14: its own arithmetic on the live figure: "148,497 ÷ 10,000 = **13.5 km²**; 148,497 ÷ 7,000 = **19.3 km²**". | Checked by hand: 148,497 ÷ 10,000 = **14.85**; 148,497 ÷ 7,000 = **21.21** (the live table rounds to 15 and 21). The datasheet's 13.5 and 19.3 are what 135,000 would give. | **Live; the datasheet's arithmetic is wrong.** Q-207. |
| DD-207 | DS L14 cites extent L84 (the density band), L249, L578, L587, L631. | Outside the admitted spans. | Not checked. |
| DD-208 | DS L15 labels the real station and its operator "Coordinates / real-world basis". | The station's builder is a coordinate only, never a cause, identity, founder or tie (`DR-19`, rulings L552; contract L44). | Live standing: a coordinate only. The operator is not reproduced here. |
| DD-209 | DS L16: era from a quick-reference sheet not on this list. | README L1; timeline L1: 2564–2812. | Agrees. |
| DD-210 | DS L17: the subnet with its nickname. | `DR-13` (rulings L477–480): the nickname is geographic only. | Agrees; the nickname is not reproduced (it is demonym-shaped). |
| DD-211 | DS L21: "corroborated" by a physiology quick-reference sheet. | Physiology L379, L408 (the file itself). | Agrees. |
| DD-212 | DS L25: READER annual mean **−53.9 °C**; "every full year 1991–2025" beside "21–21 years per month". | The mean of DS L25's own twelve monthly values: sum −647.5, ÷ 12 = **−53.96 °C**, which rounds to **−54.0**; the contract's G2 (spec) is −54.0 (L245). | Minor. The READER annual may be computed from daily data; the year-count wording is internally unclear. The spec's −54 °C stands (contract L138). |
| DD-213 | DS L26: the language supporting tier, set 2026-11-03. | Contract REQ-2 (L531): to be computed at Step 0; the sources are not on this list. | Unverified here; RF-208. |
| DD-214 | DS L28–29: "none of this exists until Kunlun's own Step 0 actually runs." | This Step 0 is running. | Live; the statement was true when written. |

---

## 9 · Reserved findings, requests and questions for the developer

**Reserved findings:** RF-201 to RF-218, in §6 above.

### Requests (REQ)

- **REQ-201 — The Founding Register's Kunlun row on the next list.** **Missing:** the brief names the Register as "entry 5"; entry 5 is the physiology file. **Holds back:** G4's own primary read. **Did instead:** used brief §4 items 1 and 4 and the contract's account of L64. **Sensitivity:** founders come only from the Register.
- **REQ-202 — The rulings lines the brief calls "on your list".** `DR-24` to `DR-26`, `DR-28`, `DR-34` (L780), `DR-94` (L1612), `DR-100`, `DR-144`, `DR-146` are outside the five admitted spans. **Did instead:** used them only as the brief and the contract state them. **Sensitivity:** moderate; either add the spans or drop "on your list".
- **REQ-203 — `Robot_Cold_Physiology.md`** (physiology L11–16). **Holds back:** Phase 1 and every hazard finding (RF-204). **Did instead:** used only what L11–16 quote.
- **REQ-204 — The language-set sources** (DS L26 cites two research-log files) **and the spec's per-nation rows (L54–77)**, to compute or verify the supporting tier at Step 0 (contract REQ-2). **Holds back:** Phase 2. **Did instead:** nothing computed; the boundary problem is recorded (RF-208).
- **REQ-205 — End rulings span 386–417 at L413** (the contract's REQ-1, not yet applied). **Holds back:** nothing. **Sensitivity:** keeps a symbol token out of readers' admitted sets before Phase 10.
- **REQ-206 — Where to register the provisional assumptions** (PA-201 to PA-211) so the parent's pass sees them (`01` L442–443). **Holds back:** Gate P later.
- **REQ-207 — A definition of the extent band.** `01` §2.1 defines bands by population only; no area thresholds are given. **Did instead:** set the extent band equal to the population band, derived (§2 line 4).
- **REQ-208 — The census table header for L529** (outside the admitted span). **Did instead:** read L529's three figures as humans / robots / total, consistent with its own "+0 H / +11,777 R" note and the contract (L45). **Sensitivity:** low.
- **REQ-209 — The ice thickness and any exposed rock at the site** (Step 3 research), for the siligel question (PA-206, RF-214).

### Questions for the developer (Q)

Every answer below is a recommendation and is PROVISIONAL until the developer rules.

- **Q-201 — Add the Restricted modifier?** Kunlun forbids human presence (physiology L379); `01` L138's Restricted modifier asks who may not enter, who decides, and what exclusion costs the excluded. **Recommended answer (PROVISIONAL):** yes, **Settlement + Restricted**, with the "sacred" half of the label not invoked until faith's stage. Its second question (who decides) waits for the DCI.
- **Q-202 — Kunlun's extent band, when its extent is derived from its population.** **Recommended answer (PROVISIONAL):** declare extent band 4 as derived, say that no divergence can be measured on admitted lines, and run no divergence finding until a site footprint exists that does not come from dividing the population by a density.
- **Q-203 — The orbital threshold (the contract's Q-2, with two more lines).** Census L17 labels Census I "Pre-Orbital"; README L49–53 puts the Census I → II boundary at ~2688 with the orbital tier's opening; the city relays to orbital structures. **Recommended answer (PROVISIONAL):** one document at the city's height, as an overall average, with the orbital relay in frame. Census I fixes the size as a design maximum, not the date (`DR-4`, rulings L216–218), so "Pre-Orbital" names the census, not the pass. If orbital structures existed only after the tier opened, say so, and the relay becomes a later-height feature inside the same document.
- **Q-204 — The brief's two reference slips.** "Founding Register (entry 5)" and several rulings "on your list" (REQ-201, REQ-202). **Recommended answer (PROVISIONAL):** correct the next brief; nothing in this frame rests on a line not read except through the orchestrator-verified results and the contract.
- **Q-205 — Runbook L2467's "five files".** **Recommended answer (PROVISIONAL):** amend to "three files" (`00b`, `00d`, `00f`), since `DR-14` removed two (G0-215).
- **Q-206 — Stale census text.** L452 (123,449; "19" nations), L529 ("19-nation"), L562 ("19-nation") against the 24-row table and the 148,497 row. **Recommended answer (PROVISIONAL):** update the three lines at the next census edit; the rows govern meanwhile.
- **Q-207 — The datasheet's arithmetic.** **Recommended answer (PROVISIONAL):** correct DS L14 to 14.85 km² and 21.21 km² (or cite the live 15 / 21), and drop the 2026-09-05 snapshot figures or label them history.
- **Q-208 — Does Kunlun hold a fabrication chamber?** **Recommended answer (PROVISIONAL):** yes, by physiology L432 (almost every city; the one named exception is elsewhere). Confirm, because a robot-only city's renewal rests on it.
- **Q-209 — Which language group is Kunlun's largest, and is Japanese in its supporting tier?** **Recommended answer (PROVISIONAL):** compute on range mid-points, as DS L26 did: English (18.4) is largest, Mandarin (17.95) is within it, and Japanese (7.3) is 11.1 points under, inside the 12-point line. Record that at Mandarin's upper end Japanese would fall out, and verify the nation-to-language mapping (recalled, not verified, by DS L26's own note).
- **Q-210 — "A robot is unaffected" (spec L91 via the contract; physiology L379) against the cold file's costs (physiology L11–16).** **Recommended answer (PROVISIONAL):** read "unaffected" as "not endangered by the altitude, and not barred by the cold": the cold is a preparation problem, a gradient never a gate (L47–57), with real costs to capacity, recharging, materials and siligel. A robot left in the cold can die; never write how or below what temperature (L506–507). Amend the contract's "never residents' bodies" (L142) to "as preparation and cost, never as a gate".

---

## 10 · PROOF blocks

*Note: the PROOF blocks for entries 7, 9, 12 and 14 must each be followed by an EXEMPT line, so those four blocks are placed first. The other ten follow in list order, so that nothing is written after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/README.md
LRANGE: FULL
LINES: 70
L1: # The Second Interwar Period — **2564–2812**
LMID: > Amundsen Tower. Their being fully interconnected further defined their sense of national identity in who
LLAST:    environmental setting · local struggles and hardships · local goals · local sensibilities and habits.*
QUOTE: **THE ERA SPANS BOTH ACTS AND IS MOSTLY ACT 2.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Official_Population_Census.md
LRANGE: 1-41,444-452,529,562
LINES: 52
L1: # Federation of Tepenia — Official Population Census
LMID: 
LLAST: *Kunlun's population remains entirely robot after its 2026-07-06 re-resolution (no longer single-nation Chinese, now a curated 19-nation population), so it does not appear in this humans-only table.*
QUOTE: Where a nation is named as a city's founder in `Founding_Register.md`, its row carries the tag "(founding wave)"; the tag says nothing about when people arrived.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 203-252,386-417,437-481,486-533,538-553
LINES: 191
L1: ## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE. SPREADS AND SUB-LOCATIONS ARE DEFERRED.**
LMID: **Developer, verbatim:** *"The robots definitely do carry a national origin, because in the process of learning and
LLAST: | **Confirmed** | Argentina → Marambio · Esperanza · Belgrano. Australia → Casey · Davis · Mawson |
QUOTE: A location is characterized **at its full Census I figure.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_0.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED
LMID: | Coordinates / real-world basis | Kunlun Station (China / CHINARE), Dome A (Dome Argus), East Antarctic Plateau, ~80°25′S, 77°07′E | `Specs/Kunlun.md` L20 |
LLAST: asymmetry check, reserved decisions — none of this exists until Kunlun's own Step 0 actually runs.
QUOTE: Same arithmetic on the live Census I 148,497 *(computed here, not in the source)*: 148,497 ÷ 10,000 = **13.5 km²**; 148,497 ÷ 7,000 = **19.3 km²**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2455-2522
LINES: 68
L1: # Step 0 — Frame
LMID: **0.3 Run Gate 0** — reconcile any completion claim against the file, **and the file's own open-questions list
LLAST: 
QUOTE: A prior pass's *conclusions* about this same location are not evidence about it.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/06_Worked_Example_Provenance.md
LRANGE: FULL
LINES: 441
L1: # Worked-Example Provenance — which rules carry which location's answers
LMID: sessions — only this run's own output, listed here for the benefit of any *later* same-location re-run.
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/06_Worked_Example_Provenance.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **Before the mandatory read, check this manifest for your subject location.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/01_Frame_Typology_and_Inheritance.md
LRANGE: FULL
LINES: 590
L1: # Frame, Typology, and Inheritance
LMID: | **Resettled** | What did the second population inherit and misread? *(Never a real station's people, `DR-28`.)* |
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/01_Frame_Typology_and_Inheritance.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **State the choice explicitly in the Temporal frame line, even when it is simply "the default."**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md
LRANGE: FULL
LINES: 180
L1: # RUN MODES — WARM and COLD, defined
LMID: 
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/Run_Modes_Warm_and_Cold.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **THIS CITY'S OWN CULTURE MATERIAL IS READ LAST, AND READ AS A CHECK.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md
LRANGE: FULL
LINES: 507
L1: # Robot Physiology and Cultural Practices
LMID: > actually be, worked from what a robot is physically made of, with published sources.
LLAST: > write that a robot left in the cold **can** die, never how or below what temperature.
QUOTE: This is **not** anti-human sentiment, animosity, or exclusionary policy in the ordinary sense — it is a genuine safety measure.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Repo_Scope.md
LRANGE: FULL
LINES: 32
L1: # Repo Scope — A Binding Law
LMID: - **Questline/plot-branch structure** — the specific steps, choices, and branches a player or reader moves through. This repo holds *what happened and why*; it never holds *what a player does about it*. (See the existing, narrower version of this principle: `feedback_backstory_not_questline_scope` memory.)
LLAST: Before adding or porting content here, ask: does this tell you *when*, *where*, or *who*? If the honest answer is "it tells you *how to play/read it*" or "*what mechanically happens next*," it's out of scope — note its existence if useful for cross-reference, but don't port the content itself.
QUOTE: Location facts: geography, founding history (GPS-fact-only per `No_National_Stereotypes.md`), physical routes and infrastructure.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/Timeline.md
LRANGE: FULL
LINES: 825
L1: # The Second Interwar Period — Timeline (2564–2812)
LMID:     Midpoint. A B-Story that IS the start of the Tower is visibly tied to a
LLAST:   Reference.md` as beats are developed, to keep all documents consistent.
QUOTE: The Falkland Treaty is signed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md
LRANGE: 522-540,601-604,627
LINES: 24
L1: # 10 · ⭐⭐⭐ THE OTHER 25 — and **why Gate 11 cannot catch them**
LMID: 
LLAST: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
QUOTE: **So Gate 11 inverts: population ÷ band = REQUIRED area, then ask what the site has.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-109
LINES: 14
L1: # Part I — The carried gates
LMID: **Gate 0 — Does the completion claim match the file?** Cheapest gate, highest yield, **fails in both
LLAST: 
QUOTE: **Gate 0 — Does the completion claim match the file?**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: **Not an Installation:** no city is typed Installation because a station stood at its coordinates (`DR-28` D4, rulings L686).