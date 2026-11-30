# Reader A — Kunlun ULM Step 2 amendment, Stage A: G7 profile of research unit Kunlun_K06

*Frozen brief: `Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_Kunlun_K06.md`. Reader A numbers from 1 in every series. Nothing
here is declared complete; every finding is Proposed and every recommended answer PROVISIONAL.*

## 0 · Reading log
- (started) Output file created first, with Write. Next: read the list file.
- List file read: 7 entries. Its paths and spans agree with the brief's description of them (no disagreement to report).
- Entry 1 read (00_RUNBOOK.md, 2540-2568 then 2614-2624, one Read per span; 29 + 11 = 40 admitted lines). Positional: first (#1, L2540) "# Step 2 — Build the spine"; middle (#20, L2559) "   > other quarantined them. **Never report a shape..."; last (#40, L2624) "it.**" (checked with sed).
- Entry 2 read (02_Generators..., 106-124, 240-309, 357-424, 571-636, one Read per span; 19 + 70 + 68 + 66 = 223 admitted lines). Positional: first (#1, L106) "# 2. The generator stack"; middle (#112, L379) "A location's function is what it is *for*..."; last (#223, L636) BLANK (checked with sed).
- Entry 3 read whole (02_Spine.md), in two Read calls (1-385, 386-end) because the tool capped the first page. `wc -l` gives 762; the Read display numbered the last row 763, so its numbering runs one ahead somewhere between L383 and the end (a split in the display). Positional lines taken with `sed -n`: first (L1) "# Kunlun — ULM Step 2: the spine..."; middle (L381) "     conditions their work needs.** On the cost-dominant..."; last (L762) "| SP-24 | **The EXEMPT mark..." Spine references below are the spine's own row numbers, CF and RF labels, never display line numbers.
- Entry 4 read whole (Kunlun_K06.md; `wc -l` 11). Six picks: #25, #31, #32, #33, #40, #41. Positional: first (L1) "# Research unit `Kunlun_K06`: Kunlun, candidate list..."; middle (L6) "- **#25** Laboratory of Tree-Ring Research, Tucson // claim..."; last (L11) "- **#41** Long Now Foundation (10,000-Year Clock..."
- Entry 5 read whole (R1), two Read calls (1-239, 240-end). `wc -l` 503; the Read display showed one extra blank row at 504. Positional: first (L1) "# Kunlun_K06, inspiration place research, Round 1"; middle (L252) "- NorthGRIP camp layout and life (Swedish Polar portal..."; last (L503) BLANK (checked with sed).
- Entry 6 read whole (R2), two Read calls (1-218, 219-end). `wc -l` 489; the display showed one extra blank row at 490. Positional: first (L1) "# Kunlun_K06, inspiration place research, Round 2"; middle (L245) "11. `Dye 3 ice core drilling 1979 1981..."; last (L489) "**Sensitive histories reported (neutrally):** the 1734..." (checked with sed).
- Entry 7 read (DEVELOPER_RULINGS_LOG.md, 2095-2121, one Read; 27 admitted lines). Positional: first (L2095) "## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2..."; middle (#14, L2108) "| | |"; last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS..." (checked with sed).
- All 7 entries read. Hook: a graph-tool notice fired on Read calls ("Prefer `graphify query`..."); disregarded under `DR-145` item 2, with `DR-6`. No grep, awk or other command run on any file; `wc -l` and `sed -n 'Np'` used only for counts and positional lines inside admitted ranges.
- Before hand-back: every PROOF field compared read-only against the sed output and the Read display.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL (762 lines) | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K06.md` | FULL (11 lines) | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K06_Inspiration_Place_Research_R1.md` | FULL (503 lines) | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K06_Inspiration_Place_Research_R2.md` | FULL (489 lines) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Not opened** (named by listed files, not on this list): the industry sheet's §22 (`DR-147` item 1 says it governs and is read at its
  source before the amendment writes from it: REQ-1); the contract, frame, Step 1, spec and datasheet (cited here only as the spine cites
  them); the candidate list itself beyond entry 4; `Cities/unorganized_ideas.md`, map 13 and the comms-network research (`DR-147`'s
  background paragraph points to them; background only, not on this list); the symbol files; every other city's files; `Test_Runs/`; the
  memory folder; the graph output.
- **Exposure and quarantine.** The rulings span and the spine name other locations and other peoples; read as national canon or method
  only, nothing carried. The research rounds name real-world stations whose names are also Tepenian location names (in the lists of
  cores at R1 L294 and R2 L208); none is used here. No real station operator at Kunlun's own site is used (`DR-19`). No treaty article is
  used. No web research was done.
- **Generators used:** **G7** only, the real-world inspiration generator (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md`
  L250, as the spine cites it, spine "Generators used" paragraph: "deferred to Step 3 in the contract; profiled here provisionally"),
  here run on one research unit's six candidate-list picks under `DR-138` item 2 (brief §4 item 11). G2, G3, G4, G5 and G8 appear only
  as the spine's own rows, which each contribution is tested against; none is re-run.

---

## Claims tested

| Row | Place | Claim to test (entry 4) | What the rounds found | Round and lines |
|--:|---|---|---|---|
| #25 | Laboratory of Tree-Ring Research, Tucson | An archive of wood samples treated as a record of deep time, long housed under a stadium. Verify the current building. | **CONFIRMED** on the archive (about two million specimens, the only federally recognized tree-ring repository in the US) and on the stadium years (1937 to January 2013); **CORRECTED** on the present tense: the current home is the Bryant Bannister Tree-Ring Building with the wood archive in the converted building next door, and the move out of the stadium was staged over about a decade. | R1 L21, L26–27; R2 L25 (the 2005 plan left the archive under the bleachers), L27 (count from a 2003 column) |
| #31 | Summit Station, Greenland | A station at the top of an ice sheet, with clean-air sector rules, deep ice cores and full airlift supply. | **CONFIRMED** on the station, the written clean-air rules and the deep core (it began in 1989 as the GISP2 drilling camp); **CORRECTED** on "full airlift": heavy fuel and cargo also come overland by a seasonal tractor traverse. Year-round staffing dates **NARROWED** in R2 (trial winters, then continuous from 2003). | R1 L108, L122, L136–142; R2 L110 |
| #32 | Greenland deep ice-core camps | Multinational summer camps that drill deep time, with shared core-processing in snow trenches. Verify which camps were multinational and how the work was shared. | **CONFIRMED** for four camps; **CORRECTED** for GISP2, a US national program; trench processing **CONFIRMED**, then **NARROWED**: after 2019 the last camp's main-core processing moved to a cold room at a home institute. The sharing pattern (one lead nation running logistics, partners giving aircraft, vehicles, scientists) is documented. | R1 L196; R2 L207 |
| #33 | National Science Foundation Ice Core Facility, Denver | A freezer archive holding ice cores at about −36 °C for the whole research community. Verify the current name and temperature. | **CONFIRMED**: main archive freezer −36 °C, examination room −24 °C; a community archive once the investigator's proprietary period ends. Name **CORRECTED** (renamed 2018 from the National Ice Core Laboratory) and place narrowed (Lakewood, on the Denver Federal Center). | R1 L285, L296, L306 |
| #40 | Memory of Mankind, Hallstatt salt mine | A ceramic-tablet archive in a mine, made for readers in the far future. | **CONFIRMED**. R2 **NARROWED** the niche's depth (UNVERIFIED) and the rent-free agreement with the mine's operator (SOURCED). | R1 L346; R2 L322–323 |
| #41 | Long Now Foundation (10,000-Year Clock, Rosetta Project) | Institutions built to keep records and thinking on a deep-time scale. | **CONFIRMED**. R2 **NARROWED** the clock's status (nearly complete in late 2024, privately owned, closed to outsiders) and resolved its finances and membership. | R1 L414; R2 L399–401 |

---

## G7 by pick and quadrant

*Every contribution is a statement about Kunlun at its height (robot-only, Census I, 148,497 residents; the physics, function, founding
and network as the spine states them), adjusted to Kunlun, and every one cites research lines. "R1" and "R2" are entries 5 and 6. Spine
references are the spine's row numbers, CF and RF labels and its list items (a)–(g). The labor figure is §22's (26.2% mandated, 43.6%
free; `DR-147` item 1); no contribution here uses the national 69.8% as the city's free share.*

### #25 · Laboratory of Tree-Ring Research, Tucson

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 1 | **STRENGTH** | **A keeping place becomes the court of appeal for claims about the past.** The repository holds "material that no longer exists anywhere else in the world", keeps everything ("Nothing is discarded"), takes in other people's orphaned collections, and its specimens and letters were used decades later to re-test and reject a published claim. *Adjusted:* at Kunlun the keeping is done by the cold for nothing (row 1), so its holdings accumulate without anyone deciding to keep them; what others route to it (row 14: "things to keep") is the deposit of last resort. | R1 L27, L33, L54; R2 L25, L60 | Row 14: **ADDS** a function of the record (arbitration), beside keeping and passing on. Row 37: **SUPPORTS**. | (1) What is set down stays (row 1). (2) So the city comes to hold the surviving copy of things lost elsewhere (R1 L33). (3) So its records become the reference other claims are tested against (R2 L60): its authority rests on holding what nobody else still holds. |
| 2 | **STRENGTH** (candidate) | **Watching the sky and keeping a deep-time record were, at this institution's origin, one inquiry.** Its founder, an astronomer at an observatory, began studying links among tree growth, rainfall and solar cycles in 1901, and the archive grew from that question. *Adjusted:* Kunlun's first purpose is astronomy and its ice-core science and archive are separate strands in the spine (row 13); this pick gives one real case in which the two were the same inquiry. A candidate only. | R1 L31 (the 1901 study SOURCED; the sunspot-cycle book UNVERIFIED) | Row 13's split: **ADDS** (candidate) a reading in which the first purpose and the parent's need meet in one practice. RF-3. | Carried to the second order only: (1) one inquiry, (2) the sky record and the deep record serve each other. Whether that holds at Kunlun is Stage B's, not this unit's. |
| 3 | **DEFICIT** | **The free keeping place can still lose things inside itself.** Re-testing an old claim, researchers "could not find either specimen" despite searching both collections and archives. *Adjusted:* the cold prevents decay (row 1) but not misplacement; Kunlun's characteristic archive failure is the missing entry, not the spoiled object. | R2 L60 | Row 17 (a lapsed catalog is noticed by nobody for a long time): **SUPPORTS**, and **NARROWS** what the lapse costs: location, not condition. | (1) The cold keeps the object. (2) Only the catalog says where it is. (3) A gap in the catalog makes a perfectly kept thing effectively lost: **loss without decay**, which no inspection of the holdings will reveal. |
| 4 | **STANDING COST** | **Curation is the cost, and it is booked project by project.** The repository's curation is funded grant by grant (rehousing over-packed boxes, putting specimens online, moving large specimens), and two grants were "terminated early by sponsor"; depositors must "secure the funding needed to safeguard the specimens in perpetuity"; specimens carry evacuation-priority tags against fire or flood. *Adjusted:* at Kunlun the perpetual safeguarding a depositor must fund elsewhere is paid by the cold (CF-1), so the whole cost of keeping falls on curation (row 17: "only its cataloging costs"). The humidity contingency in the same grant does not apply: the air is dry (row 6). | R1 L53, L54, L63 | Row 17 and CF-1: **SUPPORTS**. Row 55 (the chosen half fails by lapse): **SUPPORTS**. CF-4, re-read under `DR-147` item 1: **ADDS** the question of which share curation sits in (REQ-1). | (1) Storage costs nothing here. (2) So keeping's whole cost is curation. (3) Curation booked as finite projects is the part that can stop while every object stays: the archive's failure is a **lapse**, as row 55 has it. |
| 5 | **GRUDGING TOLERANCE** | **Drawing on the keep spends it.** Loans carry a "Destructive?" flag per box and ask for the techniques used; destructive sampling of rare items needs outside approval; borrowers are invoiced. *Adjusted:* using what Kunlun keeps is permitted, and each destructive use removes a piece the cold would otherwise have kept indefinitely; the loss falls on the record, not the user, and reads as the ordinary price of research, so nobody counts it as a cost. | R1 L40 (UNVERIFIED in detail: from a search summary, the loan pages not opened directly), R1 L33 | (a), the thinnest quadrant: **ADDS** a candidate. Row 1's other face and CF-9 (keeps what it is given): **SUPPORTS**. | (1) Use is permitted. (2) Every use subtracts from a stock that cannot be renewed (wood from forests since logged, R1 L33; at Kunlun, the oldest ice, spine row 1). (3) The archive shrinks by approved use, not by neglect. Same mechanism, SOURCED, at #33 (item 26). |

### #31 · Summit Station, Greenland

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 6 | **STRENGTH** | **The air draws other people's instruments.** The station's science technicians run other teams' instruments year-round, including twice-daily radiosonde launches; its research is meteorology, glaciology, atmospheric chemistry and astrophysics, with a national baseline observatory. *Adjusted:* row 2 calls Kunlun's air an instrument; this pick shows a station whose condition draws instruments it does not own, tended by residents for absent owners. Restates the function in part: counts once with G3 where it does (g). | R1 L124, L126; R2 L118 | Row 2: **SUPPORTS**. Row 14 (what others route to it): **ADDS** "instruments to run". | Carried to the second order: (1) the air draws instruments; (2) the residents' trade becomes tending work they do not own (R1 L124). |
| 7 | **DEFICIT** | **The place's own running spoils the condition its work needs.** A written plan puts science upwind and the station downwind; when the wind turns toward the instruments, combustion vehicles stop except for life safety, flights, water below 600 gallons or an approved variance; a technician asks bystanders not to breathe for 20 seconds during sampling; the morning meeting schedules work around the wind. *Adjusted:* Kunlun's air is its instrument (row 2), and its warmth and charge must come from somewhere (row 8); whether that supply puts anything into the air its instruments use is **not written** (the supply is unwritten, spine REQ-5). The deficit holds in kind if it does: the city cannot run at full and observe at full in the same air at the same time. **Conditional.** | R1 L136–139; R2 L118 | Row 2 ("using the stillness does not use it up"): **NARROWS**: observing does not use it up; the place's own running can spoil it locally. CF-2, CF-3: **SUPPORTS** (instrument against residents). Row 49 (the inside of the city, silent): **ADDS** a candidate principle. | (1) Running spoils the air. (2) Instrument and life support must be separated in space (sectors) or in time (wind windows) (R1 L137–139). (3) The layout and the daily schedule are set by the instruments, not by the residents (R1 L139). |
| 8 | **DEFICIT** | **Altitude illness at an ice-sheet summit.** At about 3,200 m, with medical staff on site, altitude illness is the most common complaint and the doctor must be ready to keep a patient alive two to three days; at the GISP2 camp in 1991 a member's high-altitude illness needed a night snowmobile run to the neighboring camp's satellite telex and oxygen dropped by parachute. *Adjusted:* real-world comparables for the early humans' deaths at ~4,093 m, "mostly altitude sickness" (`DR-147` item 2(c)). **No mechanism invented.** | R1 L125; R2 L214 | Row 5 and row 58 (no survivable human presence): **SUPPORTS**. CF-7 re-read as two objects, the early humans and the robots (`DR-147` consequence): **SUPPORTS** the human side. | Not carried further: the early humans' history waits (`DR-16`). |
| 9 | **STANDING COST** | **The record of the place's own disturbance must be kept with the science.** Every engine use in the protected wind and all skiway traffic go on a clipboard log, transcribed weekly and published; variance requests go in 24 hours ahead. *Adjusted:* a keeping city whose instrument is its air keeps two records: the sky's, and its own interference with it. | R1 L139–140 | Row 17 (continuity): **ADDS** a second record that continuity depends on. Row 1 and RF-7 (the ground as a ledger): **SUPPORTS**. | (1) The log is kept by hand daily. (2) It regenerates the moment it is done (`02` §3.1). (3) A lapse stops nothing but silently devalues the science record: a **lapse**, found afterward (row 55). |
| 10 | **STANDING COST** | **The heavy line is a ground line.** Fuel and heavy cargo come overland by a tractor traverse in March and April because some items are too large or heavy to fly; air supply rests on one specialized ski-aircraft unit; in 2020 a shortened mission flew only to resupply the winter crew. *Adjusted:* the only road Kunlun's lines give it is Hwy 37 (row 30); this pick supports reading the road as the heavy line even where aircraft exist. The traverse's season does **not** transfer: Hwy 37 is a highway, not a seasonal traverse, and no admitted line gives it a season. | R1 L108, L121 (one-unit claim partly UNVERIFIED), L122; R2 L121 (UNVERIFIED) | Row 30: **SUPPORTS** on its admitted ground (L24), not on frame AS-4. Row 56 (supply addressed in the parent): **SUPPORTS** (a national funder's aircraft and traverse). (c): **SUPPORTS**. | (1) The heavy line is the ground route. (2) At the pick it runs on a window. (3) The winter population lives on what one window delivered (R2 L121, UNVERIFIED); at Kunlun the window is not written. |
| 11 | **STANDING COST** | **Clearing is a named equipment-hour cost where drift exists.** Snow removal runs to about 4,800 m³ a year, about 3,500 operating hours, at a site whose surface rises about 3 ft a year with storms above 70 knots. *Adjusted:* does **not** size Kunlun's: its drift is certainly absent and its deposit small (row 11). It confirms only that where clearing exists it is a named, metered cost. | R1 L115, L120 | Row 11: **SUPPORTS** "in kind"; does not size it (spine REQ-6). | Not carried further. |
| 12 | **STANDING COST** | **A rotating duty names the distributed cost.** "House mouse" duty is assigned in rotation by the site supervisor to staff and researchers alike, a large part of the day on chores and cleaning. *Adjusted:* who pays Kunlun's distributed costs is unwritten (row 43); this gives one mechanism by which a distributed cost is made visible and named day by day. Shared root with #32 (item 39); counted once. | R1 L143 | Row 43: **ADDS** a candidate mechanism. Row 8 ("nobody can name it as their work"): the mechanism is the opposite case. | (1) Rotation assigns the cost to a named person each day. (2) The cost becomes visible. (3) The research carries no further. |
| 13 | **GRUDGING TOLERANCE** | **Necessity may override the protected air, and pays in the log.** The polluting act is permitted for life safety, flights, low water or an approved variance, and every such use is logged; snowmobiles need approval, and a "pedestrian culture" is encouraged. *Adjusted:* running something near Kunlun's instruments when the city's need requires it would be permitted, logged and paid in the science record's quality; the cost reads as necessity. **Conditional** on item 7. (The protected zone itself is a prohibition and goes to Phase 7, `02` §3.3.) | R1 L138, L141–143 | (a): **ADDS** a candidate (conditional). | Carried to the second order: (1) necessity overrides the rule; (2) each exception is written down beside the science (R1 L140). |

*Does not apply here:* polar bears (R1 L145; no fauna on admitted lines); rain (R1 L146); water by melting snow, showers every four days
and weekly laundry (R1 L143; row 6 records no water need on admitted lines); the "Robotic" future scenario (R1 L149), whose word
coincides with Kunlun's residents but means unattended instruments (Cautions).

### #32 · Greenland deep ice-core camps

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 14 | **STRENGTH** | **The cold that keeps the record is also a free working room.** The camps processed cores in an excavated science trench, "taking advantage of nature's own clean 'cold room'", so scientists worked on fresh core and data existed by season's end; GISP2 did about 70–80 percent of its sampling in the field. The last camp later moved main-core processing to a home cold room; that camp closed every season. *Adjusted:* Kunlun is permanent, so the reason to send processing away (a camp that closes) does not apply; its ice can be worked where it is drilled and kept. Partly restates the ice-core function (L214): counts once with G3 (g). | R1 L196, L209; R2 L207 | CF-1 and row 1: **SUPPORTS**. Row 37: **SUPPORTS**. CF-9 (sends out what it makes): **SUPPORTS**. | (1) A free cold room. (2) The record need not travel to be worked. (3) The city makes and works its ice record at home and sends out results rather than ice (see item 23 for what sending ice costs). |
| 15 | **STRENGTH** | **The ice keeps abandoned infrastructure usable.** A later project found the old GRIP drilling dome 8 m down and the original drill casing intact at 4.5 m, about three decades after drilling ended, and planned to drill down the old borehole. *Adjusted:* Kunlun's founders took up the station's infrastructure "provided it's maintained, or at least not-degraded" (rows 20, 22); this is a real case of an ice site itself keeping an installation not-degraded. **Divergence stated:** the reoccupiers there came from the same camp lineage (the last camp was hauled to the old site and the new project traversed from it); at Kunlun no person carried the practice (row 21, `DR-25`). The real station's operator stays a coordinate only (`DR-19`); this is physics, not provenance. | R1 L203, L204, L244 | Rows 20, 22: **SUPPORTS**; CF-1 extended to the inheritance: **ADDS** (the property that keeps the archive may have kept the inheritance). | (1) What is left in the ice is buried, not destroyed. (2) It can be taken up again. (3) At Kunlun the burial rate is the deposit's, which is unsized (row 11, spine REQ-6). |
| 16 | **DEFICIT** | **A deep-drilling practice is carried by people, camp to camp.** A drill lineage runs from one design to the next; one drill master completed three deep drillings to bedrock; one camp "served as a platform for groups developing their own drilling capabilities"; years of stuck drills were learned through and told as a saga. *Adjusted:* this is the carrier Kunlun's founding lacked (row 21: "no one who had ever done the work"). | R1 L210, L244, L246; R2 L211 | Row 21 and row 59: **SUPPORTS** by contrast; what was missing at the founding is shown to be a person and a lineage, not a document. | (1) The practice lives in its carriers. (2) Without them it is relearned from records (row 21). (3) What the carriers learned from failure reaches the city only if someone wrote it down (the saga survives as a memoir, R2 L211). |
| 17 | **DEFICIT** | **A single deep record is checked by a second, independent one.** Two holes about 30 km apart were planned deliberately, each with its own base and drill, so neither waited on the other; the cores were compared side by side and agreed for most of the record, differing near the bottom. *Adjusted:* "some of the oldest ice on Earth" (spine row 1, L214) is the part a single site cannot cross-check alone. A check would need another record elsewhere: a **relation**, legal in-run. | R2 L214 (SOURCED); R1 L241 (the bottom-differences detail UNVERIFIED) | Row 21 (authority rests on documents): **ADDS** a second ground: the oldest part of the record is the least checkable from inside. | Carried to the second order: (1) a lone record cannot test itself; (2) its oldest part is where it is weakest (R1 L241, UNVERIFIED). |
| 18 | **STANDING COST** | **The shared supply is refilled by those who use it.** Rotating duties fill the snow-melter, keep the drinking water and do the "house mouse" cleaning; showers come once a week, before Saturday dinner, after shoveling snow into the melter. *Adjusted:* Kunlun's shared supply is warmth and charge (row 8), not water (row 6); the mechanism, use tied to a share of the refilling, could transfer; its object does not. Shared root with #31 (item 39); counted once. | R1 L238; R2 L205 | Row 43 and row 8: **ADDS** a candidate mechanism. | (1) Use of the shared supply follows doing one's share. (2) The distributed cost becomes a visible, personal one. (3) The research carries no further. |
| 19 | **STANDING COST** | **What the place's own work leaves must be removed deliberately.** Littering is forbidden; waste is sorted and flown out; spilled fuel and the snow under it are dug out; abandoned equipment must be reported; an earlier military camp was left on the assumption of permanent burial and is now a projected liability. *Adjusted:* Kunlun's deposit is small and it has no drift (row 11), so what the city leaves on its surface is not soon covered: it stays, visible (RF-7). Removal is work nobody is assigned on admitted lines (row 43). The forbidding is a prohibition (Phase 7); the removal work is the cost. | R1 L123, L239; R2 L200 | Row 1's other face, accumulation (spine Q-3): **SUPPORTS**, and **ADDS** that the accumulating thing includes the city's own leavings, not only snow. Row 11: **ADDS**. | (1) Nothing removes what the city leaves. (2) Removal falls to someone deliberately, or to no one. (3) The ground's ledger (row 1) records the city's neglect as plainly as its work. |
| 20 | **STANDING COST** | **The week is made by agreement and marked.** "Camps normally hold a Saturday dinner party and a late Sunday start to mark the end of the week"; one diary: "so we all can get a small break, and remember that a week has passed". *Adjusted:* row 10 makes Kunlun's night by agreement; this pick shows a summer camp under the midnight sun also making its **week**, and keeping it with a gathering. **Structure only:** the gathering's content (food, drink, dancing) waits for the cultural synthesis (`DR-140` items 2–3; brief §4 item 12). | R1 L219; R2 L203 (the quoted sentence from a diary snippet, UNVERIFIED; the participant account SOURCED) | Row 10: **ADDS** the made week beside the made night. Row 4: **SUPPORTS** (the sky sets no rhythm). | (1) No sky rhythm. (2) A rhythm is made and must be kept. (3) It is kept by a marker that everyone attends (with one exception: item 21). |
| 21 | **GRUDGING TOLERANCE** | **The continuous work keeps its workers out of the shared rhythm.** Drilling ran in shifts covering 16 hours a weekday, and at dinner everyone attended "except the drillers"; the drillers formed a recognizable apart group. *Adjusted:* Kunlun's relay and its observing may break the shared night (row 18, RF-13); nobody forbids continuous work, and its workers pay in the shared gathering they miss; it reads as a feature of the job. | R1 L210; R2 L192, L211 | Row 18 and RF-13: **SUPPORTS**. (a): **ADDS** a candidate on the same object as row 18 (counted once with it). Row 12 (a cost that reads as a feature of the job): **SUPPORTS** in kind. | (1) The work runs through the shared hours. (2) Its workers miss the shared gathering (R2 L192). (3) The trade forms its own apart culture (R2 L211). |

*Does not apply here:* the bamboo-pole rule for anything left on the surface "(drift buries it overnight)" (R1 L231): Kunlun's drift is
certainly absent (row 11); hauling a whole camp to a new site (R1 L213): Kunlun is a fixed city; the polar-bear protocol (R1 L240); the
trench ceilings brought down by firn flow (R1 L208): silent on admitted lines.

### #33 · National Science Foundation Ice Core Facility, Denver

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 22 | **STRENGTH** | **Kunlun's air is archive-cold on every monthly mean.** The facility keeps its main archive at −36 °C and examines cores at −24 °C; cores "must stay below −20 °C; above −15 °C air bubbles can start to escape". Kunlun's monthly means run from −34.9 °C (January) to −64.2 °C (August) (spine §1.1): **by hand, every monthly mean is at least 14.9 degrees below the −20 °C line, and August's is 28.2 degrees colder than the facility's main freezer.** Monthly means only: daily extremes are not on this list. A real-world comparable, stated flatly. | R1 L285, L296, L297 | Row 1 and CF-1: **SUPPORTS** with a figure. Row 37: **SUPPORTS**. | (1) Outdoor air at archive temperature (on monthly means). (2) The plant the facility needs to make that cold (item 25) has no counterpart need at Kunlun. (3) *Inference, not researched:* the one thing that could warm Kunlun's archive is the city's own warmth (row 8), so the keepers' warmth and the kept things must be held apart (RF-5). |
| 23 | **STRENGTH** | **Keeping at the source avoids the cold chain.** Moving ice out of the cold takes unheated aircraft with no passengers, freezer containers at −30 °C with fully redundant refrigeration that cannot be reached at sea ("the riskiest transportation leg"), a refrigeration technician aboard, and trucks with generators. *Adjusted:* Kunlun keeps its ice where the ice is, at no cost; anything it sends out of the cold carries this whole cost. And no human may be present (row 5), so any human use of what Kunlun keeps in the cold needs the outbound leg. | R2 L276; R1 L297 | CF-9 and row 32 (direction): **ADDS**: what leaves in the cold is the city's dearest export. Row 58: **SUPPORTS** (contact only outside). | (1) Keeping at source is free. (2) Sending is costly and risky. (3) The city sends results, not material, and others' use of its material passes through the costliest leg. |
| 24 | **DEFICIT** (divergence) | **An artificial cold archive is limited by capacity; Kunlun's is not, so nothing forces a discard.** Before its rebuild the facility was at about 92 percent of capacity with 7 percent of its ice marked for deaccession "when capacity for new cores is needed", its freezer "filled to the brim"; a deaccession list exists. *Adjusted:* Kunlun's cold is not a room with a capacity (row 1), so the facility's reason to discard does not apply. | R1 L295, L306; R2 L268 | Row 1's other face, accumulation (spine Q-3): **SUPPORTS**: the city has no physical reason ever to shed. | (1) No capacity forces a discard. (2) Any discard is a choice. (3) With no one forced to choose, nothing leaves: holdings accumulate (row 1's other face). |
| 25 | **STANDING COST** | **The keepers are few and work in the keeping cold.** A three-person crew keeps a redundant cold plant, alarms and a backup generator running; staff work between −24 °C and −40 °C with frequent warm-up breaks, computers in insulated boxes ("the most challenging aspect is that we have to work in extremely cold temperatures"); in 2025 a post stayed vacant under a hiring freeze and the curator served as acting technical director. *Adjusted:* the plant half does **not** apply (the site gives the cold, CF-1); the crew half does: Kunlun's keepers work in the cold that keeps the archive and pay for it in warmth (row 8; CF-1 "charged to the keepers"). | R1 L290, L309, L317 | CF-1: **SUPPORTS** ("free for the holdings, charged to the keepers"). Row 55 (many items paid by a few): **SUPPORTS**. | (1) The archive's cold is the worker's cost. (2) Work alternates between cold and warm rooms (R1 L317). (3) At Kunlun the warm room is the scarce thing (spine, "warmth, not food or space"). |
| 26 | **GRUDGING TOLERANCE** | **Orphan deposits and drawdown.** Cores shipped without approval "remained in main archive freezer", no other institution would take them, and years later deaccession was asked; allocations are granted only "without overly depleting the archive", and follow-up requests wait until earlier results are published. *Adjusted:* at Kunlun, accepting what is given is permitted; what nobody claims stays indefinitely at the keeper's cost (cataloging, not cold), and because nothing forces a discard (item 24), orphans never leave. Drawing on the keep spends it (same mechanism as item 5, SOURCED here). | R1 L306, L308 | (a): **ADDS** candidates. CF-9 (keeps what it is given): **SUPPORTS**. | (1) Depositing is permitted. (2) Unclaimed material stays. (3) The archive fills with what no one asked to keep, and its catalog carries entries no one reads, all of which the curation (item 4) must still carry. |

*Silent in the research for Kunlun:* the facility's campus history (a wartime ordnance plant under cleanup, R2 L266–267) and its
co-location with two other repositories (R2 L274), which arose from federal land, not from cold (Cautions). Governance (a sample
allocation committee deciding by simple majority, R1 L306; a working group advising the funder, R1 L307, UNVERIFIED) goes to Phase 7.

### #40 · Memory of Mankind, Hallstatt salt mine

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 27 | **STRENGTH** | **The site is chosen for a medium that keeps without upkeep.** Salt is dry, stable and creeps around objects, expected to seal the boxes in about 40 years; "The only thing that can threaten this kind of data carrier is a hammer"; the records are hand-made and fired and need no machine to read. *Adjusted:* at Kunlun the medium is the still cold and a retained, undrifting deposit that covers what is set down slowly (row 1, about 180 mm water equivalent a decade, design-grade). **Divergence stated:** salt seals by creep in decades; Kunlun's covering is snow, slow, with no density on the admitted lines. | R1 L346, L367, L380 | Row 1 and CF-1: **SUPPORTS**. | (1) The medium does the keeping. (2) The keeper's work is to place things and record where. (3) A record placed well needs no keeper, but must be findable (item 3; the project itself lays a trail to find it, R1 L370). |
| 28 | **DEFICIT** | **The object survives; the understanding may not.** A critic: "Maybe what is more crucial to survive in this project is not the object, but the memory"; the project therefore adds a deciphering kit and a meeting of token holders every 50 years to decide whether the content is still understood, with tokens passed every other generation. *Adjusted:* the cold keeps Kunlun's records and nothing keeps their understanding (CF-5). **Divergence stated:** the project designs records for strangers; Kunlun's founders were the strangers, reading records not designed for them (rows 20–21). The 50-year, every-other-generation handover is built for human lives and does **not** transfer: robots live for centuries (frame RF-4, reserved; row 14), so one life may span the record. | R1 L370, L371; R2 L324 | CF-5 and row 21: **SUPPORTS**. Row 59's capacity half: **ADDS** a candidate form (keeping the understanding as a separate, deliberate work). | (1) Records kept, understanding not. (2) Whoever reads must rebuild it. (3) The city's authority on its oldest records rests on its own re-understanding, not on the records (row 21). |
| 29 | **DEFICIT** (candidate; address) | **A specialized district that could not feed itself was supplied by order.** A 1490 court order made surrounding farmers deliver their surplus food to the salt district; salt-pan iron was made on site because pans "could not be brought in from outside". *Adjusted:* one historical case of a deficit addressed **in the parent** by mandate on the suppliers, and of making on site what cannot be brought in. Mechanism only; a costumed copy of a 15th-century crown estate would be transcription. | R1 L354 (order and forge SOURCED; the tax exemption UNVERIFIED) | Row 56 (supply in the parent): **SUPPORTS** (candidate). Row 15 (its work produces nothing it runs on): **NARROWS** by a counter-case (what cannot be brought in is made locally). RF-6. | Not carried further. |
| 30 | **STANDING COST** | **Keeping is free; growth costs.** The niche is rent-free under a contract with the mine's operator, and the project pays for each expansion, "around 200,000 euros each time"; contributors pay for tablets. *Adjusted:* at Kunlun the cold is the rent-free niche (CF-1); the cost sits on adding, which for its archive is "one more catalog" (L13, spine row 17). | R2 L323; R1 L375 | CF-1 and row 17: **SUPPORTS**. | (1) Storage is free. (2) Growth costs. (3) The archive grows only as fast as someone does the adding work. |
| 31 | **GRUDGING TOLERANCE** | **Silent in the research** for the archive itself: it "has no daily life (no staff on site, no visitors)". The host town's day-visitor pressure does **not** apply here, because no human may be present at Kunlun (row 5). | R2 L319; R1 L357 | (a): no entry. | — |

### #41 · Long Now Foundation (10,000-Year Clock, Rosetta Project)

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order |
|--:|---|---|---|---|---|
| 32 | **STRENGTH** | **A machine designed to outlast its keepers.** The clock is entirely mechanical, without lubrication, in titanium and sapphire, with "No scheduled maintenance", "self-documenting" so future caretakers can understand and repair it, and built of low-value materials to discourage looting. *Adjusted:* for Kunlun's running parts (row 9), one route to make a running thing cost nothing in a keeping place is to design its upkeep out; and self-documentation is the property that makes a practice recoverable from the object itself (row 59's capacity half). *Why no lubrication was chosen is not in the research; its fit to cold is an inference, not a finding.* | R1 L422, L437, L446 | Row 9: **ADDS** a design route. Row 59 capacity half and row 21: **ADDS** the property that decides how deep the founding seam is. The named axis's second half: **SUPPORTS** (running things cost unless designed not to). | (1) Upkeep designed out. (2) Strangers can recover the machine from itself. (3) For Kunlun, whether its inherited equipment documents itself decides how deep the seam at the founding runs; unwritten (Step 3). |
| 33 | **DEFICIT** | **The clock's drive is what Kunlun's sky withholds.** Its timekeeping is driven by the day–night temperature difference at the summit, and a sunbeam near the summer solstice resets it to solar time. *Adjusted:* **does not apply here**, because 264 days a year at Kunlun have no sunrise and no sunset (row 4); the contribution is by divergence: Kunlun's time cannot be taken from a daily swing for most of the year and must be kept by agreement. | R1 L422 | Row 10 (making a night): **SUPPORTS** by contrast. Row 4: **SUPPORTS**. | (1) No daily swing to read. (2) Time is a convention. (3) Whoever keeps the convention holds the city's rhythm (an Order matter, row 10; Phase 7). |
| 34 | **STANDING COST** | **The record projects lapse first.** In 2017 the clock, the bar and the talks were "active and fully funded" while the language archive and the predictions registry were on "life support"; membership money "does not go toward building or maintaining the clocks"; the clock rests on one patron. *Adjusted:* Kunlun's chosen half (the catalog, the watch) is the part with no dedicated payer on admitted lines; under `DR-147` item 1 the question is which part of the keeping sits in §22's 26.2% mandated share (REQ-1). | R1 L422, L438, L442; R2 L401 | Row 55: **SUPPORTS** ("the city's past cannot be lost by neglect; its present record can"). CF-4 re-read: **ADDS** the question. | (1) Records without a payer. (2) Kept on "life support". (3) The objects persist while their keeping stops: the archive survives, its continuation does not. |
| 35 | **GRUDGING TOLERANCE** | **Silent in the research** as a permitted-but-punished practice. The clock site's closure to outsiders (privately owned, behind a private gate) does **not** apply: Kunlun's closure to humans is a protective safety measure (`DR-148` item 3, `DEC-1201`), not ownership. | R2 L401 | (a): no entry. | — |

*Not carried:* five-digit years (R1 L437), the bar, its donor bottles and cocktails (R1 L431; the drinking scene waits, `DR-140` item 3),
the membership card and tiers (R2 L400), the predictions registry's rules (R2 L403). See Cautions.

---

## Convergence inside this unit

*`DR-141` item 3: independent places doing the same thing for the same reason count each; a shared root counts once; connection checked
from the rounds. The connections found in this unit: **#31 Summit Station began as the GISP2 camp** (R1 L108), GISP2's science was managed
from the University of New Hampshire (R1 L196), Summit's science coordination office includes it (R1 L111), the facility's (#33) science
management office is there (R1 L288), and GISP2's archive core went to the facility (R1 L209): one US federal ice-core root across #31, the
GISP2 part of #32 and #33. The NSF also funds a curation grant at #25 (R1 L53). **#40 and #41 are listed partners** (R1 L349). The
Denmark-led camps of #32 (GRIP, NorthGRIP, NEEM, EastGRIP) are a separate root, though supported in kind by the NSF (R1 L196, L212).*

| # | Practice, and the same reason | Picks | Connection, checked | Counts as |
|--:|---|---|---|---|
| 36 | **The material stays while its curation stops for want of a payer.** Reason: curation is booked as projects or posts with no standing payer, while stored material needs none. | #25 (curation grants terminated early, R1 L53); #33 (a post vacant under a hiring freeze, R1 L290); #41 (the record projects on "life support", R1 L442) | #25 and #33 share a root (NSF funds both, R1 L53, L288; both under the 2025 federal actions, R1 L290, R2 L61 UNVERIFIED): **once**. #41 is privately funded (R1 L442; R2 L399): **independent**. | **Two independent instances.** Bears on row 55, row 17, CF-1 and the named axis's "the keepers ... cost". |
| 37 | **Put the record where the medium keeps it, instead of building the keeping.** Reason: the medium does for free what a built facility must pay for. | #40 (salt, R1 L367); #41 (a mountain, no scheduled maintenance, R1 L422, L437); #32 (the science trench as "nature's own clean 'cold room'", R1 L209) | #40 and #41 are partners (R1 L349): **once**. #32's camps: no link to either found in the rounds: **independent**. Counter-cases inside the unit: #25 and #33 pay for built keeping (R1 L51, L295). | **Two independent instances.** Bears on row 1, CF-1, row 37. |
| 38 | **A craft is formed at the work, in mixed cohorts of newcomers and veterans, not in a separate school.** Reason: the skill (crossdating, drilling, core processing) is learned by doing under veterans. | #25 (a summer intensive with fieldwork; a traveling field school, "newcomers to veterans", R2 L38–39; crossdating taught as craft, R1 L59 UNVERIFIED); #32 (51 and 40 percent young scientists, a platform for groups developing drilling, R1 L203, L210–211); #33 (graduate students on the processing line, a weekly lunchtime seminar, R1 L298, R2 L275) | #25 and #33 share the US university-training root: **once**. #32's Denmark-led camps: **independent**. | **Two independent instances.** Bears on row 21, row 59's capacity half, rows 25 and 61, item (d). |
| 39 | **A rotating shared duty for the shared supply** ("house mouse"). | #31 (R1 L143); #32 (R1 L238) | Identical term; both inside the same Greenland support network (Summit operated by the NSF's contractor, R1 L111; the last camp's field managers liaise with it, R1 L212): **shared root**. | **Once.** Not convergence evidence. |
| 40 | **A made rhythm, marked by a gathering, where the sky gives none.** | #31 (solstices, equinoxes and milestones "with food, games, parades, and costume parties", R2 L112); #32 (the Saturday dinner, R1 L219, R2 L203) | Summit began as the GISP2 camp (R1 L108), and the neighboring camps visited each other with sporting matches (R2 L214): one ice-sheet field community, **shared root likely**. | **Once**, conservatively. |
| 41 | **Drawing on the keep is gated because it spends it.** | #25 (R1 L40, UNVERIFIED in detail); #33 (R1 L306) | Both US federally funded paleoclimate repositories (NSF, R1 L53, L288): **shared root**. | **Once.** |
| 42 | **What the work leaves on the ice must be removed or reported.** | #31 (R1 L123); #32 (R1 L239) | Both under the same national-park permit regime (R1 L123, L239): **shared root**. A counter-case in the lineage: the military camp left on the assumption of burial (R2 L200). | **Once.** |

---

## What the unit could move in the spine

*A proposal for Stage B, never a rewrite. Each against the spine's list (a)–(g), rows 24–27 and 51–52, the named axis and the deficit
addresses.*

| # | Spine target | What this unit's research would do | Grounds |
|--:|---|---|---|
| 43 | **(a) The grudging-tolerance quadrant** | **Thicken it.** Candidates: drawing on the keep spends it (items 5, 26; one root, item 41); orphan deposits never leave (item 26); necessity near the instruments, logged (item 13, conditional on the supply's form); the continuous trade outside the shared rhythm (item 21, on the same object as row 18, counted once with it). | R1 L40, L138–140, L210, L306, L308; R2 L192, L211 |
| 44 | **(b) CF-4 and row 13** | **Re-read under `DR-147` item 1, not decided here.** In this unit's national facilities the keeping is a funded line split among a funder, an operator and the users' own allocation body (R1 L111, L288, L306, L312), while curation is funded project by project and can be cut (R1 L53; item 36). The question for Stage B, with §22 read at its source (REQ-1): which part of Kunlun's keeping (storage is free) sits in the 26.2% mandated share, and which in the 43.6% free. Item 2 adds a candidate softening of row 13's split. | items 2, 4, 34, 36 |
| 45 | **(c) The supply's address (row 56)** | **Leave it standing, supported.** A summit station's supply is its national funder's aircraft and ground traverse (item 10); one historical case of a district supplied by order (item 29, candidate). The ground line as the heavy line supports row 30 on its admitted ground. | R1 L108, L121–122, L354 |
| 46 | **(d) Row 21's remedy and row 25's address** | **Narrow row 25 and row 61.** Formation at the work, without a university setting, is documented twice independently (item 38), so the pick note's exclusion of a university setting need not mean an absence of formation; row 61's diffuse address weakens as a *lack*. **Row 59's capacity half gains candidate forms** for Step 3.6: self-documenting equipment (item 32), the understanding kept as its own deliberate work (item 28). Row 21 is **supported** by contrast (item 16). | R1 L203, L210–211, L370–371, L422, L437; R2 L38–39, L211, L275 |
| 47 | **(e) Rows 9 and 26** | **Answer the trade question for this unit's cases: named and visible.** Instruments in an extreme place are kept by a named trade (science technicians running others' instruments, item 6) and a very small named crew (item 25); one design route removes running upkeep altogether (item 32). | R1 L124, L290, L422 |
| 48 | **(f) The shape (rows 51–52)** | **Would not by itself reverse F's cost-dominant label**: the unit adds strengths (items 1, 6, 14, 15, 22, 23, 27, 32), costs (items 4, 9, 10, 12, 18, 19, 20, 25, 30, 34) and tolerances (item 43). It would make grudging tolerance no longer the clearly thinnest quadrant on F. Stage B counts under the spine's rule (spine Q-12): shared roots once, restatements of the function once with G3, conditional items not counted. Reading W withholds the picks and is untouched. | items above; convergence 36–42 |
| 49 | **(g) The shared-root check** | **Two clusters and one independent set inside this unit** (convergence preamble). Items 6 and 14 partly restate the function (the instruments, the ice-core science, L214) and count once with G3. | R1 L108, L111, L196, L209, L288, L349 |
| 50 | **Rows 24–27** (G7 provisional, official picks) | This unit is candidate-list rows, not the official picks, so it does not rewrite rows 24–27; it offers G7 entries for every quadrant, including row 27's empty grudging tolerance (item 43). | — |
| 51 | **The named axis (row 64)** | **Leave standing; supported on both halves.** "The cold keeps what lies still for nothing": the facility's plant and the repository's perpetual-funding rule are what keeping costs elsewhere (items 4, 22, 25), and the medium-not-building convergence (item 37). "The keepers ... cost": curation lapses for want of a payer (item 36). | items 4, 22, 25, 36, 37 |
| 52 | **Deficit addresses (§4)** | Row 56 (in the parent): **supported** (item 45). Row 58 (human presence, nowhere at all): **supported** (item 8). Row 59: capacity half gains candidates (item 46). Row 61: **weakened as a lack** (item 46). Rows 57 and 60: **silent**, left standing. | items 8, 10, 28, 29, 32, 38 |

---

## Cautions

**Transcriptions (a costumed copy of the real place), not carried:**
- 53 · The camps' Saturday party, bedrock bar, bets on the final depth and national-cuisine nights (R1 L219, L221; R2 L196, L198, L203–204);
  Summit's Oktoberfest and costume parties (R2 L112); the Long Now bar, its donor bottles and cocktails (R1 L431). Only the structure
  (a made rhythm, item 20) is offered; dishes, drink, music and celebrations wait for the cultural synthesis and after (`DR-140`).
- 54 · The token holders' 50-year meeting and every-other-generation handover (R1 L370; R2 L324): built for human generations (item 28).
- 55 · Five-digit years (R1 L437); the facility's door mascots and the cookie-lid "mystery" (R1 L302); the "house mouse" name itself and
  other in-house names (no slang is recorded here; only the rotating-duty mechanism, item 39).
- 56 · The host town of #40 (the school's boat crossing, the lake procession, the charnel house's customs, the day-visitor caps;
  R1 L357, L361–363; R2 L335) and the gateway town of #31 (a fundraising race, a restaurant; R2 L135–136, L143).

**Vivid details that do not follow:**
- 57 · Summit's "Robotic" scenario (R1 L149): the word means unattended instruments, not resident robots.
- 58 · The archive's decades under a football stadium and staff staying home on game nights (R1 L21, L33; R2 L24, UNVERIFIED): it
  arose from a want of space and safety (R1 L51), and Kunlun's space is silent on admitted lines (row 49).
- 59 · Radar-station crews who "never came out in open air" for nine months (R2 L212): a human response to cold and isolation, not
  established for robots; row 12 rests on its own (Proposed) ground.
- 60 · The facility's campus history (a wartime ordnance plant, contamination, three repositories sharing a federal campus; R2
  L266–267, L274): co-location there followed from federal land, not from cold.
- 61 · The clock site's closure (R2 L401) and the archive's closure to visitors (R1 L360): both for other reasons than Kunlun's
  protective ban (`DR-148` item 3).

**Sensitive histories, as the rounds report them (reported neutrally there; none carried):** Indigenous material in the tree-ring
collections and the land-claim and Long Walk research (R1 L55; R2 L44); the 1601 suppression and 1734 deportation of Protestants in the
salt district (R1 L354; R2 L329); the shooting of polar bears at Summit and a camp (R1 L145, L240; R2 L111); the abandoned military camp's
waste, the secret project kept from Denmark and the cleanup agreement that left it out (R2 L200); a radar-station leader's suicide in a
memoir (R2 L212); the massacres remembered at Bahsahwahbee and the tribes' campaign (R2 L410); the ordnance plant's contamination (R2 L266).

**`DR-19`.** Every operator, funder and contractor named above belongs to a real-world pick, named as a pick fact. Kunlun's own real site's
operator is not used anywhere. Item 15's parallel is physics (what ice keeps), not provenance.

**Facts the rounds left UNVERIFIED that a contribution leans on:** R1 L40 (loan details; item 5, held up by item 26's SOURCED lines); R1
L121 (the one-unit airlift claim; item 10); R2 L121 (the 2020 resupply; item 10's third order); R2 L203 (the diary's "remember that a week
has passed"; item 20, held up by R1 L219); R1 L241 (the bottom-of-the-record differences; item 17's second order); R1 L59 (crossdating taught
as craft; item 38, held up by R2 L38–39); R1 L354 (the tax exemption; not used); R1 L307 (the working group; not used); R2 L61 (the 2025
terminations; item 36's connection check only).

**Physical inferences in this profile that are not research:** that a warmth or power supply can spoil the air the instruments use (item
7); that the city's own warmth is the only thing that could warm its archive (item 22); that no lubrication suits the cold (item 32).

**WANTED documents that would change a contribution:** the tree-ring lab's loan pages read directly (collection.ltrr.arizona.edu/loans;
item 5); the current Summit Station Guide and Travel Policy (R1 L490–491; R2 L478; item 13's in-station and out-station rules); the
AIP oral histories of GISP2 (R2 L481; items 20–21 for a US-root camp's rhythm); the camp field diaries at eastgrip.org (R1 L493; R2 L480;
item 20); the facility's tour presentation (R2 L482; item 25's working conditions).

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 62 | **Step 2 amendment** | The three two-instance convergences (items 36, 37, 38) and the shared-root map (item 49), for Stage B's comparison with the other units. | items 36–42, 49 |
| 63 | **Step 2 amendment** | The grudging-tolerance candidates (item 43) and the shape note (item 48), to be counted under spine Q-12. | items 5, 13, 21, 26, 43, 48 |
| 64 | **Step 2 amendment** | CF-4's re-read under `DR-147` item 1, with §22 read at its source first: which part of the keeping sits in the 26.2% mandated share (curation, cataloging, the relay), and which in the 43.6% free. | items 4, 34, 44; REQ-1 |
| 65 | **Step 2 amendment** | The early-human pointers (RF-1, RF-2), recorded as pointers for the reserved work only. | items 8; RF-1, RF-2 |
| 66 | **Step 3** | Verify the UNVERIFIED lines listed under Cautions that a contribution leans on; read the WANTED documents named there. | Cautions |
| 67 | **Step 3** | The physical questions: whether the city's warmth and power supply puts anything into the air its instruments use (item 7); how the archive is kept apart from the city's warmth (item 22, RF-5); whether the inherited equipment documents itself (item 32). | items 7, 22, 32 |
| 68 | **Step 3** | The Unrecognized Instrument (Step 3.6) for row 59's capacity half, with the candidate forms of item 46. | items 28, 32, 38, 46 |
| 69 | **Phase 2** | The made week beside the made night, structure only (item 20); the sky's turning points as the year's only markers (items 33, 40). Content waits for the cultural synthesis. | items 20, 33, 40 |
| 70 | **Phase 3** | Curation booked project by project against §22 (items 4, 34); the outbound cold leg as the cost of any export of material (item 23); growth, not storage, as the archive's cost (item 30). | items 4, 23, 30, 34 |
| 71 | **Phase 4** | Keepers working in the keeping cold (item 25); the rotating-duty mechanism for distributed costs (items 12, 18); the continuous trade outside the shared rhythm (item 21); leavings that stay visible (item 19). | items 12, 18, 19, 21, 25 |
| 72 | **Phase 5** | Results go out, material stays (items 14, 23); any human use of what the city keeps passes through the outbound leg (item 23; row 58); the ground line as the heavy line (item 10). | items 10, 14, 23 |
| 73 | **Phase 6** | The archive as a court of appeal (item 1); loss without decay (item 3); the object kept, the understanding not (item 28); the oldest record as the least checkable (item 17). | items 1, 3, 17, 28 |
| 74 | **Phase 7** | Who decides allocation and drawdown (items 5, 26; a majority-vote committee is one real model, R1 L306); on-site final authority in an isolated working site (R1 L124, L212); protected instrument zones and anti-littering rules as policy, kept out of the capability frame (items 7, 13, 19; `02` §3.3); who keeps the clock (item 33). Law waits for the DCI. | items 5, 7, 13, 19, 26, 33 |

---

## Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted
- **RF-1 — Pointers on the dead, for the reserved work only (`DR-147` item 2(d), `DR-148` items 1–2, `DR-149`; spine row 50).** The
  host town's charnel house, where bones moved in a "second funeral" when a grave was reused (R1 L361, recorded there "as fact only, per
  the deferred mortuary question"); a camp's moment of remembrance at bedrock for its logistics chief (R2 L196, L226); a valley grove kept
  as "a living monument" to massacred ancestors (R2 L410); a camp left in the ice on the assumption of permanent burial, now projected
  to re-emerge (R2 L200). **Recorded as bearing on the reserved question, never as an answer:** no mechanism, rite, layout or monument is
  drawn from them, and how these robots handle death stays reserved until after the DCI (`DR-149`).
- **RF-2 — Altitude illness as real-world comparables for the early humans' deaths** (item 8; R1 L125; R2 L214). Supports `DR-147` item
  2(c) and the human side of CF-7's re-read. Not adopted as any account of what happened; dates, numbers and names wait (`DR-16`).
- **RF-3 — The tree-ring lab's origin as one inquiry joining the sky and the deep record** (item 2; R1 L31). *Would decide:* whether row
  13's split (astronomy first, no admitted parent need) softens. Not adopted; Stage B.
- **RF-4 — Summit's "Robotic" scenario** (R1 L149): recorded so that no later reader carries it; it is about unattended instruments.
- **RF-5 — The archive's one warming risk is the city's own warmth** (item 22; inference from R1 L297 and spine row 8). Not adopted;
  Step 3.
- **RF-6 — Supply by order** (item 29; R1 L354). A candidate for row 56's address; transcription risk. Not adopted.
- **RF-7 — The spine's display numbering.** The Read display numbered the spine one line beyond `wc -l` (763 against 762); this reader's
  PROOF block for entry 3 is taken from `sed -n`. Recorded for the verifier.

### Requests (REQ)
- **REQ-1 — §22 of the industry sheet, at its source** (`DR-147` item 1 says it governs and is read before the amendment writes from it).
  *Holds back:* items 4 and 34's placement, item 44. *Did instead:* stated the question and used §22's figures only as `DR-147` records
  them. *Sensitivity:* high.
- **REQ-2 — The tree-ring lab's loan pages, read directly** (R1 L40). *Holds back:* item 5's own grounding (item 26 carries the
  mechanism on SOURCED lines meanwhile). *Sensitivity:* low.
- **REQ-3 — The current Summit Station Guide and Travel Policy** (R1 L490–491; R2 L478). *Holds back:* item 13's detail. *Sensitivity:*
  low.
- **REQ-4 — The city's warmth and power supply** (carries spine REQ-5). *Holds back:* items 7 and 13, both conditional. *Sensitivity:*
  moderate.
- **REQ-5 — To the orchestrator: the graph hook.** A notice fired on Read calls; disregarded under `DR-145` item 2, with `DR-6`;
  recorded so the carve-out stays visible.

### Questions for the developer (Q)
*Every recommended answer is PROVISIONAL until the developer rules.*
- **Q-1 — May a structural finding about a made rhythm (a made week, marked by a gathering; item 20) enter the Step 2 amendment while its
  content waits for the cultural synthesis?** **Recommended answer (PROVISIONAL):** yes, as structure only (that the week is made and
  marked), with no dish, drink, music or celebration written (`DR-140`).
- **Q-2 — May a real-world comparable figure be stated beside Kunlun's own (item 22: the facility's −36 °C and −20 °C lines against
  Kunlun's monthly means)?** **Recommended answer (PROVISIONAL):** yes, stated flatly as a real-world comparable, one of the peer-free
  substitutes the ONE LOCATION law allows, on monthly means only.
- **Q-3 — How should the US federal ice-core cluster be counted (Summit, GISP2, the facility, and the tree-ring lab's NSF-funded
  curation)?** **Recommended answer (PROVISIONAL):** as one root for any practice traceable to the shared funder or institutions; the
  tree-ring lab counts separately only where its practice does not depend on that funder (for example its society-run field school,
  R2 L39), and this profile still counted it with the facility, conservatively (items 36, 38).
- **Q-4 — Is item 5/26's "drawing on the keep spends it" a grudging tolerance or a policy?** **Recommended answer (PROVISIONAL):** a
  grudging tolerance for the use itself (permitted, costed to the record, read as the price of research); any rule on who may draw goes
  to Phase 7 (`02` §3.3) with spine Step 1 REQ-6 (a rule on the archive's outflow).

---

*Note on the PROOF blocks below: entries 5 and 6 carry positional lines with demonyms or names the brief forbids in this text, so their
blocks come first, each followed by its EXEMPT line; the remaining blocks follow, so that nothing is written after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K06_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 503
L1: # Kunlun_K06, inspiration place research, Round 1
LMID: - NorthGRIP camp layout and life (Swedish Polar portal page refused 403; no other source found). GRIP camp-life accounts (only the 1994 camp paper's abstract; NIPR PDF redirects to signed storage, AWI 1992 press release blocked by bot protection). Any Greenlandic-language source.
LLAST: 
QUOTE: Cores must stay below −20 °C; above −15 °C air bubbles can start to escape.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K06_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 489
L1: # Kunlun_K06, inspiration place research, Round 2
LMID: 11. `Dye 3 ice core drilling 1979 1981 radar station DEW line camp life Danish American Swiss drillers living at station` — led to *Frozen Annals* PDF.
LLAST: **Sensitive histories reported (neutrally):** the 1734 night deportation of Salzkammergut Protestants to Transylvania and the 1601 suppression in Hallstatt (now sourced from a local page); the Navajo Land Claim tree-ring dating and the Fearing Time/Long Walk research; Camp Century's waste, Project Iceworm's concealment from Denmark, and the 2018 Denmark–Greenland cleanup agreement that excluded Camp Century; the shooting of polar bears at Summit (2018) and EGRIP (2016, 2018) under Greenland protocols; a Dye 3 station leader's suicide as told in a memoir (stated plainly, no detail sought); the three 19th-century massacres remembered at Bahsahwahbee (Spring Valley, Nevada) and the tribes' campaign for protection; the Denver Ordnance Plant's contamination and cleanup. **No Indigenous-land or sovereignty dispute specific to Summit Station or the deep-core camps was found;** the camps report to "Danish and Greenlandic authorities" under expedition permits, Greenlandic ministers and press have attended camp milestones, and the one sovereignty question met in the lineage is Camp Century's abandoned waste.
QUOTE: "The former chief officer of the Salzwelten Mine signed a contract allowing the archive to remain there rent-free"; MOM pays for any expansion of the niche, "around 200,000 euros each time"; Kunze works from his home studio to keep costs down; crowdfunding pays for new tablets and space.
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
QUOTE: ⭐ **Independent convergence among unconnected inspiration places is evidence; places that share a root count once** (developer ruling `DR-141` item 3, 2026-11-17; stated in full in `00_RUNBOOK.md` Step 3, item 3.4, L2620).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K06.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K06`: Kunlun, candidate list (ice cores, tree rings and deep-time archives)
LMID: - **#25** Laboratory of Tree-Ring Research, Tucson // claim to test: An archive of wood samples treated as a record of deep time, long housed under a stadium (K8). // care: Verify the current building.
LLAST: - **#41** Long Now Foundation (10,000-Year Clock, Rosetta Project) // claim to test: Institutions built to keep records and thinking on a deep-time scale (K13). // care: none
QUOTE: The picks below were drafted from general knowledge on 2026-10-26 and have NOT been verified.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
