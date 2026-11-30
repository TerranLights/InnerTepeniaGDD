# Kunlun, Step 2 amendment, Stage A: G7 profile of research unit Kunlun_K03 (reader C)

## 0 · Reading log
- Output file created first, with Write. List file read: 7 entries, matching the brief's count and spans.
- Entry 1 (runbook) read, two Reads, spans 2540-2568 (29) and 2614-2624 (11) = 40 lines. First "# Step 2 — Build the spine" (2540); middle = 20th = 2559 "   > other quarantined them." (checked with sed; I first misplaced it at 2558); last = 2624 "it.**" (checked with sed). Line 2568 is blank (end of span 1, not positional).
- Entry 2 (generator file) read, four Reads: 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66) = 223 lines. First "# 2. The generator stack" (106); middle = 112th = 379 "A location's function is what it is *for*." (sed-checked); last = 636, BLANK (sed-checked).
- wc -l: spine 762; K03 input 11; R1 664; R2 591.
- Entry 3 (spine) read whole, in two Reads (1-385, 386-end). The Read display reported 763 lines; wc -l gives 762 and sed line 763 is empty, so the 763rd was the phantom line. 762 lines. First "# Kunlun — ULM Step 2: the spine" (1); middle = 381 "     conditions their work needs.** On the cost-dominant question" (sed-checked); last = 762 "| SP-24 | **The EXEMPT mark" (sed-checked). Key: §1.4 rows 24-27; list (a)-(g); rows 51-52 shape; addresses rows 56-61; axis row 64.
- Entry 4 (K03 input) read whole: 11 lines (wc 11). First "# Research unit `Kunlun_K03`"; middle = 6 "- **#7** Paranal Observatory and the Residencia"; last = 11 "- **#21** Special Astrophysical Observatory". Six picks: #7, #8, #13, #14, #15, #21.
- Entry 5 (R1) read whole, in four Reads (1-293, 294-478, 479-665; one oversized request refused by the tool and re-split). wc 664; the display's 665th is phantom (sed returns empty). First "# Kunlun_K03 · Inspiration place research · Round 1"; middle = 332 "9. `1994 fermeture Pic du Midi mobilisation" (sed-checked); last = 664 "RESEARCH COMPLETE 2026-11-29." Sections: #7 L18-129; #8 L132-248; #13 L251-348; #14 L351-445; #15 L448-530; #21 L533-616; FINAL L619-664 (WANTED L637-658).
- Entry 6 (R2) read whole, in three Reads (1-200, 201-400, 401-end). wc 591; display's 592nd phantom (sed empty). First "# Kunlun_K03 · Inspiration place research · Round 2"; middle = 296, BLANK (sed-checked); last = 591 "RESEARCH COMPLETE 2026-11-29." Sections: #7 L19-116; #8 L118-212; #13 L214-300; #14 L302-392; #15 L394-471; #21 L473-541; FINAL L543-591 (WANTED L573-589).
- Entry 7 (rulings) read, one Read, 2095-2121 = 27 lines. First "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle = 14th = 2108 "| | |" (sed-checked); last = 2121 "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203`" (sed-checked). DR-147 item 1 moves the labor figure to §22 (bears on list (b), CF-4); item 2 the early humans; DR-148, DR-149 reserve the post-mortem apparatus until after the DCI.
- All 7 entries read. No graph-tool notice appeared in any tool result this session; none was acted on.

---

## Canon opened

The brief and the list agree: 7 entries, the same files, the same spans. Each was read at its exact path with Read, one Read per
admitted span; whole files were read whole (in pages where the tool's size cap required it).

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K03.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K03_Inspiration_Place_Research_R1.md` | FULL, 1–664 | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K03_Inspiration_Place_Research_R2.md` | FULL, 1–591 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Not opened:** everything off the list, including the city's culture, robot-culture, personality, megasheet and vision files, the
  symbol files, the industry sheet's §22 (named by entry 7; not on this list), the contract, the frame, Step 1, the physiology files,
  `Test_Runs/`, the memory folder and the graph output. No web research was done.
- **Exposure:** the rulings span names other people's stocks and a file path; the R1 and R2 rounds name many real places. Read as
  ruling or as pick research only; nothing about any other location of this universe is carried beyond Kunlun's own relations.

**Generators used:** **G7** only (real-world inspiration), as the spine cites it: contract `00.1_Step_MINUS-1_Input_Contract.md` L250
(spine L88: "deferred to Step 3 in the contract; profiled here provisionally"), now run on one researched unit under `DR-138` item 2
(brief §4 item 11). The spine's G2, G3, G4, G5 and G8 rows are read only as the targets each contribution bears on.

---

## Claims tested

| # | Row | Place | Claim to test (entry 4) | What the rounds found | Grounds |
|--:|---|---|---|---|---|
| 201 | #7 | Paranal Observatory and the Residencia | A staff residence half-sunk into a desert mountain, with a garden and pool to humidify the air: a designed refuge in a hostile site. | **CONFIRMED in substance; CORRECTED in siting.** The garden and pool keep humidity in for people at one of the driest sites; the building is set into a ground depression at the Base Camp (2,456 m), not half-sunk into the summit, and it is also a working building (offices, canteen, cinema, library). | R1 L21, L31, L43 |
| 202 | #8 | Cerro Tololo and La Silla | Mountaintop observatory communities run on rotation from a lowland base town, with a road as the only link. | **CONFIRMED in shape; CORRECTED in detail; rotation NOT SETTLED.** Both are run from a base town; Tololo has one guarded gate for all motor access. La Silla had a 1974 airstrip and its first base camp at a well-fed oasis, so the road was not its only link. Tololo's day staff commute daily and its night staff sleep in the summit dormitory for runs of several days; a fixed rotation length was not found. | R1 L135–137, L194; R2 L125, L129 |
| 203 | #13 | Pic du Midi de Bigorre | A summit observatory where astronomers once wintered, later kept alive by opening to public visitors. | **NARROWED.** The winterers were mostly meteorologists and employees, not astronomers. Opening to the public did keep it alive after the closure threat, but amateurs, private money, the university and the State also carried it. | R1 L254–256; R2 L251 |
| 204 | #14 | Lick Observatory, Mount Hamilton | In its early decades, a resident summit community of astronomers and families, with its own school and supply run. | **CONFIRMED; school founding NOT SETTLED; size partly settled.** On-site housing for researchers, families and staff from 1887; a one-room school to eighth grade closed in 2005 (page-level source refused; the date is from an encyclopedia); water hauled up before the waterworks; about fifty year-round residents in the 1900s–1940s (a historian's estimate). | R1 L355–358; R2 L309 |
| 205 | #15 | Mount Wilson Observatory and its "Monastery" | Astronomers lived in a summit dormitory nicknamed the Monastery, under house rules that historically barred a category of people. | **CONFIRMED as to the category (women); CORRECTED as to the rule.** No written rule was found; the observatory's own history says there was no formal prohibition, only a scheduling practice justified by "nowhere suitable to stay," into the 1940s, with the documented end in the mid-1960s. | R1 L451–454; R2 L413 |
| 206 | #21 | Special Astrophysical Observatory, Nizhny Arkhyz | A mountain settlement built to house the staff of one giant telescope. | **CORRECTED.** Two giant instruments, not one (the 6 m optical telescope and the RATAN-600 radio telescope), and the settlement was built on a site with a 10th-century hillfort and churches. | R1 L536–539 |

---

## G7 by pick and quadrant

*Every contribution is a statement about Kunlun at its height (Census I, 148,497 robots; no humans), adjusted to its own physics,
function, founding and network as the spine states them. "Inference" marks a step the research does not itself take. Spine rows are
the spine's own numbers; (a)–(g) are its §1.4 list.*

### Pick #7 · Paranal Observatory and the Residencia

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 207 | **STRENGTH** | The humidity strand **does not apply here**: the garden and pool supply moisture to human bodies, and the spine draws no consequence from dry air because no admitted line says what Kunlun needs water for (row 6). **What carries is the light-tight building:** the Residencia was built light-tight with centralized light control, and a curtain closes its dome at sunset. Adjusted: a city's warm interior can be built so that its light stays in, which is what would let a city of 148,497 share its site with an instrument that works in the dark. | R1 L21, L31, L54 | Row 2 (the air an instrument, the dark continuous) and CF-2: **ADDS** (no spine row speaks of the city's own light) | (1) The interior can be sealed against light. (2) So the city can sit on its own observing site. (3) *Inference:* the city's buildings, not its sky, decide whether the dark season stays usable. |
| 208 | **DEFICIT** | "Almost nothing grows outside"; at first everything, water, food and spare parts included, was trucked in and diesel motors made the power; water still comes by one or two truckloads a day; the site ran its own turbines and generators until 2017, was then tied to the national grid by a line (page-level source not read), and added a solar plant in 2022. Adjusted: Kunlun's site likewise gives no warmth or power of its own (row 7). The pick's remedy runs to a line from the national grid, which **supports the "in the parent" address** in shape; its latest local remedy, solar, **diverges**: at Kunlun it would produce in the ~133 days of midnight sun and nothing in the ~131 days of polar night, the coldest stretch (row 4). | R1 L28, L33, L37, L38 | Rows 7, 38, 56: **SUPPORTS** ("in the parent"); RF-8: **SUPPORTS** (the dark withholds sun) | (1) Solar is the pick's newest local answer. (2) At Kunlun it fails in the season of greatest demand. (3) So on this parallel the dark-season load falls to the line or to stores laid in (row 7). |
| 209 | **STANDING COST** | **Keeping the dark.** Paranal's everyday rules: blinds closed after sunset in rooms and offices, checked by staff; only parking lights on vehicles; flashlights pointed at the ground; at night pedestrians wait for vehicles, no walking on roads after sunset; noise kept down because "Observatories are 24 hour operations." Adjusted: at Kunlun the polar night is the observing season (CF-2), so a city on its own observing site must keep its light down every night of ~131 days, a task that regenerates as soon as it is done (`02` §3.1). Who pays: every resident, distributed and invisible, as with warmth (row 8). *Conditional:* whether Kunlun's residents need light to move outdoors is unwritten (Q-201); the cost is stated as the instrument's need, not as a fact about residents' sight. | R1 L54, L71, L73; R2 L62, L63 | CF-2, rows 8 and 10: **ADDS** a standing cost the spine lacks; list (e): **ADDS** | (1) Dark-season light is kept down. (2) So outdoor movement in the observing season is done dim. (3) *Inference:* the season of the heaviest work and heaviest draw (CF-2) is also the season the city keeps its own lights down. |
| 210 | **GRUDGING TOLERANCE** | Paranal caps anyone's continuous stay on the mountain at 15 days and requires a medical exam and a day and night of acclimatization below 3,000 m: written limits set by the human body. **Does not apply as written:** altitude does not bind a robot (L91, row 3), and Kunlun's people live at the site. **What it shows by contrast:** the limit that does bind at Kunlun, time outdoors in the cold, is private and unwritten (row 12); the pick shows what its written form looks like, and a written cap would be a policy for Phase 7 (`02` §3.3), not a tolerance. So row 12's tolerance holds exactly as long as no such rule is written. | R1 L35, L78; R2 L65 | Row 12, CF-3: **NARROWS** (the tolerance stands only while unwritten) | Silent beyond the second step. |

### Pick #8 · Cerro Tololo and La Silla

*Shared root, checked:* Tololo is managed by NOIRLab and funded through the NSF (R1 L186), the institution named by the city's official
pick 1 (spine L98); La Silla and Paranal share one operator and one safety manual (R2 L55, L61). See (g) below.

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 211 | **STRENGTH** | The real observatories had to win protection for their sky and land from others: one guarded gate for all motor access, an "Area of Scientific Interest" decree against mining, regional and then national lighting law grown out of the observatories' needs, and a host-nation share of observing time booked by a 1968 agreement. **Divergence stated:** Kunlun has by physics what these had to win by law. No human can be present (L91), and its one road reaches one neighbor (row 29), so no outside party stands near enough to light its sky. Its dark sky has no outside threat, only an inside one (row 209). | R1 L136, L157, L179, L194; R2 L162 | Rows 3, 5, 29: **SUPPORTS** (as protection); row 211 pairs with 209 | (1) No outside party can light Kunlun's sky. (2) So any dark-sky discipline is the city's own. (3) The record's dark-season quality has no outside villain: whatever spends it is authorless and local (`02` §3.2). |
| 212 | **DEFICIT** | **The base-town rotation does not apply here**, because Kunlun's 148,497 residents live at the site (row 63) and no admitted line gives it a lowland base; the one neighbor on the highway is a working tie (row 20), not a base. Storms that cut the access roads and emptied the summits (Tololo and Pachón in July 2026, La Silla left in safe state) **do not apply to the site either:** Kunlun's air is calm and its sky does not white out (row 12). What the road meets beyond the site is unwritten (contract REQ-12, as row 30 cites it). | R2 L125, L126, L132 | Rows 20, 29, 30: **SUPPORTS** (the one road; no base) | Silent. |
| 213 | **STANDING COST** | **Two rhythms, one site.** Tololo's day crew rides up at 6:30 and leaves at 4:30; the night crew naps in the summit dormitory; La Silla serves a self-service midnight meal for night workers. Adjusted: an observatory city keeps two schedules. At Kunlun every rest must be taken warm (row 8), so night workers need warm rest during the city's clock-kept day. *Meals do not apply* (dishes wait for the cultural synthesis, `DR-140`; robots' intake unwritten). | R1 L161; R2 L125 | Row 10 and RF-13: **SUPPORTS** (the night is held differently by different people) | (1) Night workers rest when the city works. (2) Their rest needs warmth at a different hour. (3) *Inference:* the warm interior never sleeps all at once, so the warmth load spreads over the clock rather than peaking in one shared night (RF-207). |
| 214 | **GRUDGING TOLERANCE** | The estancia's goat-herding families were allowed to stay on the observatory's reserve after its purchase, unprovided ("without electrical connections"), and have gradually left for better-paid work in town. **The herders do not apply:** no prior population lives at Kunlun's site (spine row 59, rulings via Step 1 row 30; L91). **The mechanism does:** permitted, unprovided, and drifting away. That is row 19's resident outside the function, and row 35's population held only by attraction. | R1 L156; R2 L140 | Rows 19, 35: **SUPPORTS** (the mechanism only) | Silent beyond the second step. |

*Also recorded, not profiled at height:* La Silla now has "only a few people" on "an urbanised site meant for a much larger population,"
with its gym, clubhouse and soccer field mostly disused (R1 L187; R2 L130, L131). **Does not apply in-run:** the pass writes Kunlun at its
height (brief §4 item 10).

### Pick #13 · Pic du Midi de Bigorre

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 215 | **STRENGTH** | Very stable air on an isolated summit, and **one summit serving sky and signal at once** for decades: domes, a broadcast mast, meteorology, air navigation and telecommunications in shared buildings, under split ownership (the State and the university for science; a joint syndicate for access and visitors; the broadcaster for its building). Adjusted: Kunlun's own lines put astronomy and the relay to orbit on one site (rows 13–14); the pick shows that arrangement working. *Counts once with G3's root* (list (g)). | R1 L263, L278; R2 L219 | Rows 14, 28: **SUPPORTS** | (1) One site, two uses. (2) The pick separated them by building and owner. (3) At Kunlun both uses are the city's own, so the separation the pick made by ownership falls inside the city: the relay and the observing both run against the shared night (RF-13). |
| 216 | **DEFICIT** | **More sky than observers.** "La disponibilité des observateurs est le facteur limitant"; when the 2 m telescope's nights rose from 240 to 320 a year, the schedule could not be filled by staff, doctoral students and students. Adjusted: Kunlun's polar night gives ~131 continuous dark days (rows 2, 4), and its weather never stops outdoor work (row 12), so its binding limit on the record is hands, not sky. The winter isolation, illness and weekly mail of the 1930s staff (2–4 people) **do not apply** (human bodies; a city of 148,497). | R1 L255, L275, L276, L286; R2 L227 | Row 15 and CF-2: **ADDS** (the deficit is observers' time); row 54 ("recoverable? no"): **SUPPORTS** | (1) More dark nights than observers. (2) Nights go unobserved for want of people, not weather. (3) An unobserved night is lost for good (row 54), so the gaps in Kunlun's record would be gaps of people, never of weather: a lapse with a resident's name on it, not the sky's. |
| 217 | **STANDING COST** | **A store sized to the longest cut, and clearing done as a second duty.** In winter the summit holds reserves "for 300 people for fifteen days"; wind once stopped the cable car and held astronomers on the summit for weeks; supply by mule and porters roughly doubled the cost of materials; guide-lecturers also fill in on the cable car and clear snow. Adjusted: on admitted lines Kunlun's one road is Hwy 37 (row 30, provisional), so a store against the line's failure is a cost any single-line place carries. **Where the store is material, Kunlun's cold keeps it for nothing (row 1); only its renewal costs.** Where it is charge, no admitted line says how it is held. And clearing, which row 11 leaves without a payer, is in the pick folded into other trades' duties. | R1 L269, L281; R2 L224, L228 | Rows 1, 7, 30: **SUPPORTS**; row 11 and row 43 (who pays the distributed costs): **ADDS** one real form | (1) A single line can be cut. (2) A store is kept against the cut. (3) The size of the store sets how long the city outlasts a cut, and at Kunlun the material half of that store is kept by the cold for free (the axis, row 64). |
| 218 | **GRUDGING TOLERANCE** | **Public opening does not apply here:** no human can visit (L91; brief §4 item 2), and no admitted line writes robot visitors (silent). **What carries is the amateur observer.** To fill nights the staff could not, the observatory widened recruitment to amateurs (an association, missions of a week, a pro/amateur split of time, after training in the summit's rules of life). Adjusted: Kunlun's resident outside the function is permitted and placed nowhere (row 19). On this parallel the watch's unfilled nights (row 216) are where such a resident could be placed: the shadow may hold a use. **A candidate for Step 3.6, never adopted here** (row 67). | R1 L256, L286; R2 L227 | Row 19: **NARROWS** (unprovided, but possibly needed); rows 55, 67 | (1) The watch has more nights than specialists. (2) It draws on people outside the profession, trained on site. (3) At Kunlun the line between specialist and resident would blur, and the resident "with no written place" would become the watch's reserve (Step 3.6 to test). |

### Pick #14 · Lick Observatory, Mount Hamilton

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 219 | **STRENGTH** | "The world's oldest residential observatory," permanently occupied since 1887. Today a resident astronomer handles telescope problems around the clock, and staff live beside the instruments. Adjusted: Kunlun is wholly residential. The pick shows a record kept unbroken for over a century by keepers who live at the instrument. | R1 L355, L362; R2 L321 | Row 14's third step (an unbroken series over long spans): **SUPPORTS** | (1) The keepers live at the instrument. (2) Faults are met at any hour. (3) Continuity comes from residence, which Kunlun has in full. |
| 220 | **DEFICIT** | **The scholars left; the mountain kept working.** In 1966 the astronomers moved homes and offices to a new university campus, and the mountain became a staff-and-technician community ("None of us wanted to go"). Adjusted: the city's own pick 4 leaves out the university setting (row 25). On this parallel an observing mountain without a campus is a real working form: the instruments and their keepers stay, and the teaching institution is elsewhere or nowhere. *A statement about the parallel only, never a claim that Kunlun lacks learning* (Q-8). | R1 L392; R2 L320 | Rows 25, 61: **NARROWS** (the missing setting does not stop the work) | Silent beyond the second step. |
| 221 | **STANDING COST** | (a) **The gift that built it could not keep it:** Lick's bequest paid for building, leaving under $125,000 for an endowment against running costs "not less than $20,000 a year"; in 2013 the university planned to end funding, then reversed. (b) **An instrument's upkeep on a cycle shorter than a rest:** liquid air topped up "every 30 minutes, 24 hours a day." (c) **The cost that outlasts the function:** when the telescopes shut in March 2020, the observatory still committed to "safe water, power, heat, and access to mail and the internet" for residents. (d) **A distributed cost made a duty:** support staff were contractually required to serve in the volunteer fire brigade and complained of the long hours; outside help was 15 to 45 minutes away. Adjusted: (a) Kunlun's inheritance holds only while kept up (row 22); (b) instruments, not only the relay, may need someone awake through the clock-kept night (RF-13); (c) at Kunlun warmth and charge continue when the work stops (rows 8, 55); (d) one real answer to who pays a cost nobody names (row 43). | R1 L372, L390, L397; R2 L316, L320 | (a) row 22: **SUPPORTS**; (b) row 9 and RF-13: **SUPPORTS**, extends RF-13 from the relay to the instruments; (c) rows 8, 39, 55: **SUPPORTS**; (d) row 43: **ADDS** | (b): (1) Upkeep cycles shorter than a rest. (2) Someone is always awake for it. (3) At Kunlun that someone is outside the city's shared night by the nature of the work, not by choice. |
| 222 | **GRUDGING TOLERANCE** | **Keeping the other clock.** "Staff work day and night shifts and do not always see each other often." Lodging is charged "per bed, not per room," dormitory costs were raised, and meal service ended. Adjusted: at Kunlun whoever keeps the watch through the clock-kept night is out of step with the city's warmth and charge (row 10 (3)). The pick shows the price is paid in company: permitted, unforbidden, and read as part of the job. Visitor rules (one night a week) **do not apply** (no human visitors). | R1 L370, L376; R2 L314, L345 | Row 10's third step: **SUPPORTS**; row 27 (G7 tolerance silent): **ADDS** | (1) Night keepers live on another clock. (2) They see the rest of the city seldom. (3) The cost reads as the job's, not the place's (`02` §3.2's stronger answer). |

*Recorded as a pointer only:* the founder is buried in the base of the great refractor's pier (R1 L363): see RF-201.

### Pick #15 · Mount Wilson Observatory and its "Monastery"

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 223 | **STRENGTH** | Steady air above the inversion layer; and a dormitory **built for two rhythms**, its long wing split into "day" and "night" sections for solar and night observers. Adjusted: the steady air counts once with G2 and G3 (row 2). The split dormitory is the pick's spatial answer to two schedules (row 213). | R1 L460; R2 L399 | Row 2: **SUPPORTS** (one root); row 10: **ADDS** (a spatial form of the made night) | Silent beyond the second step. |
| 224 | **DEFICIT** | **The observatory drowned by its neighbors' light.** City light "made new discoveries through those telescopes virtually impossible"; the 100-inch closed in 1984–85. Adjusted: no outside city lies near Kunlun (row 211), but Kunlun is itself a city of 148,497 at about 9,900 per km² on its own observing site (row 63). The pick is the failure case of row 209: a dense population beside a dark-sky instrument. **A deficit candidate the spine lacks:** the city and its first function want opposite things of the night. | R1 L480 | CF-2 and row 13 (astronomy first): **ADDS**; row 209 | (1) A city's light grows with the city. (2) At its height Kunlun is as large as it will be. (3) Whether its dark-season sky survives its own population is decided by self-discipline alone (row 211). |
| 225 | **STANDING COST** | **The watch has no day off, and when the order lapses it is carried by those who choose it.** "The Observatory never closed for holidays, not even Christmas"; an astronomer with no children took the holiday nights for a colleague; mornings were kept quiet because night staff slept. After the parent closed the 100-inch, the institute ran on three paid employees and volunteers for "everything else," with 85% of its budget from private sources. Adjusted: Kunlun's continuity regenerates without a pause (row 17); the picks show the chosen half of the keeping (row 55) carried, when its order lapsed, by volunteers. *Holidays as such wait (`DR-140`); only the continuity is used.* | R1 L467; R2 L402, L407, L418, L427 | Rows 17, 55: **SUPPORTS**; HANDED FORWARD row 65 ("how it avoids lapse"): **ADDS** a real case; row 43: **ADDS** | (1) The watch cannot pause. (2) When the order lapsed, the keeping passed to those who chose it. (3) At Kunlun a lapse of the chosen half need not end the record if residents outside the function take it up (row 218): Step 3.6's question. |
| 226 | **GRUDGING TOLERANCE** | **Permitted, but housed cold.** Women were kept from observing by an excuse of lodging, not by a written rule; a woman astronomer in the mid-1960s "stayed in an unheated cottage without hot water while men stayed in the heated Monastery." **The exclusion's object does not carry:** Kunlun's closure to humans rests on physics (L91) and is a safety measure, never a pretext (`DR-148` item 3, recording `DEC-1201`); prohibitions go to Phase 7 (`02` §3.3). **The form of the cost does carry.** At Kunlun warmth is the scarce thing (row 8), so a tolerance can live in where a resident's rest is taken: permitted anywhere, paid in cold by whoever rests outside the warm interior. Who that would be is unwritten (rows 43, 47); nothing here names it. | R1 L454; R2 L413 | Row 27 (G7 tolerance silent) and list (a): **ADDS**; row 8 and the axis (row 64): **SUPPORTS** | (1) Access is granted and warmth withheld. (2) The cost reads as a limit of the facility, decided by no one ("a logistical excuse"). (3) At Kunlun the same cost would read as a fact of the place, the shadow `02` §3.2 asks for. |

### Pick #21 · Special Astrophysical Observatory, Nizhny Arkhyz

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 227 | **STRENGTH** | **The settlement as the instruments' household, and the cold the instrument wants.** A settlement was built for two large instruments, and one budget kept both instruments and village ("The existence of the village, where the staff lives, was also supported through this funding"). Inside the 6 m telescope's dome the temperature is kept the same as outside so the mirror does not fog. Adjusted: Kunlun is a whole city organized around its instruments (rows 13–14). Its instrument spaces need the cold the site gives for nothing (row 1). | R1 L537–539, L552, L564 | Rows 1, 14 and CF-1: **SUPPORTS** | (1) The instrument wants the ambient cold. (2) At Kunlun that cold is free. (3) The instrument's half of the city costs nothing to keep cold; only the residents' half costs (CF-1). |
| 228 | **DEFICIT** | **When the energy bill outruns the budget.** In 1992 prices rose "30-100 times"; fuel and electricity alone were expected to cost 60–80 million rubles against a budget of about 40 million; "We have stopped all innovations and big research programs"; "We have very limited communication with the outside world now"; the observatory offered half its observing time to an international partner. Today the budget covers only operation. Adjusted: Kunlun's supply source is unwritten (REQ-5). The pick shows the deficit's characteristic failure: the program and the outside contact are cut first, and the keeping survives. | R1 L569, L570 | Row 56, CF-2's third step, row 55: **SUPPORTS**; CF-9: **SUPPORTS** | (1) Energy outran the budget. (2) Research and outside contact were cut first. (3) The institution offered its instrument time outward to be kept. At Kunlun what the city can offer in a lean year is what it sends out (records, contact, observing time; CF-9). |
| 229 | **STANDING COST** | **Tending is cold work.** Observers once worked nights in the cold prime-focus cabin, "harmful to health"; engineers, electricians and mechanics stay on duty at the telescope while astronomers observe remotely from the village; a cloudy night's allocation "burns" without compensation. Adjusted: at Kunlun the instruments' spaces stay at ambient cold (row 227), so their tending is done in the cold by a named, present trade (row 9). And a lost night stays lost. | R1 L552 | Row 9, row 12 and CF-3: **SUPPORTS**; row 49 and REQ-11 (layout): **ADDS**; row 54: **SUPPORTS** | (1) The instrument stays at ambient cold. (2) Its tending is cold work. (3) The city is divided by a temperature line, between where residents rest and where the instruments stand, and every tending trip crosses it (row 12: outdoors as a place crossed). |
| 230 | **GRUDGING TOLERANCE** | **The resident the settlement was not built for.** Of about 650 residents, "about half work on the telescopes; the rest are relatives of staff and people with no connection to astronomy"; "сейчас нет аптеки, далеко вокзалы, мало рабочих мест" (no pharmacy now, the stations far, few jobs); "there is almost nowhere to eat." Young scientists are hard to keep, and many mid-career colleagues left for material reasons. Adjusted: whether robot residents have kin is unwritten, so the "relatives" strand does not carry. The mechanism carries: in a place built for one function, the resident it does not hold is permitted and unprovided (row 19); and when material conditions fall, even the specialists leave (rows 35, 40). | R1 L543, L551, L553; R2 L481, L485 | Row 19: **SUPPORTS** (a real case); rows 35, 40: **SUPPORTS** | (1) The settlement provides for the function. (2) Those outside it find few jobs. (3) When conditions fall, the pull that drew the specialists (L179) runs in reverse. |

*Recorded as pointers only:* the settlement stands by a 10th-century hillfort and churches that draw pilgrims (R1 L538, L558; R2 L488):
see RF-204.

---

## Convergence inside this unit

*Rule (`DR-141` item 3; runbook L2620): unconnected places doing the same thing **for the same reason** each count; places sharing a root
count once; connection is checked, not assumed.*

| # | Practice | Picks and lines | Same reason? | Connection checked | Counts as |
|--:|---|---|---|---|---|
| CV-201 | **Light kept down for the instrument** | #7 (R1 L54, L71; R2 L62–63); #8 La Silla (R1 L193), the region's lighting law (R1 L179); #13 the dark-sky reserve, over half of 250 communes switching street lights off 23:00–06:00 (R1 L294; R2 L247); #14 the valley city's street-light choice (R1 L385, UNVERIFIED at page level); #21 the checkpoint against fires by the telescope (R1 L574) and a reported protection zone (R2 L503, UNVERIFIED); #15 as the failure case (R1 L480) | Yes: artificial light degrades observing | #7 and #8 share one operator's rules for two sites (R2 L55, L61) and one national lighting law (R1 L179): **once**. #13, #14, #21: different countries, operators and laws: independent. | **4 independent** (the #7/#8 group once; #13; #14; #21), plus #15 as negative evidence. #14's and #21's are partly UNVERIFIED. |
| CV-202 | **Day and night rhythms housed or governed apart** | #15 day and night wings, quiet mornings (R2 L399, L402); #7 noise rule for a 24-hour operation (R1 L73; R2 L63); #8 day crew commutes, night crew naps at the summit (R2 L125); #14 day and night shifts that seldom meet (R2 L314) | Yes: round-the-clock work with people resting at different times | Four operators (Carnegie and its successor; ESO; AURA; the university); no shared root found | **4 independent** (#7 and #8's La Silla would be one; Tololo is AURA's) |
| CV-203 | **In a crisis the work stops and a caretaker crew keeps the systems** | #7 21 people at Paranal, 5 at La Silla, a "manager on duty" (R2 L29); #15 four stayed to assist fire crews (R2 L465); #14 water, power, heat, mail and internet kept for residents while telescopes shut (R2 L316); #8 Pachón evacuated in 2026 (R2 L126; its 2022 five-person stay UNVERIFIED) | Yes: the site's systems must be kept though the function stops | Separate operators | **3 independent** (#7, #15, #14); #8 not counted (unverified as a caretaker stay) |
| CV-204 | **A keeping carried by volunteers and associations after the parent's order lapsed** | #13 amateurs, private money, the syndicate after the State's closure threat (R1 L256, L286; R2 L227, L251); #15 volunteers for "everything else" after the parent closed the 100-inch (R1 L467; R2 L414, L418); #14 the Friends' relief and programs, benefit concerts, after the funding threat (R1 L377, L390; R2 L323) | Yes: the funding parent withdrew, threatened to, or could not fill the work | Three countries or institutions; independent | **3 independent.** The visitor-revenue leg does not carry to Kunlun (no human visitors); the volunteer leg may (rows 218, 225). |
| CV-205 | **One supply line, and a store on site against its cut** | Single line: #7 (R1 L33, L38), #13 (R1 L269), #14 (R1 L358), #15 (R2 L407), #21 (R1 L551). Store against the cut: #7 on-site stock in the July 2026 front (R2 L30), #13 reserves for 300 people for 15 days (R2 L224); #15 a family snowbound until its food ran out (R2 L404) as the negative case | Yes: the summit yields nothing, so everything arrives by one route | Independent operators | The single-line shape: **5 independent**. The store practice: **2 independent** (#7, #13). |
| CV-206 | **Emergency duty folded into staff work** | #14 contractual brigade, outside help 15–45 minutes away (R1 L372); #7 internal emergency brigade "due to their remote location" (R2 L55) | Yes: remoteness from outside help | Independent | **2.** #13's guides clearing snow (R2 L228) are the same shape for a different stated reason (filling a small staff): **not counted.** |
| CV-207 | **The observer leaves the summit; the technician stays** | #21 (R1 L552); #8 La Silla's support astronomers gone since 2009, and "fewer astronomers work on the mountain each year" at Tololo (R1 L187, L190); #14 observers often remote (R1 L370); #7 "someone always stays at the telescope" (R1 L79) | Yes: remote and service observing | **Shared root:** one practice that spread across the profession (remote and queue observing), not independent arrivals | **Once** |
| CV-208 | *Shape only:* the parent withdrew or failed and the site was threatened | #13 (R1 L299), #14 (R1 L390), #15 (R1 L480), #21 (R1 L569) | **No:** budget, a competing project, city light, economic collapse | n/a | **Not counted** (same event shape, different reasons) |
| CV-209 | *Shape only:* practice formed at the instrument by short on-site training, without a campus | #13 amateurs trained on missions (R1 L286; R2 L227); #14 assistants on two-year tenures (R2 L320); #21 students' two-week practice (R2 L486); #7 women trained 14 weeks in mirror coating (R2 L37) | **No:** a shortfall of observers (#13); a training post (#14); a university practice (#21); a social program (#7) | n/a | **Not counted** as convergence; used as shape for rows 218 and 220 |
| CV-210 | **Beds as the rationed good on a summit** | #13 overnight guests capped at 27 because rooms house researchers (R1 L285); #14 lodging by the bed, dormitory costs raised (R1 L370; R2 L345); #7 rooms reserved for shift workers (R2 L26); #15 the lodging excuse (R2 L413) | Yes for #13, #14, #7 (limited summit lodging); #15 gives the same reason, which its own history calls an excuse | Independent | **3 independent**; #15 counts as evidence of the mechanism (access governed through the bed), not of the reason |

---

## What the unit could move in the spine

*A proposal for Stage B, never a rewrite. The spine's shape rule holds throughout: the shape is a property of the input set (runbook
L2556–2560).*

- **(a) The grudging-tolerance quadrant.** G7's tolerance row (27) is silent at names-only. This unit gives it candidates. **Housed cold**
  (226, CV-210): the form `02` §3.2 asks for, a cost that reads as the facility's limit. **Keeping the other clock** (222, CV-202).
  **Light in the dark season** (210, conditional on Q-201). The resident outside the function is corroborated (214, 230) and may hold a
  use (218). *Would move:* row 27 from silent to two or three entries; row 42 ("thinnest quadrant") stands but is less thin.
- **(b) CF-4 and row 13's divergence.** `DR-147` item 1 (entry 7, L2100) moves the labor figure to the industry sheet's §22 (26.2%
  mandated, 43.6% free) and directs that CF-4, row 13's third step, row 19's free share and reading F's "chosen" half be re-read against
  §22 at its source. That re-reading is Stage B's, and §22 is not on this list. **This unit adds evidence that does not depend on either
  figure:** how a keeping survives its order's lapse (CV-204, rows 218 and 225), and a host's share booked by agreement
  (R2 L162: a share of observing time reserved for the host country; R1 L61: a joint fund, UNVERIFIED at page level). It answers the spine's own handed-forward
  request (row 65: "a real culture that keeps a record it is not required to keep … and how it avoids lapse"). *Leaves standing:* the
  axis sentence, which names no mandate (`DR-147` L2101).
- **(c) The supply's address (row 56).** **SUPPORTS "in the parent"** in shape: a remote observatory's own generation gave way to a line
  from the national grid (R1 L37, page-level UNVERIFIED); one budget from a ministry kept another (R1 L570); when that budget collapsed,
  the program stopped (R1 L569). **ADDS:** a store sized to the longest cut (CV-205, 217), whose material half Kunlun's cold keeps for
  nothing; local solar fails in the season of greatest demand (208). *Leaves standing:* the supplier, which stays unwritten (REQ-5).
- **(d) Rows 21, 25, 59, 61 (practice without a teaching institution).** On these picks, practice forms at the instrument by doing,
  under those who already do it (218, 220, CV-209). *Would move:* row 59's capacity half. The founding seam stays permanent ("nowhere
  at all" for the handed-down form, `DR-25`). After the founding generation, the city's own practitioners can hand practice on inside
  the city. Row 61's address could move from **diffuse** to the city's **own present**. Both are candidates for Step 3.6 (row 67),
  not adopted; Q-8 stands.
- **(e) Rows 9 and 26.** **SUPPORTS row 9** with named, present trades: upkeep on a half-hour cycle (221 (b)); tending at ambient cold
  (229); "someone always stays at the telescope" (R1 L79); a mirror-coating trade (R2 L37). **Row 26's authority note:** picks #7 and #8
  show what an observatory's relation to its governing authorities contains: immunities with force of law, a host's booked share, and
  friction where labor law falls between the parties (R1 L62; R2 L39, L162). That is content for Stage B to place, not a placement.
  **ADDS a standing cost:** keeping the dark (209, CV-201).
- **(f) The shape (rows 51–52).** Reading W withholds the picks and is untouched. Reading F with G7 gains standing costs (209 keeping the
  dark; 217 the store; 221 (b) instrument cycles; 229 cold tending) and, in tolerance, up to three entries (222, 226, 210). Counted under
  the spine's own rule (Q-12; shared roots once), **F stays cost-dominant, more strongly**; tolerance stays the thinnest quadrant but
  leaves zero for G7. **The institutions grow the standing cost** (row 52) and on this unit **so does the city's mere presence on its
  site** (keeping the dark, 209 and 224): a cost the institutions impose on everyone, not on their own trades. That is a third kind
  beside row 55's imposed and chosen halves; Stage B to judge.
- **(g) Shared roots.** **Pick #8's Tololo shares a root with the official pick 1**: it is managed by NOIRLab and funded by the NSF
  (R1 L186; spine L98), so in Stage B it counts once with that pick. Picks #7 and #8's La Silla share one operator (R2 L55): once.
  Remote observing is one diffused practice (CV-207): once. Picks #14 and #15 have separate parents (R1 L362; R1 L459): independent.
  Findings that only restate the function (215, 219, 227's household) count once with G3.
- **The named axis (row 64)** stands, and this unit supports it at four points (217, 226, 227, 228). **It adds one nuance, not
  adopted:** the dark sky is something the place keeps for nothing, but at Kunlun the city's own light can spend it (209, 224). It is
  free to keep only while nobody spends it (RF-206).
- **Deficit addresses (rows 56–62).** Row 56 stands ("in the parent"), supported. Rows 59 and 61 may move under (d). **A new deficit
  candidate** (224): a dense city on its own observing site. Its address would be the city's **own present** (self-discipline; no outside
  party, 211). The count would become seven if Stage B adopts it. G7 cannot move G2's physics (spine §1.4).

---

## Cautions

- **Transcriptions, not carried:** the Residencia's garden and pool (humidity for human bodies; 207); the "Monastery" and its exclusion
  of women (226: only the form of the cost carries, never the object; Kunlun's ban rests on physics and is a safety measure); alcohol bans
  (R1 L70, L193; R2 L165: human); the one-room school (R1 L357: how residents are formed is unwritten, frame AS-10 provisional); the
  base-town rotation (212); public visitor economies and festivals (R1 L174, L284–285; R2 L493: no human visitors; music waits,
  `DR-140`).
- **Vivid details that do not follow:** the sunset gathering and the green flash (R1 L57, L183; R2 L49), since Kunlun has 264 days a year
  without a sunrise or sunset (spine §1.1) and customs wait for the cultural synthesis; seating by telescope size, the bell, named napkin
  rings and clothespins (R2 L423, R1 L466), since dining does not apply and a precedence-by-instrument mechanism would have to be earned,
  not imported; the midnight meal (R1 L161; R2 L151); Christmas trees, barbecues and wine (R2 L137, L151, L161); the founder's tomb in the
  pier (R1 L363); pilgrims to the ancient churches (R2 L488).
- **Sensitive histories, as the rounds report them:** the exclusion of women from observing at Mount Wilson, with the 2023 claim that the
  site was "intentionally designed to exclude families" set against memoirs of families in cottages (R2 L406, L571); immigrant road crews
  hired without contracts, segregated, and a worker killed in 1906 who appears in the records only as "the … laborer" (R1 L464); immigrant
  road crews on the Lick road called "underpaid" (R1 L367, UNVERIFIED); Indigenous land at Mount Hamilton and a trade path up Mount Wilson
  (R2 L324, R1 L463, both UNVERIFIED); the Paranal land lawsuit and the dispute over the 1991 union (R1 L64; R2 L39, L58); three porters
  killed by an avalanche in 1882, named only in one unverified source (R1 L270; R2 L232); poverty in a neighboring village (R2 L140);
  the 1992 collapse of the observatory's budget (R1 L569).
- **UNVERIFIED facts a contribution leans on:** the 2017 grid line at Paranal (R1 L37; leaned on by 208 and (c)); the valley city's
  street-light choice (R1 L385; CV-201); the 35 km protection zone (R2 L503; CV-201); the 2022 Pachón stay (R2 L126; excluded from CV-203); the joint fund (R1 L61; leaned on by (b));
  the school-closure quote (R1 L357; not used). **Date conflicts** the rounds left open (R2 L562–571) touch no contribution here.
- **Round correction carried:** R1 dated the Pic du Midi snowed-in episode to 2017; R2 dates it to November 2013 (R2 L224, L563). This
  profile cites the 2013 account (217).
- **WANTED documents that would change a contribution:** the observatory's 50-year book with staff memoirs and a salary table (R2 L587;
  would test 228 and 230); the Pic du Midi books and theses on winter life and the summit's rules of life (R1 L648–649; R2 L580–581; would
  give 218's training content and 217's winter keeping); the Boesgaard account and Adams's "Early Days" (R1 L655–656; R2 L589; would test
  226's lodging mechanism); the Lick oral histories (R1 L650; R2 L583; would test 219 and 221); the staff-conditions brochures (R1 L638;
  would give 213's shift pattern); the protection-zone page (R2 L588; would firm CV-201).

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Keeping the dark as a G7 standing cost, the city on its own observing site as a deficit candidate (address: the city's own present), and light in the dark season as a tolerance, all conditional on Q-201. | 209, 210, 211, 224; CV-201 |
| HF-202 | **Step 2 amendment** | Tolerance candidates for row 27: housed cold, and keeping the other clock. | 222, 226; CV-202, CV-210 |
| HF-203 | **Step 2 amendment** | Shared-root counting: pick #8's Tololo once with official pick 1; #7 with #8's La Silla once; remote observing once. | (g); CV-207 |
| HF-204 | **Step 2 amendment** | CF-4 evidence independent of the labor figure (a keeping carried after its order lapsed; a host's booked share), to be read beside §22 at its source (`DR-147` item 1). | 225; CV-204; (b) |
| HF-205 | **Step 3** | The Unrecognized Instrument (Step 3.6, row 67): are the residents outside the function the watch's reserve (218)? Can the city hand its own practice on at the instrument after the founding generation (rows 59, 61; 220; CV-209)? | 218, 220, 225 |
| HF-206 | **Step 3** | Research a real case of light governed at the scale of a dense settlement on its own observing site (the reserve in #13 is regional, R2 L247; the picks' summits are hamlets). | 209, 224 |
| HF-207 | **Phase 3** | The single line, the store sized to the longest cut and its material half kept by the cold; what the city could offer outward in a lean year. | 208, 217, 228; CV-205 |
| HF-208 | **Phase 4** | Everyday life: two schedules and quiet for the day-sleepers; outdoor movement kept dim in the observing season; the cold instrument rooms and the temperature line every tending trip crosses. | 213, 209, 229 |
| HF-209 | **Phase 7** | Order: any light rules; who allocates warm rest (the housed-cold tolerance turns into policy if written); emergency duties (CV-206); the ban on human presence, with the Mount Wilson exclusion as a contrast only, never a cause (`DR-148` item 3). | 209, 226; CV-206 |
| HF-210 | **Phase 5** | Relations: what Kunlun's joint agreement books, and to whom (the picks' host shares and joint funds as the form to ask about). | 211; R2 L162 |

---

## Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted

- **RF-201: A founder buried in the instrument's pier** (R1 L363). Bears on the reserved question of how these robots handle death, and
  so on the early humans' post-mortem apparatus and any monument (`DR-147` item 2(d), `DR-148` items 1–2, `DR-149`). **A pointer for that
  later work only; no mechanism, rite, layout or monument is drawn from it.**
- **RF-202: A death that became a safety custom, not a memorial.** After the 1882 avalanche killed three porters, porters avoided the
  summit at high-risk times and left before sunrise (R1 L270, L304; R2 L257). Bears on `DR-148` item 3 (`DEC-1201`: the early deaths as the
  experience behind the ban, which stays a safety measure). Pointer only.
- **RF-203: The dead builder left unnamed** (R1 L464). Bears on the reserved post-mortem question (whom the record names). Sensitive;
  pointer only.
- **RF-204: A settlement beside an older population's sacred site, which draws visitors** (R1 L538, L558; R2 L488). Bears on `DR-147`'s
  consequence ("the human burial ground is a place in the city at its height"). Faith waits (`DR-140`), the burial's form waits
  (`DR-149`), and no human can visit (L91). Pointer only; not a model.
- **RF-205: Altitude rules for human work** (R2 L65: a medical exam at 3,000 m or higher; a day and night of acclimatization) and the
  1930s summit's illnesses from bad air and preserved food (R1 L276). Real-world texture for `DR-147` item 2(c) (the early humans who died
  mostly of altitude sickness and lack of supplies). The histories wait (`DR-16`). Pointer only.
- **RF-206: The dark as a free good the city can spend** (209, 224). *Would decide:* whether the axis's "what lies still" includes the dark
  sky, and whether keeping the dark is a third kind of standing cost beside row 55's two. Not adopted; Stage B.
- **RF-207: Two schedules spread the warmth load over the clock** (213; inference). *Would decide:* row 8's peak, and whether the city has
  one night or two. Not adopted.
- **RF-208: Tololo shares a root with official pick 1** (R1 L186). *Would decide:* Stage B's counting under (g). Recorded for the merge.

### Requests (REQ)

- **REQ-201: The national robot physiology on sight and light.** Do residents need light to move or work outdoors in the polar night?
  *Holds back:* 209, 210, 224 and HF-201. *Did instead:* stated keeping the dark as the instrument's need only. *Sensitivity:* high for
  this unit's main addition.
- **REQ-202: The industry sheet's §22 at its source** (carries `DR-147` item 1 and spine REQ-7). *Holds back:* list (b). *Did instead:*
  wrote evidence that does not depend on either labor figure.
- **REQ-203: The terms of Kunlun's joint agreement** (what it books, to whom; carries Step 1 RF-4 as the spine cites it). *Holds back:*
  HF-210 and row 26's placement.
- **REQ-204: The WANTED documents named under Cautions** (R1 L637–658; R2 L573–589), for the next research round, through the developer
  (no shell downloads).

### Questions for the developer (Q)

*Every answer below is a recommendation and is PROVISIONAL until the developer rules.*

- **Q-201: Do Kunlun's robots need light to move and work outdoors in the polar night?** **Recommended answer (PROVISIONAL):** answer it
  nationally, in the physiology file, before any phase writes outdoor life. Until then the amendment writes keeping the dark only as the
  observatory's need, makes no claim about residents' sight, and records the tolerance in 210 as conditional.
- **Q-202: May the Step 2 amendment carry a standing cost, keeping the dark, that rests on G7 alone, with no admitted Kunlun line about
  light?** **Recommended answer (PROVISIONAL):** yes, marked provisional. It rests on four independent places doing the same thing for the
  same reason (CV-201; `DR-141` item 3) and on the spine's own CF-2 (the dark season is the observing season). Any rule that follows goes
  to Phase 7, never into the capability frame (`02` §3.3).
- **Q-203: May the housed-cold tolerance be written as a mechanism with no named payer?** **Recommended answer (PROVISIONAL):** yes,
  mechanism only (permitted, paid in cold by whoever rests outside the warm interior). Who that is stays open with rows 43 and 47, and if a
  rule allocating warm rest is ever written, it becomes policy (Phase 7).
- **Q-204: Does pick #8's Tololo count once with the official pick 1 because both rest on NOIRLab under the NSF?** **Recommended answer
  (PROVISIONAL):** yes, under `DR-141` item 3 and the spine's list (g). La Silla, a different operator, still counts in its own right
  except where it shares a root with pick #7.
- **Q-205: Is the Mount Wilson exclusion admissible at all beside Kunlun's ban on human presence?** **Recommended answer (PROVISIONAL):**
  only as a contrast and as the form of a cost (226). It is never a cause or a model: Kunlun's ban rests on physics and stays a safety
  measure (`DR-148` item 3), and its legal form waits for the DCI.

---

*Note on the PROOF blocks below: no positional line in any admitted range carries a name this brief forbids, so no EXEMPT line is needed
and the blocks are in list order.*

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
QUOTE: **"Permitted but punished" is that structure exactly.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **Grudging tolerance is the thinnest quadrant.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K03.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K03`: Kunlun, candidate list (mountaintop observatory communities: residences, rotations and house rules)
LMID: - **#7** Paranal Observatory and the Residencia // claim to test: A staff residence half-sunk into a desert mountain, with a garden and pool to humidify the air: a designed refuge in a hostile site (K10, K4). // care: none
LLAST: - **#21** Special Astrophysical Observatory, Nizhny Arkhyz // claim to test: A mountain settlement built to house the staff of one giant telescope (K4, K8). // care: none
QUOTE: Tiers are the developer's; do not judge them.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K03_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 664
L1: # Kunlun_K03 · Inspiration place research · Round 1
LMID: 9. `1994 fermeture Pic du Midi mobilisation "sauver le Pic" Baudis région Midi-Pyrénées observatoire crise` → partial; campaign details died at sources.
LLAST: RESEARCH COMPLETE 2026-11-29.
QUOTE: Inside the BTA dome the temperature is kept the same as outside so the mirror does not fog; in the past, observers worked nights in the cold prime-focus cabin, "harmful to health" (TASS 2018, SOURCED).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K03_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 591
L1: # Kunlun_K03 · Inspiration place research · Round 2
LMID: 
LLAST: RESEARCH COMPLETE 2026-11-29.
QUOTE: **No written rule text and no formal end date found; MWI's own history says there was no formal prohibition.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: How these robots handle death is **kept reserved in this run** and **solved later, only once the DCI is fully complete, both its human results and its human-to-robot translation results.**