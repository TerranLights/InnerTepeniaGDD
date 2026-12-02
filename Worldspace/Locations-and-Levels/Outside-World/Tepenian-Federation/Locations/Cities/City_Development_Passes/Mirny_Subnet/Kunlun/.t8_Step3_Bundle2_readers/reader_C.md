# Kunlun ULM Step 3, Stage 3A, bundle 2 (the relay's form) — T8 Round 1, reader C

*No STOP note: WebSearch never refused. 27 searches, 41 fetch attempts. Nothing in this file is declared complete.*

## 0 · Reading log
- Brief read in full (168 lines). List file read: 8 entries, agrees with brief §0 item 3 (no disagreement to report).
- Entry 1 done: Datasheets/Step_3.md, FULL, 13 lines (wc -l). First "# Kunlun — Datasheet · Step 3"; middle (7) "|---|---|---|"; last (13) "names a real deficit to aim at". Differs from live: says the research log "does not exist yet"; entry 7 is that log, live (live governs).
- Entry 2 done: 00_RUNBOOK.md 2569-2661, 93 lines. First "# Step 3 — Research, aimed"; middle (47th = L2615) "the one least like the others." (corrected after the sed check: L2614 is the 3.3 line, L2615 its continuation); last (L2661) blank, confirmed by sed.
- Entry 3 done: 02_Spine.md FULL, 762 lines. First "# Kunlun — ULM Step 2: the spine"; middle (L381) "conditions their work needs.** On the cost-dominant" (corrected after the sed check; the line opens with five spaces); last (L762) "| SP-24 | **The EXEMPT mark". Bundle-relevant: rows 14, 17, 18, 28, 32, 65-68; RF-13; REQ-9; Q-6; CF-2; L173, L258.
- Entry 4 done: 02.2_Step2_Amendment.md FULL, 641 lines. First "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle (L321) "| 166 | **Row 55's third term**"; last (L641) "| *Slips corrected* |". My bundle: row 227 (L463). Rows bearing: 5, 7, 45, 46, 52, 104, 115, 136, 168(2); Q-11, Q-12; RF-6, RF-7; REQ-4; convergence root (b).
- Entry 5 done: Research_Logs/README.md FULL, 135 lines. First "# Research Logs — one per location"; middle (L68) blank, confirmed by sed; last (L135) "> prevent.*". Complete-log checklist L42-50; site-not-operator rule L117-120.
- Entry 6 done: DEVELOPER_RULINGS_LOG.md 2095-2121, 27 lines. First (L2095) "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (14th = L2108) "| | |"; last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS". Bearing: DR-147 item 2(a), the node used "for its extreme altitude and its position for radio"; L2102 physics point for Step 3.
- Entry 7 done: Kunlun_Research_Log.md 27-64 + 591-593, 41 lines. First (L27) "## Entry 2 · 2026-11-29 · Background"; middle (21st = L47) "**A physics point for Step 3, raised here"; last (L593) "*(Carried from the measured" (carries another location's name: EXEMPT). Bearing: L47-58 candidates (line-of-sight, upward links, radio-quiet site, the geostationary horizon near 80°S, polar-orbit satellites, polar-cap HF absorption).
- Entry 8 done: Kunlun.md 173 and 258, 2 lines. First = middle ((2+1)//2 = 1) = L173 "**Re-resolved 2026-07-06:**"; last L258 "- **Reachability — resolved 2026-07-06:**" (carries other locations' names: EXEMPT). Admitted clauses: L173 the relay clause; L258 the capability clause and the route clause only. Other clauses not used.
- Graph hook fired on every Read; disregarded under `DR-145` item 2, with `DR-6`.
- All 8 of 8 entries read. Research run after the reading; every PROOF field compared read-only against the source before hand-back (sed on positional lines inside admitted ranges only).

## Canon opened

| Entry | File | Span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED first (DRAFT; its L8 says the research log does not exist; entry 7 shows it does: live governs) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 (93) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 5 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27) | ✅ OPENED |
| 7 | `Cities/Research_Logs/Kunlun_Research_Log.md` | 27–64, 591–593 (41) | ✅ OPENED |
| 8 | `Cities/Specs/Mirny subnet/Kunlun.md` | 173, 258 (2) | ✅ OPENED (admitted clauses only) |

Nothing else was opened. Three WebFetch calls returned a PDF the tool saved locally; those saved files were **not opened** (no reading outside the list); each is on the Documents wanted list.

**Generators used:** **G3** (contract L246, as spine L85 cites it: the relay as the city's second purpose, spec L173, L258) · **G5** (contract L248, PARTIAL, as spine L87 cites it: reach up to orbit and along Hwy 37, spine rows 28, 32) · **G2** (contract L245, as spine L85 cites it: still, dry, thin air and the site's physics, read only as physics of the real site) · **G7** (contract L250, as spine L88–90 cites it; here only the amendment's root (b) and rows 7, 45, 46, 52, 104, 115, as the amendment gives them). G1 not opened (`DR-8`); G4 untouched except `DR-147` item 2(a)'s node, read as canon.

## Questions researched

| # | Question (own words) | From |
|--:|---|---|
| 201 | How is a remote relay or ground station attended: a continuous watch, someone on call, upkeep at intervals, remote control from elsewhere, or a handover? | amendment row 227 (first clause); rows 52, 136; Q-12; spine row 18, RF-13, REQ-9, Q-6 |
| 202 | Is such a station a sole node or one of several, and how do several nodes share the watch? | row 227 (second clause); rows 46, 52, 104; spine row 18 |
| 203 | How does a station hand its traffic onward (its onward ground carrier, or none)? | row 227 (third clause); row 46; spine rows 28, 32; REQ-4 |
| 204 | Do a relay and an observatory on one site share instruments, interfere, and how do they live side by side? | row 227 (fourth clause); rows 7, 45, 94, 95, 168 (2); RF-6; Q-11; orchestrator note |
| 205 | What link physics does a relay's form rest on at a cold, high, isolated site near 80°S (the geostationary horizon, polar orbits, HF across the polar cap, line of sight from a dome)? | row 227 with the orchestrator note; spec L173 (thin, stable air); research log L47–58; `DR-147` item 2(a) |
| 206 | How is a remote relay kept running in cold and isolation (power, fuel, servicing season, technicians)? | orchestrator note; rows 9, 49, 55, 57, 66 as they bear on the relay |

## Search log

| # | Search string (verbatim) | Q | What came back | Dead end |
|--:|---|---|---|---|
| 1 | South Pole station satellite communications windows TDRS Skynet GOES Iridium hours per day | 201, 203, 205 | USAP technology pages; used (fetches 1, 2) | — |
| 2 | TrollSat ground station Antarctica remotely operated from Tromsø data relay to Europe | 201, 202, 203 | encyclopedia and company pages; used (fetches 14, 15) | — |
| 3 | South Pole Dark Sector radio quiet sector satellite communications building separation interference policy | 204 | user-committee PDFs, an arXiv review; used (fetch 6); the committee PDF unreadable | partial: TOOL |
| 4 | PLATO Dome A robotic observatory Iridium satellite modem data transfer unattended winter | 201, 206 | university and conference papers; PDFs unreadable | partial: TOOL |
| 5 | Dome C station communications Iridium satellite link bandwidth winter-over 3233 m | 201, 205 | nothing on that site's own link; one article on its HF (another location's site: not used) | DEAD END: SOURCES |
| 6 | Jungfraujoch Swisscom radio relay station Sphinx observatory research station coexistence | 204, 201 | relay closed 2013, building reused; no coexistence account; used (fetch 7) | coexistence: SOURCES |
| 7 | "PLATO" Antarctic plateau observatory "Iridium" "MB per day" supervisory unattended year-round | 201, 206 | near-duplicate of 4, run to reach an abstract page; used (fetch 12) | — |
| 8 | Svalbard undersea fibre optic cable 2004 SvalSat ground station data link mainland reason built | 203 | summaries only; the operator page redirected to a homepage (not followed) | partial: SOURCES |
| 9 | geostationary satellite visibility limit latitude 81 degrees elevation angle polar station communications | 205 | encyclopedia, arXiv; used (fetch 26) | — |
| 10 | unattended mountaintop microwave repeater station Alaska White Alice maintenance visits staffing automation | 201, 206 | used (fetches 17, 18) | visit frequency: SOURCES |
| 11 | Murchison Radio-astronomy Observatory radio quiet zone data transported optical fibre to Perth no transmitters on site | 203, 204 | used (fetch 23); two zone pages failed | — |
| 12 | polar cap absorption HF radio blackout high geomagnetic latitude Antarctic plateau communications reliability | 205 | used (fetch 19) | quantitative reliability: SOURCES |
| 13 | Summit Station Greenland communications Iridium OpenPort bandwidth high altitude 3216 m year-round crew | 201, 205 | nothing on that station | DEAD END: QUERY |
| 14 | Dome Argus coordinates 80°22′S 77°21′E elevation 4093 m highest point Antarctic ice sheet | 205 | used (fetches 25, 27, 28) | — |
| 15 | ESA ESTRACK ground stations operated remotely from ESOC unattended local maintenance staff | 201 | used (fetch 30) | — |
| 16 | Pic du Midi observatory TDF transmitter tower summit coexistence interference astronomy | 204 | used (fetch 29); no interference account | interference: SOURCES |
| 17 | microwave radio relay typical hop length 30-60 km line of sight tower height earth curvature repeater spacing | 203 | summaries only; not fetched | figures UNVERIFIED |
| 18 | Dome A surface slope relief very flat ice divide elevation difference tens of kilometers radio line of sight | 205 | used (fetches 27, 28) | radio range over the dome: SOURCES |
| 19 | Starlink laser inter-satellite links South Pole station connectivity polar orbit 2023 2024 bandwidth | 203, 205 | used (fetch 32); nothing for the inland station | inland: SOURCES |
| 20 | Iridium satellites crosslinks relay calls between satellites no ground station needed polar coverage | 203, 205 | used (fetch 31) | — |
| 21 | South Pole fiber optic cable proposal McMurdo to Pole NSF workshop feasibility bandwidth science data | 203 | used (fetches 34, 36); the "10%" figure not found at source | partial: SOURCES |
| 22 | South Pole winter-over communications technician satellite operations staff "comms" winter crew role | 201 | used (fetch 35); one result was another location's station page (not used) | comms role itself: SOURCES |
| 23 | fiber optic cable buried in snow firn polar ice sheet long distance link station experience cold temperature | 203, 206 | only short buried cables; ornament (fetch 37) | long-distance: SOURCES |
| 24 | Deep Space Network three complexes approximately 120 degrees apart continuous contact staffed 24 hours operations | 201, 202 | pointed to a newer staffing model; fetch 38 not useful | — |
| 25 | "Follow the Sun" Deep Space Network operations each complex operates entire network during day shift | 201, 202 | used (fetch 39) | — |
| 26 | Deep Space Network antennas used for radio astronomy VLBI when not tracking spacecraft shared time | 204 | used (fetch 41) | — |
| 27 | Parkes radio telescope Apollo 11 television relay tracking spacecraft dual use observatory | 203, 204 | used (fetch 40) | — |

**Fetches** (in order; C = CHANGES, O = ORNAMENT, N = NOT USED):

| # | URL | What it gave | Use |
|--:|---|---|---|
| 1 | https://usap.gov/technology/1982 | satellites, daily windows, why limited, ground stations, Iridium as backup; undated (cites a 2017 schedule) | C (201, 202, 210, 218) |
| 2 | https://www.usap.gov/technology/1971/ | the TDRS relay: 2–4 h/day, time shared with other missions, onward routing; undated | C (203) |
| 3 | https://www.usap.gov/conferencescommitteesandworkshops/userCommittees/documents/SPUC EMI Subcommittee Report 21.pdf | binary PDF, unreadable | N (TOOL; Documents wanted) |
| 4 | https://arxiv.org/abs/2207.13204 | title, authors, 2022 dates | O |
| 5 | https://arxiv.org/pdf/2207.13204 | binary PDF, unreadable | N (TOOL; HTML read instead) |
| 6 | https://arxiv.org/html/2207.13204v2 | uplinks 1,700 m away, absorber in radomes, 10 nW/m² threshold, sector antenna, monitors (first 100,000 characters only) | C (213, 214) |
| 7 | https://en.wikipedia.org/wiki/Jungfraujoch_radio_relay_station | built 1954, 3,705 m, closed 2013, why | C (224) |
| 8 | https://www.phys.unsw.edu.au/~mcba/pubs/ash10a.pdf | binary PDF, unreadable | N (TOOL; Documents wanted) |
| 9 | https://mcba1.phys.unsw.edu.au/~plato | HTTP 404 | N (dead at source) |
| 10 | https://arxiv.org/abs/2010.04972 | abstract silent on communications | N |
| 11 | https://electronicimaging.spiedigitallibrary.org/conference-proceedings-of-spie/7019/70192U/PLATO-control-and-robotics/10.1117/12.788557.full | empty page | N (TOOL) |
| 12 | https://www.astronomy.scar.org/publications/2010/performance-of-the-autonomous-plato-antarctic-observatory-over-two-full-years/ | uptime, continuous Iridium contact, servicing, 1 kW; the servicing party's identity not used (operator rule) | C (206) |
| 13 | https://cambridge.org/core/services/aop-cambridge-core/content/view/S1743921310010811 | binary PDF, unreadable | N (TOOL; Documents wanted) |
| 14 | https://en.wikipedia.org/wiki/Troll_Satellite_Station | remote control, host maintenance, C-band onward link, pairing | C (209) |
| 15 | https://www.kongsberg.com/news/news-archive/2005/establishing-satellite-station-in-the-antarctic/ | 7 March 2005; the pole-to-pole pairing | C (209, second source) |
| 16 | https://spacenorway.no/what-we-do/operational-infrastructure/the-svalbard-fibre-optic-cable-connection/ | redirect to a homepage; not followed | N (open thread) |
| 17 | https://knom.org/?p=32178 | 19 July 2018; 22 towers, helicopter fuel, 30 technicians | C (207) |
| 18 | https://en.wikipedia.org/wiki/White_Alice_Communications_System | ~20 people per site; replaced by satellite 1979 | C (208) |
| 19 | https://sws.bom.gov.au/Category/HF%20Systems/High%20Latitude%20and%20IPY/Polar%20Cap%20Absorption/Polar%20Cap%20Absorption.php | PCA: trans-polar HF blackout lasting days | C (221) |
| 20 | https://www.usap.gov/technology/1972/ | the multi-channel Iridium system, 38.4 kbps, critical traffic only | C (220) |
| 21 | https://www.industry.gov.au/policies-and-initiatives/co-hosting-the-ska-telescope/the-australian-radio-quiet-zone-wa | timeout | N (TOOL) |
| 22 | https://www.jtsi.wa.gov.au/what-we-do/science-and-innovation/radio-astronomy/radio-quiet-in-the-mid-west/radio-quiet-zone | HTTP 404 | N |
| 23 | https://research.csiro.au/ska/location | fiber, shielded building, 520 km zone, visits limited | C (212) |
| 24 | https://arxiv.org/abs/2312.15924 | abstract gives no cutoff latitude | N |
| 25 | https://www.antarctica.gov.au/operations/stations/other-locations/dome-a/ | 80°22′S, 77°22′E, 4,093 m; updated 16 Feb 2018 | C (218) |
| 26 | https://en.wikipedia.org/wiki/Geostationary_orbit | "above about 81°" not visible; elliptical-orbit alternatives | C (218) |
| 27 | https://www.cambridge.org/core/product/6186490C70136AC710650953D3D33336/core-reader | 2.7 m over 60 km², slope <0.08% (2007) | C (222) |
| 28 | https://www.cambridge.org/core/product/734F52E2E720AB51A3D8C0B6602CCB4D/core-reader | <15 m over 400 km² (2009); GPS radio range | C (222) |
| 29 | https://ar5iv.arxiv.org/html/astro-ph/9707201 | summit houses a radio and TV transmission center (1997) | C (215) |
| 30 | https://www.esa.int/Enabling_Support/Operations/ESA_Ground_Stations/Network_Operations_Centre | 1 May 2015; remote operation, 365-day shifts, local teams for critical phases | C (204) |
| 31 | https://www.microwavejournal.com/articles/37587-the-iridium-leo-satellite-system-for-global-mobile-communications | 9 Feb 2022; crosslinked mesh, gateways, polar planes | C (219) |
| 32 | https://techcrunch.com/2022/09/14/spacex-satellite-internet-starlink-comes-to-antarctica | 14 Sep 2022; laser crosslinks enable service | C (219) |
| 33 | https://datacenterdynamics.com/en/analysis/connecting-the-south-pole | HTTP 403 | N (site refused) |
| 34 | https://www.nsf.gov/geo/opp/ant/antarctic-subsea-cable | proposed cable endpoints; published 5 Dec 2024, updated 5 Jun 2026 | O (227) |
| 35 | https://icecube.wisc.edu/news/view/107 | 12 Feb 2013; two winterovers keep a detector running, automated alerts | C (225) |
| 36 | https://www.popsci.com/technology/researchers-plan-subsea-cable-installation-antarctica | 26 Nov 2021; does NOT support the "10%" figure; hard drives "sometimes" | C (226: narrows) |
| 37 | https://par.nsf.gov/biblio/10535453 | a buried fiber near the station; no length | O |
| 38 | https://nasa.gov/?p=514666 | general network page | N |
| 39 | https://www.nasa.gov/?p=96072 | Follow the Sun: 6 Nov 2017, handoff sequence, earlier three shifts; updated 9 Feb 2026 | C (205) |
| 40 | https://www.parkes.atnf.csiro.au/news_events/apollo11/parkes_comms.html | onward microwave chain, hot standby, a monitoring technician | C (217) |
| 41 | https://arxiv.org/abs/1902.10712 | DSN antennas do radio astronomy when not talking to spacecraft (2019) | C (216) |

## Findings

*Standing: VERIFIED = two independent sources opened; ONE SOURCE; UNVERIFIED. "(real-world)" marks a real place. Bears on: amendment rows unless "spine".*

| # | Q | Finding | Source (page date) | Standing | Bears on | C/O |
|--:|---|---|---|---|---|---|
| 201 | 201, 205 | At South Pole Station (real-world) broadband contact is not continuous: it follows each satellite's daily window (about 4 h, 6 h and 3.5 h for three high-inclination geosynchronous satellites, overlapping), about 12 h a day in all; a low-rate Iridium system switches on by itself to fill the gaps | fetch 1 (undated; cites a 2017 schedule); fetch 20 (undated) | ONE SOURCE (one publisher, two pages) | 52 ADDS a form: contact in windows set by orbit, with a thin channel always open; spine 18 NARROWS | C |
| 202 | 201 | Scheduling time on one of those satellites needs a dedicated person at the far end (the program's office), not at the station; the other two are used whenever visible | fetch 1 | ONE SOURCE | 154 ADDS a real form (who allocates the relay's time can sit at the far end); 46 SUPPORTS | C |
| 203 | 201, 202 | The station's TDRS link runs about 2–4 h a day, on time shared with other missions, and is not always predictable | fetch 2 (undated) | ONE SOURCE | 46 SUPPORTS (the relay's hours can be set by others' priorities) | C |
| 204 | 201 | An agency ground-station network is run minute to minute by remote control from one operations center, operators on shift 365 days a year; local engineering teams staff a station only for critical phases; automation is used to cut personnel | fetch 30 (1 May 2015) | ONE SOURCE | 52 ADDS a form (remote control; local hands for critical events) | C |
| 205 | 201, 202 | A deep-space network's three complexes, about 120° apart, once ran three shifts a day, one operator per antenna; since 6 Nov 2017 ("Follow the Sun") each complex runs the whole network during its own day shift and hands over in sequence | fetch 39 (updated 9 Feb 2026) | ONE SOURCE; root (b), counted once with G5 and G6 | 52 ADDS a handover form that removes the night shift; spine RF-13 NARROWS (the relay breaks the shared night only if it keeps the watch alone); 104 bears | C |
| 206 | 201, 206 | At Dome A (real-world) a self-contained robotic platform ran unattended through the winter and stayed in continuous contact through Iridium modems; 100% uptime over 520 days after one servicing; designed around a yearly service; up to 1 kW for instruments from jet fuel and solar | fetch 12 (2010 paper) | ONE SOURCE (data-per-day figures of 20–32 MB and bulk data carried out on disks: search summaries only, UNVERIFIED) | 52 ADDS a real form at the site itself (unattended, continuous low-rate, upkeep at intervals); spine REQ-9 bears | C |
| 207 | 206 | In Western Alaska (real-world) 22 unattended mountaintop repeater towers run on diesel generators with one or two 4,500-gallon tanks, fueled by helicopter in summer to last the winter; a team of about 30 regional technicians maintains the system | fetch 17 (19 Jul 2018) | ONE SOURCE | 52, 55, 57 ADD (interval upkeep in the open season; a store laid in against the cut) | C |
| 208 | 201, 206 | Mid-century mountaintop relay sites in Alaska (real-world, dedicated 1958) each needed about 20 people and 120–180 kW, with camps and diesel; a satellite link replaced most of the system in 1979; the last such link was retired in January 1985 | fetch 18 | ONE SOURCE | 52, 136 NARROW: whether a relay is crewed follows its equipment's generation, not its site | C |
| 209 | 201, 202, 203 | A receiving station at 72°S (real-world; 1,270 m; operating from 1 Mar 2007) is controlled from its owner's operations center far away (scheduling, backup, conflict resolution); the host research station supplies its power and maintenance; it hands data onward by C-band satellite uplinks (45 Mbps); paired with a station in the Arctic, it lets users download polar-orbit satellites twice an orbit | fetch 14; fetch 15 (7 Mar 2005) | VERIFIED for the pairing (two sources); ONE SOURCE for control, host upkeep and 45 Mbps | 52 ADDS (owner controls from afar; host keeps it running); 46 ADDS (onward by satellite; a far partner node) | C |
| 210 | 203 | South Pole Station's (real-world) three satellite paths land at three different ground stations on three continents; each has a private line to one office that routes traffic onward | fetch 1 | ONE SOURCE | 46 ADDS: several paths in, one hub out; the onward carrier is someone else's ground network | C |
| 211 | 203 | A polar ground station's ~1,400 km subsea fiber (2004) was built mainly for the station; the local telecom saw no commercial case; the fiber now also serves the community | search 8 summaries only | UNVERIFIED | 46 (an onward line built for the relay, later the community's) | O (until opened) |
| 212 | 203, 204 | A radio-quiet observatory (real-world) carries its signals by optical fiber to a control building shielded as a "box within a box" behind airlock doors, sends data onward by fiber, sits in a 520 km-diameter radio quiet zone that limits licensed transmitters, and limits visits | fetch 23 (updated at or after Jun 2026) | ONE SOURCE | 46, 50, 95 ADD: at a quiet site the onward carrier is a ground line, not radio, and the emitting machines are shut in | C |
| 213 | 204 | At South Pole Station (real-world) the satellite uplink transmitters stand about 1,700 m from the protected observing sector and must point low toward their satellites; their sidelobes showed up as azimuth-dependent interference in telescope data; absorber barriers inside the radomes cured it; a working limit of 10 nW/m² over 2–15 GHz from all sources applies; a radio base antenna was replaced with one aimed away (−22.5 dBi toward the sector) and its power cut when no outdoor work is under way; broadband monitors run continuously | fetch 6 (arXiv, 2022) | ONE SOURCE (the committee report saying the same, fetch 3, unreadable) | 45 SUPPORTS as a real case and ADDS how the two live together (distance, pointing, shielding, power rules, monitoring); 168 (2) ADDS; 50 ADDS a monitoring cost | C |
| 214 | 204 | That limit's band lies below the affected instruments' own bands (which start about 20 GHz); the harm came by coupling, not by shared frequency | fetch 6 | ONE SOURCE | 45, 168 (2) NARROW: whether relay and observatory clash depends on bands and coupling, so it waits on what the city observes by (row 226; Q-11) | C |
| 215 | 204 | A summit observatory working by light (real-world) shares its summit with a major radio and TV transmission center | fetch 29 (1997); search 16 summary (10 kW, ~103 m: unopened) | ONE SOURCE | 45 NARROWS: a strong transmitter beside observing by light has a real precedent; no interference account was found (dead at the sources, not a finding of none) | C |
| 216 | 204 | Large tracking antennas whose first duty is spacecraft telemetry and command do radio astronomy when they are not communicating with spacecraft | fetch 41 (2019) | ONE SOURCE; root (b), counted once | 7, 94 ADD: one dish can be relay and instrument by time-sharing, the link first | C |
| 217 | 203, 204 | In 1969 a radio observatory (real-world) served as prime receiver for a lunar landing's TV and telemetry; the signal left by a ~30 km microwave hop to a hilltop repeater (4 GHz main, 7 GHz on hot standby), then trunk links and a satellite; a technician monitored the circuits from the observatory's control room; alternative circuits, "sometimes even a third", were kept | fetch 40 | ONE SOURCE | 46 ADDS an onward chain with standby; 94 ADDS (an observatory taking the link for a national need) | C |
| 218 | 205 | Geostationary satellites cannot be seen above about 81° latitude; at the Pole the earth's curvature hides most of them and only inclined ones rise; Dome A (real-world) is at 80°22′S. By hand: a satellite on the site's own meridian stands about 0.9° above the geometric horizon (radius 6,378 km is my input, not from an opened source; refraction ignored); any other is lower | fetches 26, 1, 25 (16 Feb 2018) | VERIFIED for the limit (two independent); the 0.9° is a by-hand estimate, UNVERIFIED input | research log L55–57 SUPPORTS; 46, spine 28 ADD: upward reach from the site cannot lean on geostationary satellites | C |
| 219 | 203, 205 | Polar-orbit constellations cover the poles and carry traffic satellite to satellite to a distant gateway: one has 66 satellites in six planes crossing over both poles, crosslinked; another's laser crosslinks made service possible at a coastal station in Antarctica in 2022 | fetch 31 (9 Feb 2022); fetch 32 (14 Sep 2022) | VERIFIED (two independent) | 46 ADDS: the onward carrier can be the orbital network itself, with no ground line at the site; spine 28, 32 bear | C |
| 220 | 201, 205 | The always-on Iridium channel at the Pole (16 voice circuits bonded, about 38.4 kbps) carries only critical traffic (small email, critical science and weather data); larger files wait for the next window | fetches 20, 1 | ONE SOURCE | 52 ADDS a two-tier form with a priority rule; 154 ADDS (who decides what rides the thin channel) | C |
| 221 | 205 | Polar cap absorption follows major solar flares and blacks out trans-polar HF for days; auroral absorption adds outages in storms | fetch 19 (undated) | ONE SOURCE ("days to weeks": a field-manual summary, unopened, UNVERIFIED) | research log L47–52 SUPPORTS; HF can be at most a fallback carrier; the site's own geomagnetic position is row 226's, not researched here | C |
| 222 | 205 | Dome A (real-world) is extremely flat: 2.7 m of relief over about 60 km² near the summit, slope under 0.08% (2007); under 15 m over 400 km², saddle-shaped with two peaks (2009) | fetches 27, 28 | VERIFIED (two surveys, separate author teams) | research log L53–55 CONTRADICTS the line-of-sight candidate: the dome stands no higher than its surroundings, so ground radio reach is set by mast height alone; `DR-147` item 2(a)'s "position for radio" must rest on another candidate (Step 3B) | C |
| 223 | 203 | Microwave relay hops run to about the visual horizon (roughly 48–80 km), longer with higher towers | search 17 summaries only | UNVERIFIED | a ground radio chain along Hwy 37 would need repeaters (open thread) | O |
| 224 | 201, 203 | A radio relay at 3,705 m (real-world, built 1954) closed in 2013 because fiber and satellite links had displaced microwave relays | fetch 7 | ONE SOURCE | 136 NARROWS: the relay's form follows its era's carrier; 8 bears (reuse of its building: search summary, ornament) | C |
| 225 | 201 | At a polar station (real-world) two winterovers keep a large detector running through the dark season, with automated alerts and most work done from inside | fetch 35 (12 Feb 2013) | ONE SOURCE | 104 SUPPORTS (a thin rostered presence plus automation) | O |
| 226 | 203 | Researchers in Antarctica sometimes move data out on hard drives because satellite bandwidth is rationed; the often-repeated "only about 10% transmitted" figure was not found at the opened source | fetch 36 (26 Nov 2021); search 21 summary | ONE SOURCE (hard drives); UNVERIFIED (10%) | 6, 66 ADD: the bulk record can leave on carried media by road; the relay carries the thin stream | C |
| 227 | 203 | Antarctica has no fiber link; a cable to a coastal station is under study | fetch 34 (5 Dec 2024; updated 5 Jun 2026) | ONE SOURCE | none for Kunlun | O |

