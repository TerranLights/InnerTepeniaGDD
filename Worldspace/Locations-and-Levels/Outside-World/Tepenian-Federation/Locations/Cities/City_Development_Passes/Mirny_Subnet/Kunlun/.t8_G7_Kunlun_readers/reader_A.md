# Reader A — Kunlun ULM Step 2 amendment, Stage A: G7 profile of research unit `Kunlun`

## 0 · Reading log
- Output file created first, with Write. Brief read in full.
- List file read with Read: 7 entries (agrees with the brief); its line 8 is the display's phantom blank.
- Entry 1 (runbook, 2540-2568 then 2614-2624): read, one Read per span. 29 + 11 = 40 lines. First line "# Step 2 — Build the spine"; middle (20th of the set = L2559) "   > other quarantined them. **Never report a shape"; last (L2624) "it.**". Positional lines checked with `sed -n`.
- Entry 2 (generators file, 106-124, 240-309, 357-424, 571-636): read, one Read per span. 19 + 70 + 68 + 66 = 223 lines. First line "# 2. The generator stack"; middle (112th of the set = L379) "A location's function is what it is *for*."; last (L636) blank (checked with `sed -n '636p' | cat -A`: `$` only).
- Entry 3 (spine, whole): read in two Reads (1-385, 386-end). `wc -l` gives 762; the Read display's line 763 is the phantom. First line "# Kunlun — ULM Step 2: the spine"; middle ((762+1)//2 = L381) "     conditions their work needs.** On the cost-dominant"; last (L762) "| SP-24 | **The EXEMPT mark". Self-correction: my first log line here named L382 as middle and L763 as last, before the count; corrected from `wc -l` and `sed -n`.
- Entry 4 (unit input, whole): read. `wc -l` gives 9 (display line 10 is the phantom). First line "# Research unit `Kunlun`: Kunlun (Mirny"; middle (L5) blank; last (L9) "- Massachusetts Institute of Technology (MIT)". The file carries each pick's tier and the developer's note, and no separate "claim to test" field (see Canon opened).
- Entry 5 (R1, whole): read in two Reads (1-251, 252-end). `wc -l` gives 454 (display line 455 is the phantom). First line "# Kunlun: Inspiration place research, Round 1"; middle (L227) "- **A Hua He Inoa** ("calling forth a name")"; last (L454) the round's closing spelling-check line (its first words carry a forbidden name; copied only in the PROOF block, which is marked EXEMPT). Self-correction: my first log line named L228 as middle, before the count.
- Entry 6 (R2, whole): read in two Reads (1-215, 216-end). `wc -l` gives 320. First line "# Kunlun: Inspiration place research, Round 2"; middle (L160) "- **Kitt Peak summit life after the 2022 fire**"; last (L320) the round's closing spelling-check line (same treatment as entry 5's).
- Entry 7 (rulings, 2095-2121): read, one Read. 27 lines. First line "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (L2108) "| | |"; last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS".
- No graph-tool hook notice appeared in this reader's tool results. Had one appeared, it would have been disregarded under `DR-145` item 2, with `DR-6`.
- No `grep`, `awk` or search was run on any file. `wc -l` and `sed -n 'Np'` were used only on listed files, inside their admitted ranges, to check counts and positional lines.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun.md` | FULL, 1–9 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R1.md` | FULL, 1–454 | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R2.md` | FULL, 1–320 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Brief and list agree** on all seven entries and spans. **One mismatch with the brief's description, where the list governs what is read:**
  the brief (§0 item 3, §3) says entry 4 gives "each pick's claim to test". As read, entry 4 gives each pick as `place [TIER] // the
  developer's reason note` (entry 4 L4) and no separate claim field. **I treat each pick's note as its claim to test** (Q-5). Entry 4
  also shows the tiers; the brief says readers are not given them. They are not used or judged here.
- **Not opened** (named by listed files, not on this list): the candidate pick list beyond this unit; `16` §22 (`DR-147` item 1 names it;
  REQ-1); the physiology files; the contract, frame and Step 1 files the spine cites; `Cities/unorganized_ideas.md` and the background
  files `DR-147` names; the Founding Register; the city's culture, megasheet and vision files; the symbol files; `Test_Runs/`; the
  memory folder; the graph output.
- **Exposure and quarantine.** Entry 7's lines name the collaborating stocks of the early period. They are read as Kunlun's own rulings
  only, and no demonym is reproduced. The rounds name real places, institutions and people freely, as the picks. No real-world place in
  the rounds is used under a name it shares with a Tepenian location. The real sites' operators and funders (the federal science agency,
  the university consortium, the universities, the state land body, the utility authority) are coordinates of the real places only.
  Nothing about Kunlun's founders, identity or ties is drawn from them (`DR-19`).

**Generators used:** **G7** only, the real-world inspiration generator, at the Step −1 contract's G7 row (`00.1_Step_MINUS-1_Input_Contract.md`
L250, as the spine cites it, spine L88), profiled from this unit's two research rounds under `DR-138` item 2 and `DR-144`/`DR-146`. Every
other generator is read only as the spine states it.

---

## Claims tested

Each pick's "claim to test" is its developer's note, as entry 4 gives it (Q-5).

| # | Pick (entry 4 line) | Claim to test (the note) | What the rounds found | Grounds |
|--:|---|---|---|---|
| 1 | NOIRLab (L6) | "(under authority of the NSF)" | **NARROWED.** It is NSF-funded: "all National Science Foundation-funded ground-based nighttime optical and infrared astronomical research facilities operate together in one organization". But it is managed by a university consortium (AURA) "under a cooperative agreement with NSF". So the authority funds; another body operates. Funding chain: federal agency → nonprofit university consortium → lab. | R1 L25–26, L87 |
| 2 | Kitt Peak / Mauna Kea observatories (L7) | "precision astronomical instrumentation operating in extreme, remote high-altitude environments" | **CONFIRMED for Maunakea, NARROWED for Kitt Peak, name CORRECTED.** Maunakea's summit is ~4,205 m, with a forced three-level system (summit, mid-level acclimatization dormitory, town bases). Kitt Peak is 2,096 m, "much cooler and wetter than the surrounding desert", reached by one road, and called a "remote sky island". The real collective is the **Maunakea Observatories** (one word, as recommended usage). | R1 L140, L145, L153, L204, L208, L211, L219, L235 |
| 3 | CHEXS/CHESS (L8) | "(under authority of the NSF)" | **NARROWED.** CHESS was "funded exclusively by the National Science Foundation since its commissioning in 1980" until April 2019. It then became a multi-partner "partner-funded laboratory". **CHEXS is the NSF-funded part**, on term awards to 2029. MacCHESS (NIH and the state) and MSN-C (the Air Force) are funded by others. | R1 L283, L286–288 |
| 4 | MIT (L9) | `though Kunlun is not a "university" setting` | **NOT SETTLED.** This is a design exclusion, not a testable fact. Both rounds left it to the developer. The rounds show that the non-university parts the note keeps exist at scale: staff outnumber students (17,033 to 11,816), long tenures, off-campus defense and radio labs. | R1 L357, L361, L393; R2 L243 |

