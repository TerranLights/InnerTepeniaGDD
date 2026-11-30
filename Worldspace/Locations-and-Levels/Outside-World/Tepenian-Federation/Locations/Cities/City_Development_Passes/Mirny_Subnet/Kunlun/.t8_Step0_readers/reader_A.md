# Reader A — Kunlun ULM Step 0 (the frame) — T8 Round 1

## 0 · Reading log

- Brief read in full (T8_brief_Step0.md, 138 lines).
- List file `.t8_required_00_Step0.txt` read: 14 entries.
- Entry 1 done: 00_RUNBOOK.md 2455–2522 (68 lines). First "# Step 0 — Frame"; middle (34th = L2488) "**0.3 Run Gate 0** — reconcile any..."; last L2522 blank (checked with sed: `$` only).
- Entry 2 done: 06 whole (441 lines by wc). First "# Worked-Example Provenance — which rules..."; middle (L221) "sessions — only this run's own output, listed here..."; last (L441) "> 📎 **Derivation Mechanisms (line added 2026-10-29...". SUBJECT CHECK RESULT: the manifest has NO section and NO row for this run's subject; nothing quarantined for it in 06. (06 itself says at L346–350 that it "cannot be the front line"; the shape-only scan is the check, not this table. Recorded, not acted on: a scan is outside this reader's list.)
- Entry 3 done: 01 whole (590 lines). First "# Frame, Typology, and Inheritance"; middle (L295) "| **Resettled** | What did the second population inherit and misread?..."; last (L590) "> 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26...". Notes: §6 block format L558–584; §2.1 bands L174–182; §3 status + migration note L297–309; §4.1 neutral default L355–385; §5.2 protocol L429–447; §5.3a L464–508 (items 1 and 2 not run in a pass); §5.4 children L541–550.
- Entry 4 done: run-modes file whole (180 lines). First "# RUN MODES — WARM and COLD, defined"; middle (L90) appears blank (to check with sed); last (L180) "> 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26...". Notes: WARM keeps anti-convergence, drops anti-contamination (L21); drops list L60; §2 read order L78–85; §3 admissible L99–107; §4 peer-free substitutes L124–127; §5 declaration format L136–141. Middle L90 confirmed blank with sed (`$` only).
- Entry 5 done: robot physiology file whole (507 lines by wc; L507 confirmed by sed as the real last line). First "# Robot Physiology and Cultural Practices"; middle (L254) "> actually be, worked from what a robot is physically made of..."; last (L507) "> write that a robot left in the cold **can** die...". Notes: clothing as preparation L40–57; L379 the subject named as a location where human presence is forbidden (altitude + cold lethality; safety, not sentiment); L408 same; build and senses weighted by local need L424, L448; siligel supply chain L471–482 and exothermic processing L484–491; cold can probably kill L497–507; Acts table L219–230 (that passage names the national tower: not reproduced).
  - SELF-CORRECTION (recording law): while locating the file's true last line I ran one `awk` command on this file (L240–254, a search for carriage returns; it returned nothing). The brief forbids `awk` on any file. Recorded here; no content from it is used. All other checks were `wc -l` and `sed -n 'Np'`.
- Entry 6 done: Repo_Scope.md whole (32 lines). First "# Repo Scope — A Binding Law"; middle (L16) "- **Questline/plot-branch structure** — the specific steps..."; last (L32) "Before adding or porting content here, ask: does this tell you *when*...". Note: the universe repo answers when/where/who only (L5–9); location founding history there is GPS-fact-only (L23).
- Entry 7 done: Second Interwar README whole (70 lines). First "# The Second Interwar Period — **2564–2812**"; middle (L35) carries the national tower's name (positional; EXEMPT handling in PROOF); last (L70) "   environmental setting · local struggles and hardships...". Notes: the era is the default frame (L3–5); Acts (L17–28); era mostly Act 2 (L26–28); ~2688 is crowded, incl. the Census I → II boundary recorded as pre-war migration to orbit, not loss (L49–57); "differentiate locally, converge nationally" (L67–68).
- Entry 8 done: Second Interwar Timeline whole (825 lines). First "# The Second Interwar Period — Timeline (2564–2812)"; middle (L413) "    Midpoint. A B-Story that IS the start of the Tower is visibly tied to a"; last (L825) "  Reference.md` as beats are developed, to keep all documents consistent.". Notes: the subject is never named in the file; era 2564 (treaty) to 2812 (war); midpoint ~2688 ±~20 years (L47–52); Break into Two ~2614 (L166); END 2812 (L672–681). Lines naming other locations read as national chronology only; nothing carried.
- Entry 9 done: census at 1–41, 444–452, 529, 562 (one Read per span; 41+9+1+1 = 52 lines). First "# Federation of Tepenia — Official Population Census"; middle (26th = L26) blank; last (L562) "*Kunlun's population remains entirely robot after its 2026-07-06 re-resolution..." (carries a demonym: EXEMPT). Notes: tier definitions L35–38; Section A entry L444–450 (Primary 1 nation, Significant 14, Notable 9); note L452 still states 123,449; Census I row L529: rank 35, Mirny, 0 / 148,497 / **148,497**, with DR-68 (+11,777 R) and DR-90 (+13,271 R) recorded as arithmetic, not migration; L562 the subject is absent from the humans-only table. The Section B table header is outside the admitted span: the column reading (humans / robots / total) is inferred from the row and the DR-68 note's "H / R" form.
- Entry 10 done: extent file at 522–540, 601–604, 627 (19+4+1 = 24 lines). First "# 10 · ⭐⭐⭐ THE OTHER 25 — and **why Gate 11 cannot catch them**"; middle (12th = L533) blank; last (L627) "| **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |". Notes: for these sites "there is no denominator" (L529); Gate 11 inverts to population ÷ band = REQUIRED area (L530); ice buildable (L524–525, L531); header L603 "City | Subnet | Census I | @10k | @7k | Site".
- Entry 11 done: QA file 96–109 (14 lines). First "# Part I — The carried gates"; middle (7th = L102) "**Gate 0 — Does the completion claim match the file?**..."; last (L109) blank (confirmed by sed: `$` only). Gate 0 reads both directions and also reads a tracker's scope words and forward references (L108).
- Entry 12 done: rulings log at 203–252, 386–417, 437–481, 486–533, 538–553 (50+32+45+48+16 = 191 lines). First "## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE..."; middle (96th = L450) "**Developer, verbatim:** *"The robots definitely do carry a national origin..."; last (L553) "| **Confirmed** | ..." (names other locations: EXEMPT; not reproduced here). Rulings in the admitted set: DR-4 (L203–251), DR-8 (L386–416), DR-10 (L437–446), DR-11 (L448–461), DR-12 (L463–475), DR-13 (L477–480), DR-14 (L486–496), DR-15 (L498–508), DR-16 (L510–524), DR-17 (L526–532), DR-19 (L538–553). FINDING: several rulings the brief marks "on your list" (DR-24 to DR-26, DR-34 at L780, DR-94 at L1612, DR-100, DR-144, DR-146, DR-145) are NOT inside these five spans; they are used here only as the brief states them, never as read. See REQ 1.
  - EXPOSURE inside an admitted span: rulings L414–416 (span 386–417) carry one symbol token tied to this city's later datasheets (L415). Read because it sits inside the span; not reproduced, not cited, not used (`DR-8`, L397). The Step −1 contract's REQ-1 asked that later briefs end this span at L413; this brief did not. See REQ 7.
