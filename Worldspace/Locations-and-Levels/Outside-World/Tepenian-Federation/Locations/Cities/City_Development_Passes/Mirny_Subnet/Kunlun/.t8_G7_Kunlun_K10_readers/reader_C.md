# Reader C — T8 Round 1, Kunlun Step 2 amendment, Stage A: the G7 profile of research unit Kunlun_K10

*Frozen brief: `Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_Kunlun_K10.md`. Reader C; every series numbered from 201. Nothing here
is declared complete. Every finding is a proposal for Stage B.*

## 0 · Reading log

- Output file created with Write, 2026-11-30.
- List file read with Read: 7 entries, the same 7 the brief's §0 item 3 names, at the same spans. No disagreement between brief and list.
- Entry 1 (runbook) read in two Reads, one per span: 2540-2568 (29 lines), 2614-2624 (11 lines); admitted set 40 lines. First line, at 2540: "# Step 2 — Build the spine". Middle line, set line 20 = 2559: "   > other quarantined them. **Never report a shape...". Last line, at 2624: "it.**" (checked with sed).
- Entry 2 (generators) read in four Reads, one per span: 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66); admitted set 223 lines. First line, at 106: "# 2. The generator stack". Middle line, set line 112 = 379: "A location's function is what it is *for*...". Last line, at 636: blank (checked with sed: an empty line).
- Entry 3 (spine) read whole in two Reads (display 1-385, 386-763). `wc -l` gives 762, and `sed -n '762p'` returns the SP-24 row, which the Read display numbered 763; so the display carries one extra numbered line somewhere after display line 382 (sed 381 and 382 match the display). Count used: 762. First line: "# Kunlun — ULM Step 2: the spine...". Middle line, (762+1)//2 = 381: "     conditions their work needs.** On the cost-dominant question..." (checked with sed). Last line, 762: "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line**...". Spine citations below are by row, CF, RF, REQ and Q numbers, never by display line, so the shift does not touch them (RF-204).
- Entry 4 (unit input) read whole: 11 lines (`wc -l`; no phantom). First line: "# Research unit `Kunlun_K10`: Kunlun, candidate list...". Middle line, 6: "- **#52** CERN, Meyrin // claim to test...". Last line, 11: "- **#57** Star City (Zvyozdny gorodok)...".
- Entry 5 (R1) read whole in three Reads (1-216, 217-366, 367-506 on display). `wc -l` gives 505; display line 506 was the phantom final line. First line: "# Kunlun_K10: Inspiration place research, Round 1". Middle line, (505+1)//2 = 253: "16. `Dubna Kh-101 Raduga missile production..." (checked with sed). Last line, 505: "- WebFetch calls: **131**..." (checked with sed).
- Entry 6 (R2) read whole in three Reads (1-208, 209-358, 359-504 on display). `wc -l` gives 503; display line 504 was the phantom. First line: "# Kunlun_K10: Inspiration place research, Round 2". Middle line, (503+1)//2 = 252: "10. `Dubna JINR foreign staff housing hostel..." (checked with sed). Last line, 503: "- WebFetch calls: **136**..." (checked with sed).
- Entry 7 (rulings) read in one Read, 2095-2121 (27 lines). First line, 2095: "## `DR-147` · ✅ **KUNLUN'S STEP −1...". Middle line, set line 14 = 2108: "| | |". Last line, 2121: "| **Files** | ... Recorded 2026-11-29 17:08. |" (checked with sed).
- No other file opened. No grep, awk or other command run on any file; `wc -l` and `sed -n 'Np'` used only on listed files, inside their admitted ranges, to check counts and positional lines.
- The graph hook fired on most Read calls ("Prefer `graphify query`..."); disregarded under `DR-145` item 2, with `DR-6` (REQ-205).
- PROOF fields compared read-only against the sources after drafting: all seven blocks match the sed and Read output above.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540-2568, 2614-2624 (40 lines) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106-124, 240-309, 357-424, 571-636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL (762 lines) | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K10.md` | FULL (11 lines) | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K10_Inspiration_Place_Research_R1.md` | FULL (505 lines) | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K10_Inspiration_Place_Research_R2.md` | FULL (503 lines) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095-2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Exposure and quarantine.** Entry 2's span names other locations only as method; the spine's lines naming other locations were read as
  method or national canon only; entry 7's verbatim lines carry two collaborating stocks' demonyms and a file path naming Kunlun's
  research; read as canon of `DR-147`/`DR-148`, nothing reproduced. The rounds name real-world places that are not picks (cities, nations,
  communes, a polar program's stations); none is carried as a Tepenian location, and none is used to compare Kunlun with anything.
  Three picks (#54, #55, #57) lie in the real-world country that is one of Kunlun's middle-tier origin rows (brief §4 item 4); that fact is
  a coordinate only and is never read as heritage (Q-205). The real station's operator appears nowhere in this unit's research.
- **Not opened:** the candidate list, the official picks file, the spec, the contract, the frame, Step 1, `16` §22, the slang files the
  rounds name, the symbol files, the city's culture and vision files, `Test_Runs/`, the memory folder, the graph output.

**Generators used:** **G7** only, real-world inspiration (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as
the spine cites it at its "Generators used" line: "deferred to Step 3 in the contract; profiled here provisionally"), now researched in
two rounds for this unit (`DR-138` item 2; `DR-144`; `DR-146`). G2, G3, G4, G5 and G8 are read only as the spine states them, as the
frame each contribution is adjusted to; they are not re-run.

---

## Claims tested

| # | Row | Place | Claim to test (entry 4) | What the rounds found | Round and lines |
|--:|--:|---|---|---|---|
| 201 | 52 | CERN, Meyrin | A multinational lab funded by member-state shares, with a cafeteria as its famous meeting place | **CONFIRMED for the cafeteria half, NOT SETTLED at source for the shares half.** The restaurant as the place where physicists and engineers trade ideas is SOURCED (CERN's own account, a resident's account, the Exploratorium). The basis of the shares (net national income) and the budget figures are UNVERIFIED (search summary; finance pages not opened). The rounds sharpen the claim: the shared-hall role is spread over the restaurant, the Staff Association's clubs and a parent-founded kindergarten; and most of the "17,500 people" are users on site under a fifth of the year. | R1 L21, L30, L42, L43, L46; R2 L23 |
| 202 | 53 | Arts at CERN | An artists' residency inside a science lab: arts grown from a science community | **NARROWED.** A residency inside a lab, yes; grown from the community, no: designed top-down (2009-2011), adopted as a cultural policy with an outside board, paid mainly by outside funders (2016 budget CHF 210,000, of which 125,000 fundraised). The "grown from the community" half is true of the staff-made culture that preceded and runs beside it (choir 1974, a staff music festival 1989, a staff band 1990, art@CMS 2012). The lab's own retrospective says it was "perhaps not so well understood at CERN." | R1 L113, L117, L125, L137-138, L142; R2 L140-141 |
| 203 | 54 | JINR, Dubna | A multinational institute where member states send scientists to a shared science town | **CONFIRMED in mechanism, CORRECTED in history.** Sending is SOURCED: scientists hired "on the recommendation of the plenipotentiary" within quotas; national groups with leaders appointed by the plenipotentiaries. Corrections: the site was built 1946-1949 as a secret state project, partly with camp labor, and handed to the international institute in 1956; "shared" is qualified (foreign families lived well under the security department's watch; several members left in 2022). | R1 L191, L194, L200, L217, L223; R2 L206, L231 |
| 204 | 55 | Akademgorodok, Novosibirsk | A purpose-built science town whose clubs (the café-club) and 1968 song festival grew from the scientists themselves | **CONFIRMED, with dates sharpened and an ending added.** The café-club founded 1 December 1963 by young scientists in a former canteen; the festival 7-12 March 1968; the festival and a protest letter brought party penalties and the club's end in early 1969. Round 2 adds that the club movement continued in the 1970s-1980s inside official institutions (about 40 clubs). | R1 L271, L286, L300; R2 L285 |
| 205 | 56 | Los Alamos ("The Hill") | A closed mesa town of selected specialists, with a lodge as its shared hall | **CORRECTED (three corrections).** The lodge was the wartime shared hall but was inherited from a ranch school (1928); the town depended from the start on workers bussed up daily from the valley villages and the nearest Pueblo; the site was taken partly by displacing homesteading families paid far less per acre (a USD 10 million fund in 2004). Fenced and gated until 18 February 1957. | R1 L341, L346, L349, L354, L358 |
| 206 | 57 | Star City (Zvyozdny gorodok) | A closed town of credentialed specialists built around training for space | **CONFIRMED.** Founded by military order (11 January 1960) as a secret training unit; today a closed administrative formation entered by pass; its life turns on crew training, with instructors, doctors, divers and survival trainers around it. Round 2 adds the legal perimeter (who may live there, by category) and a 2010 portrait of decline. | R1 L408, L412, L433; R2 L412-413, L416 |

---

## G7 by pick and quadrant

*How to read the tables.* Each contribution is a statement about **Kunlun at its height, Census I** (robot-only, 148,497 residents, ~4,093 m,
the polar night and the inverted year, astronomy first, the orbital relay, the ice and seed records, the shared outpost; physics, function,
founding and network as the spine states them), adjusted from the pick's research. "Spine bearing" names the spine row, CF or list item
(a)-(g) and how (SUPPORTS / ADDS / CONTRADICTS / NARROWS). The third-order column says how far the **research** carries the chain;
where Kunlun's own step is inference, it says so. A research line marked UNVERIFIED by the rounds is flagged where a contribution leans on it.

### 52 · CERN, Meyrin

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 207 | **STRENGTH** | **A shared daily necessity, taken at common hours, becomes the place where separate trades meet.** At CERN the necessity is a meal: the restaurant is crowded at fixed hours and is "one of few places where high-energy physics is ordinary table talk." Kunlun's residents do not eat; the one necessity every resident shares on a common clock is the warm rest and recharge (rows 8, 10). If that rest is taken in common space, it is the city's cross-trade meeting; if taken apart, the city has none. Which it is waits on the layout (row 49; REQ-11). *The restaurant itself is a transcription and is not carried.* | R1 L21, L42 (SOURCED); R2 L51 (SOURCED, a joint committee runs it) | rows 8, 10: **ADDS** (a social face to a cost the spine calls invisible), conditional on layout | Research carries (1) a necessity at fixed hours → (2) the trades mix there. Kunlun's (3), inference: the trades that break the shared night (the relay and the dark-season observing; RF-13, CF-2) miss the city's common hour, so the work the city ranks first is the one least present at its common rest. |
| 208 | **DEFICIT** | **No body of practitioners passing through.** CERN's people are mostly visitors: of 12,405 users, 5,042 were on site 0-10% of the year and only 1,017 for 91-100%; a summer-student population arrives and leaves each year. Its work is renewed by people who come and go. Kunlun cannot be visited by any human (row 5), and no admitted line names robots who visit; everything it learns from outside arrives as signal or record (rows 14, 32). | R2 L23, L34 (SOURCED); R1 L29 | row 40 (renewal): **SUPPORTS**; row 32 (what it receives): **ADDS** a named absent channel, the visiting practitioner | Research carries (1) visitors bring and take work → (2) the lab's working body is mostly transient. Kunlun's (3), inference: its methods change only as fast as records and signals arrive, and the founding seam (row 21) is never refreshed by a living practitioner from outside. |
| 209 | **STANDING COST** | **Preventive upkeep is what stops first when attention lapses.** CERN's periodic check-ups for about 1,700 people lapsed from 2016 through staff shortage and the pandemic, while the infirmary's daily service went on. Adjusted: Kunlun's running parts (row 9) and its record-keeping (row 17) carry a preventive half that can lapse without anything breaking at once: the "lapse, not collapse" of row 55. | R2 L30 (SOURCED). *In support, UNVERIFIED:* R1 L59 (the year-end technical stop as the infrastructure crews' busiest time; 24/7 control-room shifts) | rows 9, 17, 55: **SUPPORTS**; list (e): the upkeep is a named trade at CERN | Research carries (1) staff short → (2) preventive checks drop while visible service continues. (3) is the spine's own row 55: the lapse surfaces later as a failure. |
| 210 | **GRUDGING TOLERANCE** | **Does not apply here, because** the two candidates in the research rest on structures Kunlun's lines do not write: a two-tier staff split by place of recruitment (833 local recruits outside the international-benefits system) needs outside hiring, and Kunlun is one body under one set of national robot universals (row 33); and "incivility toward catering staff" needs a named service trade, and the payer of Kunlun's distributed costs is unwritten (row 43). | R2 L24, L51 (SOURCED) | rows 33, 43: none | — |

*Divergence stated:* the member-state shares do not apply: Kunlun is one nation's city, and its origin rows are heritage rows, never
contributors (row 33; `DR-12`; brief §4 item 8); the shares' basis is UNVERIFIED in any case (R1 L30). The internal tax (R1 L38,
UNVERIFIED) is not used.

### 53 · Arts at CERN residency

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 211 | **STRENGTH** | **An outside questioner returns researchers to why their work matters.** Scientists said talking with artists helps them "recall why their work matters" and see "the bigger picture"; more than 60 staff answered one call to join; "nor has it been difficult to find scientists willing to work with the artists." Adjusted: Kunlun's first purpose, astronomy, has no admitted parent need (row 13), so its reasons must come from inside the city. No human questioner can come (row 5); the one written candidate for a questioner inside the city is the resident the function does not hold (rows 19, 48). *Provisional: a mechanism, not a role; no such resident's activity is written.* | R1 L139 (SOURCED); R2 L141 (SOURCED) | row 13: **ADDS** (where the first purpose's reasons come from); row 19: **ADDS** a candidate place for the resident outside the function | Research carries (1) questions from outside the discipline → (2) researchers recall purpose. (3) is not in the research. |
| 212 | **DEFICIT** | **A culture installed from above, into a working place, is received as extra work.** The 2011 partnership "was perhaps not so well understood at CERN. Was this something that CERN should be doing and who was paying for it all?"; it "implied a great deal of disruption and additional work." Adjusted: Kunlun's culture "has to be the city's own" (row 33); this pick says a culture brought in by program is read as a burden, and the culture that took was the one staff made themselves. | R2 L141 (SOURCED); R1 L113, L117 (SOURCED) | row 33: **SUPPORTS**; and **NARROWS** how any later phase may write Kunlun's arts: from residents, never by program (arts wait for the cultural synthesis, `DR-140`; brief §4 item 12) | Research carries all three: (1) imposed → (2) received as extra work → (3) the staff-made choir, festival and band ran alongside, separately (R1 L113, L137). |
| 213 | **STANDING COST** | **Approved work that is not budgeted must win its keep every year.** The program was "conceived from the start to be mainly self-funding": CHF 210,000 a year in 2016, CHF 125,000 of it fundraised by the team. Adjusted: whatever Kunlun does that sits outside its mandated share carries a regenerating cost of justifying and resourcing itself. **Under `DR-147` item 1, §22 governs (26.2% mandated, 43.6% free)**; whether astronomy, the relay and the archive sit in the mandated or the free share is not readable from this list (REQ-201). | R2 L140 (SOURCED) | CF-4, row 13: **NARROWS** (if the first purpose sits in the free share, its standing cost includes justifying itself); list (b) | Research carries (1) self-funding → (2) outside partners → (3) outside bodies "buy access to the lab" (R1 L142). Kunlun's (3) waits on §22. |
| 214 | **GRUDGING TOLERANCE** | **Approval without money.** The cultural board gives selected projects a "letter of approval" to help them "seek external funding"; the cost "is borne by external funders." The polar artists-and-writers program in the same pick's research does the same: "does not provide direct funding," participants pay all production costs. Adjusted: in Kunlun, what lies outside the held work is permitted and unprovided (rows 19, 41); this pick gives the mechanism exactly: permission is granted, provision is withheld, and the cost reads as the doer's own choice. | R1 L117, L125, L142 (SOURCED); R2 L149 (SOURCED) | rows 19, 41: **SUPPORTS**; row 27: moves G7's grudging tolerance from silent to present (list (a)) | Research carries (1) permitted, unfunded → (2) only those with outside backing do it → (3) what is made is shaped by the backers (R1 L142). Kunlun's (3), inference: no outside backer is written, so the backer is the resident's own free time (43.6% free, `DR-147` item 1). |

*Divergence stated:* a residency for human artists does not apply (row 5; brief §4 item 2). The polar program's medical and no-installation
rules are rules for humans in a polar program and are not carried. The two programs share no root on the research (one a lab's cultural
policy, one a national science foundation's logistics); but both sit in pick 53's research, so they are one pick, not a convergence.

### 54 · Joint Institute for Nuclear Research, Dubna

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 215 | **STRENGTH** | **The institution carries the town.** Parts of the city's infrastructure are "under the patronage" of the institute; its trade union runs the leisure economy (vouchers, camps, sport, culture); its library, founded under the secret laboratory, is free to staff and the institute district; the House of Scientists was founded by the director's order. Adjusted: Kunlun's whole population is its workforce (row 13: 148,497 counted as workforce), so the function's own institutions are the only institutions any admitted line implies; services would reach residents through the work. *What it does not notice it is good at:* its civic life and its work are one structure. *Capability only: who decides is Order (row 47), and law waits for the DCI.* | R2 L200, L202, L215 (SOURCED); R1 L209 (SOURCED) | row 14: **ADDS**; row 47: **NARROWS** (an author exists for services if the function's institutions provide them) | Research carries all three: (1) institution provides → (2) residents' civic life runs through the employer → (3) outsiders pay: the library asks "everyone else" for a deposit (R2 L202). Kunlun's (3): the resident outside the function (row 19) is outside the services too. |
| 216 | **DEFICIT** | **Provision keyed to the shared clock fails those who work against it.** The staff survey: "the canteens of the site work effectively until 14:00, after that it is practically impossible to get a hot meal, although many people work shifts, including at night." Adjusted: Kunlun's night is kept by the clock (row 10); the relay may break it (row 18) and the observing season is the dark (CF-2). *Characteristic failure:* whatever the city provides on its shared clock (warmth, charge, its services) fails the off-clock trades. | R2 L199 (SOURCED) | RF-13, row 18, CF-2: **ADDS** a characteristic failure | Research carries (1) service on the day shift's hours → (2) the night shift is unserved. Kunlun's (3), inference: the trade the city ranks first is served last. |
| 217 | **STANDING COST** | **A reserve kept against the supplier's lapse.** The seven-year plan holds a director's reserve fund of 5% of contributions "to soften the negative consequences … of crises in the economies of member states." Adjusted: Kunlun's supply is "in the parent" (row 56), and on admitted lines some of its warmth and charge comes from "stores laid in" (row 7); a place supplied from outside keeps a standing reserve against the supplier's failure. Whether the cold keeps such a reserve for nothing (row 1) depends on what is stored: a store of materials is a still thing; a charge store is not written (REQ-5; write rule: no rate or temperature). | R2 L233 (SOURCED) | row 56: **ADDS** a candidate standing cost; list (c) | Research carries (1) outside supply → (2) a reserve held. (3) is unresearched. |
| 218 | **GRUDGING TOLERANCE** | **A grievance is permitted and has no channel.** "There is no complaints-and-suggestions system, so staff treat the annual survey as a kind of hotline." Adjusted: Kunlun has no written author for what it keeps (row 47), and its two "in the parent" addresses carry under-reporting as the expected shadow (rows 56, 62). Complaint is not forbidden; it simply has nowhere to go, so it surfaces late and in aggregate. | R2 L200 (SOURCED) | rows 47, 56, 62: **SUPPORTS** (under-reporting) | Research carries (1) no channel → (2) grievances appear once a year, in aggregate. (3) is the spine's own row 55: the gap is found afterward. |

*Divergence stated:* the national groups and their holiday receptions (R2 L206, SOURCED) do not apply at the height: there, origin is
ancestry, not identity (row 33; brief §4 item 7), and JINR's groups answer its recruitment by plenipotentiary quota (R2 L231), which
Kunlun has no line for. The "golden cage" of better-supplied foreign families (R1 L217) is not carried. The camp-labor founding is not
carried (RF-203).

### 55 · Akademgorodok, Novosibirsk

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 219 | **STRENGTH** | **Work held by disposition, without a clock.** The first institute introduced time-clock registration in August 1959 ("now not a free researcher but No. 89"), called it a "moral insult," abolished it on 5 October 1961, "and nobody started coming to work two hours later." Adjusted: Kunlun's work can be held by disposition (row 13, CF-4) while its **rest** is held by the clock (row 10). Both stand, on different objects: the clock governs warmth and charge, which physics imposes; the work needs no clock. **Under `DR-147` item 1 (26.2% mandated), CF-4 is re-read; this pick shows that a mandated share and an unclocked working day are compatible.** | R2 L279 (SOURCED) | CF-4, row 13: **SUPPORTS** the disposition reading, now beside §22; row 10: **ADDS** (the only enforced schedule is the rest) | Research carries (1) the clock removed → (2) attendance unchanged. Kunlun's (3), inference: a lapse in Kunlun's work shows only in the record (row 55), never at a gate. |
| 220 | **DEFICIT** | **What residents build outside the function has no standing, and can be closed from outside.** The café-club ended after the 1968 festival and protest letter; a youth cooperative with "no legal status," whose earnings reportedly supported many clubs, was closed in 1972 (UNVERIFIED); the club movement survived in the 1970s-1980s by moving **inside official institutions**. Adjusted: anything a Kunlun resident builds outside the function has no written author (row 47) and no written place (row 19); its characteristic failure is ending by a decision made by whoever has standing. | R1 L286, L300 (SOURCED); R2 L285 (SOURCED, abstract); R2 L284 (UNVERIFIED) | rows 19, 47: **ADDS** a characteristic failure; links to 215 | Research carries all three: (1) self-made → (2) no standing → (3) ended from outside; survival by entering the institutions (R2 L285). |
| 221 | **STANDING COST** | **Protecting the place's sited-for asset from the town itself.** The town was sited in a forest it valued; a forest-protection station (1957) ran a permit system; building split the forest into 167 plots, 78.4% under 0.3 ha; "no formal tree-felling ban by the founder was found; the rule in force was the station's permit system." Adjusted: Kunlun's sited-for asset is a condition, the still, dry, dark air (row 2), which "using … does not use up." **This pick NARROWS row 2: use does not consume the condition, but the town's own growth may.** Whether a warm city of 148,497 degrades its own sky (heat, light, exhaust, vibration) is a physical question no round researched (REQ-202). | R2 L280 (SOURCED) | row 2: **NARROWS** (provisional); list (e), (f) | Research carries all three: (1) the town grows → (2) the asset fragments → (3) a standing body and a permit system must police the town against itself. Kunlun's version waits on Step 3's physics. |
| 222 | **GRUDGING TOLERANCE** | **A cold venture allowed with a duty laid on others.** A winter ski trek in expected extreme cold that the founder "wanted to forbid" went ahead with the trade union required to stay in contact and a party secretary as duty rescuer. Adjusted: Kunlun's outdoors is permitted and made expensive (row 12); this pick adds that part of the cost falls on someone else, who must stand by. *Provisional on frame Q-5, as row 12 is; no temperature is written for any effect on a robot.* | R2 L294 (SOURCED); R2 L304 (SOURCED, residents' own "patrol" policing the commons) | row 12, CF-3: **SUPPORTS** and **ADDS** (the cost is shared with a standby) | Research carries (1) venture permitted → (2) someone stands duty. Kunlun's (3), inference: the venturer's choice costs a colleague's rest, a second break in the shared night (row 10). |

*Divergence stated:* the shared coal heap and stoves fired in turns (R2 L279, SOURCED) are an early-state picture; a pass writes the place
at its height and runs no earlier-state comparison (brief §4 item 10), so the visible warmth chore is not carried; at the height, mature
infrastructure is the state row 8 describes. The café-club, the song festival and the open-door custom (R1 L286, L295) are not carried
(arts and customs wait for the cultural synthesis, `DR-140`).

### 56 · Los Alamos ("The Hill")

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 223 | **STRENGTH** | **An inherited building becomes the community's center after its first use ends.** Fuller Lodge, a ranch school's dining hall (1928), taken over in December 1942, became the wartime shared hall (dining, lodging, theater and square-dance clubs) and is now the county's, housing the historical society and the arts council. Adjusted: Kunlun took up the station's infrastructure as its own (row 20; `DR-24`); an inherited structure can become a community's center, its first purpose gone. *The station's builder is a coordinate only (`DR-19`); no building, layout or use is invented.* | R1 L341, L358 (SOURCED) | row 20: **SUPPORTS**; row 22: **SUPPORTS** | Research carries all three: (1) inherited → (2) the community gathers there → (3) its upkeep passes to whoever claims it (remodeled, county-owned; R1 L358): row 22's debt that never closes. |
| 224 | **DEFICIT** | **The function stops on days the outside chooses.** "The whole lab would close" each year on the nearest Pueblo's feast day in January, for lack of maintenance workers; water pipes froze for several weeks in February 1946, "the low point of morale." Adjusted: Kunlun's supply is in the parent (row 56) and its one written road is Hwy 37 (row 30, provisional); when the outside's upkeep pauses, the inside stops, on the outside's calendar. *Characteristic failure* (row 7): a running thing stopping in the cold. | R1 L352, L354 (SOURCED) | rows 7, 38, 56: **SUPPORTS**; row 30: **SUPPORTS** (provisional) | Research carries (1) upkeep from outside → (2) the outside's calendar governs the inside. Kunlun's (3), inference: the city's stoppages are dated by its supplier, not by itself. |
| 225 | **STANDING COST** | **A rationed shared stock with a public meter.** A wooden water tank near the lodge had an outside gauge "showing the level, which told residents when they could bathe." Adjusted: the spine writes warmth and charge as distributed and invisible (row 8). This pick separates two objects: **the cost** of being alive (invisible, as row 8 says) and **the store** it is paid from, which a place can make visible to everyone. Both stand. *Provisional: Kunlun's supply and store are unwritten (REQ-5).* | R2 L344 (SOURCED) | row 8: **NARROWS** (invisible as a cost; the store may be visible) | Research carries (1) public gauge → (2) residents timed their use to the stock. Kunlun's (3), inference: the clock-kept night (row 10) could follow the store. |
| 226 | **GRUDGING TOLERANCE** | **Hazardous upkeep, protection late.** A valley worker who began at 16 emptied a trailer of contaminated fluids; "dosimeters came a year or more after he started." Adjusted: Kunlun's outdoor upkeep (rows 9, 12) carries a hazard nobody forbids, read as part of the job rather than of the place: `02` §3.2's stronger answer. | R2 L350 (SOURCED) | row 12, CF-3: **SUPPORTS** | Research carries all three: (1) the task permitted → (2) protection lags → (3) the worker frames it as his work, and asks for "credit," not redress (R2 L350). |

*Divergence stated:* the homesteaders' displacement (R1 L346) does not apply: no admitted line puts a prior population on Kunlun's site
(row 59, as the spine cites the rulings), and the early humans of `DR-147` item 2 joined the robots; they were not displaced (RF-203).
The housing hierarchy by rank and salary band (R1 L352; R2 L345) does not follow for one body under one set of universals (row 33).
The wartime Saturday drinking (R1 L360) waits for the cultural synthesis (`DR-140`).

### 57 · Star City (Zvyozdny gorodok)

| # | Quadrant | Contribution to Kunlun, adjusted | Research lines | Spine bearing | Third order |
|--:|---|---|---|---|---|
| 227 | **STRENGTH** | **A practice acquired once from a living institution elsewhere, then kept by logged repetition.** The center's diving group trained at a navy school in October 1969, all qualifying as "officer-diver," and carried the practice in-house: by December 2014 more than 2,170 test-training sessions and 74,000 descents in diving gear. Adjusted: Kunlun's practice could not be handed down from the station (row 21; `DR-25`), and row 59 addresses that "nowhere at all" for the handed-down form. This pick shows a second route: acquisition from a living institution of the nation, then keeping by doing. | R2 L416 (SOURCED) | row 59: **NARROWS** (the handed-down form stays "nowhere at all"; acquisition is a separate, peer-required address, not run in-run); CF-5: **SUPPORTS**; list (d) | Research carries all three: (1) trained elsewhere once → (2) carried in-house by repetition → (3) the log of practice becomes a record (row 14's record, now of a practice). |
| 228 | **DEFICIT** | **The fabric away from the function's center goes first when the payer changes.** Away from the main alley: "garbage heaps, broken lamps and crumbling plaster"; a burned dormitory still boarded up; "soldiers used to sweep the leaves, now no one does." Adjusted: Kunlun's inheritance must be kept up (row 22), and who pays the distributed costs is unwritten (row 43); this pick's characteristic failure is that the unpaid upkeep shows first at the edges, not at the ceremonial or working center. | R2 L413 (SOURCED); *the ownership detail ("could not even repair pipes it did not own") is UNVERIFIED* | rows 22, 43: **ADDS** a characteristic failure | Research carries all three: (1) the payer changes → (2) "no one" sweeps → (3) residents plant flowers and small gardens themselves (see 230). |
| 229 | **STANDING COST** | **Competence for a hostile setting is kept only by scheduled re-drilling.** Water-survival drills each summer, forest survival in winter, underwater sessions with divers and doctors, annual centrifuge runs; training paced by seasons. Adjusted: CF-5 says practice lives only while it is done; this pick says it must be **scheduled** to be done. In Kunlun the inverted year (CF-2) would set which drills fit which season. | R1 L433, L439 (SOURCED) | CF-5, row 17: **SUPPORTS**; list (e) | Research carries (1) practice decays unless drilled → (2) drills are seasonal. Kunlun's (3), inference: the dark season, full with observing, leaves the drills to the light season. |
| 230 | **GRUDGING TOLERANCE** | **Residents keep what nobody keeps, at their own cost.** "Some residents plant flowers and small gardens themselves"; separately, families are "something to the side," wives "marginally tolerated." Adjusted: in Kunlun what lies outside the held work is permitted, unprovided and paid by the doer (row 41). The family half does not apply: no admitted line writes families or bonds for Kunlun's residents (row 36; frame RF-11 reserved). | R2 L413, L419 (SOURCED) | row 41: **SUPPORTS** | Research carries (1) upkeep lapses → (2) residents do it themselves. (3) is not in the research. |

*Divergence stated:* the closed-town legal perimeter (R2 L412) and the memorial customs (R2 L421; R1 L423) are recorded only as pointers
to the reserved and ruled questions (RF-201, RF-202). The pre-flight customs (R1 L432) are mostly at another site on the research's own
account and are not carried. The waiting years of trainees (R1 L433) are not used.

**Tally:** six picks profiled; 24 cells: STRENGTH 6 contributions, DEFICIT 6, STANDING COST 6, GRUDGING TOLERANCE 5 contributions and
1 "does not apply" (210). Divergences stated beside the tables: 9 (CERN shares; internal tax; human residency; national groups; golden
cage; Los Alamos displacement; rank housing; Star City families; the early-state warmth chore).

---

## Convergence inside this unit

*Roots checked from the research. The three picks in one real-world state's science system (#54, #55, #57) share a root (one state's
1950s-1960s science-town policy; R1 L200, L274, L411) and count once; #52 and #53 are one institution and count once. #56 is independent of
both. The rounds' own "recurring kinds" note (R1 L482) is the researcher's, "not a comparison"; each reason below is checked here.*

| # | Practice | Picks and lines | Same reason? | Roots, counted | Bearing on Kunlun |
|--:|---|---|---|---|---|
| CV-201 | **Residents build the institutions of life that the work institution does not provide** (childcare, clubs, sport, music, a representative body) | CERN: parents' childcare (R1 L46), clubs any staff group can start (R1 L43), a staff body "almost at once" (R1 L53). Los Alamos: "isolation fostered a strong volunteer culture because families had to make their own entertainment" (R2 L365), the ski club voted into existence (R2 L356). Akademgorodok: childcare and supply self-organized (R1 L278, L280), clubs (R1 L286) | **Yes, checked:** the institution was planned for the work, and distance or newness closed the outside alternative (R1 L54 families from many countries; R2 L365 isolation; R1 L278 "no shops at first"). | **Three independent:** CERN, Los Alamos, the one-state group once. JINR's House of Scientists was founded by the director's order (R1 L209): a different reason, not counted. | rows 19, 41, 48: **evidence** that life outside the function is self-made in a place built for work. Content waits for the cultural synthesis (`DR-140`). |
| CV-202 | **Upkeep labor recruited near and placed below the scientists recruited far** | Los Alamos: valley workers bussed up; housing by salary band (R1 L354; R2 L345). Akademgorodok: builders' lower zone, workers' housing last priority (R2 L278). CERN: local recruits outside the international-benefits system (R2 L24). JINR: auxiliary staff "as a rule from citizens of the host country" (R2 L231) | **Yes:** scientists recruited from far, upkeep from near, ranked by place of recruitment. | **Three independent** (the one-state pair once). | **Does not follow for Kunlun on its own lines:** robot-only, one body, no outside recruitment written (row 33); the payer of upkeep is unwritten (row 43). A strong convergence with no ground in the place: **a transcription risk, not a finding** (RF-207). |
| CV-203 | **A closed perimeter by pass, defended or kept for security** | Los Alamos fence 1943-1957, residents resisting its removal (R1 L349-350); JINR regime-guarded sites (R1 L221); Star City's legal perimeter (R2 L412). Akademgorodok "never a closed city" (R1 L274) | **Same reason** (state security of military-linked work) for all three that closed. | **Two independent** (Los Alamos; the one-state pair once). | **Does not follow:** Kunlun's closure to humans is physics and a safety measure grown from the early deaths (`DR-148` item 3, `DEC-1201`), not secrecy. Divergence stated; pointer only (RF-202). |
| CV-204 | **A common table or hall where separate disciplines meet** | CERN's restaurant (R1 L42); Los Alamos's lodge (R1 L358); Akademgorodok's café-club in a former canteen (R1 L286); JINR's House of Scientists, founded "to bring together scientists of different member states" (R1 L209, L216) | **Yes:** specialists in separate laboratories need a common ground. | **Three independent.** | Kunlun has no meal; the adjusted mechanism is 207 (the shared warm rest). The canteen, café or lodge itself is a costume (Cautions). |
| CV-205 | **Unbudgeted or self-made work survives by entering an institution** | Akademgorodok's clubs moved inside official institutions (R2 L285); Arts at CERN aims at "separate funding within the context of the CERN & Society Foundation" (R2 L140) | Partly: both seek standing; the club movement for survival, the program for funding. | Two independent; reason only partly shared, so **weak**. | rows 19, 47: a pointer for Phase 7, not a finding. |

---

## What the unit could move in the spine

*A proposal for Stage B, never a rewrite. Grounds are this unit's research lines, as tabled above.*

- **(a) The grudging-tolerance quadrant.** This unit fills G7's grudging tolerance, silent at names-only (row 27): 214 (approval without
  money), 218 (a grievance with no channel), 222 (a cold venture with a duty laid on others), 226 (hazardous upkeep, protection late), 230
  (residents keep what nobody keeps). Four of the five **agree** with row 41 ("permitted, unprovided, paid in stopping and waiting") and
  row 12; none contradicts. **Proposed:** G7's cell in §2's GRUDGING TOLERANCE row moves from **S** to **A** (with G2, G3 and G5); row 42's
  "G4 and G7 are silent" narrows to G4 alone. Row 12 / CF-3 stays provisional on frame Q-5.
- **(b) CF-4 and row 13's divergence.** `DR-147` item 1 now governs the labor figure (§22: 26.2% mandated, 43.6% free); this unit supplies
  two real comparables for the re-read Stage B owes: 219 (work held by disposition while a mandate exists: the clock removed, attendance
  unchanged) and 213 (approved work that is not budgeted must win its keep). **Proposed:** CF-4 is re-read as "the city is mandated for part
  of its work and holds the rest by disposition," and the question becomes which of its purposes fall on which side; that needs §22 at
  source (REQ-201). This unit does not decide it.
- **(c) The supply's address (row 56).** 224 (the function stops on the outside's calendar) **supports** "in the parent"; 217 **adds** a
  candidate standing cost, a reserve held against the supplier's lapse. The address stays **in the parent, PROVISIONAL**; REQ-5 still holds.
- **(d) Row 21's remedy and row 25 / row 61's address.** 227 **narrows** row 59: the handed-down form stays "nowhere at all" (`DR-25`), and
  acquisition from a living institution elsewhere is a **separate, peer-required address** ("in a neighbor's present"), not run in-run, handed
  to Step 3.6 with the capacity half (Q-204). The unit's research also shows science towns founding their own schools (R1 L203, L281), which
  bears on Q-8; this reader proposes no change to row 61 until Q-8 is ruled.
- **(e) Row 9 and row 26.** 209 and 229 show precision upkeep and hostile-setting competence as **named, scheduled trades** that lapse
  first in their preventive half. **Proposed:** row 9 (running parts) is written as a named trade's cost when the phases name its trade,
  and its first failure is preventive (row 55's lapse). Row 26's "authority note" is a pick-1/pick-3 matter outside this unit; it stays
  unplaced (Q-9).
- **(f) The shape (rows 51-52).** On the spine's counting rule, the unit adds grudging-tolerance entries (a), one standing-cost candidate
  that is not function (221, provisional on physics) and one (217, provisional). Reading F stays **cost-dominant**; its thinnest quadrant
  thickens. Reading W is untouched (G7 is not in W). **The shape's label does not move on this unit alone.**
- **(g) The shared-root check.** Done inside the unit (above). And G7 here **partly shares G3's root**: the unit's picks are science
  institutions and science towns (entry 4 L1), so 207-209, 211-213, 215-216, 219 and 229 restate a function-city's conditions and count
  once with G3 where they agree; 214, 218, 221, 222, 224-226 and 230 do not rest on the function and may count as G7's own (RF-206; Q-201).
- **Rows 24-27.** **Proposed replacements:** row 24 (STRENGTH) by 215 and 223 (the institution carries the town; the inherited center),
  with 207 conditional on layout; row 25 (DEFICIT) by 216 and 224 (provision fails the off-clock trades; stoppage on the supplier's
  calendar), row 25's university note left to pick 4's unit; row 26 (STANDING COST) by 209, 221 and 229; row 27 (GRUDGING TOLERANCE) by
  214, 218, 222, 226, 230.
- **Row 8 and row 2.** 225 **narrows** row 8 (the cost invisible; the store may be visible); 221 **narrows** row 2 (use does not consume the
  condition; growth may). Both provisional.
- **The named axis (row 64)** stands. The unit supports its second half: the keepers cost, and their costs lapse first at the edges and in
  the preventive half (209, 228). Nothing here names a supplier or a payer.
- **Deficit addresses (row 62).** No address moves; 227 adds a candidate peer-required address for row 59 (not run); 224 supports row 56.
- **G7 cannot move G2's physics** (as the spine records); 221 is a question **to** Step 3's physics, not a change to it.

---

## Cautions

- **Transcriptions (not carried):** a canteen, café-club or lodge as Kunlun's meeting place (CV-204; the adjusted mechanism is 207); national
  groups and their holiday evenings (#54); an artists' residency (#53); a song festival, a ski club built from a car engine, champagne at beam
  milestones, a ceremonial alley (#55, #56, #52, #57); a pass-and-gate regime (CV-203).
- **Vivid details that do not follow:** the two-class science town (CV-202); the bathtub hierarchy; the "golden cage"; the Saturday drinking;
  the wartime commissary at cost plus ten percent (R2 L344): none has a ground in Kunlun's lines.
- **Sensitive histories, as the rounds report them, none carried:** camp labor at the founding of the JINR site (R1 L200); prisoners on
  Akademgorodok's building sites, numbers disputed (R2 L278); the displacement and under-payment of the mesa's homesteading families and
  the 2004 fund (R1 L346); discrimination against the workers bussed up from the valley villages and the nearest Pueblo (R1 L354); the 1968 protest letter and its penalties (R1 L300);
  three scientists arrested for treason in 2022, one dying in custody, a spontaneous memorial removed (R1 L300); a report on military
  dual-use at JINR (R1 L223); CERN's ending of two states' cooperation agreements (R1 L62). Reported neutrally by the rounds; this profile
  uses none of them as a mechanism for Kunlun.
- **UNVERIFIED facts a contribution leans on:** R1 L30 (the shares' basis; not used); R1 L59 (CERN's 24/7 shifts and the year-end stop;
  209 leans on it only in support); R2 L284 (the youth cooperative; 220 leans on it in part, its SOURCED lines carry the finding); R2 L413
  (pipe ownership; 228 does not need it); R2 L416's last sentence (divers watching safety; 227 does not use it).
- **WANTED documents that would change a contribution:** R2 WANTED 1 (the nonscientific project history: commissary and supply; 224, 225);
  R2 WANTED 4 (the youth cooperative; 220); R2 WANTED 5 (the forest study's unread end; 221); R1 WANTED 7 (JINR's annual report: staff by
  citizenship and budget; 217); R1 WANTED 2 (the CERN Bulletin: restaurant hours and alcohol rules; 207); R2 WANTED 2 (the club-movement and
  film-club full texts; 220).
- **Origin-row caution:** three picks lie in the real-world country behind one of Kunlun's middle-tier origin rows. No contribution rests
  on that; G7 is structural (the spine's §1.4: picks judged on structural and thematic parallel, never on a shared nation). Q-205.

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Replace provisional rows 24-27 with the researched G7 contributions (proposal above); move G7's grudging-tolerance cell from S to A; narrow row 42. | 207-230; list (a), (f) |
| HF-202 | **Step 2 amendment** | Re-read CF-4 and row 13 under `DR-147` item 1 (§22 at source), with 213 and 219 as real comparables. | 213, 219; CF-4 |
| HF-203 | **Step 2 amendment** | The shared-root rule for G7 (which contributions count once with G3). | list (g); RF-206 |
| HF-204 | **Step 3** | Physics: does a warm, populated settlement degrade its own astronomical sky (heat, light, exhaust, vibration), and at what distance? Research before row 2 is narrowed. | 221; REQ-202 |
| HF-205 | **Step 3** | The Unrecognized Instrument (3.6): row 59's capacity half, and acquisition from a living institution elsewhere as a separate, peer-required address. | 227; Q-204 |
| HF-206 | **Step 3** | The supply and a reserve against its lapse, with REQ-5. | 217, 224 |
| HF-207 | **Phase 4** | The shared warm rest as the city's common hour (if the layout allows); the off-clock trades unserved; the store made visible against the cost kept invisible. | 207, 216, 225 |
| HF-208 | **Phase 4** | Life outside the function as self-made (CV-201); arts from residents, never by program; content waits for the cultural synthesis (`DR-140`). | 212, CV-201 |
| HF-209 | **Phase 5** | The supplier's calendar dating the city's stoppages; the function's institutions as the city's services. | 215, 224 |
| HF-210 | **Phase 7** | A grievance with no channel; self-made institutions ending by others' decision or surviving by entering the function's institutions; a duty laid on a standby by a cold venture. Law waits for the DCI. | 218, 220, 222, CV-205 |

---

## Reserved findings, requests and questions

### Reserved findings (RF)

- **RF-201 — Picks bearing on the reserved question of the dead.** Star City: "Before flying into space, cosmonauts come here and lay
  flowers" at a monument (R2 L421, SOURCED); its ceremonial alley holds memorial events (R1 L423, SOURCED). Akademgorodok: a spontaneous
  memorial to a scientist who died in custody, removed by police (R1 L300, SOURCED). These bear on `DR-148` items 1-2 and `DR-149` (the
  early humans' post-mortem apparatus and any monument, reserved until after the DCI). **A pointer for that later work only: no mechanism,
  rite, layout or monument is proposed.**
- **RF-202 — Picks bearing on a place closed to a category of people.** Los Alamos's fence, defended by residents for the "safety of
  children and grandmothers" (R1 L349); Star City's legal perimeter by category (R2 L412); JINR's regime-guarded sites (R1 L221). They bear
  on `DR-148` item 3 (`DEC-1201`: the ban on human presence is a safety measure grown from the early deaths, not a memorial or punishment;
  its legal form waits for the DCI). Their reason is secrecy; Kunlun's is physics. Pointer only.
- **RF-203 — Founding at human cost, not carried.** Camp labor (R1 L200), disputed prisoner labor (R2 L278) and displacement (R1 L346) are
  the research's founding histories. Kunlun's early humans **joined** the robots and died mostly of altitude sickness and lack of supplies
  (`DR-147` item 2); no admitted line makes them forced or displaced. Recorded so no later phase imports the research's shape.
- **RF-204 — The spine's display line count.** Read shows 763 lines; `wc -l` and `sed` show 762 (the last row, SP-24, is sed's 762). One
  display line after line 382 is split. PROOF uses the sed count. Harmless to this file; noted for the verifier.
- **RF-205 — The claim's funding half is unsettled at source.** The member-state shares' basis and amounts rest on UNVERIFIED lines
  (R1 L30); the finance pages were not opened. Not used.
- **RF-206 — G7 here partly shares G3's root.** The unit is "multinational science institutions and purpose-built science towns" (entry 4
  L1); contributions that restate a function-city's conditions count once with G3 (list (g)).
- **RF-207 — A strong convergence with no ground in the place.** CV-202 (upkeep placed below science) is three-times independent in the
  research and has no line in Kunlun's; it stays out unless a later phase names a separate keeping trade (row 43).

### Requests (REQ)

- **REQ-201 — `16` §22 at source** (carries spine REQ-7; `DR-147` item 1 says it is read at source before the amendment writes from it).
  *Holds back:* 213's and 219's placement against the mandated share; HF-202. *Sensitivity:* high.
- **REQ-202 — Step 3 physics: a settlement's effect on its own sky** (heat plumes, artificial light, exhaust, ground vibration) at a
  high, still, dry site. *Holds back:* 221 and row 2's narrowing. *Sensitivity:* moderate; it would add a standing cost that is not function.
- **REQ-203 — The layout** (carries spine REQ-11): is the warm rest taken in common or apart? *Holds back:* 207.
- **REQ-204 — The WANTED documents named under Cautions**, by the route the developer chooses. *Holds back:* 207, 217, 220, 221, 224, 225.
- **REQ-205 — To the orchestrator: the graph hook.** It fired on most Read calls; disregarded under `DR-145` item 2 with `DR-6`.

### Questions for the developer (Q)

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-201 — Do this unit's grudging-tolerance contributions fill G7's silent cell, and how are G7's contributions counted against G3?**
  **Recommended answer (PROVISIONAL):** yes, G7's cell moves from silent to agreeing (with row 41); count G7 as one column, with
  contributions that restate a function-city's conditions counted once with G3 and the rest as G7's own (list (g)).
- **Q-202 — May row 2 be narrowed ("growth may degrade the condition") before Step 3 checks the physics?** **Recommended answer
  (PROVISIONAL):** no; hold 221 as a candidate until REQ-202 is researched.
- **Q-203 — Does row 8's "invisible" stand against 207 and 225?** **Recommended answer (PROVISIONAL):** yes, as a statement about the cost;
  write beside it that the store and the common hour may be visible, two different objects (`02` §5.3), once the supply (REQ-5) and the
  layout (REQ-203) are known.
- **Q-204 — Is acquiring a practice from a living institution elsewhere a remedy for row 59, given `DR-25`?** **Recommended answer
  (PROVISIONAL):** yes, as a separate, peer-required address ("in a neighbor's present"), not run in-run and handed to Step 3.6;
  `DR-25`'s "nowhere at all" stands for the handed-down form.
- **Q-205 — Do three picks lying in the country behind one of Kunlun's origin rows risk a heritage reading?** **Recommended answer
  (PROVISIONAL):** no, provided Stage B states that no G7 finding rests on the picks' country and that G7 is structural; the GPS law and
  "composition names the stock" govern.

---

*Note on the PROOF blocks.* The blocks for entries 5 and 6 come first because each needs an EXEMPT line after it (their positional lines
carry real-world place names that are not picks); the blocks for entries 1, 2, 3, 4 and 7 follow, so nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K10_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 505
L1: # Kunlun_K10: Inspiration place research, Round 1
LMID: 16. `Dubna Kh-101 Raduga missile production New York Times 2022 JINR dual-use Ukraine sanctions August 2025` — found (claims contested across sources).
LLAST: - WebFetch calls: **131** (52: 40 · 53: 21 · 54: 18 · 55: 19 · 56: 17 · 57: 16), including failed and refused attempts. PDFs saved by WebFetch were read locally with `pdftotext` (Meyrin archives; Meyrin culture leaflet; Resonance call; JINR History Archive; Pushkareva and Zhidchenko 2023 and 2022; Vodichev 1995).
QUOTE: This makes the program a channel through which outside cultural bodies buy access to the lab, not a staff-funded culture.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K10_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 503
L1: # Kunlun_K10: Inspiration place research, Round 2
LMID: 10. `Dubna JINR foreign staff housing hostel ... young scientists` — found; weekly read.
LLAST: - WebFetch calls: **136** (52: 36 · 53: 34 · 54: 18 · 55: 19 · 56: 16 · 57: 13), including failed, refused and redirected attempts. PDFs saved by WebFetch were read locally with `pdftotext` (CERN Personnel Statistics 2024; *Meyrin Ensemble* no. 275; Champs-Fréchets history; Meyrin Protestant chapel history; Villaz FCC position paper; ICHEP 2016 Arts@CERN slides; Connect and Collide Stockholm terms; COLLIDE scientific-partner role; JINR Trade Union Report 2023; JINR staff survey 2023; JINR Staff Regulations; JINR seven-year plan finances; the Taganka-in-Dubna chapter; the Pritvits diary; two SB RAS Akademgorodok Day documents; the INP Ob Sea ski notice; the SB RAS club announcement; the CTC hydrolab history).
QUOTE: No formal tree-felling ban by the founder was found; the rule in force was the station's permit system.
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
QUOTE: **Independent convergence among unconnected inspiration places is evidence; places that share a root count once**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: *G7 by quadrant (provisional): STRENGTH 24 · DEFICIT 25 · STANDING COST 26 · GRUDGING TOLERANCE silent (27).*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K10.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K10`: Kunlun, candidate list (multinational science institutions and purpose-built science towns)
LMID: - **#52** CERN, Meyrin // claim to test: A multinational lab funded by member-state shares, with a cafeteria as its famous meeting place (K8, K10). // care: none
LLAST: - **#57** Star City (Zvyozdny gorodok) // claim to test: A closed town of credentialed specialists built around training for space (K14). // care: none
QUOTE: Every pick gets the same full depth.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
