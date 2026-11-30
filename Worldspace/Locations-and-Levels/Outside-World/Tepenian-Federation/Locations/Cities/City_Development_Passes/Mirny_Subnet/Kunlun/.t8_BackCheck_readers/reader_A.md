# Reader A — Kunlun ULM quick-reference back-check of Steps −1 to 2 (T8 Round 1)

Unit: Kunlun ULM, the back-check of Steps −1 to 2 against the climate datasheets and the shared quick-reference sheets, 2026-11-29.
Run mode: WARM. No graph tool was used; the hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6`.
Status: PROPOSED; nothing here is declared complete. Every recommended answer is PROVISIONAL until the developer rules.
Abbreviations: entries 14–17 are cited as **C** (the Step −1 contract), **F** (the Step 0 frame), **S1** (Step 1) and **S2** (Step 2, the
spine), each with its own line number. "DS" means one of Kunlun's datasheets (entries 1–3). Every series is numbered from 1 (reader A).

## 0 · Reading log
- (started) brief read in full; list file read (17 entries, matches the brief's count and order).
- Procedural note, self-reported: one `wc -l` call used a shell glob over `Corpus_Reference_Sheets/*_Quick_Reference.md`, which also returned line COUNTS (no content) for sheets not on my list. No unlisted file was opened or read. Recorded here per the recording law.
- Entry 1 `Step_1_and_2.md` read whole. wc 46. first "# Kunlun — Datasheet · Step 1, Step 2 & Phase 1" · mid (L23) "| Climate — precipitation regime | **PLATEAU**" · last (L46) "run."
- Entry 2 `Step_0.md` read whole. wc 29. first "# Kunlun — Datasheet · Step 0 & Phase 0" · mid (L15) "| Coordinates / real-world basis |" (carries the real station's operator: EXEMPT mark below) · last (L29) "asymmetry check, reserved decisions —"
- Entry 3 `Phase_3.md` read whole. wc 29. first "# Kunlun — Datasheet · Phase 3" · mid (L15) "| Altitude/environment texture, stated directly |" · last (L29) "quotes above are raw material for that work". L19 names another location (not reproduced).
- Entry 4 `READER/Kunlun.md` read whole. wc 17 (the datasheets cite "L1–18"; the file has 17 lines). first "# Climate Reference: Kunlun" · mid (L9) "**Rebuilt:** 2026-10-21" · last (L17) "_Source: BAS READER".
- Entry 5 `Precipitation_Falls_vs_Lands.md` at 6 spans, one Read each: 1-11 (11), 18-62 (45), 79-94 (16), 113 (1), 115-116 (2), 119 (1) = 76 admitted lines. first (L1) "# PRECIPITATION — WHAT FALLS" · mid (position 38 = L44) "| **[1] Falls aloft** |" · last (L119) "| Kunlun | 20 | **18** | 2 |".
- Entry 6 `READER_Recomputed_Normals_2026-10-21.md` at 4 spans, one Read each: 1-6 (6), 35 (1), 88-96 (9), 140 (1) = 17 admitted lines. first (L1) "# READER recomputed normals vs" · mid (position 9 = L89) BLANK (checked with sed) · last (L140) "| Kunlun | 12 | Jan, Feb,".
- Entry 7 `Climate_Data_Corpus_Audit_2026-09-04.md` at span 1-19 = 19 lines. first "# CLIMATE DATA — FULL 37-CITY CORPUS AUDIT" · mid (L10) "> |---|--:|--:|" · last (L19) BLANK (checked with sed).
- Entry 8 `Founders_and_Renames_Quick_Reference.md` read whole. wc 129. first "# Founders and Renames — Quick Reference" · mid (L65) "**Read this first if a file still says an old name**" · last (L129) "> *(`DEVELOPER_RULINGS_LOG.md` L1165)*". Many lines name other locations; read as national canon only.
- Entry 9 `No_National_Stereotypes_Quick_Reference.md` read whole. wc 109. first "# Tier U Reference — No National Stereotypes" · mid (L55) BLANK (sed) · last (L109) "  and is derived after the DCI."
- Entry 10 `Second_Interwar_Period_Quick_Reference.md` read whole. wc 57. first "# Tier U Reference — The Second Interwar Period" · mid (L29) "3. ⛔ **NOT the Tower's only effect**" · last (L57) "   `DEVELOPER_RULINGS_LOG.md` L1994;".
- Entry 11 `Robot_Physiology_Quick_Reference.md` read whole. wc 183. first "# Tier U Reference — Robot Physiology" · mid (L92) "aren't produced sexually." · last (L183) "- ⏸️ **Not decided (research):**".
- Entry 12 `Falkland_Treaty_Quick_Reference.md` read whole. wc 154. first "# Tier U Reference — The Falkland Treaty" · mid (L77) "  4. \"The forfeiture described" · last (L154) "  area, its fit with the draft's".
- Entry 13 `Division_of_Industry_Reliability_Quick_Reference.md` read whole. wc 168. first "# Division of Industry — RELIABILITY" · mid (L84) "|---|---|" · last (L168) "not a blanket warranty.\"".
- Entry 14 `00.1_Step_MINUS-1_Input_Contract.md` read whole in three Reads (1–315, 316–485, 486–660). wc 660. first "# Kunlun — ULM Step −1: the input contract" · mid (L330) "| L100–L103 | ADMITTED | G2 | Mean −54 °C;" · last (L660) "| Effective altitude (L91, L150) |".
- Entry 15 `00_Frame.md` read whole in three Reads (1–260, 260–509, 510–770). wc 770. first "# Kunlun — ULM Step 0: the frame" · mid (L385) BLANK (sed) · last (L770) "*The readers' PROOF blocks are not copied here;".
- Entry 16 `01_Inherited.md` read whole in two Reads (1–250, 250–490). wc 490. first "# Kunlun — ULM Step 1: the audit of what is inherited" · mid (L245) "  a founder on the Register's geography basis" · last (L490) "stand in the readers' own files."
- Entry 17 `02_Spine.md` read whole in four Reads (1–200, 200–399, 399–598, 598–762). wc 762. first "# Kunlun — ULM Step 2: the spine" · mid (L381) "     conditions their work needs.** On the cost-dominant question:" · last (L762) "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line** |".
- All 17 entries read. Next: live sources the shared sheets cite, opened at the cited lines only, for the lines I use.
- Live-source openings for sheet validation (each a Read at the cited lines; `wc -l` used only to check the sheets' stated line counts):
  - V-1 `Cities/Founding_Register.md` L1–30 (entry 8 §A cites L1–L30). wc 97.
  - V-2 project `CLAUDE.md` L109–129 (entry 8 §B cites L109–L129): the cited text is not there. V-2b: L130–153 opened to find where it now stands (L133–L153). wc 237.
  - V-3 `Cities/City_Renames_Alias_Table_2026-10-03.md` L98–115 and L3 (entry 8 §C cites L98–L115 and L3). The file's location was found by `ls` of the `Cities/` folder (no search command).
  - V-4 `TepenianUniverseTimeline/Reference/No_National_Stereotypes.md`, whole (entry 9 cites the file in full, plus L21, L23, L148–L156, L160, L170). wc 174. Many lines name other locations; read as national canon only.
  - V-5 `TepenianUniverseTimeline/Timeline Eras/2 The Second Interwar Period/README.md`, whole (entry 10 cites it in full). wc 70.
  - V-6 `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md`, whole (entry 11 cites it "in full"). wc 184. It names other locations and this city; read as national canon.
  - V-7 `Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` at L1–24, L372–411, L440–507 only (entry 11 cites the whole file). wc 507.
  - V-8 `TepenianUniverseTimeline/Reference/Falkland_Treaty/Falkland_Treaty_Draft_v1.md`, whole (entry 12 cites it in full, plus L50, L76, L138, L140). wc 142.
  - V-9 `Cities/Division_of_Industry/README.md` L8–19 (entry 13 cites L8–L19). wc 227.
  - V-10 `DEVELOPER_RULINGS_LOG.md` L1638–1645 (entry 13 cites L1638–L1645, `DR-97`) and L2034 (entries 9 and 11 cite L2034, `DR-140`). **Exposure:** L2034 carries another location's symbol token and that location's facts; read as national canon for items 2–4 only; not reproduced, not cited, not used.
  - Not reopened, by choice: rulings L1994 and L2003 (entry 10 item 5) and L1913 (entry 12): long rulings rows of the same series as L2034; each is used only as brief §4 states it (items 7 and 10). See SV-21.
  - Arithmetic run once with `python3 -I -c` (no file read): a standard sun-position approximation for 80°25'S, to hand-check the light spans (row 15). Not research.
- All openings logged. Writing sections below.

## Canon opened
- ✅ Entry 1 `…/Kunlun/Datasheets/Step_1_and_2.md` — OPENED, FULL (1–46)
- ✅ Entry 2 `…/Kunlun/Datasheets/Step_0.md` — OPENED, FULL (1–29)
- ✅ Entry 3 `…/Kunlun/Datasheets/Phase_3.md` — OPENED, FULL (1–29)
- ✅ Entry 4 `Reference/Real-World/Climate Data/READER/Kunlun.md` — OPENED, FULL (1–17)
- ✅ Entry 5 `…/Climate Data/Precipitation_Falls_vs_Lands.md` — OPENED at 1-11, 18-62, 79-94, 113, 115-116, 119 (one Read per span)
- ✅ Entry 6 `…/Climate Data/READER_Recomputed_Normals_2026-10-21.md` — OPENED at 1-6, 35, 88-96, 140 (one Read per span)
- ✅ Entry 7 `…/Climate Data/Climate_Data_Corpus_Audit_2026-09-04.md` — OPENED at 1-19
- ✅ Entries 8–13, the six shared sheets — OPENED, FULL each
- ✅ Entries 14–17, `00.1_Step_MINUS-1_Input_Contract.md`, `00_Frame.md`, `01_Inherited.md`, `02_Spine.md` — OPENED, FULL each, in contiguous Reads, no line skipped
- **Live sources opened to validate a sheet** (lines as logged at V-1 to V-10): Founding Register L1–30; project `CLAUDE.md` L109–153; the rename alias table L3, L98–115; the Timeline's national-stereotypes law, whole (1–174); the Timeline's Second Interwar README, whole (1–70); the cold-physiology file, whole (1–184); the general robot-physiology file L1–24, L372–411, L440–507; the treaty draft, whole (1–142); the industry README L8–19; the rulings log L1638–1645 and L2034.
- **REFUSED:** nothing on the list. **Brief against list:** they agree (17 entries, the same spans).
- **Not opened:** the spec, the census, the Register's row L64 (not cited by the sheet; the sheet says founders are per city), the city's culture, robot-culture, personality, megasheet and vision files, `16` §22, every other city's files, the symbol files, `Test_Runs/`, the memory folder, the graph output.

## 1 · The back-check table (climate first)

Outcomes: **CONSISTENT · MISSED** (a sheet holds something a step should have used) **· CONTRADICTS** (a step says otherwise) **· NOT YET
DUE** (bears only on a later step or phase, named). A difference between a datasheet and its live source is recorded; the live source governs.

### 1a · Climate figures and their bases (rows 1–22)

| # | Sheet and line | Item | What entries 14–17 say, with lines | Outcome | Disposition |
|--:|---|---|---|---|---|
| 1 | Entry 4 L8, L15; entry 6 L92–95; entry 1 L18, L28; entry 2 L25 | **Annual mean** | C L138, L245 (−54 °C; the monthly means average −54.0 by hand), L330; F L275, L574 (DD-14: "The spec's figure, through the contract, governs"); S1 L119 (row 41), L218 (row 93: "Live: spec L100, through the contract"); S2 L63–66 ("The spec's ~−54 °C governs"), L119 | **CONTRADICTS (wording only).** The figure agrees: the climate file gives −53.9 °C (L8), and the spec's ≈ −54 °C is its rounding (entry 1 L18: "corrected 2026-10-21 from the Dome A record"). But under this unit's rule the live climate file governs, and the datasheet's −53.9 matches it; F, S1 and S2 instead let the spec's rounded figure govern over the datasheet that was right | note; developer question Q-1 |
| 2 | Entry 4 L8, L15; entry 6 L5 | **Annual-mean basis** | S2 L512–514 (RF-3: "neither the plain (−53.96 °C) nor the month-weighted (−54.00 °C) average"); F L574 ("no averaging basis") | **CONSISTENT, refined.** Each published monthly mean is rounded to 0.1 °C, so the plain mean of the unrounded monthly normals lies between about −54.01 and −53.91 (−53.958 ± 0.05, by hand); −53.9 is reachable on that basis. The day-weighted mean (−53.996 on the rounded values) reaches −53.9 only at the very edge. The basis is still not stated in any admitted line: entry 6 L5 gives the monthly method only | note (RF-2); open finding answered in part |
| 3 | Entry 4 L6, L7, L9; entry 6 L5, L88, L93 | **Data period** | F L574 ("its year-count wording is internally unclear"); S2 L515–517 (RF-4: "mislabeled"), L649–650 (Q-16: correct to 2005–2025) | **CONSISTENT**, and the sheet gives the reason: "every full year 1991–2025" is the method's window for an automatic weather station (entry 6 L5); the record on file runs 2005–2026 (L88), and its 21 full years per month (L93) are 2005–2025. A record-period mean, not a 30-year normal | note (RF-3); supports S2 Q-16, wording in Q-2; open finding answered |
| 4 | Entry 4 L15; entry 6 L92–95; entry 1 L28; entry 2 L25; entry 3 L24 | **Monthly means** | S1 L119 (row 41); S2 L119–124 | **CONSISTENT.** The same twelve values in all five places; the difference against the spec's Mean column is 0.0 in every month (entry 6 L95). Entries 1 L28 and 2 L25 cite the climate file as "L1–18"; it has 17 lines (already S2 L669, row 82) | — |
| 5 | Entry 1 L19; entry 4 L15 | **Coldest and warmest months** | S1 L119 (row 41: July/August −64, December/January −35) | **CONSISTENT** (August −64.2 and July −63.7; January −34.9 and December −35.7). The spec note calling July "coldest" is already held (C L523, RF-23) | — |
| 6 | Entry 1 L25; entry 4 L15 | **The coldest months against the polar night** | S2 L123–124 ("May–August, all inside the polar night, average −63.4 °C"); L131, row 4 ("its whole months, May–August") | **CONTRADICTS (wording).** The polar night ends ≈ Aug 26 (entry 1 L25), so Aug 27–31 lie outside it. The −63.4 °C is right as the plain mean of the four months | carry to `| **Phase 2** |` (wording: "May to late August") |
| 7 | Entry 1 L25; entry 4 L15 | **The cold of the sunless span** | F L522–526 (AS-6: the supply "must carry a robot-only population of 148,497 through ~131 days without sun at a mean of −54 °C") | **CONTRADICTS (wording).** That applies the annual mean to the sunless span. The climate file's months for that span run −61.4 to −64.2 °C; by hand, giving each day of Apr 18 – Aug 26 its month's mean, the span averages about −63.2 °C. S2 already uses −63.4 for May–August (L123) | carry to `| **Phase 2** |`; AS-6's constraint restated (RF-8) |
| 8 | Entry 1 L20; entry 4 L5, L7 | **Record extremes: station and period** | C L330 (admitted, "station-attributed"); S1 L119 (row 41: "from a station ~7 km away, daily observations 1996–2026", tier HC) | **MISSED.** The climate file gives the same station (~7 km from the city, L5) a full data range that begins in 2005 (L7), while the extremes are labeled 1996–2026 (entry 1 L20). And on the sheets' own figures the January record high (−31.2 °C) is only 3.7 °C above the January mean (−34.9 °C, L15). Neither can be settled here; no step flags it | carry to `| **Step 3** |` (REQ-3); Q-9 |
| 9 | Entry 1 L21; entry 5 L83 | **Winds** | C L330; S1 L120 (row 42); S2 L128 (row 1), L134 (row 7) | **CONSISTENT** (3–5 m/s; the PLATEAU row: "No wind to remove it") | — |
| 10 | Entry 5 L83; entry 1 L24 | **The katabatic parenthetical** (spec L114) | C L339, L522 (RF-22), L564 (Q-11: strike it as template residue); S1 L215 (row 90) | **CONSISTENT.** The sheet's PLATEAU row supports contract Q-11's recommended answer | note |
| 11 | Entry 1 L22; entry 5 L119 | **Annual precipitation** | C L331; S1 L119; S2 L120–121 | **CONSISTENT** (the sheet's Falls 20 is the top of the spec's 15–20 mm) | — |
| 12 | Entry 1 L23; entry 5 L119 | **Falls, lands, lost** | C L336; S1 L121 (row 43); S2 L121, L128 | **CONSISTENT** (20 / 18 / 2; 18 = 0.9 × 20 exactly) | — |
| 13 | Entry 5 L83, L90–91, L113, L119 | **The retention coefficient and its basis** | C L164, L336 ("No admitted line says whether it is the raw published coefficient or one adjusted by the site's own factor"), L513 (RF-13), L543 (REQ-14); S1 L121 (row 43); S2 L138 (row 11), L575–576 (REQ-6) | **MISSED: the sheet answers most of the open basis.** ~90% is the PLATEAU regime's coefficient (L83, L113), "MODELED, applied from the published regional coefficients" and "design-grade estimates, not per-station measurements" (L90–91); Kunlun's row carries no measured mark (L119). So the lands figure is the raw regime coefficient applied to the rounded 20, not a site-adjusted value. L110–111 stay design-grade | note (RF-1); remainder to `| **Step 3** |` (REQ-4); open finding answered in part |
| 14 | Entry 5 L20–38, L119 | **Which quantity "Falls" is** | Not raised (C RF-13 asks raw or adjusted only) | **NOT YET DUE.** The chain names four quantities (falls aloft, reaches the surface, accumulates, gauge-caught); the lines that define the city table's columns sit outside the admitted spans, so whether 20 mm is snow that reaches the surface, or a figure aloft, is not stated | carry to `| **Step 3** |` (REQ-4) |
| 15 | Entry 1 L25; entry 7 L12 | **Polar night and midnight sun** | C L342; S1 L122 (row 44, "HC (computed)"); S2 L121–123 | **CONSISTENT.** The audit's header says 22 of 37 spans were wrong as of 2026-09-04. A hand computation (a standard sun-position formula, the sun's upper limb with standard refraction, a sea-level horizon, 80°25'S) gives Apr 18 → Aug 26 (131 days) and Oct 17 → Feb 26 (133 days), the spec's own spans. Not research; the horizon dip at ~4,093 m is not applied | note (RF-6) |
| 16 | Entry 7 L13, L15 | **The monthly daylight column** | C L348 (admitted as computed); S1 L123 (row 45) | **NOT YET DUE (not checkable here).** The audit's header says 30 of 37 daylight columns were wrong as of 2026-09-04, and every one written before that day; the spec's table is not on this list | carry to `| **Step 3** |` (REQ-2) |
| 17 | Entry 7 L11; entry 1 L18; entry 4 L9 | **The audit's "0 errors" on mean annual temperature** | Not cited by any step | **CONSISTENT** (no step leans on it). The audit could not have checked this city against the climate record: the climate file was an 8-line stub until 2026-10-21 (L9), and the spec's mean was −58 °C until then (entry 1 L18). Every temperature figure the steps use dates from 2026-10-21, after the audit | note (RF-4) |
| 18 | Entry 6 L5, L35; entry 1 L27 | **The control row** | Not used | **CONSISTENT** (no step relies on it). The spec's Mean column was replaced from this computation the same day (entry 1 L27), so a 0.0 match is by construction, not independent proof of the method | note (RF-5) |
| 19 | Entry 1 L27; entry 6 L94 | **Derived and inverted columns** | C L164, L512 (RF-12), L348; S1 L123 (row 45) | **CONSISTENT.** The recomputed-normals sheet checks the Mean column only, so the derived columns have no climate-file check; they stay design-grade | — |
| 20 | Entry 3 L16, L19 | **The "−68 °C" night; the satellite figure** | C L360, L566 (Q-13: held) | **NOT YET DUE.** The satellite figure stays held (CONSISTENT). The −68 °C night (spec L151) is used by no step; it lies between the polar-night monthly means and the record low | `| **Phase 3** |` |
| 21 | Entry 4 L4; entry 3 L23 | **The climate authority line names the real station's operator** | Not used | **CONSISTENT.** An attribution of a dataset only; never a cause (`DR-19`) | note |
| 22 | Entry 11 L37–39 (from the cold-physiology file L79–83); entry 4 L15 | **Materials in the cold (~−40 °C) against the monthly means** | S2 L119–120 ("ten of the twelve are below −40 °C"); L136 (row 9, "keeping running parts running", rests on frame L317, Proposed) | **MISSED.** The robot sheet gives, from canon, lubricant failure below about −40 °C and embrittlement below the ductile-to-brittle transition; ten monthly means (February–November) are below −40 °C. Row 9 can rest on canon instead of the frame's Proposed reading | carry to `| **Step 3** |`; Q-4 |

### 1b · The other shared sheets (rows 23–55)

| # | Sheet and line | Item | What entries 14–17 say, with lines | Outcome | Disposition |
|--:|---|---|---|---|---|
| 23 | Entry 8 L9–36 (Register rules 1–4 and 6, the status key) | **Founders only from the Register; geography and access; no comparison with another city** | C L247 (G4), L467 (row 69); F L374; S1 L93–96 (rows 15–18); S2 L167–170 | **CONSISTENT** | — |
| 24 | Entry 8 L65, L85–92 (Batch 2) | **The launching community's two names** | C L468 (row 70), L571 (Q-18: "Confirm that the two names denote one location (a rename)"); F L324 (G0-12: "not checkable on this list"); S1 L93 (row 15), L161 (row 61), L228 (row 103) | **MISSED.** The sheet's Batch 2 records a rename under `DR-42` of a city whose founders are "Künnarantaiga and Mongolia (`DR-35`)", the stock Register L64 gives the launching community; and L65 (from the alias table's L3) says records keep the old names. The rulings log is a record, so the different name at L780 and L807 reads as the pre-rename name of the same location (another location: not used) | developer question Q-7; REQ-5 |
| 25 | Entry 8 L36 | **Solar UTC** | S1 L95 (row 17: +5 by hand) | **CONSISTENT** | — |
| 26 | Entry 8 L41–61 | **The culture, ethnicity and identity-timeline law** | Used through brief §2 and the Acts (F L206–209) | **CONSISTENT** (text matches the live source, which has moved; SV-3) | — |
| 27 | Entry 9 L8–13; entry 12 L49–52 | **The station's builder is a coordinate only** | C L44, L280, L319; F L569 (DD-9); S1 L80 (row 2), L96 (row 18), L227 (row 102); S2 L69 | **CONSISTENT.** The treaty draft's Art. II.3.3 is the in-world form of the same law; no step cites it, and none needs to | note |
| 28 | Entry 9 L34–45, L49–52 | **The over-application warning; the sequencing rule** | F L253–254; S1 L103 (row 25); S2 L170 ("*(Origin material: demoted to who the stock is, never a trait of residents.)*"), L244 (row 33) | **MISSED (wording).** The steps write the prohibitions and the selection-rule caution (C RF-10) but never the sheet's positive half: once composition is established, origin-ethnicities and ethnic cultures may be taken into consideration, with the divergence operator applied. S2 L170's "never a trait of residents", read beyond its scope (the heritage selection rule), would forbid what the sheet admits | carry to `| **Phase 2** |` (wording; RF-15) |
| 29 | Entry 9 L86–92 (source L21, L23, L170) | **Where founding-era skill comes from** | S1 L106 (row 28), L270–274 (RF-5): CONSISTENT. S2 L178 (row 21: "Every technique was relearned from paper and equipment, not from a teacher: the founders had the instruments and the data, and no one who had ever done the work"); L300–302 (CF-5); L415 (row 59) | **CONTRADICTS (S2 row 21).** The sheet gives two routes for operational skill: skilled exiles among the founding population, with institutional backgrounds of their own era, or rediscovery from the station's records. Row 21 writes only the second and asserts that no founder had done the work. What no one carried was the station's own program and tradition; the founders' own skills are not barred | developer question Q-6; carry to `| **Step 3** |` (S2 row 65's research) (RF-12) |
| 30 | Entry 9 L76–78 | **Picks never judged by shared nationality with the station's builder** | S2 L186–194 (G7) | **CONSISTENT** | — |
| 31 | Entry 9 L104–109; entry 11 L178–182 | **Everyday life waits; no national music form** | C L212–213 (rows 35–36); F L413–418 (RF-7) | **CONSISTENT** | — |
| 32 | Entry 9 L54–61; entry 10 L51–52 | **The divergence operator** | F L253–254; S2 L244 | **NOT YET DUE** (stated; applied later) | `| **Phase 2** |` and the CST |
| 33 | Entry 10 L14–20 | **The Acts** | F L206–209, L532–535 (AS-8), L643–647 (Q-3: Act 2) | **CONSISTENT** | — |
| 34 | Entry 10 L36–42 | **What sits at ~2688** | F L211–216, L544–547 (AS-11), L648–654 (Q-4); S2 L551–554 (RF-16) | **CONSISTENT** | — |
| 35 | Entry 10 L53–57 | **A pass captures a place at its height** | F L103–104; S1 L133 (row 55) | **CONSISTENT** | — |
| 36 | Entry 11 L21–24 (cold-physiology file L8–14) | **Altitude costs a robot nothing; cold costs a great deal** | C L142 (altitude and cold bind "equipment, supply and visitors, never residents' bodies") | **CONTRADICTS** (already found by F L317, G0-5, and F L655–661, Q-5). The sheet's source settles it in canon | Q-5 |
| 37 | Entry 11 L21–24 (cold-physiology file L8–14, a line that names this city) | **The same line, as the other side of "a robot is unaffected"** | S1 L158 (row 58: "**Not in the spec.**" … "That completion is Proposed and not adopted"; one-sided, left open); S2 L130 (row 3: "this row rests on L91 alone") | **MISSED.** The cold file opens: canon "already establishes that robots are unaffected by the conditions that kill humans" at this city; "That is true and stays true. It is not the same as 'cold is free.'" So national canon writes both sides of the verdict, in a line about this city | Q-5: re-disposition S1 row 58 as holding in canon; carry to `| **Step 3** |` |
| 38 | Entry 11 L26–32 | **Recharging is the primary cost; the death spiral; warmed charging shelters are infrastructure** | S2 L135 (row 8, on frame G0-5, Proposed, and energy L42); L569–571 (REQ-4) | **MISSED.** Canon (the cold file §1, through the sheet) grounds row 8's "every rest must be taken warm" and its answer to what fails first; S2 REQ-4 is answered in part. The write rule stands: no rate or temperature for a robot's charge (`DR-140` item 4) | carry to `| **Step 3** |` |
| 39 | Entry 11 L40–43 (cold file L87–104) | **A robot is safer moving than resting** | S2 L139 (row 12), L286–290 (CF-3), L530–531 (RF-9: "The shadow rests on a Proposed reading"), L323 (row 42) | **MISSED.** The sheet states it as a corpus constant from canon. RF-9's ground moves from the frame's Proposed reading to canon; the general file's governing rule still binds the wording (sheet L18–19: dressed or not dressed, never gated by her body) | carry to `| **Step 3** |` |
| 40 | Entry 11 L26–29, L33–36, L37–39 against L174–177 | **Rates and temperatures in a pass** | S2 L19–20 (the write rule), L569–571 ("no temperature written for any effect on a robot") | **CONSISTENT.** But the sheet itself carries the cold file's real engineering values (a safe cold-charge current of 5–10%; 50–60% capacity at −20 °C; about −40 °C for lubricants) beside `DR-140` item 4's "no rate or temperature written" | Q-4 |
| 41 | Entry 11 L83–86 (general file L379, L408) | **Human presence forbidden as a safety measure** | C L94, L200 (row 23); F L273 (property 1); S1 L90 (row 12) | **CONSISTENT** | — |
| 42 | Entry 11 L69–71, L148–151 | **Overnight recharging; a charging robot dreams; flight mode** | F L452–455 (RF-16), AS-9; S2 L137 (row 10), L156 (row 18), L543–545 (RF-13) | **NOT YET DUE.** Flight mode (aware of her surroundings, much slower, saving siligel) is used by no step; it bears on how a relay or a watch is kept while the city rests | `| **Phase 4** |` (RF-10) |
| 43 | Entry 11 L152–156 | **Siligel is mined, then synthesized; warmth costs siligel** | F L456–460 (RF-17), L516–518 (AS-4); S2 L135 (row 8) | **CONSISTENT** | — |
| 44 | Entry 11 L157–161 | **Cold can probably kill; never how or below what temperature** | F L451; S2 L19–20 | **CONSISTENT** | — |
| 45 | Entry 11 L106–112, L124–127 (general file L409) | **Chambers in nearly every city; the airport outpost as a historical chamber site** | F L519–521 (AS-5), L673–676 (Q-9); S1 L117 (row 39) | **CONSISTENT.** The sheet supports AS-5 and frame Q-9's recommended answer. The general file's L409 names this city's scientists and engineers as the outpost's joint builders with the launching community, which supports contract Q-1's recommended reading (RF-14) | note |
| 46 | Entry 11 L143–147 | **Senses lean to place** | F L443–447 (RF-14) | **NOT YET DUE** | `| **Phase 2** |` |
| 47 | Entry 12 L5 | **The draft's standing; the `[treaty draft]` tag** | S2 L82 ("No treaty article is used") | **CONSISTENT** | — |
| 48 | Entry 12 L85–86 (draft L88) | **Art. V.1 and the city's supply** | F L522–526 (AS-6: "Its source is not assumed"); S2 L412 (row 56), L482 (row 65), L572–574 (REQ-5) | **MISSED (for Step 3).** The draft bars nuclear explosive devices and the disposal of radioactive waste anywhere in the Federation, "without exception and without term": a constraint any nuclear source would meet. The sheet's gloss ("instead of nuclear power") is not article text (SV-33) | carry to `| **Step 3** |`, tagged `[treaty draft]` (RF-13; Q-8) |
| 49 | Entry 12 L87–89 (draft L90) | **Art. V.2: settlement assistance in the first ten years** | S2 L170–173 (G4 "With what": the station's material only) | **NOT YET DUE.** National; how it reached this city is history (`DR-16`) | `| **Step 3** |`, a G4 note, `[treaty draft]` |
| 50 | Entry 12 L57–61 | **Art. III.1: regional groupings** | C L222 (row 45); F L492–493 (RF-26); S1 L179 (row 79); S2 L228 (row 29) | **NOT YET DUE** (reserved by `DR-17` until after the ULM) | after the ULM |
| 51 | Entry 12 L39–42, L109–114, L147–151 | **Humans could arrive after the signing, and could not return** | S1 L131 (row 53, via brief §4); F L426–432 (RF-11) | **NOT YET DUE.** It bears on what the prohibition costs a human bound to a resident (frame RF-11): one who elects to come cannot go back, and cannot enter the city | `| **Phase 5** |` |
| 52 | Entry 13 L36–43, L45–47 | **The citation gate** | S1 L134 (row 56); S2 L151, L154 (row 16), L487 | **CONSISTENT** (workforce, difficulty, baseline and shares only; no export or "feeds N" figure) | — |
| 53 | Entry 13 L40 (rulings L1643) | **The robot-keyed baseline term, 15.75 per 1,000 robots** | S2 L154 (row 16) | **CONSISTENT** | — |
| 54 | Entry 13 L44 | **Half B's split is a first pass; the city's own DETERMINED section supersedes it** | S2 L151 (row 13), L157 (row 19: 69.8% free), L291–299 (CF-4), L360–365, L378–383 ("unmandated"), L396 ("chosen (unmandated, CF-4)"), L454–458 ("a chosen half that nothing above the city orders"), L487 (row 70), L532–536 (RF-10), L609–615 (Q-5: "Half B's 0.0% is the national mandate … and governs in-run") | **CONTRADICTS.** The sheet says the city's DETERMINED section of `16` (§22; by DS L32: mandated 26.2%, free 43.6%) supersedes Half B, and asks a pass to quote both and say which governs. The spine quoted both and recommended Half B. The sheet's own standing is single-reader, not T8-verified (L6), and its rule cites no source line (SV-40) | developer question Q-3; REQ-1 (RF-11) |
| 55 | Entry 13 L133–135 | **Namesakes in `16`; the freedom gradient's distributional reading** | S2 (entry 12 L340–361 read) | **CONSISTENT** (no namesake carried; the city's own share stated flatly) | — |

**Counts:** 55 rows. CONSISTENT 31 · MISSED 9 (rows 8, 13, 22, 24, 28, 37, 38, 39, 48) · CONTRADICTS 6 (rows 1, 6, 7, 29, 36, 54) ·
NOT YET DUE 9 (rows 14, 16, 20, 32, 42, 46, 49, 50, 51). Climate rows traced: 22 (rows 1–22).

**The three open climate findings of Steps −1 to 2:**
- **The retention basis** (C RF-13, REQ-14; S2 REQ-6): **answered in part** (row 13). It is the PLATEAU regime's modeled coefficient,
  applied raw to the rounded 20 mm, not a measurement and not site-adjusted. **Left open:** which of the four quantities "Falls" is (row
  14), and a snow density, because the defining lines are outside the admitted spans.
- **The annual-mean basis** (F DD-14; S1 row 93; S2 RF-3): **answered in part** (rows 1–2). −53.9 °C agrees with the plain mean of the
  twelve monthly normals within their rounding. **Left open:** the climate file states no averaging basis.
- **The data-period label** (F DD-14; S2 RF-4, Q-16): **answered** (row 3). 1991–2025 is the method's window; the record's full years are
  2005–2025.

## 2 · Sheet validation (the shared sheets against their live sources, as they stand today)

| # | Sheet and line | Cited source and line | Result |
|--:|---|---|---|
| SV-1 | Entry 8 L3 ("`Founding_Register.md` (97 lines)") | Register, `wc -l` | **MATCHES** (97) |
| SV-2 | Entry 8 §A, L9–36 | Register L1–L30 | **MATCHES** (rule 5 omitted and marked at L25, as the sheet says; Register L30 is blank) |
| SV-3 | Entry 8 §B, L41–61 | project `CLAUDE.md` L109–L129 | **SOURCE MOVED.** L109–129 now hold the tail of LAW 0-P and the first non-negotiables. The law's text stands at **L133–L153**, word for word; the file is 237 lines, not the 212 the sheet's header gives (L3) |
| SV-4 | Entry 8 L65 ("the table's own first line, L3") | alias table L3 | **MATCHES** in substance ("Files that are **records, quotes, or frozen inputs** were deliberately left with the old names; **this table is how to read them.**") |
| SV-5 | Entry 8 §C Batch 2, L85–102 | alias table L98–L115 | **MATCHES** (the launching community's row is at alias L105) |
| SV-6 | Entry 9 L4 ("174 lines") | the law, `wc -l` | **MATCHES** |
| SV-7 | Entry 9 L8–13 | the law L5–L9 | **MATCHES** (condensed, same content) |
| SV-8 | Entry 9 L15–20 | the law L11–L13 | **MATCHES** |
| SV-9 | Entry 9 L22–30 | the law L15–L21 | **MATCHES** |
| SV-10 | Entry 9 L34–45 | the law L32, L39–L43, L54–L57 | **MATCHES** |
| SV-11 | Entry 9 L49–52 | the law L59–L68 | **MATCHES** |
| SV-12 | Entry 9 L56–61 | the law L86–L97 | **MATCHES** |
| SV-13 | Entry 9 L70–72 | the law L160 | **MATCHES** (the `DR-28` correction holds) |
| SV-14 | Entry 9 L86–102 | the law L21, L23, L148–L156, L170 | **MATCHES** |
| SV-15 | Entry 9 L104–109 | rulings L2034, items 2–3 | **MATCHES** |
| SV-16 | Entry 10 L4 ("70 lines") | the README, `wc -l` | **MATCHES** |
| SV-17 | Entry 10 L14–20 | README L17–L28 | **MATCHES** |
| SV-18 | Entry 10 L22–34 | README L32–L47 | **MATCHES** |
| SV-19 | Entry 10 L36–42 | README L49–L57 | **MATCHES** |
| SV-20 | Entry 10 L44–52 (items 1–4) | README L61–L70 | **MATCHES** |
| SV-21 | Entry 10 L53–57 (item 5) | rulings L1994, L2003 | **NOT CHECKABLE (not reopened, by choice):** L2034 of the same series carried another location's symbol token, so these rows were not opened; item 5 agrees with brief §4 item 10, an orchestrator-verified result with the same sources |
| SV-22 | Entry 11 L4 (507 and 184 lines) | both files, `wc -l` | **MATCHES** |
| SV-23 | Entry 11 L11–19 | general file L9, L18–L23 | **MATCHES** for what was opened. The coat-and-gloves quotation (L13–16) sits in general-file lines not opened here (REQ-6) |
| SV-24 | Entry 11 L21–46 | cold file L8–L14, L23–L26, L33–L51, L59–L73, L79–L83, L87–L104, L129–L140 | **MATCHES** |
| SV-25 | Entry 11 L83–86 | general file L379, L408 | **MATCHES** |
| SV-26 | Entry 11 L124–127 | general file L409 | **MATCHES** |
| SV-27 | Entry 11 L143–161 | general file L446–L507 | **MATCHES** (senses, dreaming and flight mode, siligel's chain, heat, cold death). L162–165 (ancestry, the long-life tier) were not checked (REQ-6) |
| SV-28 | Entry 11 L174–182 | rulings L2034, items 2–4 | **MATCHES** |
| SV-29 | Entry 12 L4 ("142 lines") | the draft, `wc -l` | **MATCHES** |
| SV-30 | Entry 12 L33–42 | draft L46–L50 | **MATCHES** |
| SV-31 | Entry 12 L43–52, L129–130 | draft L53–L55 | **MATCHES** (Art. II.3.3 verbatim) |
| SV-32 | Entry 12 L57–61 | draft L63 | **MATCHES** (the subnet reading is labeled as the sheet's own gloss) |
| SV-33 | Entry 12 L85–86 (Art. V.1) | draft L88 | **DIFFERS.** The article bars "nuclear explosive device[s] of any kind" being constructed, tested or detonated, and the disposal of "any radioactive waste material", binding "without exception and without term". The sheet's "No nuclear devices/waste … ever" is close, but its "retroactively explains why [the Federation] runs on the [national tower's] grid-regulation model instead of nuclear power" is commentary: the article does not mention power. The live source governs |
| SV-34 | Entry 12 L87–89 | draft L90 | **MATCHES** |
| SV-35 | Entry 12 L141–145 | draft L50, L76 | **MATCHES** (verbatim) |
| SV-36 | Entry 12 L78 | draft L140 | **MATCHES** |
| SV-37 | Entry 13 L4 ("227 lines") | the README, `wc -l` | **MATCHES** |
| SV-38 | Entry 13 L17–30 | README L8–L19 | **MATCHES** (word for word) |
| SV-39 | Entry 13 L40 | rulings L1643 (`DR-97`) | **MATCHES** (12.5 + 3.25 = 15.75 per 1,000 robots) |
| SV-40 | Entry 13 L44 | no source line cited ("written 2026-09-02") | **NOT CHECKABLE:** the rule that the DETERMINED section supersedes Half B names no source line |

**Counts:** 40 rows. MATCHES 36 · DIFFERS 1 (SV-33) · SOURCE MOVED 1 (SV-3) · NOT CHECKABLE 2 (SV-21, SV-40).

## 3 · What changes, if anything (each MISSED and CONTRADICTS row; the recorded steps are not rewritten)

| Row | Would it change a finding, a band, a disposition, the shape or the named axis? | How much |
|--:|---|---|
| 1 | The governing source named for the annual mean (F DD-14, S1 row 93, S2 L66): the climate file, not the spec; the figure is unchanged | wording |
| 6 | S2 row 4 and L123–124: "May–August, all inside the polar night" | wording |
| 7 | F AS-6's physical constraint: the sunless span runs at about −63 °C, not −54 °C; no finding rests on AS-6 (F L551) | wording |
| 8 | S1 row 41's tier for the extremes (HC, "daily observations 1996–2026") needs a caveat; S2 cites the record low as a flat figure only | wording |
| 13 | C RF-13, REQ-14 and S2 REQ-6 can say what the basis is (the regime's modeled coefficient, applied raw); L110–111 stay design-grade; S2 row 11's size still waits on a density | wording |
| 22 | S2 row 9 moves from a Proposed frame reading to canon | a finding (its standing) |
| 24 | C Q-18 becomes answerable (one location, read through the alias table); S1 row 61 already holds | a disposition |
| 28 | S2 L170's general clause, and how later phases read "origin material" | wording |
| 29 | S2 row 21's first and third orders ("no one who had ever done the work"; "authority on its own methods rests on documents, not on elders"); CF-5 keeps its object (the station's practice was not kept) but its wording narrows. The named axis (S2 L446) does not depend on it | a finding |
| 36 | C L142 (already met by F Q-5's recommended correction); the correction now has a canon ground | wording |
| 37 | S1 row 58: one-sided → holds in canon; S1's count becomes 13 hold, 12 one-sided (S1 L183–185). S2 row 3 gains a canon ground (and a line that names this city) | a disposition |
| 38 | S2 row 8's standing: its cost is canon, not only the frame's Proposed summary; S2 REQ-4 answered in part | a finding (its standing) |
| 39 | S2 RF-9 ("The shadow rests on a Proposed reading") and S2 row 42's note on row 12: the still-watcher shadow (CF-3) stands on canon | a finding (its standing) |
| 48 | Adds a `[treaty draft]` constraint to Step 3's supply research (S2 row 65); no in-run finding changes | none in-run |
| 54 | S2 row 13's third order, row 19's 69.8%, CF-4, the cost-dominant reading's "chosen, unmandated" half (rule 2 check, row 53, row 54's "imposed or chosen" and "what enforces it", row 55), the "Stated plainly" text and Q-5's recommendation. The one-line named axis (L446) names no mandate and stands; the shape labels (W net-negative, F cost-dominant) rest on counts and do not move | **a spine-level item** |

Rows that would change a finding or more: **7** (rows 22, 24, 29, 37, 38, 39, 54); one of them spine-level (row 54).

## 4 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here
- **RF-1 — The retention basis.** *Found:* entry 5 L83, L90–91, L113, L119: ~90% is the PLATEAU regime's modeled coefficient, design-grade, with
  no measured mark on Kunlun's row; 18 = 0.9 × 20 exactly. *Would decide:* the wording of C RF-13 and S2 REQ-6. **Not adopted;** which quantity
  "Falls" denotes and a snow density stay open (REQ-4).
- **RF-2 — The annual mean is consistent within rounding.** *Found:* row 2. −53.9 °C is reachable as the plain mean of the unrounded monthly
  normals; no averaging basis is stated. *Would decide:* nothing in-run (no finding turns on 0.1 °C). **Not adopted.**
- **RF-3 — The data period.** *Found:* entry 6 L5, L88, L93: the method's window is 1991–2025; the record's 21 full years are 2005–2025.
  **Not adopted;** Q-2.
- **RF-4 — The audit's temperature result is no warranty for this city.** *Found:* entry 7 L11 against entry 4 L9 and entry 1 L18. The
  city's temperature figures all date from 2026-10-21. **Not adopted;** recorded for later readers of the audit.
- **RF-5 — The control row is circular for this city.** *Found:* entry 6 L5, L35 with entry 1 L27. **Not adopted.**
- **RF-6 — The light spans reproduce by standard computation.** *Found:* row 15 (131 and 133 days, the spec's own dates), by an approximate
  formula, sea-level horizon. *Would decide:* whether Step 3 must re-derive them; the daylight column is separate (REQ-2). **Not adopted.**
- **RF-7 — The extremes' period and margin.** *Found:* row 8. **Not adopted;** REQ-3, Q-9.
- **RF-8 — The sunless span's cold.** *Found:* row 7: about −63.2 °C over Apr 18 – Aug 26 (each day given its month's mean, by hand).
  *Would decide:* the wording of F AS-6 and any later supply finding. **Not adopted.**
- **RF-9 — The cold-physiology file names this city.** *Found:* cold file L8–14 (through entry 11 L21–24): robots are unaffected by what kills
  humans here, and cold is not free. A national canon line about this city, on a shared thing (robot physiology). *Would decide:* S1 row 58,
  S2 rows 3, 8, 9 and 12, and F Q-5's standing. **Not adopted;** Q-5.
- **RF-10 — Flight mode.** *Found:* entry 11 L148–151: a low-energy state, aware of her surroundings, used to save siligel. *Would decide:* how
  the relay and the observing are kept while the city rests (S2 row 18, RF-13). **Not adopted;** Phase 4.
- **RF-11 — Half B against the DETERMINED section.** *Found:* row 54. **Not adopted;** Q-3, REQ-1.
- **RF-12 — The skilled-exile route.** *Found:* row 29. **Not adopted;** Q-6.
- **RF-13 — Art. V.1's text against the sheet's gloss.** *Found:* SV-33, row 48. *Would decide:* what Step 3 may write about any nuclear
  source. **Not adopted;** Q-8.
- **RF-14 — The outpost's joint builders.** *Found:* general file L409 names this city's scientists and engineers and the launching
  community as the outpost's builders (another location: not used). *Would decide:* it supports contract Q-1's recommended reading (the one
  neighbor on the highway is the launching one). **Not adopted.**
- **RF-15 — The positive half of the GPS law.** *Found:* row 28. **Not adopted;** for Phase 2 and the CST.
- **RF-16 — Exposure.** *Found:* rulings L2034, opened for `DR-140` items 2–4, carries another location's symbol token and that location's
  facts. Not reproduced, not cited, not used. REQ-7.

### Requests (REQ)
- **REQ-1 — `16` §22, Kunlun's own DETERMINED section, and the file that states the first-pass rule** (carries S2 REQ-7). *Missing:* the
  primary read behind DS L32's 26.2% and 43.6%, and what "mandated" counts there. *Holds back:* CF-4 and the cost-dominant reading's chosen
  half. *Sensitivity:* high.
- **REQ-2 — The spec's daylight column, checked against a computation, at Step 3.** *Missing:* the column is not on this list; the audit
  says most were wrong as of 2026-09-04. *Sensitivity:* moderate (Phase 2's daily rhythm).
- **REQ-3 — The record extremes' station period and the January record high, at Step 3** (web). *Missing:* why a record said to run from 1996
  sits beside a climate record that begins in 2005 for the same station. *Sensitivity:* low to moderate.
- **REQ-4 — The precipitation sheet's lines that define the city table's columns, and any measured value for this city** (outside the
  admitted spans), with a snow density (carries S2 REQ-6). *Holds back:* S2 row 11's size. *Sensitivity:* low to moderate.
- **REQ-5 — Rulings L780 and L807, read beside the alias table's L105**, to confirm that the name there is the pre-rename name of the
  launching community (contract Q-18). *Sensitivity:* low.
- **REQ-6 — The general robot-physiology file's clothing lines and the ancestry and long-life lines**, not checked here (SV-23, SV-27).
  *Sensitivity:* low.
- **REQ-7 — To the orchestrator:** rulings L2034 carries another location's symbol token. A brief that admits it (or L1994 and L2003, its
  neighbors in the same series) should quarantine it as the earlier units did with L415.

### Questions for the developer (Q)
**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**
- **Q-1 — Which source governs the annual mean?** **Recommended answer (PROVISIONAL):** the climate file: "−53.9 °C, the record-period mean of
  the automatic weather station ~7 km from the city, 2005–2025", with the spec's ≈ −54 °C as its rounding. No finding changes.
- **Q-2 — The data-period wording.** **Recommended answer (PROVISIONAL):** as S2 Q-16 recommends, with the reason: "every full year on record,
  2005–2025 (21 years; the method's window is 1991–2025)", in the climate file L6, the spec L145 and the datasheets.
- **Q-3 — Which labor figure governs: Half B (national mandate 0.0%, free 69.8%) or `16` §22 (mandated 26.2%, free 43.6%)?** **Recommended answer
  (PROVISIONAL):** follow the industry sheet: §22, the city's DETERMINED section, governs; quote both. Until §22 is read (REQ-1), keep CF-4
  open and do not write the function as unordered or the city's free share as 69.8%. The named axis line stands either way.
- **Q-4 — May a pass write the cold file's engineering values** (for example, lubricants failing below about −40 °C) against the city's monthly
  means? **Recommended answer (PROVISIONAL):** yes for equipment and materials (outdoor running parts, instruments), as a real engineering
  value; never as a rate for a robot's charge (`DR-140` item 4) or a temperature at which a robot dies (`DR-137`).
- **Q-5 — Is "a robot is unaffected" two-sided in canon?** **Recommended answer (PROVISIONAL):** yes. The cold file's opening (L8–14) writes
  both sides in a line about this city; re-disposition S1 row 58 as holding, adopt frame Q-5's correction to contract L142 on that ground,
  and let S2 rows 3, 8, 9 and 12 cite the cold file and the general file's preparation rule rather than the frame's Proposed summary.
- **Q-6 — S2 row 21: did no founder ever do the work?** **Recommended answer (PROVISIONAL):** narrow it. No practice crossed from the station,
  and its program was rediscovered from records; but founders could bring skills of their own era (the national-stereotypes law, L23, L170).
  Keep CF-5's object (the station's practice was not kept); drop "no one who had ever done the work" until Step 3's research or a ruling says
  more.
- **Q-7 — Contract Q-18: do the two names denote one location?** **Recommended answer (PROVISIONAL):** yes, on the alias table: the rulings log
  is a record that keeps the old name, and the renamed city's founders (`DR-35`) are the Register's stock. L780's dependency is discharged by
  the Register's ✅. Confirm at the source (REQ-5).
- **Q-8 — Art. V.1 at Step 3.** **Recommended answer (PROVISIONAL):** Step 3 may record, tagged `[treaty draft]`, that no radioactive waste may
  be disposed of in the Federation and no nuclear explosive device made there, as a constraint on any nuclear source; correct the sheet's
  L85–86 to mark "instead of nuclear power" as commentary.
- **Q-9 — The record extremes.** **Recommended answer (PROVISIONAL):** hold them as "station-attributed, period to verify" until Step 3 checks
  the record's period and whether its January high is a daily maximum (REQ-3); rest no finding on them meanwhile.

## 5 · Notes above the PROOF blocks
- Entry 2's middle line names the real station's operator, so its PROOF block comes first and carries the EXEMPT line below it.
- The treaty's title, on entry 12's first line, is the brief's own term for an agreement (brief §4 item 13; frame Q-12) and is not treated
  as a forbidden name.
- Positional lines were checked with `sed -n` against each file's real last line; blank middle or last lines are written as blank.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_0.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED
LMID: | Coordinates / real-world basis | Kunlun Station (China / CHINARE), Dome A (Dome Argus), East Antarctic Plateau, ~80°25′S, 77°07′E | `Specs/Kunlun.md` L20 |
LLAST: asymmetry check, reserved decisions — none of this exists until Kunlun's own Step 0 actually runs.
QUOTE: every full year 1991–2025 (automatic weather station; shorter record, a record-period mean); 21–21 years per month.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: the earlier −58 °C did not match the station

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_3.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Phase 3 (Surface & Texture)
LMID: | Altitude/environment texture, stated directly | *"Dome A is one of the best sites on Earth for optical astronomy (the air is calm, dry, and exceptionally stable), for ice core drilling (the ice sheet here is among the oldest and deepest on the continent), and for the study of conditions at the extreme edge of Earth's habitability."* | `Specs/Kunlun.md` L89 |
LLAST: quotes above are raw material for that work, not a substitute for it.
QUOTE: Years per month in the normal: 21–21.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Full data range:** 2005–2026

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/Precipitation_Falls_vs_Lands.md
LRANGE: 1-11,18-62,79-94,113,115-116,119
LINES: 76
L1: # PRECIPITATION — WHAT FALLS vs WHAT LANDS
LMID: | **[1] Falls aloft** | **coastal 275 mm/yr · plateau 34 mm/yr · continent mean 171 mm/yr** *(at 1200 m a.g.l.)* | CloudSat radar climatology *(Palerme et al.; Lemonnier et al.)* |
LLAST: | Kunlun | 20 | **18** | 2 |
QUOTE: ⚠ **Retention percentages are MODELED**, applied from the published regional coefficients above.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER_Recomputed_Normals_2026-10-21.md
LRANGE: 1-6,35,88-96,140
LINES: 17
L1: # READER recomputed normals vs the specs' `Mean` column — 2026-10-21
LMID: 
LLAST: | Kunlun | 12 | Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec |
QUOTE: #### Kunlun — READER aws `Dome_A` (record, 22 yrs on file 2005–2026; normal over 1991–2025)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/Climate_Data_Corpus_Audit_2026-09-04.md
LRANGE: 1-19
LINES: 19
L1: # CLIMATE DATA — FULL 37-CITY CORPUS AUDIT
LMID: > |---|--:|--:|
LLAST: 
QUOTE: ***Every city whose daylight column had been written before today was wrong somewhere in it.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Founders_and_Renames_Quick_Reference.md
LRANGE: FULL
LINES: 129
L1: # Founders and Renames — Quick Reference
LMID: **Read this first if a file still says an old name** *(the table's own first line, L3)*. Files that are records, quotes or frozen inputs were deliberately left with the old names; the table is how to read them. Since 2026-10-23 the pass-record and concept-art folders of seven of the eight cities carry the NEW names (§3b, quoted after Batch 2 below); only the megasheet folders (`City_Megasheets/…`) and `Background-Lore/Cities/…` keep the old names, until the megasheets are rewritten. *(The sentence this sheet carried before 2026-10-30 — that pass folders keep the old names by design — stopped being true on 2026-10-23.)*
LLAST: > *(`DEVELOPER_RULINGS_LOG.md` L1165)*
QUOTE: Files that are records, quotes or frozen inputs were deliberately left with the old names; the table is how to read them.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/No_National_Stereotypes_Quick_Reference.md
LRANGE: FULL
LINES: 109
L1: # Tier U Reference — No National Stereotypes (GPS Law)
LMID: 
LLAST:   and is derived after the DCI.
QUOTE: **A TRADITION cannot cross the gap: it passes person to person, and no one carried it across.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Second_Interwar_Period_Quick_Reference.md
LRANGE: FULL
LINES: 57
L1: # Tier U Reference — The Second Interwar Period
LMID: 3. ⛔ **NOT the Tower's only effect** — it is primarily energy regulation, not the cause of everything.
LLAST:    `DEVELOPER_RULINGS_LOG.md` L1994; `DR-137` item 10, L2003.)*
QUOTE: ⚠ **The era spans both Acts and is mostly Act 2.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: FULL
LINES: 183
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: aren't produced sexually. Genuine internal pleasure-receptor network, not purely symbolic. Courtship customs
LLAST: - ⏸️ **Not decided (research):** robot sustenance at cities that do not process siligel (`DEC-616`).
QUOTE: **THE INVERSION: a robot is safer MOVING than resting.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Falkland_Treaty_Quick_Reference.md
LRANGE: FULL
LINES: 154
L1: # Tier U Reference — The Falkland Treaty
LMID:   4. "The forfeiture described in this Article is not a penalty… but a consequence… of the human person's own
LLAST:   area, its fit with the draft's articles left to the treaty work.
QUOTE: **Status: first full draft, not locked canon.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md
LRANGE: FULL
LINES: 168
L1: # Division of Industry — RELIABILITY & CITATION GATE · Quick Reference
LMID: |---|---|
LLAST: not a blanket warranty."
QUOTE: The city's own "DETERMINED" section of `16` (upper-case heading, §1 … §35) supersedes it — quote both and say which governs.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: No admitted line says whether it is the raw published coefficient or one adjusted by the site's own factor.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: Not a contradiction of substance; the datasheet gives no averaging basis for −53.9, and its year-count wording is internally unclear.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: FULL
LINES: 490
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID:   a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the
LLAST: stand in the readers' own files.
QUOTE: That completion is Proposed and not adopted

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: The spec's ~−54 °C governs (contract L330).