- Entry 13 done: the Step −1 input contract, whole (660 lines by wc; the Read display showed a phantom line 661; L660 confirmed by sed). Read in three parts (1–315, 316–485, 486–661) because of the tool's size cap; nothing skipped. First "# Kunlun — ULM Step −1: the input contract"; middle (L330) "| L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range..."; last (L660) "| Effective altitude (L91, L150) | carried, basis unstated |...". Notes: status PROPOSED (L12); Tier 0 present (L42–46); Band 4 (L45); frame inferred, orbital threshold open (L49–58); generators (L60, §4 L240–251); type Settlement, no modifiers (L113); configuration EXCEPTIONAL in three ways (L135–143); spec dispositions §5 (L255–448); datasheet differences rows 75–86 (L476–493); RF-1–24, REQ-1–19, Q-1–23 (L497–576); splits (L619–660).
- Entry 14 done: Step 0 datasheet, whole (29 lines by wc; the display's line 30 is the phantom; L29 confirmed by sed). First "# Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED"; middle (L15) names the real station and its operator (positional; EXEMPT handling in PROOF); last (L29) "asymmetry check, reserved decisions — none of this exists until Kunlun's own Step 0 actually runs.". Notes: DRAFT Tier C (L3); Census I row (L11); Census II absent (L12); extent snapshot and own arithmetic (L14); climate monthly means (L25); language row set 2026-11-03 (L26).
- Positional checks: every L1, LMID and LLAST below was printed with `sed -n 'Np'` and compared against the Read display before writing the PROOF blocks. Two of my first transcriptions were wrong and were corrected from sed: the 06 middle line (L221) begins "sessions — only this run's own output", and the physiology file has 507 lines, not 508.

---

## Canon opened

| # | File | Span | State |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2455–2522 (68 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/06_Worked_Example_Provenance.md` | FULL, 1–441 | ✅ OPENED, read FIRST, before entry 3 |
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
| 13 | `…/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED (three Reads, contiguous, for the tool's size cap) |
| 14 | `…/Mirny_Subnet/Kunlun/Datasheets/Step_0.md` | FULL, 1–29 | ✅ OPENED |

- **REFUSED:** nothing on the list.
- **Not opened:** every file the listed files point to, including the city's spec (served here only through the contract's line dispositions), the Founding Register, the city's prior full extrapolation and other culture material (read last, at Step 5, as a check), the companion cold-physiology file, the symbol files, the infrastructure and relationship files, the `Disciplines/` files (`00b`, `00d`, `00f` are the orchestrator's own read for Step 0, `DR-14`, rulings L496), the memory folder, `Test_Runs/` and the graph output.
- **The `06` subject check (run first):** the manifest has **no section and no row for this run's subject**; nothing is quarantined for it. Recorded with `06`'s own caution (L346–350) that the manifest is the durable record, not the check.
- **Exposure inside an admitted span:** rulings L415 (one symbol token; not reproduced; RF 2, REQ 7).
- **Rule slip (recording law):** one `awk` command was run on entry 5 while finding its true last line; it returned nothing and no content from it is used. The brief forbids it; recorded in the reading log.
- **Graph tool:** not used. The hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6` (brief standing line 3).

---

## 0.1 The declaration block

```
## Frame Declaration

**Location:**        Kunlun (working designation; the official in-fiction name is reserved)
**Type:**            Settlement + (PROPOSED, not adopted: Restricted — see Q 1)
**Population band:** 4 (Urban), approx. 148,497 — all robots, 0 humans (Census I)
**Extent band:**     4, by construction — not an independent measurement (see the arithmetic below and Q 3)
**Status:**          Living
**Temporal frame:**  The Second Interwar Period (2564–2812), the default neutral frame, written at the
                     city's height as one overall picture; pre-war side only. INFERRED Act: 2 (provisional, Q 2).
**Parent:**          The Mirny subnet, within the Federation   [unwritten as a pass — see 0.6]
**Children:**        none written; the Band 4 decomposition is deferred by ruling
**Sibling set:**     the other cities of the Mirny subnet, a relation only — never read, never compared in-run.
                     Substitutes in-run: real-world comparables (Step 3) and the generator-conflict method.
**Written:**         ALONE (default)
**Configuration:**   EXCEPTIONAL — see the typicality declaration
**Run mode:**        WARM
**Other cities:**    CLOSED for the whole pass; differentiation is a terminal check
**Own culture material read at:**  not opened at Step 0; to be read at Step 5, as a CHECK

**Provisional assumptions about the parent:** see 0.6 (PA 1–9)
**Generators available:** G2 present · G3 present · G8 present (downstream of G3) · G4 PARTIAL · G5 PARTIAL ·
                          G6 absent · G7 deferred to Step 3 · G1 deferred to Phase 10
**Generators selected:**  G2, G3, G4 as the three independent anchors; G8 and G5 in support
**Reserved decisions this pass must not foreclose:** see 0.5 (RF 1–17)
```

**Each line, with its source:**

1. **Location.** "Kunlun" is the working designation; whether it is the official in-fiction name is reserved (contract L43, row 33 at L210). People's names are reserved too (contract row 32, L209).
2. **Type: Settlement.** Arrivals were drawn by the site's function, a pull (contract L73); residents are a census population (census L529). **Not an Installation:** no city is typed Installation because a real station stood at its coordinates (`01` L117–119; contract L113). The contract declared **no modifiers** (contract L113), weighing Ruined, Contested and Seasonal only. **This reader adds one candidate the contract did not weigh: `Restricted`** (`01` L138: *"Who may not enter, who decides, and what does exclusion cost the excluded?"*). Human presence is forbidden here as a protective measure (physiology L379; contract L94, L200; brief §4 item 2). Its first question is answered by canon (humans); its second is law and waits for the DCI (brief §4 item 12); its third bears only on visitors. The "sacred" half of that modifier rests on faith material, which waits (contract RF-16). **Not adopted here;** put to the developer as Q 1, with RF 11.
3. **Population band: 4.** Census I, 0 humans / 148,497 robots / 148,497 total (census L529; contract L45). Census I governs (`DR-4`, rulings L211–212, L216–218, L522). Band 4 spans ~50,000–1M (`01` L180). **Deferred by ruling, and said so:** the 3→4 obligation to decompose into sub-locations (`01` L211–214) is suspended until all 38 cities finish ULM + CST + RWBEM (rulings L234, L237, L244–246); the pass writes base-level facts and declares the band "without performing" the deferred analysis (rulings L248–251). The Band 5 distributional analysis does not arise (the figure is below ~1M), and is deferred by the same ruling where it would (rulings L235).
4. **Extent band and the arithmetic.** The extent file's row: Census I 148,497; required area 15 km² at the `@10k` column and 21 km² at `@7k`; site Dome A (extent L603, L627). For an inland site "there is no denominator"; the method is inverted: "population ÷ band = REQUIRED area" (extent L529–530). **The one division the brief asks for, population ÷ extent:**
   - 148,497 ÷ 15 km² = **9,899.8 per km²**
   - 148,497 ÷ 21 km² = **7,071.3 per km²**

   (Check of the row itself: 148,497 ÷ 10,000 = 14.85 → 15; 148,497 ÷ 7,000 = 21.21 → 21, by hand.) **Stated without interpretation, with one method fact:** because the area was computed from the population, the division returns the density the area was computed from, so the extent band cannot diverge from the population band at this step. `01` §2.1 defines the bands by population only (L174–182), so the extent band is declared 4 by construction and the definition question goes to the developer (Q 3, RF 12).
5. **Status: Living.** Only one snapshot exists: no Census II row (contract L58, L107; census L562 records the city's absence from a humans-only table). The two national redistributions added robots by arithmetic, "NOT a migration" (census L529; brief §4 item 3), so the migration-versus-decline test (`01` L297–309) does not fire, and the Census I → II change is not an in-run input in any case (rulings L522). Not Resettled: a real station's people are never the first population (`01` L137, L295).
6. **Temporal frame.** The Second Interwar Period, 2564–2812 (README L1; timeline L1–4), the README's stated default frame for worldbuilding a location in this nation (README L3–5), and `01`'s neutral default: the last fully functioning era, before the defining catastrophe (`01` L355–361). **Why it holds here:** nothing in the city's admitted lines makes its identity a post-war formation; the spec's post-war `Status:`, Current Status, Legacy and connection sections are excluded (contract L281, L418–434; brief §2). The pass captures the city **at its height, with an overall average where there are several peaks, and no earlier-state comparison in-run** (brief §4 item 10). Founding dates and histories come after the ULM (rulings L512–523). **Act:** the era "spans both Acts and is mostly Act 2" (README L26–28). The city's own lines put a relay to orbital structures in its function (contract L377), and the orbital tier opens at ~2688 (README L51); Census I is labeled "Pre-Orbital Era" (contract L291). The contract's open threshold (contract RF-2, Q-2) is therefore also an Act question. **Inferred, provisional:** the height sits in Act 2, so residents' identity is national, with origin as ancestry (README L20, L67–69). Not adopted as a ruling (Q 2). **Epistemic horizon:** as the contract lists it (contract L51–58): the sky, the orbital contact, the inherited station records and equipment, the ice-core record, the seed archive, the road and the airport outpost; not the war, and not the end of the national tower's supply to the outpost.
7. **Parent.** The Mirny subnet (census L529; extent L627; contract L46), within the Federation. The subnet's nickname is geographic only (`DR-13`, rulings L479–480). No admitted line shows a written pass for the subnet; national canon is partly written (README, timeline, physiology file). Provisional assumptions in 0.6.
8. **Children.** None written. The city's known features (the observatory, the ice-core drill site, the seed archive, the inherited station infrastructure; contract L85–90) are features, not sub-location passes. The per-category Uniform / Patterned / Delegated declaration that a Band 4+ pass owes its children (`01` L543–550) waits with the decomposition (RF 1). The chamber outpost at Mountain Pass Airport is a shared thing, not a child (contract L89).
9. **Sibling set.** The other cities of the Mirny subnet, named only as a relation; none is read or compared (brief §2; `01` L512–514; run-modes L52–53, L99–107). In-run substitutes (`01` L502–505; run-modes L124–127): real-world comparables through Step 3 (`DR-15`, rulings L506), and the generator-conflict method. **Not run in-pass:** the own-eras set (`01` L471, L483) and the nearest analogous location (`01` L500–501).
10. **Written: ALONE** (`01` L538; contract L134).
11. **Run mode: WARM** (contract L7; run-modes L28–32). **It keeps** the anti-convergence job: other cities' conclusions stay closed for the whole pass and differentiation is terminal (run-modes L19–24, L52–53, L99–107), and this city's own culture material is read last, as a check (run-modes L64–74). **It drops** the anti-contamination apparatus: the memory blackout, the reader briefs as a requirement, the pre-contamination review, the pins and the skip ranges (run-modes L60). (This run still uses reader briefs; dropping a requirement does not forbid the instrument.) The ULM never uses the graph tool, warm or cold (contract L7, `DR-145` item 2, as given in the brief).
12. **Composition, stated flatly as stock** (`DR-12`: the tiers and the total are the information, rulings L472): Primary, the Sinian Federation alone, as a founding-wave nation; Significant, 14 rows, two of them founding-wave; Notable, 9 rows; 24 rows in all (census L446–450; brief §4 item 4). Robots only, so "founding nation" is the robots' learned origin (brief §4 item 1; `DR-11`, rulings L450–458). Composition names the stock; time and place produce the culture (README L69–70).

---

## The typicality declaration

**EXCEPTIONAL**, in four ways. The first three are the contract's (contract L135–143); the fourth is this reader's.

1. **A robot-only city, with human presence forbidden by settled protective policy** (census L529; physiology L379, L408; brief §4 items 1–3). The prohibition is a safety measure, "not anti-human sentiment" (physiology L379).
2. **A composition selected by real-world space, astronomy and communications heritage rather than population weighting** (census L452), with the Sinian Federation alone at the top (brief §4 item 4). The selection rule is how rows were chosen, never a trait of residents (contract RF-10).
3. **The dome summit:** ~4,093 m, mean −54 °C, calm air, polar night ~131 days (contract L138), stated flatly; every ranking against other places is held for the terminal check (contract L104).
4. **No human general population at all.** The general-population discipline (`00b`) applies to a single species here. The national human–robot baseline and every practice that the physiology file frames as a robot–human pairing (shared night, L336–338; leisure history, L350–362; the mixed ossuary, L80–93) meet a city where the human half is absent by law, not by attrition.

**Later findings that will depend on the exceptional property** (so a later reader can tell which technique transfers):
- every daily-life finding (property 1, 4): the night is a charging night for every resident (physiology L334, L450–457), under ~131 days of polar night (contract L342) — RF 14;
- every capability and hazard finding (property 3): altitude does not bind a robot's body (no respiratory system, physiology L9), but cold does, as preparation, as energy cost and as a threshold hazard (physiology L11–23, L40–57, L484–491, L495–507) — RF 13, Q 4;
- every supply finding (property 3): siligel must be mined, processed and shipped (physiology L471–482), and warmth costs siligel (L489–491) — RF 10, PA 4;
- every composition-based finding (property 2), which is tied to function (contract RF-3, RF-10);
- every disposal-of-the-dead finding (property 4) — RF 8;
- the `Restricted` modifier, if the developer adopts it (property 1) — RF 11, Q 1.

---

## 0.3 Gate 0

Gate 0 reconciles each completion claim against the file it describes, in both directions, and each open-questions list against what has since been resolved (QA L102–106), and it reads scope words and forward references, not only completion marks (QA L108). One row per claim or open item; what each file holds, not a summary.

| # | File and line | Claim or open item | Checked against | Result |
|--:|---|---|---|---|
| 1 | Contract L12 | "PROPOSED; not declared complete. Every result below is Proposed." | The contract's own sections: every produced row is marked Proposed (L174); its questions are PROVISIONAL (L552) | **Holds.** |
| 2 | Contract L168 | Verdict: "Every Tier 0 input is present." | Census L529 (0 / 148,497 / 148,497; subnet Mirny); extent L627 (same figure and subnet) | **Holds** for the population and parent inputs, now checked at a primary source. |
| 3 | Contract REQ-17 (L546); datasheet L11 | Census cross-check missing; the datasheet asserts "exact match" | Census L529 | **Resolved by this step's list:** the census row reads 0 / 148,497 / 148,497, matching the figures the contract cites (L45). The datasheet's claim is confirmed. |
| 4 | Contract REQ-8 (L537), Q-7 (L560), and L142 | "what altitude and cold do to robots" missing; the contract's reading: "altitude and cold bind equipment, supply and visitors, never residents' bodies" | Physiology L9 (no respiratory system; can operate in vacuum), L11–16 (cold costs: capacity, output, embrittlement; safer moving than resting), L18–23 (cold is "a preparation problem, exactly as it is for humans"), L40–57 (coats and gloves; insulation against dexterity, "a GRADIENT across locations, never a gate"), L489–491 (warmth costs siligel), L497–507 (cold can probably kill past a threshold) | **Partly resolved; the contract's wording fails in one direction.** Altitude does not bind a robot's body. Cold does bind it, as preparation, energy cost and a threshold hazard, never as a gate. RF 13, Q 4. The companion cold file is not on this list (REQ 3). |
| 5 | Contract REQ-2 (L531) | Language supporting tier missing ("the Step 0 datasheet row") | Datasheet L26 | **Partly addressed:** the datasheet carries a row set 2026-11-03, Tier C, built from files not on this list, with its own caveats (shares, not speakers; mapping recalled). Not re-verified here (PA 1). |
| 6 | Contract REQ-18 (L547) | The city's own power source missing | Physiology L63–64 (engine power), L245–247 (siligel is energy first); brief §4 item 12 | **Open.** No admitted line gives the city's supply. |
| 7 | Contract Q-1 (L554) | Naming the highway neighbor | Brief §2 carve-out ("the one neighbor on that highway"); rulings spans (none bears) | **Open.** This frame names no neighbor. |
| 8 | Contract Q-2 (L555), RF-2 (L502) | The orbital threshold | Brief §4 item 10 (height; overall average); README L49–57 (~2688: orbital tier opens, Census I → II boundary) | **Open, and widened:** it is also the Act question (Q 2). The frame follows the contract's recommended answer, provisionally. |
| 9 | Contract Q-5 (L558), RF-6 (L506) | Were there ever humans at the founding? | Brief §4 items 1–2; physiology L379 ("no humans live there, by settled protective policy, not by ambiguous attrition") | **Open, narrowed:** the present is settled robot-only; the past-human question is history and still the developer's. |
| 10 | Contract Q-9 (L562) | The ±3 window against the Notable rows | Rulings L540–541, L551 ("Gates the **Notable** tier only") | **Open.** No exemption appears in the admitted spans. |
| 11 | Contract Q-18 (L571) | The launching community's name | Rulings spans (L780, L807 not admitted here) | **Open;** not checkable on this list. |
| 12 | Contract §1 row 4 (L29) and brief §4 | The contract's rulings entry had fourteen spans (incl. L780, L807, L1612, L1664–1671, L2067–2074, L2085–2090); the brief marks `DR-24`–`26`, `DR-34` (L780), `DR-94` (L1612), `DR-100`, `DR-144`, `DR-146` "on your list" | This list's entry 12: five spans, 203–553 only | **Fails (brief against list).** Those rulings are used only as the brief states them (REQ 1). |
| 13 | Physiology L379 | "This closes what `Specs/Kunlun.md` had previously framed as an open, uncertain question … no humans live there" | Census L529 (0 humans); contract L321, L366, L381, L411 (the spec still carries human-population residue at L91, L158, L179, L215) | **The claim holds in canon; the spec it names has not caught up** (contract RF-6, Q-5, Q-7). |
| 14 | Physiology L59–60 | Open: whether robots feel cold as discomfort | Physiology L446–448 (`DR-137`: it varies by robot, weighted by the community's needs) | **Resolved within the file.** |
| 15 | Physiology L73, L495–507 | Cold can kill: "settled in part" | L506–507: how and at what point is open; "write that a robot left in the cold **can** die, never how or below what temperature" | **Open (research);** binding as written. |
| 16 | Physiology L142–170 | The mortuary question (two mortality curves) "DEFERRED" | Contract row 34 (disposal of the dead reserved) | **Open;** consistent. RF 8. |
| 17 | Physiology L249–250, L252–271, L493 | Siligel classes and composition "not yet ruled"; "Not yet canon" | L469–491 (supply chain and heat ruled `DR-137`) | **Supply and heat resolved; classes and composition open.** No finding may rest on the composition. |
| 18 | Physiology L408 | Whether other extreme-environment locations carry the same prohibition | — | **Open,** and not this city's question. |
| 19 | Census L452 (note) | "Kunlun's population (123,449, entirely robot)" and a count of 19 nations | Census L529 (148,497); census L446–450 (1 + 14 + 9 = 24 rows) | **Fails (the file's own note is stale on both figures).** The table rows govern. Q 5. |
| 20 | Census L529 (parenthetical), L562 | "a curated 19-nation … population" | Census L446–450 (24 rows) | **Fails (stale count).** Q 5. |
| 21 | Census L4–5 | "figures reflect the last complete census taken before the outbreak of hostilities" | Census L21–23 ("Census I is the peak; Census II is post-orbital-migration"); census L562 and contract L58 (no Census II for this city) | **Consistent for this city:** its only census is Census I. Recorded. |
| 22 | Extent L539 | "the extent run is COMPLETE" | Extent L627: live Census I 148,497; 15 and 21 km² (hand-checked) | **Holds for this row;** the row has been updated since the datasheet's snapshot (datasheet difference 2). |
| 23 | Rulings L414–416 | "Already applied" to this city's datasheet set: symbol citations flagged PROVISIONAL | The one datasheet on this list (Step 0, L1–29) | **Holds for what is visible:** the Step 0 datasheet carries no symbol line. The other datasheets are not on this list. |
| 24 | Rulings L508 (`DR-15`) | Follow-on `DR-15a`: "`01` L500 still defines the substitute as running via" the RWBEM file | `01` L502–503: "via the ULM's own Step 3 research (`00_RUNBOOK.md` Step 3; `DR-15`)" | **Resolved in the live file** (the line has moved to L502). |
| 25 | Rulings L445–446 (`DR-10`) | "Confirm if narrower → `DR-10a`" | Brief §2 applies `DR-10`; contract row 72 (none found in this spec) | **Scope question open; no effect here.** |
| 26 | Rulings L461 (`DR-11`) | Follow-ons → `DR-11a` | Not in the admitted spans | **Open;** not checkable. |
| 27 | Rulings L237, L246 (`DR-4`) | The 3→4 and 4→5 obligations suspended until all 38 cities finish | — | **In force;** the frame declares Band 4 and the deferral (line 3). |
| 28 | Rulings L531–532 (`DR-17`) | The treaty's regional framework, "after the ULM" | — | **Open;** reserved (RF 17). |
| 29 | Run-modes L31–32 | "The city run beginning 2026-09-06 is WARM throughout" | Contract L7 | **Holds.** |
| 30 | Runbook L2464–2466 | The physiology file "was never added to 0.2's own list until now" | Runbook L2476–2478 (now listed in 0.2) | **Resolved in the file.** |
| 31 | `01` L471, L483–485, L501; run-modes L126–127 | The own-eras and nearest-analog substitutes are not run in-pass | Each other | **Consistent.** |
| 32 | Datasheet L3, L29 | "Kunlun's own ULM pass has NOT started; no Step 0 declaration exists"; "none of this exists until Kunlun's own Step 0 actually runs" | Contract L5–6 (Step −1 ran 2026-11-29); this step | **Fails against the live state (dated).** |
| 33 | Datasheet L7 | "3 of 3 addresses are named" (MUST-OPEN coverage) | The field guide is not on this list | **Unverifiable here.** |
| 34 | README L19 | Act 1's end is "a hazy range"; exact dates come later | — | **Open;** bears on Q 2. |
| 35 | Timeline L47–61 | The national tower's date resolved at ~2688 ±~20 years; one other repo still open | — | **Holds as dated;** the other repo is not this city's. |
| 36 | `06` L429–437, L439 | The manifest's per-location entries | This subject | **No entry for this subject** (the check's result). |

---

## 0.4 The read order

Six items, in this order (runbook L2506–2508; run-modes L78–85). Each item, and which admitted file serves it at this step:

| # | Item | Served at Step 0 by |
|--:|---|---|
| 1 | Specs / physical facts | The spec is **not** on this list; its admitted and flagged lines reach this step only through the contract's dispositions (contract §4–5, L240–448). Physical constraint on residents: the physiology file (whole). The site row: extent L627 ("Dome A"). The climate monthly means: datasheet L25 (Tier C, citation-only). |
| 2 | Symbol assignment | **Deferred:** not opened, not cited, not corroboration before Phase 10 (`DR-8`, rulings L397–399). The one token inside rulings L415 is read-and-quarantined (RF 2, REQ 7). |
| 3 | Composition, census, and population change across snapshots | Census L33–38 (tier definitions; the founding-wave tag), L444–452 (Section A), L529 (Census I), L562 (absent from the humans-only table); contract G8 (L251). **Change across snapshots: none** — no Census II exists for this city, and the two redistributions are arithmetic, not migration (census L529; brief §4 item 3). Census I → II is not an in-run input (rulings L522). |
| 4 | Founding and events | Founders come only from the Founding Register, which is **not** on this list (REQ 2); served here only through the contract (G4, L247; row 69, L467) and brief §4 items 1, 4 and 5. GPS law: rulings L552. Events: G6 absent ("none is sited here", contract L249); histories and dates after the ULM (rulings L512–523). Never the Background-Lore vignettes or Course of Events (run-modes L83). |
| 5 | The sibling set's differentiation instrument | Not on this list and not read: for a city pass the table is **write-only** in-run — add this city's column, never read another's (run-modes L105; `01` L512–514). |
| 6 | **Last of all: this city's own culture material** | **Not opened.** Read at **Step 5, as a CHECK, never as an input** (runbook L2510–2511; run-modes L66–74). It covers the city's prior full extrapolation and the spec's culture lines the contract excluded (contract L148–155, L385–395). The `06` check found nothing of this city's own in the required reading (canon opened). |

---

## 0.5 Reserved decisions, as reserved findings

The Step −1 contract's reserved rows (L209–225) and its RF-1 to RF-24 (L501–524) **carry forward unchanged**. The findings below are this step's own; each states what was found, what it would decide, and that it is **not adopted here**.

- **RF 1 — The Band 4 decomposition.** **Found:** Band 4 requires sub-location passes and a Uniform / Patterned / Delegated call per category (`01` L211–214, L543–550); `DR-4` suspends both (rulings L234, L237, L246). **Would decide:** the city's internal variation. **Not adopted;** the pass writes the city whole and says the decomposition was deferred by ruling.
- **RF 2 — The symbol pair.** **Found:** `DR-8` defers G1 to Phase 10 (rulings L397–399); one token sits inside the admitted span at L415. **Would decide:** the city's symbols. **Not adopted;** not reproduced.
- **RF 3 — Founding date and histories, and the own-eras set.** **Found:** dates are not knowable for any city at this stage (rulings L514–516, L523); the own-eras substitute runs after the pass (`01` L471, L483). **Not adopted.**
- **RF 4 — Faith and holidays.** **Found:** they wait for the stage after the cultural synthesis (brief §4 item 12; contract RF-16). **Not adopted.**
- **RF 5 — Dishes, music, dress, games, slang and the drinking scene.** **Found:** the physiology file sets a national robot drinking framework, a variety-against-potency axis on which "specific cities can be placed anywhere along it" (physiology L279–285). **Would decide:** this city's place on that axis. **Not adopted;** it waits for the cultural synthesis (brief §4 item 12).
- **RF 6 — Government, justice and law,** including who enforces the human prohibition and how (contract RF-7). **Not adopted;** waits for the DCI.
- **RF 7 — Names.** The official in-fiction name and every person's name (contract rows 32–33). **Not adopted.**
- **RF 8 — Disposal of the dead.** **Found:** the national ossuary is mixed, robots with the humans who loved them (physiology L80–93), and the mortuary question is deferred (L142–170); this city has no humans (census L529). **Would decide:** what the national form becomes in a robot-only city. **Not adopted;** reserved (contract row 34).
- **RF 9 — Senses and build.** **Found:** a robot's build and sensory specification are statistically weighted by her community's needs (physiology L424, L446–448), and "which way a place's robots' senses lean is that place's own finding, from its own needs, written as a tendency" (L448). **Would decide:** the residents' physical tendencies. **Not adopted;** a later phase's finding, from the city's own needs.
- **RF 10 — The siligel role.** **Found:** siligel is mined, processed in a few cities and shipped (physiology L471–482); "Which cities mine or process is each city's own question, from its own geography" (L482). **Would decide:** whether the city is a recipient only. **Not adopted;** Step 3 and the physical phases.
- **RF 11 — The `Restricted` modifier.** **Found:** see declaration line 2. **Would decide:** whether the modifier's three questions become obligatory for the pass. **Not adopted;** Q 1.
- **RF 12 — The extent band is not independent.** **Found:** the required area is computed from the population (extent L529–530), so population ÷ extent returns the assumed density. **Would decide:** whether an extent finding can ever diverge from the population band at this stage (`01` L167–170). **Not adopted;** Q 3.
- **RF 13 — Cold as a body condition.** **Found:** Gate 0 row 4. **Would decide:** where the capability profile's deficit address sits for hazard findings. **Not adopted** as a correction to the contract; Q 4.
- **RF 14 — The night.** **Found:** robots stop for overnight charging, and a charging robot dreams (physiology L334, L450–457); the national shared night of humans and robots (L336–338) meets a robot-only city and ~131 days of polar night (contract L342). **Would decide:** the city's daily and seasonal rhythm. **Not adopted;** a later phase's finding.
- **RF 15 — A fabrication chamber in the city.** **Found:** a chamber was shipped to almost every city, with one named exception that is not this city (physiology L432); the city's own engineers built chambers at the airport outpost (contract L401). **Would decide:** whether residents can be "born" here. **Not adopted** (PA 5).
- **RF 16 — Leisure.** **Found:** leisure is a condition of a robot's sanity and, in this era, a fact of life (physiology L340–362); its city-by-city gradient rests on a file not on this list (L364–371). **Would decide:** the city's working-life share. **Not adopted.**
- **RF 17 — The treaty's regional framework.** Rulings L528–532. **Not adopted.**

---

## 0.6 Provisional assumptions about an unwritten parent

The parent (the Mirny subnet, and the Federation above it) has no written pass on this list. Per `01` L429–443: each assumption is stated, findings that rest on one are tagged with it, and physical constraint is preferred wherever the choice exists. **Physical constraints that need no assumption:** the site's climate, altitude and ice (contract G2, L245) are the city's own and Determined by physics, not by a parent (`01` L413); "the ice sheet will not be retconned" (`01` L437–438).

- **PA 1 — Language.** The national language is dominant (brief §4 item 6); the supporting tier is the datasheet's (datasheet L26, Tier C), not re-verified. *Overturned by:* a verified `DR-100` computation that differs.
- **PA 2 — Currency and calendar.** Supplied by the Federation (`01` L413, the Determined class); their content is unknown, and no finding is built on it (contract REQ-3). *Overturned by:* national canon giving the city its own.
- **PA 3 — Law.** National or local, unknown; the human prohibition's legal locus is not assumed (RF 6). *Overturned by:* the DCI.
- **PA 4 — Siligel supply.** The national chain supplies the city by shipment (physiology L481) unless the city's own geology makes it a mining or processing site; nothing is assumed about which (RF 10). The admitted physical facts are deep, very old ice (contract L410) and no admitted line on exposed rock. *Overturned by:* Step 3's geology.
- **PA 5 — A chamber is installed in the city** (physiology L432). *Overturned by:* canon placing none here.
- **PA 6 — The city's own power.** Not assumed. The outpost's supply from the national tower's grid (contract L403) is **not** extended to the city (contract REQ-18). *Overturned by:* an admitted line on the city's supply.
- **PA 7 — The network.** The Mirny subnet's network reaches the city ("Access type: ON", a label whose meaning is not given; contract L283, REQ-11). *Overturned by:* the label's definition.
- **PA 8 — National identity.** At the city's height, residents' identity is national, and origin is ancestry (README L20, L26, L67–68). *Overturned by:* a developer ruling on the Act (Q 2).
- **PA 9 — National robot physiology is Determined, not provisional** (charging and dreaming, siligel, coolant, clothing; physiology file). Listed so that no finding treats it as local. *Overturned by:* nothing at this level; it is national canon.

**No finding at this step rests on a provisional assumption.** The spine must not (`01` L439–441).

---

## Where the datasheet (entry 14) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| 1 | DS L3, L29: the city's ULM pass "has NOT started"; no Step 0 exists | Contract L5–6: Step −1 ran 2026-11-29; Step 0 is this step | Live; the datasheet is dated. |
| 2 | DS L14: the extent row as of 2026-09-05, Census I 123,449, 12 km² at `@10k`, 18 km² at `@7k` | Extent L627: 148,497, 15, 21 | Live. |
| 3 | DS L14: its own arithmetic on the live figure, "148,497 ÷ 10,000 = **13.5 km²**; 148,497 ÷ 7,000 = **19.3 km²**" | By hand: 148,497 ÷ 10,000 = 14.85; 148,497 ÷ 7,000 = 21.21; extent L627 rounds to 15 and 21. The datasheet's figures correspond to about 135,200 (123,449 + 11,777, the figure after the first redistribution, census L529) | Live; the datasheet's arithmetic is wrong for the figure it names (Q 6). |
| 4 | DS L12: Census II absence cited at census "L675, L677" | Census L562 (admitted) records the city's absence from a humans-only table; L675 and L677 are outside the admitted span and not checked | Live L562 for the content; the datasheet's addresses are unverified. |
| 5 | DS L25: "annual −53.9" | The datasheet's own twelve monthly means sum to −647.5 and average −53.96, which rounds to −54.0 (by hand); the spec's mean is −54 °C (contract L330) | Not a contradiction of substance (the datasheet labels it a record-period mean); recorded. The spec's figure, through the contract, governs. |
| 6 | DS L21: the human-presence rule corroborated by a corpus quick-reference sheet | Physiology L379, L408 (the full file, on this list) | Live; the content agrees. |
| 7 | DS L5: excluded sections "see `Step_-1.md`" | Contract rows 75–85 (L480–490): the Step −1 datasheet's section addresses are offset by +11 against the live spec | Live: the contract's §5 dispositions. |
| 8 | DS L15: names the real station and its operator as the "real-world basis" | Rulings L552 (`DR-19`): an operator is a GPS coordinate only, never a reason | Live; only the coordinates are used (they match contract L44). |
| 9 | DS L14: "the census is live — note L631"; "the 7,000–10,000/km² band L84" | Both extent lines are outside the admitted span | Unverified here (REQ 6). |
| 10 | DS L7: MUST-OPEN coverage "3 of 3" | Not on this list | Unverified here. |

*Rows that match the live sources:* DS L11 (Census I) against census L529; DS L17–20 (subnet, access type, population field, human presence) against contract L46, L283, L286 and physiology L379; DS L22 (repo scope) against Repo_Scope L5–18, L23.

---

## Reserved findings, requests and questions

**Reserved findings:** RF 1–17 are in 0.5; the contract's RF-1 to RF-24 carry forward.

### Requests (REQ)

- **REQ 1 — To the orchestrator: rulings the brief marks "on your list" are not on it.** `DR-24`–`26`, `DR-34` (L780), `DR-94` (L1612), `DR-100`, `DR-144`, `DR-145`, `DR-146` sit outside entry 12's five spans (203–553). **Holds back:** nothing at Step 0; they were used only as the brief states them. **Sensitivity:** a later reader may believe they were read. Add the spans, or reword the brief.
- **REQ 2 — To the orchestrator: the Founding Register is cited as "entry 5" in brief §2.** Entry 5 on this list is the robot physiology file; the Register is not on this list. **Holds back:** item 4 of the read order. **Did instead:** founders taken from brief §4 items 1 and 4 and the contract (L247, L467) only.
- **REQ 3 — The companion cold-physiology file** (`Robot_Cold_Physiology.md`, cited at physiology L11–16). **Holds back:** Phase 1 (capability) and every hazard finding (RF 13). **Did instead:** used only what the main file states. **Sensitivity:** high for a city at −54 °C.
- **REQ 4 — The census Section B header line.** The column reading of L529 (humans / robots / total) is inferred from the row and its "H / R" note. **Holds back:** nothing; the reading agrees with the contract (L45). **Sensitivity:** low.
- **REQ 5 — A minimal parent stub for the Mirny subnet** (`01` L439–443), if any spine finding comes to depend on the parent (currency, calendar, law, power). **Holds back:** nothing yet.
- **REQ 6 — The extent file's density-band definition** (cited by the datasheet at extent L84) and the "different question" that follows L540. **Holds back:** Q 3.
- **REQ 7 — To the orchestrator: the Step −1 contract's REQ-1 was not applied.** This brief's rulings span still runs 386–417 and still carries the symbol token at L415. **Sensitivity:** it puts a symbol before every reader ahead of Phase 10. End that span at L413.

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**

- **Q 1 — Does the city carry the `Restricted` modifier?** **Recommended answer (PROVISIONAL):** yes, on the human prohibition only (`01` L138). Its "who may not enter" is canon (humans); its "who decides" waits for the DCI; its "what does exclusion cost the excluded" bears on visitors. The "sacred" half waits with faith. The contract's "no modifiers" (L113) would then be amended.
- **Q 2 — Which Act is the city's height in?** **Recommended answer (PROVISIONAL):** Act 2. The era is mostly Act 2 (README L26), and the city's function includes a relay to orbital structures (contract L377), which the orbital tier's opening at ~2688 (README L51) places on the Act 2 side; the Census I "Pre-Orbital Era" label is a census-era name and Census I a design maximum, not a date (rulings L216–218). One document at the height, pre-war throughout (as the contract's Q-2 recommends).
- **Q 3 — How is the extent band declared for an inland city?** **Recommended answer (PROVISIONAL):** declare it equal to the population band, "by construction", and say so, because the required area is computed from the population (extent L529–530); a measured footprint waits for the deferred decomposition (`DR-4`). `01` §2 could add one line saying so.
- **Q 4 — Should the contract's hazard wording be corrected?** **Recommended answer (PROVISIONAL):** yes. Replace "never residents' bodies" (contract L142, L560) with: altitude never binds a resident's body; cold binds it as preparation (dress), as energy cost (siligel) and as a threshold hazard, never as a gate (physiology L9, L18–23, L40–57, L489–491, L497–507).
- **Q 5 — The census file's stale note text.** L452 states 123,449 and 19 nations; L529 and L562 state "19-nation". **Recommended answer (PROVISIONAL):** update all three at the next census edit (148,497; 24 rows). The table rows govern meanwhile.
- **Q 6 — The datasheet's extent arithmetic.** **Recommended answer (PROVISIONAL):** correct DS L14 to 14.85 km² and 21.21 km² (or 15 and 21, as extent L627 rounds them), and refresh its snapshot row.

---

## PROOF blocks

*Note: four blocks carry a positional line with a name this brief forbids, so each is followed by an EXEMPT line; they are placed first, so that nothing follows the final QUOTE line. Order: entries 7, 9, 12 and 14, then 1–6, 8, 10, 11 and 13.*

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
QUOTE: Cheapest gate, highest yield, fails in both directions.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/06_Worked_Example_Provenance.md
LRANGE: FULL
LINES: 441
L1: # Worked-Example Provenance — which rules carry which location's answers
LMID: sessions — only this run's own output, listed here for the benefit of any *later* same-location re-run.
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/06_Worked_Example_Provenance.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: > ## Read every rule. Skip the worked examples belonging to YOUR OWN subject location.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/01_Frame_Typology_and_Inheritance.md
LRANGE: FULL
LINES: 590
L1: # Frame, Typology, and Inheritance
LMID: | **Resettled** | What did the second population inherit and misread? *(Never a real station's people, `DR-28`.)* |
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/01_Frame_Typology_and_Inheritance.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **Declare two numbers, not one:** the **population band** and the **extent band**.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md
LRANGE: FULL
LINES: 180
L1: # RUN MODES — WARM and COLD, defined
LMID: 
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/Run_Modes_Warm_and_Cold.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **A WARM RUN DROPS THE FIRST AND KEEPS THE SECOND.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md
LRANGE: FULL
LINES: 507
L1: # Robot Physiology and Cultural Practices
LMID: > actually be, worked from what a robot is physically made of, with published sources.
LLAST: > write that a robot left in the cold **can** die, never how or below what temperature.
QUOTE: Humans are kept out of these locations the way people keep each other out of a minefield, not the way a closed club keeps people out.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Reference/Repo_Scope.md
LRANGE: FULL
LINES: 32
L1: # Repo Scope — A Binding Law
LMID: - **Questline/plot-branch structure** — the specific steps, choices, and branches a player or reader moves through. This repo holds *what happened and why*; it never holds *what a player does about it*. (See the existing, narrower version of this principle: `feedback_backstory_not_questline_scope` memory.)
LLAST: Before adding or porting content here, ask: does this tell you *when*, *where*, or *who*? If the honest answer is "it tells you *how to play/read it*" or "*what mechanically happens next*," it's out of scope — note its existence if useful for cross-reference, but don't port the content itself.
QUOTE: - Location facts: geography, founding history (GPS-fact-only per `No_National_Stereotypes.md`), physical routes and infrastructure.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/Reference/TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/Timeline.md
LRANGE: FULL
LINES: 825
L1: # The Second Interwar Period — Timeline (2564–2812)
LMID:     Midpoint. A B-Story that IS the start of the Tower is visibly tied to a
LLAST:   Reference.md` as beats are developed, to keep all documents consistent.
QUOTE: **June 21, 2564** — **Confirmed canon**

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
QUOTE: **Gate 0 outward also reads a tracker's scope words (*unattended*, *in the developer's absence*, *complete*) and its forward references (*Step N to confirm*) against the files, not only its completion marks.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: **Type-specific:** a Settlement (a city).