---

## G7 by pick and quadrant

Contributions are **proposed for Stage B**, each about Kunlun as the spine states it: a robot-only city at its height, ~4,093 m, astronomy
first, a relay to orbital structures second, the ice-core work and the seed archive kept as a catalog, the outpost's chambers sent out,
Hwy 37 its one road, 148,497 residents, every resident stopping for overnight recharging (frame AS-9, as the spine carries it). The labor
figure is `DR-147` item 1's (§22: 26.2% mandated, 43.6% free; §22 itself is not on this list, REQ-1). **"[inference]"** marks a step of a
third-order chain that goes past the research to a statement about Kunlun. Where the research stops earlier, the chain stops there.

### Pick 1 · NOIRLab (R1 L19–121; R2 L19–91)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|---|---|---|---|---|
| **STRENGTH** | **1 · Base and summit in one place (divergence stated).** Every NOIRLab site is "city base + remote mountain". Remote observing moves work down into the city. Nobody drives up alone ("Use of rental cars to go up to the mountain is not allowed"); a timetabled carry-all runs instead. **This does not hold at Kunlun:** the altitude costs the residents nothing, so the city is its own base and its own summit. It has no commute, no carry-all and no stepped levels. *What it does not notice it is good at:* its keepers live where the instruments stand. | R1 L31, L80; R2 L25 | row 3 SUPPORTS; row 14 ADDS | (1) No base/summit split. (2) A fault and its fixer are near each other at every hour. (3) [inference] The city's own warmth, light and movement stand next to its instruments, which is the root of item 8. |
| | **2 · Observing as a service done on others' behalf (conditional).** Astronomers "now rarely operate or even attend". They submit proposals, and a team of operators collects the data: "someone's whole thesis could depend on if you get it or not". Images leave the summit on a long-haul network. *Adjusted:* Kunlun's observing is work that can be done to someone else's request. **Whether anyone outside the city sends it requests is not written.** The outbound data link restates G3/G5 (row 32, CF-9) and counts once. | R1 L44; R2 L58 | row 14 ADDS (conditional); row 17 NARROWS (conditional); row 32, CF-9 SUPPORTS (counted once) | (1) The observer's night is someone else's result. (2) A missed night is felt at the requester's end (research stops here). (3) [inference] If Kunlun observes to request, row 17's "a lapsed catalog … is noticed by nobody" holds only for the work the city does for itself. |
| **DEFICIT** | **3 · No authority above the work the city ranks first.** On this parallel the lab does not fund itself. Its continuation is decided above it (agency → consortium → lab), and it is exposed to federal budget swings. *Adjusted:* the parallel fits Kunlun's nationally needed work (relay, archive; contract L246 as row 13 carries it). It fails for astronomy, which has no admitted parent need (row 13). | R1 L26, L87 (the 55% cut figure is UNVERIFIED; not leaned on); L95 | (b) NARROWS; row 13 SUPPORTS; CF-4 ADDS | (1) The real lab exists by a funder's continuing decision. (2) At Kunlun, the work the nation asks for is the work with an authority above it. (3) [inference] So on this parallel the city's astronomy can be neither cut from above nor saved from above. Its failure is a lapse, not a cut (CF-4's "lapse, not collapse", by a second route). |
| | **4 · No sun to separate upkeep from observing.** The real work rhythm rests on the sun: day maintenance 8–5, a hard stop at 4 p.m. ("If you don't finish, then you have to dismantle everything you did and come back the next day"), night operations about 5 p.m.–5 a.m. **This does not transfer through ~131 days of polar night** (row 4). There is no day to do the upkeep in, so upkeep and observing compete for the same dark hours. | R1 L44, L88 | row 4 ADDS; CF-2 NARROWS; row 10 SUPPORTS | (1) The real sites separate the two by the sun. (2) Kunlun can separate them only by the clock (row 10) or by the season (item 19). (3) [inference] So in the dark season every hour of repair is an hour of observing given up, and the upkeep trade and the observing trade claim the same hours, a conflict the real sites never had to schedule. |
| **STANDING COST** | **5 · Keeping the instruments is a named trade with its own shop.** A site manager "runs a daily morning communication meeting and oversees 20 staff (maintenance, facility crews, engineers, electricians) 'to have everything ready to do science at night'". The Instrument Shop is "where many fundamental parts and pieces are fabricated and repaired". *Adjusted:* Kunlun's cost of keeping running parts running (row 9) is, on this parallel, **a named, visible trade with a workshop on site.** It is not distributed. Row 8's warmth stays distributed. | R1 L42, L44 | (e) ANSWERS for the instruments; row 9 SUPPORTS; row 26 SUPPORTS (placed as standing cost) | (1) A named trade. (2) Its parts are made or mended near the instruments. (3) [inference] At Kunlun, whose work makes nothing it runs on (row 15), the shop's stock is a supply question (rows 44, 56). |
| | **6 · Provision for those who work through the night.** "Night lunch" is a real, billed meal, requested by QR code, beside dormitories where people sleep by day. *Adjusted (the meal is a vivid detail and is not carried):* the keepers who work through the city's clock-kept night take their rest and charge at other hours. **So the city's warmth and charge are served on at least two schedules.** | R2 L26–27; R1 L44 | row 8 ADDS; row 18, RF-13 SUPPORTS | (1) Night workers need provision at night. (2) The shared supply cannot stop for the shared night. (3) [inference] So Kunlun's warmth and charge have no off-hour, and whoever keeps them works every hour too. |
| **GRUDGING TOLERANCE** | **7 · The watch, kept apart from the city it keeps.** Operators work "six nights on, nine nights off" and sleep about 7 a.m.–3 p.m.: "It's very rare that I'll actually see any of the people who make the mountain operate." When the day ends, "a whole team of people are just waking up". *Adjusted:* keeping the watch through the city's shared night is permitted (the function needs it), and it is paid for in company: the watch rarely meets the city that rests. The research reads this as the job's shape (rotation schedules), not as a cost, which is `02` §3.2's stronger answer. | R1 L44, L88 | row 10 NARROWS (the out-of-step keeper is on a rotation, not on "her own clock"); row 18, RF-13 SUPPORTS; row 55 ADDS; (a) ADDS | (1) The watch sleeps while others work. (2) The watch and the day trades rarely meet (research stops here). (3) [inference] So the people who make the city's record are the people the city least sees, and a lapse in it is found by people who were not there. This sharpens row 54's "who is told". |
| | **8 · The city's own light against its own sky.** The dark sky is treated as a protected resource. Lighting codes since 1972 cap lumens per acre, force lights downward and set curfews for lit signs, and the sky over Kitt Peak stayed "stable 1999–2010 despite Tucson's growth". The Chile sites carry a sanctuary where "the public may be excluded", and astrotourism is called "a key ally in the protection of dark skies". *Adjusted:* Kunlun has no outside town, so **the only light near its instruments through the polar night is the city's own.** Outdoor light is permitted, and the record pays for it. Any rule about it is policy (Phase 7; `02` §3.3). **Whether the residents need light is not written** (REQ-3). | R1 L73, L81, L82 | row 2 NARROWS (the air is "not used up by use", but the city can spoil its dark); CF-2 ADDS; row 12 ADDS (a second tolerance); (a) ADDS | (1) The sky is the resource. (2) The city is the only source of light beside it. (3) [inference] So the city's light and its record trade against each other every dark hour. Whoever lights the dark pays nothing herself; the cost lands on the record and is found later (row 55's lapse). |

