# Kunlun ULM Step 3, Stage 3A, bundle 6 (checks and verification across the groups), T8 Round 1, reader A

No STOP note: WebSearch never refused. 40 searches run, 10 fetches tried. Written 2026-12-01.

## 0 · Reading log
- List file read with Read: 12 entries; it agrees with brief §0 item 3 (no disagreement to report).
- Entry 1, `Datasheets/Step_3.md`, FULL, 13 lines (wc -l 13), read FIRST. First line "# Kunlun — Datasheet · Step 3"; middle line 7 "|---|---|---|"; last line 13 "names a real deficit to aim at". DONE.
- Entry 2, `00_RUNBOOK.md` 2569-2661, 93 lines, one Read. First line 2569 "# Step 3 — Research, aimed at"; middle line 2615 (47th) "the one least like the others."; last line 2661 is BLANK (checked with sed). DONE.
- Entry 3, `02_Spine.md` FULL, 762 lines (wc -l), four Reads. First line "# Kunlun — ULM Step 2: the spine"; middle line 381 "conditions their work needs.** On the" (indented five spaces; checked with sed); last line 762 "| SP-24 |". DONE.
- Entry 4, `02.2_Step2_Amendment.md` FULL, 641 lines, four Reads. First line "# Kunlun — ULM Step 2 amendment"; middle line 321 "| 166 | **Row 55's third term**"; last line 641 "| *Slips corrected* |". Row 231 at line 467; roots at lines 221-225; row 103 at line 236; row 118 at line 251. DONE.
- Entry 5, `Research_Logs/README.md` FULL, 135 lines. First line "# Research Logs — one per location"; middle line 68 is BLANK (sed); last line 135 "> prevent.*". DONE.
- Entry 6, `DEVELOPER_RULINGS_LOG.md` 2095-2121, 27 lines, one Read. First line 2095 "## `DR-147` · ✅"; middle line 2108 (14th) "| | |" (sed); last line 2121 "| **Files** |". DONE.
- Entry 7, G7 Group 1, spans 41-176 and 202-217 (136 + 16 = 152), one Read per span. First line 41 "## Group G7 profile by quadrant"; middle (76th = line 116) "| # | Contribution to Kunlun | Standing | Unit rows"; last line 217 "| 99 | **WANTED documents**". DONE.
- Entry 8, G7 Group 2, spans 56-218 and 244-260 (163 + 17 = 180). First line 56 "## Group G7 profile"; middle (90th = line 145) BLANK (sed); last line 260 "| 123 | **WANTED documents". DONE.
- Entry 9, G7 Group 3, spans 45-197 and 224-239 (153 + 16 = 169). First line 45 "## Group G7 profile"; middle (85th = line 129) BLANK (sed); last line 239 "| 110 | WANTED documents". DONE.
- Entry 10, G7 Group 4, spans 49-214 and 242-258 (166 + 17 = 183). First line 49 "## Group G7 profile"; middle (92nd = line 140) "### GRUDGING TOLERANCE" (sed); last line 258 "| 117 | The early humans". DONE.
- Entry 11, G7 Group 5, spans 53-214 and 239-251 (162 + 13 = 175). First line 53 "## Group G7 profile"; middle (88th = line 140) "| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, how" (sed); last line 251 "| 110 | **WANTED documents**". DONE.
- Entry 12, G7 Group 6, spans 42-183 and 216-227 (142 + 12 = 154). First line 42 "## Group G7 profile"; middle (77th = line 118) "`DR-147` item 2; stated as a divergence" (sed); last line 227 "| 102 | WANTED documents". DONE.
- Every PROOF field was compared read-only against the source (Read display and sed) before handing back.
- **Process slip, recorded:** I ran `wc -l` once on this output file to count its lines for the receipt. That is against brief §0 item 3, which allows `wc -l` only on listed files. No content changed. (Group 4 caution #115 records the same slip by two of its readers.)

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 | ✅ OPENED |
| 7 | `…/Kunlun/02.2_G7_Group_1.md` | 41–176, 202–217 | ✅ OPENED |
| 8 | `…/Kunlun/02.2_G7_Group_2.md` | 56–218, 244–260 | ✅ OPENED |
| 9 | `…/Kunlun/02.2_G7_Group_3.md` | 45–197, 224–239 | ✅ OPENED |
| 10 | `…/Kunlun/02.2_G7_Group_4.md` | 49–214, 242–258 | ✅ OPENED |
| 11 | `…/Kunlun/02.2_G7_Group_5.md` | 53–214, 239–251 | ✅ OPENED |
| 12 | `…/Kunlun/02.2_G7_Group_6.md` | 42–183, 216–227 | ✅ OPENED |

Nothing else was opened. Two PDFs that WebFetch saved locally were not opened (their fetches failed; see Search log rows 41 and 48). Lines naming other locations (the rulings span, the amendment's labor and back-check rows, the groups' cautions) were read as national canon or method only. The graph hook fired on Read calls and was disregarded under `DR-145` item 2, with `DR-6`. The datasheet (entry 1) is dated: it says the research log does not exist and that Step 2 has not run (lines 8, 12–13). The live spine and amendment (entries 3 and 4) show that Step 2 and its amendment did run. The live sources govern; this matches spine row 87's earlier record.

**Generators used:** **G7** (contract L250, as spine L88–90 cites it; here the whole researched list through the six group files, `DR-138` item 2, `DR-144`); **G4** (contract L247, PARTIAL, as spine L86 and rows 20–23 cite it; with `DR-147` item 2 and `DR-148` item 3 for the closure check); **G3** in support, only where the roots touch CF-4 and row 13 (spine L85–86). G2, G5 and G8 are not used. G1 is deferred and was not opened (`DR-8`).

## Questions researched

| # | Question (own words) | From (amendment row; spine row) |
|--:|---|---|
| 1 | Is the observatory night shift (crews keeping the instrument's hours, day sleeping, quiet at all hours) one practice that spread through the profession, or several places reaching it separately? | amendment row 231, row 103, Q-35; group 2 #85 (line 191), group 1 #61; spine rows 10, 18, RF-13 |
| 2 | Root (a): is the national science foundation really behind official picks 1 and 3 (and the groups' legs joined to it), and what practices does a funder root actually carry? | amendment lines 221–222, row 109, Q-17; spine list (g), row 26 |
| 3 | Root (b): is the deep space network one root (one operator, one network)? | amendment lines 223–224, rows 104, 106 |
| 4 | Does group 4's agency family (#58, #60, #67, #96) touch root (b)? | amendment line 225, REQ-6 |
| 5 | Who is group 3's national science funder, and does it join root (a)? | amendment lines 222–223, Splits (line 632); group 3 #80 |
| 6 | The pairs inside each group left unchecked: group 1 links (vii) and (ix); group 2 #83 (one labeling body); group 5 #72 (the telegraph picks) and #83 (an observatory and the network) | amendment row 231, Q-17 |
| 7 | Is there a real closure grounded only in the excluded category's own safety? | amendment rows 118, 194, RF-2, Q-20; spine rows 5, 58 |
| 8 | The UNVERIFIED lines the contributions lean on: which can be verified, corrected, or left open? | amendment row 217; group cautions G1 #96, G2 #115, G3 #104, G4 #109, G5 #105, G6 #98 |

## Search log

*Strings are verbatim. "Snippet" means the search tool's summary of results; a fact resting only on a snippet is marked so in Findings.*

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|--:|---|---|
| 1 | observatory night assistants sleep during day quiet hours dormitory history astronomers | 1 | ESO Paranal quiet signs and the Residencia; Siding Spring blackout blinds; a Royal Greenwich Observatory "night and day" duty chain (1850s magazine). Used | — |
| 2 | Hale Pohaku quiet hours day sleepers observers Mauna Kea mid-level facility rules | 1 | Only unrelated housing rules and another park's compendium. Not used | QUERY |
| 3 | Mount Wilson Observatory "Monastery" astronomers slept during day night lunch | 1 | Shapley-project blog (Monastery, midnight lunch); CSUN guide (staff sleep during the day); Palomar Monastery with black shades. Used | — |
| 4 | Palomar Monastery named after Mount Wilson Monastery astronomers' dormitory day sleeping | 1 | No naming link found; Palomar and Mount Wilson jointly run as the Hale Observatories until 1980. Used (connection) | SOURCES (for the name) |
| 5 | CHESS Cornell synchrotron users run 24 hours a day shifts beamtime around the clock | 1 | CHESS user guide "We run 24/7"; 8-hour shifts (2020 operations talk). Used | — |
| 6 | Cerro Tololo dormitory astronomers sleep during day "day sleepers" sign quiet | 1 | ESO "Astronomers Sleeping" sign photo, 1969; NOIRLab blog (day sleeping in Arizona and Chile); Symmetry profile (midnight lunches). Used | — |
| 7 | history of the "night assistant" telescope operator profession Lick Mount Wilson observatories origin | 1 | A chief night assistant at Mount Wilson 1915–1949; no origin of the role found. Ornament only | SOURCES (origin) |
| 8 | Siding Spring Observatory lodge astronomers sleep day blackout blinds night life telescope | 1 | ANU feature: blackout blinds for sleeping through the morning; lodge rebuilt 2017. Used | — |
| 9 | NOIRLab operated by AURA under cooperative agreement with the U.S. National Science Foundation Cerro Tololo Kitt Peak | 2 | NOIRLab "About" and AURA pages confirm. Used | — |
| 10 | CHEXS CHESS National Science Foundation award Cornell High Energy Synchrotron Source funding | 2 | Cornell news, 2019: five-year $54M NSF award creating CHEXS; NSF the primary funder. Used | — |
| 11 | NSF 2012 astronomy portfolio review recommended divestment Green Bank Telescope VLBA Kitt Peak telescopes Arecibo | 2 | Physics Today, Physics World, NRAO page, NSF letter. Used | — |
| 12 | Green Bank Observatory founded 1957 National Radio Astronomy Observatory NSF National Radio Quiet Zone 1958 | 2 | NRAO history; GBO facts (mostly NSF-funded; quiet zone 1958). Ornament | — |
| 13 | Deep Space Network three complexes Goldstone Madrid Canberra 120 degrees apart managed by JPL continuous contact handover | 3 | NASA DSN pages: three complexes, about 120° apart, run through JPL's operations center. Handover process not described. Used | SOURCES (handover) |
| 14 | DSS-43 Canberra offline 11 months 2020 upgrade only antenna that can command Voyager 2 | 8 | JPL and NASA releases; The Register 2020. Used | — |
| 15 | Ny-Ålesund radio silence zone geodetic VLBI antenna NASA Norwegian Mapping Authority established | 4 | IVS reports: the mapping authority's observatory since 1994; radio silence of great benefit. Zone's legal basis and any NASA role not found | SOURCES (legal basis) |
| 16 | Deep Space Network ESA ESTRACK cross-support agreement interagency antennas | 4 | ESA: cross-support agreement, March 2007; NASA NTRS 2021. Used | — |
| 17 | International Space Station communications Tracking and Data Relay Satellite Near Space Network SCaN program also manages Deep Space Network | 4 | NASA SCaN pages: one program office over DSN and the near-Earth networks that serve the station. Used | — |
| 18 | DASCH Harvard plate digitization funded National Science Foundation grants | 5 | DASCH project page (NSF grants AST-0407380, -0909073, -1313370); Harvard Gazette 2009. Used | — |
| 19 | NSF Ice Core Facility Denver funded by National Science Foundation; 109th Airlift Wing LC-130 NSF Greenland ice core camps logistics | 5 | NSF and USGS pages: NSF funds, USGS operates. Airlift half: nothing specific. Used (half) | SOURCES (airlift half) |
| 20 | Alice Springs Telegraph Station sited at waterhole Overland Telegraph 1872 repeater station staff operated around the clock | 6 | Waterhole siting (1871 survey); one of 12 repeater stations. No around-the-clock staffing found. Used (siting) | SOURCES (staffing) |
| 21 | Heart's Content cable station Anglo-American Telegraph Company Valentia staff operators shifts day and night | 6 | The station was the Anglo-American Telegraph Company's; Western Union from 1912. No shift pattern. Used (operator) | SOURCES (shifts) |
| 22 | Overland Telegraph Line built by South Australian government Charles Todd connected at Darwin British Australian Telegraph Company submarine cable Pender | 6 | Government of South Australia paid for and built the line; the submarine cable was a separate company's. "Pender" not found. Used | SOURCES (Pender) |
| 23 | Jodrell Bank Lovell telescope tracked Sputnik rocket 1957 Pioneer 5 1960 tracking paid off debt | 6 | Radar on the carrier rocket, 11 or 12 Oct 1957; Pioneer 5 in 1960; debt paid off by a donor. Used | — |
| 24 | Deep Space Network established December 1963 Deep Space Instrumentation Facility 1958 JPL history | 3, 6 | NASA and JPL: DSN formed 24 Dec 1963 from 1958 roots. Used | — |
| 25 | Montserrat exclusion zone 1997 pyroclastic flow 19 people killed had entered exclusion zone farming | 7 | Eyewitness study (Bristol); a geological memoir (enforcement made mandatory after the deaths); Explorersweb. Used | — |
| 26 | Wittenoom asbestos town closed degazetted 2007 government removed residents health risk deaths miners | 7 | State government statements 2006, 2007, 2019, 2022; Wikipedia. Used | — |
| 27 | Fukushima Daiichi robots sent inside reactor containment radiation lethal to humans workers cannot enter | 7 | IEEE Spectrum, PCWorld, phys.org: dose rates too high for people; robots sent in. Used | — |
| 28 | Montserrat exclusion zone legally enforced after June 1997 deaths Emergency Powers order police | 7 | Government notices: a 1997 police curfew; a 1995 emergency notice; a 2007 report that entry is prosecuted. The order's text was not found. Near-duplicate of 25, logged as such | SOURCES (order text) |
| 29 | UAW v. Johnson Controls 1991 fetal protection policy excluded women from lead exposure jobs Supreme Court | 7 | 20 March 1991 ruling, 6–3: the policy was sex discrimination. Used | — |
| 30 | bristlecone pine continuous tree-ring chronology length years White Mountains radiocarbon calibration Ferguson | 8 | Lengths by year: 7,104; 7,484; 8,680 years; back to 6700 BC. Used | — |
| 31 | Capanna Regina Margherita hut open season June September closed winter Monte Rosa 4554 m laboratory | 8 | Closed in winter; managed season mid-June to mid-September. Used | — |
| 32 | Chacaltaya air shower experiment MIT Bruno Rossi BASJE Bolivian Air Shower Joint Experiment began | 6, 8 | CERN Courier and arXiv: MIT, Tokyo's INS and La Paz groups joined in 1958; data from the early 1960s. Used | — |
| 33 | Harvard plate stacks "Menzel gap" 1953 1968 patrol photography stopped decision | 8 | Scientific American and Harvard Plate Stacks: a gap of about 13 years from 1953. Used | — |
| 34 | Sonneberg Observatory plate archive number of plates second largest used to cover Harvard Menzel gap | 8 | About 275,000–300,000 plates; no link to the gap found. Used (count) | SOURCES (gap link) |
| 35 | Svalbard Satellite Station SvalSat number of antennas 2024 polar orbiting satellites every orbit Platåberget | 8 | ESA, August 2024: over 160 antennas. 2023 impact study: 358 after the expansion. Every revolution of polar orbiters. Used | — |
| 36 | Ilha da Queimada Grande Brazilian Navy prohibits visits reason danger venomous snakes public safety conservation ICMBio | 7 | Wikipedia: closed "for the protection of both people and snakes"; a doctor at sanctioned visits (Vice). Used | — |
| 37 | Great St Bernard Hospice meteorological observations since 1817 canons published Bibliothèque universelle Geneva | 8 | Bern 2020 volume on the 1817–1863 series; Copernicus 2019 gives 1819. Where it was published: not found | SOURCES (venue) |
| 38 | Lovell Telescope Grade I listed 1988; Goonhilly Antenna One Arthur Grade II listed deep space revival | 8 | Historic England: Lovell Grade I, 13 July 1988; Goonhilly No. 1 Grade II*, 2003; a 2017 government blog says II. Used | — |
| 39 | International Dark Sky Places designation body DarkSky International reserves Aoraki Mackenzie Pic du Midi Flagstaff first dark sky city | 6 | One body (founded 1988) designates all; Flagstaff 2001; Aoraki Mackenzie 2012; Pic du Midi 2013. Used | — |
| 40 | HI-SEAS Mauna Loa habitat operated by University of Hawaii funded by NASA Human Research Program | 6 | University of Hawaii news: missions II–VI funded through NASA's Human Research Program; later a different operator (Wikipedia). Used | — |

**Pages fetched (rows 41–50):**

| # | URL | What it gave | Use |
|--:|---|---|---|
| 41 | https://calteches.library.caltech.edu/2719/1/palomar.pdf | Compressed PDF; no text readable by the tool | NOT USED (TOOL); Documents wanted |
| 42 | https://harlowshapley.org/blog/2021/6/28/my-mount-wilson-discoveries?format=amp | 301 redirect | NOT USED (redirect, followed at row 43) |
| 43 | http://harlowshapley.org/blog/2021/6/28/my-mount-wilson-discoveries | Monastery compound; midnight lunch; the night assistant's half hour (S. Ojha, 2021-07-23) | CHANGES (finding 1) |
| 44 | https://www.eso.org/public/images/lso_dormitories_03-69/ | "The sign says Astronomers Sleeping … March, 1969" | CHANGES (findings 1, 3) |
| 45 | https://noirlab.edu/public/blog/a-day-in-the-life-of-an-observatory | Empty page returned | NOT USED (TOOL); its snippet only (row 6) |
| 46 | https://www.jb.man.ac.uk/history/tracking/part1.html | Rocket detected 12 Oct 1957; the US Air Force and its contractor STL paid to use the telescope; a donor paid off the debt (S. Grahn; updated 2008-09-16) | CHANGES (finding 17) |
| 47 | https://explorersweb.com/the-pompeii-of-the-caribbean-montserrat-and-its-exclusion-zone/ | 19 killed in 1997, "the final straw"; zone closed to the public; police permits for certified tours (K. De Abreu, 2022-11-27) | CHANGES (finding 23) |
| 48 | https://nora.nerc.ac.uk/511955/1/Geological%20Society%2C%20London%2C%20Memoirs-2014-Sword-Daniels-471-88.pdf | Compressed PDF; no text readable by the tool | NOT USED (TOOL); its snippet only (row 25); Documents wanted |
| 49 | https://www.foxweather.com/lifestyle/scientists-soldiers-visit-island-venomous-snakes | Stresses the danger to people; only scientists and soldiers may land (K. Sullivan, 2026-08-13) | CHANGES (finding 25) |
| 50 | https://en.wikipedia.org/wiki/Ilha_da_Queimada_Grande | "closed to the public for the protection of both people and snakes"; "to protect human and snake life"; protected area created 1985; no yearly decline figure | CHANGES (finding 25); NOT USED for the decline line |

## Findings

*Standing: VERIFIED = two independent sources; ONE SOURCE; UNVERIFIED. Where a group leg's real-world identity is inferred from its group row's description (the unit files that hold the key are not on this list), the inference is marked "leg inferred". It is never written as fact (REQ-1).*

| # | Q | Finding | Source(s) (page date) | Standing | Bears on, how | Changes or ornament |
|--:|--:|---|---|---|---|---|
| 1 | 1 | The night pattern is real and widespread: at Mount Wilson (early 20th century), observers worked the dark hours, a night assistant kept the telescope, a midnight lunch broke the night, and staff lived at a compound and slept by day. ESO's La Silla posted an "Astronomers Sleeping" sign by 1969. NOIRLab's Arizona and Chile sites, Cerro Tololo, Paranal and Siding Spring have observers sleeping on site by day, with quiet signs or blackout blinds. | harlowshapley.org (2021-07-23); CSUN guide (snippet); eso.org lso_dormitories_03-69 (photo 1969); noirlab.edu blog (2023-04-26, snippet); symmetrymagazine.org (2013-04, snippet); science.anu.edu.au (snippet) | VERIFIED | Row 103 ADDS legs; amendment rows 51, 77 SUPPORT | CHANGES (the legs to check against) |
| 2 | 1 | Connection, one institution: Mount Wilson and Palomar were run jointly as the Hale Observatories until 1980, so a shared form there (both have a "Monastery" for day rest) is one root. Connection, one program: NOIRLab's Arizona and Chile sites are one operator's. | caltech.edu Palomar history (snippet); wikiwand Palomar (snippet); noirlab.edu/public/about | ONE SOURCE (joint administration; snippets of two summaries) | Row 103's diffusion caution CONFIRMED inside institutions | CHANGES |
| 3 | 1 | Connection, across institutions: ESO (an intergovernmental body, sign by 1969) and ANU's Siding Spring hold the same rest pattern. No source found ties their arrangement to the US observatories. | eso.org (1969 photo); science.anu.edu.au | ONE SOURCE per leg | Row 103: a diffused single practice is NOT shown across institutions | CHANGES |
| 4 | 1 | CHESS runs 24/7 in 8-hour shifts because the machine runs, not because of the sky. So group 1's NOIRLab–CHESS pair (#61) gives two reasons: they share a funder, not a reason. | chess.cornell.edu Prospective User Guide; CHESS operations talk, 2020-06-08 (one publisher) | ONE SOURCE | Group 1 #61 NARROWS: CHESS leg a different reason | CHANGES |
| 5 | 1 | The shared reason at every optical leg is physical: observing by light happens in the dark hours, so each observatory meets the same forcing on its own, as group 1 #68 says of altitude. The caution "one diffused practice" therefore fits inside institutions (finding 2) and does not fit across them (finding 3). The diffusion is neither confirmed nor ruled out as the general explanation; the night shift is better read as a physical forcing than as a cultural convergence. | inference on findings 1–4 | UNVERIFIED (reasoned) | Row 103 and Q-35: NARROWS (see Q-1) | CHANGES |
| 6 | 2 | NOIRLab (Kitt Peak and Cerro Tololo among its programs) is run by AURA under a cooperative agreement with the US NSF. | noirlab.edu/public/about; aura-astronomy.org (brochure 2026) | VERIFIED | Root (a): pick 1 CONFIRMED; group 2 #97's Tololo half joins it | CHANGES (file-recorded → verified) |
| 7 | 2 | The CHEXS of pick 3 is the Center for High Energy X-ray Sciences at CHESS, created by a five-year $54M NSF award (2019); NSF remains the primary funder. | news.cornell.edu node/312371 (2019); cornellsun.com (2019-08) | VERIFIED | Root (a): pick 3 CONFIRMED; spine row 26's two notes are one funder | CHANGES |
| 8 | 2 | Green Bank: NRAO founded there 1956, dedicated 1957; a national radio quiet zone set in 1958; the observatory is mostly NSF-funded. | science.nrao.edu history; greenbankobservatory.org facts | VERIFIED | Group 2 #97's #18 "founded as that foundation's site": consistent (leg inferred) | ORNAMENT |
| 9 | 2 | One payer's single review reached several sites at once. NSF's 2012 Astronomy Portfolio Review recommended divesting the Mayall, WIYN and 2.1-m telescopes at Kitt Peak, plus the Green Bank Telescope, the VLBA and McMath-Pierce, before FY17. NSF later named Arecibo, Sacramento Peak and Green Bank for impact statements. | physicstoday.aip.org; physicsworld.com (2012); science.nrao.edu 2012-nsf-portfolio-review; nsf.gov divestment letter | VERIFIED | Row 109: legs on root (a) are ONE decision and count once (A's split reading SUPPORTED); rows 31, 61, 166 (decided closure) ADD a real mechanism | CHANGES |
| 10 | 5 | NSF funded DASCH, the digitizing of the Harvard plates, from 2004 (grants AST-0407380, AST-0909073, AST-1313370). | hea-www.harvard.edu/DASCH/project.php; news.harvard.edu (2009-07) | VERIFIED | Group 3 #80 "paid #42's digitizing" matches NSF (leg inferred) | CHANGES |
| 11 | 5 | The NSF Ice Core Facility (opened 1993 as the National Ice Core Laboratory) is funded by NSF and run by the USGS. So group 3's funder description matches NSF on two of its five legs; the funder is not named on any admitted line. | nsf.gov; usgs.gov; icecores.org | VERIFIED (the facts); the join is ONE SOURCE-grade inference | Root (a) and group 3's funder: PROBABLY one; stays open until K06 RF-13 is read (REQ-1). If joined, group 3 #69 goes 4 → 3 and #70 goes 5 → 4 (amendment rows 99, 102) | CHANGES |
| 12 | 3 | The deep space network is one network: three complexes (Goldstone, Robledo de Chavela near Madrid, near Canberra), about 120° apart, run through JPL's operations center, formally formed on 24 Dec 1963 from 1958 roots. | nasa.gov DSN complexes; jpl.nasa.gov 50 years; nasa.gov image-article Dec 1963 | VERIFIED | Root (b) CONFIRMED as one root | CHANGES |
| 13 | 3 | How contact passes from one complex to the next is not described in any source found. | — | UNVERIFIED (NOT FOUND) | Amendment rows 52, 136 (handover form) stay conditional | ORNAMENT (a null) |
| 14 | 4 | NASA's SCaN program office directs the deep space network and the near-Earth networks that serve the space station (from May 2006). | nasa.gov SCaN networks; eoportal.org SCaN | VERIFIED | If group 4's agency family is NASA's (#60 is the station, group 4 line 172), it touches root (b) at agency level | CHANGES |
| 15 | 4 | NASA's network and ESA's network have had a cross-support agreement since March 2007. | esa.int SEM5BCT4LZE; ntrs.nasa.gov 20210008392 | VERIFIED | If the family is another agency's, a tie to root (b) still exists at agency level. Checked against amendment rows 96–118: no convergence row holds a leg from both group 4's family and root (b), so **no count changes**. The family's identity stays open | CHANGES (closes "unchecked" to "agency touch; no shared practice row") |
| 16 | 4 | Ny-Ålesund's (real-world) geodetic observatory is Norway's mapping authority's, operating since 1994; local radio silence is "of great benefit" to its VLBI. No NASA founding role was found. | ivscc.gsfc.nasa.gov ar2010 nsnyal; GM2010 slides | ONE SOURCE | Group 4 #82's #58 quiet zone (leg inferred) | ORNAMENT |
| 17 | 6 | The Lovell telescope's radar detected the Sputnik carrier rocket on 12 Oct 1957 (UNESCO gives 11 Oct); the US Air Force and its contractor paid to use it; tracking led, perhaps indirectly, to a donation clearing its debt. This predates the network (1963) and NASA's taking over JPL (Dec 1958). | jb.man.ac.uk history (2008-09-16); unesco.org.uk; webofstories (Lovell's account) | VERIFIED | Group 5 #83: the observatory's contact work began before root (b) and outside it, so the pair shares a customer, not an origin. 1 → **2 candidate** (if #74 is this telescope, leg inferred from group 5 #70) | CHANGES |
| 18 | 6 | The repeater station at Alice Springs (real-world) was sited at a waterhole (1871 survey) on a line built and paid for by the government of South Australia under Todd; the submarine link to it was another company's. | nma.gov.au; en.wikipedia.org Overland Telegraph; ntlis.nt.gov.au | VERIFIED | Group 5 #72: if #72 is this station (leg inferred: "a settlement that grew from a signal post; siting reason water"), its operator differs from the Atlantic cable root. Amendment row 104: 3 → **4 candidate** | CHANGES |
| 19 | 6 | The Heart's Content station was the Anglo-American Telegraph Company's (Western Union from 1912). Shift patterns there and at Valentia: not found. | en.wikipedia.org Heart's Content; historicplaces.ca | VERIFIED | Finding 18's contrast; round-the-clock attendance unconfirmed at either | ORNAMENT |
| 20 | 6 | HI-SEAS: led by the University of Hawaii at Mānoa; missions II–VI were funded through NASA's Human Research Program; later campaigns have no direct NASA tie. | hawaii.edu news (2013, 2017); wikipedia HI-SEAS | VERIFIED | Group 1 link (ix) ANSWERED in part: a NASA tie (root (b)'s agency), not NSF; no counted group 1 practice rests on it | CHANGES |
| 21 | 6 | The air-shower experiment at Chacaltaya (BASJE) joined MIT, Tokyo's INS and La Paz groups (1958 proposal; data from the early 1960s; Rossi of MIT). | cerncourier.com high-energies-and-high-altitudes; arxiv 1207.4827 | VERIFIED | Group 1 link (vii): UNVERIFIED → verified in outline (MIT helped begin it, jointly with others); no count rests on it | CHANGES |
| 22 | 6 | One body designates dark-sky places (founded 1988; Flagstaff the first such place, 2001; Aoraki Mackenzie reserve 2012; Pic du Midi 2013). | wikipedia DarkSky International; darksky.org Aoraki Mackenzie | VERIFIED | Group 2 #83's "designation counts once" SUPPORTED (legs inferred) | ORNAMENT |
| 23 | 7 | Montserrat: on 25 June 1997, pyroclastic flows killed 19 people inside the exclusion zone, where about 80 were present despite official efforts. Enforcement became mandatory only after those deaths. Today the public is excluded, with police permits for certified tours and entry for monitoring. | research-information.bris.ac.uk (eyewitness study); explorersweb.com (2022-11-27); geological memoir 2014 (snippet); jamaicaobserver.com (2007-01-08) | VERIFIED | Row 118, RF-2 NARROWED to the picks: outside them a closure grounded in the excluded people's own safety exists, and it hardened after deaths, the shape `DR-148` item 3 gives Kunlun's ban | CHANGES |
| 24 | 7 | Wittenoom: services withdrawn and the town degazetted (June 2007) for an unacceptable public health risk from asbestos fibres; a 2022 act closed it by compulsory acquisition; the last residents were evicted. | wa.gov.au statements (2007-09-28, 2019-03-20, 2022-03-24); en.wikipedia.org Wittenoom | VERIFIED | Same as finding 23; adds a failure form, holdouts (does not carry: L91 leaves no holdout) | CHANGES |
| 25 | 7 | Queimada Grande, a group 6 pick, is closed "for the protection of both people and snakes"; its navy closed it "to protect human and snake life"; sanctioned visits must bring a doctor. | en.wikipedia.org Ilha da Queimada Grande; foxweather.com (2026-08-13); vice.com (snippet) | VERIFIED | Group 6 #69 and amendment row 118 CONTRADICTED in part: one pick's closure rests **partly** on the excluded people's own safety (a mixed reason, not "only") | CHANGES |
| 26 | 7 | Inside Fukushima Daiichi's containments, dose rates of 5–10 Sv/h (up to 25) were measured; people may not enter, and robots do the work. | spectrum.ieee.org; pcworld.com; phys.org (2015-04) | VERIFIED | A robot-only space closed to humans for their safety alone; its robots are tools, not residents | ORNAMENT |
| 27 | 7 | A fetal-protection policy excluding fertile women from lead work was struck down on 20 March 1991 (6–3) as sex discrimination. | osha.gov (1991-07-11); quimbee.com; ebsco.com | VERIFIED | Phase 7 caution: an exclusion "for their own safety" stands where the hazard is absolute, and is contested where the excluded could choose | ORNAMENT |
| 28 | 8 | DSS-43 at Canberra, the only antenna able to command Voyager 2, was offline from March 2020 for about 11 months; test commands went out on 29 Oct 2020; it returned in February 2021. | jpl.nasa.gov (2020); nasa.gov; theregister.com (2020-03-05) | VERIFIED | Group 5 row 1's "~11-month outage": UNVERIFIED → **verified**, if K12 row 15 is this antenna (leg inferred) | CHANGES |
| 29 | 8 | A station at about 78°N sees every revolution of polar orbiters. Its antenna count is disputed: "over 160" (ESA, Aug 2024) against 358 after the expansion (2023 impact filing). | snl.no; esa.int KSAT image (2024-08); sysselmesteren.no (2023) | VERIFIED (mechanism); the count is two sources in conflict | Group 5 row 2: mechanism SUPPORTED; "the 2024 count" CORRECTED to a figure in dispute | CHANGES |
| 30 | 8 | The Harvard patrol was suspended in 1953, leaving the "Menzel gap" of about 13 years. "About 250,000 untouched plates" was not confirmed. No source found that another archive filled the gap. | scientificamerican.com dasch-harvard-stacks; platestacks.cfa.harvard.edu | VERIFIED (gap); UNVERIFIED (the figure) | Group 3 #27 / amendment row 43: a gap made by decision SUPPORTED; its UNVERIFIED figure stays so | CHANGES |
| 31 | 8 | The Sonneberg plate archive holds about 275,000–300,000 plates (figures vary by year). | en.wikipedia.org Sonneberg; escience.aip.de (2016) | VERIFIED | Possibly the source of "about 250,000" (UNVERIFIED) | ORNAMENT |
| 32 | 8 | The Great St Bernard weather series is real (1817–1863 in a 2020 Bern volume; "back to 1819" in a 2019 paper). Where it was published in the 1800s: not found. | boris.unibe.ch 144923 (2020); cp.copernicus.org 15/1345 (2019) | VERIFIED (series); venue UNVERIFIED | Group 5 row 15's "the series publication" stays UNVERIFIED; start year in conflict | ORNAMENT |
| 33 | 8 | The Lovell telescope is Grade I, listed 13 July 1988. Goonhilly's Antenna No. 1 is Grade II* (listed 2003); a 2017 government blog says II. | historicengland.org.uk 1221685, 1350341; space.blog.gov.uk (2017-07-24) | VERIFIED (Lovell); ONE SOURCE with a conflict (Goonhilly) | Group 5 row 6's "the listing grade" checkable once the leg is named | CHANGES |
| 34 | 8 | Capanna Margherita (4,554 m) is closed in winter, with an unmanaged winter room; its managed season runs mid-June to mid-September (dates vary each year). | alagna.it; planetmountain.com | VERIFIED | Group 1 #25's season dates: verified, if the "real station" is this hut (leg inferred: K01's Monte Rosa hut, group 1 #60) | CHANGES |
| 35 | 8 | The White Mountains bristlecone chronology grew by publication date: 7,104 years (1969), 7,484 (1970), 8,680 (1980); continuous to 6700 BC (1983); about 500 dated samples had gone to radiocarbon labs by 1969. | ltrr.arizona.edu (Ferguson 1980; Ferguson and Graybill 1985); Radiocarbon progress report (1983) | VERIFIED (lengths differ by year) | Group 1 #13 (K01 row 40's chronology): applies only if that row is this chronology; mapping open | ORNAMENT |

**Tally:** 35 findings: 29 VERIFIED, 4 ONE SOURCE (2, 3, 4, 16), 2 UNVERIFIED (5, 13). 25 CHANGE something (1–7, 9–12, 14, 15, 17, 18, 20, 21, 23–25, 28–30, 33, 34); 10 are ORNAMENT (8, 13, 16, 19, 22, 26, 27, 31, 32, 35; finding 13 is a null).

## What it causes

*Research consequences for Step 3B and the phases; none is a phase finding.*

| From | First | Second | Third |
|---|---|---|---|
| 1–5 (night shift) | Where the sky alternates, the crew's rest is pushed into the day by the sky itself | At Kunlun the polar night (~131 days) has no daytime to push rest into; every hour is dark and observing hours are all hours | So the split between the observing crew's rest and the city's clock-kept night is set by agreement, not by the sky: the night shift there is a rota, and the cost of row 77 (the keepers on another clock) falls on the rota's design. For Phase 2 and Phase 7, held for Step 3B |
| 4 | A reactor-style machine shift (CHESS) runs on the machine's schedule | A relay or archive at Kunlun would run on its own counterparty's schedule (amendment row 51) | The city may hold two or more round-the-clock regimes with different reasons; a count that merges them claims too much |
| 6, 7, 9 | Picks 1 and 3 answer to one payer that reviews yearly and divests | Practices that payer decides (divestment, digitizing, review) count once across its legs | For Kunlun, row 31's "what a parent pays for, a parent can end" has one real mechanism behind several legs, not several; the decided-closure term (amendment row 166) gains a real precedent from one root, so it weighs as one case |
| 11 | Group 3's funder is probably root (a) | Group 3 #69 and #70 each lose one root | Amendment rows 99 and 102 keep their written counts (already the lower ones), but their "provisional" upper sums fall by one |
| 14, 15 | Group 4's family touches root (b) at agency level | No counted practice row holds legs from both | Counts stand; the check closes as "agency touch, no shared practice" until the family is named |
| 17, 18 | Two pairs inside group 5 look independent on real-world dates and operators | Amendment row 104 could rise from 3 to 4, and group 5 #83 from 1 to 2 | Both only once the unit files confirm which places the legs are (REQ-1); until then the counts that claim least stand |
| 23–25 | Closures for the excluded people's own safety exist, and one hardened after deaths | Row 118's shared negative holds for the picks only, and one pick is a mixed case | Kunlun's ban keeps its own basis (`DR-148` item 3; spec L91). Phase 7 gains real forms (permit entry for monitors only, enforcement after deaths, removal of holdouts), as forms and never as reasons. Its divergence: L91's lethality leaves no holdout and needs no patrol of residents |
| 28, 29 | The relay strand's real cases are now dated | "Only path" and "every revolution" are real mechanisms | They bear on amendment row 5 (users judge at the far end) and on `DR-147` item 2(a)'s "positioning for radio" as a candidate ground. The latitude physics (Kunlun at ~80°S) goes to Step 3B (bundle 1's physics) |

## Divergences, cautions and convergence

- **Kunlun need not follow:** the observatories' day sleeping (a human body's sleep; Kunlun's residents recharge, and its dark season is continuous); CHESS's 8-hour shifts; Montserrat's certified tours and maritime zones (no visitor may come); Wittenoom's evictions (no human lives there to evict); Fukushima's robots as tools (Kunlun's robots are residents); the Johnson Controls dispute (law waits for the DCI).
- **Vivid details cut:** the midnight lunch's two eggs; the "Astronomers Sleeping" sign as a prop; the Lovell donor's telephone call; the snakes. None follows from a Kunlun line.
- **Convergence, connection checked:** the night pattern appears in at least three institutionally separate roots (the Hale Observatories once; NOIRLab once; ESO; ANU), the reason forced by the sky at each. Written as a forcing, not a cultural convergence (Q-1). Closures for the excluded people's own safety appear at Montserrat, Wittenoom and Fukushima: unconnected places with different hazards (volcanic, mineral, radiological) and the same reason. Three roots: evidence for the ban's *form* only. Its basis stands on Kunlun's own lines (`DR-148` item 3).
- **Operator sources:** no source about the real station at Kunlun's site, its operator or its national program was opened or used. The national science foundation, ESA, ESO, NASA and the other bodies named are pick facts only (`DR-19`). Montserrat, Wittenoom and Fukushima are real-world comparables, never a cause or a tie.
- **Names:** real-world place names appear only as real-world facts; no location of this universe and no demonym is written outside URLs and the verbatim search strings.

## Dead ends

| # | Dead end | Died at |
|--:|---|---|
| 1 | Mid-level facility rules by query (row 2) | QUERY (re-frame through the unit file's own source: REQ-1) |
| 2 | Why Palomar's dorm is called the Monastery (row 4) | SOURCES |
| 3 | Origin of the night-assistant role (row 7) | SOURCES |
| 4 | How the network hands contact from one complex to the next (row 13) | SOURCES |
| 5 | The legal basis and date of Ny-Ålesund's (real-world) radio silence (row 15) | SOURCES |
| 6 | Airlift for the ice camps (row 19, second half) | SOURCES |
| 7 | Around-the-clock staffing at the telegraph stations (rows 20, 21) | SOURCES |
| 8 | Montserrat's emergency order text (row 28) | SOURCES |
| 9 | "About 250,000 untouched plates"; an archive filling the gap (rows 33, 34) | SOURCES |
| 10 | Where the hospice series was published (row 37) | SOURCES |
| 11 | Palomar PDF; memoir PDF; NOIRLab blog page (fetch rows 41, 45, 48) | TOOL |

## Open threads

1. **Leg identities.** Many legs (group 2's #7/#8, #13–#20, #78; group 3's #25–#47; group 4's #58–#97; group 5's #63–#74) cannot be named from admitted lines. Their keys would turn findings 8, 10, 11, 16–18, 22, 28, 33–35 from "leg inferred" into checked counts.
2. **Group 1 link (viii)** (the brotherhoods' region against the La Paz institutes and group 1's K02 highland picks): not researched in this unit. It might yield whether amendment row 98's "up to 6" can rise.
3. **Group 2 #88** (a foreign donor linking #10 to another observatory) and **group 2 #89** (#13's closure reason): not researched. They might move rows 108 and 109.
4. **Group 6 pairs** (#58–#68, row 67's formation count): none run here. They might yield Step 3.6 material on relearning from print.
5. **Finding 5's counting rule:** whether a physically forced practice counts as convergence. This might reset amendment row 103 and the comparable rows 96 and 116.
6. **The latitude physics:** whether a station near 80°S sees every pass of polar orbiters. Step 3B, with bundle 1 (it might ground `DR-147` item 2(a)'s "positioning for radio").
7. **The other UNVERIFIED lines** not reached: group 1 #39 (survival mode; 60% of power), #29 (~4,150 m), #31 (the cook); group 2's K04 list (the 37-year technician; the polar-year volume count); group 3's one-tenth share; group 4's 1980s policy clause; group 6's Athos and Bali lines. Each would move one standing mark.

## Documents wanted

| URL | What it would answer |
|---|---|
| https://calteches.library.caltech.edu/2719/1/palomar.pdf | Whether Palomar's day-rest dorm was modeled on Mount Wilson's (finding 2) |
| https://nora.nerc.ac.uk/511955/1/Geological%20Society%2C%20London%2C%20Memoirs-2014-Sword-Daniels-471-88.pdf | The exact wording and date of Montserrat's enforcement after 1997 (finding 23) |
| https://research-information.bris.ac.uk/en/publications/eyewitness-accounts-of-the-25-june-1997-pyroclastic-flows-and-sur/ | Why people were in the zone; how the ban was obeyed (finding 23) |
| https://boris.unibe.ch/144923 | The hospice series' start year and publication venue (finding 32) |

## Sites that refused

None refused. Two PDFs and one blog page returned no readable text (TOOL; dead end 11). No mirror or cached copy was tried.

## HANDED FORWARD

| # | Target | Row handed forward | Findings |
|--:|---|---|---|
| 1 | **Step 3B** | Amendment row 103: the night shift is forced by the sky; it is diffused inside institutions and not shown to be diffused across them; the count rule is Q-1 | 1–5 |
| 2 | **Step 3B** | Roots: (a) confirmed for picks 1 and 3 and Tololo; one payer's review counts once in row 109; group 3's funder probably (a) | 6, 7, 9–11 |
| 3 | **Step 3B** | Root (b) confirmed; group 4's family touches it at agency level only; group 5 #72 and #83 candidates for independence | 12, 14, 15, 17, 18 |
| 4 | **Step 3B** | Row 118 and RF-2 narrowed to the picks; Queimada Grande a mixed case | 23–25 |
| 5 | **Step 3B** | UNVERIFIED lines verified or corrected (DSS-43; the station antenna count; Menzel gap; hut season; listing grades; BASJE; HI-SEAS) | 20, 21, 28–30, 33, 34 |
| 6 | **Phase 2** | The rota through the polar night: the crew's hours are all hours, set by agreement | 1, 5 |
| 7 | **Phase 7** | Real forms for a protective ban (monitor-only entry, enforcement hardened after deaths), never its reasons; law waits for the DCI | 23–27 |

## Questions for the developer, reserved findings and requests

**Questions (every recommended answer PROVISIONAL):**
- **Q-1. How is a practice that the sky forces at every site (the night shift) counted under `DR-141` item 3?** *Recommended (PROVISIONAL):* as a physical forcing that grounds the mechanism, like amendment row 117, not as a convergence count. Row 103 stays at 1, and its note changes from "unchecked diffusion" to "diffused inside institutions, forced by the sky across them".
- **Q-2. Does a shared funder make places one root for a practice the funder did not shape?** *Recommended (PROVISIONAL):* once only for practices the funder decides (reviews, divestment, digitizing, booking); not for practices forced by physics or by a machine's schedule.
- **Q-3. Row 109: do root-(a) legs count once?** *Recommended (PROVISIONAL):* yes; one review reached them together (finding 9).
- **Q-4. Group 3's funder: join root (a)?** *Recommended (PROVISIONAL):* join provisionally; confirm against K06 RF-13's named funder before Step 3B writes it.
- **Q-5. RF-2 and row 118's wording.** *Recommended (PROVISIONAL):* "No pick closes a place for the excluded category's safety alone; one (group 6's island) closes it for both people and its wildlife; outside the picks such closures exist (findings 23–26) and serve Phase 7 as forms only."
- **Q-6. May a reader infer a leg's real-world identity from its group row?** *Recommended (PROVISIONAL):* no; mark it "leg inferred", as here, and confirm it from the unit file (REQ-1).

**Reserved findings (found, not adopted):**
- **RF-1.** At Kunlun the observing crew's hours are all hours for ~131 days, so the human night-shift form does not carry (not adopted; Phase 2).
- **RF-2.** A station at high latitude sees polar orbiters on every revolution (finding 29); a candidate ground for `DR-147` item 2(a), pending Step 3B's latitude physics.
- **RF-3.** An exclusion grounded in safety is contested where the hazard is graded (finding 27); Kunlun's rests on lethality (L91). A caution for Phase 7 only.

**Requests:**
- **REQ-1.** The unit files' place keys (K03–K16 pick numbers; K06 RF-13; K11 RF-14; group 5's #63–#74) for the legs marked "leg inferred". *Holds back:* findings 8, 10, 11, 16–18, 22, 28, 33–35 from changing counts. *Sensitivity:* moderate.
- **REQ-2.** The Documents wanted, through the developer only. *Sensitivity:* low.
- **REQ-3.** To the orchestrator: the graph hook fired on Read calls and was disregarded under `DR-145` item 2, with `DR-6`. *Sensitivity:* low.

## PROOF blocks

*No positional line below carries a forbidden name, so no EXEMPT line is needed and nothing follows the final QUOTE.*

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
QUOTE: It sits beside `DEC-594`: places that share a root (one source, one diffused practice, one connection) count once; places that reached the same practice independently, for the same reason, each count as evidence.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **(g) The shared-root check:** picks 1 and 3 carry the same authority note; whether any picks share a root is Step 3's to establish, and places sharing a root count once (`DR-141` item 3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: G3's national funder (G3 #80, RF-8) is not identified in its file: **open, not joined.**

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
QUOTE: Until it is answered, the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form, and invents no mechanism, rite, place layout or monument.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_1.md
LRANGE: 41-176,202-217
LINES: 152
L1: ## Group G7 profile by quadrant
LMID: | # | Contribution to Kunlun | Standing | Unit rows (research lines) | Spine rows, and how | Src |
LLAST: | 99 | **WANTED documents** (for the developer; not fetched by any other route; none overturns a row) | **Hale Pōhaku, across two units:** its current house rules (KUN row 84); its final and 2025–2026 environmental assessments and its 1980 master plan (K01 row 84). The lab's budget documents; life in the NOIRLab base compound and its mountain dormitory; CHESS users between shifts; Kitt Peak since the 2022 fire; the defense lab's daily life; the 2022 act's text (KUN). The Gemini observer's guide; the station histories; the alpine club's regulation and hut operator pages; the hut research slide deck; the 1988 volume on the La Paz institute; a truth commission chapter (K01). A journal article, a 2009 public-health paper and a medical-college article; Heinicke et al. 2021; a 2021 national weather-service report; two 2021 pieces; the remaining chapters of one ethnography; the palace books (K02) | KUN row 84, REQ-7; K01 row 84, REQ-6; K02 CA-8, REQ-4 | A C-13; B 188; C 296 |
QUOTE: *`DR-141` item 3 (entry 1 L2620): unconnected places, same practice, same reason, count separately; a shared root counts once.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_2.md
LRANGE: 56-218,244-260
LINES: 180
L1: ## Group G7 profile by quadrant
LMID: 
LLAST: | 123 | **WANTED documents that would change a contribution** | K03: staff-conditions brochures, the Pic du Midi winter-life books, the Lick oral histories, the Mount Wilson accounts, the SAO 50-year book, the protection-zone page. K04: the HFSJG statutes and contamination page, Diener 2022, the Sonnblick yearbooks, Böhm 1986, the Ben Nevis books and fund accounts, the Mount Washington reports, the 1957 data-center guide, the drifting station's report. K05: the Mackenzie lighting chapter, Flagstaff's 2026 slides, the Mt John handbook, the La Palma staff guide, the Green Bank thesis, radio monitoring at La Palma, the Karoo park plan, the 2024 household survey, the mining declaration. **Through the developer; no shell downloads** (REQ-9). | K03 row 91; K04 Cautions (WANTED), REQ-3; K05 row 115, REQ-6 | A 108 · B 228 · C 316 |
QUOTE: **Caution, unchecked:** the observatory night shift could be one practice diffused across the profession, as K03 conv 55 found for remote observing.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_3.md
LRANGE: 45-197,224-239
LINES: 169
L1: ## Group G7 profile by quadrant
LMID: 
LLAST: | 110 | WANTED documents (through the developer only) | K06: the tree-ring lab's loan pages, the station guide and travel policy, the camps' oral histories and diaries, the ice facility's tour presentation and freezer story, the salt-mine niche article. K07: fieldwork with the vault's operator and its plant page, the film foundation's statutes and any independent film test, the seed bank's partner agreements, the zoo's backup-site pages, two siege books, a cemetery regulation. K08: the annotations paper, the sky program's labor history, the measurers' studies, the endowment dissertation, the bureau's reforms and statutes, the island's assistants and tenants, the endowment's redirection, the Samarkand letters. | K06 Cautions, REQ-3, REQ-5; K07 row 70, REQ-6; K08 row 93, REQ-5 | A85 · B (Cautions) · C211 |
QUOTE: **No unit file records a connection between a pick of one unit and a pick of another,** except one possible shared funder (row 80).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_4.md
LRANGE: 49-214,242-258
LINES: 183
L1: ## Group G7 profile by quadrant
LMID: ### GRUDGING TOLERANCE
LLAST: | 117 | The early humans | Every burial, memorial or monument practice in the picks is a pointer only; no mechanism, rite, layout or monument is proposed (`DR-148`, `DR-149`). | K09 RF-4 to RF-6; K10 row 83; K11 rows 53–56 | B215 · A (RF) · C (RF) |
QUOTE: Other roots carried from the units: #75, #76 and part of #62, one national funder shared with the official picks 1 and 3 (K09 row 68); #52 and #53 one institution (K10 row 54); #54, #55 and #57 one state science-town system (K10 Q-17); #58, #60, #67 and #96 one agency family (K11 RF-14; no K11 row 57–69 practice passed through it).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_5.md
LRANGE: 53-214,239-251
LINES: 175
L1: ## Group G7 profile by quadrant
LMID: | # | Contribution to Kunlun | Standing | Unit rows | Spine rows, how | Src |
LLAST: | 110 | **WANTED documents** | K12: the regulator's notification-zone document; the union–contractor agreement; #66's expansion assessment; #68's list entry; the closure-era pages; oral and local histories; a monograph. K13: station-era accounts of #70; the semaphore network's history; the Tribute's inventory sheet and theses; the telescope's construction history; the festival's licensing papers. K14: the hospice's standard history; the 1817–1863 weather series; the audit office's text; the culture directorate's book; #85's population documents; the heritage conservation report; the garden book. | K12 row 84 · K13 row 62 · K14 Cautions (L288–293) | A 100 · B CA-109 · C CA-207 |
QUOTE: Roots inside the units: the deep space network (#64, #65a, #65b, with the Apollo-era equipment at #63) once; the 1961 pair (#68, #69) once; the telegraph picks #70, #71 (and #72 until checked, K13 Q-12) once; #79 and #81 one monastic root.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_G7_Group_6.md
LRANGE: 42-183,216-227
LINES: 154
L1: ## Group G7 profile by quadrant
LMID: `DR-147` item 2; stated as a divergence, K15 Q-4; R1 L50, L66–L69; R2 L37, L67); K15 row 32 (the sleepless core: contradicts the overnight
LLAST: | 102 | WANTED documents | Athos lay-worker studies and the monastery time tables (rows 21, 35, 37); the Athos charter; the full Chartreuse Statutes on guests (rows 3, 22); the origin of the Rohatsu week (K15 row 54); the 2026 joint appeal (rows 24, 38); the Queimada Grande council and its 1985 decree (rows 30, 55); the 2021 simulation (row 45); a study of the 1903 expulsion; the network's staffing history (row 39); the club's founder biography and chapters, and the turret's design reason (rows 19, 54); two Skunk Works memoirs on Rule 9 and the written rules (rows 17, 20, 34, 52); an article on amateur makers in defense optics (rows 13, 14); the lab's design principles (row 20); remote test-site oral histories (row 57); the club's strategic plan (K16 RF-6); the lab's newsletter archive | K15 Cautions (K15 L295–L301), K15 REQ-8; K16 row 77, K16 REQ-4, REQ-7 to REQ-9 | A 91 · B 198 · C 288 |
QUOTE: No G7 shape in this group may be cited for the basis of Kunlun's ban (`DR-148` item 3)
