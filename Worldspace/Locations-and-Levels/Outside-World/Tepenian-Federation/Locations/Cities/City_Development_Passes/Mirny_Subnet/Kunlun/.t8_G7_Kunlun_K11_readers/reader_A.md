# Reader A — Kunlun ULM Step 2 amendment, Stage A, G7 profile of unit Kunlun_K11

Brief: `Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_Kunlun_K11.md`, read in full. Status of everything below: **Proposed**; G7 is
provisional until Stage B. Items are numbered in reader A's range (from 1, in every series).

## 0 · Reading log

- (2026-11-30) Brief read in full. List file `.t8_required_02.1_G7_Kunlun_K11.txt` read with Read: 11 entries, matching the brief's
  count and spans; no disagreement between brief and list.
- Entry 1, runbook, 2 spans, one Read each (2540-2568; 2614-2624). Admitted set 29 + 11 = 40 lines. First L2540 "# Step 2 — Build the
  spine"; middle index 20 = L2559 "   > other quarantined them. **Never report a shape..."; last L2624 "it.**" (checked with sed).
- Entry 2, generators file, 4 spans, one Read each (106-124; 240-309; 357-424; 571-636). Admitted set 19 + 70 + 68 + 66 = 223 lines.
  First L106 "# 2. The generator stack"; middle index 112 = L379 "A location's function is what it is *for*..."; last L636 is blank
  (checked with sed: empty).
- Entry 3, spine, read whole in two consecutive Reads (1-385, 386-763) because the first was cut for size; `wc -l` = 762 (the display's
  line 763 was the phantom). First "# Kunlun — ULM Step 2: the spine..."; middle index 381 "     conditions their work needs.** On the
  cost-dominant question..."; last L762 the SP-24 row "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line**...".
- Entry 4, unit input, read whole in one Read; `wc -l` = 11. Six picks: #58, #59, #60, #67, #96, #97. First "# Research unit
  `Kunlun_K11`..."; middle L6 "- **#58** Ny-Ålesund, Svalbard // claim to test..."; last L11 "- **#97** Woomera, South Australia...".
- Entry 5, R1, read whole in two consecutive Reads (1-259, 260-576) because the first was cut for size; `wc -l` = 575. First "#
  Kunlun_K11 — Inspiration place research, Round 1"; middle L288 "7. `ISS crew shared meals..."; last L575 "Incidental finds were
  written to...R1_slang.md (14 rows)...".
- Entry 6, R2, read whole in two consecutive Reads (1-254, 255-493); `wc -l` = 492. First "# Kunlun_K11 — ...Round 2"; middle L246
  "11. `\"Multilateral Crew Operations Panel\"..."; last L492 "Incidental finds were written to...R2_slang.md (6 rows)...".
- Entry 7, R3, read whole in two consecutive Reads (1-280, 281-532); `wc -l` = 531. First "# Kunlun_K11 — ...Round 3 (gap-fill)";
  middle L266 "10. `ESA pays ISS common system operations costs...`"; last L531 "Incidental finds were written to...R3_slang.md (4
  rows)...".
- Entry 8, S1, read whole in one Read; `wc -l` = 163. First "# Kunlun_K11 — ...Supplied-documents round S1"; middle L82 "- **The
  unwritten rule:**..."; last L163 "- Internal to D1: stay length...".
- Entry 9, S2, read whole in one Read; `wc -l` = 164. First "# Kunlun_K11 — ...supplied documents, round S2"; middle L82 "- **5
  November 1962 (p. 134):**..."; last L164 "- New conflicts raised here: ESRO 1965 vs 1967...".
- Entry 10, S3, read whole in one Read; `wc -l` = 195. First "# Kunlun_K11 — ...supplied documents S3"; middle L98 "- It burned coal
  \"that could not be sold,\"..."; last L195 "**Slang file:** incidental names found...".
- Entry 11, rulings log, 1 span, one Read (2095-2121). Admitted set 27 lines. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle
  index 14 = L2108 "| | |"; last L2121 "| **Files** | ...Recorded 2026-11-29 17:08. |".
