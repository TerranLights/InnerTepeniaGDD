# T8 Round 1 — Kunlun ULM Step 3, Stage 3A, bundle 7 (deep cold and the archive) — reader A

*No STOP note: WebSearch never refused. Run 2026-12-01. Every item numbered from 1 (reader A). The real station's operator, program and
history are used nowhere. Real-world places are marked (real-world); a real-world place whose name is also a location name of this
universe is not named (written "another plateau dome (real-world)").*

## 0 · Reading log
- Output file created 2026-12-01. Brief read in full. List file `.t8_required_03.1_Bundle_7.txt` read with Read: 9 entries, matching the brief's 9 (no disagreement).
- Entry 1 `Datasheets/Step_3.md` FULL, read first. 13 lines (`wc -l`). First line "# Kunlun — Datasheet · Step 3 (Research)"; middle (7) "|---|---|---|"; last (13) "names a real deficit to aim at". Done.
- Entry 2 `00_RUNBOOK.md` 2569–2661, one Read. 93 lines. First "# Step 3 — Research, aimed at"; middle (pos 47 = L2615) "the one least like the others."; last L2661 BLANK (checked with `sed -n '2661p'`). Done.
- Entry 3 `02_Spine.md` FULL. 762 lines (`wc -l`). First "# Kunlun — ULM Step 2: the spine"; middle (381) "conditions their work needs.** On the cost-dominant" (my first eye-read placed the wrapped item one line early; corrected by `sed -n '381p'`); last (762) "| SP-24 | **The EXEMPT mark". Done.
- Entry 4 `02.2_Step2_Amendment.md` FULL. 641 lines. First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (321) "| 166 | **Row 55's third term**"; last (641) "| *Slips corrected* |". Rows 226–231 read as this step's own. Done.
- Entry 5 `Research_Logs/README.md` FULL. 135 lines. First "# Research Logs — one per location"; middle (68) BLANK; last (135) "> prevent.*". Done.
- Entry 6 `DEVELOPER_RULINGS_LOG.md` 2095–2121, one Read. 27 lines. First "## `DR-147` ·"; middle (pos 14 = L2108) "| | |"; last L2121 "| **Files** | ... (`DEC-1203` marked answered)". Done. Lines naming other peoples or places read as canon only; nothing carried.
- Entry 7 `Robot_Physiology_Quick_Reference.md` 1–50, one Read, read before the cold file. 50 lines. First "# Tier U Reference — Robot Physiology"; middle (25) BLANK; last (50) "- **Siligel (food):** maintains/repairs". Done.
- Entry 8 `Robot_Cold_Physiology.md` FULL. 184 lines. First "# ROBOT COLD PHYSIOLOGY —"; middle (92) "> ***Stopping is the dangerous act.***"; last (184) "*Full research record including verbatim". Done. Lines naming other locations or a regional people (L8–9, L30, L47, L99–107, L115–125, L179–182) read as national canon only.
- Sheet-validation openings: the sheet cites the cold file "in full" (sheet L21) with no line numbers; that file is entry 8, already read whole; the cited lines were re-read in that Read's output, no new file opened. The sheet's general physiology file (L3, L18) is off this list and gives no line: not opened.
- Entry 9 `16_Per_City_Three_Tier_Run.md` 247–248, 286, 2256–2348: three Reads, one per span. 96 lines (2 + 1 + 93). First (L247) "| City | Subnet | D | Workforce"; middle (pos 48 = L2300) BLANK; last (L2348) BLANK (both checked with `sed`). Done. Not carried from §22: the national tower's name (L2295), other locations (L2307–2309, L2315, L2326), the symbol line (L2337–2339, `DR-8`), the faith lines (L2314–2316, L2332–2336), a demonym (L2342).
- Two binary PDFs that WebFetch saved to the session's tool-results folder were **not opened** (the brief admits no file beyond the list); they are on the Documents wanted list.
- PROOF fields compared read-only against `sed -n` output for every L1/LMID/LLAST before writing. MANIFEST: 9 of 9 read.

## Canon opened
| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1–50 (50) | ✅ OPENED (before entry 8) |
| 8 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |
| 9 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 247–248, 286, 2256–2348 (96) | ✅ OPENED |