**Tally (by row, each at the standing that claims least):** 27 findings · VERIFIED 3 (218, 219, 222) · ONE SOURCE 22 (209 counted here; its pairing half is VERIFIED; the flagged figures inside 206, 221 and 226 stay UNVERIFIED) · UNVERIFIED 2 (211, 223) · CHANGES 23 · ORNAMENT 4 (211, 223, 225, 227).

**The relay's real forms side by side** (row 227's own clauses; nothing decided for Kunlun):

| Form | Real case (finding) | Who is awake at night | Onward carrier |
|---|---|---|---|
| A · crewed watch, round the clock | mid-century mountain relays (208); a deep-space network before 2017 (205) | a shift, every night | microwave chain; the network's own lines |
| B · windows set by orbit, plus a thin channel always on | South Pole Station (201, 203, 220) | whoever the window falls on; the thin channel needs no one | someone else's ground stations and one routing hub (210) |
| C · remote control from a center, local hands for critical events | agency network (204); receiving station at 72°S (209) | the far center; locals only on call | satellite uplink (209); fiber (211, UNVERIFIED) |
| D · handover between nodes by daylight | Follow the Sun (205) | nobody at night: the watch passes to a node in daylight | the network |
| E · unattended, upkeep at intervals | the platform at Dome A (206); Alaska repeaters (207) | nobody | Iridium (206); the repeater chain itself (207) |
| F · the instrument is the relay, by time-sharing | tracking antennas doing astronomy (216); an observatory taking a national link (217) | the instrument's own crew | microwave chain with standby (217) |

