# Reader C — Kunlun, Step 2 amendment, Stage A: G7 profile of unit Kunlun_K12

## 0 · Reading log
- Brief read in full (168 lines). Output file created.
- List file read (7 entries, matching the brief).
- Entry 1 read: 00_RUNBOOK.md 2540-2568 then 2614-2624 (two Reads). 40 lines admitted. First "# Step 2 — Build the spine"; middle (pos 20 = L2559) "> other quarantined them. **Never report a shape..."; last (L2624) "it.**".
- Entry 2 read: 02_Generators 106-124, 240-309, 357-424, 571-636 (four Reads). 223 lines admitted. First "# 2. The generator stack"; middle (pos 112 = L379) "A location's function is what it is *for*..."; last (L636) blank (to check with sed).
- Entry 3 read: 02_Spine.md whole, 762 lines (wc). First "# Kunlun — ULM Step 2: the spine..."; middle L381 "rest (CF-1). **The city's deficits are its function's working conditions..."; last L762 "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line**...".
- Entry 4 read: Kunlun_K12.md whole, 11 lines (wc; Read showed a phantom 12th). First "# Research unit `Kunlun_K12`..."; middle L6 "- **#63** Parkes Observatory..."; last L11 "- **#69** Pleumeur-Bodou Radôme...".
- Entry 5 read: R1 whole, 591 lines (wc). First "# Kunlun_K12 — Inspiration place research, Round 1"; middle L296 "| 16 | Goldstone Apple Valley Radio Telescope GAVRT..."; last L591 "- Robertson, P. (2012) arXiv 1210.0987 — read in part...".
- Entry 6 read: R2 whole, 572 lines (wc). First "# Kunlun_K12 — Inspiration place research, Round 2"; middle L286 "| 20 | Barstow BNSF rail yard workers community..." (carries an ethnic term; its PROOF block takes an EXEMPT line); last L572 "- IBEW Local 543 collective agreement with Peraton...".
- Entry 7 read: DEVELOPER_RULINGS_LOG.md 2095-2121 (one Read). 27 lines admitted. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2..."; middle (pos 14 = L2108) "| | |"; last L2121 "| **Files** | ... Recorded 2026-11-29 17:08. |".
- Positional lines re-checked with sed -n inside each range: entry 3's middle is L381 "     conditions their work needs.** ..." (my first guess at its words was wrong; corrected from sed); entry 2's last line (L636) is blank; entry 1's last line is "it.**" with no indent.
- Manifest: 7 of 7 entries read; none refused.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines; Step 2, Step 3 items 3.3–3.5) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED (read whole, in three consecutive Reads) |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K12.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K12_Inspiration_Place_Research_R1.md` | FULL, 1–591 | ✅ OPENED (three consecutive Reads) |
| 6 | `Cities/Research_Logs/Kunlun_K12_Inspiration_Place_Research_R2.md` | FULL, 1–572 | ✅ OPENED (three consecutive Reads) |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED, one Read |

- **REFUSED:** none. **n/a:** none.
- **Brief against list:** they agree on all seven entries and every span. Nothing to report.
- **Generators used:** **G7 only**, the Step −1 contract's G7 row (`00.1_Step_MINUS-1_Input_Contract.md` L250), as the spine cites it (spine L88: "G7 (L250, deferred to Step 3 in the contract; …)"). G2, G3, G4, G5 and G8 appear only as the spine rows a G7 contribution bears on; none is re-run. G1 is not opened (`DR-8`).
- **Not opened** (named by listed files, not on the list): `16` §22 (named at entry 7 L2100), the contract, the frame, Step 1, the spec, the developer's notes file and map named at entry 7 L2099 and L2102, the comms-network research file and the city research log named at L2102, the slang files named at R1 L574 and R2 L553, `WHAT_TO_LOOK_FOR.md` (R1 L5), every saved PDF the rounds read, `Test_Runs/`, the memory folder, the graph output.
- **Exposure and quarantine.** The spine names the founding stock and the one neighbor on the highway (spine L167–169); entry 7 names the two collaborating stocks of the early period by demonym (L2099–2100, L2111) and a set of earlier posts (L2102). All were read as canon only; none is reproduced here. The stocks are written as "the two collaborating stocks". The rounds name many real places; each is a pick or a pick's surroundings and is named only as the real-world place (see the note at the head of the G7 section). The national tower appears in no line I use. The graph hook fired on every Read, worded as before; it was disregarded under `DR-145` item 2, with `DR-6` (REQ-206).

---

## Claims tested

| Row | Place | Claim to test (entry 4) | What the rounds found | Round and lines |
|--:|---|---|---|---|
| #63 | Parkes Observatory | "A radio dish that relayed the 1969 Moon-landing TV, and a town whose identity grew around it (K8, K3)." | **NARROWED.** The relay is confirmed (most of the Apollo 11 Moon-walk TV after the first ~8.5 minutes). The town's identity has two legs: the dish, and a fan-club festival with no link to it. The town is a century older than the dish, and its economy is mining, farming and rail. Round 2 finds the observatory to be "one thread among several" in a dense, volunteer-run civic life. | R1 L21, L31, L38, L57; R2 L21 |
| #64 | Canberra Deep Space Communication Complex | "One of three stations that hand spacecraft contact around the globe every day (K7)." | **CONFIRMED** and sharpened: the daily handover is literal and done by the staff themselves ("Follow the Sun"). There is no town at the site. | R1 L119, L133–136; R2 L119 |
| #65 | Goldstone and Robledo de Chavela | "Remote antenna sites with resident crews that keep contact with deep space (K7, K14)." | **NARROWED:** remote, yes; resident crews, no. Neither crew is resident on site in the found record. The skilled 24/7 crew is confirmed. Two sub-parts, reported as two. | R1 L214; R2 L206, L209–210 |
| #66 | SvalSat, Platåberget | "A polar ground station downlinking polar-orbiting satellites from the high Arctic (K14)." | **CONFIRMED,** with three additions: the crew must live in the town; the station anchors a treaty dispute and the island's fiber lifeline; it became one of the town's largest private employers as coal mining ended. | R1 L325; R2 L306, L309 |
| #68 | Goonhilly Earth Station | "An early satellite TV relay station, later declined and revived for deep-space work (K9, K8)." | **CONFIRMED,** with the arc sharpened: built 1960–62; closed mostly by 2008; leased in 2011 and bought in 2014; refurbished for deep space in 2021; bought by a lunar company in 2026. Round 2 adds that the station never made a village of its own. | R1 L414; R2 L393, L398 |
| #69 | Pleumeur-Bodou Radôme | "The receiving antenna for early satellite TV, now a museum and planetarium park (K8, K9)." | **CONFIRMED and widened.** The radôme is one node of a state-planted telecom district whose contraction is the main decline story. Volunteers now run a surviving 13 m dish, which tracked Artemis II in 2026. | R1 L491; R2 L476, L492 |

---

## G7 by pick and quadrant

**Names.** Every place, station and institution named in this section and in the convergence section is the **real-world** pick or its real surroundings, named as a pick (brief §3, "Names"). None is a location of this universe, and where a name might coincide with one, nothing about that location is carried. A real site's operator is part of the pick's own structure here, never a cause of anything at Kunlun (`DR-19`).

**What "adjusted to Kunlun" uses** (from the spine and entry 7 only):
- A robot-only city of 148,497 at its height (rows 3, 33).
- Altitude about 4,093 m; calm air of 3–5 m/s (row 7); still, dry air (row 2).
- ~131 days of polar night and about 264 days a year with no sunrise or sunset (rows 2, 4). Monthly means of −34.9 to −64.2 °C (row 9).
- Its work: astronomy first; a relay to orbital structures second; ice-core science; a deep seed archive; and the outpost engineering shared with the one neighbor on the highway (row 13).
- The labor figure is `16` §22: 26.2% mandated, 43.6% free (`DR-147` item 1, entry 7 L2100). It is read at its source before the amendment writes from it.
- In the country's very early period, the site was used as a communications node "due to its extreme high altitude and positioning for radio and other communications" (`DR-147` item 2(a), L2099–2100).

**Pick #65** has two sub-parts and the rounds report them as two (R1 L214). Under LAW 0-R, "a pick with a sub-part is at least two picks", so it gets two tables (Q-201).

**Codes in the "Bears on" column:** S = SUPPORTS · A = ADDS · C = CONTRADICTS · N = NARROWS.

### Pick #63 — Parkes Observatory (real-world), Parkes

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 201 | **STRENGTH** | **A quiet site is what draws an instrument.** The dish went where the wind passed 30 km/h only 1% of the time, where the ground could carry ~2,000 t, and where radio noise was lowest. A nearer site lost on noise. Adjusted: Kunlun's calm and still air (rows 2, 7) give the same pull. **Divergence stated:** one of the pick's criteria was a site "free of ice and snow". Kunlun's ground is the ice itself (row 1), so whatever carries its instruments is ice. The research says nothing about how ice bears a load (REQ-205). | R1 L33, L55 | Row 2 **S**. `DR-147` item 2(a), "positioning for radio": **A**, one candidate basis. Shares a root with G3's observing (list (g)). | (1) The pick's worst recorded day was wind: gusts of 110 km/h hit a tipped dish, which "operated beyond its safety limits" (R1 L31). (2) At Kunlun's wind minimum that way of failing has little to act on. (3) So the instruments' failures here come from cold and running parts (row 9), and upkeep gathers on that one cause. *Steps 2–3 are physical inference on row 7; not researched.* |
| 202 | **DEFICIT** | **The station does not make the place's common life.** The town is a century older than the dish, and its economy is mining, farming and rail. Its biggest event grew from a fan club. The dish gave it emblems: a sports club's name, a bank note, a film. Adjusted: Kunlun has no older town around its work, so the pick differs in kind. What carries over is the structure: work that employs few gives a place its outward name, not its gatherings. | R1 L21, L38, L49, L57; R2 L21, L41 | Row 19 and silence row 48: **A**, a candidate content for the free share (43.6% on §22, `DR-147` item 1). **A proposal only; the silence is not filled here.** | (1) The work names the place to outsiders. (2) Inward life grows from residents' own enthusiasms: a fan group's fundraising drives, home hosting, a wall of fame, later handed to the council (R2 L41). (3) The place keeps two calendars: of the shire's 13 listed annual events, one (the astronomy festival) is the observatory's (R1 L50). |
| 203 | **STANDING COST** | **An instrument run with no one watching still needs hands on site.** Since 2013 the dish has run remotely, with no one in the control tower. Local staff remain first contact for safety and equipment. The site leader coordinates and takes part in out-of-hours support and must be able to work at heights. In 1969, staff practiced cranking the dish by hand (~3 hours) in case power failed. Adjusted: however automated Kunlun's instruments are, they keep a standing call on residents who can reach and climb them in monthly means of −34.9 to −64.2 °C. | R1 L32, L35 (local-staff clause UNVERIFIED); R2 L24 | Row 9 **S**. List (e) **A**: the call falls on a named role plus out-of-hours duty. | (1) Automation removes the watcher, not the hands. (2) The hands are called when something has gone wrong (R2 L24, out-of-hours). (3) Adjusted: at Kunlun such calls fall in the dark months as well (row 4), so the tending becomes the outdoor exposure of row 12 (CF-3). *Step 3 is inference.* |
| 204 | **GRUDGING TOLERANCE** | **Radio use near the dish is asked to stop, not forbidden.** Visitors are asked to switch off mobile, Wi-Fi and Bluetooth. There is no legal radio-quiet zone at the site, only a request. The regulator's notification zones (radii reported as 150–200 km) trigger notice and negotiation, not a ban. Adjusted: at Kunlun the likely transmitter beside the instruments is the city's own second purpose, the relay (row 13). If the observing is by radio, the relay is permitted beside it and costs it, and the conflict sits inside the function. **NOT SETTLED:** the spine reads the observing as "by light", an unresearched inference (row 2, CF-2). No admitted line says what the observatory observes (REQ-201) or whether residents emit. | R1 L55, L72; R2 L28 (UNVERIFIED) | List (a) **A**, conditional. CF-4 **N**, conditional: the parent-need conflict would show up in the schedule. | Only if the observing is by radio: (1) relay hours and observing hours compete for one quiet; (2) the city's own ranking (astronomy first) would favor the quiet; (3) the relay's national need (row 13) pulls the other way. *The research carries step (1) only.* |

### Pick #64 — Canberra Deep Space Communication Complex (real-world), Tidbinbilla

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 205 | **STRENGTH** | **A contact no other station can make.** The complex is one of three ~120° apart, so a spacecraft is always in view of one. Its 70 m dish is the only antenna that can command Voyager 2, with its hemisphere's only big-dish view of southern deep space. Adjusted: Kunlun's height and position are why the early node went there (`DR-147` item 2(a)), and its relay holds contact with orbital structures (rows 13–14, 28). The pick's mechanism is that a station's worth is its place in a set: what it can reach that others can't. Whether Kunlun's relay is one node of a set or the only one is not written (REQ-202). | R1 L119, L125–126 | Rows 14, 28 **S**. Counts once with G3 (list (g)). | (1) A sole capability makes the station indispensable to its far end. (2) Its outage is the far end's loss: ~11 months of planned upgrades left Voyager 2 with no commanding antenna (R1 L142, UNVERIFIED). (3) So its maintenance windows are set against someone else's needs, and the far end notices at once. This **S** row 17: "a lapsed relay is noticed at its far end at once". |
| 206 | **DEFICIT** | **The site gives the station nothing, and emptiness forced self-sufficiency.** By 1970 the complex had its own power station, sewage and water plant, cafeteria and sleeping quarters. Today there is no mobile coverage and no public transport, the nearest fuel is 25 km away, and emergency help takes 30 minutes or more. Adjusted: Kunlun's site gives no warmth or power (row 7), its self-sufficiency is bounded (row 15), and its supply is unwritten (row 44). The pick shows an empty site making the station its own utility, in part. | R1 L129, L143, L154 | Row 38 **S**. Row 56's address **N**: "in the parent", possibly with a plant held in the city (with CV-203). | (1) A station that keeps its own power and water (2) became its valley's refuge in fire, sharing hot meals and water with neighbors who had lost theirs, and offered water again in 2018 (R1 L139–140, L154). (3) Adjusted: any reserve Kunlun holds makes it the place to turn to for whoever is near. On the spine's lines, only the highway is near (rows 28, 32). *What that means for the early humans' deaths from lack of supplies (`DR-147` item 2(c)) is not written; it is a pointer only (Q-207).* |
| 207 | **STANDING COST** | **Continuous contact is kept by rotation, with one watcher at night.** Under "Follow the Sun", each complex's day shift runs the whole network in its own daylight, then hands it on. The night is covered by one on-site monitor. Every controller takes four 12-hour shifts, two of them nights, about once a month. A new controller is paired with an experienced one until signed off. The work carries a 32.4% shift penalty and a tracking-station allowance. Adjusted: at Kunlun the sky gives no day for ~264 days a year (rows 4, 10), so "follow the sun" has no sun to follow. **Divergence stated:** the adjusted form is "follow the clock". The watch goes wherever the agreed day is, and only if the relay is one node of several (REQ-202). If it is alone, the pick's other half applies: one resident keeps the night watch, in rotation through the trade. | R1 L119, L132–136 (the older-handover detail UNVERIFIED) | Row 18 **N**: the relay need not break the city's night for many, only for one watcher in turn. RF-13 and REQ-9 **N**. Row 10 **S**: the night is kept by agreement. Row 54, F "visible to each other: a gap with their shift on it": **S**. | (1) Rotation spreads the broken night across the trade. (2) The real crew is paid for it: a shift penalty and an allowance (R1 L132). (3) Adjusted: whoever keeps the watch rests out of step with the city's warmth and charge (row 10). So what the city owes her is a matter of warmth and charge, not money: an Order question (HF-210), unwritten. |
| 208 | **GRUDGING TOLERANCE** | **The unbooked work gets the margin of the booked instrument.** The complex is "funded entirely" by its far user, and about 5% of the 70 m dish's time goes to radio astronomy. Adjusted: Kunlun ranks astronomy first and the relay second, while the nation's admitted needs fall on the relay and the archive (row 13). The labor figure is now §22's 26.2% mandated (`DR-147` item 1). The pick's mechanism: where one work is booked and another is not, the booked work takes the instrument and the other is allowed at the margin. **If** Kunlun's relay is the booked part (not established; REQ-203), the city's first-ranked work is permitted, unprovided, and paid in waiting. | R1 L123, L160 | Row 41 **A**: a fourth instance of "permitted, unprovided, paid in waiting", beside rows 12, 19 and 31. Row 13 and CF-4 **N** (list (b)). List (a) **A**. *Conditional on REQ-203.* | (1) The city names astronomy first. (2) Its hours could show the relay first. (3) The gap between the city's account of itself and its schedule cannot be seen from inside, because every hour is spent as booked. That is `02` §3.2's authorless cost (L404–407). |

### Pick #65a — Goldstone Deep Space Communications Complex (real-world)

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 209 | **STRENGTH** | **Instruments are kept by rebuilding them in place.** The 70 m dish lost more than 1,000 tracking hours in 1982 to failing bearing grout. In 2010 its ~3.1 million kg were propped up and new epoxy grout was poured, and the dish went back into service. Adjusted: the infrastructure Kunlun took up holds "provided it's maintained" (row 22). The pick is a real case of an old instrument kept by heavy, rare works rather than replaced. | R1 L220 (UNVERIFIED for 1982); R2 L212 | Rows 20, 22 **S**. List (e) **A**: major works are heavy, rare and done in place. | (1) An instrument kept by rebuilding outlives its builders. (2) The oldest equipment stays in service: the dish was built in 1966, enlarged in 1988 and rebuilt in 2010 (R1 L220; R2 L212). (3) Adjusted: Kunlun's inherited instruments can still be its working instruments at its height. Row 20's "its oldest records are older than the city" then reaches its tools too. |
| 210 | **DEFICIT** | **No community of its own; the crew, not the place, carries the practice.** The station sits inside a live-fire Army post. Housing and on-site living were not found. The public is kept out, and the visitor center was moved to a railroad hotel in a town ~45 miles away. Operators change every 5–10 years, while one union local has carried "a diverse cut of the Goldstone work force" since 1972 "through several employer changes". Adjusted, two parts. **(i)** The public face stands elsewhere. This **S** row 58: every contact between a resident and a human happens outside the city. **(ii) Divergence stated:** real stations survive a change of operator because the crew stays. Kunlun's founding is the change in which nobody stayed (row 21; `DR-25`). | R1 L221, L230, L235, L241; R2 L206, L209 (UNVERIFIED), L210 | Row 58 **S**. Row 21 **S**, by divergence. | (1) When operators change, the real crew stays and carries the practice (R2 L209). (2) At Kunlun's founding no crew crossed (row 21). (3) So the founding is the city's one break in practice, and the record shows it as a seam. The pick gives the real shape of what was missing: a crew, not papers. |
| 211 | **STANDING COST** | **The upkeep is a set of named trades beside the operators.** The program runs 24/7/365 under an operations shift supervisor, and job ads name a plumber, HVAC, janitor, RF technician and general maintenance roles, all on-site only. The 24/7 rotation counts once with #64 (shared network root). This sub-part adds that the upkeep is named and separate from operations. Adjusted: row 17's "named trades" covers the upkeep too, not only the observing and relay trades. | R1 L224 (UNVERIFIED) | Row 9 **S**. List (e) **A**: a named trade. | Silent in the research past the first order. |
| 212 | **GRUDGING TOLERANCE** | **Silent in the research for anything that carries over to Kunlun.** The one custom recorded nearby, units painting insignia on boulders at the Army post (R2 L226), belongs to rotating soldiers, not to the station. It is a vivid detail that does not follow (Cautions). | R2 L226 (named only to set it aside) | — | — |

### Pick #65b — Madrid Deep Space Communications Complex (real-world), Robledo de Chavela

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 213 | **STRENGTH** | **Remote, and reached through an airport.** The site had to be far from a big city but near an international airport. Separately, its six antennas were once arrayed together to recover Voyager 1. Adjusted: Kunlun is remote, and its way in runs through the Mountain Pass Airport waypoint and the one neighbor on the highway (rows 28, 32). The arraying carries over only if Kunlun has several instruments, which is not written (NOT SETTLED). Its network role counts once with #64. | R1 L247, L248 | Rows 28, 32 **S**. Row 14: arraying **A**, conditional. | Silent in the research past the first order. |
| 214 | **DEFICIT** | **A node must hand its work away when its site fails.** The July 2026 wildfire forced ~90 workers out, and mission support moved to the other two complexes. Fire does not carry over: no admitted line gives Kunlun fuel. The mechanism carries over only inside a network (REQ-202). It counts once with 205 (shared network root). This sub-part's own addition is a nearby village: "more than twenty families depended on the base", and when that station closed in 1985 its staff moved to the surviving station and its antenna was transferred. In the real record, crew and instrument moved together. That is the divergence from Kunlun's founding again (row 21), and it counts once with 210 (shared root, CV note). | R1 L253, L256 | Row 17 **S**, conditional. Row 21 **S**, by divergence (counted once with 210). | (1) In a network a lost node's work is carried elsewhere (R1 L256). (2) A sole node has nowhere to send it. (3) Adjusted: if Kunlun's relay is sole, a failure at the site is a lapse at the far end, with no cover. |
| 215 | **STANDING COST** | **Major works take an instrument out for most of a year.** From October to July one antenna is down for upgrades. Overnight, a small on-call team stays, and the station controls the network for 8 hours before handing on. The rotation counts once with #64. This sub-part adds how long major works last. Adjusted: at Kunlun the dark months are the observing season and the costliest season (CF-2). An outage that long has to fall somewhere in the year, so the works season and the observing season must be fitted together. | R1 L252 | List (e) **A**. CF-2 **A**: a second working season for the instruments. | (1) Observing needs the dark (CF-2; inference in the spine). (2) Works pushed into the light, least-cold months (row 4) avoid both the observing season and the worst cold. (3) So the instruments' year has two working seasons, each costly in its own way. *Steps 2–3 are inference from rows 4 and CF-2; the research gives only the outage span.* |
| 216 | **GRUDGING TOLERANCE** | **The surroundings are fenced by distance and angle, not banned.** Order ITC/1802/2006 protects the complex's 57 ha. Within 1,000 m, no building may rise more than 3 degrees above the top of the lowest receiving antenna. Industry, high-voltage lines and railways must stay at least 1,000 m from any receiving antenna, and field-strength limits apply wherever a transmitter stands. Adjusted: if Kunlun's instruments receive, its warm interior and its supply lines (row 8) cannot stand beside them. Building near them is permitted but costed in distance. | R2 L215 (SOURCED, the order's own text) | REQ-11 (layout) **A**: a mechanism for the gap between the warm interior and the instruments. Row 12 and CF-3 **S**. List (a) **A**. | (1) The protected ring keeps power lines away from receivers. (2) Whoever tends the instruments crosses the ring, away from the warm interior and its charge. (3) The tenders' time in the cold is set by the protection, not by anyone's choice: authorless (`02` §3.2). *Any legal form waits for the DCI (brief §4 item 12); only the capability cost is written.* |

### Pick #66 — SvalSat (real-world), Platåberget

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 217 | **STRENGTH** | **Latitude is a capability.** At ~78° the station sees every polar-orbiting satellite above ~500 km on every revolution (14 of 14 orbits), which no lower-latitude station can do. Adjusted: `DR-147` item 2(a) puts the early node at Kunlun partly for "positioning for radio and other communications". The pick gives one real basis such positioning can rest on: a high-latitude site sees every pass of a polar orbit. Whether Kunlun's orbital contacts are in such orbits is not written. The site's physics is Step 3's (entry 7 L2102 already asks Step 3 what "positioning for radio" rested on). | R1 L325 (SOURCED) | `DR-147` item 2(a) **A**: a candidate, for Step 3 to verify. Rows 14, 28 **S**. List (f) **A**: a strength that is not a cost. | (1) A capability tied to latitude belongs to very few sites. (2) Many agencies route their satellites to it (R1 L329). (3) The station grows by others' demand: ~6 antennas in 2004, over 100 by 2021–22, and an expansion approved in 2026 (R1 L330, L339). Adjusted: a relay at a uniquely placed site is pulled to grow by its users, not by itself. Numbers at Kunlun's height are unwritten. |
| 218 | **DEFICIT** | **One external line carries everything.** Two subsea fiber cables were built because of the station's customers, and they also gave the town cheap internet. In 2022 one failed at ~2,700 m depth, and redundancy came back after 11 days. Adjusted: Kunlun's only road is Hwy 37 (rows 29–30). This supports row 30 (provisional): the station's needs make one line that everyone depends on. | R1 L337 | Row 30 **S** (provisional). Row 44: inflow still unwritten. | (1) The station's line became the town's line (R1 L337). (2) Its cut is felt by everyone at once. (3) The cure is a second line. Adjusted: no second road is written for Kunlun (row 30). |
| 219 | **STANDING COST** | **A reserve beside the supply, and a carry-out rule.** Power comes from the town's plant, with a UPS and a standby generator that can run the facility for two weeks. It can go a week or two without fresh water or waste removal. "Everything brought up must be removed after use." Operations engineers work rotating shifts with 24-hour duty periods, so up to 25 staff are at the station on a normal day. Adjusted: **(i)** a reserve held in the city beside the external supply (rows 7–8, 56); the reserve's span is the city's real margin. **(ii)** At Kunlun nothing leaves the surface by itself (row 1's other face, accumulation), so removal is deliberate work. | R1 L335–336; R2 L309 (UNVERIFIED for "up to 25") | Rows 7–8 **S**. Row 56 **N** (with CV-203). Q-3 **S**: removal is the other face of keeping. Row 18 **S** (rotation; CV-202). | (1) A site that keeps everything must carry out what it brings. (2) Removal is a standing task. (3) At Kunlun the deposit to be cleared (row 11) and the waste to be carried out are one category: what comes up stays unless someone takes it away, down the one road (row 30). |
| 220 | **GRUDGING TOLERANCE** | **Two findings, one of which moves out of the frame.** **(i)** Expansion is permitted under conditions: work on vegetated ground only when it is frozen and snow-covered, with restoration within a year; no fences except for safety; red obstacle lights; outdoor light limited, and "purposeless light pollution" avoided. The council approved it 11 to 2, for jobs over heritage and fragile ground. **Does not apply here as a cost:** no admitted line gives Kunlun vegetated ground, and its ground never thaws on the monthly means. The pick's protected object has no counterpart at Kunlun. **(ii)** Foreign residents need no visa, but local services were deliberately limited to discourage migration, leaving an informal zone of unequal housing and work and low participation. That is a knowingly chosen harm, which `02` §3.3 sends to politics, not to the shadow (L418–420). | R1 L339; R2 L311 (SOURCED), L323 (SOURCED, abstract) | (i) "does not apply" entry. (ii) Row 19 **N**: Kunlun's resident outside the function is a shadow only while nobody chooses to leave her unprovided. Once someone chooses, it moves to Phase 7. | For (ii): (1) limited provision; (2) longer stays than planned and low participation (R2 L323). (3) Adjusted: the same outcome reached without anyone choosing it is row 19's shadow; reached by choice, it is policy. Stage B should keep the two apart. |

*Bears on the reserved question and on places closed to a category of people (no answer written).* Burial: in the research's popular sources, coffin burial stopped because permafrost preserved bodies, and urn burial is allowed for residents. There is no old-people's home, and the very ill and elderly move to the mainland (R1 L361, UNVERIFIED). "Dying is illegal" is called a myth (R2 L312, UNVERIFIED). There is a torchlight procession from the church to the cemetery on All Saints' Day (R2 L340). The hospital has no planned births (R2 L320). These bear on `DR-147` item 2(d), `DR-148` items 1–2, `DR-149`, spine row 50, and, for the closures, row 5 and `DR-148` item 3. They are recorded as pointers for the work reserved until after the DCI (RF-203, RF-205). Nothing is invented.

### Pick #68 — Goonhilly Earth Station (real-world), Goonhilly Downs

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 221 | **STRENGTH** | **A later keeper takes up the instruments for work their builders never planned.** The first operator moved its traffic away and closed most of the site by 2008. Aerial 1's listing prevented its demolition. A new company leased the antennas in 2011 and bought the site in 2014, refurbished two dishes as the first commercial deep-space antennas (2021), and supported a Moon landing (2024). Adjusted: brief §4 item 5 says newcomers take up a station's research, equipment and records, never a continuous heritage (row 20). The pick is a real case of that doctrine, with the purpose changed (TV relay to deep space). **Divergence stated:** a small presence of the old operator stayed (R1 L424); at Kunlun nobody stayed (row 21). | R1 L414, L418, L424; R2 L398 | Row 20 **S**. Row 13 **A**: the city's ranking need not follow the site's first use. | (1) The instrument outlives its institution. (2) The later keeper uses it for its own ends. (3) Adjusted: the early node was set up for communications (`DR-147` item 2(a)), yet the city ranks astronomy first (row 13). The pick shows this is ordinary, which takes away one reason to read row 13's divergence as a fault. |
| 222 | **DEFICIT** | **Does not apply here.** The pick's chief deficit is a purpose replaced by a cheaper path: international traffic moved to submarine cables and two smaller dish farms. Kunlun's relay is to orbital structures (row 13), a link no ground line can carry. The pick's other deficit, a station that never made a village (engineers lodged in hotels for weeks), does not apply either: Kunlun's crew is its resident population (row 33). | R1 L441; R2 L393, L397–398 | "does not apply" entry. | — |
| 223 | **STANDING COST** | **A reserve, and the instruments' own supplies from away.** Power comes from the national grid, with batteries for 20 minutes and then two 1 MW bio-diesel generators. In 1962, liquid helium and nitrogen came by train to the nearest station. Adjusted: **(i)** the reserve layer (CV-203). **(ii)** What must come into Kunlun includes the instruments' consumables, not only the residents' charge. The inflow is unwritten (rows 32, 44). | R1 L422; R2 L397 | Row 44 **A**: a category of inflow. Row 56 **N** (with CV-203). | (1) Instruments consume supplies from outside. (2) At Kunlun these come along one road (row 30, provisional). (3) The dark observing season is already the costliest (CF-2), and the instruments' supplies peak with their use, so the season's cost compounds. *Step 3 is inference.* |
| 224 | **GRUDGING TOLERANCE** | **Does not apply here.** The site opens to the public only at special events. Kunlun is closed to humans by physics (row 5) and by a protective ban (`DR-148` item 3), so this tolerance has nothing to act on. | R2 L399; R1 L423 | "does not apply" entry. | — |

### Pick #69 — Pleumeur-Bodou Radôme (real-world)

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 225 | **STRENGTH** | **An instrument still does national-scale work decades after its institution closed.** The station closed in phases to 2003. Volunteers restored its 13 m dish from 2007. In January 2026 the dish was selected among 34 stations outside the deep space network to record Doppler on Orion during Artemis II, and it did so in April 2026. Adjusted: a retired instrument in volunteer hands is still a working instrument (CV-204). | R1 L499, L510; R2 L492 | Row 20 **S**. Row 59's capacity half **A**: a Step 3.6 candidate (HF-206). | (1) The institution leaves. (2) Volunteers restore the instrument. (3) It re-enters national work on their initiative (R2 L492). Adjusted: at Kunlun, a resident outside the function (row 19) could bring an instrument back into the function's work, so the free share feeds the function. |
| 226 | **DEFICIT** | **The staffing is decided away from the place.** The operator announced the closure in 1999, which provoked "strong social movements" in the district. Later, the next employer's job cuts drew this protest: "The jobs here are not figures to be corrected on a spreadsheet." Adjusted: the decline is an earlier-state comparison, and no such comparison runs inside a pass (brief §4 item 10), so it does not carry over. What carries over is the structure: an authority away from the station decides its staffing. On Kunlun's lines no author is written for anything the city keeps (row 47). The pick does not fill that silence. It adds a question. | R1 L499; R2 L495 (SOURCED, translated) | Row 47 **A**: a question (Q-206), not a finding. | Silent past the first order for Kunlun. |
| 227 | **STANDING COST** | **A structure with no resting state.** The dome stands only on internal air pressure (~4 mbar), supplied without a break by an "oversized" blower that corrected for wind. The first temporary radome tore in a storm a month after it was fitted. Its 6 t of paint is renewed every five years (a campaign ran in 2025). A maser needed liquid helium every 8 hours, and a 32 m antenna drew 480 kVA from a 20,000 V supply backed by three 1,500 kVA generators. Adjusted: this is the plainest real comparable for the named axis's second half (row 64): "everything that must keep running, cost". At Kunlun's wind minimum (row 7), a pressure-held enclosure's burden would shift from resisting wind to keeping the air in (inference). The ambient cold does not reach the helium's temperature, so whether Kunlun's cold lowers that cost is physics not in the research (REQ-205). | R1 L495–496, L499, L507; R2 L483 (UNVERIFIED for the blower) | Row 9 **S**. Row 64 **S** (second half). List (e) **A**. | (1) The blower must run every hour. (2) If it stops, the dome falls ("stands only on internal air pressure", R2 L483). (3) That failure is a collapse, not a lapse. One instrument can carry both of row 54's failure modes: its enclosure collapses at once, while its record lapses afterward (rows 54–55). |
| 228 | **GRUDGING TOLERANCE** | **Volunteers keep the retired dish working.** Retired and active engineers, technicians and teachers founded an association in 2007 to restore it for radio astronomy and moonbounce. One member built a new receiver for ~€1,000. The commune's association forum lists the group beside an amateur astronomy club. Adjusted: the resident outside the function (row 19) who takes up a disused instrument is permitted and unprovided, and pays in her own time and parts. That is `02` §3.2's structure (L412–414). | R1 L510; R2 L502 | Row 19 **A** (content) and row 48 **A** (proposal). Row 41 **S**. Lists (a) and (d) **A**. | (1) The keeper is not booked by anyone. (2) Her work reads as a hobby, a personal choice: `02` §3.2's stronger answer (L413–414). (3) The city's practice may be renewed where nobody books it. That **N** row 40 ("what renews it is not in it, or is not written"): it may be in it, unwritten, in the free share. |

*G7 (this unit) by quadrant:*
- STRENGTH: 201, 205, 209, 213 (part conditional), 217, 221, 225.
- DEFICIT: 202, 206, 210, 214, 218, 226; 222 does not apply.
- STANDING COST: 203, 207, 211, 215, 219, 223, 227.
- GRUDGING TOLERANCE: 204 (conditional), 208 (conditional), 216, 220 (ii), 228; 212 silent; 220 (i) and 224 do not apply.

---

## Convergence inside this unit

*Connection is checked from the research, not assumed (runbook L2620). Shared roots found:*
- **The deep space network:** #64, #65a and #65b, with the Honeysuckle and Fresnedillas stations inside them (R1 L119, L130, L253).
- **One operator:** #63 and #64 (R1 L25, L123).
- **One regulator:** #63 and #64, for radio zones (R1 L143; R2 L28).
- **One 1961 agreement:** #68 and #69, for their 1962 role (R1 L496).
- **One event:** #63 and #64 share Apollo 11 (R1 L31).

| # | Practice, and its shared reason | Places and lines | Connection checked | Counts as |
|--:|---|---|---|---|
| CV-201 | **Sites chosen for radio quiet and stable ground**, because reception needs quiet and a steady base. | Parkes (R1 L33); the network (R1 L122, L219, L247); Goonhilly (R1 L417); Pleumeur-Bodou (R1 L496). SvalSat was sited for latitude (R1 L325), a different reason, so it is left out. | The network's three sites: one root. The 1962 pair: separate siting bodies under one 1961 program, counted once to be safe. | **3 independent** (Parkes; the network; the 1962 pair). Bears on row 2 and `DR-147` item 2(a). |
| CV-202 | **Continuous contact kept by rotation, with the night reduced to a watcher or an on-call few**, because the link must hold through the night. | The network: a lone night monitor and monthly rotation (R1 L134); 24/7 under a shift supervisor (R1 L224); an overnight on-call team (R1 L252). Parkes: out-of-hours support (R2 L24). SvalSat: 24-hour duty periods in rotation (R1 L335; R2 L309). | Parkes and the network share an operator (R1 L123). SvalSat's operator is unconnected (R1 L329). | **2 independent.** Bears on rows 10, 18; RF-13. |
| CV-203 | **A reserve power layer beyond the external supply**, because contact must not lapse when the supply fails. | Parkes in 1969: standby batteries on the receivers, hand-cranking drills (R1 L32). The network: its own plant and backup generators (R1 L129, L139). SvalSat: UPS plus a two-week generator (R1 L336). Goonhilly: 20-minute batteries and two 1 MW generators (R1 L422). Pleumeur-Bodou: three 1,500 kVA generators (R1 L499). | Parkes's 1969 receivers were the same agency's equipment as the network's: counted with it. The 1962 pair counted once. | **3 independent** (the network with Parkes in 1969; SvalSat; the 1962 pair). Bears on rows 7, 8, 56. |
| CV-204 | **An instrument outlives the institution that built it, and others take it up for new work**, because it still works after its first user no longer needs it. | The network: retired dishes given to schools (R1 L231, L260), and a dish moved between stations and later kept as a monument (R1 L125, L130). Goonhilly: dishes refurbished by a new company (R1 L424; R2 L398). Pleumeur-Bodou: a dish restored by volunteers (R1 L510; R2 L492). | The 1962 pair share their origin, but their reuse came separately: a company in 2011 and volunteers in 2007, by different keepers. No diffusion is shown. | **3 for the reuse practice, 2 if the shared origin counts**, flagged (Q-202). Bears on row 20 and brief §4 item 5 (equipment taken up, never a tradition), and row 59's capacity half. |
| CV-205 | **A practice offshoot founded beside the station by its own experts**, because their practice continues outside the institution. | Parkes: an amateur astronomy society founded in 2002 at the observatory's visitors center, its founders including the observatory's operations scientist (R2 L43). Pleumeur-Bodou: the volunteer radio observatory founded by retired and active engineers and technicians (R1 L510). | Different operators and decades; no connection found. | **2 independent.** Bears on rows 19, 59; list (d). |
| CV-206 | **The station's own social footprint is thin, while the surrounding place's civic life is dense and volunteer-run**, because a small crew sits in a larger town. | Parkes (R2 L21); Robledo (R2 L206, L253); Goonhilly (R2 L393); Longyearbyen (R2 L306); Pleumeur-Bodou (R2 L476); the rounds' own cross-cutting note (R2 L557). | Independent towns. Robledo is the network's only entry. | **5 independent.** Bears on rows 19, 48. **Divergence stated:** Kunlun has no town apart from the city, so the "surrounding life" is the free share's. |
| CV-207 | **The canteen as the one all-staff room of a remote workplace**, because everyone is fed in one place. | Honeysuckle: the canteen was "the only room large enough to hold all staff" (R2 L130), and the network's complex had a cafeteria by 1970 (R1 L129). Longyearbyen's company town: residents ate at the company canteen, and the first restaurant opened in 1979 (R2 L331). | The network: one root. A mining company town: unconnected. | **2 independent.** Adjusted: robots do not eat; the necessity every resident must go to is warmth and charge (row 8). So the common room's counterpart is where rest is taken warm: a Phase 4 / Phase 7 question (HF-209), not a finding. |
| CV-208 | *Not convergence:* **radio protection that fences the surroundings.** | Madrid (R2 L215); the regulator's zones for Tidbinbilla and Parkes (R1 L143; R2 L28); Pleumeur-Bodou (general law only, R1 L504). | Parkes and Tidbinbilla share a regulator; Tidbinbilla and Madrid share the network. That is one chain. The Pleumeur-Bodou case was not confirmed locally. | **1 root:** no independent weight. Recorded so Stage B does not count it three times. |
| CV-209 | *Not convergence:* **the public face kept apart from the station.** | Goldstone (R1 L230); Goonhilly (R2 L399); Madrid's center closed (R1 L259); Tidbinbilla limited (R2 L122). | The reasons differ: a security lease, private ownership, unstated. | **Not the same reason:** no count. |
| CV-210 | **Anniversaries of first contact as the stations' civic calendar, held by decade, not by year.** | Parkes (R1 L71; R2 L27); Tidbinbilla (R2 L155); Goldstone (R2 L211); Goonhilly and Pleumeur-Bodou (R1 L432, L507). | The Apollo anniversaries share one event root. The 1962 pair counted once. | **3 independent** for station-founding anniversaries (Parkes; the network; the 1962 pair). **Reserved:** holidays wait (RF-201). |

---

## What the unit could move in the spine

*A proposal for Stage B. Nothing here rewrites the spine.*

- **(a) Grudging tolerance (row 42, the thinnest quadrant).** The unit adds 208 (unbooked work on the margin of a booked instrument), 216 (the protection ring the tenders cross) and 228 (the volunteer keeper of a disused instrument). 204 is added conditionally. **Row 41's agreement gains a fourth instance** (208). **Row 19 narrows** (220 (ii)): it stays a shadow only while nobody chooses it. **Row 12 stands,** with a mechanism for its distance (216). **Row 27** ("silent at names-only") would no longer be silent for this unit's picks.
- **(b) CF-4 and row 13.** The research gives a real way a facility books its service. The far user pays everything, and the local party operates and gives land and rights (R1 L123, L160, L272). Agreements run for fixed renewable terms (R1 L246). Under `DR-147` item 1 the question moves from "no mandate" to **which work §22's 26.2% covers**. 208 shows what follows if the relay is the booked part (REQ-203). 221 removes one reason to read row 13's divergence as a fault.
- **(c) The supply's address (row 56).** **NARROWS:** "in the parent, with a reserve held in the city" (CV-203; 206, 219, 223). The reserve's span becomes the city's measurable margin (two weeks at SvalSat, R1 L336). 206's third order adds that a holder of a reserve becomes its neighbors' refuge. Step 3 still has to find the source (REQ-5, carried).
- **(d) Rows 21, 25, 59 and 61: how a practice forms with no teaching institution.**
  - The real practice is formed **on the job, by pairing**: certification is trained on the job, and a new controller works paired until signed off (R1 L134–135). **It also forms in offshoots** (CV-205) and **on retired instruments** (CV-204).
  - This **SUPPORTS row 25's reading** that the remedy is not a school, and **NARROWS row 61:** the remedy lives in the trade, except for the founding generation, who had nobody to pair with (row 21).
  - **Third order:** pairing passes on what the first generation relearned, errors included. It is the mechanism for row 21's characteristic failure, "a technique misread from a record and repeated faithfully".
- **(e) Rows 9 and 26: the cost of precision instruments in an extreme place.** **Both** a named trade and a distributed duty. Named: upkeep trades in job ads (R1 L36, L224) and a site leader (R2 L24). Distributed: every controller must be able to climb antennas to 40 m (R1 L135). Major works are rare, heavy and long: ~11 months (R1 L142), October to July (R1 L252), the 2010 rebuild (R2 L212). Adjusted, the instruments get a second working season (215).
- **(f) The shape (rows 51–52).** Reading W withholds the picks and is unchanged. On F, this unit adds:
  - STRENGTH: two new entries, 217 (a positional capability) and 221 (the reuse of inherited instruments). 205 counts once with G3.
  - STANDING COST: the held reserve (219, 223), the enclosure that must keep running (227) and the rotation (207, a narrowing of row 18 rather than a new row).
  - GRUDGING TOLERANCE: up to three entries (208, 216, 228).
  - **Likely result:** F stays cost-dominant, but grudging tolerance is no longer the thinnest quadrant. Per runbook L2556–2559, the shape is a property of the input set, so Stage B must report it with this unit's entries shown separately.
- **(g) Shared roots.** As listed at the head of the convergence section. G7 findings that restate the relay (205; 207 in part) count once with G3 (rows 14, 18).
- **Rows 24–27.**
  - **Row 24:** this unit adds a positional strength (205, 217).
  - **Row 25:** NARROWED as in (d).
  - **Row 26:** this unit's picks do not carry the "under authority" note (it belongs to other picks). Their analog, a far payer with a local operator on renewable terms (R1 L123, L246, L272), reads as a **standing cost** (an agreement to keep up), which bears on Q-9 as evidence only.
  - **Row 27:** no longer silent (see (a)).
- **The named axis (row 64).** The second half is **SUPPORTED** strongly (207, 219, 227): structures and links that exist only while something keeps running. The first half ("the cold keeps what lies still for nothing") gets **no support from this unit's research** beyond the siting quiet (CV-201) and one pointer on the reserved question (RF-203). It **stands as it is.**
- **Deficit addresses (rows 56–61).**
  - **Row 56:** NARROWED, as in (c).
  - **Row 58:** SUPPORTED (210 (i)): a real station's public face stands in another town.
  - **Row 59:** its capacity half gains Step 3.6 candidates (225, 228; CV-204, CV-205).
  - **Row 61:** NARROWED, as in (d).
  - **Rows 57 and 60:** the unit is silent.
- **`DR-147` item 2(a), the early node's "positioning for radio".** Candidate bases for Step 3 to test against the physics: quiet, low wind and a stable base (CV-201, 201), and a high-latitude view of polar orbits (217). They are never a real station's history transplanted.

---

## Cautions

- **Transcriptions (not carried):**
  - "Follow the Sun" as written: Kunlun has no sun to follow for ~264 days (207 states the divergence).
  - A town branded by its dish, with a sports club name, a bank note and a film (R1 L28, L49, L57).
  - The pressure-held dome itself: 227 uses it as a comparable only; **no dome is written for Kunlun**.
  - The alcohol quota and the shoes-off custom (R1 L359; R2 L334). Their causes, mining-era rationing and coal soot, are absent at Kunlun.
  - The district's identity as a repeated "first signal" place built on unconnected firsts (R1 L440). Applied to Kunlun's early node, that claim would be **CF-6's failure**, a lineage claimed from an earlier use (row 21; RF-14). The early node is a relation in time, never a tradition (brief §4 item 5).
- **Vivid details that do not follow (cut):**
  - Units painting insignia on boulders (R2 L226).
  - A tame kangaroo and night shifts on tea (R2 L139).
  - The fan-club festival and its gates (R1 L60).
  - Ponies, alpacas and controlled burns on the downs (R1 L426; R2 L402).
  - Fire as a station hazard (R1 L139–141, L256): no admitted line gives fuel at Kunlun.
  - The seed vault on the same plateau as SvalSat (R1 L328). The research gives no reason for the co-location, and Kunlun's archive is canon on its own lines (row 13).
  - SvalSat's light-pollution limit (R2 L311), whose reason is not given. Light discipline at an observing city would have to be earned from Kunlun's own physics, not taken from this rule.
  - Grout poured at night (R2 L212), reason not given.
- **Sensitive histories (as the rounds report them; none used):**
  - Foreign residents' limited rights at Longyearbyen (R2 L323), used only as a method boundary in 220 (ii).
  - The post-war migrant camp (R2 L33).
  - Indigenous country, names and gatherings (R1 L26, L45, L66, L125, L149; R2 L39, L142).
  - The treaty's dual-use dispute (R1 L338).
  - Industrial disputes and job cuts (R1 L499; R2 L140, L495). Their politics is for Phase 7, after the DCI.
  - An orchard expropriated for an Apollo station (R1 L253).
  - Avalanche and polar bear deaths (R1 L341).
- **UNVERIFIED facts a contribution leans on:**
  - Local staff remain first contact (R1 L35; 203).
  - The ~11-month outage (R1 L142; 205).
  - The 1982 bearing loss (R1 L220; 209).
  - The upkeep trades and the 24/7 program (R1 L224; 211).
  - Union continuity since 1972 (R2 L209; 210).
  - "Up to 25" staff on a normal day (R2 L309; 219).
  - The notification-zone radii (R2 L28; 204).
  - The blower (R2 L483; 227).
  - Every burial line (R1 L361; R2 L312; RF-203).
- **The unit is silent on altitude.** No pick is a high-altitude site: 550 m (R1 L122), ~900 m (R1 L219), a town at 901 m (R1 L249), 400–500 m (R1 L328). So it offers nothing on row 3, CF-7, or the early humans' altitude constraint (`DR-147` items 2(c) and L2101). **A null from an available generator is data** (`02` L589–590).
- **A coincidence that carries no weight:** two picks stand in the same real-world nation as one of the early collaborating stocks. Picks are judged on structural parallel, **never on a shared nation** (spine L186), and the stocks are ancestry only (`DR-148` item 3). Nothing in this file rests on the coincidence (RF-207).
- **WANTED documents that would change a contribution** (from the rounds' own lists):
  - The SvalSat expansion assessment and application (R1 L584; R2 L562): on-site staff figures, which would change 219.
  - The union local's agreement (R2 L572): shift terms (211).
  - The Honeysuckle "Last Days" pages (R2 L561): whether crews moved with instruments outside the one network root (210, 214).
  - The valley oral history (R2 L560): how a station's arrival read to its neighbors (206).
  - The regulator's notification-zone document (R2 L571): exact radii (204).
  - The heritage listing of Aerial 1 (R1 L583): why it was kept (221).

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Grudging tolerance grows (208, 216, 228; 204 conditional). Row 41 gains a fourth instance. Row 19 is narrowed by the policy/shadow line (220 (ii)). Re-count the shape (rows 51–52) with this unit's G7 entries shown separately and their inputs named (runbook L2556–2559). | 204, 208, 216, 220, 228 |
| HF-202 | **Step 2 amendment** | Row 18, RF-13 and REQ-9 narrowed: the relay's night is kept by one watcher in rotation (or handed to another node, if any). Row 10 supported. | 207, 219; CV-202 |
| HF-203 | **Step 2 amendment** | Row 56's address narrowed: in the parent, with a reserve held in the city. | 206, 219, 223; CV-203 |
| HF-204 | **Step 2 amendment** | Rows 25 and 61: practice formed on the job by pairing. The remedy lives in the trade, except for the founding generation. Row 21's characteristic failure is passed on faithfully by pairing. | 207; CV-204, CV-205 |
| HF-205 | **Step 2 amendment** | CF-4 and row 13 re-read with §22 at its source: which work the 26.2% books. The margin mechanism (208) is held until then. | 208; REQ-203 |
| HF-206 | **Step 3** | The Unrecognized Instrument (3.6): the free share's keeper of a disused instrument; retired instruments as the place a practice re-forms; on-job pairing as the city's own answer to row 59. | 225, 228; CV-204, CV-205 |
| HF-207 | **Step 3** | Physics: what "positioning for radio" rested on (quiet, wind, horizon, a high-latitude view of polar orbits; entry 7 L2102); ice as an instrument's foundation; the cryogenic load at the ambient cold; pressure-held enclosures at a wind minimum. | 201, 217, 227; REQ-205 |
| HF-208 | **Step 3** | Supply research (row 56, REQ-5), using real reserve spans as comparables (two weeks; 20 minutes, then generators). | 219, 223 |
| HF-209 | **Phase 4** | The one room everyone must go to (the canteen's counterpart is warm rest). The resident who keeps the watch rests out of step. Where the tenders cross the protection ring. | 207, 216; CV-207 |
| HF-210 | **Phase 7** | Who keeps the night watch and what it is owed in warmth and charge. The protection ring as a rule. Who decides the function's staffing (row 47). The relay's stopping is heard at once at its far end, the catalog's stopping by nobody (row 17), so the two trades have unequal standing (R2 L140 is the real case of a handover used as leverage). Law waits for the DCI. | 205, 207, 216, 226; RF-208 |
| HF-211 | **Phase 5** | The public face stands outside the city, so contact with humans happens elsewhere (row 58). The one road as everyone's line (row 30). The way in through the airport waypoint and the neighbor (row 32). | 210, 213, 218 |
| HF-212 | **Phase 6** | The instrument that outlives its institution; tools and records older than the city; avoiding the "first signal place" lineage claim (CF-6). | 209, 221, 225; Cautions |
| HF-213 | **Phase 2** | The inverted year gains a second working season: observing in the dark, works in the light, least-cold months. | 215; CF-2 |

---

## Reserved findings (RF), requests (REQ) and questions (Q)

### Reserved findings

- **RF-201 — Station anniversaries are held by decade, not by year** (CV-210; R1 L71; R2 L27, L155, L211; R1 L432, L507). Faith and holidays wait (brief §4 item 12; `DR-140`). **Not adopted.**
- **RF-202 — The sun's return and the dark's start as public events** at the polar town: a festival when the sun first reaches it, and another marking the dark season (R1 L348, L350; R2 L339). This bears on CF-2's both-are-true reading. At Kunlun the light's return (~Aug 26, row 57) ends the costliest season and also the observing season. **Holidays wait; not adopted.**
- **RF-203 — Burial and cold-preserved bodies** (R1 L361; R2 L312, L340; all popular sources or UNVERIFIED except L340). This bears on `DR-147` item 2(d), `DR-148` item 2, `DR-149`, spine row 50, and the axis's first half (row 64, "what lies still is kept"). **A pointer for the work reserved until after the DCI; no mechanism, rite, layout or monument is written.**
- **RF-204 — In this unit's research, station monuments commemorate instruments and sites of work:** a retired dish "kept as a monument" (R1 L125); a new monument at a closed station's site in 2019 (R2 L151); heritage-registered footings (R1 L130). Memorials to people are the towns' (R2 L36, L429). This bears on `DR-148` item 1 and `DR-149`. **A pointer only; never an answer.**
- **RF-205 — Places closed to a category of people, split by whom the closure protects:**
  - the excluded: no planned births, with care sent to where it exists (R2 L320; R1 L361, UNVERIFIED);
  - the place's own life: islands closed to landing to protect seabirds (R2 L489);
  - security: a station inside an Army post (R1 L235).

  This bears on row 5, row 58 and `DR-148` item 3, where Kunlun's ban is a safety measure for the excluded, not a memorial or a punishment. **A pointer only; no design.**
- **RF-206 — Decline and revival arcs at every site** (R1 L578; R2 L495). These are earlier-state comparisons and do not run in-run (brief §4 item 10). **Not adopted.**
- **RF-207 — The real-world nation shared by two picks and one early collaborating stock** carries no weight (spine L186; `DR-148` item 3). **Not used.**
- **RF-208 — Crews organize as unions and use the handover as leverage** (R2 L140, L209; R1 L224). This is politics and waits for the DCI (brief §4 item 12). Its capability core is handed to Phase 7 (HF-210). **Not adopted.**

### Requests

- **REQ-201 — What Kunlun's observatory observes: radio, light, or both.** *Holds back:* 204, the relay-and-observing conflict, and whether 216's protection ring is about reception. *Did instead:* wrote 204 as conditional. *Sensitivity:* moderate.
- **REQ-202 — Whether Kunlun's relay to orbital structures is one node of several or the only one.** *Holds back:* 205's third order, 207's "follow the clock", and 214. *Sensitivity:* moderate to high.
- **REQ-203 — `16` §22 at its source:** which work the 26.2% mandated covers (carries `DR-147` item 1 and back-check REQ-7). *Holds back:* 208, HF-205. *Sensitivity:* high.
- **REQ-204 — The WANTED documents listed under Cautions** (R1 L580–591; R2 L559–572), in particular the SvalSat assessment (219), the union agreement (211) and the "Last Days" pages (210, 214). *Sensitivity:* low to moderate.
- **REQ-205 — Step 3 physics for 201, 217 and 227:** ice as a foundation for loads; a high-latitude view of orbital passes at Kunlun's site; the cryogenic load at ambient −54 °C; a pressure-held enclosure at a wind minimum. *Sensitivity:* moderate.
- **REQ-206 — To the orchestrator: the graph hook** fired on every Read in this unit. It was disregarded under `DR-145` item 2, with `DR-6`. Recorded so the carve-out stays visible.

### Questions for the developer

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-201 — Is pick #65 profiled as two picks (Goldstone; Robledo de Chavela)?** **Recommended answer:** yes. The rounds report it as two (R1 L214), and LAW 0-R treats a pick with a sub-part as at least two. Their network role still counts once (CV notes).
- **Q-202 — Does CV-204 (instruments taken up by later keepers) count Goonhilly and Pleumeur-Bodou as independent?** **Recommended answer:** count them once for their 1962 role and separately for the reuse, which came from different keepers in different decades. Say so, and let Stage B settle it across units.
- **Q-203 — May 208 (the unbooked work on the margin of a booked instrument) be written before §22 is read at its source?** **Recommended answer:** no. Hold it as a conditional candidate, and write nothing about which work is mandated until REQ-203 is answered (`DR-147` item 1 requires the read).
- **Q-204 — Does the on-the-job pairing pattern (R1 L134–135) move row 61 out of the deficits?** **Recommended answer:** narrow row 61 to "the remedy lives in the trade, except for the founding generation" (provisional). Row 25's reading stands.
- **Q-205 — Is the pressure-held dome an admissible comparable for the axis's second half, and for one instrument carrying both collapse and lapse (rows 54–55)?** **Recommended answer:** yes, as a real-world comparable only. No dome or enclosure is written for Kunlun from it.
- **Q-206 — Who decides the staffing of Kunlun's function (row 47)?** **Recommended answer:** leave the silence standing. The pick (R2 L495) shows the question, not an answer. Phase 7, after the DCI.
- **Q-207 — May the early humans' deaths from lack of supplies (`DR-147` item 2(c)) be tied to a reserve the city holds (206)?** **Recommended answer:** no, not in-run. Record it as a pointer only. The histories wait (`DR-16`), and no mechanism is invented. The ruling's own consequence line already gives the ban, not the reserve, a history behind it (entry 7 L2101).

---

## PROOF blocks

*Note: entry 6's block is placed first because its middle positional line carries an ethnic term that may count as a forbidden name. Its EXEMPT line follows it, so nothing comes after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K12_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 572
L1: # Kunlun_K12 — Inspiration place research, Round 2
LMID: | 20 | Barstow BNSF rail yard workers community Harvey Girls history Barstow population Hispanic share churches town identity decline Route 66 bypass | partly |
LLAST: - IBEW Local 543 collective agreement with Peraton for the DSN (543.dobettertech.com) — connection refused; Goldstone shift and staffing terms.
QUOTE: **How the dome stays up (K7/R):** the envelope stands only on internal air pressure; originally an "oversized" electric blower supplied air continuously and corrected for wind pressure (UNVERIFIED, Structurae snippet).
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: Connection must be checked, not assumed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 106-124,240-309,357-424,571-636
LINES: 223
L1: # 2. The generator stack
LMID: A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and
LLAST: 
QUOTE: **Ask:** what can a person do here that nobody forbids and everybody pays for?

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **What lies outside the held work is permitted, unprovided, and paid in stopping and waiting.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K12.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K12`: Kunlun, candidate list (deep-space and satellite ground stations)
LMID: - **#63** Parkes Observatory ("The Dish") // claim to test: A radio dish that relayed the 1969 Moon-landing TV, and a town whose identity grew around it (K8, K3). // care: none
LLAST: - **#69** Pleumeur-Bodou Radôme // claim to test: The receiving antenna for early satellite TV, now a museum and planetarium park (K8, K9). // care: none
QUOTE: One of three stations that hand spacecraft contact around the globe every day (K7).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K12_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 591
L1: # Kunlun_K12 — Inspiration place research, Round 1
LMID: | 16 | Goldstone Apple Valley Radio Telescope GAVRT Lewis Center for Educational Research students DSS-12 history program | useful |
LLAST: - Robertson, P. (2012) arXiv 1210.0987 — read in part (site, construction, opening).
QUOTE: Needing radio quiet put the station in an empty valley; being empty meant it had to become **self-sufficient** (own power, water, sewage, cafeteria, sleeping quarters by 1970), which in turn made it the valley's **refuge and water source in fire** (2003, offered again 2018).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).