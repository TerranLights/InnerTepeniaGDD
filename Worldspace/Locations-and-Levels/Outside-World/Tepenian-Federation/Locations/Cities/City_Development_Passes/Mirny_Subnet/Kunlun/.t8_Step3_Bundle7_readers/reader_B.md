# Kunlun — ULM Step 3, Stage 3A, bundle 7 (deep cold and the archive) — T8 Round 1, reader B

*No STOP note: WebSearch never refused. Items numbered from 101 in every series. Run WARM, no graph tool (`DR-145` item 2); the graph
hook fired on most tool calls and was disregarded under that ground. Nothing here is declared complete.*

## 0 · Reading log
- Brief read in full (T8_brief_03.1_Step3_Bundle_7.md). Output file created first.
- List file read with Read: 9 entries (line 10 empty). Brief and list agree on the 9 entries and their spans.
- Entry 1, datasheet Step_3.md, whole: wc -l 13. First "# Kunlun — Datasheet · Step 3"; middle (7) the table rule "|---|---|---|"; last (13) "names a real deficit to aim at". The Read display showed a phantom 14th line; sed confirms 13. DONE.
- Entry 7, robot sheet 1-50 (read second, before primary sources, as the brief directs): 50 lines. First "# Tier U Reference"; middle (25) blank; last (50) "- **Siligel (food):** maintains/repairs". DONE.
- Entry 2, runbook 2569-2661: 93 lines. First "# Step 3 — Research, aimed"; middle (2615) "the one least like the others."; last (2661) blank (sed). DONE.
- Entry 3, spine, whole (two Reads, 1-385 and 386-762): wc -l 762. First "# Kunlun — ULM Step 2: the spine"; middle (381) "     conditions their work needs.**"; last (762) "| SP-24 | **The EXEMPT mark". Rows 65-68 read. DONE.
- Entry 4, amendment, whole (three Reads: 1-200, 201-420, 421-641): wc -l 641. First "# Kunlun — ULM Step 2 amendment"; middle (321) "| 166 | **Row 55's third term**"; last (641) "| *Slips corrected* |". Rows 226-231 read; row 231 is this bundle's. DONE.
- Entry 5, Research_Logs README, whole: wc -l 135. First "# Research Logs — one per location"; middle (68) blank; last (135) "> prevent.*" (sed; the Read display dropped the asterisk). DONE.
- Entry 6, rulings 2095-2121: 27 lines. First "## `DR-147` ·"; middle (2108) "| | |"; last (2121) "| **Files** | ... `DEC-1203` marked answered". DONE.
- Entry 8, cold file, whole: wc -l 184. First "# ROBOT COLD PHYSIOLOGY"; middle (92) "> ***Stopping is the dangerous act.***"; last (184) "*Full research record including verbatim". Its section 3 is L77-83. DONE.
- Entry 9, industry sheet, three spans, one Read each: 247-248 (2), 286 (1), 2256-2348 (93) = 96 lines. First (247) "| City | Subnet | D |"; middle (48th = L2300) blank; last (2348) blank (sed). DONE.
- Sheet validation openings: the sheet's cited source for every line used is the cold file (entry 8), already open whole; no extra file opened. The general physiology file and the chapters are cited without a line: not opened (NOT CHECKABLE).
- Research done 2026-12-01: 29 searches, 48 fetch attempts, one arithmetic run (python, no file read) on two sourced formulas.
- Note on files: four fetches of PDF documents made the fetch tool itself save the raw PDF into the session's tool-results folder
  (F4, F28, F36, F44). I created none of them and **opened none of them**; their contents are unread and those documents are on the
  Documents wanted list.
