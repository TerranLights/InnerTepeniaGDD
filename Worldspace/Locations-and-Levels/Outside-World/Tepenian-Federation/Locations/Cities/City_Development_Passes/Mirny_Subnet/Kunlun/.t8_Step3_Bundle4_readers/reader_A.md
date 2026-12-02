# Kunlun — ULM Step 3, Stage 3A, bundle 4 (site physics) — T8 Round 1, reader A

**No STOP note:** WebSearch never refused. 24 searches run, 64 fetch calls made. Today: 2026-12-01.

## 0 · Reading log

- Output file created first, with Write (2026-12-01).
- The list file read with Read: 9 entries (wc -l 9; the Read display shows a blank 10th line, not an entry). The brief and the list agree on the 9 entries and their spans.
- Entry 1, `Datasheets/Step_3.md`, whole, read FIRST. wc -l 13. Positional, by sed: line 1 "# Kunlun — Datasheet · Step 3"; middle line 7 "|---|---|---|"; last line 13 "names a real deficit to aim at". Note: the Read display numbered this file one line longer than sed does; positional fields are taken from sed (the physical lines).
- Entry 7, `Robot_Physiology_Quick_Reference.md` 1-50, read SECOND (one Read, offset 1, limit 50), before the primary sources. Positional: line 1 "# Tier U Reference — Robot Physiology"; middle line 25 is BLANK (sed); last line 50 "- **Siligel (food):** maintains/repairs internal". Line 4 cites the cold file at 184 lines; the cold file is entry 9 on this list, so the sheet's cold lines are checkable there.
- Entry 2, `00_RUNBOOK.md` 2569-2661 (93 lines), one Read. Positional: 2569 "# Step 3 — Research, aimed at"; middle 2615 (47th) "the one least like the others."; last 2661 is BLANK (sed).
- Entry 8, READER `Kunlun.md`, whole. wc -l 17. Positional: 1 "# Climate Reference: Kunlun"; middle 9 "**Rebuilt:** 2026-10-21 (this file"; last 17 "_Source: BAS READER (Reference Antarctic".
- Entry 9, `Robot_Cold_Physiology.md`, whole. wc -l 184. Positional: 1 "# ROBOT COLD PHYSIOLOGY — what extreme"; middle 92 "> ***Stopping is the dangerous act.***"; last 184 "*Full research record including verbatim". The lines that name other locations (L8-9, L99-107, L115-116, L179-182) were read as national canon only. Nothing from them is carried.
- Entry 6, `DEVELOPER_RULINGS_LOG.md` 2095-2121 (27 lines), one Read. Positional: 2095 "## `DR-147` · ✅ **KUNLUN'S STEP"; middle 2108 "| | |"; last 2121 "| **Files** | `Cities/Research_Logs/DECISIONS". The stocks named there are read as ancestry only.
- Entry 5, Research_Logs `README.md`, whole. wc -l 135. Positional: 1 "# Research Logs — one per location"; middle 68 is BLANK (sed); last 135 "> prevent.*". The Read display shows 136 lines; sed governs.
- Entry 3, `02_Spine.md`, whole, four Reads (1-200, 200-399, 400-599, 600-762). wc -l 762. Positional: 1 "# Kunlun — ULM Step 2: the spine"; middle 381 "     conditions their work needs.** On the"; last 762 "| SP-24 | **The EXEMPT mark on entry 10's". Row 68 (L485) was read at source, with the rows it cites (1, 7, 11, 28) and RF-4, RF-7, RF-8, REQ-6 and Q-3.
- Entry 4, `02.2_Step2_Amendment.md`, whole, four Reads (1-160, 160-329, 329-488, 489-641). wc -l 641. Positional: 1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle 321 "| 166 | **Row 55's third term**"; last 641 "| *Slips corrected* | — |". Row 229 (L465) was read at source, with rows 3, 19, 34, 38, 48, 56, 67, 69, 120, 125 and 168, RF-15 and REQ-11, which bear on it.
- Sheet validation: the sheet's cited source for every line used is the cold file (entry 9), already open in full. No further file was opened.
- **Web-tool copies not opened:** WebFetch saved five binary PDFs to its own `tool-results` folder (the Mizuho report, the IceCube paper, the 2020 seed review, a vapor-pressure table, a power-module design note). I did not open any of them. Opening a local file is outside this list, so each is logged under Documents wanted and treated as a TOOL dead end.
- **The list governs and agrees with the brief:** 9 of 9 entries read.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1-13 (read first) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569-2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1-762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1-641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1-135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095-2121 (27; `DR-147` to `DR-149`) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1-50 (read second) | ✅ OPENED |
| 8 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1-17 | ✅ OPENED |
| 9 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1-184 | ✅ OPENED |

**Generators used:** **G2** (the physical record; contract L245, as spine L85 cites it, present). This bundle researches only G2's physical readings (spine row 68; amendment row 229). G7 cannot move G2's physics (spine L216). Nothing here touches G3, G4, G5, G7 or G8, and G1 stays unopened (`DR-8`).

**Datasheet (entry 1) against the live sources:** DS L8 says no Kunlun research log exists yet, and DS L12-13 say no finding exists until Step 2 names a deficit. Both are dated: Step 2 and its amendment ran (entries 3 and 4), and `DR-147` (entry 6, L2102) names `Kunlun_Research_Log.md` Entry 2 as existing. The live sources govern. DS L9 (the picks) is not used by this bundle.

## Questions researched

