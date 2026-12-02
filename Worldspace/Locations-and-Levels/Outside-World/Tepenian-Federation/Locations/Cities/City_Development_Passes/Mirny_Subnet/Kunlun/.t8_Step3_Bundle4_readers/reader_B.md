# Kunlun · ULM Step 3, Stage 3A, bundle 4 (site physics) · T8 Round 1 · reader B

## 0 · Reading log
- Brief read in full (T8_brief_03.1_Step3_Bundle_4.md).
- List file `.t8_required_03.1_Bundle_4.txt` read: 9 entries; agrees with brief §0 item 3.
- Entry 1 `Datasheets/Step_3.md` FULL read; `wc -l` 13 (Read display shows phantom line 14). First "# Kunlun — Datasheet · Step 3"; middle (7) "|---|---|---|"; last (13) "names a real deficit to aim at". Content: a status check; no findings; picks named at Inspirational-Influences L97–101.
- Entry 2 `00_RUNBOOK.md` 2569–2661 (93 lines) read, one Read. First (2569) "# Step 3 — Research, aimed at"; middle (2615, 47th) "the one least like the others." (corrected after the sed check: 2614 is the "3.3 Prioritize" line, 2615 its continuation); last (2661) blank (sed confirms).
- Entry 3 `02_Spine.md` FULL read (two Reads, display cap); `wc -l` 762 (phantom 763). First "# Kunlun — ULM Step 2: the spine"; middle (381) to confirm with sed; last (762) "| SP-24 | **The EXEMPT mark". Rows used: 1, 7, 11, 28, 65–68; RF-4, RF-5, RF-7, RF-8; REQ-6; Q-3, Q-16; SP-1, SP-8; §1.1 flat figures (L119–124).
- Entry 4 `02.2_Step2_Amendment.md` FULL read (three Reads, display cap); `wc -l` 641 (phantom 642). First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (321) "| 166 | **Row 55's third term**" (to confirm with sed); last (641) "| *Slips corrected* |". Rows used: 229 (my bundle), 226, 228, 231 (neighbors, not mine), 19, 41, 48, 56, 120, 125, 168 (4), RF-8, RF-15, REQ-11, row 218 (~18 mm design-grade caution).
- Entry 5 `Research_Logs/README.md` FULL read; `wc -l` 135. First "# Research Logs — one per location"; middle (68) blank; last (135) "> prevent.*". Used: what a complete log carries (L42–50); site not operator (L117–120).
- Entry 6 `DEVELOPER_RULINGS_LOG.md` 2095–2121 (27 lines), one Read. First (2095) "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (2108, 14th) "| | |"; last (2121) "| **Files** | `Cities/Research_Logs/DECISIONS". Used: DR-147 item 2 (early humans, altitude), its background row (L2102: geomagnetic position, a physics point for Step 3, not my bundle), DR-149 (reserved).
- Entry 7 `Robot_Physiology_Quick_Reference.md` 1–50, one Read. First (1) "# Tier U Reference — Robot Physiology"; middle (25) blank; last (50) "- **Siligel (food):** maintains/repairs". Lines USED: L23–24, L37–39 (checks in the sheet-validation section; the cited source is entry 9, already on my list, so no extra file was opened).
- Entry 8 READER `Kunlun.md` FULL read; `wc -l` 17. First "# Climate Reference: Kunlun"; middle (9) "**Rebuilt:** 2026-10-21"; last (17) "_Source: BAS READER". L3 names the dome AWS; L4 names an operator (coordinate only, not used); L5 gives the AWS distance from the real station; L6/L7/L9 the data-period labels (RF-4).
- Entry 9 `Robot_Cold_Physiology.md` FULL read; `wc -l` 184. First "# ROBOT COLD PHYSIOLOGY"; middle (92) "> ***Stopping is the dangerous act.***"; last (184) "*Full research record including verbatim". Lines that name other locations (L9, L30, L47, L99–107, L115–125, L179–182) read as national canon only; nothing carried.
- Positional lines checked with `sed -n` (runbook 2661 blank; README 68 blank; sheet 25 blank).
- All 9 entries read. Research begins.
- Sed checks: spine middle (381) confirmed as "conditions their work needs.** On the cost-dominant"; amendment middle (321) confirmed as "| 166 | **Row 55's third term**".
- Sheet-validation openings: the sheet's L21 cites the cold file "in full" (no line numbers); the cold file is entry 9, already read whole; the lines compared are cold L12–14 and L79–83. No other file opened.
- Research run 2026-12-01: 29 searches, 39 fetch attempts (log below). No STOP: WebSearch never refused.
- PROOF fields compared read-only against the Read output and the `sed -n` prints before hand-back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1–50 (50) | ✅ OPENED (before the primary sources) |
| 8 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |
| 9 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |

The list and the brief agree (9 entries). **Generators used:** **G2** (contract L245, as spine L85 cites it), the only generator this bundle
touches: physical and environmental constraint; G7 cannot move G2's physics (spine L216). Nothing here rests on G3, G4, G5, G7 or G8,
except that `DR-147` item 2 (entry 6, L2100) is read as G4 canon for the early humans. The real station's operator and program are not used.

## Questions researched

Bundle: amendment row 229 (L465), with spine row 68 (L485), the parts the brief assigns. Spine row 68's wind (RF-8) and skiway (RF-5)
belong to other bundles and are not researched here.

| # | Question (my words) | From |
|--:|---|---|
| 101 | Air pressure at the dome and the altitude it amounts to for a body (physiological altitude) | amendment row 229; REQ-11 (L566); row 192 |
| 102 | Static electricity in this dry, calm air | amendment rows 229, 48, 125, 168 (4) |
| 103 | Does the dry air dry seed (the archive strength in amendment row 19)? | amendment rows 229, 19, 125 |
| 104 | Does the ice under the instruments move, and can the surface carry a large fixed instrument? | amendment row 229 |
| 105 | Does anything degrade in store at this cold (seed, ice)? | amendment rows 229, 38, 120 |
| 106 | Does the surface keep traces, and for how long? | spine row 68, RF-7 (L524–526); amendment rows 41, 56 |
| 107 | The design-grade accumulation: its figure, the basis of its retention coefficient, and a snow density (so a depth) | spine row 68, REQ-6 (L575–576), row 11, Q-3; amendment row 218 |
| 108 | The READER data period | spine row 68, RF-4 (L515–517), Q-16 |
| 109 | The satellite cold figure (held, contract REQ-15): researched as a finding to check only | spine row 68 |

## Search log

*Two search strings (8 and 12) carry real-world site names that this universe also uses; they are logged verbatim because the brief
requires it, are real-world only, and are not used anywhere else in this file (REQ-104).*

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| 1 | `Dome A Antarctica surface air pressure hPa automatic weather station` | 101 | AAD details page, AADC record, Xiao 2008, a reanalysis study: used (fetches 3, 5) | — |
| 2 | `Dome A snow accumulation rate stake network surface mass balance` | 107 | Ke 2019, the 2026 SMB preprint: used (fetches 6, 7) | — |
| 3 | `Dome A AWS temperature record sensor height snow burial inversion near-surface temperature Kunlun 2012` | 108, 106 | Hu 2014 (arXiv): used; a burial correction paper: not opened | — |
| 4 | `"Dome A" mean surface pressure "hPa" 4093 m physiological altitude` | 101 | near-duplicate of 1; added the 2008 AAD article and the 586 hPa figure: used | — |
| 5 | `Antarctic plateau barometric pressure lower than standard atmosphere latitude cold air physiological altitude South Pole equivalent altitude` | 101 | USAP course page: used; blogs: not used (not fetched) | — |
| 6 | `snow drift around buildings Antarctic plateau low wind station burial rate structures elevated design` | 106 | coastal stations only: not used (other places; high-wind sites) | SOURCES (no plateau case) |
| 7 | `Dome A sublimation deposition annual surface mass balance components precipitation East Antarctic plateau hoar` | 107 | sublimation and deposition figures from two studies: used | — |
| 8 | `Antarctic plateau relative humidity with respect to ice supersaturation Dome C humidity measurements Genthon` | 103 | Genthon 2022: used (fetch 10) | — |
| 9 | `seed storage moisture content freezing injury high moisture seeds subzero temperature hermetic packaging genebank standards -18 C 3-7% moisture` | 103, 105 | genebank standard summaries: used as background | — |
| 10 | `seed longevity storage colder than -18 C liquid nitrogen vapor -135 C benefit Walters seed aging continues at subzero temperatures` | 105 | Walters 2004: used (fetch 11) | — |
| 11 | `ice core storage temperature -50 C gas loss diffusion recommended storage ice core quality warming degrades ice cores` | 105 | EGU 2025 abstract, explainer: used; a modeling paper: unreadable (fetch 12) | — |
| 12 | `Scambos 2018 ultralow surface temperatures East Antarctica -98 C satellite Dome A Dome Fuji ridge` | 109 | Scambos 2018 and press release: used (fetches 15, 16) | — |
| 13 | `Dome A automatic weather station lowest air temperature recorded minimum °C Dome Argus record low` | 109 | AAD operations page (−82.5 °C): used (fetch 19) | — |
| 14 | `static electricity electrostatic discharge Antarctic plateau station dry cold air electronics damage South Pole static shocks` | 102 | AAD equipment page, a 2007 news report: used | — |
| 15 | `triboelectric charging snow ice friction low temperature blowing snow electrification Antarctica electric field` | 102 | a 2024 review (refused at fetch); blowing-snow studies: not used (wind-driven; see findings) | — |
| 16 | `ice saturation relative humidity with respect to liquid water at -40 C -50 C ratio of saturation vapor pressure ice to water table` | 103 | tables, one textbook: used (fetch 27); two PDFs unreadable | — |
| 17 | `FAO genebank standards 2014 seeds dried equilibrium 10-25% relative humidity 5-20 C before storage hermetically sealed` | 103 | secondary quotations of the standard: used as background, UNVERIFIED (the standard itself not opened) | — |
| 18 | `seed equilibrium moisture content relative humidity sorption isotherm 50% RH seed moisture content percent orthodox seeds` | 103 | isotherm reviews: no figure at 50% RH; not used | QUERY (no number without a species) |
| 19 | `Dome A relative humidity precipitable water vapor Kunlun station measurements PWV 0.1 mm winter` | 103 | water-vapor column below 0.5 mm (summaries only): ornament | — |
| 20 | `vehicle tracks footprints persist years Antarctic plateau snow surface traverse tracks still visible low accumulation` | 106 | tracks on ice-free ground only: not used (a different surface) | SOURCES |
| 21 | `Dome A snow surface roughness sastrugi wind redistribution Kunlun station drift around buildings snow dune` | 106 | Das 2013 wind-scour work: used (search summary only) | — |
| 22 | `Das 2013 Nature Geoscience "Influence of persistent wind scour on the surface mass balance of Antarctica" Dome A` | 106 | the abstract via summaries; the journal page refused (fetch 28) | — |
| 23 | `telescope foundation on firn Antarctic plateau settlement tilt pier snow foundation design Dome A large telescope` | 104 | SPIE 2024 and a 2025 abstract on snow foundations at the dome: used (summary) | — |
| 24 | `"Evaluation of snow mechanics in Dome A" SPIE 2024 elastic modulus densification telescope` | 104 | near-duplicate of 23; added numbers via summary; full page empty or refused | TOOL |
| 25 | `Dome A surface snow density kg m-3 snow pit firn density profile Kunlun DA2005 core` | 107 | a plateau 1 m mean of 355 kg m⁻³ (another region); Yang 2021: no surface value | — |
| 26 | `traverse route tracks visible in satellite imagery years later East Antarctic plateau snow surface persistence of tracks` | 106 | near-duplicate of 20; nothing on persistence | SOURCES |
| 27 | `abandoned Antarctic plateau station buried under snow decades later depth buried structures low accumulation interior` | 106 | burial stories of named stations: not used (most are coastal or drift-driven; several names are also names in this universe; vivid only) | — |
| 28 | `pressure altitude formula 145366.45 (1 - (station pressure/1013.25)^0.190284) feet` | 101 | NOAA/NWS formula confirmed through summaries: used for the computation | — |
| 29 | `Dome A AWS air temperature discontinuity sensor replacement maintenance visit 2012 Argus station data quality` | 108 | nothing on a 2012 change; AADC data 2005–2017 | SOURCES |

**Pages fetched** (in order; C = CHANGES, O = ORNAMENT, N = NOT USED):

| # | URL | What it gave | Use |
|--:|---|---|---|
| 1–2 | https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html (table produced 01-Dec-2026) | every monthly mean 2005–2026; 2026 partial | C (Q108, Q109) |
| 3 | https://www.antarctica.gov.au/about-antarctica/environment/weather/automatic-weather-stations/dome-a-details/ (updated 20 July 2005) | installed Jan 2005; air sensors at 1, 2, 4 m; snow sensors to 10 m; RH and pressure measured, no values; no winter wind data | O |
| 4 | https://arxiv.org/abs/1408.0279 (1 Aug 2014) | 2 m mean about −54 °C, 14.5 m about −46 °C; inversion over 70% of the time | C |
| 5 | https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1/core-reader (Xiao et al. 2008, Annals of Glaciology 48) | pressure 574 hPa (2005), monthly 570–592; surface snow density below 0.2 g cm⁻³; 10 m firn −58.3 °C; accumulation 1–3 cm w.e. a⁻¹; summit slope below 0.009% | C |
| 6 | https://www.cambridge.org/core/journals/annals-of-glaciology/article/reestablishment-of-icesurface-velocity-field-and-snow-surface-elevation-change-around-dome-argus-east-antarctica/88913E8854561EF358282D34C1828A02 (Ke et al. 2019) | ice velocity 0.8–28.7 cm a⁻¹, mean 10.4; surface rise 6.6 cm a⁻¹ (2013–16); SMB 22.9 kg m⁻² a⁻¹; a snow dune formed near the AWS sounder | C |
| 7 | https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/ (posted 27 May 2026) | SMB 22.19 uncorrected, 24.14 corrected kg m⁻² yr⁻¹ (stakes 2008–2024); RACMO 17.50 | C |
| 8 | …/egusphere-2026-2150.pdf | too large to fetch | N (TOOL) |
| 9 | https://informahealthcare.com/doi/abs/10.3402/polar.v35.26133 | HTTP 403 | N (refused) |
| 10 | https://essd.copernicus.org/articles/14/1571/2022/essd-14-1571-2022.html (Genthon et al. 2022) | near-surface air at another dome is ice-supersaturated "more often than not"; RH over liquid water above 95% under 0.55% of the time | C |
| 11 | https://iifiir.org/en/fridoc/longevity-of-cryogenically-stored-seeds-123598 (Walters et al. 2004, Cryobiology 48) | colder storage extends seed life; cryogenic storage does not stop aging | C |
| 12 | https://eprints.lib.hokudai.ac.jp/repo/huscap/all/45433/LTS68suppl_007.pdf | unreadable binary | N (TOOL) |
| 13 | https://meetingorganizer.copernicus.org/EGU25/EGU25-5176.html (2025) | ice samples at −20 °C for months lose about −5‰ δO₂/N₂ against −50 °C | C |
| 14 | https://www.antarcticglaciers.org/?p=9620 (30 Jan 2020) | oxygen loss at −20 to −30 °C; −50 °C limits it; major stores near −36 °C | C (second source) |
| 15 | https://news.agu.org/press-release/coldest-place-on-earth-is-colder-than-scientists-thought/ (25 June 2018) | about −98 °C snow surface; hollows 2–3 m deep; clear, calm, dry for several days | C (Q109, to check) |
| 16 | https://research-portal.uu.nl/en/publications/ultralow-surface-temperatures-in-east-antarctica-from-satellite-t/ (GRL 45(12), 2018) | −98 °C surface ≈ −94 ± 4 °C at 2 m; basins above 3,800 m; ~4 °C per m vertical gradient | C (Q109, to check) |
| 17 | https://www.antarctica.gov.au/magazine/issue-9-spring-2005/science/how-low-can-you-go-new-records-for-antarctic-weather/ | no dome minimum given | N |
| 18 | https://www.antarctica.gov.au/news/2008/requirements-for-the-coldest-place-on-earth/ (14 May 2008) | 574 hPa; 2 m annual −51.7 °C (2005–06); 10 m −58.3 °C; snowfall 11 cm (2005), 5 cm (2006); 1 m can be 10 °C colder than 2 m | C |
| 19 | https://www.antarctica.gov.au/operations/stations/other-locations/dome-a/ (updated 16 Feb 2018) | coldest to date −82.5 °C, July 2005; ice over 3,000 m | C (Q109) |
| 20 | https://www.weather.gov/media/epz/wxcalc/pressureAltitude.pdf | unreadable binary | N (TOOL) |
| 21 | https://ar5iv.labs.arxiv.org/html/1408.0279 (arXiv's own HTML of fetch 4) | mean pressure 586 ± 8 hPa (2011); 12 m minus 2 m median 6.9 °C; wind 1.5 m/s at 4 m | C |
| 22 | https://www.antarctica.gov.au/science/technology/scientific-equipment/ (updated 31 Mar 2023) | dry air gives large static, "particularly when the wind is strong"; static can destroy unprotected electronics; lubricants, cables, seals in the cold | C |
| 23 | https://pubs.rsc.org/en/content/articlehtml/2024/ea/d3ea00084b | HTTP 403 | N (refused) |
| 24 | https://nzherald.co.nz/entertainment/show-that-covers-extremes/BWAAPLSCUQQNNA7G2ZAAXCCWJU (20 Sep 2007) | base workers touch metal every few minutes to shed static; dryness the reason | C (second source) |
| 25–26 | https://www.eas.ualberta.ca/… (redirect) → https://sites.ualberta.ca/~johnd/EAS372_15/vapourpressuretable_FritschenGay.pdf | unreadable | N (TOOL) |
| 27 | https://geo.libretexts.org/…/4.00%3A_Vapor_Pressure_at_Saturation (Stull, Practical Meteorology) | saturation vapor pressure over water and ice at −40 and −50 °C | C |
| 28 | https://www.nature.com/articles/ngeo1766 | redirect to a sign-in | N (refused) |
| 29 | https://news.climate.columbia.edu/2015/10/12/study-sees-powerful-winds-carving-away-antarctic-snow (12 Oct 2015) | scour zones on steep slopes under katabatic winds; Dome A not named | O |
| 30–33 | SPIE paper page, spie.org (redirect), spiedigitallibrary.org, openpolar.no record | empty pages; bot block | N (TOOL; refused) |
| 34 | https://www.cambridge.org/core/product/C24A452C3F886271B20E20754804F306/core-reader (Yang et al. 2021) | no surface density for the dome | N |
| 35 | https://www.usap.gov/travelanddeployment/1819/ (undated) | polar pressure lower with latitude; at the pole "9,300 feet feels like 11,000"; cold provokes altitude problems | C (mechanism) |
| 36 | https://cropgenebank.sgrp.cgiar.org/… | host not found | N (TOOL) |
| 37 | https://www.ecpgr.org/…/Maize-Crop_specific_standards_Oct2025.pdf | unreadable | N (TOOL) |
| 38–39 | https://www.fao.org/3/ad232e/AD232E07.htm (redirect) → http://www.fao.org/4/ad232e/AD232E07.htm (A Guide to Forest Seed Handling, ch. 7) | seed moisture follows the surrounding air's RH; seeds take up moisture from air unless sealed; lower temperature, longer life | C |

## Findings

Standing: **VERIFIED** (two independent sources) · **ONE SOURCE** · **UNVERIFIED**. "Computed" means my own arithmetic on sourced inputs, shown.

| # | Q | Finding | Source(s) | Standing | Bears on | Effect |
|--:|--:|---|---|---|---|---|
| 101 | 101 | Mean surface pressure at the dome is about 574 hPa (2005; monthly 570–592) and 586 ± 8 hPa in 2011 | fetches 5, 18 (one root: an author of 5 belongs to the agency of 18); fetch 21 (independent) | VERIFIED (range) | REQ-11 ADDS | CHANGES: gives a figure where none was admitted |
| 102 | 101 | On the NOAA standard-atmosphere formula (search 28), 574–586 hPa is the pressure of about **4,390–4,540 m**, i.e. the air is thinner than the 4,093 m height alone gives. Computed: 145366.45 × (1 − (p/1013.25)^0.190284) ft × 0.3048 | inputs 101; formula search 28; the polar mechanism, fetch 35 | computed; mechanism ONE SOURCE | `DR-147` item 2 (c) SUPPORTS (the early humans' altitude deaths); spine row 3 and cold file L12 SUPPORT (no cost to robots); amendment row 192 (spec L91's effective altitude stays unused) | CHANGES (a real figure to check the spec's against) |
| 103 | 102 | Dry polar air gives large static, worst in strong wind; static can destroy unprotected electronics; people at one base touch metal every few minutes | fetches 22, 24 | VERIFIED | amendment rows 48, 125 SUPPORT | CHANGES: static is real |
| 104 | 102 | The dome is calm: mean wind 1.5 m/s at 4 m (2011); below 4 m/s on average (2005–06). So the wind-driven half of static (blowing snow) is small here; what remains comes from things moving and rubbing in dry air | fetches 21, 5; fetch 22's "particularly when the wind is strong" | VERIFIED (calm); the split UNVERIFIED (the review that would ground it refused, fetch 23) | amendment row 48 NARROWS | CHANGES |
| 105 | 103 | The air holds very little water in absolute terms (water-vapor column below 0.5 mm) | search 19 summaries only | UNVERIFIED | spine row 6 SUPPORTS | ORNAMENT |
| 106 | 103 | But near-surface plateau air (measured at another dome, real-world) is at or above saturation over ice more often than not | fetch 10 | ONE SOURCE (not measured at this dome in any source opened; the dome's AWS logs RH, fetch 3, no values found) | amendment row 19 bears | CHANGES (see 107) |
| 107 | 103 | Air saturated over ice is far from dry for a seed: at −50 °C ice saturation equals about 56% RH over liquid water (0.00397 ÷ 0.00715 kPa), at −40 °C about 64% (0.0129 ÷ 0.0203). Seed moisture follows the surrounding RH and rises unless sealed; storage drying targets about 10–25% eRH. So the ambient air **would not dry a stored seed; it would wet a dried one, slowly** | fetch 27 (ratio, computed); fetch 38–39 (seed follows RH; seal); search 17 (10–25%, secondary) | UNVERIFIED as applied to the dome (rests on 106 at another dome and an unopened standard) | amendment row 19 **CONTRADICTS as worded** ("seed life lengthens with dryness" holds; the air does not supply the dryness); rows 125, 168 (4) NARROW | CHANGES |
| 108 | 104 | The ice under the dome moves only centimeters a year: 0.8 to 28.7 cm a⁻¹ (mean 10.4) across a 30 × 30 km net, slowest near the summit; the summit is nearly flat (slope below 0.009%); ice about 3,000–3,050 m thick | fetch 6; fetch 5; fetch 19 | VERIFIED (flow: one study measured, a second only expected low values, fetch 5; thickness two sources) | amendment row 229 ADDS | CHANGES |
| 109 | 104 | Native surface snow at the dome is too soft for a precision instrument: a 2 m-class telescope's tilt needs the snow foundation densified (to about 530 kg m⁻³); estimated snow strength 0.6–2.5 MPa in the top 10 m | search 23–24 summaries of the SPIE 2024 paper (page empty or refused) | UNVERIFIED | amendment rows 49, 53 ADD (a foundation trade) | CHANGES (provisional) |
| 110 | 104, 106 | The surface rises about 6.6 cm a⁻¹ (2013–16); the AWS snow surface rose 11 cm in 2005 and 5 cm in 2006. A fixed thing at the surface is overtaken by about 0.5–1 m of snow a decade | fetches 6, 18 | VERIFIED | spine row 1, RF-7 NARROW; row 11 ADDS a depth | CHANGES |
| 111 | 105 | Seeds still age in the cold. Each step colder extends seed life, and cryogenic storage still does not stop aging; time spent warmer first cancels much of the benefit | fetch 11; fetch 38–39 | VERIFIED | amendment rows 3, 38, 44 SUPPORT; row 120 NARROWS ("at no cost" holds for keeping cold, not for viability) | CHANGES |
| 112 | 105 | Ice cores lose trapped gas in store: months at −20 °C shift δO₂/N₂ by about −5‰ against −50 °C; −50 °C limits the loss; major stores run near −36 °C | fetches 13, 14 | VERIFIED | amendment row 38 SUPPORTS | CHANGES (see 113) |
| 113 | 105 | At the dome the 10 m firn stays at −58.3 °C (2005 and 2006, monthly deviations under 0.2 °C), while the air's monthly means run −34.9 to −64.2 °C; four months (Nov–Feb) average warmer than −50 °C | fetches 5, 18 (one root, counted once) with entry 8 L15 | ONE SOURCE (firn); the months are entry 8's | amendment row 3 ("with no season") NARROWS: true below the surface, not at it | CHANGES |
| 114 | 105, 109 | The air is coldest at the snow: 2 m mean about −54 °C against about −46 °C at 14.5 m (2011); the median 12 m minus 2 m difference 6.9 °C; in winter 1 m can be 10 °C colder than 2 m | fetches 4, 21; fetches 5, 18 | VERIFIED | spine row 1, row 9 ADD (height above the snow changes the cold) | CHANGES |
| 115 | 106 | The flat summit keeps what falls, but wind-scour zones exist in the Dome A region on steeper slopes, where accumulation is zero or negative for very long spans | search 21–22 summaries of Das 2013; fetch 29 (slopes only) | ONE SOURCE (journal refused) | spine L114 ("what falls, stays") SUPPORTS for the summit; NARROWS for the region | ORNAMENT for the city site |
| 116 | 106 | Even in this calm, a structure gathers drift: a snow dune formed near the AWS snow sounder and inflated its accumulation reading | fetch 6 | ONE SOURCE | amendment row 56; spine row 11 ADD | CHANGES |
| 117 | 106 | How long a mark on this snow stays visible: no source found | searches 20, 26 | — | RF-7 stays a reading | dead end |
| 118 | 107 | Measured net accumulation at the dome: about 22–24 kg m⁻² a⁻¹ (stakes 2008–2013: 22.9 ± 5.9; stakes 2008–2024: 22.19, 24.14 corrected for firn settling; pits 1954–2005: 23); 1–3 cm w.e. a⁻¹ from the first measurements | fetches 6, 7, 5 | VERIFIED (shared research community; counted as one root, several methods) | spine row 11, REQ-6: the design-grade ~18 mm sits **below** the measured range | CHANGES |
| 119 | 107 | The retention coefficient's real basis: at the dome net vapor loss is small. Sublimation −2.22, deposition +1.37 kg m⁻² a⁻¹ (2008–13); or 2.34 and 0.87 mm w.e. a⁻¹, net about 5.7% of input (2026 preprint). The spine's 20 → 18 implies 10% lost | search 7 summaries of both studies; fetch 7 (preprint landing, no figures) | UNVERIFIED (figures from summaries; both papers' pages refused or too large) | REQ-6 ADDS a basis | CHANGES (provisional) |
| 120 | 107 | Snow density: the dome's surface snow is below 0.2 g cm⁻³ (2005). Computed check: 22.9 kg m⁻² a⁻¹ makes 7.6 cm a⁻¹ (fetch 6), about 0.30 g cm⁻³ over the measured layer | fetch 5; fetch 6 (computed) | ONE SOURCE (direct); the check is computed | REQ-6 answered in part; SP-1's "depth cannot be computed" now can: about 6–11 cm of snow a year | CHANGES |
| 121 | 108 | The READER table runs 2005–2026 (2026 partial; table produced 01-Dec-2026). My recomputation of its 2005–2025 monthly means reproduces entry 8 L15 exactly (−34.9 … −35.7), so the normal is **21 years, 2005–2025**; "1991–2025" is wrong. The AWS was installed January 2005 | fetches 1–2 (computed); fetch 3 | VERIFIED (data plus install date) | spine RF-4, Q-16 SUPPORT | CHANGES |
| 122 | 108 | The record is not uniform: computed annual means are −50.2 °C (2005–11) and −55.9 °C (2012–25); no source opened explains the drop. A sensor sinking toward the snow as the surface rises would read colder (findings 110, 114), but that is a reading only | fetches 1–2 (computed); search 29 found nothing | data ONE SOURCE; cause UNVERIFIED | spine L119 ("Mean about −54 °C") bears; RF-3 ADDS | CHANGES (a caution) |
| 123 | 109 | Satellite infrared shows snow surfaces near **−98 °C** at about 100 sites on the high plateau (winters 2004–16), in shallow basins above 3,800 m, under clear, calm, dry air held for days; about −94 ± 4 °C at 2 m. An earlier −93 °C (2013) was revised after recalibration | fetches 15, 16 | VERIFIED | contract REQ-15: **a finding to check, not a replacement**; the held figure stands | finding to check |
| 124 | 109 | The dome's AWS coldest air to date: −82.5 °C, July 2005 (page of 2018). Spine L120's "Record low −77.0 °C" is 5.5 °C warmer, and READER's coldest monthly mean is already −73.3 °C (June 2019, fetch 1–2) | fetch 19; fetches 1–2 | ONE SOURCE | spine L120 CONTRADICTS (to check at its source; not replaced in-run) | CHANGES (a caution) |

**Counts:** 24 rows, 23 findings with a standing and one dead-end row (117). VERIFIED 11 (101, 103, 104, 108, 110, 111, 112, 114,
118, 121, 123); ONE SOURCE 8 (102, 106, 113, 115, 116, 120, 122, 124); UNVERIFIED 4 (105, 107, 109, 119). Legs inside a row that stand
lower are named in the row (104's split, 122's cause). CHANGES 21; ORNAMENT 2 (105, 115).

## What it causes

*Research consequences for Step 3B and the phases; none is a phase finding.*

- **From 110, 116, 120 (the surface).** (1) About 6–11 cm of snow lands and stays each year, and any structure gathers more. (2) So what is
  set down is kept in its shape but goes under within years: the "ledger" of RF-7 is not a surface but a stack, dated by depth.
  (3) So finding an old mark means knowing its year and digging; and every surface the city must keep in use (a door, a path, an
  instrument's base) is cleared or raised without end, with the cost falling **where the city stands**, not across the dome.
- **From 113, 114, 112 (where the cold keeps).** (1) The steady cold is under the surface (−58 °C at 10 m, all year); the air at the snow
  swings about 30 °C between months, and four months average warmer than the −50 °C that limits gas loss in ice. (2) So the free store
  is dug, not set down: keeping costs one dig, then nothing. (3) And the coldest air is at the snow, so height is a small warmth
  resource and depth the keeping resource: what lives rises, what is kept sinks.
- **From 106, 107, 111 (seed).** (1) The air is dry in quantity but near saturation relative to ice. (2) So dryness for seed must be made
  and sealed, not taken from the air, and a breached packet slowly wets. (3) Seed still ages at any cold, so testing and renewal stay
  standing work (amendment rows 44, 53): the cold buys time, not permanence.
- **From 103, 104 (static).** (1) Static here is made by motion in dry air, with little help from wind. (2) The residents are safer
  moving than resting (entry 9 L87–104), so the motion that keeps them warm also charges them. (3) Handling electronics and instruments
  carries a discharge discipline (grounding); provisional on Kunlun humidity data.
- **From 108, 109 (the ground under instruments).** (1) The ice drifts centimeters a year and the surface rises; native snow is too soft
  for precision. (2) So a large fixed instrument stands on made ground (densified snow) and is re-leveled or raised over time. (3) A
  named foundation trade sits beside the instrument-keepers (amendment row 49).
- **From 101, 102 (pressure).** (1) The air is the pressure of about 4,400–4,500 m. (2) It costs a robot nothing (entry 9 L12). (3) It
  sharpens the ground of `DR-147` item 2 (the early humans' altitude deaths), with no number, date or name written.
- **From 121, 122, 124 (the record).** (1) The normal is 21 years, and its two halves differ by about 5.7 °C. (2) So the spine's flat
  figures rest on a blended record whose cold half may be partly instrumental. (3) Every phase that leans on "about −54 °C" or a
  record low leans on a figure to be checked after the run, not in it.

## Divergences, cautions and convergence

- **Kunlun need not follow:** the AWS's sensor history (finding 122) is a real instrument's, not the city's climate; the city keeps the
  spec's ~−54 °C in-run (spine L119). Human pressure-altitude figures (fetch 35) describe human bodies only. A seed bank's standards are
  a real practice, not Kunlun's archive's rule.
- **Vivid details cut:** buried and demolished stations, a statue left on the snow (search 27); the "coldest place on Earth" framing
  (fetch 15). None earns a place.
- **The operator, not used:** fetches 3, 18 and 19 name the AWS's installers and program; fetch 7's and fetch 6's authors belong to the
  real station's national program. Used only for site measurements (`DR-19`, `DR-24`); every operator, program, history and staffing
  line is NOT USED. The real station there is Kunlun Station (real-world); the name match carries nothing.
- **Other real places:** humidity was measured at a second dome (real-world, fetch 10), static at a coastal base (real-world, fetch 24),
  ice-core gas at a coring site (real-world, fetch 13): physics comparables only, never Kunlun's.
- **Convergence:** static from dry air reported at two unconnected bases for the same reason (fetches 22, 24): 2, each counting. The
  accumulation figures share one research community at the site: counted once, however many methods.
- **Scope, not contrast (entry 2 L2654):** the supersaturation finding is scoped to another dome; it is not taken to say the dome is
  the same, only that the question is open.

## Dead ends

| # | What | Died at |
|--:|---|---|
| 1 | Drift burial rates at a calm plateau site (search 6) | SOURCES |
| 2 | Seed moisture at 50% RH without a species (search 18) | QUERY |
| 3 | How long a mark persists on plateau snow (searches 20, 26) | SOURCES |
| 4 | Why the AWS record drops after 2011 (search 29) | SOURCES |
| 5 | Six unreadable or empty pages (fetches 8, 12, 20, 26, 30–32, 37) and one missing host (36) | TOOL |

## Open threads

| # | Thread | Might yield |
|--:|---|---|
| 1 | The dome AWS's RH series (AADC record, data 2005–2017) | whether the dome's air is ice-saturated like the other dome's; settles finding 107 |
| 2 | Hu et al. 2019 (second AWS, 2015–16), https://www.phys.unsw.edu.au/~mcba/pubs/hu19.pdf | sensor heights over time; finding 122's cause |
| 3 | A sensor-height correction study for the traverse AWS (search 3) | the size of the burial effect at 1 m |
| 4 | The 2025 SCAR abstract on a tower for weak snow at the dome (search 23) | foundation practice |
| 5 | The Dome A water-vapor papers (search 19) | seasonal absolute humidity |
| 6 | Das 2013 scour maps | how far from the summit scour begins |

## Documents wanted

| URL | Would answer |
|--:|---|
| https://egusphere.copernicus.org/preprints/2026/egusphere-2026-2150/egusphere-2026-2150.pdf (too large) | sublimation, deposition, density used; finding 119 |
| https://informahealthcare.com/doi/abs/10.3402/polar.v35.26133 (Ding et al. 2016) | the 2008–13 SMB components; finding 119 |
| https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13094/130945N/Evaluation-of-snow-mechanics-in-Dome-A-Antarctica-and-its/10.1117/12.3013677.full | snow strength, density target; finding 109 |
| https://www.nature.com/articles/ngeo1766 | scour-zone positions; finding 115 |
| https://pubs.rsc.org/en/content/articlehtml/2024/ea/d3ea00084b | snow charging at low temperature and wind; finding 104 |
| https://eprints.lib.hokudai.ac.jp/repo/huscap/all/45433/LTS68suppl_007.pdf | gas loss at about −53 °C; finding 112 |

## Sites that refused

informahealthcare.com (403) · pubs.rsc.org (403) · nature.com (sign-in redirect) · openpolar.no (bot block). Not worked around.

## HANDED FORWARD

| Target | Finding rows |
|---|---|
| **Step 3B** | 110, 116, 118, 119, 120 (the deposit's size in depth; RF-7 and REQ-6 re-read); 113, 114, 111, 112 (where keeping is free; amendment rows 3, 38, 120); 106, 107 (amendment row 19 re-worded); 103, 104 (amendment row 48); 108, 109 (the ground under instruments); 121, 122, 124 (READER period and the record low, for the after-run corrections, `DR-147` consequence L2101); 123 (to set beside contract REQ-15) |
| **Phase 3** | 109, 113 (made ground; dug stores); 107 (sealed dryness) |
| **Phase 4** | 110, 116 (clearing where the city stands); 103, 104 (discharge discipline) |
| **Phase 6** | 110 (the record as a stack dated by depth) |

## Questions, reserved findings and requests

**Every recommended answer is PROVISIONAL.**

- **Q-101 · The READER period.** Recommended: correct to 2005–2025 after the run (supports spine Q-16); finding 121 confirms it by recomputation.
- **Q-102 · The record's two halves (finding 122).** Recommended: keep the spec's ~−54 °C in-run; add a caution to the climate notes after
  the run; ask whether the dome's mean should be re-based.
- **Q-103 · The record low (finding 124).** Recommended: write no record low in-run beyond what the spec gives; check spine L120's source
  against −82.5 °C after the run.
- **Q-104 · Amendment row 19's archive strength.** Recommended: re-word as "dry, sealed seed keeps longer in the cold", not "the dry air
  dries seed"; hold as conditional until the dome's humidity is known.
- **Q-105 · The design-grade accumulation.** Recommended: keep ~18 mm as design-grade in-run, record that measured values run 21–24 kg m⁻²
  a⁻¹ and that the retention loss measured is about 4–6%, not 10%; write depth as about 6–11 cm of snow a year.
- **RF-101** The surface keeps form, not visibility: marks go under within years (110). **RF-102** The city's own structures make
  drift in a calm place (116). **RF-103** The free store is below the surface (113). **RF-104** Height above the snow is warmer (114).
  **RF-105** −98 °C surface figures, to check against contract REQ-15 (123). **RF-106** Static here is self-made (104).
- **REQ-101** The dome AWS's RH series. **REQ-102** The documents wanted above, through the developer. **REQ-103** Contract REQ-15's
  held figure and its line, which this list did not admit, so finding 123 can be set beside it. **REQ-104** To the orchestrator,
  procedural: a verbatim search string that carries a real-world site name shared with a location of this universe (searches 8, 12);
  kept verbatim and marked here; the graph hook fired on Read calls and was disregarded under `DR-145` item 2.

## Sheet validation

| Sheet line used | Cited source and line | Result |
|---|---|---|
| Robot sheet L23–24 (altitude nothing; cold a great deal) | cold file, cited "in full" (L21); compared at L12–14 | **MATCHES** (condensed) |
| Robot sheet L37–39 (embrittlement; lubricant failure below ~−40 °C; elastomer glass transition) | cold file, compared at L79–83 | **MATCHES** |

**Where the datasheet (entry 1) differs from a live source:** DS L8 says the research log "does not exist yet"; entry 6 L2102 cites
`Kunlun_Research_Log.md` Entry 2 (2026-11-29). The live ruling governs; the datasheet is dated. DS L12–13 ("none exists until Kunlun's
own Step 2") is superseded by entries 3 and 4.

*Note on the PROOF blocks:* no positional line carries a name this brief forbids. Entry 8's last line carries a real-world continent
adjective and the real site's name inside a URL; it is not marked EXEMPT (amendment Q-32's recommendation: real-world names need none).
The blocks follow list order.
*Field repair (Round 2, DR-117 item 2):* PROOF heading for entry 9 changed from `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` to `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/../Robot_Biology_and_Culture/Robot_Cold_Physiology.md`, the list file's line 9 exactly, re-read with Read to get it.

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
QUOTE: Log such sources as *not used*, with the reason.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: (c) many of those humans died, mostly of altitude sickness, and also of a lack of supplies and other causes;

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: Exposure is a preparation problem, the same category it is for a human — not a species-level limit.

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
QUOTE: A knock that dents at −10 °C **cracks** at −50 °C.
