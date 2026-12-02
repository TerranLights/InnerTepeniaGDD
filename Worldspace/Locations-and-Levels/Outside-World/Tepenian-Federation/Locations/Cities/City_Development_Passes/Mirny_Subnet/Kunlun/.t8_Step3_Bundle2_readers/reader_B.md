# Kunlun ULM Step 3, Stage 3A, bundle 2 (the relay's form) — T8 Round 1, reader B

*No STOP note: WebSearch never refused. Research run 2026-12-01. Nothing here is declared complete.*

## 0 · Reading log
- (started 2026-12-01) output file created; reading the list file next.
- List file read: 8 entries, matching the brief's §0 item 3 (paths and spans agree). Entry 8's span is two single lines, 173 and 258.
- Entry 1 `Datasheets/Step_3.md` read whole. `wc -l` = 13 (Read shows no line 14). First line 1 "# Kunlun — Datasheet · Step 3"; middle line 7 "|---|---|---|"; last line 13 "names a real deficit to aim at". DRAFT; dated before Step 2 ran; says no research log exists (differs from live: entry 7 is that log).
- Entry 2 `00_RUNBOOK.md` 2569–2661 read in one Read (93 lines). First 2569 "# Step 3 — Research, aimed"; middle 2615 (47th) "the one least like the others." (my first note named 2614's "**3.3 Prioritize" by mistake; corrected after `sed -n '2615p'`); last 2661 blank (checked with sed).
- Entry 3 `02_Spine.md` read whole in two Reads (wc -l 762). First line 1 "# Kunlun — ULM Step 2: the spine"; middle 381 "     conditions their work needs.**" (my first note named L382's words by mistake; corrected after `sed -n '381p'`); last 762 "| SP-24 | **The EXEMPT mark". Relay rows: 13, 14, 17, 18, 28, 32; RF-13; REQ-9; Q-6; HANDED FORWARD 65–68.
- Entry 4 `02.2_Step2_Amendment.md` read whole in three Reads (wc -l 641; Read's 642nd line is phantom). First line 1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle 321 "| 166 | **Row 55's third term**"; last 641 "| *Slips corrected* |". My bundle: row 227 (L463). Rows bearing on the relay: 5, 7, 45, 46, 52, 94, 104, 106, 115, 132, 136, 149, 154, 168(2), 226, 235; Q-11, Q-12; REQ-4; RF-6, RF-7.
- Entry 5 `Research_Logs/README.md` read whole (wc -l 135). First 1 "# Research Logs — one per location"; middle 68 blank (checked with sed); last 135 "> prevent.*". A complete log: strings verbatim, accepted and rejected sources, not-used rows, dead ends (QUERY or SOURCES), near-duplicates, open threads, CHANGE or ORNAMENT. Real station: site, not operator.
- Entry 6 `DEVELOPER_RULINGS_LOG.md` 2095–2121 read in one Read (27 lines). First 2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle 2108 (14th) "| | |"; last 2121 "| **Files** | ... 17:08. |". DR-147 item 2(a): site used early as a communications node for its altitude and its position for radio; L2102 background points to the log's Entry 2.
- Entry 7 `Kunlun_Research_Log.md` 27–64 then 591–593, two Reads (38 + 3 = 41 lines). First 27 "## Entry 2 · 2026-11-29 · Background"; middle (21st of 41) = L47 "**A physics point for Step 3"; last 593 "*(Carried from the measured" (carries another location's name: EXEMPT). Entry 2's physics point: the dome may sit deep inside the polar cap (recalled pole position, unverified); candidates: line-of-sight, upward links through dry air, radio quiet, the geostationary horizon. Refusing sites: two, carried.
- Entry 8 spec L173 and L258, one Read each (2 lines). First and middle = L173 "**Re-resolved 2026-07-06:**"; last = L258 "- **Reachability — resolved 2026-07-06:**". Both carry names the brief forbids (a demonym; other locations and persons): EXEMPT. L173: the relay "taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures". L258: the city's comms infrastructure reaches orbital structures, and is the only city with that capability (capability clause, as the spine uses it).
- All 8 entries read. Research run (27 searches, 51 fetch attempts). Every PROOF field compared read-only against `sed -n` output before hand-back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (read first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Cities/Research_Logs/Kunlun_Research_Log.md` | 27–64, 591–593 (41) | ✅ OPENED |
| 8 | `Cities/Specs/Mirny subnet/Kunlun.md` | 173, 258 (2) | ✅ OPENED |

The brief and the list agree on all 8 entries. No other file was opened. The two PDFs that WebFetch saved to the session's tool-results folder (arXiv 1001.4941, the EGU abstract, a CMB-S4 slide deck) were **not** opened: they are outside the list.
**Datasheet against live:** entry 1 L8 says the city's research log "does not exist yet"; entry 7 is that log, live (Entry 2 dated 2026-11-29). The live source governs; the datasheet is dated.
**Generators used:** **G3** (contract L246, as spine L85–86 and row 13 cite it: the relay to orbital structures, L173, L258) · **G5** (contract L248, PARTIAL, as spine L87 and rows 28, 32 cite it: up to orbit; the onward link) · **G2** (contract L245, as spine L85 cites it: the site's air and sky, here its radio geometry) · **G7** (contract L250, through the amendment's whole-list profile rows 7, 45, 46, 52, 104, 106, 115). G4 enters only through `DR-147` item 2(a) (the early node). G1 deferred and unopened (`DR-8`).

## Questions researched

| # | Question (in my words) | From |
|--:|---|---|
| 101 | How is a remote relay or ground station at a cold, high, isolated site attended: a continuous watch, on call, interval upkeep, or run from elsewhere? | amendment row 227 (clause 1); spine row 18, RF-13, REQ-9, Q-6; amendment rows 52, 83, 136, Q-12 |
| 102 | Is such a station a sole node or one of several, and how does a network hand contact from node to node? | row 227 (clause 2); amendment rows 46, 52, 104; spine row 28; spec L258 (capability clause) |
| 103 | How does a remote station hand its traffic onward (its onward ground carrier)? | row 227 (clause 3); amendment rows 6, 46, 235; spine row 32 |
| 104 | Do a relay and an observatory on one site share instruments, interfere, or both, and how? | row 227 (clause 4); amendment rows 7, 45, 95, 106, 168(2), Q-11 |
| 105 | How does a station live beside instruments that need quiet (siting, scheduling, shielding, cable, zones)? | orchestrator note (brief §3); amendment rows 50, 79, 105, 106 |
| 106 | What does the real site's own geometry give a relay: the geostationary horizon, polar-orbit passes, line of sight from the dome, HF inside the polar cap? | entry 7 L47–58; `DR-147` L2102; spec L173 ("thin, stable atmosphere"); spine row 2 (one root with G2). *Shares ground with row 226 (another bundle): written here only as it bears on the relay.* |

## Search log

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| 1 | South Pole Station satellite communications TDRSS geostationary visibility hours per day | 101, 103, 106 | USAP pages; used (fetches 1, 2) | — |
| 2 | PLATO Dome A unattended observatory Iridium communications | 101, 103, 106 | papers on the real site's robotic observatory; used (fetches 8, 14) | — |
| 3 | remote unattended satellite ground station operations lights-out remote control staffing | 101 | NASA slide, ESA blog, SpaceOps 2025; used (fetches 29–31) | — |
| 4 | South Pole winter-over communications technician satellite ground station duties | 101 | job ads; one station news page used (fetch 4) | QUERY (returned job boards) |
| 5 | Black Island satellite earth station McMurdo microwave link unattended winter | 101, 103 | history page used (fetch 6) | — |
| 6 | "Dome A" Iridium data "traverse" raw data retrieved next season automated observatory winter | 101, 103 | project pages, AST3 paper; used (fetches 14, 15) | — |
| 7 | geostationary satellite visibility limit latitude 81 degrees elevation zero polar regions | 106 | used (fetches 49, 50) | — |
| 8 | Iridium constellation polar coverage overlap satellites visible at poles cross-link | 103, 106 | encyclopedia and vendor pages; not fetched (marketing-heavy); open thread | — |
| 9 | TrollSat Antarctica ground station polar orbiting satellites data forwarded how | 102, 103 | used (fetches 17, 19) | — |
| 10 | SvalSat Svalbard ground station fibre optic cable why built data downlink polar orbit every orbit | 102, 103 | used (fetches 21, 26); a government page refused (fetch 18) | — |
| 11 | "Black Island" earth station "remotely" winter maintenance traverses wind solar generator | 101 | near-duplicate of 5; nothing new on remote winter operation | SOURCES |
| 12 | South Pole Dark Sector Quiet Sector radio frequency interference restrictions transmitters | 104, 105 | used (fetches 32–34) | — |
| 13 | National Radio Quiet Zone coordination transmitters near radio telescope rules Green Bank zone | 105 | snippets only; superseded by 22's opened pages; not used | — |
| 14 | Dome A radio frequency interference quiet site low frequency radio astronomy Antarctica measurement | 104, 106 | no measurement at the real site; one inland survey paper surfaced (open thread) | SOURCES |
| 15 | south geomagnetic pole dipole position 2025 IGRF latitude longitude | 106 | used (fetch 48) | — |
| 16 | Dome Argus coordinates 80°22′S 77°21′E elevation 4093 m highest ice feature | 106 | coordinates; superseded by 17's opened paper | — |
| 17 | Dome A summit surface topography very flat elevation difference within kilometres DEM survey | 106 | used (fetch 22) | — |
| 18 | radio horizon formula 4.12 square root antenna height km 4/3 earth radius line of sight distance | 106 | used (fetch 51) | — |
| 19 | polar cap absorption HF radio blackout days duration geomagnetic latitude above 64 degrees solar proton event | 103, 106 | used (fetches 24, 25); no source for a latitude boundary | QUERY (the 64° part) |
| 20 | Deep Space Network three complexes 120 degrees apart continuous contact handover spacecraft as Earth rotates operators 24 hours | 101, 102 | used (fetch 27) | — |
| 21 | unattended microwave relay station remote mountain top periodic maintenance visits alarm telemetry history | 101, 103 | vendor pages only; one trade article refused (fetch 28) | SOURCES |
| 22 | Murchison Radio-astronomy Observatory radio quiet zone shielded building fibre data link no mobile phones station equipment | 105 | used (fetches 38–40) | — |
| 23 | Deep Space Network antennas used for radio astronomy time sharing spacecraft tracking same dish | 104 | used (fetch 42) | — |
| 24 | Goonhilly satellite earth station antenna converted radio astronomy deep space tracking former telecom dish | 104 | used (fetch 41) | — |
| 25 | Canberra Deep Space Communication Complex operates 24 hours a day 365 days shift operators staff | 101, 102 | used (fetches 43, 44) | — |
| 26 | satellite constellation streaks optical astronomy impact fraction of images twilight high latitude observatories study | 104 | snippets; one abstract fetched (45) did not confirm; UNVERIFIED | — |
| 27 | Starlink Antarctica South Pole station laser links polar satellites connectivity NSF 2024 | 103 | used (fetch 46); nothing for 2024 | QUERY (the 2024 part) |

**Pages fetched** (in order; CHANGES / ORNAMENT / NOT USED):

| # | URL | What it gave | Use |
|--:|---|---|---|
| 1 | https://usap.gov/technology/1982 | inclined-GEO windows (3.5–6 h each), Iridium fallback for small mail, larger queued; onward via distant teleports and private links; undated | CHANGES (F109, F110, F113) |
| 2 | https://usap.gov/technology/1971 | relay online 2–4 h a day, schedule not always predictable; high-rate for science files; undated | CHANGES (F109, F113) |
| 3 | https://antarcticsun.usap.gov/features/1741 | ENOTFOUND | NOT USED: TOOL |
| 4 | https://www.antarctica.gov.au/news/stations/casey/2024/23-august/ | two comms techs in winter also act as IT admins and comms operators (2024-08-23) | CHANGES (F130) |
| 5 | https://blogs.nasa.gov/Summer_on_the_Ice/ | 301 to a blog index; not followed | NOT USED: SOURCES |
| 6 | https://southpolestation.com/trivia/90s/blackisland.html | relay sited off-base because a mountain blocks the low view; microwave hop to base; "unmanned" yet much time spent there; bunks for eight; hybrid power | CHANGES (F103, F114) |
| 7 | https://future.usap.gov/ross-island-earth-station | ENOTFOUND | NOT USED: TOOL |
| 8 | https://www.astronomy.scar.org/publications/2008/plato-control-and-robotics/ | redundant supervisors, each with its own watchdog and Iridium modem; load shedding; designed to run up to a year (2008) | CHANGES (F111) |
| 9 | https://arxiv.org/abs/2010.04972 | the real site's sky quality (2020) | ORNAMENT (G2 root) |
| 10 | https://arxiv.org/pdf/2010.04972 | over size limit | NOT USED: TOOL (Documents wanted) |
| 11 | https://arxiv.org/pdf/1001.4941 | PDF unreadable to the tool | NOT USED: TOOL |
| 12 | https://meetings.copernicus.org/www.cosis.net/abstracts/EGU2008/12430/EGU2008-A-12430-1.pdf | PDF unreadable | NOT USED: TOOL |
| 13 | https://mcba1.phys.unsw.edu.au/~plato | 404 | NOT USED: SOURCES |
| 14 | https://newt.phys.unsw.edu.au/~mcba/plato.html | Iridium for monitoring and control, up to 20 MB/day, bulk by the next traverse; diesel and summer solar (c. 2009) | CHANGES (F110, F111) |
| 15 | https://arxiv.org/abs/2006.08128 | "the site is unattended in winter", so all operations automated (2020-06-15) | ORNAMENT (F112) |
| 16 | https://arxiv.org/abs/1001.4941 | robotic imaging "throughout the year whenever it is dark" (2010-01-27) | ORNAMENT (F112) |
| 17 | https://sorpolen2011.npolar.no/en/did-you-know/2011-11-08-satellite-data-are-downloaded-from-space-at-troll-station.html | pole-to-pole pairing, two downloads per orbit (URL date 2011-11-08) | CHANGES (F108) |
| 18 | https://www.regjeringen.no/en/documents/meld.-st.-32-2012-2013/id723686/?ch=8 | 403 | NOT USED: refused (Sites that refused) |
| 19 | https://en.wikipedia.org/wiki/Troll_Satellite_Station | controlled from a distant operations center; two C-band uplinks, ~45 Mbps onward; twice per orbit, up to 26 a day | CHANGES (F101, F108, F115) |
| 20 | https://spacenorway.no/what-we-do/operational-infrastructure/the-svalbard-fibre-optic-cable-connection/ | 301 to a homepage; not followed | NOT USED: SOURCES |
| 21 | https://en.wikipedia.org/wiki/Svalbard_Undersea_Cable_System | twin cables, the second a backup; replaced a 55 Mbit/s satellite link; cut January 2022 | CHANGES (F116) |
| 22 | https://www.cambridge.org/core/product/6186490C70136AC710650953D3D33336/core-reader | the real summit 80°22′01.6″S, 77°22′22.9″E, ~4,092.5 m; 2.7 m range over 60 km²; slope <0.08% (J. Glaciol. 53(180), 2007) | CHANGES (F107, F126) |
| 23 | https://www.swpc.noaa.gov/phenomena/solar-radiation-storm | 301 to the same page on a new host; followed at 25 | — |
| 24 | https://www.sws.bom.gov.au/HF_Systems/6/3 | PCA blacks out trans-polar HF; can last several days | CHANGES (F124) |
| 25 | https://www.spaceweather.gov/phenomena/solar-radiation-storm | protons enter near the poles; HF absorbed; hours to days | CHANGES (F124) |
| 26 | https://en.wikipedia.org/wiki/SvalSat | every polar orbiter seen on every revolution at ~78°N; ~40 staff plus a distant operations center; two redundant 10 Gbit/s fibres | CHANGES (F101, F108, F116) |
| 27 | https://www.nasa.gov/communicating-with-missions/dsn-complexes/ | complexes ~120° apart; antennas "remotely operated from a signal processing center at each complex"; data onward to the central lab (2020; updated 2023-09-29) | CHANGES (F101, F105) |
| 28 | https://urgentcomm.com/?p=3228 | 403 | NOT USED: refused |
| 29 | https://image.gsfc.nasa.gov/presentation/groundsys/tsld025.html | unattended passes; on-call staff paged on a hazard (undated slide) | CHANGES (F102) |
| 30 | https://publications.spaceops.org/2025/0407 | title and date only (2025-09-30): a lights-out ground segment | ORNAMENT (Documents wanted) |
| 31 | https://blogs.esa.int/rocketscience/2016/10/07/kitchen-pantry-operations-2/ | autonomous passes; on-call controller restores a lost pass after a timing slip (2016-10-07) | CHANGES (F102) |
| 32 | https://arxiv.org/abs/2207.13204 | remote sites protected by "restrictions on local emissions" (2022) | ORNAMENT (abstract only) |
| 33 | https://lweb.cfa.harvard.edu/~aas/SPUC/04/memo04.html | transmitters far from the instruments; scheduled and logged; each off half the time (2004) | CHANGES (F118, F119) |
| 34 | https://ar5iv.labs.arxiv.org/html/2207.13204 | uplinks 1,700 m from the instruments, aimed low, absorber barriers in the radomes; radio power cut when no outdoor work; 10 nW/m² threshold; constellation growth | CHANGES (F118, F119, F120) — *arXiv's own HTML rendering of 32, tried because the PDF was too large for the tool (a TOOL failure, not a refusal); recorded so the orchestrator can judge it* |
| 35 | https://archive.aps.org/4cs/2024/n03/3 | 404 | NOT USED: SOURCES |
| 36 | https://meetings-archive.aps.org/4cs/2022/f01/8/ | truncated abstract: RFI rising | ORNAMENT |
| 37 | https://indico.cmb-s4.org/event/3/contributions/51/attachments/130/258/RFI%20Update%20for%20Spring%202021%20Collaboration%20Meeting.pdf | PDF unreadable | NOT USED: TOOL |
| 38 | https://www.atnf.csiro.au/facilities/askap-radio-telescope/arqzwa/ | quiet-zone radii 70/150/260 km; applicants consult; proponent mitigates (2024-10-14) | CHANGES (F121) |
| 39 | https://en.wikipedia.org/wiki/Murchison_Radio-astronomy_Observatory | zone restrictions on all radio equipment incl. phones | CHANGES (F121) |
| 40 | https://www.curtin.edu.au/news/media-release/high-tech-partnership-paying-off/ | 100 Gb/s fibre ~1,000 km; "less radio frequency interference" at the quiet site (2016-03-16) | CHANGES (F122) |
| 41 | https://physicstoday.aip.org/news/old-satellite-dishes-become-new-telescopes | fibre retired telecom dishes; conversions to astronomy and joint tracking (2011-08-01) | CHANGES (F123) |
| 42 | https://www.cdscc.nasa.gov/Pages/trackingtoday.html | time set aside for calibration, maintenance, radio astronomy | CHANGES (F123) |
| 43 | https://www.csiro.au/en/about/facilities-collections/international-facilities/cdscc/about-cdscc | ~90 staff support 24-hour operation (updated 2025-07-24) | CHANGES (F104) |
| 44 | https://www.csiro.au/en/about/facilities-collections/spacecraft-tracking | "Follow the Sun": each complex runs the network in its own daylight (updated 2026-04-29) | CHANGES (F105) |
| 45 | https://arxiv.org/abs/2108.03999 | constellation counts above one site; no twilight split in the abstract (2021) | NOT USED (did not confirm F129) |
| 46 | https://techcrunch.com/2022/09/14/spacex-satellite-internet-starlink-comes-to-antarctica | laser links relay onward to a ground station elsewhere (2022-09-14) | CHANGES (F117) |
| 47 | https://www.satellitetoday.com/telecom/2003/03/01/living-in-extremes-remote-satellite-ground-stations/ | monitoring shows snow in an antenna frame; a heater setpoint needs a walk to the site; antennas pointed at the horizon; ~11.5 h/day (2003-03-01) | CHANGES (F103, F109) |
| 48 | https://www.ncei.noaa.gov/products/wandering-geomagnetic-poles | WMM2025 south geomagnetic pole 80.85°S, 107.24°E | CHANGES (F125) |
| 49 | https://lms-spt.e-technik.uni-erlangen.de/demos/satellite-communications/geo-elevation-visibility-demo | GEO elevation 0° at ~±81.3° | CHANGES (F106) |
| 50 | https://www.planetary.org/space-images/coverage-of-a-geostationary | 81° limit; ~75° practical (file date 2013-03-07) | CHANGES (F106) |
| 51 | https://glossary.atis.org/glossary/radio-horizon-range-rhr/ | R = 2.23(√ht + √hr) nmi, heights in m, 4/3 Earth | CHANGES (F127) |

## Findings

*Real-world places are written as real-world facts only, marked (real-world). Robots, not humans, live in Kunlun; every staffing figure below is a real human crew and is a form, never a size (amendment row 220).*

| # | Q | Finding | Source(s) | Standing | Bears on | C/O |
|--:|---|---|---|---|---|---|
| F101 | 101 | **A polar ground station can be run from far away.** One Antarctic ground station (real-world: Troll) is controlled from an operations center on another continent; a deep-space network's antennas are "remotely operated from a signal processing center at each complex". | fetch 19; fetch 27 (2020, upd. 2023-09-29) | VERIFIED | row 227: ADDS a form beside the four it names (operated from elsewhere); spine row 18 NARROWS | CHANGES |
| F102 | 101 | **Lights-out with a human on call.** Passes run with no one present; on a hazard the system pages on-call staff; in one case an unattended pass failed on a five-minute timing slip at a partner station, and the on-call controller restored it from a workstation ten minutes away. | fetch 29 (undated); fetch 31 (2016-10-07) | VERIFIED | row 227 "on call": gives it content (automation + alert + a hand nearby); amendment row 52 SUPPORTS | CHANGES |
| F103 | 101 | **Unattended does not mean untended.** Monitoring at a polar station caught snow packed in an antenna frame by a change in motor current, but a heater setpoint could be changed only by walking to the site, "not fun in the middle of winter"; an off-base relay described as unmanned still drew long working stays and had bunks for eight. | fetch 47 (2003-03-01); fetch 6 | VERIFIED | row 227 "interval upkeep": the interval form still sends someone outdoors; amendment rows 69, 80, 81 ADD (the tending trip crosses the cold) | CHANGES |
| F104 | 101 | **A continuous staffed watch exists:** a deep-space complex has ~90 staff supporting 24-hour operation. | fetch 43 (upd. 2025-07-24) | ONE SOURCE | row 227 "continuous attention": real form; scale is human (row 220) | CHANGES |
| F105 | 102 | **Follow the sun:** teams at three complexes ~120° apart each run the whole network during their own daylight, rotating shifts, so contact is continuous without each node holding a night watch. | fetch 44 (upd. 2026-04-29); spacing at fetch 27 | ONE SOURCE (the practice) | row 227 "handover"; amendment row 136's condition SHARPENS: the handover that spares the night is a handover across longitudes; spine RF-13 | CHANGES |
| F106 | 106 | **The geostationary horizon:** a geostationary satellite sits at 0° elevation at ~81.3° latitude; ~75° is the practical communications limit. | fetch 49; fetch 50 (c. 2013) | VERIFIED | entry 7 L56–57's candidate: NARROWS it to marginal; spec L173 bears | CHANGES |
| F107 | 106 | **The real site's position:** summit 80°22′01.6″S, 77°22′22.9″E, ~4,092.5 m. *By hand:* for a geostationary satellite on the site's meridian, cos 80.37° = 0.1673, minus 6,378/42,164 = 0.1513, gives 0.0160; ÷ sin 80.37° (0.9859) = 0.0162; elevation ≈ **0.9°** at best, lower off the meridian. | fetch 22 (J. Glaciol., 2007); hand calc on F106's geometry | ONE SOURCE + hand calc | entry 7 L56–57 NARROWS: a geostationary link from the dome grazes the horizon; spine row 2 (thin, stable air) cannot lift it | CHANGES |
| F108 | 106 | **Polar passes:** a station at ~78° latitude sees every polar-orbiting satellite above 500 km on every revolution; two such stations near opposite poles download twice per orbit (up to 26 a day). | fetch 26; fetch 19; fetch 17 (2011) | VERIFIED | `DR-147` item 2(a) "positioning for radio": a real, sourced basis (contact on every pass); *at the real site itself, an inference from latitude, unverified* | CHANGES |
| F109 | 101, 106 | **Contact by windows:** at the real-world South Pole station only inclined geosynchronous satellites rise, ~3.5 to 6 hours a day each; the main relay is online 2–4 hours a day on a schedule not always predictable; windows start ~4 minutes earlier each day; antennas are pointed at the horizon. | fetch 1; fetch 2; fetch 47 | VERIFIED | row 227 "interval upkeep": the interval is set by orbits, not by the keepers; spine row 10 ADDS a third clock | CHANGES |
| F110 | 103 | **Two carriers, thin and thick:** a thin always-available link carries control and small traffic (small mail any time; Iridium for monitoring and control), while bulk waits for a high-rate window or travels physically (the next traverse). | fetch 1; fetch 14 | VERIFIED as fact (two places); one root for convergence (see Divergences) | amendment row 6 ADDS (the record goes out by two roads); row 46 ADDS | CHANGES |
| F111 | 101, 103 | **The real site's own link** (site infrastructure only): two redundant supervisor computers, each with its own watchdog and Iridium modem, up to 20 MB of data a day; load shedding of heat and power; designed to run up to a year. | fetch 8 (2008); fetch 14 (c. 2009) | ONE SOURCE (one project) | row 227: redundancy by duplicating the whole link, not by a second node | CHANGES |
| F112 | 101 | Instruments at the real site run robotically through the dark, unattended in winter. | fetch 15 (2020); fetch 16 (2010) | VERIFIED | none for Kunlun: *the real station's staffing is never a cause (`DR-19`, `DR-24`)*; shows only that the link environment carries unattended work | ORNAMENT |
| F113 | 103 | **Onward by satellite hop:** traffic goes up to a satellite, down at teleports on other continents, then by dedicated private links to one operations office that routes it on. | fetch 1; fetch 2 | ONE SOURCE (one publisher) | row 46 ADDS a carrier form | CHANGES |
| F114 | 103, 105 | **A relay sited for the view, with a short ground hop:** the earth station (real-world: Black Island) sits ~18–20 miles from its base because a mountain blocks the low view from the base; a microwave link carries the traffic home. | fetch 6 | ONE SOURCE | row 227: relay and city can be separate sites joined by a hop; amendment row 95 bears | CHANGES |
| F115 | 103 | **Onward by geostationary uplink:** a polar ground station at lower latitude forwards by two C-band uplinks (~45 Mbps) to other continents. | fetch 19 | ONE SOURCE | row 46; *at the dome this route grazes the horizon (F107): a divergence* | CHANGES |
| F116 | 103 | **Onward by redundant fibre:** twin subsea cables, the second used only if the first fails, replaced a 55 Mbit/s satellite link to a polar ground station; the system was cut in January 2022. | fetch 21; fetch 26 | ONE SOURCE (one publisher) | row 46; spine row 30 (one line) ADDS: a single line can be doubled | CHANGES |
| F117 | 103 | **Onward through orbit:** a low-orbit constellation relays a signal satellite to satellite by laser to a ground station elsewhere. | fetch 46 (2022-09-14) | ONE SOURCE | row 46: an onward carrier that keeps no ground line at all | CHANGES |
| F118 | 104, 105 | **Transmitters stand back from instruments:** satellite uplinks sit 1,700 m from the protected sector, aim low at horizon satellites, and are fenced by microwave-absorber barriers inside their radomes; a users' committee asked that transmitters stand "as far as possible" from it. | fetch 34; fetch 33 (2004) | VERIFIED | row 227 "interfere": real coexistence is by distance, direction and shielding; amendment rows 45, 168(2) NARROW from conflict to managed | CHANGES |
| F119 | 105 | **Quiet kept by schedule and power:** recommended that transmissions be scheduled and logged, each transmitter off at least half the time, in a public log (2004, recommendation; current status not found); a site radio's power is cut when no outdoor work is under way and its antenna turned away. | fetch 33; fetch 34 | ONE SOURCE each | amendment row 50 ADDS (quiet as a kept discipline in radio too); Phase 7 | CHANGES |
| F120 | 105 | One protected sector's limit: 10 nW/m² across 2–15 GHz, from all sources. | fetch 34 | ONE SOURCE | — (Kunlun needs no number) | ORNAMENT |
| F121 | 105 | **Quiet kept by a zone:** a radio quiet zone with a 70 km inner zone, 150 km enhanced zone and coordination to 260 km; new transmitters consult the observatory; the proponent pays for mitigation; restrictions reach phones. | fetch 38 (2024-10-14); fetch 39 | VERIFIED | amendment rows 50, 106; Phase 7 (law waits for the DCI) | CHANGES |
| F122 | 103, 105 | **Data off a quiet site by fibre,** which also means "less radio frequency interference" at the site. | fetch 40 (2016-03-16) | ONE SOURCE | row 227: the onward carrier and the quiet are one choice | CHANGES |
| F123 | 104 | **Shared dishes:** a deep-space complex sets antenna time aside for calibration, maintenance and radio astronomy between tracks; retired telecom dishes have been converted into telescopes, and one site planned a dish for both tracking and astronomy. | fetch 42; fetch 41 (2011-08-01) | VERIFIED | row 227 "share instruments": real; the real priority runs tracking first, astronomy in the gaps | CHANGES |
| F124 | 103, 106 | **HF across the pole fails in proton events:** high-energy protons ionize the lower polar ionosphere and black out trans-polar HF for hours to several days. | fetch 24; fetch 25 | VERIFIED | entry 7 L47–53 SUPPORTS: HF is a poor onward carrier from inside the cap | CHANGES |
| F125 | 106 | **The site's geomagnetic position:** WMM2025 places the south geomagnetic pole at 80.85°S, 107.24°E. *By hand,* spherical law of cosines with the summit of F107: cos d = 0.98727 × 0.98591 + 0.15902 × 0.16729 × cos 29.89° = 0.99643, d ≈ **4.8°**; dipole geomagnetic latitude ≈ −85°. | fetch 48; hand calc | ONE SOURCE + hand calc | entry 7 L49–51: its "about 5°", from a recalled pole, now stands on a sourced pole; RF-101 | CHANGES |
| F126 | 106 | **The dome gives no height:** 2.7 m of relief over 60 km², slope under 0.08% (a larger-area "<15 m over 400 km²" appeared in a search result only: UNVERIFIED). | fetch 22 | ONE SOURCE | entry 7 L53–54's first candidate (line-of-sight from the summit) NARROWS to mast height alone | CHANGES |
| F127 | 106 | **Radio horizon:** R = 2.23(√ht + √hr) nautical miles, heights in meters, on a 4/3 Earth. *By hand:* mast to mast at 30 m each, 2.23 × 10.95 = 24.4 nmi ≈ 45 km. The three nearest posts (entry 7 L42–44) lie 445–556 km away. | fetch 51; hand calc | ONE SOURCE + hand calc | entry 7 L57–58 ("a chain toward the dome"): no direct sight; a ground chain needs many hops | CHANGES |
| F128 | 101 | The real site's unattended observatory ran on diesel engines one at a time with summer solar. | fetch 14 | ONE SOURCE | row 228 (another bundle: supply) | ORNAMENT |
| F129 | 104 | Satellite streaks in optical images cluster in twilight and grow with constellations. | search 26 snippets only | UNVERIFIED | amendment row 45; row 226 (another bundle) | ORNAMENT |
| F130 | 101 | **A small trade wearing several hats:** two winter comms technicians at a coastal station (real-world) also act as IT administrators and comms operators and keep field radio links. | fetch 4 (2024-08-23) | ONE SOURCE | amendment row 49 SUPPORTS (a named trade of few hands); row 227's attended form at its smallest | CHANGES |

**Tally:** 30 findings: VERIFIED 12 (F101, 102, 103, 106, 108, 109, 110, 112, 118, 121, 123, 124) · ONE SOURCE 17 · UNVERIFIED 1 (F129). CHANGES 26 · ORNAMENT 4 (F112, F120, F128, F129).

**The relay's real forms, side by side** (the orchestrator's note; nothing here chooses Kunlun's):

| Form | Watch | Interval set by | Onward carrier | Sources |
|---|---|---|---|---|
| Staffed, continuous | rotating shifts on site | none | ground network to a center | F104 |
| Follow the sun | each node works its own day | the Earth's turn | ground network | F105 |
| Operated from elsewhere | none on site; tending visits | the control center | its own uplink or fibre | F101, F103, F116 |
| Lights-out, on call | none; a human paged | alarms | — | F102 |
| Windows | a small trade, the link up a few hours a day | orbits (F109) | satellite hop to teleports | F109, F113 |
| Thin plus thick | automation | the thin link always; bulk at a window or by carriage | low-orbit constellation; physical carriage | F110, F111, F117 |
| Off-site relay | tending visits | — | short line-of-sight hop home | F114 |

## What it causes

- **C-101 (F106, F107, F108, F109).** (1) From the dome a geostationary link grazes the horizon (~0.9° at best), while craft in polar or steeply inclined orbits pass overhead on every revolution. (2) So a relay here is a pass-by-pass contact, not a steady line, unless the orbital structures sit in high orbits whose geometry is unwritten (REQ-101). (3) So the relay keeps a third clock beside the made night and the observing night: one set by orbits, shifting each day, which no keeper chooses (spine row 10; amendment row 51). *For Step 3B and Phases 2 and 4.*
- **C-102 (F110, F111).** (1) Where the always-on link is thin, traffic sorts itself into small-and-urgent and bulk-and-waiting. (2) Someone sorts, queues and watches the backlog between windows. (3) A missed window is a delay, not a loss, unlike a missed night of observing; spine row 17's "a lapsed relay is noticed at its far end at once" NARROWS to "at the next expected window". *For Step 3B and Phase 4.*
- **C-103 (F101, F102, F103).** (1) The attended form need not be a night shift: control can sit elsewhere and an alarm can call a hand. (2) But a fault the controls cannot reach still needs someone to walk out in the cold, so the relay's cost falls on the outdoor tending trip (amendment rows 69, 81). (3) Spine row 18's "the relay may break the shared night" NARROWS: it breaks the night only where a fault needs hands before morning; the condition stays (Q-12's recommendation stands). *For Step 3B and Phase 4.*
- **C-104 (F105, with spec L258).** (1) A network of nodes at different longitudes can hold contact with each node working only its own day. (2) Spec L258 makes Kunlun the only city with contact to orbital structures, so on the orbital side no city node can take its night (RF-103). (3) So if contact must be continuous, RF-13's tension stands for the orbit side, and a handover is open only for the onward ground link. *For Step 3B and Phase 5.*
- **C-105 (F118, F119, F121, F122, F126).** (1) Real relays and instruments coexist by distance, direction, shielding, schedules, reduced power, cable instead of radio, and zones. (2) Each is a rule someone keeps: the dark-and-quiet discipline of amendment row 50, now in radio. (3) The dome offers no terrain to hide one from the other (2.7 m of relief), so separation here is by distance and schedule alone, and it lands on the layout (spine REQ-11) and on Phase 7. *For Step 3B, Phases 3 and 7.*
- **C-106 (F124, F125, F127).** (1) The site lies ~4.8° from the geomagnetic dipole pole, deep in the cap, and HF across it fails for hours to days in proton events. (2) Line of sight from a mast on the flat dome reaches tens of kilometers, not the nearest posts. (3) So the "positioning for radio" of `DR-147` item 2(a) most likely rests on the upward view (F108), not on HF or ground reach, which supports entry 7's suspicion. *For Step 3B; shared with row 226.*
- **C-107 (F123, with spine row 13).** (1) One dish can serve contact and astronomy, astronomy taking the gaps. (2) Who gets the dish becomes a standing allocation (amendment row 85). (3) In Kunlun astronomy ranks first while the relay carries the unbooked national need (amendment row 132), so shared instruments would either invert the real priority or contest it every day. Kunlun need not share (Divergences). *For Step 3B and Phase 3.*

## Divergences, cautions and convergence

- **Kunlun need not follow:** the human crews (F104, F130) answer human bodies and a human workday; robots stop for overnight recharging (spine L108–109), so "follow the sun" is a form, not a model. Low-elevation geostationary links that work at lower latitudes (F115) do not carry to the dome (F107). A legal quiet zone (F121) is a Phase 7 form; law waits for the DCI. Shared dishes (F123) are not required: Kunlun may keep relay and observatory apart.
- **Vivid details cut:** pay in coffee (fetch 4); polar bears at another earth station and a launch ship's "donor rocket" (fetch 47); laundry trips by helicopter (fetch 6). The snow-in-the-frame detection (F103) is kept only for its mechanism (monitoring sees symptoms; hands fix causes).
- **Independent convergence, connection checked:** (a) **transmitters kept off instruments** (F118 at one polar site; F121 and F122 at a desert site): same reason (protecting radio-sensitive instruments); a shared root in the radio-astronomy profession's coordination practice is possible and unchecked, so **counted once** until Step 3B checks it. (b) **thin link plus thick carrier** (F110): the polar station's fallback and the real site's control link both use Iridium, and a search result (not opened) says the real site's Iridium service came through the same national program that runs the polar station: **a shared root, counted once.** (c) **remote control from elsewhere** (F101, F102): ground-station automation is one profession's practice; **counted once.** (d) **polar passes** (F108): one physical cause (orbital geometry), not a practice; grounds physics, not a count.
- **Not used (the real station's operator, program, staffing or history):** the real site's winter staffing and its traverse program (fetches 14–16, used for link physics only); who funds the real site's Iridium service (search 6 snippet); the operators and national programs named on fetches 1, 2, 4, 19, 26 and 43, used only as forms at other real stations; the history of the real-site survey (fetch 22, used for coordinates and relief only). `DR-19`, `DR-24`.
- **Scale:** every figure above is a station's or a complex's; none sizes a city of 148,497 (amendment row 220).

## Dead ends

| # | Where | Died at |
|--:|---|---|
| 1 | fetches 3, 7 (two pages of one program's sites: ENOTFOUND) | TOOL |
| 2 | fetches 10, 11, 12, 37 (PDFs too large or unreadable to the tool) | TOOL |
| 3 | fetch 5 (blog moved to an index); fetch 20 (redirect to a homepage) | SOURCES |
| 4 | fetches 13, 35 (404) | SOURCES |
| 5 | search 4 (job boards, no duties) | QUERY |
| 6 | search 11 (near-duplicate of 5; nothing on remote winter operation) | SOURCES |
| 7 | search 14 (no RFI measurement at the real site) | SOURCES |
| 8 | search 19, the "64°" boundary | QUERY |
| 9 | search 21 (vendor pages only on relay visit frequency) | SOURCES |
| 10 | search 27, the 2024 part | QUERY |
| 11 | fetch 45 (did not confirm the twilight claim) | SOURCES |

## Open threads

| # | Thread | Might yield |
|--:|---|---|
| 101 | arXiv 2510.07198 (an inland Antarctic 21 cm instrument with an RFI and radar survey) | a measured radio environment on the plateau (row 226, Q104) |
| 102 | Refraction in very cold, dry air against the 4/3-Earth rule (a search result says the rule assumes a sea-level standard atmosphere) | whether F127's horizon holds at the dome |
| 103 | A primary source on Iridium's polar coverage and its cross-plane seam | how continuous the thin link is at the dome |
| 104 | Cold limits of low-orbit broadband terminals (a search result gave −30 °C, UNVERIFIED) | whether F117's carrier works at monthly means to −64.2 °C (spine §1.1) |
| 105 | The real-world South Pole station's 2003 EMI report (search 14) | station equipment and vehicles as interference sources (amendment row 79) |
| 106 | One deep-space complex's out-of-hours single controller and "about 18 shift teams" (search 25, not opened) | the smallest continuous-watch form |
| 107 | A 1988 report: up to 3% of network time for radio astronomy (search 23, not opened) | the share real dish-sharing gives the guest use |
| 108 | Satellite streak fraction at high latitudes in polar night (F129) | the relay's orbital population against observing by light (row 226) |
| 109 | The real site's later instruments' links (beyond 2010) | whether the real site's thin-link form changed |

## Documents wanted

| URL | Would answer |
|---|---|
| https://arxiv.org/pdf/2010.04972 | the real site's communications constraints (Iridium allowance; data carried physically) |
| https://arxiv.org/pdf/1001.4941 | how data left the real site and the winter operation |
| https://publications.spaceops.org/2025/0407 (paper PDF) | a lights-out ground segment's staffing and alarm design |
| https://indico.cmb-s4.org/event/3/contributions/51/attachments/130/258/RFI%20Update%20for%20Spring%202021%20Collaboration%20Meeting.pdf | current transmitter control at a polar instrument site |
| https://antarcticsun.usap.gov/features/1741 | a polar relay ground station's coverage and tending (2009) |
| https://future.usap.gov/ross-island-earth-station | why an earth station moved closer to its base (tending access) |
| https://www.regjeringen.no/en/documents/meld.-st.-32-2012-2013/id723686/?ch=8 | why polar ground stations sit where they do; onward links (refused) |
| https://urgentcomm.com/?p=3228 | servicing of unattended microwave relay links (refused) |

## Sites that refused

- **regjeringen.no** (HTTP 403, fetch 18). **urgentcomm.com** (HTTP 403, fetch 28). Facts sourced only there stay UNVERIFIED. *Carried from the log (entry 7 L593): two other sites, not tried here.*

## HANDED FORWARD

| # | Target | Row handed forward | Findings |
|--:|---|---|---|
| 101 | **Step 3B** | The relay's forms side by side (the table above), for the amendment piece to read against row 227 and spine row 18; none chosen | F101–F105, F109–F111, F113–F117 |
| 102 | **Step 3B** | The dome's radio geometry: geostationary at ~0.9° at best; polar passes every revolution; no terrain height; deep in the polar cap. Shared with row 226's bundle | F106–F108, F124–F127; C-101, C-106 |
| 103 | **Step 3B** | Relay and observatory: coexistence forms (distance, direction, shielding, schedule, power, cable, zone) and dish sharing; the conflict candidate of amendment row 168(2) narrowed to "managed, at a standing cost" | F118, F119, F121–F123; C-105, C-107 |
| 104 | **Phase 2** | The orbital clock: contact windows shift each day, set by orbits, beside the made night and the observing night | F109; C-101 |
| 105 | **Phase 3** | Layout and built form: the relay's distance from the instruments; whether relay and city share a site; the two carriers | F114, F118, F110; C-105 |
| 106 | **Phase 4** | Daily life: the tending trip out to the antennas; the backlog between windows; the small trade wearing several hats | F103, F110, F130; C-102, C-103 |
| 107 | **Phase 5** | The onward link: its carrier (satellite hop, ground hop, cable, constellation, carriage) and whether partner nodes sit at other longitudes | F105, F113–F117; C-104 |
| 108 | **Phase 7** | Rules for quiet: transmission schedules and logs, zones, who keeps them; law waits for the DCI | F119, F121; C-105 |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

*Every recommended answer is PROVISIONAL.*

- **Q-101 — In what orbits do the orbital structures sit (geostationary, inclined, polar, or several)?** Recommended (PROVISIONAL): unwritten; until written, describe the relay as contact in passes, since a geostationary link from the dome grazes the horizon (F107).
- **Q-102 — Spec L258 makes Kunlun the only city that reaches orbital structures. Does that rule out a handover of the orbital watch to another node?** Recommended (PROVISIONAL): yes for city nodes; a handover stays open for the onward ground link only, so spine RF-13 stands on the orbit side if contact must be continuous (C-104).
- **Q-103 — Does the relay transmit upward, or only receive?** Recommended (PROVISIONAL): hold; the interference half of row 227 turns on it (F118–F119).
- **Q-104 — May a practice of scheduled, logged transmissions near the instruments be written before the DCI?** Recommended (PROVISIONAL): as a Phase 7 candidate practice only, never as law.
- **RF-101 — The dipole-pole distance, ~4.8° (F125),** confirms entry 7's recalled "about 5°" on a sourced pole. Reserved for row 226's bundle. *Would decide:* the "positioning for radio" reading (C-106).
- **RF-102 — The dome's relief is nil (F126),** so entry 7's first candidate (line of sight from the summit) gains nothing from the summit. Not adopted.
- **RF-103 — L258's "only city" against amendment row 52's handover form.** Found, not adopted (Q-102).
- **RF-104 — The thin-link convergence shares a root (Divergences (b)).** Counted once; the connection rests on a search result not opened.
- **REQ-101 — The orbital structures' orbits and the relay's bands** (carries amendment REQ-4). *Holds back:* C-101, C-105. Sensitivity: high.
- **REQ-102 — The Documents wanted, through the developer** (carries amendment REQ-8). Sensitivity: moderate.
- **REQ-103 — To the orchestrator:** fetch 34 used arXiv's own HTML rendering after the PDF failed on size (a TOOL failure, not a refusal); please confirm it is admissible.
- **REQ-104 — To the orchestrator, procedural:** the graph hook fired on every Read; disregarded under `DR-145` item 2, with `DR-6`.

## PROOF

*Note: the blocks for entries 7 and 8 come first because each is followed by an EXEMPT line (standing line 5); entries 1 to 6 follow, so that nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Research_Log.md
LRANGE: 27-64,591-593
LINES: 41
L1: ## Entry 2 · 2026-11-29 · Background to `DR-147` item 2 (the early communications node), for Step 3 and the Step 2 amendment
LMID: **A physics point for Step 3, raised here so it is checked rather than assumed (LAW 0-R):** the research's HF results put the
LLAST: *(Carried from the measured Casey research, handoff §2.3: CBC, all pages; gov.nu.ca. Facts sourced only there stay UNVERIFIED.)*
QUOTE: **Candidates to research, not to assert:** line-of-sight reach from
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: 173,258
LINES: 2
L1: **Re-resolved 2026-07-06:** following the project's broader move away from national-identity-as-decoration (see `feedback_no_national_stereotypes`), there was no real reason for Kunlun to be artificially collapsed into one nationality. Kunlun's population (now 148,497 robots, 0 humans after the 2026-10-28 census update; the 2026-07-06 composition re-resolution itself left the total unchanged) has been rebuilt around its **actual specialist function**: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures. Its population is now drawn specifically from the 19 Tepenian nations with genuine real-world space, astronomy, or communications heritage, tiered by the depth of that heritage (see Population & Composition, above, for the full breakdown and rationale) — a specialist, self-selected population rather than a demographic accident.
LMID: **Re-resolved 2026-07-06:** following the project's broader move away from national-identity-as-decoration (see `feedback_no_national_stereotypes`), there was no real reason for Kunlun to be artificially collapsed into one nationality. Kunlun's population (now 148,497 robots, 0 humans after the 2026-10-28 census update; the 2026-07-06 composition re-resolution itself left the total unchanged) has been rebuilt around its **actual specialist function**: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures. Its population is now drawn specifically from the 19 Tepenian nations with genuine real-world space, astronomy, or communications heritage, tiered by the depth of that heritage (see Population & Composition, above, for the full breakdown and rationale) — a specialist, self-selected population rather than a demographic accident.
LLAST: - **Reachability — resolved 2026-07-06:** yes, reserved for the **Mirny DLC (DLC 7)**. The route in is via Ariun Nuur (Hwy 37 makes this the natural approach). **Primary hook:** Ariun Nuur's geneticist character (Charlene) discovers something in Lake Vostok's ancient, 15–25-million-year-isolated ecosystem significant enough that it needs to be transmitted somewhere Kunlun's comms infrastructure can reach (orbital structures) — Kunlun is the *only* Tepenian city with that capability, making the Ariun Nuur→Kunlun leg a mandatory, plot-critical journey rather than optional exploration. **Secondary, optional threads the player can pursue alongside the main hook:** (a) the "two loneliest outposts" relationship — Ariun Nuur and Kunlun are each other's only realistic neighbor on Hwy 37, and may have an established informal bond (courier, supply tradition, or a specific relationship between named people at each site) worth developing as ambient world-texture; (b) a possible scientific echo between Lake Vostok's ancient ecosystem and Kunlun's centuries of undisturbed astronomical data — two different "preserved by isolation" mysteries that may intersect; (c) Vosora Lashár Tanslock's still-undetermined connection to Kunlun (see below) may turn out to route through Ariun Nuur specifically. All three secondary threads are optional content, not required to complete the main hook.
QUOTE: Kunlun is, first and foremost, an astronomy site, and secondarily a communications relay taking advantage of the plateau's exceptionally thin, stable atmosphere to stay in contact with orbital structures.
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
QUOTE: Connection must be checked, not assumed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **the relay is the one function written for the city that may break its shared night** (RF-13)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: The relay's form: continuous attention, on call, interval upkeep or a handover; sole node or one of several; its onward ground carrier; whether relay and observatory share instruments or interfere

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
QUOTE: Summarized, with a physics point for Step 3 to check (the site's geomagnetic position and what "positioning for radio" rested on), in `Cities/Research_Logs/Kunlun_Research_Log.md` Entry 2.
