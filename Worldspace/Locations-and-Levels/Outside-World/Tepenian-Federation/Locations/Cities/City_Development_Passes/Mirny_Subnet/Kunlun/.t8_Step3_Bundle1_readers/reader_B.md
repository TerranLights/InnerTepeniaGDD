# Reader B — Kunlun ULM Step 3, Stage 3A, bundle 1 (T8 Round 1)

*No STOP note: WebSearch never refused. 37 searches, 32 page fetches (rows P1–P31 and P28b; two were tool failures, logged). Items numbered from 101. Search strings are logged verbatim as the brief requires; place names inside them are search terms only, never carried into a finding.*

## 0 · Reading log
- (started 2026-12-01) brief read in full. List file read with Read: 9 entries, matching the brief's count and spans (no disagreement).
- Entry 1, datasheet Step_3.md, whole: read FIRST. wc -l 13 (Read shows a phantom 14th). First "# Kunlun — Datasheet · Step 3"; middle (7) "|---|---|---|"; last (13) "names a real deficit to aim at". Note: the datasheet is dated (it says no research log exists; entry 7 shows one does). Live source governs.
- Entry 2, runbook 2569–2661 (93 lines), one Read: first "# Step 3 — Research, aimed at"; middle (2615) "the one least like the others."; last (2661) BLANK (checked with sed: "$" only).
- Entry 3, spine, whole: wc -l 762 (Read shows 763, phantom). Read in two calls (size cap). First "# Kunlun — ULM Step 2: the spine"; middle (381) "     conditions their work needs.** On the cost-dominant"; last (762) "| SP-24 | **The EXEMPT mark on entry 10's". Rows 65–68 read.
- Entry 4, amendment, whole: wc -l 641. Read in three calls (size cap). First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (321) "| 166 | **Row 55's third term**"; last (641) "| *Slips corrected* | — |". Row 226 (my bundle) read at L462.
- Entry 5, research-log README, whole: wc -l 135. First "# Research Logs — one per location"; middle (68) BLANK (sed: "$"); last (135) "> prevent.*".
- Entry 6, rulings 2095–2121 (27 lines), one Read: first "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (2108) "| | |"; last (2121) "| **Files** | ... `DEC-1203` marked answered". Lines name nations by demonym: read as canon only; not reproduced.
- Entry 7, research log 27–64 + 591–593 (38 + 3 = 41), two Reads: first (27) "## Entry 2 · 2026-11-29 · Background"; middle (21st = L47) "**A physics point for Step 3, raised here"; last (593) "*(Carried from the measured ... research" (carries another location's name: EXEMPT).
- Entry 8, spec L173 and L258 (2 lines), two Reads: first (173) "**Re-resolved 2026-07-06:**"; middle ((2+1)//2 = 1st = L173) same; last (258) "- **Reachability — resolved" (names other locations: EXEMPT).
- Entry 9, READER climate file, whole: wc -l 17. First "# Climate Reference: Kunlun"; middle (9) "**Rebuilt:** 2026-10-21"; last (17) "_Source: BAS READER". Its L4 names the real station's operator: a coordinate only, not used.
- All 9 entries read. Research run 2026-12-01; all searches and fetches logged below in the order run.
- Process note: one fetched PDF (the managed-area plan, page row P16) came back as binary; the harness saved it to its own tool-results folder; I read pages 1–6 and 25–27 of that saved copy with Read. I created no file; no shell download was used. Calculations (great-circle distances, sun and moon geometry, satellite shadow) were run in python on numbers only, never on a file; each is marked "calc" below.

## Canon opened
| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Cities/Research_Logs/Kunlun_Research_Log.md` | 27–64, 591–593 (41) | ✅ OPENED |
| 8 | `Cities/Specs/Mirny subnet/Kunlun.md` | 173, 258 (2) | ✅ OPENED |
| 9 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED |

**Generators used:** G2 (contract L245, as spine L85 cites it: the physical site, here its sky, air, ice and radio and geomagnetic environment) · G3 (contract L246, spine L85–86: the observing purpose and the relay, spec L173) · G5 (contract L248, spine L87: the upward reach, spine row 28) · G4 (contract L247, spine L86, with `DR-147` item 2 as the amendment row 141 carries it: the early communications node). G7 is not run here (other bundles); G1 deferred (`DR-8`), not opened.

**Datasheet against live sources:** entry 1 L8 says no research log exists; entry 7 is that log (live governs; the datasheet is dated). Entry 1 holds no research finding, as it says (L12–13).

## Questions researched
| # | Question | From |
|--:|---|---|
| 101 | What the site lets the city observe (light, infrared, terahertz, radio), which bands, and whether observing by light is confined to the dark months | amendment row 226; amendment rows 18, 146; spine row 2, CF-2 |
| 102 | The polar night's twilight: how dark, how long, any daily rhythm | row 226; amendment rows 33, 123, 129; spine rows 4, 10, 57 |
| 103 | Any lunar rhythm | row 226; amendment row 123; REQ-11 |
| 104 | Clear nights | row 226; spine rows 2, 14 |
| 105 | Gusts (and wind at the site) | row 226; spine row 12 (L103 wind) |
| 106 | What the city's warmth, light, charging, emissions and leavings put into still air near the instruments, and over what distance | row 226; amendment rows 30, 50, 79, 95, 168(1) |
| 107 | Orbital interference (optical and radio) | row 226; amendment rows 45, 168(2) |
| 108 | The site's geomagnetic position (checking entry 7's recalled pole figure) | row 226; `DR-147` L2102; entry 7 L47–51 |
| 109 | The site's radio position: what "positioning for radio" could rest on (HF across the polar cap; line of sight from the dome; the geostationary horizon; polar-orbit links; dry, thin, stable air; a radio-quiet site) | row 226; entry 7 L51–57; spec L173; `DR-147` item 2(a) |
| 110 | Whether the three nearest comms posts form a chain toward the dome | entry 7 L42–44, L57–58 |

## Search log
| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| S101 | Dome A geomagnetic latitude corrected geomagnetic coordinates | 108 | Calculators and another dome's corrected coordinates; no value for this site. Not used | SOURCES |
| S102 | south geomagnetic pole position 2025 IGRF-14 dipole pole latitude longitude | 108 | NOAA page with WMM2025 pole: used (P2) | — |
| S103 | Dome A site testing astronomy cloud cover clear sky fraction winter | 104 | Cloud-camera papers: used (P1) | — |
| S104 | Dome A summit coordinates elevation 4093 m 80°22' S 77°21' E highest ice feature | 108, 109 | Summit survey paper (P3), agency AWS page (P8) | — |
| S105 | Kunlun Cloud and Aurora Monitor aurora Dome A auroral oval geomagnetic latitude polar cap | 108 | The site review (P4–P7); airglow papers not opened | — |
| S106 | Dome A free atmosphere seeing boundary layer height turbulent layer 14 m KunLun station | 106 | Seeing and boundary-layer papers: used through P6, P13, P14 | — |
| S107 | Kunlun station Dome A magnetometer "geomagnetic latitude" polar cap ionosphere | 108 | Magnetometer-chain review (operator program): not used, GPS law; no latitude for the site | SOURCES |
| S108 | polar cap absorption HF radio blackout riometer duration days solar proton event high latitude | 109 | Space-weather pages: used (P18) | — |
| S109 | geostationary satellite visibility limit latitude 81 degrees elevation angle polar station communications | 109 | Limit ~81°: used through P31 | — |
| S110 | Eagle automatic weather station 76.42 S 77.03 E elevation Lambert Glacier basin LGB35 LGB46 AWS | 110 | AWS metadata: used (P9) | — |
| S111 | LGB46 automatic weather station latitude longitude elevation AADC | 110 | AWS list: used (P10) | — |
| S112 | radio horizon formula 4/3 earth radius d = 4.12 sqrt(h) km line of sight VHF UHF | 109 | Formula pages (summary only, not opened); used for calc only, marked | — |
| S113 | Antarctic plateau radio quiet site RFI measurement low frequency radio astronomy Dome A or Dome C electromagnetic quiet | 109, 107 | Inland RFI measurement paper: used (P11) | — |
| S114 | Dome A ionosphere low frequency radio astronomy below 30 MHz polar night ionospheric cutoff | 109 | General low-frequency papers; nothing site-specific | SOURCES |
| S115 | satellite constellation trails impact astronomy high latitude sites sunlit satellites all night summer polar | 107 | Mid-latitude modeling, an observatory announcement (summary only, not opened) | — |
| S116 | Dome A satellite trails AST3 images Starlink Antarctica telescope | 107 | Survey papers, no trail statistics | SOURCES |
| S117 | Starlink polar coverage Antarctica stations laser links McMurdo South Pole 2023 2024 polar orbit shells | 109 | News on coastal-station service (summary only); not used (another location's station; operator material) | — |
| S118 | Iridium constellation 86.4 degree inclination polar coverage satellites converge over poles | 109 | Used through P29 | — |
| S119 | polar orbiting satellite ground station high latitude contact every orbit passes per day 14 orbits Svalbard Troll advantage | 109 | Used through P28 | — |
| S120 | moon at the South Pole polar night circumpolar two weeks above horizon full moon winter high latitude observing | 103 | Station blogs (vivid; cut); no figure | QUERY |
| S121 | Dome A sky brightness moon contribution polar night observing time Sun elevation -13 degrees CSTAR | 101, 102, 103 | i-band paper (P22) and infrared paper (P21, P23): used | — |
| S122 | "at the poles" moon "two weeks" above horizon each month lunar standstill declination | 103 | Lunar standstill page (summary): used, marked | — |
| S123 | Dome A wind speed gusts maximum winter KLAWS 2011 2015 surface wind statistics | 105 | Mean winds (P13, P14); no gusts | SOURCES (gusts) |
| S124 | station combustion emissions black carbon snow contamination distance downwind km inland Antarctic station footprint | 106 | Snow black-carbon paper: used (P15) | — |
| S125 | surface inversion traps station exhaust plume ice fog polar station winter stable boundary layer pollution accumulation | 106 | Ice-fog pages: used (P26, P27) | — |
| S126 | Dome A maximum wind speed recorded m/s Kunlun AWS gust | 105 | Near-duplicate of S123; network paper (P12) | SOURCES (gusts) |
| S127 | South Pole Dark Sector quiet sector clean air sector radio quiet light restrictions distance policy | 106 | Managed-area plan: used (P16) | — |
| S128 | polar cap ionosphere HF communication problems geomagnetic latitude above 80 polar cap patches scintillation GNSS satellite communication | 109 | Patch and scintillation abstracts (summary only); open thread | — |
| S129 | radio telescopes observe during daytime unlike optical sunlight does not prevent radio astronomy | 101 | Summary only (the sun as daytime interferer); marked UNVERIFIED | — |
| S130 | Dome A terahertz telescope DATE5 submillimeter observing season summer winter PWV 0.1 mm transmission 350 micron 200 micron window | 101 | THz windows paper (P24); "year-round below 1 THz" seen in summary only | — |
| S131 | station heat plume thermal turbulence telescope seeing degradation buildings nearby polar plateau distance upwind siting | 106 | Another dome's building-heat note (summary only); no siting distance | SOURCES (distance rule) |
| S132 | optical ground station laser communication satellite Antarctica plateau site cloud free high latitude polar orbit downlink | 109 | Optical-relay talk: used (P25) | — |
| S133 | atmospheric attenuation Ka band W band satellite link water vapor dry high altitude site lower attenuation | 109 | Summary only (22 GHz line; oxygen at altitude); marked UNVERIFIED | — |
| S134 | polar night types civil polar night nautical polar night astronomical polar night latitude twilight at noon | 102 | Summary only; classification used as background, calc governs | — |
| S135 | solar declination dates 15.6 degrees 21.6 degrees May August sun declination table | 102 | No table returned; dates computed instead (calc) | QUERY |
| S136 | Starlink unintended electromagnetic radiation LOFAR 110-188 MHz radio astronomy interference study 2023 | 107 | Used (P30) | — |
| S137 | satellite streaks wide-field survey polar site fraction of images affected high latitude telescope polar night LEO illumination geometry | 107 | Twilight-image paper (P28b); a claimed polar dearth of satellites not traced to an opened source | SOURCES (polar figure) |

**Pages fetched** (P = page; CHANGES / ORNAMENT / NOT USED):
| P | URL | What it gave | Use |
|--:|---|---|---|
| P1 | https://arxiv.org/abs/2010.03143 | Cloud and aurora camera, 2017 (MNRAS 501, 3614, 2021): night cloud-free 83%; aurora in frame ~45% | CHANGES (F104, F102) |
| P2 | https://www.ncei.noaa.gov/products/wandering-geomagnetic-poles | Geomagnetic south pole 2025.0: 107.24°E, 80.85°S geodetic (WMM2025); dip pole 63.851°S 135.078°E; page undated | CHANGES (F108) |
| P3 | https://www.cambridge.org/core/product/6186490C70136AC710650953D3D33336/core-reader | Summit 80°22'01.6"S 77°22'22.9"E, 4,092.5 m; 2.7 m relief over ~60 km²; slope <0.08% (J. Glaciol. 53(180), 2007) | CHANGES (F110) |
| P4 | https://arxiv.org/abs/2010.04972 | Abstract only | NOT USED (no figures) |
| P5 | https://arxiv.org/pdf/2010.04972 | Fetch failed: size limit | NOT USED — TOOL |
| P6 | https://ar5iv.labs.arxiv.org/html/2010.04972 | Site review (RAA 20, 168, 2020), part 1: dark hours by sun angle; PWV; boundary layer; inversion; seeing; Iridium link; exhaust and site separation | CHANGES (F101, F106, F109) |
| P7 | same, offset 100000 | Part 2: sky brightness; aurora ~6° from the pole; THz; band and season conclusions | CHANGES (F101, F102) |
| P8 | https://www.antarctica.gov.au/about-antarctica/weather-and-climate/weather/automatic-weather-stations/dome-a-details/ | 80°22'S 77°22'E, 4,093 m; ridge ~60 km × 10 km; winter anemometers fail; page dated 20 July 2005. Its collaboration and program lines: NOT USED (operator history) | CHANGES (F105, F110) |
| P9 | https://data.aad.gov.au/metadata/records/AWS_Eagle_2005_2017 | Nearest post: "en route" to the dome; elevation given as 2,834 and 2,824 m (inconsistent); revised 2025-10-30 | ORNAMENT |
| P10 | https://data.aad.gov.au/metadata/records/antarctic_aws | Positions, elevations, dates of the three posts and the dome AWS; revised 2026-05-28 | CHANGES (F110) |
| P11 | https://arxiv.org/html/2510.07198v1 | Inland RFI measured (2025-10-08): little RFI 30–400 MHz; major below 30 MHz; satellites at 137 and 145 MHz; 100 m ice absorbs | CHANGES (F111) |
| P12 | https://essd.copernicus.org/articles/14/5019/2022/ | AWS network paper (15 Nov 2022): no prevailing wind direction over 16 years at the dome; cup anemometers froze in winter; inversion persistent all day; data relayed by satellite in near real time; dome annual mean −50.4 °C | CHANGES (F105, F109) |
| P13 | https://arxiv.org/abs/1810.05499 | 2015/2016 mean winds 4.2 / 3.8 m/s at 4 m; telescopes ≥8 m above the ice | CHANGES (F105) |
| P14 | https://ar5iv.labs.arxiv.org/html/1408.0279 | 2011: 4 m mean 1.5 m/s; calm mostly in polar night; inversion >70% of time, lasting >25 h ~40% | CHANGES (F105, F106) |
| P15 | https://www.frontiersin.org/articles/10.3389/feart.2019.00049 | Station soot in snow falls off within ~1 to a few km (2 Apr 2019) | CHANGES (F107) |
| P16 | https://www.env.go.jp/earth/nankyoku/kankyohogo/database/jyouyaku/asma/asma_pdf_en/ASMA05_en.pdf | Managed-area plan for a station at the geographic pole (real-world), Measure 8 (2017): pollutants travel hundreds of km; 150 km upwind clean-air sector; 20 km dark sector restricting light and EMI; telescopes placed in it. Fetch returned binary; read through the harness-saved copy | CHANGES (F107, F112) |
| P17 | https://ar5iv.labs.arxiv.org/html/0905.4156 | Site comparison (2009): dome at geomagnetic latitude −84.9° (2010 values), within ~6° of the pole, outside the auroral oval (60–75°); night cloud 23.1% May–Oct; PWV medians | CHANGES (F102, F104, F108) |
| P18 | https://sws.bom.gov.au/HF_Systems/6/3 | Polar cap absorption: protons ionize the D-layer; HF blackout on transpolar circuits; can last several days | CHANGES (F113) |
| P19 | https://www.swpc.noaa.gov/noaa-scales-explanation | Redirect, not followed automatically | NOT USED — TOOL |
| P20 | https://www.spaceweather.gov/noaa-scales-explanation | S-scale HF effects in polar regions and their frequency per solar cycle | CHANGES (F113) |
| P21 | https://arxiv.org/abs/2607.01923 | J/H sky from polar day to polar night (2 Jul 2026): twilight–night at sun −9.3° (J), −7.4° (H); daytime 5.2 / 2.9 mag arcsec⁻² | CHANGES (F101) |
| P22 | https://arxiv.org/abs/1001.4951 | i-band: moonless median 20.5; all moon phases ~19.8 (0.7 mag brighter); strong aurora ~2% of images (small field) | CHANGES (F103) |
| P23 | https://arxiv.org/html/2607.01923 | Polar night begins 15 April (sun above 0° until then); moon's maximum elevation ~39°; moonlight negligible at zenith in J/H | CHANGES (F102, F103) |
| P24 | https://arxiv.org/abs/1609.06015 | THz/far-IR windows across 20–350 µm measured at the site (20 Sep 2016) | ORNAMENT (supports F101) |
| P25 | https://events.icecube.wisc.edu/event/172/contributions/9524 | Optical data-relay talk (SCAR AAA, 19–21 Sep 2023): the polar regions have favorable orbital dynamics for satellites in polar orbits | CHANGES (F109, second source) |
| P26 | https://www.gi.alaska.edu/alaska-science-forum/ice-fog | Ice fog from exhaust and smokestack vapor; −40 °C in clean air, up to −20 °C in dirty air; inversions trap it (24 Jul 1981) | CHANGES (F107) |
| P27 | https://www.uaf.edu/news/archives/2024/ice-fog-not-often-a-part-of-northern-life.php | Ice fog's threshold about −30 °F; human sources of vapor (15 Feb 2024) | CHANGES (F107, second source) |
| P28 | https://en.wikipedia.org/wiki/Svalbard_Satellite_Station | A ~78° station sees every polar-orbiting satellite above 500 km on every revolution | CHANGES (F109) |
| P28b | https://arxiv.org/abs/2201.05343 | Twilight survey images most affected by trails (18% in Aug 2021) | ORNAMENT (F114) |
| P29 | https://en.wikipedia.org/wiki/Iridium_satellite_constellation | 86.4° inclination, ~781 km, six planes; "excellent … coverage especially at the North and South poles" | CHANGES (F109) |
| P30 | https://arxiv.org/abs/2307.02316 | Unintended emission 110–188 MHz from 47 of 68 constellation satellites; outside regulation (5 Jul 2023) | CHANGES (F114) |
| P31 | https://en.wikipedia.org/wiki/Geostationary_orbit | Above about 81° latitude geostationary satellites are below the horizon | CHANGES (F110) |

## Findings
*Standing: VERIFIED = two independent sources; ONE SOURCE; UNVERIFIED. "calc" = my own arithmetic on sourced inputs, never a source by itself. Site = Dome A (real-world); the real station (real-world) stands ~7 km from the summit (entry 9 L5).*

| # | Q | Finding | Source(s) | Standing | Bears on | Use |
|--:|---|---|---|---|---|---|
| F101 | 101 | **Each kind of observing has its own season.** Optical: the site's sky is dark once the sun is below about −13° (not −18°); sun below −13° gives 2,605 h a year and only **32 continuous days**; below −18° gives 1,677 h and **no continuous dark at all**; below −10°, 3,112 h and 68 continuous days. Near-infrared (J, H): night falls at sun −9.3° and −7.4°, so infrared gets more dark hours than optical; daytime J/H sky (5.2 / 2.9 mag arcsec⁻²) is ten magnitudes brighter than night (15.3 / 13.4). Terahertz and far-infrared: windows measured across 20–350 µm; best in winter (April–September) because the air is driest then (median PWV 0.16 mm winter, 0.19 mm annual), not because it is dark. Daytime work on the sun and bright stars continues | P6, P7 (site review, RAA 2020); P21, P23 (2026); P24 (2016); P17 (PWV) | VERIFIED (optical dark threshold: site review + the i-band paper's modeling, P22; THz windows: P7 + P24) | Spine row 2 (L129: "the dark season gives it continuously") **CONTRADICTS** for astronomical dark: continuous dark sky is ~32 days, not the polar night's ~131; CF-2 **NARROWS** (the inverted year holds strictly for optical; for THz it holds by dryness; for infrared it is wider); amendment row 18 **NARROWS** (not "light only": THz also prefers winter); row 226 **ADDS** the bands | CHANGES |
| F102 | 102 | **The polar night is mostly twilight, with a daily swell at noon.** Polar night begins 15 April (sun's center below the horizon all day). Calc: at the summit the sun's highest point is 9.6° − its declination; it stays above −6° at noon (civil twilight at midday) until ~4 May and again from ~9 Aug; between −6° and −12° until ~30 May and from ~14 Jul; at midwinter the noon sun reaches −13.8° and the midnight sun −33.1°. So only ~46 days (≈30 May–14 Jul) lack even a nautical glow at noon, and the sky still brightens and darkens once a day throughout | P23; P6 (32 continuous days below −13°, consistent); calc; S134 classification (summary only) | VERIFIED (P23 + P6 consistent with calc) | Spine row 4 ("for most of the year the sky sets no rhythm at all") **CONTRADICTS in part**: there are no sunrises, but there is a daily light rhythm through most of the polar night; amendment rows 33, 123 **NARROW**; amendment row 129 (G4 #101's twilight narrowing, held for Step 3) **SUPPORTS**; spine row 57's address (nowhere at all, latitude) stands for the sunrise only | CHANGES |
| F103 | 103 | **A two-week moon, low in the sky.** At the poles the moon is above the horizon about two weeks each month; at the site its highest point is ~39° (P23; calc 38.2° at a major standstill, ~28° at a minor one, the declination limits swinging over ~18.6 years). The moon brightens the sky: all-phase median i-band 19.8 against 20.5 moonless (0.7 mag); in J/H at the zenith its effect is negligible | P23; P22; lunar standstill page (S122, summary only); calc | VERIFIED (P23 + calc; P22 for brightening) | Amendment row 123 and REQ-11 ("whether a non-solar sky rhythm (the moon) runs through the polar night"): **ANSWERED: yes**, a monthly one; spine row 4 **NARROWS** further | CHANGES |
| F104 | 104 | **Clear nights are the rule.** Night sky cloud-free 83% of the time (camera, 2017; highest in May–July, the longest nights); satellite estimate of night cloud 23.1% May–October (2002–2006), so ~77% clear by another method | P1, P7; P17 | VERIFIED | Spine rows 2, 14, CF-2 **SUPPORT** | ORNAMENT |
| F105 | 105 | **Still, directionless, and its gusts unmeasured.** Mean wind at 4 m: 1.5 m/s (2011; half the time below 1.5, seldom 4 m/s; medians 2.0 m/s at 9 m, 2.4 m/s at 14.5 m); 4.2 and 3.8 m/s (2015, 2016): large year-to-year variation. Calm came mostly in the polar night. **Sixteen years show no prevailing wind direction** at the dome. Winter wind is missing because cup anemometers freeze. **No source gives gusts or maxima** | P14; P13; P12; P8 | VERIFIED (means; freezing anemometers: P8 + P12); gusts: DEAD END | Spine L103 ("3–5 m/s", via row 12) **NARROWS** (1.5–4.2 at 4 m by year); amendment row 226 "gusts" **unanswered, source-death**; RF-8 (wind as power) is the supply bundle's | CHANGES (no prevailing direction) |
| F106 | 106 | **The air near the surface is a shallow, persistent lid.** Inversion present >70% of the time at every height, up to 95% at 6 m; when present it lasts over 25 h about 40% of the time; median temperature difference 12 m − 2 m 6.9 °C; strongest in May; present at every hour of the day. Turbulent boundary layer median 13.9 m (2009, interquartile 9.7–19.7 m); above it, median seeing 0.31″; telescopes should stand at least 8 m above the ice. (A 2009 model predicted >30 m; the measurement governs) | P14; P12; P6; P13; P17 | VERIFIED | Amendment rows 30, 50, 79 and conflict 168(1) **ADD** a mechanism: what the city emits near the surface stays in a lid ~14 m deep and is not stirred away | CHANGES |
| F107 | 106 | **How far a settlement's emissions reach, at real sites.** Exhaust and vibration: the site's instrument power module keeps its engines ~50 m from the instruments; the astronomy site was set ~150 m, then ~240–250 m, from the real station "to avoid contamination"; heat inside instruments spoiled their own images; frost on optics is the worst contaminant. Soot in snow: falls off within ~1 to a few km of a small station. Air chemistry: pollutants "can travel hundreds of kilometers," so a station at the geographic pole (real-world) keeps a 150 km upwind clean-air sector. **Ice fog**: water vapor from exhaust, smokestacks and urban sources freezes into ice fog at about −30 °F (≈ −34 °C), at −40 °C in clean air, and is held down by inversions; every monthly mean at the site is −34.9 °C or colder (entry 9 L15) | P6; P15; P16; P26; P27; entry 9 | VERIFIED (distance scales: P6 + P15 + P16; ice fog: P26 + P27) | Amendment rows 50, 79, 95, 168(1) **ADD** distance scales; spine row 6 (no moisture) **ADDS a conditional**: if the city releases water vapor, the site's cold makes ice fog likely in every month; no admitted line says it does (REQ-103) | CHANGES |
| F108 | 108 | **The site sits deep in the polar cap.** Calc: the summit (P3) lies 4.8° of arc from the WMM2025 geomagnetic south pole (P2): dipole geomagnetic latitude ≈ −85.2°. Independent statements: −84.9° (2010 values), within ~6° of the pole (P17); "about 6°" (P7). The site is poleward of the auroral oval (oval at 60–75°, P17; a ring 10–20° from the pole, P7). (The dip pole lies ~22° away, calc on P2) | P2, P3, P7, P17; calc | VERIFIED | Entry 7 L49–51's recalled "about 5°, about −85°" **SUPPORTED** with sources; `DR-147` L2102's physics point answered on position | CHANGES (a recalled figure becomes a sourced one) |
| F109 | 109 | **Upward is where the site's radio advantage lies.** A station at ~78° sees every polar-orbiting satellite above 500 km on every revolution (P28); the polar regions have favorable orbital dynamics for the growing number of satellites in polar orbits (P25); a near-polar constellation (86.4°, ~781 km) covers both poles (P29); at the site itself, data already go out by such a constellation (hundreds of MB a month, P6) and the weather stations relay hourly data by satellite (P12). The air for such links is the driest measured (F101's PWV) and cloud-free most nights (F104) | P28, P25, P29, P6, P12 | VERIFIED | Spec L173 (relay to orbital structures through "thin, stable atmosphere") **SUPPORTS**, with "dry and clear" the measurable part and "thin" unquantified; entry 7 L54–57's upward-link candidate **SUPPORTED**; `DR-147` item 2(a)'s "positioning for radio" gains its physical ground (Q-101) | CHANGES |
| F110 | 109, 110 | **No reach across the plateau, and no chain.** The summit is a very flat rise (2.7 m relief over ~60 km²; slope <0.08%) at one end of a ridge ~60 km × 10 km. The three nearest posts (P10): 76°25'S 77°02'E, 2,824 m (operating from 2005); 76°03'S 65°00'E, 2,342 m (1993–2008); 75°51'S 71°30'E, 2,352 m (1994–1997). Calc: 439, 555 and 519 km from the dome AWS; at those ranges the earth's curvature (with the usual 4/3 refraction factor) drops 11–18 km, against a height difference of only 1.26–1.74 km, so none is in line of sight; the posts are 160–320 km apart from one another, spread across ~35° of bearing, not strung toward the dome; two of the three are closed. A 30 m mast on the dome reaches ~23 km. Geostationary satellites are below the horizon above about 81° (P31); calc: at 80.37°S the best possible elevation is ~0.9°, geometric | P3, P8, P10, P31; calc (S112 formula, summary only) | VERIFIED inputs; the line-of-sight geometry is calc (UNVERIFIED as a sourced statement) | Entry 7 L53–55's line-of-sight candidate **CONTRADICTED**; L57–58's chain question **answered: no chain**; L56–57's geostationary horizon **SUPPORTED** (Q-104) | CHANGES |
| F111 | 109, 107 | **Quiet from 30 to 400 MHz, loud below 30.** Measured on the inland route ~1,050 km from the coast (not at the dome), 2 km from a camp: little RFI at 30–400 MHz; major interference below 30 MHz; the camp itself made RFI; satellite transmissions at 137 and 145 MHz. Ice over 100 m thick absorbs transmitted waves; no layering inland | P11 | ONE SOURCE (and not at the site) | Entry 7 L55–56's radio-quiet candidate **SUPPORTED conditionally**; amendment row 106 (sited for absence of radio disturbance) **SUPPORTS** | CHANGES |
| F112 | 106, 107 | **A real dark-and-quiet regime, as a form.** The geographic-pole plan (real-world) keeps a 20 km dark sector "to preserve the conditions of low light pollution and low electromagnetic interference," places light- and EMI-sensitive telescopes there, asks for compatibility assessments of any emitter, and asks aircraft crossing it to cut radio emissions | P16 | ONE SOURCE (a form only, never a rule for Kunlun) | Amendment rows 50, 95 and Phase 7's forms **ADD** a real comparable | ORNAMENT (form) |
| F113 | 109 | **HF from inside the cap is the most exposed path.** Solar protons ionize the polar D-layer; polar cap absorption blacks out transpolar HF and can last several days, usually after a major flare (P18). Per solar cycle: ~50 events with minor polar HF impact, ~25 moderate, ~10 degrading polar HF, ~3 blacking it out, fewer than 1 that can black it out completely (P20). At −85° the site lies inside every such event's footprint | P18, P20; F108 | VERIFIED | Entry 7 L47–52 (HF results put polar nodes inside the cap) **SUPPORTED**: the node's value did not come from HF skywave | CHANGES |
| F114 | 107 | **Orbital interference, both kinds.** Radio: constellation satellites leak unintended emission at 110–188 MHz, outside current regulation (P30); satellite transmissions are seen inland at 137 and 145 MHz (P11). Optical: survey images taken in twilight are the most streaked (18% in Aug 2021, P28b). Calc: at midwinter a satellite at 550 km over the summit is sunlit about half of each day, one at 1,200 km about 91%; in early May and early August, 82% and 100%. The shallow-twilight polar night (F102) is the regime in which low satellites stay lit | P30, P11, P28b; calc | VERIFIED (radio: P30 + P11); sunlit fractions UNVERIFIED (calc only) | Amendment rows 45, 168(2) **ADD** a mechanism (F109's polar convergence brings every polar-orbit pass over the site's sky) | CHANGES |
| F115 | 102 | **Polar night dates differ by definition.** P23 gives 15 April (sun above 0° until then); calc gives ~16 Apr–26 Aug for the sun's center, ~18 Apr–24 Aug for the upper limb with refraction; the spine's "~Apr 18 → Aug 26" (L121) mixes the two | P23; calc | ONE SOURCE + calc | Spine L121 **NARROWS** (a definition, not a fact in dispute) | ORNAMENT |
| F116 | 101 | **The sun is a daytime radio interferer**, though radio telescopes can observe by day | S129 (summary only, not opened) | UNVERIFIED | Amendment row 18 bears | ORNAMENT |
| F117 | 109 | **Dry air removes water-vapor loss for links (the 22 GHz line); at high altitude oxygen may dominate at 40–75 GHz** | S133 (summary only, not opened) | UNVERIFIED | Spec L173's "thin" | ORNAMENT |
| F118 | 102 | **Aurora is a light the polar night does have.** In 2017–18 the sky was aurora-free 55.3% of the time; 12.8% contaminated near the horizon, 22.9% higher up, 9% across the whole sky; main lines green 557.7 nm and violet 391.4/427.8 nm; frequency follows the solar cycle | P7; P1 | VERIFIED (P1 + P7, same data set's two reports: counted once as a data set) | Spine row 4 ("no ambient light") **NARROWS** with F102, F103 | CHANGES |
| F119 | — | **A second annual mean for the dome.** The AWS network paper gives −50.4 °C (2005–2020) against entry 9 L8's −53.9 °C | P12; entry 9 L8 | ONE SOURCE | Spine row 68 (READER period, RF-4): for the bundle holding it | ORNAMENT here |

**Counts (19 findings):** VERIFIED 13 (F101–F110, F113, F114 for its radio half, F118) · ONE SOURCE 4 (F111, F112, F115, F119) · UNVERIFIED 2 (F116, F117). CHANGES 13 (F101, F102, F103, F105, F106, F107, F108, F109, F110, F111, F113, F114, F118) · ORNAMENT 6 (F104, F112, F115, F116, F117, F119).

## What it causes
*Research consequences for Step 3B and the phases; none is a phase finding.*

- **R101 (F108, F113, F110, F109) — the node looked up, not across.** (1) From inside the polar cap HF skywave is the path most often cut, for days at a time, and the flat dome gives no line of sight to anything on the plateau; geostationary satellites sit on the horizon. (2) So whatever made the site worth a communications node rests on what it offers upward: polar orbits over it on every pass, the driest, clearest air measured, and a quiet band from 30 to 400 MHz. (3) So the early node and the later relay to orbital structures (spec L173) are one function across time, and "the extreme high altitude" in `DR-147` item 2(a) is best read as a clean upward path, not reach (Q-101). And: contact by polar orbit comes in passes, so "keeping contact" is a schedule of passes unless a constellation keeps one in view (for the relay-form bundle, amendment row 227; spine REQ-9, Q-6).
- **R102 (F110) — the posts were not the node's links.** (1) The three nearest posts are out of line of sight, spread, and mostly closed. (2) So the early humans' communications at the site did not run by a line-of-sight chain through them. (3) Any supply or contact the early node had with the coast went by satellite or by traverse, not by relay posts (for the supply bundle; nothing about the early humans is written beyond `DR-147` to `DR-149`).
- **R103 (F101, F102, F103, F118) — the dark season is plural and has a rhythm.** (1) Unbroken astronomical dark is ~32 days around midwinter; the rest of the polar night has a daily noon glow, a two-week moon and aurora about half the time. (2) So the observing calendar differs by instrument: optical in a short core, infrared in a wider one, THz all winter by dryness, radio at any hour. (3) So CF-2's "the best observing season is the costliest" holds most sharply in that midwinter core, and the made night (spine row 10) has a sky-given swell to lean on in the shoulder weeks but not at midwinter.
- **R104 (F105, F106, F107) — no upwind to hide behind.** (1) Emissions stay in a ~14 m lid and the wind has no prevailing direction. (2) So the city cannot do what the real comparable does, put its instruments upwind; separation must be by distance in every direction, or by holding emissions at the source. (3) Real scales run from tens of meters (exhaust, heat) through ~1–few km (soot in snow) to 20 km (dark sector) and 150 km (air chemistry), all at stations of crews, never a city (scale caution): the axis's "what lies still is kept" applies to the city's own exhaust too, which stays where it is made (amendment rows 30, 50, 79, 168(1)).
- **R105 (F107) — ice fog is the visible form of the city's warmth, if it releases vapor.** (1) Every month is at or below the ice-fog threshold. (2) Any water vapor the city puts out freezes in place under the lid. (3) It would fog the near sky and frost the optics, the site's worst contaminant: a link between the city's warmth and its first purpose's cost (conditional on REQ-103).
- **R106 (F109, F114, F111) — the same sky serves the relay and spoils the record.** (1) Polar orbits converge over the site. (2) The satellites the relay talks to are the ones that streak twilight images and leak at 110–188 MHz. (3) Amendment row 45's relay-against-observatory conflict gains a physical mechanism; still conditional on the relay's form and bands.

## Divergences, cautions and convergence
- **Kunlun need not follow:** the real station's data link (a capped satellite plan) is a station's arrangement, not a city's; the comparable's sectors and approval process are another program's governance, usable only as forms in Phase 7; the real posts' closures are real-world history, never Kunlun's.
- **Cut, vivid but unearned:** moon halos and supermoon outdoor work (S120, station blogs); aurora as spectacle; the record-low temperature on P8.
- **Not used (operator, program or history; `DR-19`, `DR-24`):** P8's collaboration and installation-history lines; S107's magnetometer-chain review (a program description); P6's traverse logistics and fuel history; P12's coastal-station trend; S117's news on service to stations elsewhere.
- **Scale:** every distance and practice above comes from crews of a few to hundreds; a city of 148,497 is far larger; mechanisms only (amendment row 220).
- **Robot, not human:** nothing here gives a robot temperature, rate or mechanism; ice fog concerns vapor, never a body.
- **Convergence (`DR-141` item 3):** (a) *polar ground sites for polar orbits, for the same reason (every pass is visible):* P28's station and P25's study; P25 cites existing polar ground stations as its premise, so a shared root is possible: **count once**. (b) *keeping exhaust, heat, light and EMI off instruments:* the site's own separation (P6) and the geographic pole's dark sector (P16); the site-testing teams overlap across plateau sites, so this may be one diffused practice: **count once until checked** (as amendment row 105's caution). (c) *ice fog from human vapor in deep cold:* one physical cause at two places (P26, P27 describe the same city): **one root, not a practice convergence.**

## Dead ends
| # | What | Died at |
|--:|---|---|
| D101 | Gusts or maximum wind at the dome (S123, S126): winter anemometers freeze; no extremes published in what was found | SOURCES |
| D102 | Corrected (field-line traced) geomagnetic coordinates for the site (S101); dipole value used | SOURCES |
| D103 | Satellite-trail statistics from the site's telescopes (S116) | SOURCES |
| D104 | An RFI survey at the dome itself (S113); the measurement is ~2° of latitude coastward | SOURCES |
| D105 | Ionospheric cutoff or foF2 at the site (S114) | SOURCES |
| D106 | The site review as PDF (P5): fetch size limit; recovered through ar5iv | TOOL |
| D107 | Space-weather scales URL redirect (P19); followed at P20 | TOOL |
| D108 | A declination table for the twilight dates (S135); computed instead | QUERY |
| D109 | A siting distance rule for building heat near telescopes (S131) | SOURCES |
| D110 | A moon figure from station blogs (S120) | QUERY |
| D111 | A measured polar figure for constellation density overhead (S137); the claimed polar dearth was not traced to an opened source | SOURCES |

## Open threads
| # | Thread | What it might yield |
|--:|---|---|
| O101 | OMNIWeb or AACGM-v2 calculator for the summit at 4 km (https://omniweb.gsfc.nasa.gov/vitmo/cgm.html) | A corrected geomagnetic latitude and where the dayside cusp falls relative to the site |
| O102 | The AWS network paper's Table 1 and raw hourly data (P12) | Any winter wind or gust from heated sensors; station positions in the dome region |
| O103 | Constellation density over the poles: polar shells against inclined shells (S137) | Whether the site's sky carries more or fewer satellites than mid-latitudes; bears on F114 |
| O104 | Polar cap patches and GNSS scintillation (S128) | Whether satellite positioning and links at the site fade in patches |
| O105 | The "year-round below 1 THz" claim (S130, summary only) | Whether sub-THz work has no season at all |
| O106 | The other dome's building-heat note ("tens of kilowatts", S131) | A measured heat-to-turbulence scale for a plateau building |
| O107 | A mid-latitude modeling paper and an observatory note on all-night satellite illumination in summer (S115) | A sourced check on F114's calc |
| O108 | Highly elliptical orbits as an upward path at high latitude (P31 mentions them) | A second upward-link form for the relay bundle |
| O109 | The full cloud-camera paper's monthly table (https://arxiv.org/pdf/2010.03143) | Clear fraction by month inside the polar night |
| O110 | Dip-pole distance (~22°, calc) | Whether a compass is usable for surface travel at the site |

## Documents wanted
| URL | What it would answer |
|---|---|
| https://arxiv.org/pdf/2010.04972 | The site review's full text in one piece (fetched through ar5iv instead; nothing missing is known, but figures and tables were not seen) |

## Sites that refused
None new in this task. Entry 7's carried list (L591–593) stands unchanged; not reproduced.

## HANDED FORWARD
| Target | What | Finding rows |
|---|---|---|
| **Step 3B** | The node's physical basis is upward (polar orbits, dry and clear air, a 30–400 MHz quiet band), not HF or line of sight; no post chain | F108, F109, F110, F111, F113; R101, R102 |
| **Step 3B** | For the relay-form bundle (amendment row 227): contact by polar orbit comes in passes; relay and observatory share one sky | F109, F114; R101, R106 |
| **Step 3B** | Emission physics near instruments: the lid, no prevailing wind, separation scales, ice fog (conditional) | F105, F106, F107, F112; R104, R105 |
| **Step 3B** | For the bundle holding spine row 68: a second annual mean (−50.4 °C) beside READER's; gusts a source-death | F119, F105 |
| **Phase 2** | The inverted year narrowed: optical core ~32 days; noon twilight through most of the polar night; a two-week moon; aurora; THz winter by dryness | F101, F102, F103, F118; R103 |
| **Phase 3** | Distance and emission control as built form (scales only; no layout written); the upward link as infrastructure | F107, F109; R104 |
| **Phase 5** | Relations run up to polar orbits; none across the plateau by line of sight | F109, F110 |
| **Phase 7** | Forms only: a dark-and-quiet sector, emitter assessment, reduced radio near instruments; law waits for the DCI | F112 |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)
*Every recommended answer is PROVISIONAL.*

- **Q-101 — "Extreme high altitude and positioning for radio" (`DR-147` item 2(a)): may it be read as an upward advantage (polar orbits overhead every pass, the driest and clearest air measured, a quiet band), rather than reach across the continent?** Recommended (PROVISIONAL): yes; write the node and the later relay as one upward function; write no HF or line-of-sight role.
- **Q-102 — Spine row 2's "~131 days of unbroken dark": amend to "~131 days with no sunrise; ~32 days of unbroken astronomical dark around midwinter"?** Recommended (PROVISIONAL): yes, beside the spine (not rewriting it), with CF-2 narrowed to optical observing at full strength.
- **Q-103 — Spine row 4 ("the sky sets no rhythm"): narrow to "no sunrise or sunset; a daily noon glow through most of the polar night, a two-week moon, aurora"?** Recommended (PROVISIONAL): yes; spine row 57's address stands for the sunrise only.
- **Q-104 — The three nearest posts: record that they form no chain toward the dome and are out of its line of sight?** Recommended (PROVISIONAL): yes; write no relay chain for the early node.
- **Q-105 — To the orchestrator: entry 8 L173 carries a place-derived adjective for the nation, and entry 9 L17 a continent-derived adjective in a data-set title; EXEMPT?** Recommended (PROVISIONAL): mark both EXEMPT, the conservative form (amendment Q-32).
- **RF-101 — Satellite sunlit fractions at the site (F114) are calc only**, with a simplified shadow; not adopted until O107 or O103 confirms.
- **RF-102 — Entry 7 L43–44's distances (445, 556, 523 km) differ from mine (439, 555, 519 km) by 1–6 km**, likely the reference point (the real station ~7 km from the summit, against the dome AWS); no finding turns on it.
- **RF-103 — The polar-night dates are definitional** (F115); not adopted as a correction.
- **RF-104 — Two annual means for the dome** (F119); not adopted; to the bundle holding spine row 68.
- **RF-105 — The datasheet (entry 1) is dated:** it says no research log exists (L8); one does (entry 7).
- **REQ-101 — `Locations/Towns/Open_Research_Topics.md` L33 (the ~14 dB quiet-site figure entry 7 L56 cites) and its logs**, on a later list. *Holds back:* a sourced radio-quiet figure. *Sensitivity:* low.
- **REQ-102 — A physical layout** (spine REQ-11; amendment REQ-3). *Holds back:* applying R104's distances to the city. *Sensitivity:* high.
- **REQ-103 — Whether the city releases water vapor** (combustion, humid interiors, any process). *Holds back:* R105, ice fog. *Sensitivity:* moderate.

---

*Note above the PROOF blocks: the blocks for entries 7, 8 and 9 carry positional lines with names the brief forbids (standing line 5), so they come first, each followed by its EXEMPT line; entries 1 to 6 follow, and entry 6's QUOTE is the last line of this file.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Research_Log.md
LRANGE: 27-64,591-593
LINES: 41
L1: ## Entry 2 · 2026-11-29 · Background to `DR-147` item 2 (the early communications node), for Step 3 and the Step 2 amendment
LMID: **A physics point for Step 3, raised here so it is checked rather than assumed (LAW 0-R):** the research's HF results put the
LLAST: *(Carried from the measured Casey research, handoff §2.3: CBC, all pages; gov.nu.ca. Facts sourced only there stay UNVERIFIED.)*
QUOTE: If that holds, the site's value as a communications node did not come from HF skywave across the continent; the developer's "extreme high altitude and positioning for radio and other communications" would rest on something else.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: 173,258
LINES: 2
L1: **Re-resolved 2026-07-06:** following the project's broader move away from national-identity-as-decoration (see `feedback_no_national_stereotypes`), there was no real reason for Kunlun to be artificially collapsed into one nationality. Kunlun's population (now 148,497 robots, 0 humans after the 2026-10-28 census update; the 2026-07-06 composition re-resolution itself left the total unchanged) has been rebuilt around its **actual specialist function**: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures. Its population is now drawn specifically from the 19 Tepenian nations with genuine real-world space, astronomy, or communications heritage, tiered by the depth of that heritage (see Population & Composition, above, for the full breakdown and rationale) — a specialist, self-selected population rather than a demographic accident.
LMID: **Re-resolved 2026-07-06:** following the project's broader move away from national-identity-as-decoration (see `feedback_no_national_stereotypes`), there was no real reason for Kunlun to be artificially collapsed into one nationality. Kunlun's population (now 148,497 robots, 0 humans after the 2026-10-28 census update; the 2026-07-06 composition re-resolution itself left the total unchanged) has been rebuilt around its **actual specialist function**: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures. Its population is now drawn specifically from the 19 Tepenian nations with genuine real-world space, astronomy, or communications heritage, tiered by the depth of that heritage (see Population & Composition, above, for the full breakdown and rationale) — a specialist, self-selected population rather than a demographic accident.
LLAST: - **Reachability — resolved 2026-07-06:** yes, reserved for the **Mirny DLC (DLC 7)**. The route in is via Ariun Nuur (Hwy 37 makes this the natural approach). **Primary hook:** Ariun Nuur's geneticist character (Charlene) discovers something in Lake Vostok's ancient, 15–25-million-year-isolated ecosystem significant enough that it needs to be transmitted somewhere Kunlun's comms infrastructure can reach (orbital structures) — Kunlun is the *only* Tepenian city with that capability, making the Ariun Nuur→Kunlun leg a mandatory, plot-critical journey rather than optional exploration. **Secondary, optional threads the player can pursue alongside the main hook:** (a) the "two loneliest outposts" relationship — Ariun Nuur and Kunlun are each other's only realistic neighbor on Hwy 37, and may have an established informal bond (courier, supply tradition, or a specific relationship between named people at each site) worth developing as ambient world-texture; (b) a possible scientific echo between Lake Vostok's ancient ecosystem and Kunlun's centuries of undisturbed astronomical data — two different "preserved by isolation" mysteries that may intersect; (c) Vosora Lashár Tanslock's still-undetermined connection to Kunlun (see below) may turn out to route through Ariun Nuur specifically. All three secondary threads are optional content, not required to complete the main hook.
QUOTE: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: | -34.9 | -44.0 | -55.2 | -61.4 | -62.4 | -63.4 | -63.7 | -64.2 | -62.9 | -55.4 | -44.3 | -35.7 | -53.9 |
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: **Not mechanical / not included here:** any actual research finding — none exists until Kunlun's own Step 2 names a real deficit to aim at, and Step 3 itself runs.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2569-2661
LINES: 93
L1: # Step 3 — Research, aimed at what Step 2 named
LMID: the one least like the others. **Look at each pick at least far enough to know what it would have given.** ⛔ **LAW 0-P (`DR-144`, 2026-11-19): the pick list is the WHOLE list, the official picks and every row of the location's candidate list, whatever its tier; tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched (`DR-145`): every ULM run researches every pick fully. Full statement in its own section at the end of this file.**
LLAST: 
QUOTE: ⛔ **And a thin fact set produces a thin place, which no gate can detect.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: (1) Observing by light needs a dark, calm sky, and here the dark season gives it continuously, not night by night.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: Physics: what the city observes (light, radio, both; which bands; whether observing by light is confined to the dark months), from the site's physics, never from the real station's operator (`DR-19`)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: **Record the search string even when the search failed.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: Summarized, with a physics point for Step 3 to check (the site's geomagnetic position and what "positioning for radio" rested on), in `Cities/Research_Logs/Kunlun_Research_Log.md` Entry 2.