## What it causes
*(Research consequences for Step 3B and the phases; not phase findings.)*

1. **From 201, 203, 220 (windows set by orbit).** (1) If Kunlun's contact with orbital structures came in windows, the relay's busy hours would be set by the sky's geometry, not by the city's clock. (2) Its keepers' hours would then drift against the made night (spine row 10; amendment row 51). (3) The city's shared night would be crossed by a timetable the city does not set; with 202, the person who books the windows can sit at the far end, so row 154's "who allocates the relay's time" has a real answer outside the city. *Conditional on what "orbital structures" are (Q-203).*
2. **From 205, 209, 204 (handover and remote control).** (1) A relay that is one node among several can hand its watch on. (2) So the break of the shared night (spine RF-13) is avoidable, not given. (3) But then continuity of contact depends on a partner the city does not keep (row 46): the relay's reliability becomes a relation (Phase 5), and a lapse can begin outside the city.
3. **From 206, 207, 225 (unattended, upkeep at intervals).** (1) The relay's cost could be a seasonal, named trade rather than a nightly watch. (2) Its heavy upkeep gathers in the light, least-cold months (row 57). (3) A failure in the dark waits for the season or the one road (row 34), and the thin always-on channel (206) is what reports it: the relay announces its own failure, unlike the catalog (spine row 17).
4. **From 213, 214, 212, 215 (relay beside instruments).** (1) A transmitter and quiet instruments can share a site only by distance, pointing, shielding, power rules and constant monitoring. (2) So the relay's place in the layout (REQ-3) depends on what the city observes by (row 226): a light-only program tolerates a strong transmitter (215); a radio or millimeter program needs the separation of 213 or the ground-line design of 212. (3) These rules are Phase 7 matters, and the monitoring is a standing cost (row 50) paid by a named trade.
5. **From 218, 219, 221, 222 (link physics at the dome).** (1) Neither line of sight from the dome (it is flat), nor geostationary satellites (at the horizon), nor HF (polar-cap blackouts) gives the site a strong radio advantage. (2) So the physical case for a node here rests on upward links to non-geostationary orbits through dry, thin, stable air (spec L173), and on quiet. (3) For Step 3B: `DR-147` item 2(a)'s "position for radio" needs a reading the physics supports; check it against row 226's geomagnetic and orbital-interference research before any phase writes why the node stood here.
6. **From 226, 219 (the record leaves two ways).** (1) The thin stream goes by relay; the bulk record can leave on carried media. (2) So the record's outflow rides the supply road (row 66). (3) A road cut delays the record's departure but not its keeping, since the cold holds it (spine row 1): consistent with the axis, not a new cost.