**Generators used:** G2 (contract L245, as spine L85 cites it; the site's cold, still air and ice: spine rows 1, 9; spine L119–124 figures) ·
G3 (contract L246, spine L85–86; the archive and the observing function: spine rows 13, 14, 17) · G7 (contract L250, spine L88–90, through the
amendment's whole-list rows 3, 6, 19, 34, 38, 44, 49, 67, 69, 102). G4, G5, G8 not used; G1 deferred and unopened (`DR-8`).

**Datasheet against live sources:** DS L8 says `Kunlun_Research_Log.md` "does not exist yet"; entry 6 L2102 records material
"summarized … in `Cities/Research_Logs/Kunlun_Research_Log.md` Entry 2". **DIFFERS; the live line governs** (the datasheet is dated). DS L9
(the picks) is outside this bundle. §22 L2341 against the cold file: already recorded (amendment row 239); carried, not repeated.

## Questions researched
| # | Question (my words) | Row it comes from |
|--:|---|---|
| 1 | What does deep cold cost the city's instruments beyond the cold file's §3 (embrittlement, lubricant failure, elastomers)? | amendment row 231 (L467); spine rows 9, 17; amendment rows 34, 49, 67, 128; REQ-13 |
| 2 | What does deep cold cost the keepers who tend them, beyond §3 (robot body costs stay the cold file's)? | row 231; amendment rows 69, 80–83, 145; handed rows 27, 48, 50 |
| 3 | Custody or active bank: what real forms does a seed archive take, and at what temperature is each kept? | row 231; spine rows 13, 14 (L5, L9, L13); amendment rows 3, 38, 44 |
| 4 | Testing: how are holdings tested, how often, and what does testing cost? | row 231; amendment row 53 |
| 5 | Outflow: how are such archives drawn on, and by whom? | row 231; spine row 47; amendment row 154 |
| 6 | Any living or cryogenic strand: what does it require, and is it kept by the cold? | row 231; amendment rows 38, 44; spine row 1 |
| 7 | Copies kept elsewhere: how is duplication done? | row 231; amendment row 6 (G2 #16, #17) |
| 8 | (Orchestrator note) What does cold do to what such archives hold (seed, ice core, living material); cold archives at high, dry, cold sites | row 231; spine rows 1, 37, CF-1; amendment rows 3, 19, 102, 120 |

## Search log
| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| S1 | genebank standards base collection active collection storage temperature -18 viability monitoring interval regeneration 85% | 3, 4 | review (PMC8472064) used (F3); FAO and CGIAR PDFs listed | — |
| S2 | FAO Genebank Standards for Plant Genetic Resources 2014 "safety duplicate" "black box" -18 °C "85 percent" viability | 3, 7 | no standard wording returned; 2023 FAO guide located (unreadable, F2) | QUERY (quoted phrases dropped) |
| S3 | Svalbard Global Seed Vault -18 °C permafrost natural temperature if cooling fails black box depositor withdrawals deposits | 3, 8 | press items; vault −18 °C; permafrost as backup; flooding story (unopened) | — |
| S4 | seedvault.no black box arrangement depositor "only the depositor" withdraw seeds vault opened deposit windows ICARDA withdrawal 2015 | 3, 5 | operator FAQ and fund page used (F5, F6) | — |
| S5 | Ice Memory sanctuary Antarctica snow cave -50 °C ice cores storage why colder than -20 freezer diffusion | 8 | sanctuary pages; WMO used (F8) | — |
| S6 | ice core storage temperature effect gas loss diffusion relaxation -20 °C versus -50 °C long-term archive degradation | 8 | two sources used (F9, F10); studies at other plateau domes seen in snippets only, not used (names withheld) | — |
| S7 | Dome A Antarctica firn temperature 10 m depth borehole mean annual temperature -58 °C | 8 | Xiao et al. 2008 used (F11) | — |
| S8 | "Dome A" snow temperature profile depth automatic weather station firn seasonal amplitude attenuates depth "-58" | 8 | agency news page used (F12); no attenuation profile | SOURCES (for the profile) |
| S9 | PLATO Dome A robotic observatory instruments failures cold frost on optics hard disk low pressure lessons learned | 1 | review (unfetchable in full, F14); SCAR abstract (F43) | — |
| S10 | Antarctic plateau telescope frost on mirror window heating defrost ITO coated window AST3 CSTAR frost problem Dome A | 1 | AST3-2 paper used (F19); anti-frost film news refused (F15) | — |
| S11 | Dome C telescope frost deposition on optics winter ice crystals heating mirror slightly above ambient ASTEP IRAIT frost | 1 | ASTEP and IRAIT abstracts used (F20, F50) | — |
| S12 | hard disk drive maximum operating altitude 3000 m low air pressure head flying height failure; electronics cooling derating at high altitude air density | 1 | maker pages used (F21, F22); patents not used | — |
| S13 | Dome A Antarctica surface air pressure hPa annual mean automatic weather station 4093 m | 1 | 574 hPa, confirmed at source (F23) | — |
| S14 | seed storage below -20 °C cryogenic liquid nitrogen orthodox seed longevity lipid crystallization intermediate seeds damaged by freezing Walters | 8 | Walters et al. 2004 used (F24) | SOURCES (intermediate-seed freezing damage) |
| S15 | seed longevity storage -80 °C versus -18 °C comparison genebank ultra-low freezer seeds half-life temperature dependence below -15 °C | 8 | species-dependent results in snippets; no page opened | SOURCES (no general ratio) |
| S16 | cryobank liquid nitrogen vapor phase storage below -150 °C dewar refill frequency evaporation supply dependency risk genebank cryopreservation shoot tips | 6 | genebank cryobank page refused (F25); others not opened | — |
| S17 | "forgetfulness to refill or repair" cryogenic storage tanks | 6 | trade article used (F29); others refused | near-duplicate of S16 (logged as such) |
| S18 | genebank retrieving seeds from cold store allow containers to warm to room temperature before opening avoid condensation moisture uptake | 2, 4 | federal genebank page (F31); procedure page 404 (F30) | — |
| S19 | genebank viability monitoring germination test conditions 20 °C days number of seeds sample size consumed per test seeds used up by testing | 4 | sample sizes in snippets; every page refused or unreadable (F32–F35) | SOURCES / TOOL |
| S20 | Chang La Ladakh seed vault natural cold storage 17,300 ft temperature seeds stored NBPGR DIHAR permafrost | 8 | journal abstract used (F36) | — |
| S21 | low relative humidity electrostatic discharge risk electronics increases dry air below 30% RH static voltage walking carpet table humidity | 2 | vendor page used (F38) | — |
| S22 | Antarctic station indoor relative humidity very low heated polar air static electricity South Pole indoor humidity percent | 2 | indoor-humidity figures in snippets only; both pages refused (F39, F40) | SOURCES |
| S23 | bringing cold equipment indoors condensation inside electronics polar station seal in bag let warm slowly thermal shock lenses Antarctica field guide | 2 | polar agency equipment page used (F41); consumer pages not used | — |
| S24 | electronic component temperature grades commercial 0 to 70 °C industrial -40 to 85 °C military -55 to 125 °C | 1 | maker table used (F42) | — |
| S25 | extreme low temperature grease rated -73 °C perfluoropolyether dry lubricant MoS2 Antarctic telescope bearings below -60 °C | 1 | maker page used (F44); nothing on telescope bearings | SOURCES (instrument-specific) |
| S26 | in vitro genebank slow growth storage subculture interval months tissue culture collection risk of somaclonal variation contamination versus cryopreservation | 6 | review used (F45) | — |
| S27 | Ice Memory Foundation governance access to heritage ice cores future scientists rules when cores can be used charter | 5, 8 | foundation post used (F46); no charter exists | SOURCES (charter) |
| S28 | snow cave tunnel firn creep closure rate polar plateau storage tunnel deformation years maintenance Antarctic snow trench | 8 | an old tunnel study (PDF unreadable, F47) | TOOL |
| S29 | Antarctic telescope structure design -80 °C low temperature steel brittleness thermal contraction KDUST Dome A mount materials | 1 | two abstracts used (F50, F51) | SOURCES (structural steel at −80 °C) |

**Pages fetched**
| # | URL | What it gave | Use |
|--:|---|---|---|
| F1 | https://fao.org/fileadmin/templates/agphome/documents/PGR/genebank/Genebankstandards-Nov2011english-2b.pdf | redirect to http, not followed | NOT USED (a 2011 draft) |
| F2 | https://www.fao.org/4/cc0021en/cc0021en.pdf | FAO 2023 guide; body unreadable to the tool | NOT USED (TOOL) |
| F3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8472064 | Engels & Ebert, *Plants* 10(9):1904, 2021-09-14: base/active temperatures, testing rule, 85%, black box, MOS never distributed | CHANGES (rows 3–5, 9, 11) |
| F4 | https://www.seedvault.no/about/how-it-works/ | 404 | DEAD (SOURCES) |
| F5 | https://www.nordgen.org/our-work/svalbard-global-seed-vault/frequently-asked-questions/ | −18 °C; black box; depositors test, not the vault; no date | CHANGES (row 4) |
| F6 | https://www.croptrust.org/work/svalbard-global-seed-vault | −18 °C; frozen without power; only depositor withdraws; withdrawals 2015–2019; © 2026 | CHANGES (rows 4, 6) |
| F7 | https://www.ice-memory.org/sanctuary-in-antarctica/ | 404 | DEAD (SOURCES) |
| F8 | https://wmo.int/media/news/ice-memory-foundation-inaugurates-sanctuary-antarctica | 2026-01-14: −50 °C, natural, no refrigeration, centuries | CHANGES (row 14) |
| F9 | https://www.antarcticglaciers.org/?p=9620 | 2020-01-30: facility ~−36 °C; gas diffuses at −20 to −30; −50 limits it | CHANGES (row 13) |
| F10 | https://meetingorganizer.copernicus.org/EGU25/EGU25-5176.html | 2025: −20 °C transport, a few months, ~−5‰ δO2/N2 depletion against −50 °C | CHANGES (row 13) |
| F11 | https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1/core-reader | Xiao et al. 2008, *Ann. Glaciol.* 48: firn 10 m −58.3/−58.2 °C; deviation <0.2 °C; air 1 m −53.0; density <0.2 g cm⁻³; 1–2 cm w.e. a⁻¹; wind <3 m/s | CHANGES (rows 12, 21) |
| F12 | https://www.antarctica.gov.au/news/2008/requirements-for-the-coldest-place-on-earth/ | 2008-05-14: seasonal variation damped at 10 m; −58.3 °C | CHANGES (row 12; same measurement root as F11) |
| F13 | https://arxiv.org/abs/2010.04972 | abstract only | NOT USED |
| F14 | https://arxiv.org/pdf/2010.04972 | over size limit | NOT USED (TOOL) |
| F15 | https://english.niaot.cas.cn/ns/202011/t20201112_249168.html | self-signed certificate | REFUSED |
| F16 | https://openpolar.no/Record/ftarcticportal:oai:generic.eprints.org:2530 | bot wall | REFUSED |
| F17 | https://arxiv.org/abs/2007.15365 | *Nature* 583 (2020): boundary layer median ~14 m at the real site | ORNAMENT (siting; another bundle's) |
| F18 | https://arxiv.org/abs/2302.06997 | abstract only | NOT USED |
| F19 | https://arxiv.org/html/2302.06997 | AST3-2 (real-world) 2023: frost on first optical surface; ITO plus warm blower; external blower 2016; tube seeing; gears jammed by ice; no shutter; season ambient −80 to −50 °C | CHANGES (rows 2, 3, 5) |
| F20 | https://arxiv.org/abs/1506.06009v1 | Guillot et al. 2015-06-19: frost; electronics need heating; mirror seeing 0.23″ per K; −30 to −80 °C swings | CHANGES (rows 2, 5) |
| F21 | https://www.seagate.com/gb/en/support/kb/what-is-the-maximum-altitude-at-which-a-seagate-hard-drive-will-function-205031en/ | drives: operating max 3,048 m; non-operating 12,192 m | CHANGES (row 7) |
| F22 | https://www.se.com/uk/en/faqs/FA341875/ | 2018-03-14: cooling less efficient; arcing clearance; derating | CHANGES (row 7) |
| F23 | (F11, re-fetched for pressure) | 570–592 hPa monthly; 574 hPa annual mean (2005) | CHANGES (row 7) |
| F24 | https://iifiir.org/en/fridoc/longevity-of-cryogenically-stored-seeds-123598 | Walters et al., *Cryobiology* 48(3), 2004 | CHANGES (row 10) |
| F25 | https://genebanks.cgiar.org/the-platform/conservation-module/cryobanks-practical-considerations | 403 | REFUSED |
| F26 | https://cropgenebank.sgrp.cgiar.org/index.php/17-procedures/cryopreservation | host not found | DEAD (TOOL) |
| F27 | https://link.springer.com/article/10.1007/s10815-018-1310-6 | login redirect | REFUSED |
| F28 | https://www.rdworldonline.com/cold-storage-might-need-more-attention-than-you-think/ | 403 | REFUSED |
| F29 | https://pharmaceuticalcommerce.com/view/cold-storage-failures-at-two-fertility-clinics-highlight-the-need-for-better-monitoring | 2018-03-13: two liquid-nitrogen tank failures; alarm unnoticed while unattended; "changes happen slowly" | CHANGES (row 16) |
| F30 | https://www.wur.nl/en/show/CGN-seed-cleaning-drying-and-packaging-procedures.htm | 404 | DEAD (SOURCES) |
| F31 | https://www.ars.usda.gov/midwest-area/ames/plant-introduction-research/home/station-information/storage-conditions/ | 2024-05-07: distribution at 4 °C, 30% RH; originals at −18 °C | ORNAMENT (row 3) |
| F32 | https://edepot.wur.nl/672401 | PDF unreadable | NOT USED (TOOL) |
| F33 | https://link.springer.com/article/10.1007/s10722-024-02019-x | login redirect | REFUSED |
| F34 | https://colostate.pressbooks.pub/fundamentalsofplantgenebanking/?p=56 | 403 | REFUSED |
| F35 | https://cropgenebank.sgrp.cgiar.org//images/file/procedures/chapter_germplasmtesting_genebankmanual8.pdf | host not found | DEAD (TOOL) |
| F36 | https://indianjournals.com/article/ijpgr-32-3-002 | Singh et al., *IJPGR* 32(3), 2019 (online 2020-01-31) | CHANGES (row 11) |
| F37 | https://jp.fujitsu.com/platform/server/sparc/manual/en/c120-0058/2.5.2.html | redirect to an unverified host, not followed | NOT USED |
| F38 | https://www.keyence.com/products/static/resources/static-control-resources/how-humidity-affects-static-electricity-and-what-you-can-do-about-it.jsp | static builds below 30% RH | ORNAMENT (row 18) |
| F39 | https://doaj.org/article/2acfc26fa5f946268302869d32293c8a | 403 | REFUSED |
| F40 | https://www.condair.co.uk/news/humidification-on-ice | 403 | REFUSED |
| F41 | https://www.antarctica.gov.au/science/technology/scientific-equipment/ | 2023-03-31: cold failure modes: seals, brittle plastics, cable sheaths, LCDs, batteries, thick lubricants, cycling pumps vapor | CHANGES (rows 2, 6) |
| F42 | https://www.renesas.com/en/support/technical-resources/temperature-ranges | component grades | CHANGES (row 1) |
| F43 | https://www.astronomy.scar.org/publications/2010/performance-of-the-autonomous-plato-antarctic-observatory-over-two-full-years/ | 2010: power split includes heating | ORNAMENT (row 2) |
| F44 | https://www.dupont.com/molykote/low-temperature-performance.html | silicone base oils near −73 °C; no date | CHANGES (row 8) |
| F45 | https://www.jstage.jst.go.jp/article/jsbbs/65/1/65_41/_html/-char/en | Niino & Valle Arizaga, *Breeding Science* 65(1), 2015 | CHANGES (rows 16, 17) |
| F46 | https://unu.edu/cpr/blog-post/ice-memory-sanctuary-safeguarding-climate-archives-future-generations | 2026-03-19: ~−52 °C; access governance still being built | CHANGES (row 14) |
| F47 | https://eprints.lib.hokudai.ac.jp/repo/huscap/all/20353/2_p973-982.pdf | scanned PDF unreadable | NOT USED (TOOL) |
| F48 | https://www.livescience.com/59204-doomsday-seed-vault-upgrade-after-permafrost-melt.html | 403 | REFUSED |
| F49 | https://sierraclub.org/sierra/warming-world/svalbard-global-seed-vault-truly-impregnable | empty page | NOT USED (SOURCES) |
| F50 | https://arxiv.org/abs/astro-ph/0609624 | IRAIT (real-world) 2006: thermal stress the most influential static load | CHANGES (row 5) |
| F51 | https://arxiv.org/abs/2006.08128 | AST3 (real-world) 2020: "the site is unattended in winter" | CHANGES (row 9) |

## Findings
| # | Q | Finding, plainly | Source(s) | Standing | Bears on | Use |
|--:|---|---|---|---|---|---|
| 1 | 1 | Ordinary electronic parts are graded commercial 0 to +70 °C, industrial −40 to +85, military −55 to +125. The site's polar-night months average −63.4 °C (spine L123–124) and ten of twelve monthly means lie below −40 °C (spine L119–120), so the city's ordinary electronics sit below even the coldest grade's floor for months: they run warmed, or not at all | F42 | ONE SOURCE | spine row 9 ADDS (electronics, not only materials); amendment row 34 ADDS | CHANGES |
| 2 | 1 | **Instruments need heat to work:** at plateau observatories electronics need heating and optics are heated to keep frost off; seals fail, plastics and cable sheaths turn brittle and may shatter, LCDs may not work, batteries go flat faster | F19, F20, F41 (F43 ornament) | VERIFIED | CF-1 ADDS a fourth object (the instruments are a warmth load, not only the residents); amendment rows 38, 69 NARROW | CHANGES |
| 3 | 1 | **Frost on optics, and its cure spoils the sky:** frost forms on the first optical surface; a heated coating was sometimes not enough, so warm blowers ran inside the tube, causing "significant tube seeing"; an external blower was added. At another plateau dome (real-world) heating the primary mirror gave mirror seeing of 0.23 arcsec per kelvin, the largest local effect | F19; F20 | VERIFIED (two unconnected instrument teams; see convergence) | amendment row 121 (row 2's third order) ADDS: the instruments' own warmth wears the condition; amendment rows 50, 145, 168(3) ADD | CHANGES |
| 4 | 1 | Moving parts jam with **ice**, not only stiff grease: "occasional problems with gears being stuck or jammed by ice"; a camera built with no mechanical shutter to avoid shutter failure in the cold | F19 | ONE SOURCE | spine row 9, amendment row 67 ADD a second cause beside §3's lubricant line | CHANGES |
| 5 | 1 | **Temperature swing, not only low temperature:** season ambient −80 to −50 °C (F19); a telescope sensitive to swings between about −30 and −80 °C (F20); thermal stress "the most influent of all static loads" in a plateau telescope design (F50) | F19, F20, F50 | VERIFIED | spine row 9 ADDS (thermal change and focus); §3 covers none of it | CHANGES |
| 6 | 1, 2 | **Cycling pumps water inward:** equipment cycled hot and cold "will pump air and water vapour through any gaps in the sealing", where it can condense and freeze inside; makers' rated ranges are not to be trusted | F41 | ONE SOURCE | amendment row 69 (tending crosses a temperature line) ADDS: every crossing by equipment is a cycle; amendment row 34 ADDS | CHANGES |
| 7 | 1 | **The altitude bills the equipment:** the real site's air pressure averaged 574 hPa (monthly 570–592; 2005), about 0.57 of standard sea-level pressure (by hand: 574 ÷ 1013.25 = 0.566). Ordinary hard drives are rated to 3,048 m operating; thinner air cools less and needs wider electrical clearances | F23; F21; F22 | VERIFIED (derating: two makers); pressure ONE SOURCE | spine row 3 and amendment row 122 NARROW in scope: "altitude costs the residents nothing" stands for robot bodies (canon, cold file L12–13) and does **not** extend to their equipment; amendment row 34 ("air pressure for Step 3") answered in part; handed row 229 | CHANGES |
| 8 | 1 | Specialty lubricants reach "near −73 °C" (silicone base oils), against standard greases failing below ~−40 °C (cold file L82) and the site's record low of −77.0 °C (spine L121): a narrow margin, met only by bought-in specialty grades | F44 | ONE SOURCE (a maker's page) | amendment rows 34, 67 ADD (parts come from far away, and so do the right greases) | CHANGES |
| 9 | 1, 2 | At the real site the instruments run **unattended in winter**, so automation was required and a winter fault waits for summer (F51) | F51 | ONE SOURCE | amendment rows 1, 9 (keepers live at the instruments) DIVERGE: Kunlun's resident keepers can mend in the dark, paying in outdoor stillness (spine row 12; handed row 50); amendment row 57 NARROWS | CHANGES |
| 10 | 8 | **Colder than standard keeps seed longer, but not without limit:** seed aging slows less below about −15 °C than extrapolation predicts (a lipid phase change); dried seed in liquid nitrogen still declined measurably over more than 10 years; projected lettuce half-lives ~500 years (vapor phase) and ~3,400 (liquid); the benefit is "progressively lost if seeds were first stored at 5 °C" | F24 | ONE SOURCE | amendment rows 3, 120 NARROW (the site's cold below −18 °C helps, by no stated multiple); spine row 1 NARROWS | CHANGES |
| 11 | 3, 8 | **Natural cold works for seed at a high, cold site:** seed stored at ambient at a permafrost site at 17,600 ft (real-world, trans-Himalaya) kept germination "very close to the original values" after five years, against a −18 °C chamber | F36 | ONE SOURCE | spine row 1, amendment rows 3, 102 SUPPORT on G2's root | CHANGES |
| 12 | 8 | **Below the surface there is no season:** at the real site the firn at 10 m measured −58.3 °C (2005) and −58.2 °C (2006), monthly deviation under 0.2 °C, colder than the 1 m air mean (−53.0 °C) because of strong surface inversions; seasonal variation is damped out at 10 m | F11; F12 | ONE SOURCE (one measurement, reported twice) | amendment row 3 ("no season") NARROWS: true below the surface; at the surface the monthly means still swing −34.9 to −64.2 °C (spine L119–120) | CHANGES |
| 13 | 8 | **Ice cores want −50 °C:** a national facility stores at about −36 °C, oxygen diffuses out at −20 to −30 °C, and −50 °C limits the loss (F9); samples moved at −20 °C "even for only a few months" showed ~−5‰ δO2/N2 depletion against samples kept at −50 °C (F10) | F9; F10 | VERIFIED | spine row 14 (ice-core record) ADDS; amendment row 6 NARROWS: a core that leaves the site degrades on the way; the cold below the surface (row 12) meets the −50 °C mark, the summer surface does not | CHANGES |
| 14 | 5, 8 | **A real cold archive on a high plateau keeps for the future, not for use:** a snow cave held at about −50 to −52 °C, "100% 'natural' storage", no refrigeration, designed for centuries, chosen against refrigeration failure, human error, economic crisis and conflict (F8); its access rules are still being built (F46) | F8; F46 | VERIFIED (agency and foundation pages; partly one root) | amendment row 4 (worth arrives later) SUPPORTS; spine row 47 ("who decides") ADDS: a real archive opened before its access rules existed | CHANGES |
| 15 | 3, 4, 5, 7 | **Three real forms, side by side.** (a) **Base collection:** −18 ± 3 °C, 15% RH; tested; never distributed. (b) **Active collection:** 5–10 °C (one bank: 4 °C, 30% RH, F31); distributes and regenerates; regeneration when viability falls below 85% of initial; up to four cycles before base seed is touched. (c) **Black-box custody:** the depositor keeps ownership, alone may withdraw or open a box; the vault's staff only handle boxes; the depositors run the germination tests, not the vault; recalled only if the original is lost | F3; F5; F6 (F31) | VERIFIED | amendment row 38 NARROWS: an active bank is "kept warm" (above the site's ambient) and is not kept by the cold; only base and custody forms are; spine row 13 (L13, "one more catalog") fits (a) or (c) | CHANGES |
| 16 | 6 | **A cryogenic strand is not kept by the cold:** liquid nitrogen sits at −196 °C, ~140 K below the site's ambient; it holds germplasm "for apparently almost unlimited periods" with little upkeep (F45), but tanks fail by an unnoticed lapse: two clinics' tanks failed in 2018, one while unattended with an alarm unheard; "changes happen slowly", so an alarm marks a problem days old (F29) | F45; F29 (F24 on decline) | VERIFIED | spine row 1 and axis NARROW: what is kept colder than the cold is not free either; amendment row 38 SUPPORTS; row 56 (supply) ADDS a new demand | CHANGES |
| 17 | 6 | **A living strand is warm and labor-bound:** in vitro collections are subcultured every 3–4 months at one bank (kept at 25 °C), up to about 2 years under slow growth, "to avoid deterioration and/or contamination", with genetic change during long subculture | F45 | ONE SOURCE | amendment row 44 SUPPORTS; spine row 1 DIVERGES (living holdings change while kept: not "what lies still") | CHANGES |
| 18 | 2 | Dry air builds static: below 30% RH charge "builds rapidly"; ~25 V can damage circuits | F38 | ONE SOURCE (a vendor) | amendment row 48 (handed row 229's object) | ORNAMENT here |
| 19 | 4 | Testing interval: one-third of the time predicted for viability to fall to 85% of initial; 10 years at −18 °C for long-lived species | F3 | ONE SOURCE | amendment row 53 SUPPORTS (testing as a cost) | CHANGES |
| 20 | 4 | Each germination test spends 50–200 seeds, deducted from the holding (search snippets of a genebank manual and a 2024 paper; every page refused) | — | UNVERIFIED | amendment row 84 (use and handling the only wear) would ADD | not written |
| 21 | 8 | Surface snow density at the real site estimated <0.2 g cm⁻³; net accumulation 1–2 cm w.e. a year | F11 | ONE SOURCE | spine REQ-6, row 11 (another bundle's) | ORNAMENT here |
| 22 | 5 | Outflow from custody is rare and event-driven: the first withdrawals (2015–2019) went back to a depositor rebuilding its own collection | F6 | ONE SOURCE | spine row 47, amendment row 154 ADD a real outflow form | CHANGES |
| 23 | 2 | Heated station interiors on the plateau run very dry (RH 9–23% without a humidifier, at another plateau station; snippet only) | — | UNVERIFIED | condensation risk on retrieval (row 6) unresolved | not written |
| 24 | 8 | A tunnel cut in snow closes slowly over years (an old field study; snippet only) | — | UNVERIFIED | a below-surface store's upkeep | not written |

## What it causes
- **From 1–3 (instruments need heat):** (1) the city's warmth bill includes its instruments, not only its residents' rest; (2) warmth
  at the instrument wears the very condition it serves (frost cleared at the price of local seeing), so how warm to run each instrument
  is a standing judgment, not a setting; (3) a failure of that judgment shows only in the record's quality, later: a lapse-kind failure
  (spine row 54's F column) inside the imposed half of the cost. *For Step 3B and Phase 4: a named tending trade that holds the frost/
  seeing balance every dark hour.*
- **From 7–8 (equipment pays altitude and cold):** (1) ordinary lowland equipment is the wrong equipment here; (2) the city runs on
  altitude- and cold-rated parts and specialty greases from beyond its site, or makes its own (amendment row 9); (3) its parts list is a
  dependence of its own, on the same one line as its supply (spine row 30, provisional). *For Phase 3.*
- **From 9:** (1) resident keepers can mend in the dark season; (2) a winter repair is an outdoor stop, paid privately (spine row 12);
  (3) the real site's "fault waits for summer" becomes Kunlun's "fault waits for a volunteer": a candidate grudging tolerance (amendment
  row 80), not adopted.
- **From 12–13 (below the surface):** (1) the coldest, steadiest store lies in the firn, not on the surface; (2) its upkeep is keeping a
  hole in snow open and keeping warmth out of it (row 24, unverified); (3) reaching the holdings is a descent into the coldest place in the
  city, the deepest temperature line a tending trip crosses (amendment row 69). *For Phase 3 (built form), only once a layout exists.*
- **From 15 (the form chosen):** (1) a custody or base archive is kept by the cold, its keepers keeping, receiving and handing back; (2) an
  active bank must be kept warm and regrown somewhere the site cannot grow anything (amendment row 44); (3) so the archive's form decides
  whether it is a free keeping or a warmth-and-labor load. Not decided here.
- **From 16–17:** (1) a cryogenic or living strand needs an inflow (nitrogen or power, warmth, labor); (2) it joins the imposed supply
  (row 56) and fails by collapse when that lapses unnoticed, unlike the seed base; (3) an archive holding both would carry CF-1's two halves
  inside itself: what the cold keeps for nothing, and what must be kept going.
- **From 10 and 13:** (1) what a holding went through before it arrived, or after it leaves, decides how well it keeps; (2) the haul on
  the one line becomes part of the archive's quality; (3) each lot's history (where it was, how warm) is a record the keepers need. *For
  Phase 5 (relations) and Phase 6 (keeping as identity).*

## Divergences, cautions and convergence
- **Kunlun need not follow:** the −18 °C and 5–10 °C set points (its ambient is the store); black-box ownership terms and any access
  charter (law waits for the DCI); the real site's unattended winters (its keepers are resident); human handling limits in cold rooms.
- **Cut:** the war that caused the first withdrawal; the clinics' human embryos (only the tank-failure mechanism is kept); a vault's
  flooding story; instrument names beyond their citation.
- **Robot bodies:** nothing here gives a robot a temperature, rate or mechanism; row 7's altitude cost is to equipment only (cold file
  L12–13 governs bodies); the keepers' cold costs stay the cold file's §1, §2 and §4.
- **Convergence (`DR-141` item 3):** (a) *Heat the optics against frost, at a cost to seeing* (rows 2–3): two instrument teams on two
  plateau domes (real-world). Same reason (frost), same practice. Connection: separate teams; one professional community that may share
  practice: **counts 1 until the diffusion is checked, 2 at most.** (b) *Passive cold keeps an archive without failure-prone machinery*
  (rows 11, 14; F6's "frozen even without power"): a high-mountain seed store, a plateau ice archive, an Arctic seed vault's backup.
  A snippet frames the mountain store as a backup to the Arctic vault (possible shared root, unopened): **counts 2**, all on G2's root,
  once with G2 (amendment row 102); not raised.
- **Not used (operator rule):** the real site's instrument program, its servicing expeditions, funders and national teams (F43, F51 named
  only for engineering facts); every station operator in the snippets.

## Dead ends
- QUERY: S2. SOURCES: S8 (profile), S14 (intermediate seeds), S15, S22, S25 (instrument-specific), S27 (charter), S29 (steel); F4, F7, F30, F49.
- TOOL: S19, S28; F2, F14, F26, F32, F35, F47.

## Open threads
1. The full Dome A instrument review (arXiv 2010.04972): gear and grease thermal-expansion mismatch, heating budget; might give row 4 a second source.
2. Liquid-nitrogen boil-off at a −55 °C ambient (slower heat leak?): would size row 16's inflow.
3. Seed consumption per test (row 20): would make testing a drawdown on the holding.
4. Snow-tunnel closure rates in cold plateau firn (row 24): would size a below-surface store's upkeep.
5. Interior humidity of a warmed, robot-only interior (row 23): decides whether retrieval condensation (row 6) is a cost at all.
6. Whether any seed type is harmed by storage far below −18 °C (S14's intermediate seeds).
7. Electronics designed for −80 °C operation without heating: would narrow row 1.

## Documents wanted
| URL | What it would answer |
|---|---|
| https://www.fao.org/4/cc0021en/cc0021en.pdf | FAO 2023 guide: drying, storage, monitoring wording (rows 15, 19, 20) |
| https://arxiv.org/pdf/2010.04972 | instrument cold failures at the real site (rows 2–5) |
| https://link.springer.com/article/10.1007/s10815-018-1310-6 | cryogenic tank failure modes (row 16) |
| https://link.springer.com/article/10.1007/s10722-024-02019-x | germination test sample sizes (row 20) |
| https://eprints.lib.hokudai.ac.jp/repo/huscap/all/20353/2_p973-982.pdf | snow tunnel closure (row 24) |
| https://doaj.org/article/2acfc26fa5f946268302869d32293c8a | plateau station indoor humidity (row 23) |
| https://genebanks.cgiar.org/the-platform/conservation-module/cryobanks-practical-considerations | nitrogen top-up practice (row 16) |

## Sites that refused
english.niaot.cas.cn (certificate) · openpolar.no (bot wall) · genebanks.cgiar.org (403) · link.springer.com (login, twice) ·
rdworldonline.com (403) · colostate.pressbooks.pub (403) · doaj.org (403) · condair.co.uk (403) · livescience.com (403). No mirror or
cached copy was sought.

## HANDED FORWARD
| # | Target | What | Finding rows |
|--:|---|---|---|
| 25 | **Step 3B** | Instruments as a warmth load; frost against seeing; ice in gears; temperature swing; cycling; altitude derating of equipment; specialty greases | 1–9 |
| 26 | **Step 3B** | The archive's real forms side by side (base, active, custody, cryogenic, living, a plateau ice archive), with what cold does to each | 10–17, 19, 22 |
| 27 | **Phase 3** | Heated enclosures and parts supply; a below-surface store only once a layout exists | 1, 2, 7, 8, 12 |
| 28 | **Phase 4** | The frost/seeing judgment as a named trade's daily work; winter repair as an outdoor stop | 3, 9 |
| 29 | **Phase 5** | Copies kept elsewhere, the haul's effect on holdings (relation only) | 10, 13, 15 |
| 30 | **Phase 6** | Keeping for questions not yet asked; a holding's history as part of its worth | 10, 13, 14 |
| 31 | **Phase 7** | Who may withdraw, who tests, who sets access (law waits for the DCI) | 14, 15, 22 |

## Questions, reserved findings and requests
- **Q-1 — The archive's form: custody, base or active?** *Recommended (PROVISIONAL):* write it as a base or custody keeping in the
  ambient cold (it fits "one more catalog", spine row 13, and the axis); write an active, living or cryogenic strand only if a Kunlun
  line adds one; keep the forms side by side until then.
- **Q-2 — May a below-surface store be written?** *Recommended (PROVISIONAL):* not until a layout exists (amendment REQ-3); recorded as a real form.
- **Q-3 — Is each of the nation's two deep seed archives the other's safety copy?** *Recommended (PROVISIONAL):* ask; relation only; write nothing until both archives' own lines say.
- **Q-4 — Does "altitude costs a robot nothing" cover equipment?** *Recommended (PROVISIONAL):* no: robot bodies only; ordinary equipment follows real physics (row 7).
- **RF-1** Instrument heating against seeing as a conflict candidate (with amendment row 168(1)); not adopted.
- **RF-2** A cryogenic or living strand would put CF-1's two halves inside the archive; not adopted.
- **RF-3** A firn store at a steady ~−58 °C (real-site figure); not adopted until a layout exists.
- **RF-4** A holding's pre-arrival history governs its keeping; not adopted.
- **REQ-1** Kunlun's own archive lines (spec L5, L9, L13) at source, for this bundle's Step 3B (carries amendment REQ-10).
- **REQ-2** Any canon on interior air and humidity in a robot-only city (rows 6, 23).
- **REQ-3** The general physiology file's Appearance and Clothing lines, so the sheet's L15–19 can be checked.

## Sheet validation (`Robot_Physiology_Quick_Reference.md`, as it stands 2026-12-01)
| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| 32 | L3–4 (cold file 184 lines) | cold file, `wc -l` | MATCHES (184) |
| 33 | L15–16 (gloves: insulation against dexterity) | general physiology file, no line given | NOT CHECKABLE (no line; off list) |
| 34 | L18–19 (dressed or not dressed) | general file, no line given | NOT CHECKABLE (no line; off list) |
| 35 | L23–24 (altitude nothing; cold a great deal) | cold file "in full" (L21) | MATCHES cold L12–14 (condensed) |
| 36 | L26–29 (recharging the primary cost) | cold file | MATCHES cold L23–37 |
| 37 | L37–39 (mechanical effects) | cold file | MATCHES cold L79–83 (worked example omitted) |
| 38 | L40–43 (safer moving than resting) | cold file | MATCHES cold L87–104; staged movement sits under a regional heading (L99–104) |
| 39 | L44–46 (open items; coolant) | cold file L129–140 | MATCHES for the four items; the cold-death clause NOT CHECKABLE (sheet end section off list) |

## PROOF blocks
*No PROOF line below carries a name the brief forbids; no EXEMPT line is needed.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: **`Research_Logs/Kunlun_Research_Log.md` does not exist yet** — created at Step 3 when it actually runs, same convention corpus-wide.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2569-2661
LINES: 93
L1: # Step 3 — Research, aimed at what Step 2 named
LMID: the one least like the others. **Look at each pick at least far enough to know what it would have given.** ⛔ **LAW 0-P (`DR-144`, 2026-11-19): the pick list is the WHOLE list, the official picks and every row of the location's candidate list, whatever its tier; tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched (`DR-145`): every ULM run researches every pick fully. Full statement in its own section at the end of this file.**
LLAST: 
QUOTE: **3.3 Prioritize by difference, not tier — but prioritizing is not skipping.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: deep cold's cost to instruments and keepers beyond the cold file's §3; Kunlun's archive on its own terms (custody or active bank; testing; outflow; any living or cryogenic strand; copies kept elsewhere)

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
QUOTE: it invents no mechanism, rite, layout or monument (contract row 34 stands).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: **Recharging is the primary cost.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: ***Stopping is the dangerous act.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md
LRANGE: 247-248,286,2256-2348
LINES: 96
L1: | City | Subnet | D | Workforce | base% | MAND% | **FREE%** | src |
LMID: 
LLAST: 
QUOTE: **Distinctive tier: 103,688 (69.8%).**
