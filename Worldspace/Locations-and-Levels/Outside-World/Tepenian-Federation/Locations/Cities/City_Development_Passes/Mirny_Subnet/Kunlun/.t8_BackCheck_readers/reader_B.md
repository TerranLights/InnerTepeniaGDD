# Reader B — Kunlun ULM quick-reference back-check of Steps −1 to 2 (T8 Round 1)

Reader B; items numbered from 101 in every series. Nothing here edits a recorded pass file (`DR-101`). Every result is Proposed; every recommended answer is PROVISIONAL until the developer rules. Nothing is declared complete.

## 0 · Reading log
- Brief read in full. Output file created.
- List file read: 17 entries; it matches the brief's 17 entries and their spans (no disagreement between brief and list). `wc -l` run on the 14 whole-file entries.
- Entry 1 `Step_1_and_2.md` read whole, 46 lines. first "# Kunlun — Datasheet · Step 1, Step 2" · middle (23) "| Climate — precipitation regime | **PLATEAU**" · last (46) "run."
- Entry 2 `Step_0.md` read whole, 29 lines. first "# Kunlun — Datasheet · Step 0 & Phase 0" · middle (15) "| Coordinates / real-world basis |" · last (29) "asymmetry check, reserved decisions"
- Entry 3 `Phase_3.md` read whole, 29 lines. first "# Kunlun — Datasheet · Phase 3" · middle (15) "| Altitude/environment texture, stated directly |" · last (29) "quotes above are raw material"
- Entry 4 `READER/Kunlun.md` read whole, 17 lines (wc 17; the datasheets cite "L1–18"). first "# Climate Reference: Kunlun" · middle (9) "**Rebuilt:** 2026-10-21" · last (17) "_Source: BAS READER"
- Entry 5 precipitation sheet, 6 spans, one Read each (1-11, 18-62, 79-94, 113, 115-116, 119); admitted set 11+45+16+1+2+1 = 76 lines. first (L1) "# PRECIPITATION — WHAT FALLS" · middle (position 38 = L44) "| **[1] Falls aloft** |" · last (L119) the city's plateau row.
- Entry 6 recomputed normals, 4 spans, one Read each (1-6, 35, 88-96, 140); admitted set 6+1+9+1 = 17. first (L1) "# READER recomputed normals" · middle (position 9 = L89) BLANK (checked with sed) · last (L140) the city's range-check row.
- Entry 7 climate audit header, 1 span (1-19), 19 lines. first "# CLIMATE DATA — FULL 37-CITY" · middle (L10) "> |---|--:|--:|" · last (L19) BLANK (checked with sed).
- Scratch arithmetic: the twelve monthly means in entry 4 sum to −647.5; ÷ 12 = −53.958 (bc), which rounds to −54.0, not the file's −53.9.
- Entry 8 Founders sheet read whole, 129 lines. first "# Founders and Renames — Quick Reference" · middle (65) "**Read this first if a file still says an old name**" · last (129) "> *(`DEVELOPER_RULINGS_LOG.md` L1165)*"
- Entry 9 GPS-law sheet read whole, 109 lines. first "# Tier U Reference — No National Stereotypes" · middle (55) BLANK (checked with sed) · last (109) "  and is derived after the DCI."
- Entry 10 Second Interwar sheet read whole, 57 lines. first "# Tier U Reference — The Second Interwar Period" · middle (29) "3. ⛔ **NOT the Tower's only effect**" · last (57) "   `DEVELOPER_RULINGS_LOG.md` L1994; `DR-137` item 10"
- Entry 11 robot sheet read whole, 183 lines. first "# Tier U Reference — Robot Physiology" · middle (92) "aren't produced sexually." · last (183) "- ⏸️ **Not decided (research):**"
- Entry 12 treaty sheet read whole, 154 lines. first "# Tier U Reference — The" (treaty title) · middle (77) "  4. \"The forfeiture described" · last (154) "  area, its fit with the draft's articles"
- Entry 13 industry sheet read whole, 168 lines. first "# Division of Industry — RELIABILITY" · middle (84) "|---|---|" · last (168) "not a blanket warranty.\""
- Entry 14 Step −1 contract read whole in three Reads (1–315, 316–490, 491–661), 660 lines (wc; the display's 661 is the phantom). first "# Kunlun — ULM Step −1: the input contract" · middle (330) "| L100–L103 | ADMITTED | G2 | Mean −54 °C" · last (660) "| Effective altitude (L91, L150) |". Notes taken: G2 L245; L336; L342; L348; RF-12, RF-13, RF-14, RF-23; REQ-14, REQ-17, REQ-18; Q-11, Q-12, Q-18.
- Entry 15 Step 0 frame read whole in three Reads (1–260, 261–520, 521–771), 770 lines (wc). first "# Kunlun — ULM Step 0: the frame" · middle (385) BLANK (checked with sed) · last (770) "*The readers' PROOF blocks are not copied here". Notes: G0-5; G0-12; DD-6, DD-7, DD-12, DD-14; AS-6; RF-15, RF-16; Q-5.
- Entry 16 Step 1 audit read whole in two Reads (1–250, 250–491), 490 lines (wc). first "# Kunlun — ULM Step 1: the audit of what is inherited" · middle (245) "  a founder on the Register's geography basis" (checked with sed) · last (490) "stand in the readers' own files." (no leading spaces; checked with sed). Notes: rows 15, 17, 41–46, 56, 58, 61, 89, 93, 97–99, 103; Q-1, Q-5, Q-12.
- Entry 17 Step 2 spine read whole in four Reads (1–230, 231–460, 460–619, 620–763), 762 lines (wc). first "# Kunlun — ULM Step 2: the spine" · middle (381) "     conditions their work needs.**" (checked with sed) · last (762) "| SP-24 | **The EXEMPT mark". Notes: §1.1 figures; rows 1, 4, 8–12, 13, 16, 19, 21, 48, 53–55, 59, 64, 70; CF-3, CF-4, CF-5; RF-3, RF-4, RF-9, RF-10; REQ-4, REQ-6, REQ-7; Q-5, Q-16; DD rows 78–83.
- `sed -n` positional checks run on entries 1–4, 8–17 (middle and last lines), all inside their admitted ranges; `bc` on the monthly means.
- **Sheet-validation sources opened (each at the line the sheet cites, or, where the sheet cites a whole file, as noted; lines naming another location read as national canon only):**
  - `Cities/Founding_Register.md` L1–13, L14–24, L23–30 (the sheet cites L1–L30).
  - project `CLAUDE.md` L109–129 (the sheet cites L109–L129).
  - `Cities/City_Renames_Alias_Table_2026-10-03.md` L3 and L98–106 (the sheet cites L3 and L98–L115).
  - Timeline `Reference/No_National_Stereotypes.md` L21–23, L148–160, L170 (the sheet cites L21, L23, L148–L156, L160, L170).
  - Timeline `Timeline Eras/2 The Second Interwar Period/README.md`, whole, 1–70 (the sheet cites the file, "extracted in full", with no line numbers).
  - `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` L1393–1403, L1638–1645, L1994, L2003, L2034 (each cited by a sheet).
  - `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md`, whole, 1–184 (the robot sheet cites it "in full").
  - `Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` L377–379 and L495–507 (the robot sheet cites the file without line numbers for these sections; the lines were located from Step 0's own citations, physiology L379 and L497–507, and only those lines were opened).
  - Timeline `Reference/Falkland_Treaty/Falkland_Treaty_Draft_v1.md` L40–109 (the sheet cites L50, L76, L138, L140 and says the draft was "read in full"; the span opened covers the articles this unit uses, L50, L54–55, L63, L76, L88).
  - `Cities/Division_of_Industry/README.md` L8–19 (the sheet cites L8–L19).
- **Exposure inside an opened validation line:** rulings L2003, item (1), carries another location's symbol pair. It was read because it sits on a cited line; it is not reproduced, cited or used (`DR-8`). Rulings L1398 and L2034 and the cold file name other locations; read as national canon only.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 | ✅ OPENED (read first, before the primary sources) |
| 2 | `…/Kunlun/Datasheets/Step_0.md` | FULL, 1–29 | ✅ OPENED |
| 3 | `…/Kunlun/Datasheets/Phase_3.md` | FULL, 1–29 | ✅ OPENED |
| 4 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 5 | `…/Climate Data/Precipitation_Falls_vs_Lands.md` | 1-11, 18-62, 79-94, 113, 115-116, 119 (76 lines) | ✅ OPENED, one Read per span |
| 6 | `…/Climate Data/READER_Recomputed_Normals_2026-10-21.md` | 1-6, 35, 88-96, 140 (17 lines) | ✅ OPENED, one Read per span |
| 7 | `…/Climate Data/Climate_Data_Corpus_Audit_2026-09-04.md` | 1-19 | ✅ OPENED |
| 8 | `Corpus_Reference_Sheets/Founders_and_Renames_Quick_Reference.md` | FULL, 1–129 | ✅ OPENED |
| 9 | `Corpus_Reference_Sheets/No_National_Stereotypes_Quick_Reference.md` | FULL, 1–109 | ✅ OPENED |
| 10 | `Corpus_Reference_Sheets/Second_Interwar_Period_Quick_Reference.md` | FULL, 1–57 | ✅ OPENED |
| 11 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | FULL, 1–183 | ✅ OPENED |
| 12 | `Corpus_Reference_Sheets/Falkland_Treaty_Quick_Reference.md` | FULL, 1–154 | ✅ OPENED |
| 13 | `Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md` | FULL, 1–168 | ✅ OPENED |
| 14 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three contiguous Reads |
| 15 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, three contiguous Reads |
| 16 | `…/Kunlun/01_Inherited.md` | FULL, 1–490 | ✅ OPENED, two contiguous Reads |
| 17 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED, four contiguous Reads |

**Live sources opened to validate a sheet** (each logged in §0): Founding Register L1–30; project `CLAUDE.md` L109–129; Alias Table L3, L98–106; Timeline GPS-law file L21–23, L148–160, L170; Second Interwar README L1–70; rulings L1393–1403, L1638–1645, L1994, L2003, L2034; cold-physiology file L1–184; general physiology file L377–379, L495–507; treaty draft L40–109; industry README L8–19.

- **REFUSED:** nothing on the list.
- **Not opened:** the spec (`Specs/Mirny subnet/Kunlun.md`), which the datasheets cite for most climate rows: it is not on this list, so every spec-cited climate figure is traced here only as far as the datasheet and the recorded files carry it (see REQ-101). Not opened either: `16` §22 and the other industry files, the census, the extent file, the highway, airport, energy and city-relationship files, the city's culture, robot-culture, personality, megasheet, vision and prior-extrapolation files, the symbol files, `Test_Runs/`, the memory folder, the graph output.
- **Graph tool:** not used. The hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6`.
- **The national tower** is referred to by its role only. No other location is named in this file except in positional PROOF lines marked EXEMPT; the one neighbor on the highway is written as such.

---

## 1 · The back-check table

Outcome key: **CONSISTENT** · **MISSED** (the sheet holds something a step should have used) · **CONTRADICTS** (a step says otherwise) · **NOT YET DUE** (it bears only on a later phase). "Contract", "frame", "Step 1" and "Step 2" are entries 14–17. "DS1", "DS0", "DS3" are entries 1–3. "PFL" is entry 5, "RRN" entry 6, "AUD" entry 7.

### 1a · The climate items (traced first, through the datasheet to the live line)

| # | Sheet and line | Item | What entries 14–17 say, with lines | Outcome | Disposition |
|--:|---|---|---|---|---|
| 101 | READER L8, L15; DS1 L28; DS0 L25; DS3 L23–24 | **Annual mean −53.9 °C (READER) against ~−54 °C (spec, through DS1 L18).** The twelve rounded means average −53.958 (bc). Each rounded mean hides up to ±0.05 °C, so the plain average of the unrounded means lies between about −54.008 and −53.908; −53.9 is reachable from that average if it sits at −53.95 or above. The month-weighted average (−54.00, Step 2's figure) can reach −53.9 only at the extreme edge. **So −53.9 is within the rounding of the plain average; it is not a contradiction; its method is still not stated on any admitted line** (RRN's admitted spans carry monthly values only). | Contract L245 (hand check −54.0; the spec's −54 governs); frame DD-14 (L574: "gives no averaging basis"); Step 1 rows 41, 93; Step 2 L63–66, RF-3 (L512–514: "neither the plain … nor the month-weighted … average") | CONSISTENT | Note only: the open annual-mean finding is answered in part (RF-101); Q-101 |
| 102 | READER L15 → RRN L35, L92–95, L140 | **The twelve monthly means.** RRN L92 (READER normal) and L94 (the spec's `Mean` column) agree month for month; L95's difference is 0.0 in every month; L35 places the city in the control set (max and mean difference 0.0), which RRN L5 defines as cities "whose specs really were taken from READER"; L140 shows all twelve months present. So the spec's Mean column is READER's, and the live line under every monthly figure the steps use is READER L15. | Contract L245, L348 (Mean measured); Step 1 row 45; Step 2 §1.1 (L119–124, "READER L15") | CONSISTENT | Note only |
| 103 | READER L15; DS1 L19 | **Coldest and warmest pairs.** July −63.7 / August −64.2 average −63.95, so "Jul/Aug −64 °C"; December −35.7 / January −34.9 average −35.3, so "Dec/Jan −35 °C". August, not July, is the coldest month. | Step 1 row 41 (pairs as DS1); contract RF-23, Q-12 (L132's "July coldest" against August's colder mean) | CONSISTENT | Note only |
| 104 | DS1 L20; READER L5–7; RRN L88 | **The record extremes' period.** DS1 L20 gives the extremes (−31.2 / −77.0 °C) from a GHCN-Daily record at the station ~7 km away, "daily observations 1996–2026". READER L7 and RRN L88 give that same station's record on file as 2005–2026 ("22 yrs on file"). A record beginning in 1996 at a station whose READER record begins in 2005 is unexplained on admitted lines. The figures' own live line (the spec, L102, L139, L142) is not on this list: **not checkable here beyond the datasheet.** | Step 1 row 41 carries "daily observations 1996–2026" as hard canon; contract L330, L350–352 admit L102, L139, L142 | MISSED | Carry to `\| **Step 3** \|` (REQ-104); RF-104 |
| 105 | DS1 L21; PFL L83 | **Winds 3–5 m/s, a wind minimum.** The live line (spec L103) is not on this list. PFL L83's plateau regime ("No wind to remove it") agrees in kind. | Contract L330; Step 1 row 42; Step 2 rows 7, 12, RF-8 | CONSISTENT | Note only |
| 106 | DS1 L22; PFL L8–10 | **"Annual precipitation ≈ 15–20 mm water equivalent": which quantity?** PFL L9–10: an Antarctic "annual precipitation" figure "can mean four different things, differing by more than an order of magnitude, and sources rarely say which one they publish". No step says which of the four (falls aloft, reaches the surface, accumulates, gauge-caught; PFL L23–37) the 15–20 mm is. | Step 1 row 41 ("about 15–20 mm water equivalent a year"); Step 2 §1.1 L120–121; contract L331 | MISSED | Carry to `\| **Step 3** \|` (REQ-105); what changes: wording |
| 107 | DS1 L23; PFL L119 | **Falls ~20 · Lands ~18 · Lost ~2 mm/yr.** PFL L119 (the city's row) and DS1 L23 (citing spec L108–111) agree exactly. | Contract L335–336; Step 1 row 43; Step 2 rows 1, 11 | CONSISTENT | Note only |
| 108 | PFL L83, L90–91, L113, L119 | **The retention coefficient's basis** (open: contract RF-13, REQ-14; Step 2 REQ-6). PFL L83 and L113: PLATEAU retention ~90%. PFL L90–91: "Retention percentages are MODELED, applied from the published regional coefficients above. They are design-grade estimates, not per-station measurements — except where Part 3 marks a value ⭐ measured." The city's row (L119) carries no ⭐ mark. 20 × 0.90 = 18.0 exactly, so no site factor was applied. **Answered: the ~90% is the plateau regime's modeled coefficient, unadjusted, design-grade.** The contract's 17.1 mm variant (the same coefficient on the table's 19.0 mm) remains arithmetic only: the sheet applies it to its own "Falls" 20. | Contract L336 ("No admitted line says whether it is the raw published coefficient or one adjusted by the site's own factor"); Step 1 row 43; Step 2 row 11, REQ-6 | MISSED | Note: RF-13 is answered by this sheet; the design-grade standing the steps gave it is right. Carry to `\| **Step 3** \|` to verify the coefficients at the published sources PFL L44–47 names (LAW 0-R) (REQ-105) |
| 109 | PFL L49–52, L119; DS1 L23 | **"The air carries nothing off".** PFL L119: ~2 of ~20 mm a year (10%) is lost; DS1 L23: "Lost to sublimation/wind transport ≈ 2 mm/yr"; PFL L49–52: such loss is overwhelmingly snow that landed and was lifted again and evaporated while airborne. | Step 2 row 1 (L128): "Nothing on the dome is moved by weather: the air carries nothing off and the snow does not drift away"; row 11 (L138): the wind-driven drift is "certainly absent" | CONTRADICTS | Note only, for the next edit; carry the wording to `\| **Phase 3** \|`: "about nine-tenths of what falls stays; about a tenth returns to the air". What changes: wording; the named axis ("keeps what lies still") stands at ~90% |
| 110 | AUD L11–16; DS1 L25 | **Polar night ~131 days and midnight sun ~133 days.** AUD L12: polar-night and midnight-sun spans were wrong in 22 of 37 cities on 2026-09-04; the audit is to be read "before trusting any pre-2026-09-04 figure" (brief). The spans' arithmetic checks by hand (inclusive, non-leap February: 13+31+30+31+26 = 131; 15+30+31+31+26 = 133; 365 − 264 = 101 = 50 + 51). **Whether the spans were written or re-checked after the audit is not on any admitted line** (the spec is not on this list). | Contract L342 (ADMITTED); Step 1 row 44 ("HC (computed)"); Step 2 §1.1 (264 days), rows 4, 10; frame RF-16 | MISSED | Carry to `\| **Step 3** \|` (REQ-103): verify against a computed solar position for ~80°25'S, naming the horizon and refraction convention. What changes: if a span is wrong, a finding (row 4's "only September, outside it, is colder than May" rests on the span's end; the 264-day count; row 10) |
| 111 | AUD L13–16; DS1 L26 | **The monthly Daylight column.** AUD L13: the column was wrong in 30 of 37 cities; "Every city whose daylight column had been written before today was wrong somewhere in it." | Contract L348 ("Daylight (computed)", ADMITTED); Step 1 row 45 (HC) | MISSED | Carry to `\| **Step 3** \|` with row 110 (REQ-103). What changes: a finding only where a phase builds on a month's daylight; nothing in Step 2 does beyond the spans |
| 112 | READER L6–7, L9; RRN L5, L88, L93 | **The data-period label** (open: frame DD-14; Step 2 RF-4, Q-16). RRN L5: for automatic weather stations the method takes "every full year 1991–2025"; RRN L88: "record, 22 yrs on file 2005–2026; normal over 1991–2025"; L93: 21 years in every month. **Answered: "1991–2025" is the method's window for station records, and the years actually inside it are the 21 full years 2005–2025 (2026 is not full).** The label is incomplete rather than wrong; the means are unaffected. | Frame DD-14 ("year-count wording is internally unclear"); Step 2 RF-4 ("mislabeled"), Q-16 (correct to 2005–2025), DD row 83 | CONSISTENT | Note: the finding is answered; Q-102 refines Step 2 Q-16's wording |
| 113 | DS1 L27; RRN L1, L5 | **The derived and inverted columns** (Avg High / Avg Low inverted; Temp Range, Precip, Precip Prob derived). RRN checks the Mean column only; nothing on this list validates the derived columns. | Contract L348, RF-12; Step 1 row 45, row 92; Step 2 uses the Mean column only | CONSISTENT | Note only: the steps respect the spec's own limits |
| 114 | READER L15 | **Step 2's derived figures:** May–August −63.425 → −63.4; November–January −38.3; difference 25.1; February through November below −40 °C; every month below −34 °C (warmest −34.9). All recomputed by hand. | Step 2 §1.1 L119–124, rows 1, 4, 9 | CONSISTENT | Note only |
| 115 | AUD L9–11; DS1 L18; READER L9 | **The audit's "Mean annual temperature … 0 errors" (37 cities, 2026-09-04).** DS1 L18: the city's mean was "corrected 2026-10-21 from the Dome A record; the earlier −58 °C did not match the station"; READER L9: until 2026-10-21 the file was an 8-line "not in READER" stub. So on 2026-09-04 this city's mean could not have been checked against READER, and the figure it then carried was about 4 °C off. **The audit's headline does not hold for this city.** | No step cites the audit; every step uses the corrected ~−54 °C | CONSISTENT | Note only (a sheet-level difference, recorded); Q-108 |
| 116 | READER L4; DS3 L23 | **The climate file's "Climate authority" line** names the real station's national administration. Under the GPS law (entry 9 L8–13) it is a coordinate only. | Step 2 L81–82 ("The real station's operator appears in entries 4, 10, 11 and 14 and is never a cause") | CONSISTENT | Note only |
| 117 | DS3 L19 | **The satellite cold figure (approaching −93 °C).** | Contract L360, L440, REQ-15, Q-13 (held, not used); Step 2 row 68 (stays held) | CONSISTENT | Note only |
| 118 | DS3 L16 | **"−68 °C and perfectly calm" during the polar night** (a quoted spec phrase). It is not a monthly mean (the polar-night months' means are −61.4 to −64.2, READER L15) and no admitted line gives its basis. | Not used by any step (contract L359 admits only the stability clause of spec L151) | NOT YET DUE | Phase 3 (surface and texture): use only with a stated basis, never as a mean |

### 1b · Founders, renames, the GPS law, the era, the robot baseline, the treaty, the industry gate

| # | Sheet and line | Item | What entries 14–17 say, with lines | Outcome | Disposition |
|--:|---|---|---|---|---|
| 119 | Entry 8 L16–21 (Register L8–13) | Founders come only from the Register; a founding nation stands on geography and access; the station and its operator are infrastructure facts only | Contract row 69 (L467), G4 (L247); Step 1 rows 15–18; Step 2 G4 (L163–173) | CONSISTENT | Note only |
| 120 | Entry 8 L65 (Alias L3), L85–92 (Alias L98–105) | **The launching community's two names.** The alias table records that the one neighbor on the highway was renamed by `DR-42` (Batch 2, 2026-10-03), with its founders "unchanged" (`DR-35`; the same founding stock Step 1 row 15 carries from Register L64). Its L3: files that are records "were deliberately left with the old names". Rulings L780 (`DR-34`) predates the rename, so it carries the earlier name. **This answers the naming half of contract Q-18: the two names are one location.** | Contract row 70 (L468), Q-18 (L571: "Confirm that the two names denote one location (a rename)"); frame G0-12 (open); Step 1 L57–58, rows 15, 61, 103 | MISSED | Note: contract Q-18 narrows to L780's dependency clause only (Q-103). What changes: wording |
| 121 | Entry 8 L16–18 (rule 1) | A datasheet may not originate or restate a founding claim the Register does not hold | Step 1 row 102 (DS1 L38's "established by" the operator, never a cause) | CONSISTENT | Note only |
| 122 | Entry 8 L36 (Register L29) | Solar UTC = round(longitude ÷ 15) | Step 1 row 17 (77°07'E ÷ 15 = 5.14 → +5) | CONSISTENT | Note only |
| 123 | Entry 8 L45–48 | A spec's founding-population line naming the station's operator is not evidence of founders | Contract L44, L381 (L179 admitted for the Register's founders only); Step 1 row 15 | CONSISTENT | Note only |
| 124 | Entry 9 L8–13 | The GPS law and its self-check | Contract L44, row 69; frame DD-9; Step 1 RF-1; Step 2 L81–82 | CONSISTENT | Note only |
| 125 | Entry 9 L32–45 | The over-application warning: the law governs the builder, not the exile population's origin; refusing all ethnic material produces placeless places | Frame line 12 (composition stated flatly as stock); Step 2 SP-23 (the founding stock named once, as origin material) | CONSISTENT | Note only |
| 126 | Entry 9 L47–52 | After composition is established, origin stock may be taken into consideration | Step 1 row 22 (composition established); Step 2 G8 (L235–240: no independent signal yet) | NOT YET DUE | Phase 2 and the CST |
| 127 | Entry 9 L54–61 | The divergence principle: composition names the stock; time and place produce the culture | Contract RF-24; frame line 12; Step 2 row 33 | CONSISTENT | Note only |
| 128 | Entry 9 L86–92 (source L21, L23, L170) | **Where operational skill comes from.** A tradition cannot cross the gap; but operational skill in a founding-era story comes from "skilled exiles among the 2564 founding population (people with real institutional backgrounds of their own era, never tied to the station's program)", **or** is rediscovered from the station's records. Two admitted routes. | Step 1 rows 27–29 (no tradition crosses; consistent). **Step 2 row 21 (L178):** "Every technique was relearned from paper and equipment, not from a teacher: the founders had the instruments and the data, and no one who had ever done the work"; "its authority on its own methods rests on documents, not on elders"; row 59 (L415): the capacity half points only to rediscovery from records; CF-5 (L300–302) | CONTRADICTS | Carry to `\| **Step 3** \|` (the Unrecognized Instrument, Step 2 row 67) and Q-106. The sheet bars the station's practice, not the founders' own: whether founders or early arrivals (spec L179's specialists, Step 1 row 47) brought skill of their own era is open. Never as a national professional lineage (contract RF-10). What changes: a finding (row 21's first and third orders; row 59's capacity half) |
| 129 | Entry 9 L93–102 (source L148–156) | The six recorded violations, among them (3) never mentioning a pick's shared nationality with the station's builder and (6) no institutional continuity across the gap | Step 2 §1.4 (picks as list entries only; no nationality remark); row 20 (infrastructure and records only) | CONSISTENT | Note only |
| 130 | Entry 9 L104–109 (rulings L2034) | Dishes, music, dress, games and slang wait for the cultural synthesis; faith and holidays after it; no national music form | Contract rows 35–36; frame RF-6, RF-7 | CONSISTENT | Note only |
| 131 | Entry 10 L14–20 (README L17–28) | The two Acts; the era spans both and is mostly Act 2 | Frame AS-8, Q-3 (Act 2 inferred, provisional); Step 2 G8 (L238–239) | CONSISTENT | Note only |
| 132 | Entry 10 L24–34 (README L32–47) | The mechanism and its four qualifications | Frame AS-11; the steps refer to the tower by role | CONSISTENT | Note only |
| 133 | Entry 10 L36–42 (README L49–57) | What else sits at ~2688 (the tower's completion, the orbital tier, the Census I → II boundary) | Frame Q-4, RF-22; Step 2 RF-16 (the outpost's grid ties it to the tower's years) | CONSISTENT | Note only; the threshold stays the developer's (frame Q-4) |
| 134 | Entry 10 L53–57 (rulings L1994 item 6; L2003 item 10) | A pass captures a place at its height; an overall average across several peaks | Contract row 5; frame line 6; Step 1 row 55 | CONSISTENT | Note only |
| 135 | Entry 10 L47–48 | The form of words: "an X-founded Tepenian city", never "an X city" | No step writes a summary identity line | NOT YET DUE | Any later phase or summary line that names the city's founding |
| 136 | Entry 11 L23–24 (cold file L8–14) | **"Altitude costs a robot nothing. Cold costs a great deal."** The cold file, canon, states it of this very city: robots are unaffected by the conditions that kill humans here, "That is true and stays true. It is not the same as 'cold is free.'" **So the completion of spec L91's "a robot is unaffected" is already in canon, not only in the frame's Proposed G0-5.** | Frame G0-5 (L317, Proposed), Q-5; Step 1 row 58 ("Not in the spec … That completion is Proposed and not adopted"), Q-5; Step 2 L107–111, rows 3, 8, 9, 12, CF-3, RF-9 ("The shadow rests on a Proposed reading"), REQ-4 | MISSED | Note + Q-105: Step 1 row 58 is completed by canon; Step 2 RF-9's ground moves from Proposed to Tier U (sheet) on canon (cold file); frame REQ-4 and Step 2 REQ-4 are met for these points. What changes: a finding (the standing of row 12 and CF-3, the shadow) |
| 137 | Entry 11 L26–32 (cold file L23–51) | **Recharging and the death spiral:** safe cold charging at 5–10% of capacity, 10–20× slower; the three-way trade-off; below some charge a robot cannot warm herself enough to charge safely and "cannot recover alone"; so warmed charging shelters are infrastructure, "properly equipped" has a concrete meaning, a stranded robot is genuinely stranded. With entry 11 L157–159: a robot who runs dry is slowed, carried and fed back to life (rulings L2003 item 4) | Frame G0-5 summarizes only "capacity loss when recharging below freezing"; Step 2 row 8 (warmth and charge every rest; "what fails first … the charge itself, for every resident at once"); row 12 | MISSED | Carry to `\| **Phase 3** \|` (warmed charging shelters as built form) and `\| **Phase 4** \|` (rescue as a category of work; the threshold kept unwritten by the write rule). What changes: a finding (row 8's failure reads "a resident who cannot recover alone", and rescue enters daily life) |
| 138 | Entry 11 L33–36 (cold file L55–73) | **Two penalties and a third effect:** reversible capacity loss, permanent plating damage from one bad charging decision, and output sag (peak power falls even with charge remaining). The source adds, at its L63, that the capacity loss is "far worse" at the deep-cold ambient the file is written for (a plateau setting; another location: not used) than at −20 °C; the sheet omits that clause (V13) | Frame G0-5 (capacity at 50–60% by −20 °C only); Step 2 row 9 | MISSED | Carry to `\| **Phase 4** \|`. What changes: wording (row 9 gains output sag and the permanent penalty) |
| 139 | Entry 11 L37–39 (cold file L77–83) | **Mechanical effects:** embrittlement (impact damage becomes disproportionate), lubricant failure below ~−40 °C, elastomer glass transition and coolant leaks | Frame G0-5 ("embrittlement and solidifying lubricants below −40 °C"); Step 2 row 9 ("stiffening") | MISSED | Carry to `\| **Phase 3** \|` (equipment and joints) and `\| **Phase 4** \|`. What changes: wording |
| 140 | Entry 11 L40–43 (cold file L87–107) | The inversion: a robot is safer moving than resting; staged movement, no long outdoor halts | Step 2 row 12, CF-3 (content agrees) | CONSISTENT | Note only (its standing: row 136) |
| 141 | Entry 11 L44–46, L157–161 (general L495–507; rulings L2003 item 4) | Cold can probably kill; write that a robot left in the cold can die, never how or below what temperature | Frame L451; Step 2 L19–20 | CONSISTENT | Note only |
| 142 | Entry 11 L83–86 (general L379) | Human presence forbidden here as a safety measure, not anti-human sentiment | Contract row 23; frame property 1; Step 1 row 12 | CONSISTENT | Note only |
| 143 | Entry 11 L50–51, L152–156 (rulings L2003 item 5) | Siligel mined, processed, shipped; processing is exothermic, so warmth costs siligel | Frame AS-4, RF-17; Step 2 row 8 | CONSISTENT | Note only |
| 144 | Entry 11 L174–177 (rulings L2034 item 4) | A robot's charge is electric charge from the supply, **and warming a cold cell to charge it also draws on the supply** | Step 1 row 54 and frame AS-6 carry only the first half (from brief §4 item 12); Step 2 row 8 | MISSED | Carry to `\| **Step 3** \|` (the supply research, Step 2 REQ-5). What changes: wording (row 8: in the dark months the supply pays for the warm-up as well as the charge) |
| 145 | Entry 11 L69–71 | The ULM writes the day's structure; what people do with free time is the CST's; a charging robot dreams | Frame RF-16, RF-19; Step 2 row 10 | NOT YET DUE | Phase 4 |
| 146 | Entry 11 L143–147 (rulings L2003 item 2) | Senses lean to place, a tendency | Frame RF-14 | NOT YET DUE | The phases that write residents' tendencies |
| 147 | Entry 11 L106–112 | Nearly every city has its own chamber | Frame AS-5, RF-18, Q-9 | CONSISTENT | Note only |
| 148 | Entry 12 L49–52 (draft L55), Art. II.3.3 | The treaty's own in-world statement of the GPS law: an assigned population need not share the national origin of the Power that maintained its station | The steps ground the same rule on `DR-19` only (contract L44; Step 1 row 18); no step cites the article | MISSED | Note only; corroboration, tagged `[treaty draft]` if used. What changes: none |
| 149 | Entry 12 L45–48 (draft L54), Art. II.3.2 | Allocation staged over years | Step 1 row 62; contract REQ-10 (the arrival mode) | NOT YET DUE | The histories after the ULM (`DR-16`) |
| 150 | Entry 12 L42, L147–151 (draft L50; rulings L2034 item 5) | Humans could keep arriving after the signing; robots after the signing stay open | Not used; this city has no humans by protective policy | NOT YET DUE | Phase 2, where the city's renewal is written (Step 2 row 40) |
| 151 | Entry 12 L85–86 (draft L88), Art. V.1 | **Nuclear prohibition.** The article bans nuclear explosive devices and the disposal of radioactive waste in the Federation, "without exception and without term"; the sheet's gloss (it "explains why" the nation runs on the tower's grid model "instead of nuclear power") is commentary, broader than the article (V21) | The city's supply is unwritten: contract REQ-18; frame AS-6; Step 2 rows 7, 56, RF-8, REQ-5. No step cites the article | MISSED | Carry to `\| **Step 3** \|` tagged `[treaty draft]`; Q-107 on its scope. What changes: none now; it bounds the supply candidates Step 3 researches |
| 152 | Entry 12 L57–61 (draft L63), Art. III.1 | Regional groupings | Contract row 45; frame RF-26 (reserved, `DR-17`) | CONSISTENT | Note only |
| 153 | Entry 12 L64–71, Art. IV.1.2 | Robots' legal standing routed to Tepenian law | Law waits for the DCI (contract row 37) | NOT YET DUE | The DCI |
| 154 | Entry 13 L8–31 (README L8–19); DS1 L8 | The food-layer carve-out and the citation gate | Step 1 row 56 (datasheet material, nothing rests on it); Step 2 tags every industry figure [DoI derivation] | CONSISTENT | Note only |
| 155 | Entry 13 L38–40 (rulings L1638–1645) | Population, workforce, difficulty, baseline and distinctive tier are citable; since 2026-11-03 the baseline includes the robot-keyed term, 15.75 per 1,000 robots. **This also dates Step 1 row 97's stale "71.4%":** 100 − 28.6 = 71.4, the share left before the robot term was added; 28.6 + 1.575 = 30.175 ≈ 30.2, and 100 − 30.2 = 69.8 (RF-102) | Step 2 row 16 (15.75 per 1,000 → 2,338.8 workers, 1.575 points); Step 1 row 97, Q-12, REQ-11; Step 2 DD row 80 | CONSISTENT | Note: Step 1 row 97 answered in part (RF-102) |
| 156 | Entry 13 L44 | **"`16` Half B's MAND% / FREE% split: CITABLE AS THE FIRST-PASS SPLIT ONLY … The city's own 'DETERMINED' section of `16` … supersedes it — quote both and say which governs."** With entry 13 L93–95 and rulings L1398 (`DR-73`): every national-role percentage is a share of the distinctive tier. DS1 L32's §22 figures fit that exactly: 38,883 ÷ 103,688 = 0.375, so §22's "Mandated 26.2%" is 37.5% of the distinctive tier (RF-103) | Step 2 Q-5 (L609–615): "Half B's 0.0% is the national mandate … and governs in-run, since it is the MUST OPEN address"; DD row 78 (L665: "Live Half B for the national mandate"); RF-10 (L532–536: "§22's mandated share cannot be the national one"); rows 13, 19 (69.8% free, ≈ 103,700), 48, 70; CF-4; the §4.0 rule-2 check (L360–365); row 53 step 3; row 54 ("what enforces it", "imposed or chosen"); row 55; row 64's plain statement ("a chosen half that nothing above the city orders") | CONTRADICTS | Developer question (Q-104) and carry to `\| **Step 3** \|` with Step 2 REQ-7 (read §22 before any phase writes the function as unordered). What changes: **a spine-level item** (see §2) |
| 157 | Entry 13 L45–46, §2a | An export headcount and a "feeds N people" claim are not citable | No step writes one; the region taking the chambers is written qualitatively (Step 2 row 13) | CONSISTENT | Note only |
| 158 | Entry 13 L41, §5 row 3 | A city's own freedom margin is its own number; the distributional and cross-city reading is `DR-4`-blocked | Step 2 rows 19, 48 (the city's own share, no cross-city reading) | CONSISTENT | Note only (but which figure governs: row 156) |
| 159 | Entry 13 §5 row 2 | Real-world namesakes never used as characterization | Contract L43, L383 ("The name was kept" a naming fact only) | CONSISTENT | Note only |

**Counts:** 59 rows (101–159). CONSISTENT 35 · MISSED 13 (104, 106, 108, 110, 111, 120, 136, 137, 138, 139, 144, 148, 151) · CONTRADICTS 3 (109, 128, 156) · NOT YET DUE 8 (118, 126, 135, 145, 146, 149, 150, 153). Climate rows traced: 18 (101–118).

### 1c · Sheet validation (each line used, against the live source line it cites)

| # | Sheet and line | Cited source and line | Result |
|--:|---|---|---|
| V1 | Entry 8 L16–21 (rules 1–2) | Founding Register L8–13 | MATCHES |
| V2 | Entry 8 L22–36 (rules 3, 4, 6; status key; Solar UTC) | Founding Register L14–29 | MATCHES (the source's rule 5, L17–18, is omitted and marked, as the sheet says) |
| V3 | Entry 8 L41–61 (the standing law on culture and ethnicity) | project `CLAUDE.md` L109–L129 | **SOURCE MOVED.** L109–129 now hold the end of LAW 0-P's consequence note and the start of the "Non-negotiables" list (the differentiation-table, raw-QA and Review Panel bullets). The bullet the sheet quotes stands later in that same list; its text agrees with the project instructions as loaded into this session. Its exact new line was not opened (cited lines only) (REQ-106) |
| V4 | Entry 8 L65 | Alias Table L3 | MATCHES in substance (records, quotes and frozen inputs keep the old names; the table is how to read them) |
| V5 | Entry 8 L85–92 (Batch 2 table) | Alias Table L98–105 | MATCHES |
| V6 | Entry 9 L70–72 | GPS-law file L160 | MATCHES (the naming fact is `DR-28`'s, as the sheet's 2026-11-18 correction says) |
| V7 | Entry 9 L86–92 | GPS-law file L21, L23, L170 | MATCHES |
| V8 | Entry 9 L93–102 | GPS-law file L148–156 | MATCHES (item 4's disambiguation, L154, condensed faithfully) |
| V9 | Entry 9 L104–109 | Rulings L2034, items 2–3 | MATCHES |
| V10 | Entry 10 L14–20 | Second Interwar README L17–28 | MATCHES |
| V11 | Entry 10 L24–42 | Second Interwar README L32–57 | MATCHES |
| V12 | Entry 10 L53–57 | Rulings L1994 item 6; L2003 item 10 | MATCHES |
| V13 | Entry 11 L21–46 | Cold-physiology file L1–140 | **DIFFERS:** the sheet's L33–34 gives "−20–30% near freezing, down to 50–60% at −20 °C" and drops the source's L63 clause that the loss is "far worse" at the deep-cold ambient the file is written for (a plateau setting; another location: not used). Everything else (5–10%, 10–20×, the three-way trade-off, the death spiral, output sag, embrittlement, lubricant failure below ~−40 °C, elastomer leaks, the inversion, the four open items) matches |
| V14 | Entry 11 L83–86 | General physiology file L379 | MATCHES |
| V15 | Entry 11 L143–161 | Rulings L2003 items 2–5; general physiology file L495–507 | MATCHES |
| V16 | Entry 11 L174–177 | Rulings L2034 item 4 | MATCHES |
| V17 | Entry 12 L42 (Art. II.2.5) | Treaty draft L50 | MATCHES |
| V18 | Entry 12 L45–52 (Art. II.3.2–3) | Treaty draft L54–55 | MATCHES |
| V19 | Entry 12 L57–61 (Art. III.1) | Treaty draft L63 | MATCHES (the subnet gloss is marked as the sheet's own) |
| V20 | Entry 12 L74–75 (Art. IV.2.2) | Treaty draft L76 | MATCHES |
| V21 | Entry 12 L85–86 (Art. V.1) | Treaty draft L88 | **DIFFERS:** the article bans "nuclear explosive device[s]" and the disposal of "radioactive waste material"; the sheet's "No nuclear devices/waste" widens the first, and its gloss about nuclear power is commentary the article does not state |
| V22 | Entry 13 L17–31 (the carve-out) | Industry README L8–19 | MATCHES, word for word |
| V23 | Entry 13 L40 (the robot-keyed term) | Rulings L1638–1645 | MATCHES (12.5 + 3.25 = 15.75 per 1,000 robots) |
| V24 | Entry 13 L93–98 (`DR-73`) | Rulings L1393–1403 | **DIFFERS (one word):** the sheet says "Every mandated-role percentage"; the source (L1398) says "Every national-role percentage". The rule is the same; the source's word bears on row 156 |
| V25 | Entry 13 L44 (Half B against the DETERMINED section) | No line cited; `16` is not on this list | NOT CHECKABLE |

**Validation counts:** 25 rows. MATCHES 20 · DIFFERS 3 (V13, V21, V24) · SOURCE MOVED 1 (V3) · NOT CHECKABLE 1 (V25).

---

## 2 · What changes, if anything (MISSED and CONTRADICTS rows only; no step is rewritten)

| Row | Changes a … | How much |
|--:|---|---|
| 104 | finding? no | **Wording:** Step 1 row 41's "daily observations 1996–2026" carries an unexplained start year; the extremes stand as station-attributed figures until Step 3 checks the record |
| 106 | finding? no | **Wording:** "15–20 mm water equivalent" should say its quantity is not stated |
| 108 | finding? no | **Wording:** contract RF-13 and Step 2 REQ-6 can name the basis (the plateau regime's modeled coefficient, design-grade, no site factor). Row 11's size still waits on a snow density |
| 109 | finding? no | **Wording:** Step 2 rows 1 and 11 overstate the keeping (about a tenth is lost to the air). The axis and CF-1 stand |
| 110 | a finding, conditionally | Only if Step 3 finds a span wrong: row 4's September/May contrast, the 264-day count and row 10 move with it |
| 111 | a finding, conditionally | As row 110, for any later phase that uses a month's daylight; nothing in Step 2 does |
| 120 | finding? no | **Wording:** contract Q-18 loses its naming half; Step 1 rows 15, 61 and 103 can drop "names the launching community differently" as an open point. The founders are unchanged |
| 128 | **a finding** | Step 2 row 21's first and third orders ("no one who had ever done the work"; "authority … on documents, not on elders") claim more than the law allows: the law names skilled members of the founding population as a source of practice. Row 59's "nowhere at all" holds for the station's handed-down form only; its capacity half may also lie in the founding population or the early arrivals. CF-5 holds for the station's practice. The axis sentence does not turn on it |
| 136 | **a finding** (standing) | Step 1 row 58 is completed by canon, so it no longer stays one-sided; Step 2 row 12 and CF-3 (the shadow) rest on Tier U and canon rather than a Proposed frame reading; Step 2 RF-9 can close. Content unchanged |
| 137 | **a finding** | Step 2 row 8's "what fails first": a lapse in warm charging fails a resident who then cannot recover alone, so rescue (carrying, feeding back) becomes a category of work, and warmed charging places are infrastructure. Write rule kept: no threshold, rate or temperature |
| 138 | finding? no | **Wording:** row 9 gains output sag and the permanent penalty |
| 139 | finding? no | **Wording:** row 9 gains disproportionate impact damage and coolant leaks |
| 144 | finding? no | **Wording:** row 8: the supply pays for warming cells as well as for the charge |
| 148 | none | Corroboration only |
| 151 | none now | It bounds Step 3's supply research (`[treaty draft]`), subject to Q-107 |
| 156 | **a spine-level item** | By entry 13 L44, `16`'s DETERMINED section governs over Half B. Under it the city's workforce carries a mandated share of 26.2% (38,883 robots, exactly 37.5% of the distinctive tier, as `DR-73` defines national-role shares), and the free share is 43.6%, not 69.8%. What moves: CF-4's premise ("the national labor accounting mandates nothing"), RF-10's inference that §22's share "cannot be the national one", row 13's third order, row 19's 69.8% (≈ 103,700), row 48, the Phase 3 handoff (row 70), the §4.0 rule-2 split, reading F's "chosen and unmandated" half (rows 53–55) and the plain statement under the named axis ("a chosen half that nothing above the city orders"). **What does not move on admitted lines:** the axis sentence itself (row 64), and whether the mandated roles cover the relay or the archive (Step 2 RF-11), which needs §22 itself |

---

## 3 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here
- **RF-101 — The annual mean is within rounding of the plain average.** The twelve rounded means average −53.958; the unrounded average lies between about −54.008 and −53.908, so −53.9 is reachable from it at one decimal. The month-weighted average reaches −53.9 only at the edge. The tool's annual method is on no admitted line. Would decide: nothing in-run (no finding turns on 0.1 °C). Not adopted; the spec's ~−54 °C governs.
- **RF-102 — The "71.4%" is the pre-2026-11-03 share.** 100 − 28.6 = 71.4; with the robot-keyed term added under `DR-97` (2026-11-03; entry 13 L40), 28.6 + 1.575 = 30.175 ≈ 30.2 and 100 − 30.2 = 69.8. The note at DS1 L33 looks written before the term was added. Would decide: Step 1 row 97 and Step 2 DD row 80. Not adopted as proven: `16` §22 is not on this list.
- **RF-103 — §22's mandated share is exactly 37.5% of the distinctive tier.** 38,883 ÷ 103,688 = 0.375 (DS1 L32). Under `DR-73` (rulings L1398: "Every national-role percentage … is taken of the city's distinctive tier") that is the form a national-role share takes. Would decide: CF-4 and row 156. Not adopted; which roles make up the 37.5% is §22's.
- **RF-104 — The extremes' record starts in 1996; the station's READER record starts in 2005.** DS1 L20 against READER L7 and RRN L88. The datasets differ, so this is not proof of an error, but no admitted line explains a station record nine years older than the station's own record. Would decide: the extremes' period label, and possibly which station supplied them. Not adopted; Step 3 (REQ-104).
- **RF-105 — Counting every robot as workforce is the industry model's basis only** (rulings L2003 item 9, opened here to validate entries 10 and 11; it is not carried by any sheet). Would decide: the wording of Step 2 row 19's "≈ 103,700 workers" and row 13's "counts the whole population as workforce", which should read as model quantities, never as residents' actual employment. Not adopted; recorded for the phases.
- **RF-106 — The robot sheet's dropped clause.** The cold file L63 says capacity loss is "far worse" at the deep-cold ambient it is written for (a plateau setting) than at −20 °C; the sheet (L33–34) omits it. For a city whose every monthly mean is −34.9 °C or colder, the omitted clause is the one that applies. Not adopted as a figure: the source gives no number below −20 °C, and the write rule forbids inventing one.

### Requests (REQ)
- **REQ-101 — To the orchestrator: the spec's climate lines on the next climate check's list.** The datasheets cite the spec (L100–104, L108–111, L117–120, L126–137, L139, L142, L145) for every extreme, the wind, the spans and the table; with the spec off this list, those figures were traceable only to the datasheet. Sensitivity: moderate.
- **REQ-102 — `16` §22 (the city's DETERMINED section) on the list of the next unit that touches G3, CF-4 or Phase 3** (carries Step 2 REQ-7), now with entry 13 L44's rule that it governs. Holds back: row 156's resolution. Sensitivity: high.
- **REQ-103 — To Step 3: verify the polar-night and midnight-sun spans and the Daylight column** against a computed solar position for ~80°25'S, stating the horizon and refraction convention, because the corpus audit (AUD L12–16) found these wrong in most cities before 2026-09-04 and no admitted line dates the city's spans. Sensitivity: moderate.
- **REQ-104 — To Step 3: the extremes' station and record period** (RF-104). Sensitivity: low to moderate.
- **REQ-105 — To Step 3: which of the four precipitation quantities the spec's "15–20 mm" is, and the plateau coefficients at their published sources** (PFL L44–47), plus the precipitation sheet's Part 3 header lines that define its "Falls" column (outside this list's spans: L63–78, L95–112). Sensitivity: low to moderate.
- **REQ-106 — To the orchestrator: re-point entry 8's §B citation** (project `CLAUDE.md` "L109–L129" no longer holds the quoted bullet; V3). Sensitivity: low.
- **REQ-107 — To the orchestrator: add the robot sheet and the cold-physiology file to the list of any unit that rewrites Step 2 rows 8–12 or CF-3** (frame REQ-4 and Step 2 REQ-4 are met here only for the points in rows 136–139). Sensitivity: high.

### Questions for the developer (Q)
- **Q-101 — Is the annual mean's basis worth recording?** Recommended answer (PROVISIONAL): record that −53.9 is within rounding of the plain average of the unrounded monthly means (RF-101), keep the spec's ~−54 °C as governing, and ask the tool's annual method only if a finding ever turns on 0.1 °C.
- **Q-102 — The data-period wording (refines Step 2 Q-16).** Recommended answer (PROVISIONAL): label the mean "a 21-year record-period mean, 2005–2025, inside the method's 1991–2025 window for station records" (RRN L5, L88), in READER L6, spec L145 and DS1 L27–28; leave the means as they stand.
- **Q-103 — Does the alias table close contract Q-18's naming half?** Recommended answer (PROVISIONAL): yes. The one neighbor on the highway was renamed under `DR-42` with its founders unchanged (`DR-35`); rulings L780 predates the rename and keeps the old name, as records do (Alias L3). What remains open is only L780's clause making this city's founders depend on that community's final ruling, which the Register's ✅ appears to discharge.
- **Q-104 — Which `16` figure governs the city's mandate: Half B's 0.0% or §22's 26.2%?** Step 2 recommends Half B "since it is the MUST OPEN address"; entry 13 L44 says the DETERMINED section supersedes Half B. Recommended answer (PROVISIONAL): §22 governs, as the sheet says; Half B is quoted beside it as the first-pass split. CF-4 is then recast as open on what the 26.2% covers (whether the relay and archive are among its roles, Step 2 RF-11), and reading F's chosen/imposed split and the plain statement under the axis are held until §22 is read (REQ-102). The axis sentence itself need not change.
- **Q-105 — Is frame Q-5's cold reading canon?** Recommended answer (PROVISIONAL): yes. The cold file states that this city's human-killing conditions leave robots unaffected and that this "is not the same as 'cold is free'" (cold file L8–14; entry 11 L23–24). Close Step 1 row 58 as completed by canon and Step 2 RF-9 as grounded; keep the write rule.
- **Q-106 — May founders or early arrivals bring operational skill of their own era?** Recommended answer (PROVISIONAL): yes, as the GPS-law file allows (entry 9 L89–92; source L23, L170), as individual skill, never as a national professional lineage (contract RF-10). Step 2 row 21 then reads "no practice crossed from the station", and Step 3.6 asks whether the founding population or the early specialists (spec L179) carried a practice of their own era.
- **Q-107 — Does Art. V.1 exclude nuclear power, or only explosive devices and waste disposal?** Recommended answer (PROVISIONAL): cite the article's text only, `[treaty draft]` (draft L88), and treat the sheet's power gloss as commentary until the treaty work settles it; Step 3's supply research records the bound either way.
- **Q-108 — Annotate the corpus audit's headline?** Recommended answer (PROVISIONAL): yes; add a line that this city's mean annual temperature was corrected on 2026-10-21 (from −58 °C), after the audit's "0 errors", so the headline is not read as covering it.
- **Q-109 — Restore the cold file's "far worse" deep-cold clause (its L63) to the robot sheet?** Recommended answer (PROVISIONAL): yes, as written in the source, with no number added (RF-106).

---

## PROOF blocks

*Note: the PROOF blocks for entries 2, 4 and 12 are placed first, because each is followed by an EXEMPT line (standing line 5): entry 2's middle line names the real station's operator and its nation; entry 4's last line carries a place-derived adjective in a data-set title; entry 12's first line carries the treaty's title, which contains a place name. The remaining blocks follow in list order, so nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_0.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED
LMID: | Coordinates / real-world basis | Kunlun Station (China / CHINARE), Dome A (Dome Argus), East Antarctic Plateau, ~80°25′S, 77°07′E | `Specs/Kunlun.md` L20 |
LLAST: asymmetry check, reserved decisions — none of this exists until Kunlun's own Step 0 actually runs.
QUOTE: every full year 1991–2025 (automatic weather station; shorter record, a record-period mean); 21–21 years per month.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Full data range:** 2005–2026
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Falkland_Treaty_Quick_Reference.md
LRANGE: FULL
LINES: 154
L1: # Tier U Reference — The Falkland Treaty
LMID:   4. "The forfeiture described in this Article is not a penalty… but a consequence… of the human person's own
LLAST:   area, its fit with the draft's articles left to the treaty work.
QUOTE: No nuclear devices/waste in Tepenia, ever, without exception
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
QUOTE: Dome A AWS (READER AWS record), ~7 km from Kunlun Station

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
QUOTE: > ***Every city whose daylight column had been written before today was wrong somewhere in it.***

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
QUOTE: **Operational skill in a founding-era story** comes from **skilled exiles among the 2564 founding population**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Second_Interwar_Period_Quick_Reference.md
LRANGE: FULL
LINES: 57
L1: # Tier U Reference — The Second Interwar Period
LMID: 3. ⛔ **NOT the Tower's only effect** — it is primarily energy regulation, not the cause of everything.
LLAST:    `DEVELOPER_RULINGS_LOG.md` L1994; `DR-137` item 10, L2003.)*
QUOTE: ⛔ **A pass captures a place at its HEIGHT.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: FULL
LINES: 183
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: aren't produced sexually. Genuine internal pleasure-receptor network, not purely symbolic. Courtship customs
LLAST: - ⏸️ **Not decided (research):** robot sustenance at cities that do not process siligel (`DEC-616`).
QUOTE: ⭐⭐ **THE INVERSION: a robot is safer MOVING than resting.**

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
QUOTE: records −31.2 °C (January) and −77.0 °C (June), from a station ~7 km away, daily observations 1996–2026

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: Half B's 0.0% is the national mandate (L244–245 define "–" so) and governs in-run, since it is the MUST OPEN address