## Divergences, cautions and convergence

**Where Kunlun need not follow a source.**
- Kunlun's relay is canon: contact with orbital structures (spec L173, L258 capability clause). The real windows (201) come from today's satellites in inclined orbits; Kunlun's "orbital structures" may sit in any orbit canon gives them. **No window length, band or data rate is carried.**
- Every real shift pattern (205, 208, 204) answers human bodies and labor law. Kunlun's residents are robots who all stop for overnight recharging (spine L108–109, frame AS-9, Determined); only the mechanism (who is awake while the others rest) carries, never a shift length.
- The platform at Dome A (206) is at this very site, but it is an instrument platform, not the city's relay; its servicing party and the real station's operator are **not used** (`DR-19`). It shows only that the site's physics allows an unattended node in continuous low-rate contact.
- No partner node is named for Kunlun (row 136): the handover form (D) stays a form; any node is a Phase 5 relation.

**Vivid details cut:** a lunar-landing broadcast (217: only the onward chain and the standby carry); the summit's tourism and heritage listing (215); the relay building's reuse for tourism or labs (224); the helicopter fleets and fuel tonnages (207); the 30-person technician team as a number; the GPS survey's radio range (222).

**Independent convergence (`DR-141` item 3; connection checked from the sources only).**
| Practice and reason | Legs | Connection | Count (claims least) |
|---|---|---|---|
| A remote node run unattended or by remote control, with local hands only at intervals or for critical events, because the site is too costly or hard to staff | 206 (a university platform); 207 (a regional telecom); 209 (a commercial ground-station firm); 204 and 205 (two space agencies) | 204 and 205 may share a practice (agencies cross-support; unchecked); 205 is root (b) | **3 firm** (206, 207, 209); 4 provisional with the agencies counted once |
| Transmitters kept off a quiet instrument's field by distance, shielding or a ground line, because emissions degrade observing | 213; 212 | same science community; mitigation may diffuse (unchecked) | **1 until checked** (legs beside amendment rows 105, 106, not summed) |
| A relay's form displaced by its era's carrier (crewed microwave → satellite or fiber) | 208; 224 | unconnected owners, same reason (cheaper carriers) | **2** |