### Pick 2 · Kitt Peak / Maunakea Observatories (R1 L136–277; R2 L95–185)

**Shared root:** Kitt Peak is a NOIRLab Program, and Gemini North on Maunakea is a NOIRLab Program (R1 L21, L25, L27). **Picks 1 and 2
share a root** for whatever their NOIRLab parts share (item (g); `DR-141` item 3).

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|---|---|---|---|---|
| **STRENGTH** | **9 · The site is a condition.** Maunakea's strengths are "dark skies, steady air, low humidity, height above most water vapor, low cloud", and Kitt Peak has "~260 observing nights a year". This restates G2's physics, **so it counts once, with no independent weight.** | R1 L145, L211 | row 2 SUPPORTS (shared root with G2) | Not run: same root as row 2. |
| | **10 · The summit population that real places do not have (divergence stated).** At ~4,205 m the altitude "forces a three-level system": summit telescopes, a mid-level dormitory at 2,800 m where staff spend "up to 24 hours" acclimatizing, and town bases. Teams often run "a staff of two at the summit", Keck was "90% … remote by 2002", and at Kitt Peak "the physical presence of people … has slowly decreased". *Adjusted:* Kunlun's ~4,093 m is close to that summit height, and the residents are unaffected (row 3; spec L91 as the spine cites it). **So Kunlun is the dense summit that the real sites deliberately keep sparse** ("small summit footprint"). This is somewhere the source never went. | R1 L153, L211, L219, L235, L236 | row 3 SUPPORTS; row 14 ADDS; (f) ADDS (a strength the canon lacks) | (1) Humans at this height need stepped levels and few people on top. (2) Robots need neither, so 148,497 residents live at the summit. (3) [inference] So the footprint concern the real sites carry for land and sacred reasons does not bind here, while the light concern (item 8) binds harder than at any real site. |
| **DEFICIT** | **11 · One road, and power and data from outside.** The 2022 fire "showed the summit's dependence on one access road and on the Nation's utility authority for power and data": "a single summit served by one road". *Adjusted:* Kunlun has one road (Hwy 37; spec L24 as the spine cites it) and no power of its own (row 7). This is **a real-world comparable for a remote instrument site supplied from outside along one line, never a ground for Kunlun's supply, whose source stays unwritten** (REQ-5 of the spine). Characteristic failure: one event on the one line takes the supply down. | R1 L202, L204 (the fire's building-loss details at L154 are partly UNVERIFIED; not leaned on) | row 7 SUPPORTS; row 30 SUPPORTS (as comparable; stays provisional); row 56 SUPPORTS the "in the parent" plausibility | (1) Power and data arrive from outside. (2) One event on the line cuts both. (3) [inference] At Kunlun the relay needs power, so contact (row 18) and warmth (row 8) would fail together: the imposed half and the chosen half of the standing cost (row 55) share one point of failure. |
| | **12 · Altitude as a human constraint (bears on `DR-147`).** Kitt Peak's visitor safety notes include altitude sickness. At Maunakea, astronomers and technicians acclimatize up to 24 hours, and visitors stop at least 30 minutes. *Adjusted:* this supports `DR-147`'s re-reading of CF-7 as two objects: the early humans, for whom "the altitude was going to be the defining constraint" (spec L179 as the spine's CF-7 quotes it), and the robots, who are unaffected (spec L91). It also bears on `DR-147` item 2(c) (many early humans died, mostly of altitude sickness). **No history, number or mechanism is written** (`DR-16`). | R1 L194, L219, L220 | CF-7 SUPPORTS `DR-147`'s re-read; row 5 SUPPORTS | (1) At this height humans work only in steps and in small numbers. Research stops here; the early period's course waits for the histories. |
| **STANDING COST** | **13 · Retired instruments do not leave by themselves.** The CSO "closed in 2015". Act 255 requires the "timely decommissioning" of some telescopes, and the 2000 plan moved most of the reserve to preservation. *Adjusted:* on the dome, nothing retired is carried off by weather (row 1). **Retiring an instrument leaves it standing unless someone removes it.** This is a present-state feature at the height, not a history. | R1 L211, L215, L217 | Q-3 (spine) ADDS; row 1's "accumulation" face SUPPORTS; row 11 ADDS (another removal task) | (1) Instruments retire. (2) Nothing retired leaves the dome by itself (row 1). (3) [inference] So removal is either recurring work for someone, or the dome around the city keeps the city's retired instruments where they stood, a ledger of its own past work on its surface. |
| | **14 · A shared supply booked to each user (candidate, dated source).** At the mid-level facility, "every meal signed for". Gasoline is "logged per observatory ('Do not use gasoline for private purpose')", and the summit lunch gives each observatory's staff its own half-hour "to ease the congestion". *Adjusted:* where many work groups share one remote supply, the supply is booked to each group. For row 43 (who pays the distributed costs: silent), this is **a candidate mechanism only, never a ground**. The private-use rule is policy (Phase 7). | R2 L130 (a 2012 document; "prices and hours may have changed") | row 43 ADDS (candidate); row 8 ADDS (candidate) | (1) Shared supply is logged. (2) Private use is forbidden (research stops here). |
| **GRUDGING TOLERANCE** | **15 · Does not apply here as a tolerance**, because the research's tolerances on these mountains are a land and sacred-site dispute. That includes the lease rejected twice, the caves near the summit that the Nation discussed closing to outsiders, the 2005 suit and the 2019 camp. Kunlun's site has no prior claimant among its population (no prior population, ruling L686 as spine row 59 carries it; `DR-19`), and the city's closure to humans is a prohibition (Phase 7). **Two pointers are recorded for the reserved work, never as answers:** RF-1 (burials and shrines beside instruments; "visitors are asked not to move or remove anything") and RF-2 (access for a tied group to a closed or managed summit). | R1 L191, L192, L194, L215, L228, L231, L232; R2 L135 | row 23 (G4 GT) leaves silent; `DR-147` item 2(d), `DR-148`, `DR-149` (pointers only) | Not run: no mechanism may be invented (`DR-149`). |

### Pick 3 · CHEXS/CHESS (R1 L281–351; R2 L188–238)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|---|---|---|---|---|
| **STRENGTH** | **16 · The keepers build their own instruments.** Technical staff "design, build, troubleshoot, and maintain the majority of our experimental equipment", in "a fast-paced, dynamic workplace where we do rapid prototyping of high-tech instruments". *Adjusted:* Kunlun's engineering (the chambers that left, row 14), on this parallel, also builds and keeps the city's own instruments. Engineering that stays sits beside engineering that leaves. | R1 L296 | row 14 ADDS; row 24 SUPPORTS (with pick 4's note) | (1) The keepers make their tools. (2) The city's instruments are of its own make (research stops at (1); (2) is the adjustment). |
| | **17 · A machine kept through a change of purpose, by the same people (divergence stated).** When the particle program ended in 2008, "the same ring and staff were turned to X-rays". CHESS itself began as a small facility "running 'parasitic' on CESR". *Adjusted:* Kunlun's founders also took up a station's infrastructure for their own program (row 20). **But the real case kept its people through the change, and Kunlun's did not** (no one carried the practice; `DR-25`, row 21). Kunlun's case is a change of hands without people. | R1 L294, L317 | row 20 NARROWS; row 21 SUPPORTS | (1) Reuse with continuity of staff. (2) At Kunlun, reuse without it. (3) [inference] So the seam in row 21 is sharper than any real reuse shows: the instruments crossed, and their keepers did not. |
| **DEFICIT** | **18 · No single steward: one institution, several books.** The single NSF steward ended in 2019. Since then "funding follows users", and each sub-facility serves its own client community (academic materials, life science, military), on its own funder. *Adjusted:* Kunlun's functions already answer to different askers: the nation (relay and archive), the region (chambers), and the city itself (astronomy; row 13). **On this parallel no single body above it holds the whole, and each function is kept by its own claimant's interest.** For CF-4's re-read against §22 (26.2% mandated, 43.6% free; `DR-147` item 1), a facility that is partly booked to outside claimants and partly self-directed is an ordinary real structure. | R1 L286–288, L318 | CF-4 NARROWS; row 13 SUPPORTS; (b) NARROWS | (1) Funding by function. (2) Each function lasts while its claimant wants it. (3) [inference] So the function whose only claimant is the city, astronomy, is the one nothing outside keeps. This is item 3's conclusion by a second route; the two picks share only their funder (Convergence, CV-6). |
| **STANDING COST** | **19 · A run season and a build season.** "When CHESS is producing X-rays (about 6 months per year), we operate 24 hours a day. During the times when we are not producing X-rays, the facility is closed to researchers so staff can perform maintenance and upgrades." A beam that runs around the clock "produces … a seasonal year". *Adjusted:* Kunlun's sky gives it the same year: ~131 days of continuous dark and ~133 of continuous light (rows 4, 10). The dark is the run season for observing by light (row 2's reading). The light is the build season. **The build season is also the least cold** (November–January, −38.3 °C) **and the run season the coldest** (May–August, −63.4 °C; spine §1.1). *Whether observing at the site is confined to the dark months is a Step 3 physics check* (HF-6). | R1 L296, L319 (the "4–12 weeks … three times a year" run-period figure at L296 is UNVERIFIED; not leaned on) | CF-2 NARROWS (the year runs against the city's warmth demand for observing, and with it for outdoor upkeep); row 9 ADDS; row 12 ADDS | (1) Running and upkeep alternate by season. (2) Heavy outdoor upkeep (row 9) falls when the cold costs least. (3) [inference] So the dark season's observing has to run with the least outdoor attention. Whatever breaks then either waits or is mended at the year's highest price, which sharpens CF-2's "dearest entries". |
| | **20 · Continuous coverage by rotation, with a log.** About ten specialists "rotate so that a technician is 'in the lab 24 hours a day'" during runs, "including 'some nights, weekends and holidays'". They spend ~75% of the year on long-term projects and ~25% on users. People are called down by "beam-phone" and "pager", and an electronic logbook records the runs. *Adjusted:* Kunlun's continuous keeping (relay, observing) is, on this parallel, **a rotation of a named trade, written in a log.** | R1 L296; R2 L194 | row 17, row 18 SUPPORTS; (e) ANSWERS (named, visible); RF-13 NARROWS | (1) Coverage by rotation. (2) Every member of the trade takes nights in turn. (3) [inference] So the cost of breaking the city's shared night is spread across a trade, not borne by one keeper. The log is where the trade writes its own continuity, a record of the keeping beside the record kept. |
| **GRUDGING TOLERANCE** | **21 · On call in the night, read as the work's nature.** "Some people think it's a pain to get called at 2am. But these researchers, if they have a problem, they may only have 24 hours to collect data." And: "There really is no typical day … You can plan a day, and then get nothing done on it." *Adjusted:* being called during the city's night is permitted and forbidden by no one, and it is paid in interrupted rest. The keeper reads that as the work, not as a cost: `02` §3.2's stronger answer. For Kunlun the interrupted rest is an interrupted recharge (frame AS-9). **What that costs a robot is not written** (REQ-3); no effect or threshold is stated (the spine's write rule). | R2 L198 | row 18, RF-13 ADDS; row 55 ADDS; (a) ADDS | (1) The call comes in the night. (2) The keeper accepts it as the job (research stops here). |

### Pick 4 · Massachusetts Institute of Technology (R1 L355–414; R2 L241–289)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|---|---|---|---|---|
| **STRENGTH** | **22 · One instrument, two masters.** Haystack was built "for the U.S. Air Force … for space tracking". It is "now mostly used for astronomy" and "also used as a satellite-imaging radar (HUSIR) for Lincoln's space-surveillance complex". The defense lab beside it is "90%" defense-funded. *Adjusted:* this is the nearest real case of row 13's split. One antenna serves science and a national orbital task, and the national task is booked separately. **Whether Kunlun's relay and its astronomy share instruments is not written** (REQ-2). | R1 L369, L370 | row 13 ADDS; CF-4 ADDS; (b) ADDS | (1) One instrument serves both. (2) The national task and the science share its hours. (3) [inference] So row 13's split becomes a schedule: whatever the nation books, the astronomy gives up. On §22's 26.2% mandated share, a mandated share would be counted in instrument hours. |
| | **23 · The institution the note keeps is a staff institution of long tenure.** Staff outnumber students, 17,033 to 11,816. "4,122 staff had worked there 10–25 years, 1,455 for 25–50 years and 52 for over 50 years." The motto is "mind and hand". *Adjusted:* the MIT the note keeps (research and engineering, without the university setting) is a body of long-serving staff. For Kunlun, whose founding generation can still be resident at the height (frame RF-4, reserved, as the spine carries it), long tenure is the default condition. | R1 L361, L363, L393 | Q-8 (spine) SUPPORTS (the note excludes the campus, not learning); row 24 SUPPORTS | (1) Long tenure is common even among people with ordinary working lives. (2) At Kunlun it is the default (research stops at (1)). |
| **DEFICIT** | **24 · No yearly intake of learners.** MIT renews through admission (29,281 applicants and 1,334 admitted for one class). The note removes this. *Adjusted:* on this parallel, **Kunlun has no yearly intake of people to be formed.** Its trades are renewed by residents already there (CV-4) or by arrivals already formed (frame AS-10, provisional, as the spine carries it). | R1 L361 | row 25 NARROWS (to "no intake"); row 40 SUPPORTS; row 61 NARROWS (see the next section) | (1) No intake. (2) A trade's size changes only when residents move between trades or arrive (research stops at (1)). |
| **STANDING COST** | **25 · Does not apply here**, because the research's standing costs for this pick are the host town's: payments to the city (~17% of its revenue), and pressure on housing ("leans on the Cambridge rental market"). Kunlun has no host town: the city is the institution's whole population (CV-5). | R1 L368, L395 | none | Not run. |
| **GRUDGING TOLERANCE** | **26 · Does not apply as a tolerance; NARROWS row 19.** The research's tolerance proper is "hacking": "elaborate but benign practical jokes, perpetrated anonymously," "not officially sanctioned". It is a vivid detail and is not carried (Cautions; RF-5). What does bear on Kunlun is the **Independent Activities Period**: "fallow time", made permanent after a trial, created because the workload "was causing stress". "Anyone in the MIT community may propose an activity." *Adjusted:* on `DR-147` item 1, 43.6% of the city's working time is free. The research gives a real case of unassigned time held open by anyone proposing an activity to anyone. So row 19's resident outside the function is "placed nowhere" only if nothing holds unassigned time open. **What such activity would be waits for the cultural synthesis** (`DR-140` items 2–3). | R1 L377, L385, L389 | row 19 NARROWS; row 48 ADDS (candidate) | (1) Unassigned time is held open. (2) It is placed without being assigned (research stops here). |

*G7 by quadrant (this unit, reader A):* STRENGTH 1, 2, 9 (counted once with G2), 10, 16, 17, 22, 23 · DEFICIT 3, 4, 11, 12, 18, 24 ·
STANDING COST 5, 6, 13, 14, 19, 20 · GRUDGING TOLERANCE 7, 8, 21, 26 · does not apply 15, 25.

---

## Convergence inside this unit

| # | Practice shared, for the same reason | Picks and lines | Connection checked | Counts as |
|--:|---|---|---|---|
| CV-1 | **People who keep a night-running instrument rest at other hours, and the place makes room for it** (dormitories for sleeping by day; night provision; quiet rules). Reason: the instrument runs while others sleep. | Pick 1: R1 L44; R2 L26–27. Pick 2: R2 L130 ("QUIET PLEASE: Residents are likely to be sleeping at all hours"), R1 L153. Pick 3: R1 L296; R2 L198 | Picks 1 and 2 share a root where Kitt Peak and Gemini North are NOIRLab Programs (R1 L25). The mid-level facility is run by the university's institute (R1 L219) and used by many observatories, so the root is partly shared. Pick 3 (Cornell, an X-ray source) is independent of the astronomy organizations. It shares the NSF funder with pick 1, but the rounds do not show the funder setting any schedule. | **Two independent**: night astronomy (picks 1 and 2, counted once) and the round-the-clock beam (pick 3). Supports items 6, 7, 20, 21. |
| CV-2 | **Running and upkeep are kept apart in time.** Reason: the instrument cannot be maintained while it is producing. | Pick 1: R1 L44 (the 4 p.m. stop "because the telescope needs to be prepared for that night"). Pick 3: R1 L296, L319 (closed "so staff can perform maintenance and upgrades") | Different organizations. The NSF funder is shared, but each source gives the instrument's own need as the reason, not a funder's rule. | **Two independent** (daily at pick 1, seasonal at pick 3). Supports items 4 and 19. |
| CV-3 | **Instruments are made and mended on site by the facility's own trades.** Reason: precision parts are needed where the instrument runs. | Pick 1: R1 L42. Pick 3: R1 L296 | Different organizations; NSF funder shared only. Pick 4's makerspaces and field-tested prototypes (R1 L367, L369) are given for a different reason (a research culture), so they are not counted. | **Two independent.** Supports items 5 and 16. |
| CV-4 | **A practice is learned by watching the person doing it, over time, not from a school.** Reason: the practice lives in the doing. | Pick 1: R2 L28 (observers arrive a day early "so they can look over-the-shoulder of the previous observer"). Pick 3: R2 L198 (it "took him two years" to learn where everything is). Pick 1's region: R2 L41 (the dance brotherhoods, learned "through direct observation, imitation and transmission in the family") | Independent. The third is a regional religious practice, unconnected to the observatory. **Only its transmission mechanism is counted; the practice itself is not carried** (`DR-140`). | **Three independent.** Bears on (d), row 21, row 59's capacity half. |
| CV-5 | **Every pick's instrument depends on a host town for housing, food and services.** Reason: the instrument site cannot house and supply its people. | Pick 1: R1 L31, L80 (La Serena, Tucson). Pick 2: R1 L221, L235 (Hilo, Waimea). Pick 3: R1 L301–302, L322; R2 L193 (Ithaca; no on-site dormitory). Pick 4: R1 L368, L395 (Cambridge) | Independent towns and institutions. Picks 1 and 2 share the NOIRLab bases (counted once). | **Three independent.** **For Kunlun this is a divergence, not a borrowing:** the city has no host town (items 1, 10, 25). Whatever a host town supplied must come from inside the city or along Hwy 37, which sharpens row 44's silence. |
| CV-6 | **An outside funding authority on a term** (cooperative agreement; term awards). | Pick 1: R1 L26. Pick 3: R1 L288 | **Shared root: the same national funder.** | **Once** (item (g)). Items 3 and 18 reach the same conclusion by different structures, but their authority note is one root. |
| CV-7 | **The dark sky is protected by rules against the surrounding population's light.** | Pick 1: R1 L81 (county codes; the Chile decree and sanctuary), L73. Pick 2: R1 L238 (a state night-sky protection act) | The laws were made independently by three governments for the same reason. The sites they protect share the NOIRLab root. | **Partly shared.** Supports item 8, which adjusts the practice to a city that is itself the only source of light. |

---

## What the unit could move in the spine (a proposal for Stage B, never a rewrite)

- **(a) The grudging-tolerance quadrant.** G7 is no longer silent on it. This unit offers three tolerances: the watch apart (item 7), the
  city's own light (item 8), and the night call (item 21). It also narrows row 19 (item 26). **Row 27 ("silent at names-only") would be
  replaced**, and row 42's "thinnest quadrant" would become less thin. Stage B counts it across all units.
- **(b) CF-4 and row 13.** The research narrows "under authority": **the authority funds on a term, and another body operates** (Claims 1
  and 3; items 3, 18). So the "if the observatory itself answers to the nation" branch of (b) does not hold on this unit. What holds is
  booking by function (items 18, 22): a facility partly booked to outside claimants and partly self-directed. That fits a re-read of CF-4
  against §22's 26.2% mandated and 43.6% free (`DR-147` item 1), **once §22 is read at its source** (REQ-1).
- **(c) The supply's address (row 56).** Not moved. Item 11 gives a real comparable (a remote site powered and connected from outside
  along one road) that supports "in the parent" as plausible. It is not a ground: the supply's source stays unwritten.
- **(d) Row 21's remedy and row 25's address.** The research gives a remedy that is not a school: transmission by watching (CV-4). It
  works only after someone has the practice. So it leaves row 59's "nowhere at all, for the handed-down form" standing and gives its
  capacity half a real mechanism for Step 3.6: **the founding generation relearned from records, and from then on the practice passes
  over the shoulder inside the city** (HF-5). Row 21's third order ("authority rests on documents, not on elders") would narrow if the
  relearners are still resident at the height (frame RF-4, reserved): they would be both. **Row 61** (diffuse, provisional): propose to
  withdraw its address. Row 25 stays as "no yearly intake" only (item 24), and renewal moves to row 59's capacity half (Q-4).
- **(e) Rows 9 and 26.** Keeping the instruments is **a named, visible trade, with a workshop, a rotation and a log** (items 5, 20). Row
  26's unplaced authority note can be placed as a **standing cost: the renewal of term backing** (Q-1). The run and build seasons (item 19)
  add a season to row 9.
- **(f) The shape (rows 51–52).** Reading W withholds the picks and is untouched. **Reading F likely stays cost-dominant.** This unit adds
  standing-cost entries (5, 13, 19, 20, with 6 and 14 as candidates) and strengths (1, 10, 16, 22). Its tolerances raise the thinnest
  quadrant, and Stage B counts them. The one strength the canon lacks is item 10 (the dense summit), which the spine's G2 only implies.
- **(g) The shared-root check.** **Picks 1 and 2 share a root** (Kitt Peak and Gemini North are NOIRLab Programs; R1 L21, L25, L27).
  Picks 1 and 3 share only the funder (CV-6). Pick 4 is independent. Items that restate the function (2's data link, 9) count once with
  G3 or G2.
- **"G7 cannot move G2's physics"** stands: nothing here changes a physical figure. Item 19 asks Step 3 to check a physical premise.
- **Rows 24–27:** 24 is enlarged (items 1, 10, 16, 22, 23); 25 narrows (item 24); 26 is placed (items 5, 13, 19, 20; Q-1); 27 is
  replaced (items 7, 8, 21).
- **The named axis (row 64)** stands. The unit adds to the "keepers" half: the keepers are a named trade, on rotation, working while the
  city rests and seen least by it (items 7, 20, 21).
- **Deficit addresses (rows 56–61):** 56 stands (supported as a comparable); 57 stands; 58 stands (item 12 supports its physics); 59
  stands, and its capacity half gains a mechanism; 60 is untouched; 61 is proposed for withdrawal. Item 4's new deficit (no sun to split
  upkeep from observing) would fold into row 4 and CF-2 with row 57's address (nowhere at all, earned by the latitude), not a new address.

---

## Cautions

- **Transcriptions (not carried):** the host towns' cultures. These are the rodeos and parades, the pisco cooperative and harvest feasts,
  the regional saint's feast and the dance brotherhoods, the hula festival, the bon dances, the dance-hall music, the national-holiday
  fair, the street fairs and the brewery talks (R1 L54, L65–76, L161, L200, L229; R2 L41, L56–57, L106, L111–124, L137, L153–154, L200–202,
  L215–216, L258–263). Kunlun has no host town (CV-5). Faith, holidays, music and the drinking scene wait (`DR-140`). Carrying any of
  them would make a costumed copy.
- **Vivid details that do not follow:** the night lunch as a meal (item 6 keeps only the mechanism); the mule and the eucalyptus
  flagpoles (R2 L31); the wildfire (R1 L154: there is no vegetation on the dome, and row 6's dry air has no consequence on admitted lines);
  the sunset alignment through a corridor (R1 L381: no sun for ~131 days); a mascot "who does its best work after dark" (R1 L363); the
  class ring (R1 L378); the workload idiom (R1 L385: slang is not collected); the carry-all (R2 L25: there is no commute). **The anonymous
  hacks** (R1 L377) might be earned through row 1 (a mark set down on the dome stays). They are held as RF-5 and not carried.
- **Sensitive histories (as the rounds report them; not carried):** the Kitt Peak lease, whose official story is "more than likely a
  mischaracterization", and the 2005 suit (R1 L188–192); the 2019 Maunakea protests, with 34 arrests, "mostly *kūpuna*" (R1 L232; R2
  L135); a residence hall's closure, drawn from one labeled opinion piece and one news report (R2 L246–247); a festival canceled under a
  1973 state of siege (R2 L56); the graduate unions (R2 L199, L252; law waits for the DCI).
- **UNVERIFIED facts near a contribution (none is leaned on):** the 55% funding-cut snippet (R1 L87; item 3 rests on the SOURCED chain);
  the CHESS run-period and operator-shift snippets (R1 L296; items 19 and 20 rest on the SOURCED half-year and rotation lines); the fire's
  building-loss details (R1 L154; item 11 rests on L202); the 24/7 mountain cafeteria (R1 L46, superseded by R2 L26); the 10%
  observing-time rule's currency ("Whether 10% is still the current rule … was not checked", R2 L37; Q-2 only).
- **Dated source:** the mid-level house rules are from 2012 (R2 L130; item 14).
- **WANTED documents that would change a contribution:** current house rules for the Maunakea mid-level facility (the institute's page
  failed, R1 L248) → item 14. NOIRLab budget documents (R1 L95) → item 3. What CHESS users and staff do between shifts (R2 L220) → items
  20, 21. Kitt Peak summit life since the 2022 fire (R2 L160) → item 11. Life at the Cerro Tololo dormitory from a readable account (R2
  L63) → items 6, 7. Lincoln Laboratory daily life (R2 L272) → item 22's setting.

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-1 | **Step 2 amendment** | CF-4's re-read against §22 at its source, with booking by function (items 18, 22) and the authority-as-term-funder narrowing (items 3, 18) as real comparables. | items 3, 18, 22; (b) |
| HF-2 | **Step 2 amendment** | The run and build seasons as a both-are-true candidate on CF-2: against the city's warmth for observing, with it for outdoor upkeep. | item 19; CF-2 |
| HF-3 | **Step 2 amendment** | Three tolerance candidates (the watch apart, the city's own light, the night call) for row 27 and row 42; row 19 narrowed by item 26. | items 7, 8, 21, 26; (a) |
| HF-4 | **Step 2 amendment** | Withdraw row 61's address; keep row 25 as "no yearly intake"; move renewal to row 59's capacity half. Place row 26 as a standing cost. | items 5, 20, 24; (d), (e); Q-1, Q-4 |
| HF-5 | **Step 3** | The Unrecognized Instrument on row 59: relearned from records at the founding, then passed over the shoulder inside the city. | CV-4; row 59 |
| HF-6 | **Step 3** | Physics to check: whether observing by light at the site is confined to the dark months; whether the relay and the observatory share instruments (with spine REQ-9). | items 19, 22 |
| HF-7 | **Phase 4** | Daily life: rest on two or more schedules; a city with no off-hour for its supply; the keeper on call; how the free share is held open (after the cultural synthesis, `DR-140`). | items 6, 7, 21, 26 |
| HF-8 | **Phase 7** | Policy questions kept out of the capability frame: any rule on outdoor light; booking or private use of the shared supply; who keeps the watch's rotation. Law waits for the DCI. | items 8, 14, 20 |
| HF-9 | **Phase 5** | Relations: no host town; one road and an outside supply as a single point of failure; contact with humans only outside a city closed to them. | items 1, 10, 11; CV-5 |

---

## Reserved findings, requests and questions

### Reserved findings (RF)
- **RF-1 — Burials and shrines beside instruments (pointer only).** Maunakea's summit is a traditional cultural property "with an adze
  quarry, shrines, burials, *ahu* and *lele*"; visitors "are asked not to move or remove anything" (R1 L231). One site was avoided as
  "holy ground" (R1 L215). This **bears on `DR-147` item 2(d)** (the early humans are buried at what became Kunlun) **and on the reserved
  question of `DR-148` and `DR-149`.** The spine's row 1 (what lies still is kept, and the ground is a ledger) meets that burial. What
  follows is reserved until after the DCI. No mechanism, rite, layout or monument is written.
- **RF-2 — A place closed to the kin of its dead (pointer only).** The research shows managed or closed summits giving access to a tied
  group: free tours for members of the Tohono O'odham Nation (R1 L194), a free monthly tour for island residents (R1 L228), and a
  sanctuary where "the public may be excluded" (R1 L73). At Kunlun the closure to humans is physical (spec L91 as the spine cites it) and a protective safety
  measure (`DR-147`; `DEC-1201` via `DR-148` item 3), so the research's arrangements do not apply. **The early humans' burial ground lies
  inside a city their own kind cannot enter.** This is recorded for the reserved work and for Phase 5. No arrangement is proposed.
- **RF-3 — The order of the site's purposes.** CHESS's secondary, "parasitic" use outlasted and replaced its first (R1 L294, L317). At
  Kunlun the communications node came first (`DR-147` item 2(a)), and the city now ranks it second (row 13). **This is an earlier-state
  reading, which is not run in-run** (`DR-136` item 6; histories wait, `DR-16`). Recorded for after the ULM.
- **RF-4 — Clean air drawing seekers.** The valley's "purity of its air — guaranteed by the presence of several astronomical
  observatories" drew a spiritual-pilgrimage subculture, and the astronomers "categorically denied" a claimed geomagnetic force (R2 L38).
  This is not adopted: faith waits (`DR-140`), and no outside population can reach Kunlun. It touches the physics point `DR-147` hands to
  Step 3 (the site's geomagnetic position) only as an example of a claim that observatories refute.
- **RF-5 — Anonymous marks.** Unsanctioned, anonymous displays of skill (R1 L377), on a surface that keeps whatever is set down (row 1;
  spine RF-7). This is a vivid detail that does not follow on its own. A possible earning through row 1 is noted, and nothing is carried.
- **RF-6 — An agreement that carries a share of an instrument's time.** The host country's astronomers have guaranteed access "by
  agreement, **10 percent**" (R2 L37; its currency is unchecked). This is a real case of a facility set up under an agreement that owes a
  standing share to a party. It bears on G4's silent row 23 (under what constraint; the agreement's terms are unwritten). **It is not
  adopted, and no founder or cause is drawn** (`DR-19`). Q-2.

### Requests (REQ)
- **REQ-1 — `16` §22 at its source** (carries the spine's REQ-7; required by `DR-147` item 1). *Holds back:* HF-1, item 22's third order,
  and item 26's figure. *Did instead:* used `DR-147`'s figures as recorded. *Sensitivity:* high.
- **REQ-2 — Whether the relay and the observatory share instruments** (carries the spine's REQ-9). *Holds back:* item 22's third order.
  *Sensitivity:* moderate.
- **REQ-3 — The physiology file: whether residents need light, and what an interrupted recharge costs** (carries the spine's REQ-4).
  *Holds back:* items 8 and 21. *Did instead:* stated neither; wrote no effect or threshold. *Sensitivity:* high for item 8.
- **REQ-4 — The WANTED documents listed in Cautions.** *Holds back:* items 3, 6, 7, 11, 14, 20, 21. *Sensitivity:* moderate.
- **REQ-5 — To the orchestrator: the brief's wording on entry 4.** The brief says entry 4 gives "each pick's claim to test", and the
  file gives notes. *Holds back:* nothing; Q-5 states the reading used.

### Questions for the developer (Q)
**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**
- **Q-1 — Where does the "(under authority of the NSF)" note sit (the spine's Q-9)?** **Recommended answer (PROVISIONAL):** as a
  **standing cost**. In the research the authority is a funder on renewable terms (awards 2019–2025, then 2024–2029; R1 L288), so keeping
  its backing is work that regenerates. Exposure to the funder's decision is deficit-side and rests only on UNVERIFIED lines, so it is not
  placed.
- **Q-2 — May the host-country share of observing time (R2 L37) be used as a comparable for the joint agreement's unwritten terms?**
  **Recommended answer (PROVISIONAL):** not in-run. Record it as RF-6. The agreement's terms are the developer's to set, and nothing about
  founders may rest on a real site's arrangements (`DR-19`).
- **Q-3 — Is the run-and-build year (item 19) adopted as Kunlun's working year?** **Recommended answer (PROVISIONAL):** hold it as a Stage
  B candidate on CF-2 until Step 3 checks whether observing by light at the site is confined to the dark months (HF-6).
- **Q-4 — Does row 61's diffuse address stand?** **Recommended answer (PROVISIONAL):** withdraw it. Keep row 25 as "no yearly intake of
  learners" (item 24) and carry renewal in row 59's capacity half (CV-4, HF-5). On this unit the research shows practice formed by
  watching, not by schooling, so no lack of a school needs an address.
- **Q-5 — Are each pick's notes its "claim to test"?** **Recommended answer (PROVISIONAL):** yes, for this unit, since entry 4 carries no
  other field. The orchestrator may align the brief's wording (REQ-5).

---

*Note above the PROOF blocks:* the PROOF blocks for entries 4, 5 and 6 come first, because each is followed by an EXEMPT line. Entry 4's
first line, and entries 5's and 6's middle or last lines, carry place-derived names. The blocks for entries 1, 2, 3 and 7 follow, and
nothing is written after the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun.md
LRANGE: FULL
LINES: 9
L1: # Research unit `Kunlun`: Kunlun (Mirny ("Australian") Subnet)
LMID: 
LLAST: - Massachusetts Institute of Technology (MIT) [SECONDARY] // though Kunlun is not a "university" setting
QUOTE: Each line is `place [TIER] // the developer's reason note` as written in the picks file.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 454
L1: # Kunlun: Inspiration place research, Round 1
LMID: - **A Hua He Inoa** ("calling forth a name"): an 'Imiloa program, with UH Hilo's Hawaiian-language college, giving Hawaiian names to discoveries made from Hawai'i observatories. It started after a 2017 approach to the Kahu Kū Mauna advisory council. Names include **Pōwehi** (the first imaged black hole) and **'Oumuamua**; students also named an instrument "Wenaokeao" (2024). **UNVERIFIED** — snippets (maunakeaobservatories.org, hilo.hawaii.edu, mauinow.com), not opened.
LLAST: **American English check:** scanned for British variants after Pick 4; the only hits were the three "Theatre" proper nouns, now Americanized. Remaining "-ised" matches are ordinary American words (revised, raised, televised).
QUOTE: A beam that runs around the clock produces round-the-clock technician coverage and a seasonal year: about six months of 24-hour running and about six months of shutdown and building.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 320
L1: # Kunlun: Inspiration place research, Round 2
LMID: - **Kitt Peak summit life after the 2022 fire** (which dorms were rebuilt, current summit staffing): not searched further this round; Round 1's snippet-only fire details remain UNVERIFIED.
LLAST: **American English check:** scanned after Pick 4. The only hits were two "Theatre" spellings (Kahilu Theatre). Both are Americanized with a note. The remaining "-ised/-ising" matches are ordinary American words (raised, televised, improvised, advertising).
QUOTE: QUIET PLEASE: Residents are likely to be sleeping at all hours.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: Divergence stated is stronger than resemblance implied.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 106-124,240-309,357-424,571-636
LINES: 223
L1: # 2. The generator stack
LMID: A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and
LLAST: 
QUOTE: The second answer is the stronger one, and it is the shadow.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: G7 cannot move G2's physics.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
