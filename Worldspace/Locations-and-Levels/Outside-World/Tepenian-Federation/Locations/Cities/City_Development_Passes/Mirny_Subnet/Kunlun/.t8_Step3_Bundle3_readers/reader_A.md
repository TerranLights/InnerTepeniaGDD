# Kunlun ULM Step 3, Stage 3A, bundle 3 (supply) — T8 Round 1, reader A

*No STOP note: WebSearch never refused. Research run 2026-12-01. Status: PROPOSED; nothing here is declared complete. Every recommended
answer is PROVISIONAL. Search strings and URLs are logged verbatim, as the brief requires; a place name inside a logged string or URL is a
citation, not a name used in the text. Real-world places that share a name with a location of this universe are written in the text only
by a neutral description, marked "(real-world)". The real station at Dome A is "the real station"; its operator, program, staff and
history are never used (`DR-19`, `DR-24`).*

## 0 · Reading log
- (started 2026-12-01) list file read with Read: 12 entries (line 13 empty), matching the brief's count and order. The list and the brief agree.
- Entry 1 (datasheet Step_3.md, FULL): read whole. wc -l 13. Line 1 "# Kunlun — Datasheet · Step 3"; line 7 (mid) "|---|---|---|"; line 13 (last) "names a real deficit to aim at, ...". Read first, before the primary sources.
- Entry 7 (robot sheet, 1-50) and entry 8 (reliability sheet, 38-46) read before the primary sources, as the brief directs (logged here in list order for the verifier). Robot sheet: line 1 "# Tier U Reference — Robot Physiology"; line 25 (mid) blank; line 50 "- **Siligel (food):** maintains/repairs". Reliability: line 38 "| **Population · workforce"; line 42 (mid) "| **The other 21 industries**"; line 46 "| ⛔⛔ **\"Feeds N people\"".
- Entry 2 (runbook 2569-2661, 93 lines): one Read. Line 2569 "# Step 3 — Research, aimed"; line 2615 (mid, position 47) "the one least like the others."; line 2661 blank (checked with sed).
- Entry 3 (spine, FULL): two Reads (1-385, 386-763 to reach the end). wc -l 762 (the Read's 763rd line is the phantom). Line 1 "# Kunlun — ULM Step 2: the spine"; line 381 (mid) "     conditions their work needs.** On the cost-dominant"; line 762 "| SP-24 | **The EXEMPT mark". Rows 65 and 68 at L482 and L485; rows 7, 56, RF-5, RF-8, REQ-5 read at their lines.
- Entry 4 (Step 2 amendment, FULL): three Reads (1-220, 221-430, 431-642). wc -l 641. Line 1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; line 321 (mid) "| 166 | **Row 55's third term**"; line 641 "| *Slips corrected* |". Row 228 at L464; rows 25, 55, 66, 96, 97, 114, 152 read at their lines.
- Entry 5 (research-log README, FULL): one Read. wc -l 135. Line 1 "# Research Logs — one per location"; line 68 (mid) blank; line 135 "> prevent.*".
- Entry 6 (rulings 2095-2121, 27 lines): one Read. Line 2095 "## `DR-147` · ✅ **KUNLUN'S STEP"; line 2108 (mid) "| | |"; line 2121 "| **Files** | `Cities/Research_Logs/...DEC-1203".
- Entry 7: see above. Entry 8: see above.
- Entry 9 (highways 154-182, 29 lines): one Read. Line 154 "## Hwy 37 — Mountain Cut Throughway"; line 168 (mid) "  Per the node-based rule"; line 182 blank (sed). L174 holds the corridor's seasonal closure clause. Lines naming other locations read as relation or national canon only.
- Entry 10 (airports 48-56, 9 lines): one Read. Line 48 "> **No further marker exists"; line 52 (mid) carries other locations' names; line 56 carries other locations' names (EXEMPT marks below).
- Entry 11 (cold file, FULL): one Read. wc -l 184. Line 1 "# ROBOT COLD PHYSIOLOGY"; line 92 (mid) "> ***Stopping is the dangerous act.***"; line 184 "*Full research record including verbatim".
- Entry 12 (industry sheet 247-248, 286, 2256-2348; 96 lines): three Reads, one per span. Position 1 = L247 "| City | Subnet | D |"; position 48 (mid) = L2300, blank (sed); position 96 = L2348, blank (sed).
- Sheet-validation openings: every cited source line I check (the cold file) is entry 11, already open on this list; no further file opened.
- Tool note: two WebFetch calls on PDFs saved the raw bytes into the session's tool-results folder by the tool's own action (not mine); I did not open either file (they are not on my list).
- All PROOF fields compared read-only against the sources (sed, inside the admitted ranges) before handing back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1–50 | ✅ OPENED (before the primary sources) |
| 8 | `Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md` | 38–46 (9) | ✅ OPENED (before the primary sources) |
| 9 | `Locations/Infrastructure/Highways.md` | 154–182 (29) | ✅ OPENED |
| 10 | `Locations/Infrastructure/Airports.md` | 48–56 (9) | ✅ OPENED |
| 11 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |
| 12 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 247–248, 286, 2256–2348 (96) | ✅ OPENED |

**Not opened:** anything off the list (the spec, the contract, frame and Step 1 files, the group files, the city's research log, the
candidate pick list, the culture, robot-culture, megasheet and vision files, the symbol files, `Test_Runs/`, the memory folder, the graph
output). Lines in entries 6, 9, 10, 11 and 12 that name other locations were read as national canon or relation only; the national tower,
named at entry 9 L163 and entry 12 L2295, is not reproduced. The graph hook fired on Read calls; disregarded under `DR-145` item 2 (with `DR-6`).

**Generators used:** **G2** (contract L245, through spine rows 7, 8, 11 and RF-8) · **G5** (contract L248, through spine rows 28, 30, 32
and RF-5) · **G3** in support (contract L246, through spine row 15 and §22's sectors) · **G7** (contract L250, through amendment rows 25,
55, 66, 73, 96, 97, which carry the whole researched pick list) · G1 deferred and not opened (`DR-8`).

## Questions researched

*Bundle: amendment row 228 (entry 4 L464), with spine row 65's supply part (entry 3 L482) and row 68's RF-8 and RF-5 parts (L485).*

| Q | Question, briefly | Row it comes from |
|--:|---|---|
| 1 | The supply's form: continuous, or seasonal bulk | amendment 228; spine 65 (row 56) |
| 2 | How long a store must last (its span) | amendment 228 (with rows 55, 97) |
| 3 | The haul rhythm | amendment 228 (with row 152) |
| 4 | A reserve, and its form | amendment 228 (with row 55) |
| 5 | Whether Hwy 37 has a closed or repair season | amendment 228; entry 9 L174 |
| 6 | Dark-season power at a still, cold, high station | amendment 228; spine 65; RF-8 |
| 7 | What heats a still, cold, high house | amendment 228; spine 65 |
| 8 | The archive's terms (custody forms; what a passive cold keeping needs) | amendment 228 (with row 44) |
| 9 | What a still, cold, high station discards, and where removal ends | amendment 228 (with row 56) |
| 10 | The instruments' own inflow | amendment 228 (with row 66) |
| 11 | The ambient wind resource, checked, not assumed | spine 65; spine 68; RF-8 |
| 12 | The ambient solar resource, checked, not assumed | spine 65; RF-8 |
| 13 | A real culture that heats a still, cold, high place from outside | spine 65 |
| 14 | The skiway at the real site and its season (site physics only; against the airport list's canon) | spine 68; RF-5; brief §3 note |

## Search log

**Searches** (22, in the order run; all `standard` mode):

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| S1 | Dome A Antarctica annual mean wind speed automatic weather station | 11 | Two papers on the site's weather mast; the AWS page; the surface paper. Used (S1 led to F1, F2, F24) | — |
| S2 | PLATO Plateau Observatory Dome A power module diesel engines solar panels winter | 6, 12 | The observatory module's power papers and pages. Used (F3, F4) | — |
| S3 | Dome A Antarctica solar radiation summer insolation highest on Earth surface measurement | 12 | No surface insolation figure for the dome; a Dome C (real-world) radiation paper. Not used for the dome | DEAD END, SOURCES |
| S4 | wind turbine cold climate package minimum operating temperature -40 °C survival temperature | 6, 11 | Manufacturer cold-climate ratings. Used (F5) | — |
| S5 | wind turbine tested South Pole station extreme cold Northern Power results | 6, 11 | A station-history page on a test turbine; a techno-economic paper. Used (F5, F7, F25) | — |
| S6 | South Pole station power plant waste heat recovery heats station AN8 fuel generators | 7 | A former worker's blog; an official page that would not resolve. Used (F8) | — |
| S7 | South Pole Traverse fuel delivered gallons per season round trips days | 1, 3 | Mixed-quality figures; one article citing the funder's guide and a 2012 paper. Used (F11) | — |
| S8 | Concordia station Dome C traverse fuel supply three raids per summer winter isolation nine months | 1, 2, 5 | Space-agency pages on winter isolation at Dome C (real-world). Used (F10) | — |
| S9 | Dome A fixed-wing aircraft first landing Kunlun station airfield snow runway | 14 | Press items on a 2017 landing. Used for site physics only; program content not used (F20) | — |
| S10 | LC-130 ski aircraft South Pole flights not operated below -50 °C temperature limit season | 14 | A forum post and a blog for −50 °C (unconfirmed); the funder's aircraft page. Used in part (F21) | partial: the −50 °C limit DEAD END, SOURCES |
| S11 | AN-8 Antarctic fuel freeze point specification JP-8 -58 °C polar diesel | 6 | No AN-8 specification; a 1984 general fuel study. Not used | DEAD END, SOURCES |
| S12 | Jet A-1 maximum freezing point -47 °C Jet A -40 °C specification difference | 6 | Specification figures. Used (F14) | — |
| S13 | Dome A 10 m snow temperature firn borehole temperature -58 °C | 2, 6 | The 2008 surface paper; a drilling paper. Used (F15) | — |
| S14 | Lhasa winter heating project natural gas supply high altitude homes heating imported energy | 13 | Press items on piped, imported gas on a high plateau. Used (F22) | — |
| S15 | Concordia Antarctic station power plant cogeneration generators heat recovery fuel consumption per year | 7 | The polar institute's station page. Used (F8, F9, F17) | — |
| S16 | Protocol on Environmental Protection Antarctic Treaty Annex III waste disposal removed from Antarctic Treaty area text Article 2 | 9 | Tables of contents and summaries; the text itself did not open. Used in part (F17) | partial: the Article text DEAD END, TOOL |
| S17 | South Pole station sewage disposed in ice bulb Rodwell cavity wastewater inland station | 9 | The agency's 2002 human-waste article; the worker's water post. Used (F17) | — |
| S18 | Svalbard Global Seed Vault black box arrangement depositor retains ownership deposit agreement -18 °C permafrost if power fails | 8 | The vault manager's FAQ; the funder's page. Used (F18) | — |
| S19 | Antarctic plateau telescope winter liquid helium supply pulse tube cryocooler no cryogen resupply winter power demand | 10 | A cryogenics abstract; a physics magazine column. Used (F4, F19) | — |
| S20 | PM-3A McMurdo nuclear power plant 1962 1972 operation shutdown reasons soil removed fuel savings | 6, 13 | A 2024 journal history. Used as ORNAMENT and an open thread (F23) | — |
| S21 | Antarctic plateau photovoltaic panels summer continuous sunlight output cold temperature efficiency vertical bifacial snow albedo | 12 | No measured plateau output; the techno-economic paper's design. Used (F7) | partial: measured plateau PV output DEAD END, SOURCES |
| S22 | deep ice core drilling Antarctic plateau drilling fluid quantity shipped summer season only drill trench heating | 10 | A drilling-operations paper. Used (F19) | — |

*Near-duplicates:* S5 and S4 overlap on turbine limits (S5 run for a plateau test case, logged as a near-duplicate angle). S15 repeats S6's
cogeneration question at a second station (a deliberate second angle, for independence).

**Pages fetched** (47, in order):

| # | URL | What it gave | Use |
|--:|---|---|---|
| P1 | https://ar5iv.labs.arxiv.org/html/1408.0279 | Hu et al. (arXiv, Aug 2014): 4 m mean 1.5 m/s in 2011; no dominant direction; anemometers may stick in cold | CHANGES (F1, F2) |
| P2 | https://www.antarctica.gov.au/about-antarctica/environment/weather/automatic-weather-stations/dome-a-details/ | AWS: 4,093 m; no winter wind data (too cold for anemometers); lowest −82.5 °C in July 2005 | CHANGES (F2, F16) |
| P3 | https://newt.phys.unsw.edu.au/~mcba/enginemodule.html | Observatory engine module: six engines, 4,000 L Jet A-1, nine months' running, 200 mm insulation, 80 °C above ambient, warm about a day unheated (built 2007; footer 2009) | CHANGES (F3, F8) |
| P4 | https://spie.org/news/1284-hybrid-powered-astronomical-laboratory-for-antarctica | Hengst et al., 20 Oct 2008: summer solar arrays, winter diesel; "The local wind speed is very slow" | CHANGES (F3, F4) |
| P5 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8910517/ | Redirect only | NOT USED (redirect, followed at P6) |
| P6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8910517/ | Dome C (real-world) global radiation, 2006–2016; no monthly figures in text | NOT USED (not the dome; no usable summer figure) |
| P7 | https://arxiv.org/pdf/1810.05499 | Compressed PDF, unreadable | NOT USED (TOOL) |
| P8 | https://ar5iv.labs.arxiv.org/html/1810.05499 | Hu et al. (2018): 4 m means 4.2 (2015) and 3.8 m/s (2016); winter 4.5 m/s (2015); observatory's kerosene ran out May 2018 | CHANGES (F1, F2, F3) |
| P9 | https://www.ge.com/news/press-releases/ge-energys-25xl-wind-turbine-now-offers-extreme-cold-weather-capabilities | 21 Sep 2009: operate to −30 °C, survive to −40 °C | CHANGES (F5) |
| P10 | https://offshorewind.biz/?p=120240 | HTTP 429 | NOT USED (site refused) |
| P11 | https://vestas.com/content/dam/vestas-com/global/en/brochures/turbine-options/Vestas_Cold_Climate_Solutions.pdf.coredownload.inline.pdf | Compressed PDF | NOT USED (TOOL) |
| P12 | https://www.nordex-online.com/en/?p=4037 | Cold-climate version to −30 °C; standard to −20 °C (no date) | CHANGES (F5) |
| P13 | https://www.osti.gov/servlets/purl/15009548 | Redirect to another host; not followed | NOT USED (TOOL) |
| P14 | https://research-hub.nrel.gov/en/publications/turbine-research-program-cold-weather-turbine-project-period-of-p/ | Host not found | NOT USED (TOOL) |
| P15 | https://southpolestation.com/trivia/90s/turbine.html | A 3 kW test turbine at the South Pole station (real-world), 1997–1998: seven winter months, mean 5.36 m/s, 3,092.8 kWh | ORNAMENT (F25; the baseline of F6) |
| P16 | https://antarcticsun.usap.gov/features/4063 | Host not found | NOT USED (TOOL) |
| P17 | https://brr.fyi/posts/south-pole-electrical-infrastructure | 20 Aug 2023: one fuel for power, boilers and vehicles; waste heat heats the station; emergency plant; surface caches; air burns 1.33 lb per lb delivered, traverse 0.56 | CHANGES (F8, F12, F13) |
| P18 | https://scienceblog.com/south-pole-traverse-fuel-bladders-33-lc130-flights/ | 17 Sep 2026: ~52-day round trips, three a season, ~300,000 gal, each summer; offsets ~33 flights (citing the funder's guide and Lever & Weale 2012) | CHANGES (F10, F11) |
| P19 | https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Concordia/The_long_winter_ahead | 22 Mar 2013: "three-quarters of a year of self-sufficient running"; sun absent about four months | CHANGES (F10) |
| P20 | https://www.esa.int/Our_Activities/Human_and_Robotic_Exploration/Concordia/Summer_has_arrived | 9 Nov 2012: no winter transport; brake fluid and fuel freeze; first plane in nine months | CHANGES (F10, F21) |
| P21 | https://www.xinhuanet.com/english/2017-01/10/c_135970512.htm | 10 Jan 2017: first fixed-wing landing at the dome, 8 Jan 2017; a runway made on soft snow; annual average −58.4 °C | CHANGES (F20); the program content NOT USED (operator) |
| P22 | https://news.cgtn.com/news/3567444e33457a6333566d54/index.html | 8 Jan 2017: landing at the real station, over 4,000 m | CHANGES (F20, corroboration) |
| P23 | https://www.nsf.gov/geo/opp/support/usapairc.jsp | 5 Dec 2024: one ski aircraft type works below −50 °C (the mid-winter medevac) | CHANGES (F21) |
| P24 | https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1/core-reader | Xiao et al. 2008: 10 m firn −58.3 °C (2005), −58.2 °C (2006); accumulation 1–3 cm w.e. a year; surface density under 0.2 g/cm³; wind under 4 m/s, most seasons under 3 | CHANGES (F1, F15, F24) |
| P25 | https://archive.shine.cn/nation/Lhasa-feels-the-heat-thanks-to-government-subsidy/shdaily.shtml | Login redirect | NOT USED (site refused) |
| P26 | https://dialogue.earth/article/show/single/en/3213 | HTTP 403 | NOT USED (site refused) |
| P27 | https://covid-19.chinadaily.com.cn/china/2016-12/09/content_27623069.htm | Page not found | NOT USED (DEAD END, SOURCES) |
| P28 | https://en.people.cn/n/2015/0226/c90882-8854227.html | 26 Feb 2015: gas liquefied far away, carried in, re-gasified; 98% of households piped; subsidy cut price from 4.46 to 1.5 yuan/m³ | CHANGES (F22) |
| P29 | https://institut-polaire.fr/antarctica/concordia-station/ | No date: three generators plus emergency; heat by cogeneration; fuel by ship then traverse; water melted, wholly dependent on power; recyclables compacted and returned to the coast by traverse | CHANGES (F8, F9, F13, F17) |
| P30 | https://cil.nus.edu.sg/database/single-database/?id=182 | Empty page | NOT USED (TOOL) |
| P31 | https://ncaor.gov.in/files/Antarctic_treaty/ANNEX III.pdf | Certificate error | NOT USED (TOOL) |
| P32 | https://www.env.go.jp/nature/nankyoku/kankyohogo_en/kankyo_en/hogo/kokusai/jyouyaku/index.html | Annex III summary: wastes to be removed from Antarctica (batteries, heavy metals, and others) | CHANGES (F17) |
| P33 | https://www.antarctica.gov.au/magazine/issue-3-autumn-2002/feature/managing-human-waste-in-the-antarctic/ | 15 May 2002: field waste returned where possible; inland ice pits allowed under conditions | CHANGES (F17) |
| P34 | https://polarjournal.ch/en/2023/02/28/waste-disposal-at-the-south-pole/ | Host not found | NOT USED (TOOL) |
| P35 | https://brr.fyi/posts/south-pole-water-infrastructure | 7 Jun 2024: water melted in a well with generator waste heat; a spent well becomes untreated wastewater storage, used for several years | CHANGES (F9, F17) |
| P36 | https://www.nordgen.org/our-work/svalbard-global-seed-vault/frequently-asked-questions/ | No date: −18 °C; ownership not transferred; black box; depositors run germination tests; storage free | CHANGES (F18) |
| P37 | https://www.croptrust.org/work/svalbard-global-seed-vault | "As of 2026": rock and permafrost keep samples frozen without power; only the depositor withdraws and opens | CHANGES (F18) |
| P38 | https://physicstoday.aip.org/quick-study/the-care-and-feeding-of-an-antarctic-telescope | Ashley, 1 May 2013: ~200 W for a cryocooled telescope; 500–1000 W continuous; yearly servicing; smaller unit's 800 L ran out after 128 days; batteries' −25 °C minimum; solar mainly summer; one of the least windy places | CHANGES (F3, F4, F19) |
| P39 | https://arxiv.org/abs/2110.12254 | Abstract only; nothing on cryogens or power | NOT USED |
| P40 | https://iifiir.org/en/fridoc/the-efficient-management-of-liquid-helium-at-the-south-pole-station-25221 | Baker & Sullivan, 21 Apr 2008: 34,000 L of helium laid in for winter; reliquefaction power is fuel flown in | CHANGES (F19) |
| P41 | https://www.cambridge.org/core/product/A35009D4403A289EF51E5F61EE54CFF4/core-reader | Nielsen, Polar Record, 20 Sep 2024: fuel ~40 cents at a coastal base against almost $6 a gallon at the South Pole station (real-world); a reactor shipped in (1962–1972), closed on leaks and cost; a 2005 assessment ruled out nuclear power on the plateau | CHANGES (F12); ORNAMENT (F23) |
| P42 | https://arxiv.org/abs/2306.13552 | Babinec et al. (2023; revised Jan 2024): least-cost hybrid cuts diesel 95% at a windy pole site | CHANGES (F7) |
| P43 | https://arxiv.org/html/2306.13552 | Same: PV yields nothing in the polar night; solar-only cuts fuel 41% with a 4× array; fully renewable needs ~12,570 kWh storage; turbine rated to −40 °C, assumed to −70 °C only with modification; albedo 0.83–0.97; vertical bifacial arrays | CHANGES (F5, F7) |
| P44 | https://www.stdaily.com/web/English/2025-12/30/content_455195.html | 31 Dec 2025: 2017 takeoff and landing at the real station above 4,000 m; the regular summer airfield it names is coastal | CHANGES (F20, corroboration) |
| P45 | https://www.cambridge.org/core/journals/annals-of-glaciology/article/drilling-operations-for-the-south-pole-ice-core-spicecore-project/BF4978B1599AF970BD871145819AD165 | Johnson et al., online 8 Sep 2020: plateau drilling late Nov to late Jan; a 50 kW diesel generator plus backup; 25.8 m³ drilling fluid | CHANGES (F19) |
| P46 | https://www.aopa.org/news-and-media/all-news/2018/january/pilot/turbine-jet-fuel | 1 Jan 2018: Jet A max freezing point −40 °C; Jet A-1 −47 °C | CHANGES (F14) |
| P47 | https://www.mobil.com/en-us/commercial-fuel/pds/gl-xx-jetfuel-series | Rev. 08-2022: the same two limits | CHANGES (F14) |

## Findings

*Standing: VERIFIED = two independent opened sources; ONE SOURCE; UNVERIFIED. "By hand" marks my own arithmetic on sourced figures.*

| # | Q | Finding, plainly | Source(s) | Standing | Rows it bears on, and how | Changes or ornament |
|--:|---|---|---|---|---|---|
| 1 | 11 | The real dome's wind is low but varies by year: the 4 m mean was 1.5 m/s in 2011 (half the time below 1.5, seldom 4), and 4.2 m/s (2015) and 3.8 m/s (2016) at the same height; an earlier survey gives under 4 m/s, most seasons under 3 | P1; P8; P24 | VERIFIED (low); the two values differ: both given | spine 7, RF-8 SUPPORT; spine L103's 3–5 m/s NARROWS to one span of years (2011 lies below it) | CHANGES: RF-8's wind half checked, not assumed |
| 2 | 11 | The dark-season wind is the least measured: the site's AWS collects no winter wind ("too cold for the anemometers to work properly"), and both mast papers say anemometers may stick at low temperature; one winter measured on a mast: 4.5 m/s at 4 m (Apr–Sep 2015) | P2; P1; P8 | VERIFIED (the gap); ONE SOURCE (the winter figure) | spine RF-8; runbook L2654 (a scoped source is a scope): any dark-season wind statement must rest on the one winter measured | CHANGES: limits what Step 3B may write about winter wind |
| 3 | 6 | The site's own dark-season answer, in the real record: an autonomous observatory module at the dome ran on solar arrays in summer and on one diesel engine at a time through the dark, from 4,000 L of Jet A-1 meant for about nine months' running, serviced once a year; a smaller unit's 800 L ran out after 128 days; in May 2018 the module's fuel ran out and the weather mast it powered stopped | P3; P4; P38; P8 | VERIFIED | amendment 55, 97 SUPPORT (a store laid in against the cut); 25 SUPPORTS (from beyond the site); spine 56 SUPPORTS in the parent | CHANGES: the dark-season form is a store laid in once a year, and its failure is exhaustion |
| 4 | 6, 11 | Its designers ruled out wind: "The local wind speed is very slow, thus preventing the effective use of wind turbines"; the site is "one of the least windy places on Earth" | P4 (2008); P38 (2013) | VERIFIED (same research group: counts once as a design judgment, twice as a published statement) | RF-8 SUPPORTS | CHANGES: RF-8 moves from physical inference to a sourced design judgment at the site |
| 5 | 6, 11 | Wind turbines are rated for less cold than this site gives: cold-climate packages operate to about −30 °C and survive standstill to −40 °C (two manufacturers); a polar turbine modeled for a pole site is rated to −40 °C and shuts down below it, assumed to −70 °C only after modification. **By hand** against spine L119–120: every monthly mean (−34.9 to −64.2 °C) is below −30 °C; May–August averages −63.4 °C | P9; P12; P43 | VERIFIED | spine 7, RF-8 ADD a second, independent cause: in the dark months the cold itself takes wind power off the table, whatever the speed | CHANGES |
| 6 | 11 | **By hand** (wind power scales with the cube of speed), against a test turbine's seven-winter-month mean of 5.36 m/s at the South Pole station (real-world): the dome's 1.5 m/s gives about 2% of that power density (0.2799³ = 0.0219), its 4.2 m/s about 48% (0.7836³ = 0.481) | P15; P1; P8 | ONE SOURCE (the 5.36 m/s base) | RF-8 ADDS a size: in a calm year the wind is near nothing; in a windier year about half a windy plateau's, still against the limit of row 5 | ADDS |
| 7 | 12 | The sun is a real resource in the light months and none in the dark: at a pole site PV yields nothing through the polar night; a solar-only system with a 4× array cuts fuel only 41%; a fully renewable system there needs ~12,570 kWh of storage for a 170 kW load even with wind; vertical bifacial arrays suit snow albedo of 0.83–0.97. At the dome, the module's two 500 W arrays carry summer and the engines stop | P43; P4; P38 | VERIFIED (summer solar use; no PV in the dark); ONE SOURCE (the 41% and storage figures) | RF-8 SUPPORTS (the dark withholds sun); spine 4, CF-2 ADD a supply face: the light months are a power season | CHANGES: the supply's form becomes seasonal (Q1) |
| 8 | 7 | What heats a still, cold, high house in practice is the power plant's waste heat: cogeneration heats the station at Dome C (real-world) and at the South Pole station (real-world), where one fuel runs generators, boilers and vehicles; an insulated module at the dome held up to 80 °C above ambient on engine waste heat alone and stayed warm about a day with no heat input | P29; P17; P3 | VERIFIED (cogeneration); ONE SOURCE (the module figures) | spine 8 SUPPORTS (warmth and charge every rest are one supply); amendment 62 ADDS | CHANGES: warmth and charge share one source and one failure |
| 9 | 7 | Water at these stations is ice melted with waste heat; at Dome C "completely dependent on the production of energy from the power station" | P29; P35 | VERIFIED | spine 6 ADDS a candidate consequence (water as a warmth cost), only if a Kunlun line says the city needs water | ADDS (conditional) |
| 10 | 1, 2, 5 | Plateau stations are supplied in summer only and stock for the rest: no transport in winter (darkness, about −80 °C; "brake fluid and even fuel freeze"); the first plane arrives after nine months; a station is readied for "three-quarters of a year of self-sufficient running"; the overland fuel haul runs each summer; stored fuel carries the winter | P20; P19; P18; P17 | VERIFIED | amendment 55, 97 SUPPORT; entry 9 L174 (Hwy 37's seasonal closure through the deep polar night) SUPPORTS, and real physics would close more than the deep polar night (see Q-1) | CHANGES (Q1, Q2, Q5) |
| 11 | 3 | A real haul rhythm: about three round trips a summer, about 52 days each, about 300,000 gallons a season, each trip offsetting about 33 cargo flights | P18 (citing the funder's guide and Lever & Weale 2012) | ONE SOURCE | amendment 152 ADDS a form for "a haul rhythm" | ADDS (form only; figures never transferred) |
| 12 | 1, 4 | Inland fuel costs a multiple of coastal fuel: about 40 cents a gallon at a coastal base against almost $6 at the South Pole station (real-world, mid-20th century); air delivery burns about 1.33 lb of fuel per lb delivered, overland about 0.56 | P41; P17 | ONE SOURCE each | amendment 73 (UNVERIFIED there) gains a sourced comparable; spine 56 SUPPORTS | CHANGES: row 73's mechanism stands on a source (its figures not transferred) |
| 13 | 4 | The reserve is a separate plant and a separate store, not a larger tank: an emergency power plant beside the main one, standby rotation, surface caches apart from the bulk store (South Pole station, real-world); three generators plus an emergency generator (Dome C, real-world) | P17; P29 | VERIFIED (two unconnected operators) | amendment 55 NARROWS (the reserve has a form); spine 8 ADDS | CHANGES |
| 14 | 6 | Common turbine fuels freeze above this site's cold: Jet A-1's maximum freezing point is −47 °C, Jet A's −40 °C. **By hand** against spine L119–120 and P24: the May–August average (−63.4 °C) and the 10 m firn (−58.3 °C) are both below −47 °C | P46; P47; P24 | VERIFIED | amendment 55 ("the cold keeps it") NARROWS: a liquid store is not kept by the cold; it must be kept warm or be a fuel rated colder | CHANGES |
| 15 | 2, 6 | The dome's 10 m firn is −58.3 °C (2005) and −58.2 °C (2006), a proxy for the mean annual air temperature; a press report gives the annual average as −58.4 °C | P24; P21 | VERIFIED (two independent sources) | spine L100 (~−54 °C) CONTRADICTED by about 4 °C on the real site; the spec governs in-run (RF-3) | CHANGES (for Step 3B and the after-run list) |
| 16 | 2 | The site's AWS recorded −82.5 °C in July 2005 | P2 | ONE SOURCE | spine L120's record low (−77.0 °C) DIFFERS (RF-3) | CHANGES (for Step 3B) |
| 17 | 9 | Where removal ends: a protocol lists wastes to be removed from Antarctica; Dome C (real-world) compacts recyclables and returns them to the coast by the same traverse that brings fuel, and digests part of its organic waste; field waste is returned where possible; inland, ice pits are allowed under conditions, and the South Pole station (real-world) stores untreated wastewater in a spent well for several years | P32; P29; P33; P35 | VERIFIED (removal to the coast); ONE SOURCE (the wastewater well) | amendment 56 SUPPORTS (removal's last stage beyond the site) and ADDS a counter-practice (liquid leavings kept in the ice); amendment 120 and RF-8 SUPPORT (the cold keeps discards) | CHANGES |
| 18 | 8 | The archive's terms, as a real form: a black box (depositors keep ownership; only the depositor withdraws and opens); the keeper does not test (depositors run their own germination tests); storage free; −18 °C; rock and permafrost keep the samples frozen without power | P36; P37 | VERIFIED | amendment 44 SUPPORTS as a form (a keeper that does not renew); amendment 27 ("kept is not read") SUPPORTS; spine row 1 / amendment 3 SUPPORT (passive cold, here primary, not backup) | ADDS (forms only; Kunlun's own archive lines are unwritten, amendment REQ-10) |
| 19 | 10 | Instruments carry their own inflow: 34,000 L of liquid helium laid in for one winter, its reliquefaction powered by flown-in fuel; a cryocooled telescope at the dome drew about 200 W; batteries needed keeping above −25 °C; plateau ice-core drilling ran late November to late January on a 50 kW diesel generator with 25.8 m³ of drilling fluid shipped in | P40; P38; P45 | ONE SOURCE each | amendment 66 SUPPORTS and ADDS categories (cryogen, power, drilling fluid); §22's half-mandated ice-core sector (entry 12 L2272) gains a possible seasonal field form | ADDS |
| 20 | 14 | A skiway at the real site, as site physics: the first fixed-wing landing at the dome was on 8 January 2017 (high summer), on a runway made on soft snow for it; the aircraft left about the same day. No opened source shows a permanent airstrip at the dome; the regular summer airfield named is coastal | P21; P22; P44 | VERIFIED (the 2017 landing, summer); ONE SOURCE (soft-snow runway); UNVERIFIED (any permanent airstrip) | spine RF-5 and frame RF-25 NARROW: a prepared summer skiway, not a standing airstrip; entry 10 L54–56 DIFFERS (RF-1) | CHANGES |
| 21 | 14 | Air access on the plateau is a summer act: at Dome C (real-world) the first plane comes after nine months; one small ski type works below −50 °C (the mid-winter medevac); a −50 °C limit for the large ski transport appears only in a forum post and a blog. **By hand** from spine L119–120: only December and January have monthly means above −40 °C | P20; P23 | VERIFIED (summer-only pattern); UNVERIFIED (the −50 °C limit) | RF-5's season NARROWS to about the two warmest months; spine 28 SUPPORTS (background) | CHANGES |
| 22 | 13 | A real high, cold city heated from outside: on a high plateau, gas is liquefied far away, carried in, re-gasified and piped to 98% of households; a subsidy cut its price from 4.46 to 1.5 yuan/m³ | P28 | ONE SOURCE | spine 65's "real culture" ADDS a city-scale form: imported heat, priced at a multiple, held within reach by a payer outside; amendment 73 SUPPORTS | ADDS (mechanism only; caution row 219) |
| 23 | 6 | A non-fuel supply was tried on the coast: a shipped reactor ran about a decade (1962–1972) to escape fuel haulage, then closed on leaks and repair cost; its contaminated rock was shipped off the continent; a 2005 assessment ruled out nuclear power on the plateau on cost and environmental grounds | P41 | ONE SOURCE | none directly | ORNAMENT (open thread 4) |
| 24 | 2, 9 | The dome's accumulation is 1–3 cm water equivalent a year (best fit 1.25–1.5 cm); surface snow density under 0.2 g/cm³ | P24 | ONE SOURCE | spine 11, REQ-6 (another bundle's) SUPPORT the design-grade ~18 mm and supply a density (handed forward) | ORNAMENT here; CHANGES for the bundle that holds REQ-6 |
| 25 | 6, 11 | A small test turbine on a windy plateau worked through seven winter months on low-temperature grease (3,092.8 kWh, above cut-in 69% of the winter); its main bearing failed for want of lubrication in its second season | P15 | ONE SOURCE | spine 9 bears (running parts in the cold) | ORNAMENT |

## What it causes

*Research consequences for Step 3B and the phases; none is a phase finding.*

- **From 1–7 (no usable dark-season wind or sun):** (1) every unit of dark-season warmth and charge comes from a store laid in or from a line
  to elsewhere; (2) so the supply runs on a year of two halves, stocking in the light months and drawing down through the dark; (3) so the
  city's lowest point of supply falls at the end of the dark, the same weeks the polar night gives its last observing (spine CF-2 gains a
  supply face). → Step 3B, Phase 2.
- **From 3 (the store runs out):** (1) a stored supply fails by exhaustion, late and on a date that can be foreseen; (2) a falling store can
  be read by anyone who looks at it; (3) that is a form in which the distributed warmth cost becomes visible (amendment 63), which spine row 8
  found invisible on admitted lines. → Phase 4, Phase 7 (who reads the gauge).
- **From 8 and 13 (warmth is the power plant's by-product; the reserve is separate):** (1) one supply failure takes warmth and charge
  together; (2) for a robot that is the condition the cold file names, a charge too low to warm her cells (entry 11 L39–51), so the warmed
  charging place loses both at once; (3) so safety is spatial: a second plant and a second store, apart from the first. → Phase 3 (built form).
- **From 10 and 14 (summer-only access; fuel that freezes):** (1) on real physics the road and the air close for more of the year than the
  deep polar night; (2) the haul is a few convoys in the light months; (3) the stores must be kept warm or rated colder than the ice that
  holds them, so even the store has a warmth cost. → Step 3B; Q-1; Phase 5.
- **From 17 (removal ends beyond the site):** (1) the outbound loads on the one line carry discards back; (2) the city sends out what it
  discards as well as what it makes (spine CF-9); (3) what is not sent out, liquid leavings above all, stays in the ice for good, part of
  what the cold keeps (amendment 120). → Phase 3, Phase 5, Phase 7.
- **From 18 (custody without testing):** (1) a keeper who does not test cannot know what still lives; (2) testing needs warmth (amendment
  53); (3) so on this form the archive's keeping is free and its knowing costs. → Phase 6, Step 3.6.
- **From 20 and 21 (a summer skiway at most):** (1) air is a supplement of the two warmest months; (2) nothing reaches the city by air in
  the dark; (3) the city's dark-season ties are the stores and the relay, not traffic. → Phase 5.

## Divergences, cautions and convergence

**Where Kunlun need not follow a source** (entry 2, items 3.4–3.5):
- **The technology.** Every real answer here is 20th–21st century diesel, jet fuel, lead-acid and lithium. Kunlun's era, its national grid
  (spine row 31; energy file via spine) and "siligel-compatible power" (spine RF-2) are its own. Only the **forms** carry: a store laid in
  in the light months, a separate reserve, warmth as a by-product of making charge, removal along the supply line. The fuel and the supplier
  stay unwritten (spine REQ-5).
- **The scale.** The real stations hold a few dozen to a few hundred people; Kunlun holds 148,497 (entry 12 L286). Mechanisms only (amendment 220).
- **The road season.** Canon says Hwy 37 closes "through the deep polar night" (entry 9 L174). Real physics points to a longer closed season;
  Kunlun's vehicles need not share today's brake fluids and fuels. The canon is a scope, not a contrast (entry 2 L2654); the length is asked
  (Q-1), not inferred.
- **The airport.** Canon lists Kunlun among the cities that host an airport (entry 10 L51). The real site has at most a prepared summer
  skiway. Canon governs; the season is unwritten (Q-2).
- **Fuel prices, crew counts, turbine ratings, kWh figures:** comparables, never transferred.

**Vivid details cut:** the superlative "the lowest wind reported from any site on earth" (P1), a reactor's nickname, a well's proper
name, the "80 °C above ambient" figure as a Kunlun fact, brake fluid freezing as an image. Each survives only as the mechanism above.

**Not used (operator, program or history of the real station, `DR-19`):** the expedition, its team and its leader in P21; the aircraft's
name and its route from a coastal station in P21, P22, P44; the institutional affiliations of P1, P8, P24; the observatory module's builders.
Only site physics (wind, firn, accumulation, the summer landing on prepared snow) is carried.

**Caution (amendment 219):** F22's plateau lies in a country behind one of Kunlun's origin rows; it is a coordinate only. Its mechanism is
used, never its people or customs.

**Independent convergence** (`DR-141` item 3), connection checked only from the sources:
- *A dark-season store laid in during the light months, because no surface or air access is possible in the cold dark:* the South Pole
  station (real-world; P17, P18) and Dome C (real-world; P19, P20) are run by unconnected national programs: **2 firm**. The observatory module
  at the dome (P3) is a third leg, but its designers also worked on the plateau's other sites (unchecked): **3 provisional**. Adds to
  amendment 97's count (G2's 5); not summed here.
- *Heat from the power plant's waste heat:* the South Pole station and Dome C (real-world), and the module: an engineering practice
  diffused across the trade; **counts once**.
- *Discards returned to the coast:* Dome C (P29) and the field practice of P33 share one root (the protocol, P32): **counts once**.

## Dead ends
- S3: no surface insolation figure for the dome (died at the SOURCES).
- S10: the large ski transport's −50 °C limit (SOURCES: forum and blog only).
- S11: the AN-8 fuel specification (SOURCES).
- S16: Annex III Article 2's own text (TOOL: P30 empty, P31 certificate error).
- S21: measured PV output on the plateau (SOURCES: models only).
- P7, P11 (unreadable PDFs), P13 (redirect not followed), P14, P16, P34 (hosts not found): TOOL.
- P27: page not found (SOURCES).

## Open threads
1. The site's AWS dataset (P2's record, 2005–2017) holds incoming solar radiation: would give the dome's own summer resource (Q12).
2. The 2015 winter mast record (P8): the only measured dark-season wind; a full monthly table would settle Q11's winter half.
3. A permanent airstrip at the dome: no opened source confirms one; a later field report might (Q14; RF-1).
4. The 2005 plateau power assessment cited in P41 (Lawrence, Ashley and Storey): what it found for dark-season power at a plateau site.
5. District heating at about 4,500 m on the same high plateau as F22 (seen in S14's results, not opened): a second city-scale case.
6. Dome C's per-convoy load and trip length (S8's results, not opened): a second haul rhythm beside F11.
7. The robots' own working heat as part of a house's heat (entry 11 L89–90: a working robot generates heat): an inference for Step 3B,
   not research.

## Documents wanted
- https://www.nlr.gov/docs/fy04osti/36289.pdf — the cold-weather turbine project report: a turbine's real cold limits on a polar plateau.
- https://vestas.com/content/dam/vestas-com/global/en/brochures/turbine-options/Vestas_Cold_Climate_Solutions.pdf.coredownload.inline.pdf — a third manufacturer's limits.
- https://ncaor.gov.in/files/Antarctic_treaty/ANNEX III.pdf — Annex III's own text on removal and inland ice pits.
- https://sundowner.colorado.edu/seefeldt/ptc-2005_2016/2012_pdf/PTC_2012_Thur.pdf — a planned and actual traverse rhythm (seen in S7, not fetched).

## Sites that refused
- offshorewind.biz (HTTP 429), dialogue.earth (HTTP 403), archive.shine.cn (login wall). No mirror or cached copy was fetched.

## HANDED FORWARD

| # | Target | Finding rows |
|--:|---|---|
| 1 | **Step 3B** | 1, 2, 4, 5, 6, 7 (RF-8 checked: the dark withholds both); 3, 10, 13, 14 (the supply's seasonal form, its span, its reserve, its cold-store); 15, 16 (the real site colder than the spec; for the after-run list); 24 (to the bundle holding REQ-6) |
| 2 | **Phase 2** | 7, 10 (a stocking season and a drawing season; the supply's low point at the dark's end) |
| 3 | **Phase 3** | 8, 9, 13, 14, 17, 19 (warmth from the plant; a separate reserve; stores kept warm; removal by the outbound line; instruments' inflow) |
| 4 | **Phase 4** | 3, 8 (exhaustion as the failure; warmth and charge lost together) |
| 5 | **Phase 5** | 10, 11, 12, 20, 21 (a seasonal road; a summer skiway at most; discards going out) |
| 6 | **Phase 6** | 18 (custody without testing) |
| 7 | **Phase 7** | 3, 13, 17 (who reads the store; who allocates the reserve; what must leave) |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

- **Q-1 — Hwy 37's closed season.** Canon closes the corridor "through the deep polar night" (entry 9 L174); real plateau physics allows
  surface travel only in the summer months (F10). **Recommended answer (PROVISIONAL):** write the closure exactly as canon states it, and
  write nothing about the road being open outside it until you rule; if a longer closure would make Hwy 37 less fun to use in play, the
  realism-versus-fun law decides for the shorter one, and the pass should say that law decided it.
- **Q-2 — Kunlun's airport and the real site.** Entry 10 L51 lists Kunlun as hosting an airport; the real dome shows at most a summer skiway
  made on soft snow (F20, F21). **Recommended answer (PROVISIONAL):** the list governs; write the airport's existence only, its season
  unwritten; and say what L56 means (RF-2).
- **Q-3 — The real site is colder than the spec.** 10 m firn −58.3 °C and a press annual −58.4 °C against the spec's ~−54 °C; an AWS
  record −82.5 °C against −77.0 °C (F15, F16). **Recommended answer (PROVISIONAL):** the spec governs in-run; add both to the after-the-run
  corrections (`DR-147`, entry 6 L2101) for your review.
- **Q-4 — How much of the supply's form may a phase write?** **Recommended answer (PROVISIONAL):** the form only (a store laid in during the
  light months, a separate reserve, warmth as a by-product of making charge, removal along the supply line); never a fuel, a technology or a
  supplier, which stay unwritten (spine REQ-5).

**Reserved findings:**
- **RF-1** — Entry 10 L54–56 says Kunlun's real-world station has "a genuine airstrip today"; no opened source shows a permanent airstrip at
  the dome, only a runway made on soft snow for one 2017 landing (F20). Not adopted; Q-2.
- **RF-2** — Entry 10 L56 ends by saying that none of the listed real-world airstrip sites has one in the nation, which at face value sits
  against L51 (the city hosts an airport). The
  admitted span cannot settle what "one" refers to. Not adjudicated; Q-2.
- **RF-3** — The real-site mean and record low differ from the spec (F15, F16). Not adopted; Q-3.
- **RF-4** — The site's wind is year-variable (1.5 against 4.2 m/s at 4 m); spine L103's 3–5 m/s fits one span of years. Not adopted as a
  correction; recorded for Step 3B.
- **RF-5** — P21 says the dome carries "meters-thick soft snow that has accumulated during the past winter"; this conflicts with the measured
  1–3 cm water equivalent a year (F24). Journalistic; not used.
- **RF-6** — The robots' own working heat as house heat (open thread 7): inference only. Not adopted.

**Requests:**
- **REQ-1** — Step 3B, or a later list: the site AWS dataset for a winter wind and a summer radiation figure (open threads 1, 2).
  *Sensitivity:* moderate.
- **REQ-2** — Kunlun's pre-war supply form stays open (spine REQ-5; amendment REQ-5). This research narrows it to a form; it does not
  supply it. *Sensitivity:* high.
- **REQ-3** — The Documents wanted list, through the developer only. *Sensitivity:* low.

## Sheet validation (the shared quick-reference sheets, as they stand on 2026-12-01)

| # | Sheet and line used | Cited source and line | Result |
|--:|---|---|---|
| 1 | Robot sheet L23–24 (altitude costs nothing; cold a great deal) | cold file "in full" (sheet L21); checked at cold L12–14 | MATCHES (condensed) |
| 2 | Robot sheet L26–29 (charging below freezing; slower safe charging; the three-way trade-off) | cold file; checked at L23–37 | MATCHES |
| 3 | Robot sheet L30–32 (the death spiral; warmed charging shelters as infrastructure) | cold file; checked at L39–51 | MATCHES |
| 4 | Robot sheet L37–39 (lubricant failure below about −40 °C) | cold file; checked at L79–83 | MATCHES |
| 5 | Robot sheet L18–19 (dressed or not dressed, never gated) | the general physiology file's clothing section, no line given | NOT CHECKABLE (no line; off this list) |
| 6 | Reliability L44 (a city's DETERMINED section supersedes Half B) | no source cited | NOT CHECKABLE (no source line); its description MATCHES entry 12 L2256's live heading |

## PROOF blocks

*Note: the blocks for entries 10 and 9 carry EXEMPT lines (standing line 5), so they are placed first; nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Airports.md
LRANGE: 48-56
LINES: 9
L1: > **No further marker exists, so no further city hosts an airport.**
LMID: Utstein · Sanay · Temirötkel · Scott · Signy · Ariun Nuur**
LLAST: City, Utstein, Sanay, Temirötkel, Scott, Ariun Nuur)* — **and none of them has one in Tepenia.**
QUOTE: No further marker exists, so no further city hosts an airport.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Infrastructure/Highways.md
LRANGE: 154-182
LINES: 29
L1: ## Hwy 37 — Mountain Cut Throughway
LMID:   Per the node-based rule (see "How hitchhiking actually works in Tepenia," above), a route is hitchhikeable
LLAST: 
QUOTE: seasonal closure through the deep polar night
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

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
QUOTE: - **RF-8 — The calm withholds wind, and the dark withholds sun.** Mean winds of 3–5 m/s at a wind minimum (L103) and ~131 sunless days

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: Supply: its form (continuous or seasonal bulk), a store's span, a haul rhythm, a reserve, whether Hwy 37 has a closed or repair season; dark-season power at a still, cold, high station; what heats a still, cold, high house; the archive's terms; what the city discards and where removal ends; the instruments' own inflow

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: | **Per source: did this CHANGE a finding, or ORNAMENT one?** | a citation attached to a conclusion written anyway |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: the city at its height is robot-only, 0 humans at Census I, by settled protective policy

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: **Altitude costs a robot nothing. Cold costs a great deal, on completely different axes than it costs a

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Division_of_Industry_Reliability_Quick_Reference.md
LRANGE: 38-46
LINES: 9
L1: | **Population · workforce · residents** | ✅ **RELIABLE** | **Census sums reconcile exactly; `robots + 0.5×humans` verifies on all 38 cities with zero mismatches.** Cite freely |
LMID: | **The other 21 industries** | ✅ **RELIABLE** | ⚠ **C6, C7, C8 and D4 rates are ESTIMATED, not sourced** |
LLAST: | ⛔⛔ **"Feeds N people" · "supplies X% of the country"** | ⛔ **NOT CITABLE — fails twice over** | **See §2a.3** |
QUOTE: **The city's own "DETERMINED" section of `16` (upper-case heading, §1 … §35) supersedes it — quote both and say which governs.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/../Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: > ***Let your charge fall too far in deep cold and you cannot recover on your own. At all.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md
LRANGE: 247-248,286,2256-2348
LINES: 96
L1: | City | Subnet | D | Workforce | base% | MAND% | **FREE%** | src |
LMID: 
LLAST: 
QUOTE: | **7.5%** | 7,777 | **Ice core science — HALF** | ½ of 15% |