- PROOF fields compared read-only against the sources (sed positional checks above) before hand-back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 (read first) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27; `DR-147` to `DR-149`) | ✅ OPENED |
| 7 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | 1–50 (read before the primary sources) | ✅ OPENED |
| 8 | `Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |
| 9 | `Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md` | 247–248, 286, 2256–2348 (96) | ✅ OPENED |

**Generators used:** G2 (contract L245, as spine L85 cites it: the site's physics, the cold and the air) · G3 (contract L246, as spine
L85–86 cites it: the archive and the ice-core strand, spine row 13; §22 L2264–2276 and L2306–2310 for ice-core science) · G7 (contract
L250, as spine L88–90 and amendment L48–51 cite it: real-world comparables only, counted once with G2 where they stand on the site's
physics, amendment row 102). G1 not opened (`DR-8`). Lines in entries 6, 8 and 9 that name another location were read as national canon
or method only; §22's tower name (L2295), faith (L2314–2316), symbol line (L2337) and population note (L2342–2343) were not used.

## Questions researched

| # | Question (my words) | Row it comes from |
|--:|---|---|
| 101 | What deep cold costs precision instruments, beyond the cold file's §3 (embrittlement, lubricant, elastomer) | amendment row 231 (with 157(e), 67, REQ-13); spine row 9, list (e) |
| 102 | Frost and ice on instruments, and what the warmth used against it costs the work | amendment rows 231, 69, 50, 145; spine CF-1 |
| 103 | What deep cold costs the keepers' work beyond §3: crossing the temperature line, handling cold things, the ground-level cold (equipment physics only; any carry to a robot body is a developer question) | amendment rows 231, 69, 81; spine row 12 |
| 104 | The archive's form: custody (black box), working (active) bank, or base collection | amendment rows 231, 44, 53; spine rows 13, 17 |
| 105 | Testing: how real archives check what they hold, how often, at what cost | amendment rows 231, 53, 135 |
| 106 | Outflow: how material leaves an archive, and whether it comes back | amendment rows 231, 237; spine row 74 (archive outflow) |
| 107 | Any living or cryogenic strand: what the site's cold can and cannot keep | amendment rows 231, 38, 44 |
| 108 | Copies kept elsewhere: safety duplication | amendment rows 231, 6 |
| 109 | What the site's cold does to what an archive holds (seed, ice core, film), surface against depth | amendment rows 231, 3, 102; handed row 229 ("whether anything degrades in store at this cold") |
| 110 | The dry air as an archive strength (seed lasts longer dry) | amendment rows 19, 125; spine row 6 |

## Search log

| S# | Search string (verbatim) | Served | What came back |
|--:|---|---|---|
| 101 | Svalbard Global Seed Vault black box arrangement depositor ownership seeds not tested -18 C permafrost | 104, 108 | used (custody form); permafrost-cooling half: DEAD END, SOURCES (no source says the vault relies on it) |
| 102 | FAO Genebank Standards base collection active collection safety duplication viability monitoring interval regeneration 85% | 104, 105, 108 | used (led to F5) |
| 103 | "Genebank Standards for Plant Genetic Resources for Food and Agriculture" 2014 -18 °C long-term storage 3-7% moisture content initial germination 85% monitoring one third | 105 | used for −18 °C and 3–7%; the standards text itself: DEAD END, TOOL (F1–F4) |
| 104 | seed longevity storage temperature below -20 C liquid nitrogen vapor comparison orthodox seeds Walters aging continues glassy state | 109, 107 | used (led to F7); the lettuce cryo study: snippet only (F45 refused) |
| 105 | intermediate seeds damaged by -20 C storage freeze sensitivity coffee citrus recalcitrant seeds cannot be dried cryopreservation embryonic axes | 107, 109 | used (led to F8) |
| 106 | Ice Memory sanctuary Antarctica snow cave -50 °C ice cores stored natural cold no refrigeration 2025 | 104, 109 | used (F10) |
| 107 | ice core storage temperature -50 °C vs -20 °C gas loss O2/N2 fractionation during storage degradation | 109 | used (F11, F12) |
| 108 | Dome A Antarctica firn temperature 10 m depth borehole snow temperature -58 annual mean | 109, 103 | used (F13, F14) |
| 109 | Dome A telescope frost on optics heating defrost instrument failure extreme cold PLATO CSTAR AST3 lessons | 101, 102 | used in part; the main papers too large to fetch (TOOL) |
| 110 | Antarctic Survey Telescope AST3 winter ice gear teeth axis stuck heating power not enough Dome A engineering report | 101 | used (F21); the jammed-gear leg: snippet only, UNVERIFIED |
| 111 | electronics extreme cold -55 °C failure modes electrolytic capacitor capacitance loss LCD solder joint thermal cycling fatigue cold soak | 101, 103 | vendor and forum pages only: not used as fact; DEAD END, SOURCES (no primary -55 °C data) |
| 112 | tin pest lead-free solder transformation beta to alpha tin -40 °C long exposure risk electronics study | 101, 109 | used (F25); sources disagree |
| 113 | cold storage film archive acclimatization remove from freezer condensation sealed bag warm to room temperature before opening Image Permanence Institute | 103, 109 | used (F26); the IPI page refused (F27) |
| 114 | genebank seeds removed from -18 °C cold room allow containers to warm to room temperature before opening avoid condensation moisture uptake | 103, 105 | used (F29); no genebank's own written protocol: DEAD END, SOURCES for the seed-specific form |
| 115 | cryopreservation storage must remain below -135 °C glass transition water biological activity stops vapor phase liquid nitrogen -150 genebank cryobank | 107 | used in part (F32); primary pages refused (F30, F31) |
| 116 | genebank germination test sample size seeds consumed per test 200 seeds ISTA 20-30 °C days viability monitoring depletes accession | 105 | snippets only (host unreachable, F33 refused): UNVERIFIED |
| 117 | Svalbard Global Seed Vault first withdrawal 2015 ICARDA Aleppo seeds regenerated returned to vault withdrawals history | 106 | used (F34) |
| 118 | Antarctic plateau relative humidity with respect to ice near saturation supersaturation Dome A Dome C surface winter humidity measurements | 110, 102 | used (F35); nothing for the real site itself: DEAD END, SOURCES for Dome A humidity |
| 119 | winter-over technician daily frost removal instruments South Pole radiometer domes brushing hoar frost clean sensors every day | 102, 103 | used (F37); the plateau-station daily routine itself: DEAD END, SOURCES |
| 120 | PLATO-A Dome A unattended observatory power diesel engines solar panels winter failures Iridium data Ashley | 101, 103 | used (F38); winter failure reports: DEAD END, SOURCES |
| 121 | field genebank in vitro slow growth cryobank shoot tips liquid nitrogen vegetatively propagated crops potato banana conservation methods compared costs | 107 | used (F42) |
| 122 | cable insulation cold bend test PVC brittle cracks below -40 °C flexing cables Antarctica silicone PTFE jacket installation temperature minimum | 101, 103 | vendor blog only; the maker's flyer was a dead link (F39): UNVERIFIED |
| 123 | thermal cycling solder joint fatigue larger temperature swing fewer cycles to failure Coffin-Manson electronics moved between cold outdoors and warm indoors | 103 | used (F40) |
| 124 | Svalbard seed vault 100-year storage experiment germination tested every five years results seed longevity | 105, 109 | used (F41) |
| 125 | saturation vapor pressure over ice at -60 °C table Pa value | 110, 103 | used (F43, formula); the tabled value: DEAD END, TOOL (tables are images or PDFs) |
| 126 | seed ultra-dry storage over-drying below critical moisture content damage longevity optimum equilibrium relative humidity 10-15% genebank | 110 | mixed evidence; proceedings unreadable (F44): UNVERIFIED |
| 127 | Arctic World Archive piqlFilm permafrost mine Svalbard data storage cold dry conditions 500 1000 years why Arctic | 104, 109 | operator's own claims: ORNAMENT, not fetched |
| 128 | Dome A low air pressure electronics overheating convective cooling reduced instruments heaters 4000 m Antarctic plateau design | 101 | used (F46); the plateau paper's abstract silent (F47) |
| 129 | brittle ice zone ice core relaxation store cores at site for a year before processing cracks bubble clathrate transition depth | 109 | used (F48) |

*Near-duplicates run: S102/S103 (the standards, two angles); S109/S110 (the telescope, two angles); S113/S114 (the retrieval wait,
archive and seed angles). Each is logged above as run.*

**Pages fetched (F#):**

| F# | URL | What it gave | Use |
|--:|---|---|---|
| 1 | openknowledge.fao.org/server/api/core/bitstreams/8ff3c108-…/content | HTTP 403 | NOT USED (refused) |
| 2 | cropgenebank.sgrp.cgiar.org/…/genebank_standards.pdf | host not found | NOT USED (TOOL) |
| 3–4 | fao.org/…/Genebankstandards-Nov2011english-2b.pdf | redirect, then compressed PDF unreadable | NOT USED (TOOL) |
| 5 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8472064 (Engels & Ebert, *Plants* 10:1904, Sept 2021) | the standards' figures, intervals, 85% rule, safety duplicate, distribution | CHANGES (F114, F115) |
| 6–7 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7347988/ (Solberg et al., *Front. Plant Sci.* 11:1007, 3 July 2020) | observed decline rates; aging continues | CHANGES (F117) |
| 8 | https://saveplants.org/?p=1243 (Center for Plant Conservation; Walters & Maschinski; site © 2020) | orthodox, intermediate, recalcitrant | CHANGES (F119) |
| 9 | ice-memory.org/sanctuary-in-antarctica/ | 404 | NOT USED (dead link) |
| 10 | https://www.cnrs.fr/en/press/ice-memory-foundation-opens-first-ever-sanctuary-mountain-ice-cores-antarctica-storing-these (14 Jan 2026) | the snow-cave sanctuary | CHANGES (F113) |
| 11 | https://meetingorganizer.copernicus.org/EGU25/EGU25-5176.html (EGU 2025 abstract) | −20 vs −50 °C gas loss | CHANGES (F112) |
| 12 | https://www.antarcticglaciers.org/?p=9620 (Bendle, 30 Jan 2020) | archive freezers ~−36 °C; −50 °C limits oxygen loss | CHANGES (F112) |
| 13 | https://www.antarctica.gov.au/about-antarctica/environment/weather/automatic-weather-stations/dome-a-details/ (updated 20 July 2005) | 10 m damping; inversion; anemometers in winter; −82.5 °C | CHANGES (F101–F103) |
| 14 | https://www.cambridge.org/core/product/10BF68D2A21C2E0355C5FCC018ECC6E1/core-reader (Xiao et al., *Ann. Glaciol.* 48, 2008) | 10 m firn −58.3/−58.2 °C; deviations < 0.2 °C; sensor trouble | CHANGES (F101–F103) |
| 15, 17 | arxiv.org/pdf/2010.04972 · arxiv.org/pdf/2302.06997 | too large to fetch | NOT USED (TOOL) |
| 16 | https://arxiv.org/abs/2010.04972 (Shang, *RAA* 20:168, 2020) | abstract only: site qualities | ORNAMENT |
| 18 | https://arxiv.org/abs/2302.06997 | abstract silent on cold | NOT USED (silent) |
| 19 | openpolar.no record (mirror seeing) | bot wall | NOT USED (refused) |
| 20 | spiedigitallibrary.org (de-icing paper) | blank | NOT USED (refused) |
| 21 | https://www.scifac.hku.hk/event/AST3/abstracts/YangShihai.html (2015 workshop abstract) | sensors and motors too cold in winter | CHANGES (F104) |
| 22 | https://arxiv.org/abs/1805.05566 | abstract silent | NOT USED (silent) |
| 23 | https://arxiv.org/abs/1612.02790 (Crouzet et al., SPIE 2016) | frost removal, heating plumes, shutter failure | CHANGES (F105) |
| 24 | oro.open.ac.uk/7678 | 403 | NOT USED (refused) |
| 25 | https://sst.semiconductor-digest.com/?p=36879 (Rinne, undated) | tin pest rate and field evidence | ORNAMENT (F123) |
| 26 | https://www.archives.gov/preservation/storage/cold-storage (reviewed 3 July 2025) | 24-hour acclimation | CHANGES (F110) |
| 27 | filmcare.org/thermal_equilibration | 403 | NOT USED (refused) |
| 28 | nps.gov/…/14-10_508.pdf | compressed PDF unreadable | NOT USED (TOOL) |
| 29 | https://home.nps.gov/subjects/hfc/monitoring-and-accessing-collections-in-cold-storage.htm (updated 18 Dec 2019) | 8 hours or overnight; condensation | CHANGES (F110) |
| 30, 31 | PMC6033440 · fishersci.co.uk lab-reporter | captcha · 403 | NOT USED (refused) |
| 32 | https://ceramics.org/ceramic-tech-today/glass-transition-temperature-cryopreservation/ (4 Nov 2025) | a cryoprotectant solution's glass transition, −131 °C | CHANGES (F120, support) |
| 33 | link.springer.com/article/10.1007/s10722-024-02019-x | sign-in redirect | NOT USED (refused) |
| 34 | https://www.seedvault.no/news/withdrawal-of-icarda-aleppo-seeds-accomplished/ (11 Sept 2019) | three withdrawals; germinated well; redeposit | CHANGES (F116) |
| 35 | https://essd.copernicus.org/articles/14/1571/2022/essd-14-1571-2022.html (Genthon et al., 7 Apr 2022) | supersaturation over ice | CHANGES (F106) |
| 36 | psl.noaa.gov/…/D-ICE_SciencePlan_2017.pdf | compressed PDF unreadable | NOT USED (TOOL) |
| 37 | https://amt.copernicus.org/articles/14/1205/2021/ (Cox et al., 16 Feb 2021) | daily dome cleaning; 77% mitigation; re-icing | CHANGES (F107) |
| 38 | https://spie.org/news/1284-hybrid-powered-astronomical-laboratory-for-antarctica (20 Oct 2008) | waste heat kept off instruments; ultracapacitors | ORNAMENT (F109) |
| 39 | southwire.com cable flyer | 404 | NOT USED (dead link) |
| 40 | https://en.wikipedia.org/wiki/Solder_fatigue | thermal-cycling fatigue | CHANGES, candidate (F124) |
| 41 | https://www.mdpi.com/2223-7747/9/5/579 (Solberg et al., *Plants* 9:579, 2 May 2020) | 30 years in permafrost at −3.5 °C | CHANGES (F118) |
| 42 | https://www.croptrust.org/news-events/news/chilling-out-for-conservation/ (23 Mar 2023) | cryobank refills, costs, labor | CHANGES (F120) |
| 43 | https://cires1.colorado.edu/~voemel/vp.html | vapor-pressure formulas | CHANGES, as inference (F111) |
| 44 | npn.rngr.net proceedings PDF | compressed PDF unreadable | NOT USED (TOOL) |
| 45 | pubmed.ncbi.nlm.nih.gov/15157772/ | cookie wall | NOT USED (refused) |
| 46 | https://physicstoday.aip.org/letters/keeping-equipment-cool-can-be-a-challenge-at-antarctic-ground-station (Powell, 1 Dec 2013) | thin air weakens cooling | CHANGES, instruments only (F108) |
| 47 | https://arxiv.org/abs/1608.02345 | abstract silent | NOT USED (silent) |
| 48 | https://www.cambridge.org/core/product/73F743BA75BAA38500B6CBB90528EC49 (Neff, *Ann. Glaciol.* 55(68), 2014) | brittle ice held on site to relax | CHANGES, candidate (F126) |

## Findings

| # | Q | Finding | Source(s) | Standing | Bears on | CHANGES / ORNAMENT |
|--:|--:|---|---|---|---|---|
| 101 | 109 | **The real site has two colds.** At 10 m the firn measured −58.3 °C (2005) and −58.2 °C (2006), with monthly deviations under 0.2 °C; at that depth the seasonal swing is damped out and the temperature sits near the annual surface mean | F14; F13 (principle, no value); a second measurement (−58.2 °C, Chen 2010) seen in a search snippet only | value ONE SOURCE; damping VERIFIED | amendment row 3 NARROWS ("no season" holds below the surface only; the surface keeps the spine's monthly range −34.9 to −64.2 °C, spine L119); handed row 229 ADDS | CHANGES: where a thing is kept decides whether it sees a season |
| 102 | 103 | **The lowest meter is the coldest air.** In winter the air 1 m up was often more than 10 °C colder than at 2 m; the 2005–06 mean at 1 m was −53.0 °C | F14; F13 (same station data) | ONE SOURCE (one data root, two documents) | spine row 12, amendment row 69 ADD (anything set on the surface, and any work done at ground level, sits in the coldest layer) | CHANGES (small) |
| 103 | 101 | **Some instruments at the real site stop in winter.** The weather station collected no winter wind data, being "too cold for the anemometers to work properly"; its winter snow-height data were cut as unreliable, suspected a sensor problem "in the extremely low winter temperatures" | F13; F14 | VERIFIED (two documents; one station, so one site case) | amendment row 67 NARROWS (machines are not always kept running: some are left to stop); spine row 9 SUPPORTS | CHANGES |
| 104 | 101 | A telescope control-system abstract for the real site: sensors and motors "should be used at low temperature"; "It is too cold for them to work properly during winter." Search snippets (not opened: PDFs too large) add frost on the entrance window, a heater blower that spoiled image quality, ice-jammed gears and a shutter dropped to avoid cold failures | F21; S109, S110 snippets | abstract ONE SOURCE; the rest UNVERIFIED | amendment row 67 NARROWS; row 69 bears | CHANGES (abstract only) |
| 105 | 102 | **Frost and the cure that spoils the work.** At another plateau dome (Dome C, real-world), over six winters: a defrosting system kept ice off the mirrors; routine upkeep included "ice dust removal"; the heating system's turbulent plumes made the image 2.5 times wider than specified; the shutter "did not close properly after two winters" and was heated to fix it | F23 | ONE SOURCE | amendment row 69 and row 145 (CF-1's third object: the keepers' own warmth is a hazard to what is kept) SUPPORT; row 50 SUPPORTS | CHANGES |
| 106 | 110, 102 | **Dry in amount, saturated in effect.** Plateau surface air holds very little water, yet "more often than not" is supersaturated with respect to ice; ordinary sensors cannot read above 100% | F35 (Dome C, real-world; no Dome A record found) | ONE SOURCE (one group) | spine row 6 NARROWS ("devoid of moisture" is true of amount, not of saturation); amendment rows 19, 125 NARROW; explains rows 105 and 107 | CHANGES |
| 107 | 102, 103 | **Clearing frost is a daily named task, and not enough.** In cold climates manual dome cleaning is "a routine activity"; "the standard procedure of daily cleaning … is insufficient"; heated or ventilated housings stopped icing 77% of the time on average; cleaning with alcohol sometimes made the dome re-ice at once | F37 (an Arctic site, real-world) | ONE SOURCE; convergence with row 105 (below) | amendment row 49 SUPPORTS (a named, scheduled trade), row 50 SUPPORTS | CHANGES |
| 108 | 101 | **Thin air weakens cooling, so equipment can overheat in deep cold.** At the South Pole (real-world), forced-air cooling lost capacity ("about 15% at 3000 m"); a snippet from a paper on the real site adds overheating there and power supplies derated about twofold | F46; S128 snippet | ONE SOURCE (+ UNVERIFIED snippet) | instruments only; canon: altitude costs a robot nothing (cold file L12; robot sheet L23), so **nothing is carried to residents** (Q-104) | CHANGES for instruments |
| 109 | 101 | An unattended observatory module at the real site: engine waste heat "cannot be used to warm the instruments" (it warms fuel and oil); instruments carry their own heaters 50 m away on a cable; ultracapacitors chosen over batteries "for … improved low-temperature performance"; 204 days autonomous | F38 (20 Oct 2008) | ONE SOURCE | amendment rows 50, 69 SUPPORT (heat kept off instruments) | ORNAMENT |
| 110 | 103 | **Every retrieval from cold storage waits.** A cold item brought into warmer air below its dew point takes condensation; archives acclimate film 24 hours in its packaging where there is no acclimation room; a museum service leaves cold boxes out "approximately 8 hours or overnight" and wipes the condensation | F26; F29 | VERIFIED | amendment row 69 ADDS (crossing the temperature line costs time, not only warmth); row 53 ADDS (reading has a wait) | CHANGES |
| 111 | 110, 103 | **The dry-air strength lies in warmed air.** From the ice vapor-pressure fit (log₁₀eᵢ = −2663.5/T + 12.537): ice at −58.3 °C ≈ 1.38 Pa, at −53.9 °C ≈ 2.45 Pa; water at 15 °C ≈ 1,704 Pa. So outside air warmed to 15 °C with nothing added has a relative humidity of about 0.08% (0.10% even if the outside air was 120% over ice) | F43 (formulas); my arithmetic | UNVERIFIED (inference from sourced formulas) | amendment rows 19, 125 NARROW (cold outside air does not dry seed; warmed outside air dries far below the 10–15% drying standard, row 114); row 110's wait would depend on moisture added indoors, which no Kunlun line writes | CHANGES (candidate) |
| 112 | 109 | **Ice cores need colder than built stores give.** Samples moved at −20 °C, "even for only a few months", showed about −5‰ δO₂/N₂ against samples kept at −50 °C; large archive freezers run near −36 °C, and −50 °C limits the oxygen loss | F11 (EGU 2025, abstract); F12 (2020) | VERIFIED | amendment row 3 ADDS (the buried cold, row 101, meets the strictest real ice standard with no machinery; the January surface mean, −34.9 °C, does not); §22 L2306–2310 (ice-core science, half mandated) bears | CHANGES |
| 113 | 104, 109 | **A real cold-plateau archive with no machinery.** At Dome C (real-world) a snow cave 35 m long, 5 m high and wide, about 5 m under the surface, holds mountain ice cores near −52 °C year-round, "no … mechanical refrigeration"; opened 14 Jan 2026; cores came by a −20 °C cold chain; access is to rest on "scientific criteria only", the cores managed "as a global common" | F10 | ONE SOURCE | amendment rows 3, 102 SUPPORT (a leg on G2's root); its custody form ADDS a real form (row 104 table) | CHANGES |
| 114 | 104, 105, 108 | **The standard working forms.** Base collection −18 ± 3 °C at 15 ± 3% RH; active collection 5–10 °C; drying at 5–20 °C and 10–25% RH; monitor at one-third of the time to fall to 85% of initial viability, at most 40 years (10 years for long-lived kinds, 5 for short-lived, if unknown); regenerate below 85% of initial or when stock runs low; distribute only from the active collection, never from the base; a safety duplicate at a distant bank "under the same or better conditions", enough for one regeneration | F5 (2021); S103 snippets (−18 °C or cooler; 3–7% moisture) | VERIFIED (temperatures); ONE SOURCE (the rest) | amendment row 53 SUPPORTS and fills; spine row 17 bears; row 44 SUPPORTS (regeneration is growing) | CHANGES |
| 115 | 104, 108 | **The custody form.** At Svalbard (real-world) depositors keep ownership, only they withdraw, the vault "never open[s]" their boxes, and "monitoring of seed viability and regeneration schedules remain the responsibility of the depositor"; −18 °C | S101 snippets (government of Norway page; NordGen FAQ); F5 (Svalbard as a −18 °C safety site) | VERIFIED | spine rows 13, 17 bear (a custody vault does no cataloging of contents); amendment row 6 ADDS | CHANGES |
| 116 | 106 | **Outflow loops through a warm place.** A depositor withdrew from the custody vault in Sept 2015, in 2017 and Aug 2019; the 2015 and 2017 seeds "germinated well"; they were multiplied in fields elsewhere and 42,729 accessions redeposited since 2017 | F34 (11 Sept 2019); S117 snippets (2015 first withdrawal) | withdrawal VERIFIED; germination and redeposit ONE SOURCE | amendment row 237 (the archive's outflow) ADDS a real form; row 44 SUPPORTS | CHANGES |
| 117 | 105, 109 | **Cold slows aging; it does not stop it.** Across four cold-storage studies germination fell 0.95% a year (91.9% → 58.4% over a mean 35.7 years); under recommended conditions about 0.2–0.3% a year; viability equations over-predict life two- to threefold; some families are short-lived | F7 (2020); F5 cites the same 0.2–0.3% | ONE SOURCE (shared root) | amendment row 53 SUPPORTS (testing never closes); row 27 bears | CHANGES |
| 118 | 105, 109 | **Natural cold, tested on a century schedule.** Seeds in a permafrost mine at −3.5 ± 0.2 °C since 1986, tested at 2.5-year then 5-year steps to 2086: median germination 92% → 80% after 30 years; the wettest lots did worst. The custody vault's own 100-year experiment began 2020, first test 2030 (snippet) | F41 (2 May 2020); S124 snippet | ONE SOURCE | amendment rows 3, 102 SUPPORT (natural cold keeps); row 53 ADDS (a test schedule longer than a keeper's tenure, for humans) | CHANGES |
| 119 | 107, 109 | **The cold keeps only dry orthodox seed.** Orthodox seed dried below 12% water keeps in a freezer ("in glass"); intermediate seed "may have only a 5 year lifespan when stored at -20°C" and needs liquid nitrogen; in recalcitrant seed "water … forms lethal ice crystals" | F8; S105 snippets (one genus dies at −18 °C) | VERIFIED | amendment row 38 SUPPORTS and NARROWS (what keeps at rest when frozen is dry, desiccation-tolerant material); row 3 NARROWS; row 1 of the spine NARROWS ("a seed" is kept only if dry and orthodox) | CHANGES |
| 120 | 107 | **A cryogenic strand is a supplied keeping.** Cryobanks hold material at about −196 °C and refill tanks "every once in a while" (about USD 2 a sample a year, mostly refills); entry costs about USD 400 and one skilled worker prepares 40–70 samples a year; field and in-vitro living collections are "particularly vulnerable" to pests and disease; a common cryoprotectant solution vitrifies at −131 °C | F42 (23 Mar 2023); F8 (must stay at liquid-nitrogen temperatures); F32 | VERIFIED | amendment row 38 SUPPORTS; row 44 SUPPORTS; spine row 8 bears (a second supplied load beside warmth and charge). The site's coldest (record −77.0 °C, spine L120; 10 m firn −58.3 °C) is far above any cryogenic level | CHANGES |
| 121 | 110 | Whether over-drying harms seed is disputed (some sources: no harm below standard; others: species-specific harm, and the best moisture rises as storage gets colder) | S126 snippets only | UNVERIFIED | row 111's consequence held | — |
| 122 | 105 | A germination test commonly uses 200 seeds (50–100 in practice), consuming stock | S116 snippets only | UNVERIFIED | amendment row 53 bears | — |
| 123 | 101, 109 | Tin pest: tin turns to powder below 13.2 °C after an incubation; one source puts the peak rate near −2.5 °C, falling fast with colder temperature, another (snippet) at −30 to −40 °C; "little evidence of this in solder joints" | F25; S112 snippets | ONE SOURCE, sources conflict | handed row 229 (degradation in store) bears weakly | ORNAMENT (cut; see Divergences) |
| 124 | 103 | **Repeated crossings wear things.** Temperature cycling drives thermomechanical fatigue in solder through expansion mismatch; larger strain ranges give fewer cycles to failure; "the largest portion of electronic failures" are put down to temperature cycling (an estimate) | F40 | ONE SOURCE | amendment row 69 ADDS (equipment carried in and out wears; equipment left in the steady buried cold of row 101 does not cycle) | CHANGES (candidate) |
| 125 | 103 | Cables and hoses rated to operate cold may crack if bent cold; reels are pre-warmed before laying | S122 vendor blog only | UNVERIFIED | row 69 bears | — |
| 126 | 109 | **What the cold keeps, it keeps brittle.** Brittle ice-core sections are best held as long as possible to relax before cutting, including over a winter on site; one coastal core grew "prohibitively brittle" after 6 months at −30 °C and cut cleanly after another year at −18 °C; a snippet (another study) says storage down to −50 °C stops volume relaxation | F48 (Neff 2014); S129 snippet | ONE SOURCE (+ UNVERIFIED snippet) | amendment row 168 (new both-are-true candidates) ADDS one: the cold that keeps the gas record also keeps brittle ice brittle | CHANGES (candidate) |
| 127 | 104 | A data archive on film in a permafrost mine on Svalbard (real-world) claims centuries of life from passive cold | S127 snippets (the operator's own claims) | UNVERIFIED | none | ORNAMENT |
| 128 | 101 | The real site's weather-station page records −82.5 °C in July 2005, against the spec's record low −77.0 °C (spine L120) | F13 | ONE SOURCE | not adjudicated; the spec governs in-run (RF-105) | ORNAMENT |

**Counts:** findings 28 (101–128): **VERIFIED 8** (103, 110, 112, 114, 115, 116, 119, 120) · **ONE SOURCE 15** (101, 102, 104,
105, 106, 107, 108, 109, 113, 117, 118, 123, 124, 126, 128; row 101's damping half is verified, its value is not; row 104's snippet
half is UNVERIFIED) · **UNVERIFIED 5** (111, 121, 122, 125, 127). **CHANGES 21** (three of them candidates: 111, 124, 126) ·
**ORNAMENT 4** (109, 123, 127, 128) · held with no effect 3 (121, 122, 125).

## What it causes

*Research consequences for Step 3B and the phases, never phase findings.*

1. **Surface cold and buried cold (rows 101, 112, 119, 102).** (1) The site gives a seasonal cold at the surface (monthly −35 to −64 °C)
   and a steady cold about 10 m down (~−58 °C, ±0.2 °C). (2) So an archive below the seasonal layer meets the strictest real
   standards (ice cores ≤ −50 °C; seed ≤ −18 °C) with no machinery and no season, while anything kept at the surface sees a summer
   that is too warm for ice cores. (3) So the keeping work at Kunlun is placing things deep enough and bringing them up: the cost lies
   in moving things, not in holding them, and "what lies still" (spine row 64) narrows to *what lies still below the surface*.
2. **The archive holds both halves of the axis (rows 119, 120).** (1) The cold keeps only dry, desiccation-tolerant material; it
   kills wet seed and cannot reach cryogenic levels. (2) So any living or cryogenic strand is a supplied keeping (liquid nitrogen
   refills, warm growing space), on the same side as warmth and charge. (3) So in a lean supply the archive splits: the cold-kept
   holdings are untouched and the supplied strand can be lost at once (spine row 55's imposed half, inside the archive itself).
3. **Testing ties the archive to a warm place (rows 114, 116, 117, 118).** (1) Cold slows aging but does not stop it, so every real
   bank tests (on intervals of 5 to 40 years) and regenerates below 85%. (2) Testing means germinating seed in warmth and spending
   stock; regenerating means growing plants, which the site cannot do (amendment row 44). (3) So Kunlun's archive is either a
   **custody vault** that leaves testing to whoever deposited (the Svalbard form) or a **working bank** with an outflow-and-return
   line to a growing place (the withdrawal loop); which one it is decides whether its keepers are custodians or a working bank's trade
   (Q-101).
4. **Every crossing costs time (rows 110, 111, 124).** (1) Things brought from the cold into warm air take condensation; archives
   wait 8 to 24 hours. (2) At Kunlun, warmed outside air holds almost no water (~0.1% RH at 15 °C), so the wait depends on how much
   moisture the interior adds, which no line writes. (3) If the interior stays as dry as warmed outside air, retrieval is quick and the
   archive is easy to read; if not, every reading costs a wait, and things carried in and out repeatedly also wear by cycling.
5. **Frost and the warmth against it (rows 105, 106, 107, 109).** (1) Air saturated over ice lays frost on any colder surface. (2) Real
   practice clears it daily by hand or with heat, and the heat spoils the measurement (wider images). (3) So clearing instruments is a
   named daily trade (amendment row 49), and the keeper's choice each day is between ice on the optics and heat in the beam: amendment
   row 145's third object gets a working form.
6. **Some instruments simply stop (rows 103, 104).** (1) At the real site some sensors and motors do not work in winter. (2) So
   amendment row 67 ("machines are kept running in deep cold") narrows: some are designed for it, some are left to stop. (3) Because the
   city's best observing season is its coldest (spine CF-2), which instruments are winter-capable is a Phase 3 design question.
7. **Brittle in the cold (row 126).** (1) Brittle ice relaxes better if held before cutting. (2) Deep cold, which keeps the gas
   record, may slow that relaxation. (3) So the ice-core strand may hold cores for long periods before they can be read: a backlog made
   by the same cold that keeps them (candidate only).

## Divergences, cautions and convergence

**Where Kunlun need not follow a source.**
- The custody vault's black box is a choice, not a rule: Kunlun's spec calls the seeds "one more catalog" (spine row 13, L13 via
  the spine), which leans toward a keeping that catalogs; both forms are written side by side, none adopted (Q-101).
- The snow-cave sanctuary's international governance ("a global common") is not carried: who decides about Kunlun's archive is law,
  which waits for the DCI (brief §4 item 12); only the physical form (a cave in natural cold, no machinery) is used.
- Every human handling step in these sources (gloves, acclimation for staff comfort) is human; no robot handling mechanism,
  temperature or rate is written (spine L20; amendment row 214).
- Low-pressure overheating (row 108) is written for instruments only; canon says altitude costs a robot nothing.

**Vivid details cut.** The war behind the 2015 withdrawal (only the withdraw-regenerate-return loop is kept); the "doomsday" framing;
tin pest's historical anecdotes and the mechanism itself (contested, weak at this cold: row 123); the film archive's centuries claims
(row 127); the −82.5 °C figure as a record (row 128, not adjudicated).

**Independent convergence (connection checked from the sources only).**

| Practice, and the same reason | Legs | Connection | Count |
|---|---|---|---|
| Frost on optical surfaces cleared daily or by heat, because cold saturated air lays ice on colder surfaces | telescope at Dome C (real-world, F23); radiometer network in the Arctic (F37); telescope at the real site (snippet only, not counted) | different programs, instruments and continents; no shared root found | **2** (3 if the snippet leg is verified) |
| Records kept in natural cold with no machinery, because the medium holds them for free | snow cave at Dome C (F10); permafrost-mine seed experiment (F41); film archive in a Svalbard mine (snippet) | the film archive shares the archipelago and the custody model's root with the seed sites: counted with them | **2**, on G2's root: counted once with G2, never an independent generator (amendment row 102) |
| Instruments stopped or failing in winter cold | weather station at the real site (F13, F14); telescope control at the real site (F21); a shutter at Dome C (F23) | two legs share the real site | **2** (one per site) |

**Sources whose only use would be the real station's operator, program or history: not used.** The telescope and observatory
papers for the real site (F16, F18, F21, F22, F38, F47) come from the real station's national program and partner universities; they
are used only for what the cold did to instruments on the site, never for who ran them. The weather-station operator (F13, F14) is a
coordinate only. The search returns naming the real station's expedition series (S110) were not used for anything.

**Cautions.** Real-world places are marked (real-world); no Tepenian location is named; scale: every real archive and station here is
small, so mechanisms only (amendment row 220); no demonyms.

## Dead ends
- S101's permafrost half: SOURCES (no source says the vault relies on permafrost for cooling).
- S103, S125: TOOL (the standards text and the vapor tables sit in PDFs or images the fetch tool could not read).
- S111: SOURCES (no primary low-temperature electronics data; vendor and forum pages only).
- S114: SOURCES (no genebank's own written warm-up protocol).
- S118: SOURCES (no humidity record for the real site itself; Dome C only).
- S119: SOURCES (no written daily frost routine for a plateau station).
- S120: SOURCES (no winter failure reports for the unattended module).
- F15, F17: TOOL (full papers too large to fetch).

## Open threads
1. The two telescope papers for the real site (frost, the heater blower, ice-jammed gears, a dropped shutter): would turn row 104's
   snippets into findings and add a third convergence leg.
2. The real-site review's advice that cooling a part and checking it warm "only verifies storage, not operation" (snippet): would
   separate storage survival from working in the cold, for the archive's own equipment.
3. A second 10 m firn measurement (the 2010 report seen in a snippet): would verify row 101's value.
4. Humidity at the real site itself: would confirm row 106 there, not only at Dome C.
5. The custody vault's 100-year test (first results 2030): no data yet.
6. Over-drying, and whether the best seed moisture rises as storage gets colder (row 121): would decide row 111's consequence.
7. A study saying −50 °C storage stops brittle-ice volume relaxation (snippet, row 126): would firm up chain 7.
8. The snow-cave sanctuary's charter: what "access on scientific criteria" means in practice (custody rules; for Phase 7 forms only).
9. Keepers who guarded a seed archive through hardship (not searched; vivid, transcription risk): might give a disposition-form for
   amendment row 70, only if earned.

## Documents wanted
| URL | What it would answer |
|---|---|
| fao.org Genebank Standards (2014) and the 2011 draft (F1, F3–F4) | the exact standards text behind row 114 |
| arxiv.org/pdf/2010.04972; arxiv.org/pdf/2302.06997 | instrument behavior in winter at the real site (row 104; thread 1, 2) |
| nps.gov Conserve O Gram 14/10 (F28) | cold-storage retrieval practice (row 110) |
| psl.noaa.gov D-ICE science plan (F36) | frost accretion rates on domes (row 107) |
| npn.rngr.net storage proceedings (F44) | moisture against storage temperature (row 121) |
| pubmed 15157772 (F45) | seed half-lives in liquid nitrogen vapor and liquid (row 117) |
| link.springer.com 10.1007/s10722-024-02019-x (F33) | test sample sizes and seed spent (row 122) |
| oro.open.ac.uk/7678 (F24) | tin pest at −18 and −40 °C (row 123) |
| filmcare.org thermal equilibration (F27) | equilibration times (row 110) |

## Sites that refused
openknowledge.fao.org (403) · openpolar.no (bot wall) · spiedigitallibrary.org (blank) · oro.open.ac.uk (403) · filmcare.org (403) ·
pmc.ncbi.nlm.nih.gov/PMC6033440 (captcha) · fishersci.co.uk (403) · link.springer.com (sign-in) · pubmed.ncbi.nlm.nih.gov (cookie
wall). Not refusals: cropgenebank.sgrp.cgiar.org (host not found), ice-memory.org and southwire.com (404). No refusal was worked around.

## Sheet validation (Robot_Physiology_Quick_Reference.md, as it stands 2026-12-01)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| 101 | L3–4 (the cold file is 184 lines) | cold file, `wc -l` | **MATCHES** (184) |
| 102 | L18–19 (dressed or not dressed; never gated by her body) | the general physiology file's Appearance and Clothing section, no line given | **NOT CHECKABLE** (no line; off this list) |
| 103 | L23–24 (altitude costs nothing; cold a great deal) | cold file (L21 says "in full") | **MATCHES** cold L12–14 (condensed) |
| 104 | L37–39 (embrittlement, lubricant below ~−40 °C, elastomer glass transition) | cold file | **MATCHES** cold L79–83 (the sheet omits the worked example in L81) |
| 105 | L44–46 (open items: siligel, rates, plating repair, coolant) | cold file | **MATCHES** cold L131–140 for the four items; the cold-death clause points to the sheet's own end section, off this list: **NOT CHECKABLE** |

## HANDED FORWARD

| # | Target | Row handed forward | Findings |
|--:|---|---|---|
| 101 | **Step 3B** | Two colds: surface seasonal against steady buried (~−58 °C); the archive's depth decides whether it is kept free of season; the ground-level cold layer | 101, 102, 112 |
| 102 | **Step 3B** | The archive's real forms side by side (custody vault; working bank; base and active; safety duplicate) and its testing and outflow loop through a warm growing place | 114–118 |
| 103 | **Step 3B** | What the cold keeps and does not: dry orthodox seed and ice (kept); wet, intermediate and recalcitrant seed (killed or not kept); cryogenic and living strands (supplied) | 119, 120 |
| 104 | **Step 3B** | Instrument costs beyond §3: frost and the heat against it; instruments that stop in winter; low-pressure overheating; cycling wear; the retrieval wait and its dependence on interior moisture | 103–111, 124 |
| 105 | **Step 3B** | Candidates only: dry warmed air as a drying room (over-drying unsettled); brittle ice held to relax | 111, 121, 126 |
| 106 | **Phase 3** | Built form and supply: the archive's depth; any liquid-nitrogen supply if a cryogenic strand exists; which instruments are winter-capable; heat kept off instruments | 101, 103, 109, 120 |
| 107 | **Phase 4** | Daily frost clearing as a named trade; the retrieval wait; work at ground level in the coldest layer | 102, 105, 107, 110 |
| 108 | **Phase 6** | The archive holds both halves of the axis: the cold-kept past and the supplied strand | 119, 120 |
| 109 | **Phase 7** | The archive's outflow and custody rules (withdrawal rights, testing duty, duplicates), forms only; law waits for the DCI | 113, 115, 116 |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

*Every recommended answer is PROVISIONAL.*

- **Q-101 — Is Kunlun's seed archive a custody vault (holds others' sealed deposits, no testing), a working bank (tests,
  regenerates, distributes), or a base collection with a working partner elsewhere?** Recommended: leave unwritten in-run; Step 3B
  writes the three real forms side by side (rows 114–116); the spec's "one more catalog" leans toward a cataloging keeper, not a
  sealed black box.
- **Q-102 — Is the archive kept below the seasonal layer?** Recommended: no layout is written (spine REQ-11); Step 3B records that at
  the real site the buried cold is steady near −58 °C and the surface is seasonal (row 101).
- **Q-103 — Does the archive hold any living or cryogenic strand?** Recommended: hold; if it does, write that strand as a supplied
  keeping, not kept by the cold (row 120).
- **Q-104 — Do the equipment effects found here (frost on cold surfaces, condensation on crossing, cycling wear, low-pressure
  overheating) bear on a robot's body?** Recommended: no, not in-run; the cold file governs, and these go, if anywhere, to its national
  open items, the developer's to rule.
- **Q-105 — Does each of the nation's two deep seed archives hold the other's safety duplicate?** Recommended: ask; write no relation
  meanwhile (another location: not used).
- **Q-106 — The real site's −82.5 °C reading (July 2005) against the spec's −77.0 °C record low.** Recommended: the spec governs; note
  it for after the run.

- **RF-101 — Tin pest** at this cold: contested and weak (row 123). Not adopted.
- **RF-102 — Over-drying in warmed outside air** (rows 111, 121). Not adopted until sourced.
- **RF-103 — Brittle ice held to relax under a cold that slows relaxation** (row 126). Not adopted; a both-are-true candidate.
- **RF-104 — A cold-film data archive** (row 127). Not adopted (operator's claims).
- **RF-105 — The −82.5 °C reading** (row 128). Not adjudicated.

- **REQ-101 — The Documents wanted list, through the developer** (no shell downloads). Sensitivity: moderate.
- **REQ-102 — Kunlun's own archive lines** (spec L5, L9, L13 at their source), carrying amendment REQ-10: what the spec says the
  archive does. Sensitivity: high (decides Q-101).
- **REQ-103 — To the orchestrator:** the fetch tool saved four PDFs into the session's tool-results folder on its own (F4, F28, F36,
  F44); I did not open them. Whether a reader may read such a saved copy of a public web document is not stated in the brief.

## PROOF blocks

*No positional line on this list carries a name the brief forbids; no EXEMPT line is needed.*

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
QUOTE: ⛔ **A RECALLED fact is a guess wearing a confident tone.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: **What lies still is what keeps at rest when frozen; what is kept warm is not kept by the cold**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: **Per source: did this CHANGE a finding, or ORNAMENT one?**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: How these robots handle death is **kept reserved in this run** and **solved later, only once the DCI is fully complete, both its human results and its human-to-robot translation results.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: 1-50
LINES: 50
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: 
LLAST: - **Siligel (food):** maintains/repairs internal systems. **Energy replenishment is the FIRST function; repair
QUOTE: Exposure is a preparation problem, the same category it is for a human — not a species-level limit.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: A knock that dents at −10 °C **cracks** at −50 °C.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Division_of_Industry/16_Per_City_Three_Tier_Run.md
LRANGE: 247-248,286,2256-2348
LINES: 96
L1: | City | Subnet | D | Workforce | base% | MAND% | **FREE%** | src |
LMID: 
LLAST: 
QUOTE: **The half-split keeps the paleoclimate-for-its-own-sake portion free.**