| # | Question (my wording) | Row it comes from |
|--:|---|---|
| 1 | The air pressure at the dome, and its physiological (pressure) altitude | amendment row 229 (with row 34: equipment from lower ground and air pressure; row 32 / 124; CF-7's human object) |
| 2 | What thin air does to equipment brought from lower ground | amendment row 34 ("air pressure for Step 3"), carried in row 229 |
| 3 | How dry the air is, and whether it builds static | amendment row 229, row 48, row 125, row 168 (4) |
| 4 | Whether dry air dries seed, and whether drier keeps longer below −20 °C | amendment row 229, row 19 ("its reach below −20 °C for Step 3"), row 125 |
| 5 | Whether the ice under the instruments moves | amendment row 229 |
| 6 | Whether the snow and ice can carry a large fixed instrument | amendment row 229 |
| 7 | Whether anything degrades in store at this cold | amendment row 229, row 38, row 69 |
| 8 | How long surface work persists: the surface keeps traces | amendment row 229; spine row 68 (RF-7; rows 1, 11) |
| 9 | The design-grade accumulation, its coefficient's basis, and a snow density | spine row 68 (REQ-6; rows 1, 11; Q-3) |
| 10 | The READER data period | spine row 68 (RF-4; Q-16) |
| 11 | The satellite cold figure: researched, written only as a finding to check; the held figure stays held | spine row 68 (contract REQ-15) |

*Spine row 68 also names the calm air as little usable wind (RF-8) and the skiway and its season (RF-5). The brief assigns this bundle only RF-7, REQ-6, RF-4 and REQ-15, so I did not research RF-8 or RF-5. One wind fact surfaced anyway; it is written as an ornament (finding 21) for whichever bundle holds RF-8.*

## Search log

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| 1 | Dome A Antarctica surface air pressure hPa automatic weather station annual mean | 1 | Pointers to the PANDA network paper and a reanalysis-bias paper; no annual figure in the results | — |
| 2 | Dome A snow accumulation rate stake network water equivalent per year | 9 | 2026 stake preprint (used), 2011 traverse paper (used), 2019 velocity paper (used) | — |
| 3 | Dome A surface snow density kg m-3 firn core density profile Dome Argus | 9 | 2021 radar density paper (fetched, no Dome A numbers); 2008 first-measurements paper (used) | partial: SOURCES (no measured Dome A profile in reach) |
| 4 | Dome A telescope foundation design snow firn bearing capacity settlement Kunlun Dark Universe Survey Telescope | 6 | The telescope name is real-world. Results: SCAR talks and a SPIE 2024 paper on snow mechanics | — |
| 5 | "Dome A" telescope "compacted snow" OR "snow foundation" OR "snow compaction" pier tilt arXiv | 6 | **Near-duplicate of 4.** Same SPIE and SCAR sources; no arXiv version | QUERY (no new source) |
| 6 | South Pole elevated station hydraulic jacks raise building snow drift accumulation design life | 6, 8 | The station named is real-world. Results: the 2000 foundation-design article (used) | — |
| 7 | Dome A precipitable water vapor median mm terahertz site testing | 3 | PWV medians in a 2020 review, attributed to unpublished modeling; 2010 terahertz paper | numbers UNVERIFIED (review abstract opened, numbers not in it) |
| 8 | static electricity electrostatic discharge Antarctic plateau station dry cold air electronics damage | 3 | AAD equipment page (used); Mizuho report and IceCube paper (both PDFs unreadable) | partial: TOOL |
| 9 | electrical grounding on ice sheet high resistivity snow earthing problem Antarctic station lightning static | 3 | EarthScope (ice highly resistive, used); no station grounding practice | partial: SOURCES |
| 10 | orthodox seed longevity storage temperature below -20 C cryopreservation liquid nitrogen moisture content high-moisture freezing limit | 4, 7 | Genebank knowledge-base pages (site unreachable); general guidance | partial: TOOL |
| 11 | Walters seed aging continues in freezer storage glassy state molecular mobility lower temperature -80 liquid nitrogen longevity comparison | 4, 7 | 2019 glass paper (used); 2020 review (PDF unreadable); PMC (refused) | partial: TOOL |
| 12 | FAO Genebank Standards 2014 orthodox seeds dried equilibrium 10-25% relative humidity stored -18 ± 3 °C | 4 | The standards page (no values); the standards PDF refused (403) | SOURCES (refused) |
| 13 | South Pole station indoor relative humidity extremely low heated air dry percent | 3, 4 | The station named is real-world. No measured indoor figure, only anecdotes (not used) | SOURCES |
| 14 | saturation vapor pressure over ice table -60 °C -50 °C hPa Murphy Koop | 3, 4 | The Vömel formula page (used); a scanned table (PDF unreadable) | — |
| 15 | Dome A physiological altitude equivalent pressure altitude cold low pressure polar plateau human hypoxia | 1 | General hypoxia physiology only | QUERY |
| 16 | Antarctic plateau barometric pressure lower than standard atmosphere "physiological altitude" South Pole winter | 1 | **Near-duplicate of 15.** The station named is real-world. Monthly physiological altitudes in station reports (server refused); a station blog (used) | partial: SOURCES (reports refused) |
| 17 | why barometric pressure lower at high latitude cold air column Antarctic plateau West "barometric pressure" altitude latitude season | 1 | RMetS explainer (used) | — |
| 18 | electronics derating high altitude low air pressure convective cooling hard disk drive altitude limit 3000 m Antarctic plateau observatory | 2 | Schneider FAQ (used); Flex note (PDF unreadable); forum posts (not used) | — |
| 19 | old traverse vehicle tracks still visible years later East Antarctic plateau satellite imagery low accumulation | 8 | Glazed surfaces and route mapping; nothing on how long tracks persist | QUERY and SOURCES |
| 20 | Dome Argus snow surface features hoar frost diamond dust surface roughness low wind snow redistribution study | 8 | Hoar at another high dome (real-world; name withheld here) (used); nothing for Dome A itself | partial: SOURCES |
| 21 | Scambos 2018 ultralow surface temperatures East Antarctica -98 °C satellite Dome A Dome Fuji ridge | 11 | The paper and the AGU release (used). *The string is logged verbatim as the brief requires. It carries a real-world place name that is also a location name of this universe; that name is not reproduced elsewhere in this output.* | — |
| 22 | Dome A AWS lowest temperature recorded -82.5 °C July 2005 | 11 | The AAD page (used); a Wikipedia mirror (not independent) | — |
| 23 | Dome A automatic weather station temperature record sensor height snow burial inhomogeneity cooling trend 2005-2020 | 10 | The AAD details page (used); a snow-burial abstract and a 2014 paper text, seen in results only | partial: no paper corrects this record |
| 24 | Vertucci Roos optimum seed moisture content increases as storage temperature decreases ultra-dry seeds low temperature | 4 | Two Vertucci and Roos abstracts (used) | — |

**Pages fetched** (only pages I used or tried to use; redirect hops are folded into their target):

| URL | What it gave | Use |
|---|---|---|
| https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html (fetched twice) | Rows run 2005-2026: 2005-2025 complete, 2026 Jan-Nov. "Produced on 01-Dec-2026". Every January and June value | **CHANGES** (findings 1, 2) |
| https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.pressure.html (fetched twice) | Monthly pressure 2005-2026, with a bracketed number beside each value (unlabeled; read here as data completeness, UNVERIFIED) | **CHANGES** (findings 3, 4) |
| complete.bioone.org full-text page for doi 10.1657/1938-4246-46.3.669 | Empty page | NOT USED (TOOL) |
| https://essd.copernicus.org/articles/14/5019/2022/essd-14-5019-2022.html (twice) | Ding et al. 2022 (PANDA network): dome-area pressure 585 hPa; Dome A annual mean −50.4 °C; driest records at Dome A; winter anemometers freeze; sensor heights drop as snow accumulates | **CHANGES** (findings 2, 3, 6) |
| https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/egusphere-2026-2150.pdf | Larger than the fetch limit | NOT USED (TOOL) |
| https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/ | Zhang et al. 2026, posted 27 May 2026, in discussion: SMB 24.14 corrected and 22.19 uncorrected kg m⁻² a⁻¹ (2008-2024); RACMO 17.50; sublimation 2.34, deposition 0.87 mm w.e. a⁻¹; net vapor flux 5.7% | **CHANGES** (findings 13, 16) |
| https://www.cambridge.org/core/product/C24A452C3F886271B20E20754804F306/core-reader (two parts) | Yang et al. 2021: radar density method; Dome A values only in image tables; mean temperature −58.5 °C for the area | NOT USED (no Dome A numbers in text) |
| https://www.cambridge.org/core/product/1037CF9F2E187242D744EF9AEB2E8994 (the 2011 traverse paper, two fetches) | Ding et al. 2011: surface density 310 kg m⁻³ in the Dome A area (diamond dust); 35 kg m⁻² a⁻¹ (2005-08) on a 100 m array; 54% SD; sastrugi 30-60 cm in the Dome A area | **CHANGES** (findings 14, 15) |
| core-prod.cambridgecore.org PDF of the 2008 first-measurements paper | Host not found | NOT USED (TOOL); the product page was used instead |
| https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1 | Xiao et al. 2008: surface snow <0.2 g cm⁻³; pore close-off 0.81-0.85; AWS snow height 11 cm (2005) and 5 cm (2006); pits 0.023 and 0.034 m w.e. a⁻¹; 10 m firn −58.3 and −58.2 °C; ice ~3,050 m; slope <0.009% | **CHANGES** (findings 9, 11, 13, 14, 19) |
| https://www.cambridge.org/core/journals/annals-of-glaciology/article/reestablishment-of-icesurface-velocity-field-and-snow-surface-elevation-change-around-dome-argus-east-antarctica/88913E8854561EF358282D34C1828A02 | Ke et al. 2019: velocity 0.8-28.7 cm a⁻¹, mean 10.4 over 47 poles (2008/2013/2016); surface rise 6.6 ± 0.7 cm a⁻¹; SMB-derived 7.6 ± 1.9 | **CHANGES** (findings 11, 14, 16) |
| events.icecube.wisc.edu contribution PDFs for events 266 and 144 | HTTP 404 | NOT USED (SOURCES) |
| https://events.icecube.wisc.edu/event/144/contributions/7736/ | Wen and Gong, SCAR AAA 2021 abstract; topics only, no numbers | ORNAMENT |
| https://events.icecube.wisc.edu/event/266/contributions/11183/ | Wen et al., SCAR AAA 2025: a 15 m tower for a 2 m-class telescope on a weak snow foundation; strength 1.962 MPa (RMS); snow stress 0.047 MPa; boundary layer 13.9 m; 10 m/s wind | **CHANGES** (findings 12, 20) |
| SPIE page for paper 13094-161 → spiedigitallibrary 10.1117/12.3013677 | Redirect, then an empty page | NOT USED (refused or paywalled) |
| https://openpolar.no/Record/crspieintl:10.1117%2F12.3013677 | Bot-protection denial | NOT USED (refused) |
| https://southpolestation.com/foundationdesign.html | Berry and Braun, ASCE *Civil Engineering*, Dec 2000. The station is real-world. 840 mm settlement in 50 years without the building, 990 mm at 48 kPa; 150 mm design differential; jacked twice by 3.7 m | **CHANGES** (finding 12; a comparable) |
| https://www.antarctica.gov.au/science/technology/scientific-equipment/ | AAD, updated 31 Mar 2023: dry air brings large static; cables shatter; lubricants thicken; seals fail | **CHANGES** (findings 8, 10) |
| nipr.repo.nii.ac.jp Mizuho record → the repository's own storage link | Binary PDF, unreadable | NOT USED (TOOL); Documents wanted |
| https://arxiv.org/abs/1111.2742 and https://arxiv.org/pdf/1111.2742 | Abstract only; the PDF was unreadable | NOT USED (TOOL) |
| earthscope.org → https://ngf.earthscope.org/news/scientists-spy-salty-groundwater-system-beneath-antarctic-ice-stream | 11 Oct 2022: "glacier ice is highly resistive — it does not help electricity flow" | **CHANGES** (finding 8) |
| cropgenebank.sgrp.cgiar.org (two pages) | Host not found | NOT USED (TOOL) |
| cambridge.org Seed Science Research S0960258520000239, and the article page | Binary PDF; the article page returned 404 | NOT USED (TOOL); Documents wanted |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC6646689 | Browser-check page | NOT USED (refused) |
| https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.00920/full | Ballesteros and Walters 2019: dry glasses change with time; short-range motion persists at low temperature | ORNAMENT (finding 10) |
| https://www.fao.org/agriculture/crops/thematic-sitemap/theme/seeds-pgr/gbs/en/ ; fao.org/3/a-i3704e.pdf → openknowledge.fao.org | Topic list only; the PDF returned 403 | NOT USED (refused); Documents wanted |
| https://cires1.colorado.edu/~voemel/vp.html | The Murphy and Koop (2005) ice and water formulas | **CHANGES** (finding 7) |
| ualberta vapor-pressure table PDF | Scanned; unreadable | NOT USED (TOOL) |
| https://arxiv.org/abs/1408.0279 | Hu et al. 2014 abstract: 2 m −54 °C, 14.5 m −46 °C; inversion more than 70% of the time, often over 25 h; wind 1.5 m/s at 4 m | **CHANGES** (findings 20, 21) |
| https://arxiv.org/abs/2010.04972 | Shang 2020 abstract: "extremely low" water vapor, no numbers | ORNAMENT (finding 6) |
| amrc.ssec.wisc.edu monthly station report PDF | Connection refused | NOT USED (refused) |
| https://brr.fyi/posts/pressure-altitude | 5 Aug 2023. The station is real-world: 657.8 mb ≈ 3,496 m pressure altitude against 2,835 m physical. Its rotation-bulge explanation is a simplification (finding 4) | ORNAMENT |
| https://doaj.org/article/893ba5fd0b33445f8e7c4f2b7821b163 | 403 | NOT USED (refused) |
| https://rmets.org/metmatters/why-does-pressure-fall-more-slowly-warm-air-cold-air | 20 Jun 2017: pressure falls faster with height in a cold column | **CHANGES** (finding 4) |
| https://en.wikipedia.org/wiki/Pressure_altitude | NOAA formula h = 145366.45[1 − (p/1013.25)^0.190284] ft | **CHANGES** (finding 4) |
| https://www.se.com/uk/en/faqs/FA341875/ | Schneider, 14 Mar 2018 (modified 19 Jun 2026): lower air density cools less; lower dielectric strength needs wider spacing; derating and an altitude cap | **CHANGES** (finding 5) |
| flexpowermodules.com → flex.com design note 025 | Binary | NOT USED (TOOL) |
| https://tc.copernicus.org/articles/7/1247/2013/ | Champollion et al. 2013, at another high dome (real-world): hoar covers the surface almost half the time; it forms in days and goes in hours | **CHANGES** (finding 15) |
| https://news.agu.org/press-release/coldest-place-on-earth-is-colder-than-scientists-thought/ | 25 Jun 2018: −98 °C in hollows 2-3 m deep, south side of high ridges, Jul-Aug, 2004-2016 | **CHANGES** (finding 17) |
| https://research-portal.uu.nl/en/publications/ultralow-surface-temperatures-in-east-antarctica-from-satellite-t/ | Scambos et al. 2018, GRL 45(12): ~100 sites; basins <200 km², ~2 m deep, above 3,800 m; −98 °C surface ⇒ ~−94 ± 4 °C 2 m air | **CHANGES** (finding 17) |
| https://www.antarctica.gov.au/about-antarctica/environment/weather/automatic-weather-stations/dome-a-details/ | AAD, updated 20 Jul 2005: 80°22′ S 77°22′ E; 4,093 m; installed Jan 2005; sensors at 1, 2, 4 m; 1 m can be 10 °C colder than 2 m; ice over 3,000 m over subglacial mountains; no winter wind; coldest so far −82.5 °C (Jul 2005) | **CHANGES** (findings 2, 11, 18, 20, 21) |
| https://www.antarctica.gov.au/magazine/issue-9-spring-2005/science/how-low-can-you-go-new-records-for-antarctic-weather/ | No Dome A minimum | NOT USED |
| https://www.archives.gov/preservation/storage/cold-storage-photos.html | NARA, reviewed 14 Feb 2025: keep items bagged until warm; wipe condensation; cold film is brittle; too-low humidity makes it extremely brittle | **CHANGES** (finding 10) |
| https://filmcare.org/lowtempstorage | 403 | NOT USED (refused) |
| https://www.nps.gov/museum/publications/conserveogram/14-10.pdf | Redirected to a landing page | NOT USED |
| https://en.wikipedia.org/wiki/Electrostatic_discharge | "Humid conditions prevent electrostatic charge generation"; a moisture film dissipates charge | **CHANGES** (finding 8, the second source for the mechanism) |
| https://agris.fao.org/search/en/records/65df4bd34c5aef494fe18664 | Vertucci and Roos 1990, *Plant Physiol.* 94: equilibrate seed at 19-27% RH | **CHANGES** (finding 9) |
| https://agris.fao.org/search/en/records/65de3b4263b8185d9ca7c1b7 | Vertucci, Roos and Crane 1994, *Ann. Bot.* 74: the optimum moisture content rises as temperature falls; relevant to ultra-dry storage | **CHANGES** (finding 9) |

*Arithmetic run by me (python, on numbers I copied from the fetched pages; no file was read): the Murphy and Koop ice and water pressures; pressure altitudes from the NOAA formula; depth equals mass ÷ density; the READER January and June means.*

## Findings

Standing: **VERIFIED** means two independent sources; **ONE SOURCE**; **UNVERIFIED** means not confirmed. "My arithmetic" means numbers taken from the cited page and computed by me.

| # | Q | Finding | Source(s) | Standing | Rows it bears on, and how | Change or ornament |
|--:|--:|---|---|---|---|---|
| 1 | 10 | **The READER means are 2005-2025 means.** The table runs 2005-2026, with 21 complete years (2005-2025) and 2026 through November. The mean of the 21 Januaries is −34.93 °C and of the 21 Junes −63.37 °C (my arithmetic). Both match READER L15 (−34.9, −63.4). The station was installed in January 2005 | READER temperature page (produced 01-Dec-2026); AAD Dome A details (20 Jul 2005); Xiao et al. 2008 (AWS data for 2005 and 2006) | **VERIFIED** | Spine RF-4 and Q-16 SUPPORTED at source: "1991-2025" (READER L6, spec L145, DS L27-28) is wrong; 2005-2025 is right. The monthly means are unaffected | CHANGES (RF-4 moves from an internal inference to a source check) |
| 2 | 10 | **The record holds a colder second decade, plausibly in part instrumental.** June mean −60.0 °C (2005-15) against −67.1 °C (2016-25); January −33.4 against −36.7 (my arithmetic, READER rows). At this site the sensors' height above the snow falls as snow accumulates, and in the strong inversion 1 m can be 10 °C colder than 2 m. The network paper ignores sensor height in its first analysis and gives Dome A an annual mean of −50.4 °C (2005-2020), against READER's −53.9 | READER rows; AAD details (inversion); Ding et al. 2022, ESSD 14:5019 (sensor height; −50.4 °C) | Shift: ONE SOURCE. Mechanism: **VERIFIED**. Its application to this record: **UNVERIFIED** | ADDS to RF-4: the period label is not the only data caution. NARROWS spine §1.1's "Mean about −54 °C" to a mean that may carry a sensor-height cold bias. The spec's figure still governs in-run | CHANGES (a caution for Step 3B; nothing replaced) |
| 3 | 1 | **Surface air pressure is about 575-585 hPa.** Well-sampled months fall around 563-592 hPa (2005-08 table). The December and January average for 2018-25 is 581.7 hPa (my arithmetic). The network paper gives 585 hPa for the dome area. Some winter months with low bracketed counts (31-47) read 600-623 hPa, which would put the pressure altitude below the site's own height. Those months are suspect | READER pressure page; Ding et al. 2022 | **VERIFIED** (~575-585); the winter values ONE SOURCE, suspect | Row 229 (air pressure) ANSWERED; row 34 ADDS a figure | CHANGES |
| 4 | 1 | **The pressure altitude is about 4,400-4,700 m against a physical 4,093 m.** By the NOAA formula, 585 hPa ≈ 4,400 m; 575 ≈ 4,530 m; 563.6 ≈ 4,680 m (my arithmetic). The cause is the cold, dense air column: pressure falls faster with height in cold air. A real-world comparable on the plateau shows the same gap (2,835 m physical, 3,496 m by pressure on one day) | READER pressure; Wikipedia/NOAA formula; RMetS (20 Jun 2017); brr.fyi (5 Aug 2023; its rotation-bulge reason is a simplification, not used) | Figure: ONE SOURCE (formula) on VERIFIED pressure; mechanism ONE SOURCE | Row 229 ANSWERED; rows 32 and 124 and CF-7's human object (row 191) SUPPORTED as plausibility for `DR-147` item 2(c) (the early deaths, mostly of altitude sickness). Spec L91's effective-altitude figure is not used in-run (amendment row 192), so this is a **finding to check** after the run. Residents: no respiratory system (sheet L11), so altitude costs them nothing (sheet L23) | CHANGES (a figure to check) |
| 5 | 2 | **Thin air derates equipment brought from lower ground.** Lower air density cools less well, and its lower dielectric strength needs wider spacing against arcing. Some equipment is derated per 100 m and capped at a maximum altitude (one maker: derate above 1,000 m, cap 2,000 m) | Schneider FAQ FA341875 (14 Mar 2018; modified 19 Jun 2026). Flex note (0.78 at 4,000 m) and the hard-drive limit (~3,000 m): search results only | ONE SOURCE (the other two UNVERIFIED) | Amendment row 34 ("equipment made for lower ground can fail here") SUPPORTED, and ADDS two mechanisms besides cold: cooling and arcing | CHANGES |
| 6 | 3 | **The air is the driest the dome network records.** The column water vapor is "extremely low": a modeled median of 0.16 mm in winter and 0.19 mm for the year, best quartile ~0.1 mm | Ding et al. 2022 ("driest records at Dome A"); Shang 2020 abstract (qualitative). The numbers come from search results only | Qualitative: **VERIFIED**; numbers UNVERIFIED | Spine row 6 (L153) SUPPORTED | ORNAMENT |
| 7 | 3, 4 | **The warm interior is the dry place, not the outdoors.** Outdoor air saturated over ice and warmed to 20 °C reaches about 0.03% RH (from −64.2 °C), 0.10% (from −53.9 °C) and 0.97% (from −34.9 °C) (my arithmetic, Murphy and Koop). These are upper bounds; air below ice saturation is drier still. Outdoors, relative to ice, the air is not necessarily dry, since hoar and diamond dust form there (findings 14, 15) | Vömel formula page (Murphy and Koop 2005); READER L15 | ONE SOURCE (formula) + arithmetic | Rows 19, 48, 125 and 168 (4): NARROWS the object of both "dry air" effects (static, seed drying) to warmed indoor air | CHANGES |
| 8 | 3 | **Dry air builds static, and the ice cannot earth it.** Antarctic dry air brings "large amounts of static electricity", which "can instantly destroy unprotected electronic equipment". Humid conditions prevent charge generation, and a surface moisture film dissipates charge. Glacier ice is "highly resistive". Plateau-station accounts of strong charging and interference (Mizuho; IceCube) could not be read | AAD equipment page (31 Mar 2023); Wikipedia ESD; EarthScope (11 Oct 2022) | Mechanism: **VERIFIED**; the station accounts UNVERIFIED | Row 48 (provisional) SUPPORTED. ADDS: earthing on ice is the second half of the problem | CHANGES |
| 9 | 4 | **Drier keeps longer only down to an optimum, and in the cold that optimum moves wetter.** The optimum is equilibration at 19-27% RH. The optimum moisture content rises as storage temperature falls (pea: 0.015 g g⁻¹ at 65 °C, 0.101 at 15 °C), with stated implications for ultra-dry storage. Standard genebank drying (~3-7%, ~−18 °C) is from search results only | Vertucci and Roos 1990; Vertucci, Roos and Crane 1994 (the same group: counted once) | ONE SOURCE | Row 19 ("seed life lengthens with dryness; its reach below −20 °C for Step 3") NARROWS. Unsealed seed in warmed air (finding 7) would be dried past the optimum. Row 125's archive half: provisional, kept | CHANGES |
| 10 | 7 | **Cold slows decay; it does not stop it. The risk sits at the crossing into warmth and in handling.** Cold storage slows deterioration. Cold film is brittle under flexing, and too-low humidity makes it extremely brittle. Sealed items must warm before opening, or condensation forms. Dry glasses keep changing with time, and short-range molecular motion persists at low temperature. That freezer-stored wild seed can age fast (~26% of accessions) and that oily seed can die at −20 °C (lipid crystals) come from search results only | NARA (14 Feb 2025); Ballesteros and Walters 2019; AAD equipment page (cables shatter, seals fail) | General statement: **VERIFIED** (independent sources, different materials); the seed figures UNVERIFIED | Row 38 SUPPORTED; row 69 ("the keepers' own warmth is the store's one hazard") SUPPORTED and sharpened: the crossing is retrieval. The axis's "for nothing" (row 64; row 165 (c)) NARROWS: the keeping is free, but every handling carries a cost and a risk | CHANGES |
| 11 | 5 | **The ice moves, slowly.** The ice is over 3,000 m thick (~3,050 m at one sounding) over subglacial mountains. Surface velocities around the summit run 0.8-28.7 cm a⁻¹, mean 10.4 cm a⁻¹ (47 poles, 2008-2016). No summit value is given. The surface rises 6.6 ± 0.7 cm a⁻¹ | AAD details; Xiao et al. 2008; Ke et al. 2019 (Ann. Glaciol. 60(78)) | Thickness **VERIFIED**; velocity ONE SOURCE (Xiao 2008 expected "similarly low" values) | Row 229 ANSWERED: centimeters a year, up to about a meter a decade at the fastest pole. A fixed instrument and its survey marks drift with the ice | CHANGES |
| 12 | 6 | **The snow carries a large instrument, on a prepared foundation, with settlement as upkeep.** One design puts a 15 m tower for a 2 m-class telescope on the weak snow: measured strength 1.962 MPa (RMS), snow stress 0.047 MPa. A real-world comparable on firn settles ~990 mm in 50 years under 48 kPa (840 mm with no building), designs for 150 mm of differential settlement, and is jacked twice by a full story. Compacting the snow to ~530 kg m⁻³ for tilt (SPIE 2024) is from search results only | Wen et al., SCAR AAA 2025 abstract; Berry and Braun 2000 (ASCE) | ONE SOURCE each; the SPIE figures UNVERIFIED | Row 229 ANSWERED: yes. ADDS to row 49 (named upkeep): re-leveling and relifting a fixed instrument | CHANGES |
| 13 | 9 | **Measured net accumulation at the summit is 21-24 mm w.e. a year, above the design-grade 18.** Stake SMB is 24.14 (compaction-corrected) or 22.19 (uncorrected) kg m⁻² a⁻¹ (2008-2024, 7×7 stakes 5 km apart). A snow pit gives 23 (1954-2005) and 34 (1992-2005) mm a⁻¹. A regional model gives 17.50, and a densification model 12.5-15. A short 100 m array gave 35 (2005-08). The net vapor flux is 5.7% of input (sublimation 2.34, deposition 0.87 mm a⁻¹) | Zhang et al. 2026 (preprint in discussion, 27 May 2026); Xiao et al. 2008; Ding et al. 2011 | 21-24: **VERIFIED** | Spine REQ-6 and §1.1 ("~15-20 mm"; "~20 falls, ~18 lands and stays") NARROWED or partly CONTRADICTED: measurement lands above 18; only the model lands near it. **Coefficient basis:** measured loss between falling and staying is ~6% (net vapor flux), against the spine's ~10% (18 of 20). The spec's own basis line is not on my list (REQ 1) | CHANGES |
| 14 | 9 | **Snow density: ~310 kg m⁻³ near the surface, so about 6-8 cm of snow a year.** The upper 0.2 m holds 310 kg m⁻³ in the Dome A area, where diamond dust is the main precipitation. An older estimate puts the surface under 200 kg m⁻³. Pore close-off is at 810-850 kg m⁻³. At 310 kg m⁻³, 18 mm w.e. is 5.8 cm of snow and 24.14 mm is 7.8 cm (my arithmetic). The GPS surface rise is 6.6 cm a⁻¹ and the SMB-derived rise 7.6 cm a⁻¹ | Ding et al. 2011; Xiao et al. 2008; Ke et al. 2019 | **VERIFIED** (the density and the measured rise agree independently); the <0.2 g cm⁻³ estimate disagrees | Spine REQ-6 met in part; row 1's "180 mm w.e. a decade" is about 0.6 m of snow a decade on the design grade, ~0.7-0.8 m on measurement. Row 11 (clearing) gains a size: deciding whether clearing is a material cost stays the phases' job | CHANGES |
| 15 | 8 | **The surface is calm but not untouched.** Accumulation varies 54% (SD) across a 100 m array "due to a low and varying wind speed". Sastrugi in the Dome A area are 30-60 cm. At another high dome (real-world), hoar covers the surface almost half the time, takes days to form and goes in hours with wind. Mean wind is 1.5 m/s at 4 m | Ding et al. 2011; Champollion et al. 2013 (The Cryosphere 7:1247); Hu et al. 2014 | Each ONE SOURCE; the sastrugi figure may describe the whole zone, not the summit (RF 2) | Spine row 1 ("nothing on the dome is moved by weather"; "the snow does not drift away") and L114 (air movement "close to irrelevant") NARROWED: no drift, no whiteout, but the surface is reworked at the centimeter-to-decimeter scale. RF-7 NARROWED | CHANGES |
| 16 | 8 | **How long surface work persists (an inference): years for small marks, decades for large works, and nothing leaves.** Where snow lands, a few-centimeter mark (a track, a print) is covered in about one to two years at 6.6 cm a⁻¹. A meter-high work stays visible about 15 years before burial (my arithmetic). Uneven deposition (finding 15) makes both earlier in places. Sublimation takes back only ~2.3 mm w.e. a year. No source on how long tracks persist was found (search 19) | Built on findings 13-15 | **UNVERIFIED** (inference) | RF-7 NARROWED: "kept" means buried in order, not left on view. The ground's ledger (row 1) is a stratigraphy; spine row 56 ("nothing set down leaves the dome") SUPPORTED | CHANGES |
| 17 | 11 | **Satellite cold figure: a finding to check, not a replacement.** About 100 sites show surface minima near −98 °C (winters 2004-2016, mostly July and August). They lie in small basins (<200 km², ~2 m deep) above 3,800 m on the south side of high ridges. A −98 °C surface implies 2 m air of about −94 ± 4 °C. The release names no summit site | Scambos et al. 2018 (GRL 45:6124); AGU release (25 Jun 2018) on the same study | ONE SOURCE (one study) | Contract REQ-15: **the held figure stays held.** This goes to the developer as a check (Q 5). Whether the summit sits in such a basin is not shown | ORNAMENT for this run; held |
| 18 | 11 | **The AWS record low: −82.5 °C (July 2005).** An unconfirmed −82.7 °C (June 2019) appears in search results only | AAD details (updated 20 Jul 2005) | ONE SOURCE | Against the spine's flat figure "Record low −77.0 °C" (from the spec; its line is not on my list): a **finding to check** (Q 4). The 1 m against 2 m sensor gap (finding 20) may account for some of it | CHANGES (a check) |
| 19 | 7 | **Ten meters down, the store sits at about −58 °C all year.** The 10 m firn read −58.3 °C (2005) and −58.2 °C (2006) | Xiao et al. 2008 | ONE SOURCE | Amendment row 3 ("warmest monthly mean −34.9 °C against built stores' −18/−20 °C") ADDS: underground, the holdings never see the summer, and the warmest air month is 23 °C warmer than the store | CHANGES |
| 20 | 7, 6 | **The coldest air lies at the ground.** Average 2 m −54 °C against 14.5 m −46 °C. The inversion holds at every height more than 70% of the time and often lasts over 25 h. 1 m can be 10 °C colder than 2 m. The boundary layer averages 13.9 m, which is why the design tower is 15 m | Hu et al. 2014 (abstract); AAD details; Wen et al. 2025 | **VERIFIED** (the inversion) | Row 229: the ground is the coldest store and the worst seeing. ADDS to row 69 (the temperature line) and to the instruments' placement, above the layer. Spine row 12: no robot temperature is written | CHANGES |
| 21 | — | **Winter wind is barely measured.** Anemometers freeze, and winter wind data were deleted or never collected | Ding et al. 2022; AAD details | **VERIFIED** | RF-8 (not this bundle): passed to whichever bundle holds it | ORNAMENT |

**Count:** 21 findings. **VERIFIED 9** (1, 3, 6, 8, 10, 13, 14, 20, 21; where a row is split, its stronger half). **ONE SOURCE 11** (2, 4, 5, 7, 9, 11, 12, 15, 17, 18, 19). **UNVERIFIED 1** (16). Split rows also carry UNVERIFIED parts, each named in its row. **CHANGES 18 · ORNAMENT 3** (6, 17, 21).

## What it causes

*Research consequences for Step 3B and the phases, not phase findings. No temperature, rate or mechanism is written for a robot's body.*

1. **Accumulation (findings 13, 14, 16).** (1) Everything set on the surface is buried at about 6-8 cm a year, unevenly. (2) Anything that must stay at the surface (an instrument, a doorway, a path, a marker) has to be lifted, raised or cleared on a schedule, and anything left alone goes under in the order it was set down. (3) The ground becomes the city's own layered record: reading its past means digging, and the founding layer and the early period (`DR-147`) lie deepest. *For Phase 6 (keeping) and row 56 (removal); no layout written.*
2. **Interior dryness (findings 7, 8, 9).** (1) Every warm interior holds air at a fraction of a percent RH. (2) Static builds wherever people and things move indoors, and the ice gives no earth to drain it, so equipment needs bonding designed for ground that cannot be earthed. Any unsealed seed or document dries past its optimum. (3) The two "dry air" effects belong to the warm rooms, which are the commons (row 62) and the archive's handling spaces, not to the outdoors. *For Phases 3 and 4 as built form and practice, candidates only.*
3. **Thin air (findings 3, 4, 5).** (1) A body that breathes meets about 4,400-4,700 m, not 4,093 m. (2) The early humans' deaths, mostly of altitude sickness (`DR-147` item 2(c)), rest on a real physical gradient; the ban's history (row 194) does too. (3) For the robots, nothing in the body. For their equipment, imported gear is derated or fails (cooling, arcing), so adapting it becomes local, named work (rows 34, 49). *Phase 3; the spec check is after the run.*
4. **Moving ground (findings 11, 12).** (1) A fixed instrument drifts with the ice and settles into the firn. (2) Re-leveling, re-surveying and periodic lifting recur. (3) The instruments' ground is itself something kept: a standing, named, scheduled trade (row 49), whose lapse shows as a slow tilt, not a sudden failure. *A third form beside collapse and lapse (row 166): drift. Candidate only.*
5. **The deep store (findings 10, 19, 20).** (1) Below about 10 m, holdings sit near −58 °C with no season. (2) The only temperature changes they ever see come from the keepers: retrieval, handling, testing. (3) The archive's critical practice is the crossing, warming sealed and handling a brittle object gently, and its risk is wholly the keepers'. *Supports amendment row 69 and row 38; Phase 3 and Phase 6.*
6. **The record's instrument history (findings 1, 2).** (1) The climate figures are 2005-2025 means. (2) The colder second decade may be partly a buried-sensor effect. (3) Step 3B should not build a "getting colder" reading on it; the spec's ~−54 °C governs in-run.

## Divergences, cautions and convergence

- **Kunlun need not follow:** the real-world pole station's jacking schedule answers drift, which Kunlun lacks (L114); Kunlun's deposit is thinner and more even. The telescope-tower figures answer a specific 2 m-class instrument, and Kunlun's instruments are unwritten (amendment Q-11). Genebank drying and temperature standards answer a built freezer, and Kunlun's archive form (custody or active bank) is unwritten (amendment row 231). The pressure-altitude figures bind humans only.
- **Cut as vivid, not earned:** "coldest place on Earth" superlatives; the bent-over weather tower; hoar-crystal imagery; an anecdote that snack food never goes stale indoors (search 13, not used).
- **Independent convergence:** two unconnected real-world programs (the pole station's foundation, finding 12; the Dome A telescope tower, finding 12) both design to the firn's bearing and settlement, for the same reason (the ground is firn). The connection is **not checked**: they may share one cold-regions engineering practice, so the count is **1** until checked.
- **Operator material, not used (`DR-19`, `DR-24`):** the AAD page says the Dome A AWS was set up in January 2005 "as part of an Australian–Chinese collaboration". This is the real operator's history, a coordinate only. It coincides in shape with the developer's own canon of the early node period (`DR-147` item 2(a)), which `DR-148` item 3 says is "not a reading of the real station's operator". The coincidence carries nothing and is not used. The stake-network program names, the telescope institute and the traverse program in the sources are likewise not used as causes.
- **Real-world names:** the stations and domes in sources are written as real-world places, or withheld where the name is also a location of this universe (searches 20, 21; findings 15, 17).
- **The scope rule (entry 2 L2654):** the 2016-2025 cold (finding 2) and the summit-zone sastrugi (finding 15) are scoped observations, not contrasts. Neither is read as true of other years or other parts of the dome.

## Dead ends

| # | Dead end | Died at |
|--:|---|---|
| 1 | A measured Dome A firn density-depth profile in text (the radar paper's values are images only) | SOURCES |
| 2 | How long vehicle tracks persist on the plateau (search 19) | QUERY and SOURCES |
| 3 | A measured indoor RH at a plateau station (search 13) | SOURCES |
| 4 | A physiological-altitude source for Dome A itself (search 15) | QUERY |
| 5 | Monthly physiological-altitude reports for the real-world pole station (server refused) | SOURCES |
| 6 | The Mizuho static report, the IceCube static passage, the 2020 seed-longevity review, a scanned vapor table, a derating note (all binary PDFs, not opened) | TOOL |
| 7 | The genebank knowledge base (host not found) | TOOL |
| 8 | The 2026 stake preprint's PDF (over the size limit; the landing page was used) | TOOL |
| 9 | The SPIE 2024 snow-mechanics paper (empty page; bot block on the mirror) | SOURCES (refused) |

## Open threads

| # | Thread | What it might yield |
|--:|---|---|
| 1 | The 2026 stake preprint's full text: densities at 0.2 m by stake, the compaction model | A site-measured density at each stake, closing REQ-6 fully |
| 2 | The READER bracketed numbers (read here as completeness) and the 2016 step | Whether the colder decade is instrumental; a cleaner mean |
| 3 | Hu et al. 2014 full text (the 2012 bent tower and the buried sensor, seen in search results only) | Dates of the sensor-height changes behind finding 2 |
| 4 | Whether the summit lies in or near a cold-pooling basin (Scambos 2018 figures) | Whether the satellite figure bears on the summit at all |
| 5 | The 1 m against 2 m height of the −82.5 °C reading | Whether the spec's −77.0 °C and the AWS figure measure the same thing |
| 6 | The inversion's depth through the polar night | Where an instrument or a store should stand |
| 7 | Earthing practice at plateau stations (none found) | A real built form for static control on ice |
| 8 | Seed longevity at −50 to −60 °C specifically (nothing direct found) | Whether a firn store adds life beyond a −18 °C freezer, or risks lipid damage |
| 9 | Atmospheric electricity on the high plateau (the AAD e-field resource, surfaced in search 9 and not opened) | A physical property of the site's air relevant to static and radio (row 226's bundle) |

## Documents wanted

| URL | What it would answer |
|---|---|
| https://doi.org/10.1117/12.3013677 (SPIE 2024, snow mechanics at Dome A) | Snow strength and modulus with depth; the compaction needed for a large fixed instrument (Q 6) |
| nipr.repo.nii.ac.jp record 4213, file KJ00000035916.pdf (Mizuho report) | First-hand account of electrostatic charging and earthing on the ice sheet (Q 3) |
| https://arxiv.org/pdf/1111.2742 (IceCube future developments) | The passage on static charge and interference on insulating ice (Q 3) |
| https://doi.org/10.1017/S0960258520000239 (2020 seed longevity review) | The freezer-ageing share and oily-seed losses at −20 °C (Q 4, 7) |
| https://openknowledge.fao.org/3/a-i3704e.pdf (FAO Genebank Standards 2014) | The drying RH and storage temperature standards (Q 4) |
| https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/egusphere-2026-2150.pdf | Densities by stake; corrected SMB by stake (Q 9) |

## Sites that refused

spiedigitallibrary.org (empty) · openpolar.no (bot block) · pmc.ncbi.nlm.nih.gov (browser check) · openknowledge.fao.org (403) · doaj.org (403) · filmcare.org (403) · amrc.ssec.wisc.edu (connection refused) · cropgenebank.sgrp.cgiar.org (host not found) · core-prod.cambridgecore.org (host not found). No mirror or cached copy was fetched to get around any of them.

## HANDED FORWARD

| Target | Rows |
|---|---|
| **Step 3B** | Findings 1-21, with the chains above; findings 2, 16 and 17 as cautions and checks only |
| **Phase 3** | Findings 5, 8, 12, 19, 20 (built form: earthing, imported-equipment adaptation, instrument foundations and lifting, the deep store, height above the inversion); candidates only, no layout |
| **Phase 4** | Findings 7, 8, 10 (the dry warm rooms; static as an indoor daily matter; the crossing into warmth as the keepers' risk) |
| **Phase 6** | Findings 14, 16 (the ground as a stratigraphy; what is set down goes under in order) |
| **After the run** | Finding 1 (correct READER L6, spec L145, DS L27-28 to 2005-2025); finding 4 (check spec L91's effective altitude); finding 13 (check the design-grade accumulation against 21-24 mm); finding 18 (check the record low) |

## Questions (Q), reserved findings (RF), requests (REQ)

**Questions for the developer; every recommended answer PROVISIONAL.**
- **Q 1 — The READER data period.** *Recommended:* 2005-2025, as spine Q-16 recommends; now confirmed at the source (finding 1).
- **Q 2 — Does the record-period mean carry a sensor-height caution?** *Recommended:* note it in the climate file after the run. No in-run change; the spec's ~−54 °C governs (finding 2).
- **Q 3 — The design-grade accumulation (~18 mm w.e. landing) against the measured 21-24 mm.** *Recommended:* keep 18 as the spec's design grade in-run and record the measured range beside it. Use 310 kg m⁻³ as the working snow density (about 6 cm of snow a year on 18 mm). Revisit after the run (findings 13, 14).
- **Q 4 — The record low: the spec's −77.0 °C against the AWS's −82.5 °C (July 2005).** *Recommended:* check the spec's source and sensor height after the run. No in-run change (finding 18).
- **Q 5 — The satellite cold figure (contract REQ-15).** *Recommended:* keep it held. File finding 17 (~−98 °C surface, ~−94 ± 4 °C air, in basins off the summit) as the check the developer may use.
- **Q 6 — The early humans' altitude.** *Recommended:* after the run, check spec L91's effective-altitude figure against the ~4,400-4,700 m pressure altitude (finding 4). Write no number in-run (`DR-16`).

**Reserved findings (found, not adopted)**
- **RF 1 — Suspect winter pressure values in READER** (finding 3): some months imply a pressure altitude below the site. Not used.
- **RF 2 — The 30-60 cm sastrugi** may describe the whole Dome A zone of the traverse, not the summit (finding 15). Not adopted as a summit fact.
- **RF 3 — The dry interior as the site of static and over-drying** (finding 7). Held as a candidate for Phases 3 and 4.
- **RF 4 — Drift (moving ground) as a failure form beside collapse and lapse** (chain 4). A candidate for amendment row 166's set, not adopted.

**Requests**
- **REQ 1 — Spec L100-114 (accumulation, its coefficient's basis, the record low) on a later list,** so findings 13 and 18 can be set against the spec's own lines. *Sensitivity:* moderate.
- **REQ 2 — The Documents wanted, through the developer.** *Sensitivity:* low to moderate.
- **REQ 3 — To the orchestrator: whether the local copies WebFetch saves to `tool-results` may be read** (I did not read them). *Sensitivity:* procedural.

## Sheet validation (`Robot_Physiology_Quick_Reference.md`, as it stands 2026-12-01)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| 1 | L4 (the cold file is 184 lines) | cold file, `wc -l` | **MATCHES** (184) |
| 2 | L11 (no respiratory system) | the general physiology file (L3 names its path, no line; not on this list) | **NOT CHECKABLE** (no line given; off this list) |
| 3 | L23-24 (altitude costs nothing; cold a great deal) | cold file (L21: "in full") | **MATCHES** cold L12-14 (condensed) |
| 4 | L37-39 (embrittlement; lubricant failure below ~−40 °C; elastomers) | cold file | **MATCHES** cold L79-83 (the sheet omits the worked example in L81) |
| 5 | L44-46 (open items; cold death settled in part) | cold file L129-140; the sheet's own end section | **MATCHES** for the four open items; the cold-death clause is **NOT CHECKABLE** (the sheet's end section is off this list) |

*Note on PROOF blocks: no positional line on my list carries a forbidden name, so no EXEMPT line is needed and the blocks run in list order.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: **Not mechanical / not included here:** any actual research finding — none exists until Kunlun's own Step 2

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2569-2661
LINES: 93
L1: # Step 3 — Research, aimed at what Step 2 named
LMID: the one least like the others. **Look at each pick at least far enough to know what it would have given.** ⛔ **LAW 0-P (`DR-144`, 2026-11-19): the pick list is the WHOLE list, the official picks and every row of the location's candidate list, whatever its tier; tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched (`DR-145`): every ULM run researches every pick fully. Full statement in its own section at the end of this file.**
LLAST: 
QUOTE: > ⚠ **A description scoped to one season, one population, one district or one era is a SCOPE, not a contrast.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: Verify the physical readings this spine leans on: the calm air as little usable wind (RF-8); the surface keeps traces (RF-7); the design-grade accumulation, its coefficient's basis and a snow density (REQ-6); the READER data period (RF-4); the skiway and its season (RF-5; frame RF-25); the satellite cold figure stays held (contract REQ-15).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: Site physics: air pressure and physiological altitude; static and seed drying in dry air; whether the ice under the instruments moves or carries a large fixed instrument; whether anything degrades in store at this cold; persistence of surface work

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: ⛔ **Research about a real station covers the site, not the operator.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **Dates, numbers, names and the detailed history still wait for after the ULM (`DR-16`)**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: **No respiratory system; operate in vacuum, including outer hulls, without protective equipment.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Data period:** every full year 1991–2025 (automatic weather station; shorter record, a record-period mean)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/../Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: Below ~−40 °C standard greases *"exhibit properties similar to a solid, with catastrophic results"*