**Not used (operator, program or history only):** the real station at Dome A, its operator and its communications (not researched); the servicing expedition named in fetch 12; the survey program behind fetches 27–28 (only the physics used); the early node's collaborating stocks (`DR-147`, canon, not research). Another location's station that a search returned (search 5, search 22): another location: not used.

## Dead ends
| # | Search | Died at |
|--:|---|---|
| D201 | 5 (the other dome station's link) | SOURCES |
| D202 | 13 (a high Greenland station's link) | QUERY |
| D203 | 6, 16 (coexistence of relay and observatory on a summit) | SOURCES |
| D204 | 10 (visit frequency of unattended repeaters) | SOURCES |
| D205 | 18 (radio range across the dome) | SOURCES |
| D206 | 23 (long buried fiber on an ice sheet) | SOURCES |
| D207 | PDFs at fetches 3, 5, 8, 13; page at 11 | TOOL |

## Open threads
| # | Thread | Might yield |
|--:|---|---|
| OT201 | fetch 6, characters past 100,000 unread | more mitigation detail, millimeter-band coupling |
| OT202 | the fiber built for a polar ground station (211) | a real case of an onward line built for the relay first |
| OT203 | microwave hop lengths (223) from a primary source (ITU-R F.1102 surfaced) | the repeater count a ground chain along Hwy 37 would need |
| OT204 | elliptical-orbit relays (Molniya, Tundra) for polar sites | a non-geostationary upward link's dwell time over 80°S |
| OT205 | the site's geomagnetic latitude (row 226, not this bundle) | whether HF is a fallback at all |
| OT206 | a deep-space network's radio astronomy guide (search 26) | how time is split between link and instrument |
| OT207 | whether a station's satellite technician winters over (search 22) | a real staffing line for the relay trade |
| OT208 | low-elevation link losses near the horizon in very dry, cold air | whether the thin, stable air (L173) helps a horizon link |

## Documents wanted
| URL | Would answer |
|---|---|
| https://www.usap.gov/conferencescommitteesandworkshops/userCommittees/documents/SPUC EMI Subcommittee Report 21.pdf | the committee's own siting rules for transmitters near quiet instruments (213) |
| https://www.phys.unsw.edu.au/~mcba/pubs/ash10a.pdf | the Dome A platform's link capacity and bulk-data handling (206) |
| https://cambridge.org/core/services/aop-cambridge-core/content/view/S1743921310010811 | the same platform's control and communications (206) |
| https://arxiv.org/pdf/2207.13204 | the full review (read in HTML in part; OT201) |

## Sites that refused
- datacenterdynamics.com: HTTP 403 (fetch 33); no other page on that site was tried. Facts sourced only there stay UNVERIFIED.
- *(Carried, not retried: the sites the research log lists at L593.)*

## HANDED FORWARD
| # | Target | Row handed forward | Findings |
|--:|---|---|---|
| 201 | **Step 3B** | The relay's forms A–F side by side, with the chains above; no form chosen | 201–210, 216, 217, 220, 224, 225 |
| 202 | **Step 3B** | Link physics: no terrain line-of-sight advantage at the dome; geostationary at the horizon; HF a fallback; upward links to non-geostationary orbits and quiet as the surviving candidates for `DR-147` item 2(a)'s "position for radio"; check with row 226 | 218, 219, 221, 222 |
| 203 | **Step 3B** | Relay beside instruments: band-dependent; separation, shielding, pointing, power rules, monitoring | 212–215 |
| 204 | **Phase 5** | Handover to a partner node; the onward carrier (orbital network, ground line, someone else's ground stations); the relay's time booked at the far end | 202, 205, 209, 210, 219 |
| 205 | **Phase 3** | Unattended upkeep at intervals; a fuel or charge store laid in for the dark season; the bulk record leaving by road | 206, 207, 226 |
| 206 | **Phase 7** | Rules near instruments: transmitter siting, pointing, power cut when no outdoor work; who decides what rides the thin channel | 213, 220 |
| 207 | **Phase 2** | If contact comes in windows, the windows' timetable against the made night | 201, 203 |

## Questions for the developer (Q), each PROVISIONAL
- **Q-201 — Is Kunlun's relay a sole node or one of a network that can hand the watch on?** *Recommended (PROVISIONAL):* not decided in-run; write forms A–F side by side (row 136); any partner is a Phase 5 relation, none named.
- **Q-202 — May the relay's contact come in windows set by orbit, with a thin channel always open, rather than as one continuous link?** *Recommended:* both are physically real (201, 206); hold until Q-203 is answered.
- **Q-203 — In orbit terms, what are the "orbital structures" of spec L173?** *Recommended:* ask; geostationary contact from 80°S sits at the horizon (218), so if canon places them there, Step 3B should note the horizon link; write no window or band figure meanwhile.
- **Q-204 — Is the onward carrier a ground line along Hwy 37, a radio chain, or the orbital network itself?** *Recommended:* carry all three as candidates (212, 217, 219, 223); no line on admitted lines decides it (spine row 32).
- **Q-205 — Given the dome's flatness (222), may Step 3B read `DR-147` item 2(a)'s "position for radio" as upward reach and quiet rather than line of sight?** *Recommended:* yes, provisionally, after row 226's geomagnetic research; the ruling itself is untouched.

**Reserved findings (RF):**
- **RF-201** The daylight handover (205) as a candidate answer to spine RF-13; not adopted.
- **RF-202** The two-tier channel with a priority rule (220) as a candidate for who decides (row 154); not adopted.
- **RF-203** An onward line built for a relay first and later the community's (211), UNVERIFIED.
- **RF-204** Crewed relays tied to an equipment generation (208, 224): the relay's form may change across the height; with `DR-136` item 6, the pass writes one form or an average.

**Requests (REQ):**
- **REQ-201** The Documents wanted, through the developer only.
- **REQ-202** Any canon line on what "orbital structures" are and where they orbit (a later list); holds back Q-203 and chain 1.
- **REQ-203** To the orchestrator: the graph hook fired on every Read and was disregarded under `DR-145` item 2, with `DR-6`; WebFetch saved three PDFs locally, which were not opened.

---

*Note on the PROOF blocks: the blocks for entries 7 and 8 carry positional lines that name other locations (and, in entry 8, a demonym of this universe), so they come first, each followed by its EXEMPT line; nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Research_Log.md
LRANGE: 27-64,591-593
LINES: 41
L1: ## Entry 2 · 2026-11-29 · Background to `DR-147` item 2 (the early communications node), for Step 3 and the Step 2 amendment
LMID: **A physics point for Step 3, raised here so it is checked rather than assumed (LAW 0-R):** the research's HF results put the
LLAST: *(Carried from the measured Casey research, handoff §2.3: CBC, all pages; gov.nu.ca. Facts sourced only there stay UNVERIFIED.)*
QUOTE: **Candidates to research, not to assert:**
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
QUOTE: Checked, **`Research_Logs/Kunlun_Research_Log.md` does not exist yet** — created at Step 3 when it actually runs, same convention corpus-wide.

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
QUOTE: *Whether the relay needs continuous attention is not written (REQ-9; Q-6); provisional.*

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
QUOTE: | **Every search string, VERBATIM** | a summary of what was searched |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: Background only: it adds no ruling beyond items 1–3.