- Graph hook: fired on every Read and Bash call, worded "Prefer `graphify query`..."; disregarded under `DR-145` item 2 with `DR-6`.
- Only `wc -l` and `sed -n 'Np'` were run, on listed files, inside admitted ranges. No other command on any file.
- Every PROOF field below was compared read-only against the sed output before handing back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED (two consecutive Reads, size) |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K11.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_R1.md` | FULL, 1–575 | ✅ OPENED (two consecutive Reads, size) |
| 6 | `…/Kunlun_K11_Inspiration_Place_Research_R2.md` | FULL, 1–492 | ✅ OPENED (two consecutive Reads, size) |
| 7 | `…/Kunlun_K11_Inspiration_Place_Research_R3.md` | FULL, 1–531 | ✅ OPENED (two consecutive Reads, size) |
| 8 | `…/Kunlun_K11_Inspiration_Place_Research_S1.md` | FULL, 1–163 | ✅ OPENED |
| 9 | `…/Kunlun_K11_Inspiration_Place_Research_S2.md` | FULL, 1–164 | ✅ OPENED |
| 10 | `…/Kunlun_K11_Inspiration_Place_Research_S3.md` | FULL, 1–195 | ✅ OPENED |
| 11 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none. The brief and the list agree on all 11 entries and their spans.
- **Not opened:** the city's culture, robot-culture, personality, megasheet and vision files; the symbol files (`DR-8`); the spec, the
  contract, the frame and Step 1 (cited here only as the spine carries them); `16` §22 (named by `DR-147` item 1, not on this list);
  `Cities/unorganized_ideas.md` and the map and town-research files that `DR-147` points to; the slang files the rounds name;
  `Test_Runs/`; the memory folder; the graph output.
- **Exposure and quarantine.** The rulings span (entry 11) names other stocks and a national place in its verbatim quotes; read as
  national canon only, nothing carried. The research names real-world stations and people whose names include national adjectives;
  they are written below by role or abbreviation, never as demonyms. One real-world name in the research coincides with the national
  tower's name; it is not reproduced anywhere in this file.
- **`DR-147` item 1 changes a spine input this piece leans on.** The labor figure is now the industry sheet's §22: **26.2% mandated,
  43.6% free** (entry 11 L2100); Half B's 0.0% and 69.8% are quoted only as the national accounting. Wherever this file touches row 13,
  row 19 or CF-4, it uses §22's figures, and no line here writes the city's function as unordered or its free share as 69.8%.

**Generators used:** **G7** only (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at
spine L88), for one research unit, `Kunlun_K11` (candidate-list rows #58, #59, #60, #67, #96, #97), under `DR-138` item 2 (picks as a
full generator) and `DR-144` / `DR-146` (every pick researched). The spine's other generators are read only as the spine states them,
as the object each G7 contribution bears on.

## Claims tested

| # | Row | Place | Claim to test (entry 4) | What the rounds found | Round and lines |
|--:|--:|---|---|---|---|
| 1 | #58 | Ny-Ålesund, Svalbard | A former mining village turned into an international research village, with radio-silence rules and national stations side by side | **CONFIRMED, and sharpened:** state-owned coal town (1916/17–1963) closed after the 1962 explosion; a legal radio quiet zone (no 2–32 GHz transmitters within 20 km); about 18–20+ institutions from 10–11 countries in leased buildings owned by one state company; "side by side" is organized through one mess, one shop, one volunteer club and a town-wide Code of Conduct. Later rounds add the year's calendar, the volunteer club's cabins and age (by the late 1960s), and the building catalog (S2, S3). | R1 L20, L26–27, L35, L40–41, L65, L71; R2 L37, L47; R3 L36; S2 L20; S3 L29 |
| 2 | #59 | Alert, Nunavut | The northernmost permanently staffed place, for signals and weather, supplied by air and staffed on rotation | **CONFIRMED:** no permanent residents (2021 census 0); staffed entirely on rotation (most military six months, some three; contractors two months on, two off); supplied only by air (weekly flight plus two seasonal airlifts); a civilian weather station and observatory share the site. Per the care note, the signals mission is a one-line fact only. | R1 L127, L131, L145, L152–153; R2 L129; R3 L154 |
| 3 | #60 | ISS partner crew allocation | Crew seats and time are shared in proportion to partner contributions: a population set by credentials and shares | **NARROWED (and corrected in part):** two tiers, not one pool (one partner keeps its own elements and three crew-equivalents; the rest splits 76.6 / 12.8 / 8.3 / 2.3); flight shares honored over years, not per flight; each partner pays the same share of common operating costs; shares bartered or bought; who flies is decided by a consensus panel against shared criteria. In practice the fixed partner "generally maintained two to three" crew, a headcount different from its right (S1). | R1 L217, L223–227; R3 L229, L246; S1 L26, L58 |
| 4 | #67 | Esrange, near Kiruna | A rocket range and ground station in the subarctic interior | **CONFIRMED and widened:** sounding-rocket and balloon range, large ground station, engine-test site and, since 2023, an orbital launch complex; work runs by campaign; staff live in Kiruna; the range sits on reindeer-herding land. The rounds place it about 200 km north of the Arctic Circle and do not use the word "subarctic"; that word is neither confirmed nor corrected. Later rounds add the land-use agreement and annual consultation (R3). | R1 L309, L312–319, L335; R3 L293, L299 |
| 5 | #96 | Kourou (Guiana Space Center) | A spaceport town with a multinational technical staff | **CONFIRMED, with a sharper picture:** a village of about 660 grew to about 25,000 around the space center; a new town laid out by job status; expropriation (1965) and rehousing; multinational at company level (about 35–40 firms); staff mostly on 3- to 6-year transfer contracts until about 1995, local contracts since; a 2024 company agreement for seconded and permanent staff. | R1 L377, L389–391, L396; R3 L367–369 |
| 6 | #97 | Woomera, South Australia | A rocket range town inside a prohibited area, with entry controlled for safety | **CONFIRMED; the control system is far more detailed:** a closed town 1947–1982; now a standing permission area; red, amber and green zones with capped exclusion periods; permits and demerit points; separate access for pastoralists and traditional owners. S1 adds that no infringements or demerit points have been issued in eight years and that access "is founded on trust". | R1 L455, L485–490; S1 L77–82 |

## G7 by pick and quadrant

**How to read these tables.** Each contribution is a statement about Kunlun at its height (robot-only, 148,497 residents at Census I,
band 4), adjusted to its physics, function, founding and network as the spine states them. "Lines" are research lines (R1–R3, S1–S3,
by line number of this unit's files). "Spine" names the row or list item the contribution bears on and how. "Third order" asks "and what
does that cause?" three times; where the research carries only one or two steps, the rest is marked *inference*. A source is not a
specification (runbook L2617–2620): only the mechanism is taken.

### #58 · Ny-Ålesund, Svalbard

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 1 | **STRENGTH** | **A condition can be held as protected property.** Ny-Ålesund's only industry is hosting research, and every other activity is subordinate to it; its asset is protected as ground and spectrum: a legal radio quiet zone of 20 km, restricted instrument areas, winter snow-sampling areas closed, zones closed to all traffic. Adjusted: Kunlun's chief resource is a condition (still, dry, dark air; old ice; an undisturbed surface; spine row 2), and the same condition can be held as the city's protected asset: kept by keeping ground and sky around the instruments empty. | R1 L27, L65, L68; R2 L30, L46 | Row 2 **SUPPORTS**; RF-7 **ADDS** (the surface that keeps traces is also ground to be kept untouched); row 24 **SUPPORTS** | (1) The condition is the resource. (2) **Use does not wear it out, but disturbance does:** at Ny-Ålesund, tourists and the arrival of 5G broke the radio silence and "data quality fell noticeably" (R1 L66). (3) *Inference:* so the nearest threat to Kunlun's asset is the city itself, and the city at its height is the largest it ever is. **NARROWS** row 2's "using the stillness does not use it up": using it does not, living beside it may. |
| 2 | **DEFICIT** | **The buildings cross a gap; the life that filled them does not.** The research station took over the mining town's buildings for new uses (a miners' barrack became an ionosphere station, a laboratory, a leased research house); the family town did not cross (no families, no school, "no facilities for children and family"); and restoring one barrack to its first state erased its family-home period ("is lost"). Adjusted: Kunlun's founders inherited the station's infrastructure and records without its practice (spine row 21; `DR-25`); this pick shows the same split, documented, at a real site. | S2 L29, L49; R1 L70; R3 L85 | Row 21 **SUPPORTS**; CF-5 **SUPPORTS** (the place keeps things, not practice); row 40 **SUPPORTS** (renewal is not in the place) | (1) What stands is reused. (2) How people lived in it is lost, even inside the buildings that survive (S2 L49). (3) *Inference:* at Kunlun the seam in the record (row 21) has a physical twin: the inherited buildings carry no account of how they were used. |
| 3 | **STANDING COST** | **Removal is a standing export.** "No waste is burned or landfilled – everything must be sorted and shipped to the mainland" (28 categories; a mission to keep local impact "at the lowest possible level"). Adjusted: Kunlun's site keeps whatever is set down (spine row 1), and its ice and surface are records (L214; RF-7). Whatever the city discards and does not remove becomes part of the record it exists to keep. So removal, which row 1 names as "the other face" of keeping, is a continuing cost, and it travels outward along the one road (row 30). | R2 L72; R1 L68 | Row 1 (accumulation) **ADDS**; Q-3 **NARROWS** (removal is a cost in kind with an object: discards, not only snow); row 11 **ADDS**; CF-9 **ADDS** (a third object: what the city cannot keep goes out); row 30 **ADDS** | (1) The cold keeps discards as freely as seeds (*inference* from spine row 1). (2) Left in place, they enter the ice and surface records (*inference*). (3) *Inference:* the keeping strength creates its own removal cost, and the line carries an outflow no admitted line writes (REQ-2). |
| 4 | **STANDING COST** | **The energy cost is made visible as a request to everyone.** "Use electricity sparingly" (diesel power), water with care; air transport is the operator's largest single cost, carried by state grants. Adjusted: Kunlun's warmth and charge (row 8) is a distributed cost nobody can name as their work; this pick shows one real form in which such a cost is written down for all residents as restraint. | R2 L72, L66 | Row 8 **NARROWS** (`02` §3.1 question 2: a distributed cost can be made visible as a standing request) | (1) The supply is imported and dear. (2) Every resident pays by restraint. (3) *Inference:* the cost becomes visible as a habit, not a trade. |
| 5 | **STANDING COST** | **Keeping a quiet is a monitoring trade that never ends.** The quiet zone is policed by monitoring at 2.4 GHz, vetting of equipment by a working group, written procedures to reduce unauthorized Wi-Fi and Bluetooth, and a text to everyone who arrives. Adjusted, **provisional** on REQ-1: if Kunlun's observing or relay depends on a quiet spectrum, keeping it is a named trade's work that regenerates with every device and every arrival. | R1 L65; R3 L83 | Row 17 **ADDS** (a cost of the function's continuity); row 2 **ADDS** | (1) Each new device is a new breach. (2) So the watch regenerates with every arrival (R3 L83). (3) *Inference:* at Kunlun, a population of 148,497 is the largest set of possible emitters the instruments will ever face. |
| 6 | **GRUDGING TOLERANCE** | **What disturbs the instruments is permitted and costs the record.** At Ny-Ålesund the rule is written, yet it is kept by habit ("Be aware of your phone use"); breaches are small, individual and each harmless, and their cost appears later as degraded data. Cruise visitors are the pick's main case, and **that case does not apply here** (no human visitors: `DR-66`, spine row 5). The mechanism applies to residents' own activity near the instruments: no admitted line forbids it, and its cost falls on the record. | R1 L66, L67; R3 L83 | Row 27 **ADDS** (list item (a)); row 55 **SUPPORTS** (lapse, not collapse) | (1) The quiet is protected by rule but kept by habit. (2) Lapses are small and private. (3) The cost is found afterward, in the data (R1 L66): the chosen half of row 55, a lapse found later as a gap. |

*Pointers to reserved questions (not contributions, no answer given):* the 1962 disaster left 11 men "never recovered", who "got their
grave in the mine" (R1 L35); bodies found were gathered in the community house (S3 L57); the memorial for all mine dead was paid for by
the union, the women's association and the sports club (R1 L55); a memorial stone above the place where the 11 remain was unveiled in
2002 and attended at the 50th anniversary (R1 L55; R3 L56); a cemetery was consecrated in 1957 (R1 L56). These bear on `DR-147` item
2(d)–(e), `DR-148` items 1–2 and `DR-149` (how the robots handle death and the early humans' post-mortem apparatus, reserved until the
DCI is complete) **as pointers only**. No mechanism, rite, layout or monument is drawn from them.

*Divergence stated:* the one mess and the Saturday dinner (R1 L74–75), the farewell lineup (R2 L62) and the mining town's three-level
table (S2 L67, L118) are not carried. Kunlun's residents do not eat, and town-wide customs of a settlement of 35–180 people do not
transfer to 148,497 residents (Cautions).

### #59 · Alert, Nunavut (care: military function excluded; isolation, rotation, supply and daily life only)

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 7 | **STRENGTH** | **An unbroken series kept by one person on call.** The observatory's operator works weekdays 08:00–16:00, is "on call during all off hours (including weekends and holidays)", monitors remotely every day, and trains the next operator and a co-op student every four months; a single technician answers for his specialty with only remote help. Adjusted: Kunlun's continuous record and relay (rows 17–18) need not mean someone awake all night; the real form is on-call duty with remote watch. | R3 L154; R1 L172 | Row 18 **NARROWS**; spine Q-6 / REQ-9 **NARROWS** (continuous record is not continuous attention); RF-13 **NARROWS** | (1) Continuity is kept by availability, not presence. (2) The shared night is broken only when something fails. (3) *Inference:* the relay's breach of Kunlun's night (RF-13) is occasional and unpredictable, and lands on whoever is on call. |
| 8 | **DEFICIT** | **One supply line; its schedule is the calendar; its stock is the margin.** Supplied only by air: a weekly service flight ("a cancelled flight affects everyone") and two seasonal airlifts of bulk fuel; the kitchen holds 60 days of food; no regular sealift. Adjusted, **provisional** (the supply is unwritten, row 44): if Kunlun's warmth and charge arrive along its one road (row 30), what arrives in bulk before the dark months sets how long a lapse can be survived when demand peaks (CF-2). | R1 L152–154 | Row 56 **SUPPORTS** (in the parent); row 44 **SUPPORTS**; CF-2 **ADDS** (provisional) | (1) The line is single. (2) Its arrivals become the community's calendar, the most awaited day of the week (R1 L152). (3) The stock on hand (60 days, R1 L154) is the length of the lapse the place can bear; at Kunlun, *inference*, that margin is tested in the coldest, darkest stretch. |
| 9 | **STANDING COST** | **In deep cold, machines are kept running rather than stopped.** Vehicles run around the clock in winter, with wheel blocks instead of handbrakes; bulk fuel is lifted in twice a year. Adjusted: Kunlun's running parts (row 9) are a cost of the same kind; this is an independent real precedent for "keep it running" as cold-weather practice for machines. **It does not settle the frame's Proposed reading for robots** ("safer moving than resting", frame G0-5; RF-9 stays). | R1 L172, L153 | Row 9 **SUPPORTS**; row 12 / RF-9 bears on, does not settle | (1) Stopping is the hazard. (2) So running is continuous, and it burns fuel with no work done. (3) *Inference:* part of the dark-season draw is spent only on not stopping. |
| 10 | **GRUDGING TOLERANCE** | **Empty time is unprovided, and its cost is read as character.** Leisure is self-organized through clubs and a mess committee "to counter isolation"; morale is treated as a supply; and the place's own saying is "If you're bored up here it's because you're boring." Adjusted: Kunlun's resident outside the function (row 19) has no written place; with §22's free share of 43.6% (`DR-147` item 1), much of the city's time is not the function's. This pick gives `02` §3.2's stronger answer in a real place's own words. | R2 L136 | Row 19 **SUPPORTS**; row 48 bears on (no fill: see Cautions on scale) | (1) Free time is filled only by residents' own clubs (R2 L136). (2) Whoever joins none carries it alone. (3) The cost is read as the person's own failing, not the place's shape (R2 L136). |

*Pointers to reserved questions (no answer given):* the 1950 supply airdrop crash killed nine crew (R1 L138) and a 1991 supply flight
crash killed five (R1 L141); cairns stand at the station and the crash site, and survivors answered a roll call again at the 25th
anniversary (R1 L164). These bear on `DR-147` item 2(c) (early humans who died, among other causes, of "a lack of supplies") and on
`DR-148` / `DR-149` **as pointers only**.

*Divergence stated:* an all-temporary population whose institutions outlast every tour (R1 L175), arrival applause and departure roll
calls (R2 L144), and "tight bonds quickly" because stays are about six months (R2 L149) do not apply: Kunlun's residents at the height
are permanent, and the founding generation can still be resident (frame RF-4, as spine row 14 carries it).

### #60 · International Space Station partner crew allocation (an institution; its places are the station, Star City, Houston)

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 11 | **STRENGTH** | **A facility run jointly by two operators runs on one timeline and lends across the line.** "One integrated team with one Commander … under a single timeline"; when one segment's toilet, treadmill or food fails, the other's is used ("we consider the crew integrated and the resources integrated too"). Internally **this does not apply** (Kunlun is one population of one body type, row 33). It applies to the chamber outpost established and staffed jointly with the one neighbor on the highway (L203): a working tie between two parties needs one operating clock and an agreed command. **Provisional:** how the outpost was run is unwritten. | R1 L228; R3 L223 | Row 20 **NARROWS** (the oldest tie is a working tie: what it took to work); row 28 **SUPPORTS** | (1) Two operators, one timeline. (2) Each lends to the other when one side fails (R3 L223). (3) *Inference:* the tie holds by mutual reliance, which costs each party a share of control. |
| 12 | **DEFICIT** | **Does not apply here.** The pick's population is set by national quotas and shared credentials (medical, behavioral, language, conduct). Kunlun's origin rows are heritage rows, not shares; a row states the predominant origin, not purity, and no characterization may rest on gaps between rows (`DR-12`; brief §4 items 7–8); the selection rule is never read as a trait (contract RF-10, spine row 19). | R1 L217, L227 | Row 33 **leaves standing**; G8 untouched | — |
| 13 | **STANDING COST** | **The price of a share of use is a share of upkeep, paid forever and sometimes in kind.** Each partner pays "a percentage of common system operations costs … equal to the percentage of … utilization resources allocated to it"; "Staying in meant continuing to pay"; one partner pays in kind by barter; the law gives 50% of one partner's research capacity to outside users. Adjusted, **provisional**: Kunlun was set up in part through a joint agreement whose terms are unwritten (`DR-85`; Step 1 RF-4), and its outpost was jointly staffed (L203). On the real cases, a jointly founded facility carries a continuing contribution in proportion to use. | R1 L226, L235; R3 L229, L246; S1 L42 | Rows 22 and 43 **NARROWS** (who pays the upkeep: in the real cases, each party by its share); CF-4 / list item (b) **ADDS** (a statutory share is a booked form of outside service) | (1) A share of use is bought by a share of upkeep. (2) Leaving loses the use; staying means paying (R3 L229). (3) *Inference:* Kunlun's founding tie, if it follows this form, is a standing cost and not a one-time gift (REQ-3). |
| 14 | **STANDING COST** | **Keeping a remote station running takes a large share of working time (a real-world comparable for row 16).** Of 11 daily work hours, 2.5 go to exercise and 2 to planning; of the 6.5 left, about 41% went to research, 27% to vehicle traffic and 14% to maintenance (2014): by hand, research is about 2.7 of the 11 hours. Ny-Ålesund (#58): 15,564 research days of 29,337 overnight stays in 2024, by hand 53.1%. Stated flatly beside Kunlun's own baseline, 30.2% [DoI derivation], which leaves out the function's own continuity costs (rows 17–18). | R1 L237; S1 L42; R2 L66 | Row 16 **SUPPORTS** (comparable only; no rank) | (1) Upkeep claims much of the time. (2) The function gets the remainder. (3) *Inference:* the figure that matters is what upkeep leaves, not what the function claims. |
| 15 | **GRUDGING TOLERANCE** | **Going outside alone stays unforbidden at Kunlun, and in a lethal outside that keeps the cost private.** The real cases make outdoor work a two-person act ("NASA does not allow extravehicular activities to be performed with only one astronaut"; at #58, "in open terrain always at least two people" and backup arrangements between institutions). No admitted Kunlun line writes such a rule, so the reserve limit of row 12 stays private: nobody sees how near the lone watcher is to it. A pairing rule would be policy (Phase 7, `02` §3.3), not capability. | S1 L46; R3 L79; R2 L65 | Row 12 **NARROWS** (the cost is private only while the resident goes alone); CF-3 **NARROWS** | (1) Pairing makes the reserve visible to a partner. (2) Where pairing is practiced, the still watcher's cost is paid by two, since the partner waits too. (3) *Inference:* either way the act stays permitted and paid; pairing only changes who pays. |

*Divergence stated:* holidays chosen and split by nationality (R2 L213) do not apply (faith and holidays wait, `DR-140`; at the height
origin is ancestry, not identity). Sleeping quarters by segment (R2 L199) and the weekly shared meals (R3 L219–222) are not carried.

### #67 · Esrange, near Kiruna (sub-part: Kiruna)

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 16 | **STRENGTH** | **The range's value is that nothing else happens there, and it is defended.** The 5,600 km² impact area is kept "free of other exploitation", in a stated "shared interest" with herding; a mining proposal was opposed ("We cannot combine our security needs with mining activity in the zone"). Adjusted: what Kunlun's observing needs (row 2) is an empty, dark, still sky and an untouched ice surface; the emptiness around the instruments is a strength the city does not notice it has. | R3 L299, L302 | Row 2 **SUPPORTS**; row 24 **SUPPORTS** | (1) The asset is an absence. (2) The operator defends it against other uses and finds the one compatible user (R3 L299). (3) *Inference:* at Kunlun the instruments' only neighbors are the city's own residents, so the defense is turned inward (with item 1). |
| 17 | **DEFICIT** | **Does not apply here.** The range is a workplace whose permanent staff live in town and commute, and whose meals are fully served only during campaigns. Kunlun's residents live at the site; it is a city. | R1 L309, L317, L319 | — | — |
| 18 | **STANDING COST** | **A range's public service is booked as a base load, not done by disposition.** The range's occupancy must be at least 70% of capacity, counted by launches and balloon releases; its public mission is funded partly by five states paying a basic fee, topped up by per-project fees, which gives "a stable base load". Adjusted: Kunlun's service to the nation (the relay, the archive; row 13) would, on this form, be met as a counted, booked load. This is consistent with `DR-147` item 1 (26.2% mandated, §22). | R3 L293 | CF-4 / list item (b) **ADDS** (a booked form); row 13 **NARROWS** | (1) A fee buys a stable load. (2) A public target counts operations. (3) *Inference:* the outside need is met by a ledger, so a lapse would show in the count, not only "afterward, in the log" (row 54). |
| 19 | **STANDING COST** | **A place serving several work schedules has no single night.** "SSC may have multiple campaigns on base at the same time … they may be sleeping when you are not"; countdown screens show UTC. Adjusted: Kunlun's night is made by agreement (row 10); work whose clock is set by its counterparty (orbit for the relay; the sky for observing) runs on a second clock. | R1 L318, L339 | Row 10 **SUPPORTS**; RF-13 **ADDS** (two clocks: the city's agreed night and the work's external clock) | (1) The work's clock is the counterparty's. (2) Its keepers rest outside the common night. (3) *Inference:* they are out of step with the city's warmth and charge schedule, which is row 10's own third order, now with a cause. |
| 20 | **GRUDGING TOLERANCE** | **Other users are permitted and pay in interruption.** Herders keep the land but "lose access to land for hours or days" during launches; safety officers phone every herding village before each countdown; herders "see us as a problem rather than partners"; "as if we didn't exist". Adjusted: Kunlun has no prior users and no displacement (spine row 59, rulings L686), so the dispossession **does not apply**. The mechanism applies to residents' own uses of the outdoors outside the function: permitted, and interrupted when the function needs the ground or the sky. | R1 L335; R3 L299, L301, L303 | Row 27 **ADDS** (list item (a)); row 19 **ADDS**; row 12 bears on | (1) The function has priority on shared ground. (2) Other uses are interrupted without being forbidden. (3) The interrupted feel unseen (R3 L303). *Third step carried by the research.* |

*Divergence stated:* Kiruna's relocation for mine subsidence (R1 L325; R2 L267) and the lost reindeer routes (R2 L268) do not apply.
Kiruna's space upper-secondary school and the university campus near the range (R1 L321; R2 L265) are a counter-case for list item (d):
there, a teaching institution grew in the range's town. Recorded, not carried (Kunlun's formation of specialists is unwritten).

### #96 · Kourou (Guiana Space Center) (care: colonial history reported neutrally)

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 21 | **STRENGTH** | **Does not apply here.** The base's strengths for its town (port, hospital, water and roads built by the base; pay far above the regional average) belong to a base set beside an existing population. Kunlun's founders came to a site with no prior population (spine row 59, rulings L686), and its residents are one population. | R1 L393, L396, L412 | — | — |
| 22 | **DEFICIT** | **The half of the work sized to outside demand idles when that demand falls.** In 2020 the base had four launches against a sizing of 11–12 a year; about ten people left; "the real concern is the base's workload". Adjusted: Kunlun ranks first a purpose nobody above it asks for (astronomy, row 13); the work the nation needs (relay, archive) is the half sized by outside demand. | R3 L371 | Row 13 **NARROWS** (the parent-need half is the half whose load the city does not set) | (1) A facility is sized to a cadence set elsewhere. (2) When the cadence falls, capacity idles and people leave (R3 L371). (3) *Inference:* Kunlun's own-terms first purpose is the one part of its work no outside decision can idle. |
| 23 | **STANDING COST** | **Each operation imposes on shared ground and measures its own footprint.** Launch orders close the highway and ban fishing during the countdown (UNVERIFIED); after each launch the operator publishes the results of a sensor network across town and site (impact on people: not detected). Adjusted, **provisional**: Kunlun's products are records (row 14), and its ice and surface are records too; the city's own footprint on those records is something it would have to measure to keep them clean. | R3 L389 (UNVERIFIED), L390 | Row 14 **ADDS** (provisional); row 17 bears on | (1) Each operation has a footprint. (2) The operator measures and publishes it each time (R3 L390). (3) *Inference:* at Kunlun, keeping the record clean of the city is itself a record to keep. |
| 24 | **GRUDGING TOLERANCE** | **Provision follows the function.** In the workers' settlement: "once you're not working for the space center, you live in poverty"; "The rocket takes off, but we have no light"; a former operator speaks of "frustration that the Center does not bring everything the population expected". Adjusted: Kunlun's resident outside the function (row 19) is placed nowhere; with §22's free share of 43.6% (`DR-147` item 1), the pick shows the real shape of a place where what is provided follows the work. **The displacement and migrant-labor history behind the quotation is not carried** (Cautions). | R2 L332, L339 | Row 19 **SUPPORTS** | (1) Provision follows the work. (2) Those outside it live in the same place without it. (3) The cost is spoken of as a fact of life, not a decision (R2 L332). |

*Divergence stated:* the town laid out by job status (R1 L391), the carnival (R2 L357), the 3- to 6-year transfers (R1 L396) and the
per-launch bonus paid to every employee (R3 L369) are not carried: rank and pay economies are unwritten at Kunlun (Phase 3), festivals
wait (`DR-140`), and no earlier-state comparison runs in-run (`DR-136` item 6).

### #97 · Woomera, South Australia

| # | Quadrant | Contribution to Kunlun, adjusted | Lines | Spine, and how | Third order |
|--:|---|---|---|---|---|
| 25 | **STRENGTH** | **Electromagnetic quiet is a named asset.** The area is "one of the largest and electromagnetically quietest military test ranges in the world", and its "quiet electromagnetic environment" is named as a reason for more testing. Adjusted: with item 1, quiet is a real asset of sensitive work; whether Kunlun's observing or relay is interference-sensitive is unwritten (REQ-1). The developer's note on the site's "positioning for radio" (`DR-147` item 2(a)) shows radio was part of the site's early use. | R1 L461; S1 L92 | Row 2 **SUPPORTS**; row 24 **SUPPORTS**; list item (f) bears on | (1) Quiet attracts sensitive work. (2) More work brings more users (S1 L92). (3) *Inference:* the asset is spent by the success it attracts. |
| 26 | **DEFICIT** | **A place whose reason is a parent's program has its future decided elsewhere, and imports its basics.** A cabinet submission costed "winding down and mothballing Woomera"; "the future of Woomera as a viable community … remains in doubt"; water was piped from hundreds of kilometers away; base infrastructure "lacks redundancy and is prone to disruption due to the WPA's isolated location". Adjusted: the pass writes the height, so the decline is not written (`DR-136` item 6). The mechanism bears on Kunlun's parent-need half (row 13) and its supply (row 56). | R3 L463; S1 L73; R2 L396 | Row 13 **NARROWS** (with item 22); row 56 **SUPPORTS** | (1) The program is the parent's. (2) Its end would be decided by the parent (R3 L463). (3) *Inference:* at Kunlun, the half of the work the nation needs is the half the nation could withdraw; the half it ranks first is not. |
| 27 | **STANDING COST** | **Several users of one area keep different clocks, and the function's clock is unpredictable.** "Mining is a continuous operation"; pastoral income turns on timing; "First Nations groups often conduct cultural business over set periods"; testing is "intrinsically unpredictable"; notices go by email to every directly affected party. Adjusted: Kunlun's work clocks (observing by weather and sky; relay by counterparty) differ from the city's agreed night (row 10), and telling everyone affected is a continuing task. | S1 L88; R3 L454 | Row 10 **SUPPORTS**; RF-13 **SUPPORTS** | (1) Clocks differ by user. (2) The function's clock cannot be fixed in advance. (3) Notice is a continuing task (R3 L454). *Third step carried by the research.* |
| 28 | **GRUDGING TOLERANCE** | **Yielding to the function is unenforced and framed as a privilege.** No infringements or demerit points in eight years; "Access is founded on trust"; "Non-Defense users already alert Defense to any unusual activities"; "The WPA is a privileged place to live, work and visit"; pastoral families evacuate for "four or five failed attempts in a week", and compensation is slow and sometimes refused as a "handout". Adjusted: at Kunlun, residents' activity that yields to the instruments (items 6, 20) may be read in the same way, as the price of living at the instrument. | S1 L81–82, L89; R2 L404 | Row 27 **ADDS** (list item (a)); row 19 **ADDS**; row 42 bears on | (1) Users yield. (2) Nobody enforces it; trust carries it (S1 L81–82). (3) The cost is framed as the price of a privilege, so it is not perceived as a cost (S1 L82): `02` §3.2's stronger answer. *Third step carried by the research.* |

*Pointers to reserved questions (no answer given):* the prohibited area holds lands from which First Nations groups "were separated …
when the WPA was established in 1947" (S1 L70); they keep access for ceremonies and heritage protection (R1 L490); and a red-zone
inspection found missile debris about 50 m from sacred trees (R3 L451). For Kunlun, a place closed to one category of people that holds
that category's dead, these bear on `DEC-1201` as `DR-148` item 3 records it (the ban on human presence is a safety measure, not a
memorial; its legal form waits for the DCI) and on `DR-147` item 2(d) and `DR-149` **as pointers only**: whether any human may ever come
to the early humans' burial place is not asked or answered here.

*Divergence stated:* the closed town's pass, camera and radio rules (R3 L437–443), the nuclear-test history (R1 L467; S1 L69) and the
detention center (R1 L468) are not carried.

*G7 (this unit) by quadrant: STRENGTH 1, 7, 11, 16, 25 · DEFICIT 2, 8, 22, 26 · STANDING COST 3, 4, 5, 9, 13, 14, 18, 19, 23, 27 ·
GRUDGING TOLERANCE 6, 10, 15, 20, 24, 28 · does not apply 12, 17, 21.*

## Convergence inside this unit

*Places that share a root count once; places that reached the same practice independently, for the same reason, each count (`DR-141`
item 3; runbook L2620). Connection is checked only from the research; where the research does not check it, it is flagged.*

| # | Practice, and the reason | Picks and lines | Connection checked | Counts | Bears on |
|--:|---|---|---|---|---|
| C-1 | **Supplied from the parent, by scheduled bulk delivery; the delivery schedule becomes the community's calendar.** Reason: no local production at a remote site. | #59 weekly flight and seasonal airlifts (R1 L152–153); #58 cargo ship every ~6 weeks in summer, irregular in winter (R1 L78), a race timed to the supply boat (R2 L47), "full isolation" until the first mail plane (S3 L78); #97 water piped from far, infrastructure without redundancy (R2 L396; S1 L73) | No link found between the three operators (three states, three agencies). | **3** for supply from the parent; **2** for the calendar (#97 has no calendar line) | Rows 44, 56, 30; item (c) |
| C-2 | **Electromagnetic quiet as the protected asset of sensitive work.** Reason: interference degrades measurement or test. | #58 quiet zone for the geodetic antennas (R1 L65); #97 "electromagnetically quietest" range (R1 L461; S1 L92). #67's empty impact area (R3 L299) shares the practice of keeping ground empty, **for a different reason** (safety), so it is not counted here. | No link found between #58 and #97. | **2** | Row 2; row 24; item (f) |
| C-3 | **Other users permitted but made to yield to the function, paid in interruption.** Reason: the function's safety or sensitivity comes first. | #67 herders lose access during launches (R1 L335; R3 L299); #97 pastoral families evacuate during tests (R2 L404; S1 L89); #58 visitors kept apart and made to bring guards (R2 L46). | #67 and #97 are both rocket ranges and both had a link through one partner state's early range work (R1 L318, L465); whether their exclusion practices share that root is **not checked**: counted once. #58's reason is the science-first rule (R1 L27), independent. | **2** | Rows 19, 12, 27; item (a) |
| C-4 | **Never alone in a lethal outside.** Reason: a lone person's failure can be neither seen nor answered. | #60 no spacewalk alone (S1 L46); #58 "always at least two people" in open terrain, backup arrangements between institutions (R3 L79; R2 L65) | No link found. | **2** | Row 12; CF-3 |
| C-5 | **Free time filled by residents' own voluntary bodies, to counter remoteness.** Reason stated in each: isolation. | #58 the volunteer club and its committees (R2 L37, L47); #59 the mess committee's events "to counter isolation" (R2 L136); #97 the community paper "to build the sense of community, given its remote location" (R1 L472) | No link found. | **3** | Row 48 (no fill: scale, Cautions); row 19 |
| C-6 | **A daily measurement kept on every day, holidays included, by a very small team.** Reason: a series is a series only while unbroken. | #59 observatory operator on call (R3 L154); #58 the weather balloon "at any day … Christmas or New Year" (R3 L47) | Both are atmospheric observing; #59's is a Global Atmosphere Watch observatory (R1 L133); #58's network membership is not stated. A shared root in international observing programs is possible and **not checked**: counted once. | **1** | Row 17; CF-2 |
| C-7 | **Practice handed on by on-site overlap and written logs, not by a school on site.** Reason: the people change, the work must not. | #59 the operator trains the next operator and a co-op student every four months (R3 L154); #58 the acting station leader's online logbook (R3 L80), a cabin register in which each repair is signed by trade (R3 L38); #60 crews overlap at handover (R2 L199) | No link found among the three. #67's town school (R2 L265) is a counter-case. | **3** | Row 59 (capacity half); row 61; item (d) |
| C-8 | **A single named operator keeps the place running for the function's tenants.** | #58 the state company ("We run this city", R2 L34); #59 the contracted support firm (R1 L148); #67 the state range company (R1 L312) | No link found. | **3** | Row 47 (a silence, not filled: see item 5 of the next section) |

*Root shared across the unit, flagged for Stage B:* one space agency and its predecessor link #58 (a telemetry station 1967–74, R1 L36),
#67 (the range's founding and its special project, R1 L313, L340), #96 (the agency has used the site since 1975, R1 L382) and #60 (a
partner). Any practice that reached these picks through that agency counts once.

## What the unit could move in the spine

*Proposals for Stage B, never a rewrite. Each is weighed against the spine's list (a)–(g), rows 24–27 and 51–52, the named axis and the
deficit addresses.*

1. **(a) The grudging-tolerance quadrant (rows 27, 42).** This unit gives G7 six grudging-tolerance contributions (items 6, 10, 15, 20,
   24, 28). Two are new to the spine: **activity near the instruments, permitted and paid for in the record** (items 6, 20; C-2, C-3);
   and **yielding to the function, unenforced and framed as a privilege** (item 28; S1 L82). Two support existing rows with real places'
   own words (row 19: items 10, 24). One narrows row 12 (item 15). **Would move:** row 27 from "silent" to filled (provisional), and row
   42's "thinnest quadrant" toward a thinner gap.
2. **(b) CF-4 and row 13.** Every booked form in this unit runs against "a national need with no national mandate": a statutory 50%
   share (R1 L235; S1 L42), a share of operating costs equal to the share of use (R1 L226), a base fee from five states with an occupancy
   target (R3 L293), state grants and leases (R1 L43; R2 L66). No pick shows a remote facility serving an outside need with nothing
   booked. **Would move:** the reading of CF-4 under `DR-147` item 1 (26.2% mandated, §22), toward "the service is booked; who books it
   is the open question" (REQ-7 of the spine stays: §22 at its source). Row 13's divergence stands, NARROWED: the parent-need half is the
   half outside demand sizes and the parent could withdraw (items 22, 26).
3. **(c) The supply's address (row 56).** C-1 (three independent picks) supports "in the parent". Item 8 adds the structure a single
   line gives: a calendar of arrivals and a stock that sets the margin. **Leaves standing:** the address stays provisional; the supply's
   source is still unwritten (row 44; spine REQ-5).
4. **(d) Row 21's remedy and row 25 / row 61's address.** C-7 (three independent picks) shows practice formed elsewhere and handed on
   site by overlap and logs; #67's town school is a counter-case. **Would move:** row 61's provisional "diffuse" toward "elsewhere, with
   on-site handover" (Q-3); row 59's "nowhere at all" for the handed-down form **stands**; its capacity half gains a real form (records
   written for the next practitioner) for the Unrecognized Instrument (Step 3.6).
5. **(e) Rows 9 and 26, and the named axis's cost side.** Item 9 supports row 9 with an independent precedent (machines kept running in
   deep cold). C-8: in this unit the place-keeping is a named operator's trade (#58, #59, #67), and at #60 it is spread across the crew
   (maintenance 14% of crew time, R1 L237): both forms exist, with different visibility (`02` §3.1 question 2). Every pick here runs
   under a state authority or a state company (R1 L26, L133, L312; R2 L339; S1 L91), and two show that relation as a continuing cost
   (R1 L37; R3 L229): this supports holding row 26's authority note as a **standing cost** (spine Q-9). **Row 47 ("no author") is not
   filled:** the picks show that a keeper exists in real cases, not that Kunlun has one; who decides waits for Phase 7 and the DCI.
6. **(f) The shape (rows 51–52).** This unit adds standing costs the canon lacks (removal as export, item 3; keeping a quiet, item 5;
   measuring the city's own footprint, item 23; the share of upkeep, item 13) and grudging tolerances. **Reading W** (institutions
   withheld) is unaffected: G7 is not in W. **Reading F** stays **cost-dominant**, more firmly, and grudging tolerance becomes less thin.
   Several contributions sit on G2 or G3 objects (the air, the record, the relay), so Stage B counts them once with those generators
   where they only restate them (items 1, 7, 16, 25 with row 2 or 17).
7. **(g) The shared-root check.** Flagged above: the space-agency root across #58, #60, #67 and #96; a possible range-safety root between
   #67 and #97; a possible observing-network root between #58 and #59. Each is counted once until checked.
8. **The named axis** ("The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.")
   **stands.** Item 3 sharpens row 1's other face inside it: the cold keeps what the city would rather shed as freely as what it means
   to keep, so the keeping strength creates a removal cost. This is a proposal for the plain statement under the axis, not for the axis
   sentence.
9. **Deficit addresses.** Row 56 (in the parent): SUPPORTED (C-1). Row 58 (human presence, nowhere at all): **stands**; the #97 and #58
   pointers bear on the reserved question only. Row 59: stands (item 4 above). Row 60 (no road to the subnet's coast): silent in this
   unit. Row 61: see item 4. **No new deficit address is proposed.**
10. **`DR-147` item 2 (the early humans).** This unit offers no line on the early communications-node period. Its bearing is on
    `DR-147` item 2(c) ("lack of supplies", the #59 supply-crash pointer) and on the reserved post-mortem apparatus (pointers at #58, #59,
    #97), never as an answer.

## Cautions

**Transcriptions (costumed copies of the real place; not carried):**
- The one mess, the Saturday dress-up dinner, the knitting-and-wine evening and the farewell lineup (#58; R1 L74–75; R2 L48, L62):
  Kunlun's residents do not eat, and a whole-town custom of 35–180 people does not transfer to 148,497.
- Rotation, arrival applause and departure roll calls (#59; R2 L144, L149): Kunlun's residents are permanent at the height.
- A population set by quotas and credentials (#60; R1 L217): Kunlun's rows are heritage rows (`DR-12`; brief §4 items 7–8).
- A town laid out by job status (#96; R1 L391); a closed town with passes for everyone over 16 (#97; R3 L437).

**Vivid details that do not follow (not carried):** the stuffed hare and the long-lived goldfish (R2 L141; R3 L155); the shelters turned
into a wine bar (R2 L404); the coins on the rails and other pre-launch customs (R1 L251); the cabin floated out on a raft and
celebrated all weekend (R3 L39).

**Scale (applies to every pick).** The picks' populations run from 0 permanent (#59) and 35–180 (#58) to a peak of 6,000–7,000 (#97)
(R1 L24, L131, L459; S1 L67). Kunlun at Census I is 148,497 (band 4). Mechanisms are taken; town-wide customs are not, and the Band-5
decomposition into sub-locations, where such customs might sit, is deferred by ruling (`DR-4`).

**Sensitive histories, as the rounds report them (not carried):** the 1962 mine disaster and the government's fall (#58; R1 L35); two
fatal supply crashes (#59; R1 L138, L141); the 1965 expropriations, the workers' settlement and the 2017 blockade (#96; R1 L389, L392,
L414; R2 L332); the movement control of First Nations people by the range's patrol officer, the nuclear tests and the immigration detention
center (#97; R1 L466–468); the herding villages' description of the range's effect as "a form of structural violence" (#67; R1 L335).
The station-builder law (`DR-19`) and the no-prior-population ruling (rulings L686, spine row 59) mean none of these has a Kunlun
counterpart; only the mechanisms in the tables are taken.

**Facts the rounds left UNVERIFIED that a contribution leans on:** launch-day road closures and fishing bans at #96 (R3 L389), which item
23 uses only beside the SOURCED monitoring line (R3 L390). Item 25's "quiet electromagnetic environment" is SOURCED (S1 L92). The #58
year-round population (35 vs 45, R2 L488) and the #59 weather-station rotation (R2 L130) are unresolved; no contribution rests on them.

**WANTED documents that would change a contribution:**
- The SSC land-use agreement with the herding villages (R3 L523): would test item 20 (what the interruption costs, and whether it is
  compensated).
- The 2018 WPA review and the 2026 government response (R3 L520–521): would test item 28 (whether the trust framing holds under the new
  Rules).
- The MCOP crew-criteria text (R3 L519): item 12 (does not apply) would not change; item 13's share logic would not depend on it.
- The staff-college papers on the station at Alert (R3 L525): would test item 10 (morale and free time) and item 7 (on-call
  practice).
- The 2026 strategy for the research station at #58 (R3 L526): would test items 1, 5 and 6 (the quiet zone under strain).

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-1 | **Step 2 amendment** | CF-4 re-read under `DR-147` item 1 with this unit's booked forms (statutory share, share of operating costs, base fee with an occupancy target, grants and leases); row 13 NARROWED (the parent-need half is sized and could be withdrawn from outside). | items 13, 18, 22, 26 |
| HF-2 | **Step 2 amendment** | Grudging-tolerance candidates for row 27: activity near the instruments paid for in the record; yielding framed as privilege; going outside alone. All provisional. | items 6, 15, 20, 28 |
| HF-3 | **Step 2 amendment** | New standing-cost candidates for the shape: removal as export; keeping a quiet; the city's own footprint on its records; the share of upkeep of a joint facility. | items 3, 5, 13, 23 |
| HF-4 | **Step 2 amendment** | Pointers to the reserved question (how the robots handle death; the early humans' post-mortem apparatus; any monument), recorded as pointers only; the work itself waits until the DCI is fully complete (`DR-149`). | #58, #59, #97 pointers |
| HF-5 | **Step 3** | Physics: is Kunlun's observing or relay sensitive to radio interference, and do its residents or machinery emit near the instruments? Joins `DR-147`'s background physics point (the site's position for radio). | items 1, 5, 6, 25; REQ-1 |
| HF-6 | **Step 3** | The supply's form: continuous along the road or bulk and seasonal; the stock that covers the dark months. | item 8; row 56 |
| HF-7 | **Step 3** | The Unrecognized Instrument (Step 3.6): do Kunlun's records include logs written for the next practitioner, the real form of row 59's capacity half? | C-7; item 2 |
| HF-8 | **Phase 3** | Real-world comparables for the baseline: the station's time budget and the research-day share at #58; and the share of upkeep of a joint facility. After the spine's REQ-7 and REQ-8. | items 13, 14 |
| HF-9 | **Phase 4** | The resident outside the function, with §22's free share of 43.6%: unprovided time read as character (#59) and provision that follows the work (#96). | items 10, 24 |
| HF-10 | **Phase 5** | The joint outpost: one timeline, mutual lending and a continuing share of upkeep as the form of the oldest working tie. | items 11, 13 |
| HF-11 | **Phase 7** | Policies kept out of the capability frame (`02` §3.3): pairing outdoors; quiet rules near the instruments; closures for operations; waste rules; who keeps the clock and the second, work-set clock. Law waits for the DCI. | items 3, 5, 15, 19, 23, 27 |

## Reserved findings, requests and questions

### Reserved findings (RF)
- **RF-1 — The city may be the main threat to its own asset.** From #58 (data quality fell after 5G and tourist breaches, R1 L66) and
  #97 (quiet attracts more work, S1 L92). *Would decide:* whether row 2 needs a narrowing at Stage B. **Not adopted;** waits on REQ-1.
- **RF-2 — A real-world precedent for row 19's "personal choice" reading:** "If you're bored up here it's because you're boring" (R2
  L136). *Would decide:* the wording of row 19's shadow. **Not adopted** as Kunlun's own voice.
- **RF-3 — "The WPA is a privileged place to live, work and visit"** (S1 L82): a real framing in which a cost is read as a privilege.
  *Would decide:* item 28's place in row 27. **Not adopted.**
- **RF-4 — The cold keeps discards as freely as seeds** (item 3, *inference* from spine row 1 and R2 L72). *Would decide:* whether
  removal is a standing cost with an object. **Not adopted;** REQ-2.
- **RF-5 — The claim's word "subarctic" for #67** is neither confirmed nor corrected (R1 L309 gives the position only). No contribution
  turns on it.
- **RF-6 — `DR-147` item 1 replaces the free share used by spine row 19** (69.8% on Half B) with §22's 43.6%; this file uses 43.6% in
  items 10 and 24. *Would decide:* nothing beyond the spine's own re-read.
- **RF-7 — A shared root across four picks** (the space agency and its predecessor: R1 L36, L313, L340, L382). *Would decide:* the
  counting of any convergence among #58, #60, #67 and #96.
- **RF-8 — Scale divergence.** Every pick's population is between 0 and about 7,000; Kunlun's is 148,497. *Would decide:* that no
  town-wide custom is carried until the deferred Band-5 decomposition.

### Requests (REQ)
- **REQ-1 — Interference sensitivity.** Whether Kunlun's instruments and relay are sensitive to radio interference, and whether its
  residents or machinery emit near them. *Holds back:* items 1, 5, 6, 25. *Sensitivity:* moderate.
- **REQ-2 — What the city discards and where it goes.** No admitted line writes Kunlun's waste. *Holds back:* item 3 and its proposal
  for CF-9 and row 30. *Sensitivity:* moderate.
- **REQ-3 — The joint agreement's terms and the outpost's cost-sharing** (`DR-85`; Step 1 RF-4). *Holds back:* items 11 and 13.
  *Sensitivity:* moderate.
- **REQ-4 — The WANTED documents listed in Cautions** (R3 L519–526), each for the contribution named there. *Sensitivity:* low to
  moderate.

### Questions for the developer (Q)
*Every recommended answer is PROVISIONAL until the developer rules.*
- **Q-1 — Should removal (the export of what the city discards) be written as a standing cost of Kunlun?** **Recommended answer
  (PROVISIONAL):** yes, as a Stage B candidate tied to row 1's other face, held provisional until REQ-2 says what the city discards.
- **Q-2 — May "yielding to the instruments, framed as a privilege" enter row 27 as Kunlun's grudging tolerance?** **Recommended answer
  (PROVISIONAL):** yes, as a candidate beside row 12 and row 19, provisional; it rests on two picks (C-3, counted twice) and its own
  third step is carried by the research (S1 L82).
- **Q-3 — Does row 61's address move from "diffuse" to "elsewhere, with on-site handover"?** **Recommended answer (PROVISIONAL):** not
  yet; keep "diffuse, provisional", record C-7 (three independent picks) and the #67 counter-case as the evidence, and decide once the
  whole pick list's profiles are read at Stage B.
- **Q-4 — Do remote-station social mechanisms (one table, a whole-town volunteer club, farewell customs) apply at Kunlun's scale?**
  **Recommended answer (PROVISIONAL):** no, as town-wide practices; the mechanisms beneath them may be re-read at the sub-location scale
  once the Band-5 decomposition is run (`DR-4`).
- **Q-5 — To the orchestrator: two positional PROOF lines carry a national or regional adjective** (R1 L288, R3 L266). **Recommended
  answer (PROVISIONAL):** mark them EXEMPT, the conservative form the spine recommended at its Q-18; done below.

## PROOF blocks

*Note: the PROOF blocks for entries 5 (R1) and 7 (R3) are placed first, because each is followed by an EXEMPT line (standing line 5);
nothing follows the final QUOTE line. Entry 2's last admitted line, L636, is blank, so its LLAST field is empty.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 575
L1: # Kunlun_K11 — Inspiration place research, Round 1
LMID: 7. `ISS crew shared meals Russian segment US segment Friday dinner together tradition…` — no standing weekly dinner found.
LLAST: Incidental finds were written to `Reference/Real-World/Inspiration_Place_Research/slang_found/Kunlun_K11_R1_slang.md` (14 rows). None were placed in this file.
QUOTE: Vehicles are run around the clock in winter, with wheel blocks instead of handbrakes.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_R3.md
LRANGE: FULL
LINES: 531
L1: # Kunlun_K11 — Inspiration place research, Round 3 (gap-fill)
LMID: 10. `ESA pays ISS common system operations costs in kind European Service Module barter ATV NASA ESA astronaut flight opportunities agreement`: European Spaceflight (read); IISL paper redirected to a catalog (not followed).
LLAST: Incidental finds were written to `Reference/Real-World/Inspiration_Place_Research/slang_found/Kunlun_K11_R3_slang.md` (4 rows). None were placed in this file.
QUOTE: "The core operating hours in Alert are from 8:00 a.m. to 4:00 p.m. from Monday to Friday," with the operator "on call during all off hours (including weekends and holidays)" and remote monitoring every day.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: **Divergence stated is stronger than resemblance implied.**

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
QUOTE: **The city's past cannot be lost by neglect; its present record can.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K11.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K11`: Kunlun, candidate list (remote international research villages, ranges and shared-allocation bases)
LMID: - **#58** Ny-Ålesund, Svalbard // claim to test: A former mining village turned into an international research village, with radio-silence rules and national stations side by side (K6, K4). // care: none
LLAST: - **#97** Woomera, South Australia // claim to test: A rocket range town inside a prohibited area, with entry controlled for safety (K6). // care: none
QUOTE: Crew seats and time are shared in proportion to partner contributions: a population set by credentials and shares (K8).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 492
L1: # Kunlun_K11 — Inspiration place research, Round 2
LMID: 11. `"Multilateral Crew Operations Panel" ISS crew assignment principles document "International Space Station" crew criteria 2001 MCOP` (extended): ESA 2002 (read); SpaceRef 403.
LLAST: Incidental finds were written to `Reference/Real-World/Inspiration_Place_Research/slang_found/Kunlun_K11_R2_slang.md` (6 rows). None were placed in this file.
QUOTE: "No waste is burned or landfilled – everything must be sorted and shipped to the mainland."

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_S1.md
LRANGE: FULL
LINES: 163
L1: # Kunlun_K11 — Inspiration place research, Supplied-documents round S1
LMID: - **The unwritten rule:** "Non-Defence users already alert Defence to any unusual activities observed." The proposed principles say "Safety and security in the WPA is all users' responsibility" and "Access is founded on trust." "The WPA is a privileged place to live, work and visit." SOURCED pp. 42, 51.
LLAST: - Internal to D1: stay length (5 vs 6 months). Internal to D2: tourist permits per year (393 vs about 330).
QUOTE: "The WPA is a privileged place to live, work and visit."

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_S2.md
LRANGE: FULL
LINES: 164
L1: # Kunlun_K11 — Inspiration place research, supplied documents, round S2
LMID: - **5 November 1962 (p. 134):** after the accident, the first urgent telegram (*iltelegram*) reported "about 20 men" dead; "there was intense activity in the Telegraph in the following days." The plan links the event to the final end of mining and the fall of the Gerhardsen government in 1963. [K9, SM:man versus society]
LLAST: - New conflicts raised here: ESRO 1965 vs 1967; evacuation 29 August vs September 1941; first-year population (Part 6).
QUOTE: The plan judges the result: the barrack's family-home history "is lost," "interesting history from the second period has been chosen away," and the rebuilt porch is a hybrid without documented basis.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K11_Inspiration_Place_Research_S3.md
LRANGE: FULL
LINES: 195
L1: # Kunlun_K11 — Inspiration place research, supplied documents S3
LMID: - It burned coal "that could not be sold," and its ash and slag were used as fill for the camp's roads (p. 368). [K5, R]
LLAST: **Slang file:** incidental names found in the document were written to `Reference/Real-World/Inspiration_Place_Research/slang_found/Kunlun_K11_S3_slang.md` (6 rows). None are in this file.
QUOTE: "During the mine accident in 1962, Samfunnshuset was used for gathering the bodies found in the mine" (p. 267).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
