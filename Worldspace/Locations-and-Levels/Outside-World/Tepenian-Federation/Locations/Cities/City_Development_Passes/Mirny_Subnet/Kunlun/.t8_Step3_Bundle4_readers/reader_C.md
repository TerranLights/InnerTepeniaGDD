# Kunlun ULM Step 3, Stage 3A, bundle 4 (site physics): T8 Round 1, reader C

*Items numbered from 201. No STOP note: WebSearch never refused. Disregarded the graph hook under `DR-145` item 2, with `DR-6`.*

## 0 · Reading log
- Output file created 2026-12-01. Brief read in full first.
- List file read with Read: 9 entries (line 10 of the display is blank, a phantom). Brief and list agree on the 9 entries. Entry 9's path runs through `Locations-and-Levels/../Robot_Biology_and_Culture/`, which resolves to `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md`.
- Entry 1 `Datasheets/Step_3.md` read whole, first. `wc -l` 13; the Read display showed a phantom 14th blank line; `sed -n '13p'` confirms the last line. First "# Kunlun — Datasheet · Step 3"; middle (line 7) "|---|---|---|"; last "names a real deficit to aim at". The datasheet is a dated status check: it says no research log exists and Step 2 has not run (both since overtaken).
- Entry 7 `Robot_Physiology_Quick_Reference.md` L1–50, one Read, read before the primary sources. First "# Tier U Reference — Robot Physiology"; middle (line 25) blank; last (line 50) "- **Siligel (food):** maintains/repairs". Lines used: L3–4, L18–19, L23–24, L37–39.
- Entry 2 `00_RUNBOOK.md` L2569–2661, one Read. 93 lines. First "# Step 3 — Research, aimed at what Step 2 named"; middle (2615) "the one least like the others." (corrected by `sed`: 2614 holds the start of item 3.3, so 2615 is its second physical line); last (2661) blank.
- Entry 3 `02_Spine.md`, whole, in four Read chunks. `wc -l` 762; `sed -n '762p'` gives the SP-24 row (the display added one phantom blank line). First "# Kunlun — ULM Step 2: the spine"; middle (381) "     conditions their work needs.** On the cost-dominant question"; last (762) "| SP-24 | **The EXEMPT mark". Rows bearing on this bundle: §1.1 flat figures (L119–124), row 1 (L128), row 6 (L133), row 11 (L138), row 68 (L485), RF-3, RF-4, RF-7, REQ-6, Q-3, Q-16, SP-1, SP-8.
- Entry 4 `02.2_Step2_Amendment.md`, whole, in three Read chunks. `wc -l` 641; `sed -n '641p'` gives the "Slips corrected" row (the display's 642 is a phantom). First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (321) "| 166 | **Row 55's third term**"; last (641) "| *Slips corrected* |". My bundle is row 229 (L465). Rows read with it: 3, 19, 34, 38, 41, 48, 53, 56, 67, 69, 71, 102, 125, 145, 165, 168 (4), 218, 221, REQ-11.
- Entry 5 `Research_Logs/README.md`, whole. `wc -l` 135 (display phantom at 136). First "# Research Logs — one per location"; middle (68) blank; last (135) "> prevent.*". Used: the complete-log table (L42–50) and the site-not-operator rule (L117–120).
- Entry 6 `DEVELOPER_RULINGS_LOG.md` L2095–2121, one Read. 27 lines. First "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (2108) "| | |"; last (2121) "| **Files** | ... `DEC-1203` marked answered". Carries demonyms of the early stocks (not reproduced). Used: item 2 (the early humans died mostly of altitude sickness; the node's position for radio); L2101's after-run list, which names "the climate data period" among the approved corrections (bears on RF-4).
- Entry 8 READER `Kunlun.md`, whole. `wc -l` 17. First "# Climate Reference: Kunlun"; middle (9) "**Rebuilt:** 2026-10-21"; last (17) "_Source: BAS READER". L6 "every full year 1991–2025", L7 "2005–2026", L9 "21–21", L15 the monthly means, L17 the source URL (fetched below).
- Entry 9 `Robot_Cold_Physiology.md`, whole. `wc -l` 184 (display phantom at 185). First "# ROBOT COLD PHYSIOLOGY"; middle (92) "> ***Stopping is the dangerous act.***"; last (184) "*Full research record including verbatim search strings". Names other locations and a regional demonym: read as national canon only, not reproduced. It is also the sheet's cited source.
- Sheet-validation openings: the sheet's L3–4 and L21 cite `Robot_Cold_Physiology.md` "in full"; opened as entry 9 (whole), no further file opened. The sheet's other cited sources (the general physiology file, the two chapters) are off my list and were not opened.
- All 9 entries read before any web search. Every PROOF field was compared read-only against `sed` output before handing back.
- **Files not opened:** WebFetch saved five unreadable PDFs into the session's `tool-results` folder (logged under TOOL). They are not on my list, so I did not open them.

## Canon opened

| Entry | File | Span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1–50 (50) | ✅ OPENED |
| 8 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 9 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |

**Generators used:** **G2** only (contract L245, as spine L85 and L113–117 cite it: the physical record), the generator this bundle's rows test. G3, G4, G5, G7 and G8 are read only as the spine and amendment state them. G1 stays deferred (`DR-8`). The research is real-world site physics and real-world practice; no source on the real station's operator, program, history or staffing is used (`DR-19`, `DR-24`; README L117–120).

## Questions researched

| # | Question (my words) | From |
|--:|---|---|
| Q201 | Air pressure at the site and its physiological (pressure) altitude; what low pressure does to equipment made for lower ground | amendment row 229, row 34, REQ-11 |
| Q202 | Static in the site's air: does dry air build static here? | row 229, rows 48, 125 |
| Q203 | Seed drying in dry air: is the air an archive strength? | row 229, rows 19, 125 |
| Q204 | Does the ice under the instruments move, and can it carry a large fixed instrument? | row 229 |
| Q205 | Does anything degrade in store at this cold? | row 229; rows 3, 38 |
| Q206 | Persistence of surface work: does the surface keep traces? | row 229; spine row 68, RF-7; amendment rows 41, 56 |
| Q207 | The design-grade accumulation, its coefficient's basis, and a snow density | spine row 68, REQ-6; rows 1, 11; SP-1, SP-8; amendment row 218 |
| Q208 | The READER data period | spine row 68, RF-4, Q-16 |
| Q209 | The satellite cold figure (researched, never written as a replacement for the held figure) | spine row 68; contract REQ-15 (orchestrator note) |

## Search log

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| 1 | Dome A automatic weather station surface pressure hPa annual mean | Q201 | Pointers only (AAD data record, a reanalysis paper); no figure | QUERY |
| 2 | Dome A Antarctica 4093 m air pressure "hPa" meteorological observations Kunlun station | Q201 | Near-duplicate of 1 ("Kunlun station" = the real station, real-world). Summary gave 570–592 hPa and 574 hPa; source opened at fetch 39 | — |
| 3 | Dome A AWS lowest temperature recorded −82.5 2005 near-surface temperature Xiao | Q209 | −82.5 °C July 2005; an unconfirmed −82.7 °C 2019; satellite records nearby. Used (fetches 3, 53) | — |
| 4 | Dome A relative humidity with respect to ice supersaturation near-surface KLAWS | Q202, Q203 | A second plateau dome's supersaturation study; no measurement at the site itself | SOURCES (for the site) |
| 5 | "Dome A" Antarctica telescope frost "relative humidity" icing instruments saturated water vapor | Q203 | Frost and near-100% humidity at the site; a refused site-testing paper | — |
| 6 | Dome A precipitable water vapor median winter mm terahertz site | Q203 | Absolute dryness figures. Used (fetch 12) | — |
| 7 | Dome A snow accumulation rate stake network mm water equivalent per year surface snow density | Q207 | 2026 stake study, traverse density study. Used (fetches 13, 16) | — |
| 8 | Dome Argus ice surface velocity GPS stake network cm per year re-establishment velocity field | Q204 | Two GPS velocity papers. Used (fetches 18, 20) | — |
| 9 | telescope foundation on snow firn Antarctic plateau settlement tilt pier differential settlement Dome A KDUST | Q204 | Nothing on foundations; only a planned telescope's program status (program history: NOT USED, `DR-19`) | SOURCES |
| 10 | South Pole elevated station jackable columns differential settlement snow foundation drift design | Q204 | Station foundation design on firn (real-world). Used (fetch 22) | — |
| 11 | old traverse vehicle tracks still visible years later East Antarctic plateau satellite imagery snow surface | Q206 | Nothing on track persistence on plateau snow | SOURCES |
| 12 | Pole of Inaccessibility station abandoned 1964 bust still visible above snow buried building 2007 visit | Q206 | A real-world abandoned site almost wholly buried. NOT USED: vivid detail; its wind regime is not established, and burial there is drift-shaped | — |
| 13 | stratigraphic noise post-depositional redistribution surface snow low accumulation East Antarctic plateau annual layers not preserved | Q206 | Wind erosion of seasonal layers at low accumulation. Used as divergence (fetch 23) | — |
| 14 | Dome A Kunlun blowing snow drifting snow events wind speed threshold snow surface redistribution | Q206 | No measured drift threshold for the site; its wind figures differ between sources (wind is another bundle's, RF-8) | SOURCES |
| 15 | footprints and vehicle tracks remain visible on snow surface for months low wind Antarctic dome station clean air sector | Q206 | Near-duplicate of 11. Bare-ground studies only; a "raised footprint" mechanism in a popular piece (not opened) | SOURCES |
| 16 | seed genebank standard storage −18 °C moisture content equilibrium relative humidity drying 15% RH FAO genebank standards | Q203 | Standards pointers. Used (fetch 25); one site was unreachable (fetch 24) | — |
| 17 | Kew Millennium Seed Bank seeds dried 15% relative humidity 15 °C then stored −20 °C sealed equilibrium relative humidity eRH | Q203 | Drying and storage standards. Used (fetch 26) | — |
| 18 | seed aging continues at −18 °C genebank viability decline decades Walters liquid nitrogen storage slows aging further | Q205 | Aging in freezers and in cryogenic storage. Used (fetches 27, 28) | — |
| 19 | Walters Wheeler Stanwood 2004 "Longevity of cryogenically stored seeds" Cryobiology abstract half-life lettuce | Q205 | The cryogenic paper's abstract. Used (fetch 29) | — |
| 20 | Ice Memory sanctuary Antarctica snow cave −50 °C natural cold storage ice cores without refrigeration | Q205 | A natural snow-cave archive at another plateau dome (real-world). Used (fetch 30) | — |
| 21 | Dome A 10 m firn temperature −58 °C borehole snow temperature depth annual cycle amplitude | Q205 | A second 10 m figure (−58.2 °C) cited only in a PDF I could not read; no amplitude profile at the site | TOOL (fetch 31) |
| 22 | "Dome A" "574 hPa" OR "575 hPa" OR "580 hPa" pressure annual mean | Q201 | Near-duplicate of 1. Found 574 hPa (2005–06) and a single-year 586 hPa (2011, not opened) | — |
| 23 | South Pole physiological altitude pressure altitude higher than actual elevation cold air low pressure polar | Q201 | The polar pressure-altitude effect (real-world). Used (fetches 33, 36) | — |
| 24 | standard atmosphere table altitude 4500 m pressure 577 hPa 5000 m 540 hPa | Q201 | Standards pointers only; table opened at fetch 38 | QUERY |
| 25 | electronics derating high altitude reduced air density convective cooling dielectric breakdown above 2000 m IEC 60664 altitude correction factor | Q201 | Insulation clearance factors; both pages refused (fetches 40, 41) | SOURCES (refused) |
| 26 | altitude effect on forced air cooling electronics air density lower heat removal derate fan 3000 m power supply datasheet | Q201 | Derating pages; most refused; one used (fetch 47) | — |
| 27 | static electricity electrostatic discharge problem Antarctic station dry cold air electronics damage South Pole winter | Q202 | Equipment advice on static. Used (fetch 49) | — |
| 28 | blowing snow electrification electric field Antarctic plateau wind speed threshold static charge snow particles | Q202 | Static from blowing snow above a wind threshold. Used (fetch 50) | — |
| 29 | Scambos 2018 Geophysical Research Letters ultralow surface temperatures East Antarctica −98 °C satellite Dome A Dome Fuji ridge hollows | Q209 | The satellite study ("Dome Fuji" here is the real-world site). Used (fetches 51, 52) | — |
| 30 | Dome A AWS temperature sensor height change snow accumulation burial bias inversion record homogeneity | Q208 | A sensor-height bias study. Used (fetch 54) | — |
| 31 | AST3 Dome A telescope pointing drift polar axis alignment changes ice movement tilt over months | Q204 | A South Pole instrument's drift from settling (real-world). Used (fetch 58) | — |

**Pages fetched** (in order; C = CHANGES, O = ORNAMENT, N = NOT USED):

| # | URL | What it gave | Use |
|--:|---|---|---|
| 1 | https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html | Table 2005–2026; Jan–Nov 22 years, Dec 21 ("Table produced on 01-Dec-2026") | C |
| 2 | same | Rows 2005, 2006, 2025, 2026 with completeness; Jan 2005 at 41; Dec 2026 the only blank | C |
| 3 | https://www.antarctica.gov.au/about-antarctica/weather-and-climate/weather/automatic-weather-stations/dome-a-details/ | 80°22′S 77°22′E; 4,093 m; installed January 2005; measures RH; coldest to date −82.5 °C July 2005 (page "last updated 20 July 2005"); its collaboration line is a coordinate only, not used | C |
| 4 | https://iopscience.iop.org/article/10.1088/1674-4527/20/10/168 (to 100000) | Shang 2020 (*RAA* 20:168): winter −50 to −80 °C; ice ~3,000 m thick; a wind turbine "did not work at all" (wind is another bundle's) | O |
| 5 | same, offset 100000 | "the relative humidity is usually close to 100%"; frosting the worst problem; ice between gear teeth; grease not cold grade; pointing moved up to 45″ a day, range up to 5′ | C |
| 6 | https://www.phys.unsw.edu.au/~mcba/pubs/hu14.pdf | Unreadable PDF | N (TOOL) |
| 7 | https://arxiv.org/abs/1810.05499 | Strong inversion up to 14 m; mean 4 m winds 4.2 and 3.8 m/s (2015, 2016) | O |
| 8 | https://arxiv.org/pdf/1408.0279 | Unreadable PDF | N (TOOL) |
| 9 | https://arxiv.org/abs/1408.0279 | Hu et al. 2014 (*PASP*): mean −54 °C at 2 m, −46 °C at 14.5 m; inversion at all heights >70% of the time | O |
| 10 | https://core.ac.uk/download/216295514.pdf | HTTP 403 | N (refused) |
| 11 | https://acp.copernicus.org/articles/17/691/2017/ | Genthon et al. 2017: near-surface supersaturation over ice "very frequent" at a second plateau dome (real-world); usual sensors "fail to report" it | C |
| 12 | https://www.astronomy.scar.org/publications/2010/exceptional-terahertz-transparency-and-stability-above-dome-a-antarctica/ | Yang et al. 2010 (*PASP* 122:490): best-quartile winter PWV 0.1 mm; daily lows 0.025 mm | O |
| 13 | https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/ | Zhang et al. (posted 2026-05-27; discussion closed): corrected SMB 24.14, uncorrected 22.19, model 17.50 kg m⁻² yr⁻¹; sublimation 2.34, hoar 0.87 mm w.e. yr⁻¹; net vapor flux 5.7% of input; stakes 2008–2024 | C |
| 14 | resolve.cambridge.org (Xiao 2008) | Redirect | — |
| 15 | https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1 | Xiao et al. 2008 (*Ann. Glaciol.* 48): surface snow <0.2 g cm⁻³; net 11 cm snow (2005), 5 cm (2006); 1–2 cm w.e. a⁻¹; 10 m firn −58.3 °C (2005), −58.2 °C (2006), monthly deviations <0.2 °C; slope <0.009%; winds mostly <3 m/s | C |
| 16 | https://www.cambridge.org/core/product/1037CF9F2E187242D744EF9AEB2E8994 | Ding et al. 2011 (*J. Glaciol.* 57:204): upper 0.2 m density 310 kg m⁻³ in the Dome A area, "where the main form of precipitation is diamond dust"; zone SMB 35 kg m⁻² a⁻¹ (2005–08); free of katabatic influence | C |
| 17 | same | The sastrugi sentence (30–60 cm "in the Dome A area"): context unclear | N (ambiguous; RF-202) |
| 18 | https://doi.org/10.1017/aog.2019.3 (page fetched at cambridge.org) | Ke et al. 2019: velocity 0.8–28.7 cm a⁻¹, mean 10.4; 30 × 30 km, 2008–2016; surface rising 6.6 ± 0.7 cm a⁻¹ | C |
| 19 | resolve.cambridge.org (Yang 2014) | Redirect | — |
| 20 | https://www.cambridge.org/core/product/9AF07D51594F4719D59C1A109B0DD759 | Yang et al. 2014 (*J. Glaciol.* 60:222): 3.1–29.4 cm a⁻¹, mean 11.1; 12 sites, 2008 and 2013; ice 3,139 m at the core site (citing another paper) | C |
| 21 | https://openpolar.no/Record/ftdtic:ADA443397/Description | Bot-protection page | N (refused) |
| 22 | https://www.southpolestation.com/foundationdesign.html | Berry & Braun, *Civil Engineering* (ASCE), Dec 2000: long-term bearing 34 kPa; settlement ~840 mm in 50 years without the building, ~990 mm with it; design differential 150 mm; 50 mm between adjacent supports triggers leveling; snow pad compacted to 0.55–0.60 g cm⁻³ | C |
| 23 | https://tc.copernicus.org/articles/17/4207/2023/ | Hirsch et al. 2023: noise from "irregular deposition, wind-driven erosion and redistribution"; at 40–90 mm w.e. a⁻¹ seasonal layers "can be completely eroded" | O (divergence) |
| 24 | https://cropgenebank.sgrp.cgiar.org/index.php/45-procedures/cold-storage | DNS failure | N (TOOL) |
| 25 | https://www.ars.usda.gov/midwest-area/ames/plant-introduction-research/home/station-information/storage-conditions/ | Base seed at −18 °C with "relative humidity not controlled"; seeds dried first; packaging "highly impermeable to air and moisture" | C |
| 26 | https://brahmsonline.kew.org/msbp/Training/Standards | Dry to equilibrium at 15% RH ± 3%, 15 °C ± 3 °C; hermetic containers; store at −20 °C ± 3 °C | C |
| 27 | https://saveplants.org/?p=896 | Walters, talk recorded 2018-05-03: lipid crystallization linked to faster freezer aging; below −18 °C aging has "a low temperature dependency"; cryogenic ~3–5× freezer | C |
| 28 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6016650 | van Treuren et al. 2018: wheat and barley stable at −20 °C over decades, severe loss at 4 °C | O |
| 29 | https://iifiir.org/en/fridoc/longevity-of-cryogenically-stored-seeds-123598 | Walters et al. 2004: "cryogenic temperatures were not sufficient to stop deterioration"; half-lives ~500 (vapor) and ~3,400 years (liquid) for fresh lettuce seed | C |
| 30 | https://www.cnrs.fr/en/press/ice-memory-foundation-opens-first-ever-sanctuary-mountain-ice-cores-antarctica-storing-these | 2026-01-14: a snow cave on another plateau dome (real-world) holds ice cores "close to -52°C" year-round; 35 m long, 5 m high and wide, ~5 m below the surface; no building materials, foundations or mechanical refrigeration | O (convergence leg) |
| 31 | https://cambridge.org/core/services/aop-cambridge-core/content/view/S0260305520000877 | Unreadable PDF | N (TOOL) |
| 32 | https://www.antarctica.gov.au/news/2008/requirements-for-the-coldest-place-on-earth/ | 2008-05-14: pressure "averages only 574 hPa"; 1 m air can be 10 °C colder than 2 m; 2005–06 mean −51.7 °C at 2 m; 10 m snow −58.3 °C | C (same root as fetch 15) |
| 33 | https://www.usap.gov/travelanddeployment/1819/ | South Pole (real-world): "9,300 feet feels like 11,000"; pressure altitude 9,000–12,500 ft; hypoxia "develops at lower altitudes" | C |
| 34 | https://icecube.wisc.edu/pole/weather/ | South Pole average pressure 681.3 mb | O |
| 35 | https://antarcticsun.usap.gov/features/4178 | DNS failure | N (TOOL) |
| 36 | https://brr.fyi/posts/pressure-altitude | 2023-08-05: 657.8 mb, pressure altitude 11,471 ft against 9,301 ft physical; explains it by polar compression, not cold | O (mechanism differs; both given) |
| 37 | https://www.eoas.ubc.ca/courses/atsc113/flying/met_concepts/02-met_concepts/02a-std_atmos-P/index.html | Table is an image | N (TOOL) |
| 38 | https://engineersedge.com/calculators/standard_atmospheric_data_15729.htm | Standard atmosphere: 4,572.0 m, 57,198.9 N/m² (572.0 hPa) | C |
| 39 | Xiao 2008 again (product URL above) | "Monthly average air pressure at Dome A ranges between 570 and 592 hPa, with an annual mean value of 574 hPa"; "summer-high/winter-low" for the traverse sites | C |
| 40 | https://www.megger.com/en/safety/altitude | HTTP 403 | N (refused) |
| 41 | https://e2e.ti.com/support/isolation/f/1013/t/950494 | HTTP 403 | N (refused) |
| 42 | https://flexpowermodules.com/resources/fpm-designnote025-forced-air-cooling-at-high-altitude | Redirect | — |
| 43 | https://www.emea.lambda.tdk.com/dk/KB/How-does-altitude-affects-Power-Supplies.pdf | HTTP 403 | N (refused) |
| 44 | https://flex.com/resources/fpm-designnote025-forced-air-cooling-at-high-altitude | Unreadable PDF | N (TOOL) |
| 45 | https://danfoss.com/en/about-danfoss/articles/dds/it-s-a-harsh-world-part-5-drives-vs-high-altitudes | HTTP 403 | N (refused) |
| 46 | driveconstructor.github.io | Redirect | — |
| 47 | https://driveconstructor.com/docs/textbook/components/altitude-derating | At 4,000 m: power derating 76% (machine, transformer), 81% (converter); voltage derating 72%, 76%; with liquid cooling, colder coolant can make up for altitude | C |
| 48 | https://www.us.lambda.tdk.com/resources/blogs/20121009.html | HTTP 403 | N (refused) |
| 49 | https://www.antarctica.gov.au/science/technology/scientific-equipment/ | Updated 2023-03-31: dry air gives static, "particularly when the wind is strong"; PVC below −10 °C a risk; fluorocarbon and silicone insulations usable below −60 °C; lubricants solidify; seals fail; optics lost to "condensation, icing or hoar frost" | C |
| 50 | https://agris.fao.org/search/en/records/65de48cf0f3e94b9e5ccf5e1 | Gordon & Taylor 2009 (*Bound.-Layer Meteorol.* 130): field "correlates well with the difference between 10-m wind speed and a threshold wind speed" | C |
| 51 | https://news.agu.org/press-release/coldest-place-on-earth-is-colder-than-scientists-thought/ | 2018-06-25: −98 °C at the snow surface in hollows 2–3 m deep; plateau above 3,500 m; clear, calm, very dry air for several days | C (finding to check) |
| 52 | https://research-portal.uu.nl/en/publications/ultralow-surface-temperatures-in-east-antarctica-from-satellite-t/ | Scambos et al. 2018 abstract: ~100 sites near −98 °C, 2004–2016; basins <200 km², ~2 m deep, above 3,800 m; −98 °C surface ≈ −94 ± 4 °C at 2 m | C (finding to check) |
| 53 | https://en.wikipedia.org/wiki/Dome_A | −82.5 °C July 2005 (no footnote); unconfirmed −82.7 °C June 2019; 1–3 cm of snow a year | O (shares root with fetch 3) |
| 54 | https://library.arcticportal.org/2408/ | Ma, Bian & Xiao 2011: sensor heights "change with snow accumulation"; annual 1 m bias at the site 0.34 °C, tied to inversion strength | O |
| 55 | https://meetingorganizer.copernicus.org/EGU2019/EGU2019-11749.pdf | Unreadable PDF | N (TOOL) |
| 56 | https://arxiv.org/abs/1403.4302 | Abstract only; nothing on drift | N |
| 57 | https://ar5iv.labs.arxiv.org/html/1403.4302 (to 100000) | Nothing on drift in the first part | N |
| 58 | same, offset 100000 | BICEP2 II (South Pole, real-world): building "on a packed-snow foundation"; "movement and settling ... caused pointing drifts of ~1' per month"; re-pointed "as often as once every six days" | C |

## Findings

*Standing: **VERIFIED** = two independent sources · **ONE SOURCE** · **UNVERIFIED** = not confirmed. "By hand" = my arithmetic on sourced figures.*

| # | Q | Finding | Source(s) | Standing | Bears on | Effect |
|--:|---|---|---|---|---|---|
| 201 | Q208 | The READER table runs from 2005, not 1991. Read 2026-12-01, it ran 2005–2026: Jan–Nov in 22 years, Dec in 21, Dec 2026 blank. January 2005 was only partly covered (completeness figure 41), because the station went in that month. On 2026-10-21 the full years were 2005–2025, 21 years, which matches READER L7 and L9 and not L6's "1991–2025". | fetches 1, 2, 3 | VERIFIED | spine RF-4, Q-16 SUPPORTS; READER L6 CONTRADICTS; `DR-147` L2101 (the climate data period is already among the after-run corrections) | CHANGES: confirms the correction and adds that the first January is partial |
| 202 | Q208 | Recent years in the live table run colder than the early ones. July was −60.1 °C in 2005, −67.7 °C in 2025 and −68.2 °C in 2026, the recent months less complete (81, 76). The one published sensor-height bias at the site is 0.34 °C (annual, at 1 m), far too small to explain this. Cause not established. | fetches 2, 54 | ONE SOURCE (the values); cause UNVERIFIED | READER L15 NARROWS (the means are a period mean over a record that may not be homogeneous); spine §1.1 figures | CHANGES: a caution, not a new figure (RF-201) |
| 203 | Q202, Q203 | **The air holds almost no water but is close to saturation over ice.** At the site "the relative humidity is usually close to 100%", and frosting on exposed surfaces was the worst instrument problem. At a second plateau dome (real-world), supersaturation over ice is "very frequent" near the surface, and ordinary hygrometers miss it. In absolute terms the air is very dry: best-quartile winter water vapor column 0.1 mm, daily lows 0.025 mm. | fetches 5, 11, 12 | VERIFIED (mechanism); the site's own humidity statement ONE SOURCE | spine row 6 (L153 "devoid of moisture") NARROWS: dry in absolute terms, saturated in relative terms; amendment rows 19, 125 CONTRADICTS in part; row 48 NARROWS | CHANGES |
| 204 | Q203, Q206 | **Frost forms on what is left outside.** Hoar deposits 0.87 mm w.e. a year on the surface; sublimation takes 2.34. At the site, frost on optics and windows was worst; heated coatings sublimate it; ice lodged between gear teeth and heating in winter could not clear it. Equipment advice elsewhere: optics "may be rendered useless by ... icing or hoar frost". | fetches 5, 13, 49 | VERIFIED | amendment rows 49, 53 ADD a recurring task (clearing frost); rows 69, 145 ADD (warmth goes to the instrument); row 50 bears (a heated window is an emission) | CHANGES |
| 205 | Q201 | Monthly mean air pressure at the site is 570–592 hPa, with an annual mean of 574 hPa (2005–06). The traverse sites have a "summer-high/winter-low" pattern. A single-year mean of 586 hPa (2011) appeared only in a search summary and was not opened. | fetches 32, 39 (one root: shared authorship) | ONE SOURCE | amendment row 229, REQ-11 ADDS; row 34 ADDS | CHANGES |
| 206 | Q201 | **The site's pressure altitude sits above its height.** In the standard atmosphere, 572.0 hPa falls at 4,572 m. By hand, 574 hPa is about 4,550 m, roughly 450 m above the geometric 4,093 m. The polar effect is real elsewhere: at the South Pole (real-world), "9,300 feet feels like 11,000", over a range of 9,000–12,500 ft. Sources differ on the cause (cold, dense air against polar compression); both are given. | fetches 33, 36, 38, 39 | VERIFIED (effect); the site's figure by hand on ONE SOURCE | `DR-147` item 2 (early humans, altitude sickness) SUPPORTS as plausibility only; amendment rows 32, 124 SUPPORT (altitude binds human bodies); never applied to a robot (sheet L23–24) | CHANGES (REQ-11's physiological altitude) |
| 207 | Q201 | Equipment rated at low altitude is derated at 4,000 m: power to 76% (machines, transformers) or 81% (converters), voltage to 72% or 76%. Thinner air cools less and insulates less. Colder coolant can make up the cooling loss. | fetch 47 | ONE SOURCE (four corroborating pages refused) | amendment row 34 ADDS a named cause (insulation at low pressure); row 67 bears | CHANGES |
| 208 | Q201, Q205 | Cold failures at the real site: stuck moving parts; gear grease "not of the grade for temperature low enough"; "a cold start would damage it"; the battery is the weak point. General advice: PVC is risky below −10 °C; fluorocarbon and silicone insulation work below −60 °C; lubricants solidify; seals fail. | fetches 5, 49 | VERIFIED | amendment rows 34, 67, 128 SUPPORT (already on canon, sheet L37–39) | ORNAMENT |
| 209 | Q202 | **Static's main driver here is mostly absent.** Static at stations is strongest "when the wind is strong". The blowing-snow electric field tracks the wind above a threshold speed. Winds at the site are mostly <3 m/s and seldom >5 m/s. Static from contact and handling is not ruled out; no site measurement was found. | fetches 15, 49, 50 | VERIFIED (mechanism); its use at the site UNVERIFIED | amendment rows 48, 125 NARROW (a contact-and-handling matter, not a property of the dry air) | CHANGES |
| 210 | Q203 | **Seed banks do not dry seed in their storage air.** Seed is dried first in a controlled room (to equilibrium at 15% RH, 15 °C), sealed hermetically and then frozen (−20 °C). Base seed at −18 °C sits with "relative humidity not controlled", in packaging "highly impermeable to air and moisture". | fetches 25, 26 | VERIFIED | amendment row 19 ("seed life lengthens with dryness") NARROWS: dryness counts, but it is made in a drying room, not given by the site's air (which is near saturation, 203); row 125 NARROWS | CHANGES |
| 211 | Q205 | **Cold slows the aging of kept seed; it does not stop it.** "Cryogenic temperatures were not sufficient to stop deterioration" (lettuce half-lives projected ~500 and ~3,400 years). Below −18 °C, aging has "a low temperature dependency", and cryogenic storage adds only ~3–5× over a freezer. Some lots age faster in a freezer (lipid crystallization). Wheat and barley held steady for decades at −20 °C. | fetches 27, 28, 29 | ONE SOURCE (one research group for the deep-cold claim) | row 229 ANSWERS "whether anything degrades in store": yes, slowly; amendment rows 38, 53 (viability testing), 165(c) SUPPORT; row 3 NARROWS (free keeping is not timeless keeping) | CHANGES |
| 212 | Q205 | **Ten meters down, the cold has no season.** Firn at 10 m: −58.3 °C (2005), −58.2 °C (2006), monthly deviations under 0.2 °C. At the surface, monthly means run −34.9 to −64.2 °C (READER L15). Near the surface, air at 1 m can be 10 °C colder than at 2 m. | fetches 15, 32 (one root) | ONE SOURCE | amendment row 3 ("with no season") NARROWS: true underground, false at the surface; spine row 1 ADDS (depth chooses the cold) | CHANGES |
| 213 | Q205 | A natural snow-cave archive on another plateau dome (real-world) keeps ice cores "close to -52°C" year-round, about 5 m below the surface, with no foundations or mechanical refrigeration. | fetch 30 | ONE SOURCE | amendment rows 3, 102 SUPPORT (one more leg, counted once with G2) | ORNAMENT |
| 214 | Q207 | **Measured accumulation at the dome, for the coefficient's basis.** Stakes 2008–2024: 24.14 kg m⁻² a⁻¹ (= mm w.e.) corrected, 22.19 uncorrected; a regional model gives 17.50. Vapor exchange: sublimation 2.34, hoar 0.87, net loss 5.7% of input. Earlier figures: 1–2 cm w.e. a⁻¹ (2005–06) and 1.25–1.5 cm w.e. a⁻¹ (firn model); a zone mean of 35 (2005–08). | fetches 13, 15, 16 | VERIFIED (range) | spine REQ-6 ANSWERED in part; spine row 1 and amendment row 218: the ~18 mm design-grade figure sits in the measured range, below the latest stake mean; by hand, retention ≈ 94% (1 − 0.057) against the design-grade 18 ÷ 20 = 90% | CHANGES |
| 215 | Q207 | **Snow density, and so snow depth.** Surface snow "<0.2 g cm⁻³" (2005–06) against 310 kg m⁻³ in the top 0.2 m (2007/08; diamond dust): the two disagree, so both are given. Net snow was 11 cm in 2005 and 5 cm in 2006; the surface rose 6.6 ± 0.7 cm a⁻¹ over 2013–16. By hand, at the design-grade 18 mm w.e.: 58 mm of snow a year at 310 kg m⁻³ (0.58 m a decade), ~90 mm at 200 (0.9 m a decade). | fetches 15, 16, 18 | VERIFIED (order of size) | spine row 1 ("depth cannot be computed") ANSWERED; row 11 and SP-8 SIZE it: a kept-clear surface sheds roughly 6–9 cm of loose snow a year | CHANGES |
| 216 | Q206 | No source measures how long a trace lasts at the site (dead ends 1, 3). From sourced figures: a mark a few centimeters deep fills within about a year (5–11 cm of snow a year, 215), and anything set down gains ~0.6–0.9 m of snow a decade. Wind episodes happen: >8 m/s stopped a telescope in June 2016, and blown snow got into gears. At windier low-accumulation sites (40–90 mm w.e. a⁻¹), seasonal layers can be fully eroded. | fetches 5, 15, 16, 23 | UNVERIFIED (inference) | spine RF-7 NARROWS: **the surface keeps by burial**, so the ledger is layered and read by digging, not an open face; amendment rows 41, 56 SUPPORT (nothing leaves by itself; it goes under) | CHANGES |
| 217 | Q204 | **The ice under the instruments moves, slowly.** Within 30 × 30 km of the dome: 0.8–28.7 cm a⁻¹, mean 10.4 (2008–2016); in an earlier survey, 3.1–29.4, mean 11.1 (2008, 2013). Flow runs near perpendicular to the contours. By hand, ~10 cm a⁻¹ is ~10 m a century. | fetches 18, 20 | VERIFIED (the second survey's sites were partly carried into the first) | row 229 ANSWERED; over robot lifespans, positions recorded on the ice drift | CHANGES |
| 218 | Q204 | **Fixed instruments on firn do not stay put.** At the real site a telescope's pointing moved up to 45″ in a day, over a range up to 5′ with a preferred direction ("the entire ice sheet is moving around"). At the South Pole (real-world), a building on packed snow drifted ~1′ a month and was re-pointed every six days. | fetches 5, 58 | VERIFIED | row 229 ("carries a large fixed instrument") ANSWERED in part: it carries it, not still; amendment rows 49, 53 ADD routine re-pointing as named upkeep | CHANGES |
| 219 | Q204 | Building on deep firn (South Pole, real-world): long-term bearing 34 kPa; ~1 m of settlement over 50 years; design differential 150 mm; level when adjacent supports differ by 50 mm; the pad compacted to 0.55–0.60 g cm⁻³. | fetch 22 | ONE SOURCE | row 229 ADDS; amendment row 54 ADDS a form (leveling and shimming as upkeep that never closes) | CHANGES |
| 220 | Q209 | The coldest air reading at the site to date: −82.5 °C, July 2005; an unconfirmed −82.7 °C in June 2019. The spine's §1.1 gives a "Record low −77.0 °C" (from the spec). | fetches 3, 53 (shared root) | ONE SOURCE | spine §1.1 figures CONTRADICTS (a finding to check; Q-202) | CHANGES (flag only) |
| 221 | Q209 | **The satellite figure is a snow-surface (skin) temperature in hollows, not air at the summit.** About 100 sites near −98 °C (2004–2016) lie in basins under 200 km², ~2 m deep, above 3,800 m, near the ice divide. They need clear, calm, very dry air for several days, mainly July–August. −98 °C at the surface ≈ −94 ± 4 °C at 2 m. | fetches 51, 52 | VERIFIED | contract REQ-15: **a finding to check, never a replacement for the held figure** | ORNAMENT (held) |
| 222 | Q205, Q206 | Inversion: air at 2 m averages about −54 °C and at 14.5 m about −46 °C; the inversion is present at all heights more than 70% of the time. What lies on the surface lies in the coldest layer of air. | fetches 9, 32 | VERIFIED | spine row 1 ADDS (height and depth both choose the cold) | ORNAMENT |

## What it causes

- **203 → (1)** The air does not dry anything; it frosts what is colder than itself. **(2)** Every exposed optic, window and gear gathers hoar, so clearing frost is a standing task at the instrument. The working remedy is local heat (a heated coating). **(3)** So the keepers' warmth must be carried *to* the instruments in small, steady amounts, the same warmth the keeping must otherwise be held from (amendment rows 69, 145; a heated window is also an emission near the field, row 50).
- **210 + 203 → (1)** Drying is not a gift of the site. **(2)** Any kept seed is dried in a controlled warm room and sealed, so drying costs warmth and a room. **(3)** Amendment row 19's "dry air as archive strength" moves from the site to a built practice, and the site's own gift narrows to the cold (rows 211–212).
- **211 → (1)** Kept seed still ages, slowly. **(2)** Viability must be tested and the stock renewed on a cycle (amendment row 53), whatever the cold. **(3)** "The cold keeps for nothing" holds for the cost of keeping, not for time: the archive can still be lost to age, gradually, and only testing shows it (amendment row 165(c) supported).
- **212 → (1)** Ten meters down there is a constant ~−58 °C with no season. **(2)** A store below ground beats any store at the surface on steadiness and on cold. **(3)** Where to keep things has a physical answer, down, and digging becomes part of keeping.
- **215 + 216 → (1)** The surface gains roughly 6–9 cm of loose snow a year. **(2)** Marks persist but go under: a footprint within about a year, a dropped object within a few years, a structure ~0.6–0.9 m a decade. **(3)** The ground's ledger is a stratigraphy. Finding the past means digging, and keeping anything at the surface means lifting it or clearing it for ever (spine row 11 sized in kind; amendment row 56).
- **217 + 218 + 219 → (1)** The ground moves (~10 cm a year) and settles under load. **(2)** Large fixed instruments drift in pointing and need regular re-pointing and leveling. **(3)** A named, never-ending trade sits at every large instrument (amendment row 49), and over centuries the city's own survey marks drift by meters.
- **205 + 206 + 207 → (1)** The pressure altitude is ~4,550 m, lower still in winter on the traverse pattern. **(2)** For humans that is a body matter (`DR-147` item 2, plausibility only). For robots it is not (sheet L23–24), but equipment rated for lower ground loses insulation and cooling margin. **(3)** Altitude reaches the residents only through their machines: insulation must be rated for the pressure, while the cold more than makes up the cooling loss (an inference, UNVERIFIED).
- **209 → (1)** The calm removes static's main driver, blowing snow. **(2)** Static becomes a matter of handling and contact, not of the weather. **(3)** Amendment row 48's "dry air builds static" narrows to a handling discipline (Phase 4 texture at most).

## Divergences, cautions and convergence

- **Where Kunlun need not follow a source:** the South Pole (real-world) station is raised mainly against drift, which the site largely lacks. Only its settlement and leveling carry over, not elevation as such. The seed-bank numbers (15% RH, 15 °C, −20 °C) are human facility settings; only the mechanism carries (dry first, seal, then cold). The telescope cases are station-scale; a city of 148,497 is not settled by them (amendment row 220).
- **Vivid details cut:** a buried abandoned station with an object still showing (search 12); "insane levels" of static (a station blog in the search results, not opened); the ice cave's naming and funding; the instruments' program names, where not needed to cite a measurement.
- **Independent convergence:** natural cold used as free storage. A plateau snow-cave archive (fetch 30) and seed banks' built freezers do the same thing for the same reason, but the freezers pay for it. The snow-cave leg shares no recorded connection with the picks; it adds one leg to amendment row 102, **counted once with G2** (physics, not a generator). Pointing drift on firn at two unconnected sites (the real site; the South Pole, real-world) shares one physical cause, so it is physics, not a practice count.
- **Two sources disagree:** surface snow density, <0.2 g cm⁻³ (2005–06) against 310 kg m⁻³ (2007/08); both given. Pressure altitude's cause, cold air against polar compression; both given. Wind at the site, mostly <3 m/s (2005–06) against means of 3.8–4.2 m/s at 4 m (2015–16); wind is another bundle's (RF-8), so it is recorded only.
- **Not used, as operator, program or history (`DR-19`, `DR-24`):** the AAD page's statement of who installed the station; a planned telescope's cancellation and budget (search 9); the GPS survey's naming of the station's expedition; the real station's instrument program as such. Each is used only where it reports a measurement of the site.
- **Human, not robot:** findings 206 and 219 concern human bodies and buildings. No robot temperature, rate or mechanism is written (spine L20).

## Dead ends

| # | What | Died at |
|--:|---|---|
| D201 | Persistence of tracks or marks on plateau snow (searches 11, 15) | SOURCES |
| D202 | Foundations or settlement under a large instrument at the site (search 9) | SOURCES |
| D203 | A drift threshold measured at the site (search 14) | SOURCES |
| D204 | A humidity or supersaturation series measured at the site (search 4) | SOURCES |
| D205 | An annual pressure figure on the first query (search 1); found by search 22 | QUERY |
| D206 | A standard-atmosphere table from searching (search 24); found by fetch 38 | QUERY |
| D207 | Five PDFs unreadable by the fetch tool (fetches 6, 8, 31, 44, 55); two DNS failures (24, 35); one image table (37) | TOOL |

## Open threads

- Hu et al. 2014 (*PASP*) full text: the 2011 pressure mean (586 hPa) and any humidity series. **Might yield:** a second pressure basis and the site's own humidity figure.
- The site-testing paper on frost-point supersaturation (core.ac.uk, refused). **Might yield:** finding 203's second site-specific source.
- What equilibrium seed moisture an *unsealed* seed would reach in ice-saturated air at −60 °C (relative humidity over liquid water is below 100% there). **Might yield:** whether the site's air dries or wets an open store.
- Why the 2025–26 monthly values are several degrees colder than 2005–06 (RF-201). **Might yield:** whether READER L15's means need a homogeneity caution.
- Ding et al. 2011's sastrugi sentence (RF-202). **Might yield:** surface relief at the dome, which bears on traces.
- The settlement report on deep snowpack (refused). **Might yield:** settlement rates under static load on cold firn.
- The "raised footprint" mechanism (compacted snow outlasting loose snow under wind). **Might yield:** whether traces at the site invert rather than vanish.
- The snow cave's expected life and creep. **Might yield:** the upkeep of a buried store.
- Daily maxima and the firn's seasonal amplitude with depth at the site (REQ-11). Not found.

## Documents wanted

| URL | What it would answer |
|---|---|
| https://www.phys.unsw.edu.au/~mcba/pubs/hu14.pdf | 2011 pressure mean; humidity at the site |
| https://core.ac.uk/download/216295514.pdf | frost-point supersaturation at the site |
| https://apps.dtic.mil/sti/pdfs/ADA443397.pdf | settlement of a foundation on deep snowpack |
| https://cambridge.org/core/services/aop-cambridge-core/content/view/S0260305520000877 | a second 10 m firn temperature; amplitude with depth |
| https://meetingorganizer.copernicus.org/EGU2019/EGU2019-11749.pdf | sensor-height cooling bias in station records |
| https://www.megger.com/en/safety/altitude | insulation clearance factors at 4,000–5,000 m |
| https://flex.com/resources/fpm-designnote025-forced-air-cooling-at-high-altitude | forced-air cooling at 4,000 m |

## Sites that refused

core.ac.uk (403) · openpolar.no (bot protection) · megger.com (403) · e2e.ti.com (403) · emea.lambda.tdk.com (403) · danfoss.com (403) · us.lambda.tdk.com (403). DNS failures (TOOL, not refusals): cropgenebank.sgrp.cgiar.org, antarcticsun.usap.gov. No refusal was worked around.

## Sheet validation (`Robot_Physiology_Quick_Reference.md`, as it stands 2026-12-01)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| 223 | L3–4 (the cold file is 184 lines) | `Robot_Cold_Physiology.md`, `wc -l` | **MATCHES** (184) |
| 224 | L4 (the general physiology file, 507 lines; Ch. 13 and 14) | files off my list | **NOT CHECKABLE** (off the list; not opened) |
| 225 | L18–19 (dressed or not dressed) | the general file's Appearance and Clothing section, no line | **NOT CHECKABLE** (no line given; off the list) |
| 226 | L23–24 (altitude costs nothing; cold a great deal) | cold file (L21: "in full") | **MATCHES** cold L12–13 (condensed: the sheet drops "a robot" and "just along") |
| 227 | L37–39 (embrittlement; lubricant failure below ~−40 °C; elastomer glass transition) | cold file | **MATCHES** cold L81–83 |

*Datasheet against live sources:* entry 1 says the research log "does not exist yet" and that Step 2 has not run. The live record differs: Step 2 and its amendment exist (entries 3, 4), and the rulings span cites `Kunlun_Research_Log.md` Entry 2 (entry 6, L2102). **Live governs; the datasheet is dated.**

## HANDED FORWARD

| # | Target | What | Finding rows |
|--:|---|---|---|
| 228 | **Step 3B** | Row 6, row 19, row 48 and row 125 narrowed: absolutely dry, relatively saturated; frost, not drying; static from handling, not weather | 203, 204, 209, 210 |
| 229 | **Step 3B** | REQ-6 answered in part: measured accumulation 22–24 mm w.e. (stakes), retention ~94%, density 200–310 kg m⁻³, snow depth 0.6–0.9 m a decade; spine row 1's "cannot be computed" now computable | 214, 215 |
| 230 | **Step 3B** | RF-7 narrowed: the surface keeps by burial; the ledger is stratigraphic | 216 |
| 231 | **Step 3B** | The keeping strand: kept seed still ages; the underground cold has no season; dry, seal, then cold | 210, 211, 212, 213 |
| 232 | **Step 3B** | The ground: moves ~10 cm a year; instruments on firn need re-pointing; settlement and leveling | 217, 218, 219 |
| 233 | **Step 3B** | Checks: READER period (2005–2025); the recent cold shift; the record low −82.5 against −77.0; the satellite figure stays held | 201, 202, 220, 221 |
| 234 | **Phase 3** | Built form: stores below ground; frost clearing, re-pointing and leveling as named trades; equipment rated for low pressure | 204, 207, 212, 218, 219 |
| 235 | **Phase 4** | Daily life: frost on whatever is left outside; snow 6–9 cm a year to clear; what is put down goes under | 204, 215, 216 |
| 236 | **Phase 6** | Keeping: the cold keeps for free but not forever; the past is found by digging | 211, 212, 216 |
| 237 | **After the run** | READER L6 (and the spec's and datasheet's copies) to 2005–2025, already approved (`DR-147` L2101); check the record low | 201, 220 |

## Questions for the developer (Q), each recommended answer PROVISIONAL

- **Q-201 — READER data period.** **Recommended answer (PROVISIONAL):** as spine Q-16, 2005–2025, adding "January 2005 partial". The live table now runs into 2026, so the label should name the years the means were computed on (2005–2025, 21 years).
- **Q-202 — The record low.** A published reading of −82.5 °C (July 2005) differs from the "−77.0 °C" the spine carries from the spec. **Recommended answer (PROVISIONAL):** in-run, the spec governs and nothing turns on the figure; check it after the run with the other climate notes.
- **Q-203 — Row 6's wording.** **Recommended answer (PROVISIONAL):** keep "essentially devoid of moisture" for absolute water vapor, and add that the air is near saturation over ice, so frost forms on exposed surfaces. Rows 19 and 125's seed-drying consequence narrows to a built drying practice.
- **Q-204 — Which snow density for REQ-6?** **Recommended answer (PROVISIONAL):** state both (under 200 and 310 kg m⁻³) and size row 11 as a range (0.6–0.9 m of snow a decade on the design-grade figure). Do not pick one.
- **Q-205 — The satellite figure.** **Recommended answer (PROVISIONAL):** keep it held (contract REQ-15). If it is ever written, write it as a snow-surface temperature in small hollows near the ice divide, never as the summit's air temperature.
- **Q-206 — May underground firn temperature (constant ~−58 °C at 10 m) be used as site physics?** **Recommended answer (PROVISIONAL):** yes, as site physics (`DR-24`). It narrows amendment row 3's "no season" to below ground.

### Reserved findings (RF)
- **RF-201** — Recent monthly values run several degrees colder than the first years (202). Cause not established. **Not adopted.**
- **RF-202** — Sastrugi of 30–60 cm "in the Dome A area" (a traverse study) sits in a context the fetch could not make clear. **Not adopted.**
- **RF-203** — A wind turbine at the real site "did not work at all" (Shang 2020): site evidence for RF-8 (another bundle). **Not adopted here;** passed on.
- **RF-204** — The early humans' "positioning for radio" (`DR-147` L2099) is another bundle's physics (row 226). Not researched here.

### Requests (REQ)
- **REQ-201** — The Documents wanted above, through the developer. *Sensitivity:* low to moderate.
- **REQ-202** — Contract REQ-15's own wording (not on my list), to confirm that finding 221 addresses the figure it holds. *Sensitivity:* low.
- **REQ-203** — The design-grade coefficient's own source (the falls-against-lands file, not on my list), to set finding 214 against its basis. *Sensitivity:* moderate.

**Note on the PROOF blocks:** the block for entry 8 needs an EXEMPT line (its last line carries a place-derived adjective and a real-world site name), so it is placed first, out of list order, with its EXEMPT line after it. The other blocks follow in list order, so nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Data period:** every full year 1991–2025 (automatic weather station; shorter record, a record-period mean)
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: This file is a status check, not a findings summary.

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
QUOTE: **Research about a real station covers the site, not the operator.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **After the run:** the approved corrections (census text, the spec's nation count, climate notes and wind wording, the datasheets, the climate data period, the robot and treaty sheet notes, the runbook's file count, the industry sheet's status header) are applied once the run ends; no spec, census, datasheet or sheet is edited mid-run.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: Exposure is a preparation problem, the same category it is for a human — not a species-level limit.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/../Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: Joints stiffen; bearings and seals fail; **seizure is a real failure mode**
