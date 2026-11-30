# Reader C — Kunlun ULM Step 2 amendment, Stage A: the G7 profile of research unit Kunlun_K14

*Reader C of three. Frozen brief: `Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_Kunlun_K14.md`. Items numbered from 201 in every
series. Everything here is Proposed and provisional; nothing is declared finished. No web research was done; the two rounds are the evidence.*

## 0 · Reading log

- Output file created first, with Write. Brief read in full.
- List file `.t8_required_02.1_G7_Kunlun_K14.txt` read with Read: 7 entries (the Read display showed a phantom blank 8th line). The brief's
  §0.3 description and the list agree on all 7 entries and every span; no disagreement to report.
- Entry 1 (runbook): two Reads, one per span: 2540–2568 (29 lines), 2614–2624 (11 lines); admitted set 40 lines. First line "# Step 2 —
  Build the spine"; middle, position 20 = L2559, "   > other quarantined them. **Never report a shape..."; last, L2624, "it.**".
- Entry 2 (generators): four Reads, one per span: 106–124 (19), 240–309 (70), 357–424 (68), 571–636 (66); admitted set 223 lines. First
  "# 2. The generator stack"; middle, position 112 = L379, "A location's function is what it is *for*..."; last, L636, blank (after
  the "---" at L635). *(An earlier note here gave L380's words for the middle; corrected after checking L379 with `sed -n`.)*
- Entry 3 (spine): read whole in two Reads (1–385, 386–end); `wc -l` = 762 (the Read display's line 763 is the phantom blank). First
  "# Kunlun — ULM Step 2: the spine..."; middle, L381, "     conditions their work needs.** On the cost-dominant question..."; last,
  L762, "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line**...".
- Entry 4 (unit input): read whole; `wc -l` = 11. First "# Research unit `Kunlun_K14`..."; middle, L6, "- **#79** St Catherine's
  Monastery, Sinai..."; last, L11, "- **#85** Kōyasan...".
- Entry 5 (Round 1): read whole in three Reads (1–200, 201–400, 401–600); `wc -l` = 600. First "# Kunlun_K14 — Inspiration place
  research, Round 1"; middle, L300, "25. `कैलाश परिक्रमा..." (a query line in Devanagari script); last, L600, "- **WebFetch calls:** 113...".
- Entry 6 (Round 2): read whole in three Reads (1–170, 171–340, 341–503); `wc -l` = 503. First "# Kunlun_K14 — Inspiration place
  research, Round 2"; middle, L252, "21. `Kailash Mansarovar Yatra 2026 guidelines..."; last, L503, "- **Below the per-pick precedent...".
- Entry 7 (rulings): one Read, 2095–2121 (27 lines). First, L2095, "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle, position 14 = L2108,
  "| | |"; last, L2121, "| **Files** | ... Recorded 2026-11-29 17:08. |".
- Positional lines checked read-only with one `sed -n 'Np'` call inside the admitted ranges (lines 2540, 2559, 2568, 2614, 2624; 106, 379,
  636; 1, 381, 762; 1, 6, 11; 1, 300, 600; 1, 252, 503; 2095, 2108, 2121), with `cut` and `cat -A` applied to that output only.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K14.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K14_Inspiration_Place_Research_R1.md` | FULL, 1–600 | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K14_Inspiration_Place_Research_R2.md` | FULL, 1–503 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Not opened** (named by listed files, not on this list): the slang files the rounds point to; `WHAT_TO_LOOK_FOR.md` (the K-tags are
  used only as the rounds print them); the spec, contract, frame and Step 1 (cited only as the spine cites them); `16` §22; the city's
  culture, megasheet, vision and symbol files; `Test_Runs/`; the memory folder; the graph output.
- **Disclosure, for the verifier:** besides `wc -l` on the four whole-file entries, I ran `wc -l` on the whole files of entries 1, 2 and 7
  (it printed counts only: 3226, 806, 2121, and no text outside any span). The count of entry 7 shows L2121 is that file's last line.
- **Lines naming other locations** (the spine's subnet and highway lines, the rulings' names for the early collaborating stocks) were read
  as canon or method only. Nothing about another location is carried. Real-world places in the rounds are named only as the picks and
  their research; no real-world place in the rounds shares a name with a Tepenian location that I could see on this list.
- **The graph hook** fired on most tool calls ("graphify-out/graph.json exists but may be STALE... Prefer `graphify query`"). It was
  disregarded under `DR-145` item 2 (the ULM never uses the graph tool), with `DR-6` (REQ-205).
- **Rulings applied from entry 7:** `DR-147` item 1 (the labor figure is the industry sheet's §22, 26.2% mandated and 43.6% free, read at its
  source before the amendment writes from it); `DR-147` item 2 (early humans joined the robots in setting up the communications site, many
  died, they are buried at what became Kunlun, a monument is possible only); `DR-148` (the monument held; the pass's subject is the
  "post-mortem apparatus", by **the robots' own standard, not one taken from a human culture**; the ban on human presence is a safety
  measure, not a memorial or a punishment, item 3); `DR-149` (how these robots handle death is solved after the DCI is fully complete).

**Generators used:** **G7** only, the real-world inspiration generator, as the Step −1 contract's G7 row gives it
(`00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at its L88: "deferred to Step 3 in the contract"), run here on one
research unit, `Kunlun_K14`, under `DR-138` item 2. G2, G3, G4, G5 and G8 are named only where a G7 contribution bears on a spine row they
produced.

---

## Claims tested

*Claims are the unit input's drafting guesses (entry 4 L4: "NOT a fact"). The list carries rows 79 and 81–85; row 80 is not in this unit,
and that is the list's to say, not mine.*

| # | Row · place | Claim to test (entry 4) | What the rounds found | Result |
|--:|---|---|---|---|
| CT-201 | #79 · St Catherine's Monastery | A remote monastery that keeps one of the oldest libraries and receives pilgrims (K1). | The library holds (about 3,300 manuscripts in the Old Collection, 11 languages; called the oldest continuously operating library). Wider than claimed: a 6th-century compact with a settled guardian tribe, still kept by weekly shared bread-baking and mutual feast visits; the house under acute strain 2021–2026. Monks about two dozen (2025). R1 L21, L47, L55; R2 L20, L33, L48. | **CONFIRMED** (and wider) |
| CT-202 | #81 · Great St Bernard Hospice | Canons on a high pass for centuries, keeping hospitality and rescue for those who cross (K14). | Hospitality continuous since about 1050, year-round (about 6,000 summer and 8,000 winter guests, 2024). Organized rescue is past (last dog rescue 1955; canons "rarely" asked to search). The house's present outdoor duty is daily weather and snowpack observation for national services; paid winter guides served from about 900 to the early 1900s. R1 L127, L138; R2 L113, L122. | **NARROWED** |
| CT-203 | #82 · Mount Kailash kora | A circuit around a mountain no one climbs; the hardship of the high route is the merit (K2). | No recorded ascent; climbing prohibited (expedition ban, 2001); a 52–56 km circuit over a pass of about 5,600–5,650 m; hardship built into the meaning (a symbolic death and rebirth on the route; a Horse-year circuit counted thirteenfold; prostration circuits of about three weeks); riding allowed but brings far less merit. R1 L223, L227, L228, L247; R2 L201. | **CONFIRMED** (structure added) |
| CT-204 | #83 · Qoyllur Rit'i | A festival at a glacier near 4,700 m, where pilgrims climb at night and carry ice down (K2). | Setting (4,600–4,800 m by source) and night climb confirmed, but only the credentialed bear-figures (ukukus) climb the glacier; carrying ice is past tense, ended in the early 2000s (dated 2000 to about 2005 by source) and now forbidden; small bottles of glacier water instead. R1 L314, L317, L338, L351; R2 L268. | **CORRECTED** |
| CT-205 | #84 · Camino credential and compostela | Proof of the journey is a document earned stage by stage; the trip itself is the qualification (K6). | The qualification is only the last 100 km on foot or horseback (200 km by bicycle), proved by dated stamps at the start and end of each stage; the certificate is religious, with motive declared; both documents confer no rights, though the credential is in practice the ticket into the public hostels. Whether non-religious walkers get the same certificate is NOT SETTLED. R1 L397, L400, L401, L442; R2 L361. | **NARROWED** |
| CT-206 | #85 · Kōyasan | A monastery town on a mountain plateau that lodges pilgrims in temples (K4, K10). | About 117 temples on a plateau of about 800 m, 51–52 running temple lodgings; about 210,000 overnight stays a year (2023); a town of 2,605 (2025). Until 15 June 1906 a written list forbade women to reside, children under seven to live there and family registers to be kept. R1 L477, L480, L482, L483, L501; R2 L415. | **CONFIRMED** |

---

## G7 by pick and quadrant

*Every contribution is a statement about Kunlun at its height (Census I; robot-only; the physics, function, founding and network as the
spine states them), adjusted to Kunlun, with the research lines it rests on. "Research lines" cite R1 = entry 5, R2 = entry 6. Spine rows
and list items (a)–(g) are the spine's (entry 3). The write rule holds: a robot left in the cold can die; never how or below what temperature
(spine L20). Faith, rite and belief are not carried (`DR-140`); where a pick's mechanism is religious, only its structure is used (Q-201).*

### #79 · St Catherine's Monastery, Sinai

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 201 | **STRENGTH** | **A held record can give more than its keepers read when they set it down.** At the monastery, more than 160 palimpsests and about 6,800 pages were recovered from the held library (2011–2016) by a project with outside partners, and the 1975 "New Finds" came out of a tower of the house itself. *Adjusted:* the records Kunlun's founders took up, older than the city (row 20), are not a finished holding. What the cold keeps (row 1) stays whole long enough to be read again with instruments the keepers did not have when it was set down. The strength is the holding's survival, which Kunlun's site gives for nothing. | R1 L47, L75 | Row 20 **ADDS** (the oldest records can gain worth by later reading, not only by keeping); row 59's capacity half **ADDS** (rediscovery may come from a new reading instrument, not from the records alone); row 1 **SUPPORTS** | (1) The holding is read again. (2) The re-reading came through outside partners and imaging partnerships (R1 L47, L75). The research does not carry a third step. |
| 202 | **DEFICIT** | (i) **The keeping house does not raise what it runs on.** In 2024 its branch abroad reported €539,000 in revenue while the monastery itself received about €61,000; an outside foundation paid for the library renovation (about €3.5 million); how its food and supplies arrive was searched in both rounds and not found; the town's piped state water is too saline to drink, and drinking water comes from private wells. *Adjusted:* Kunlun's keeping work makes nothing the city runs on, and its means are raised and held beyond the site. *Divergence stated:* the monastery's means sit with a branch of its own institution; Kunlun's supplier is unwritten (row 44), so the pick gives the shape of an outside address, not its owner. (ii) **Keeping does not stop removal.** The best-known manuscript was taken in 1859 and is held elsewhere. *Adjusted:* row 1's other face (anything removed is removed by someone, deliberately) gets one real-world case: the loss of a keeping place's most famous holding came by someone carrying it off, not by decay. One case, not a pattern. | R1 L41, L42, L47, L80; R2 L27, L61 | Rows 15 and 56 **SUPPORT** (provisional "in the parent"); row 1's other face and Step 1 REQ-6 (any rule on the archive's outflow) **ADD** one case; CF-9 **NARROWS** (what the city is given can also leave, by someone's act) | (i) (1) Means are held outside the walls. (2) A 2025 law in that capital created a public institution for the monastery there (R1 L41). The research stops there; no line ties this to the 2025 leadership crisis (R1 L71), and none is drawn. |
| 203 | **STANDING COST** | **A tie kept by a recurring shared act.** For some 1,400 years the monastery and its guardian tribe have kept a compact: one day a week monks and tribe members bake bread side by side, most of it going to the families; each side visits the other's feasts, weddings and funerals. *As a two-population compact this does not apply:* Kunlun at its height has one population (row 34; brief §4 item 2). *What transfers is the mechanism:* a tie holds while a small shared act recurs, and that act is the tie's standing cost. Kunlun's oldest tie is a working tie with the one neighbor on the highway (row 20); its subnet tie has no road and no recurring act (row 29). | R1 L55, L56; R2 L48, L49 | Row 29 and CF-8 **SUPPORT**, by the converse case (the tie that goes slack is the one with no recurring act); row 20 **ADDS** (a working tie lasts while the work recurs) | (1) Weekly shared baking. (2) The tribe treats the monastery as its traditional mediator and turns to it for medical help (R1 L55). (3) Tribe members helped put out the 1971 fire (R1 L55): the recurring act became help in a crisis. Carried by the research. |
| 204 | **GRUDGING TOLERANCE** | **The outlying work site, permitted and paid in distance.** Nobody forbade keeping the stone-walled high gardens, but wage work and schooling in town drew families down and the gardens went derelict; about a quarter were abandoned after herding failed; restoring them now needs outside sponsors (316 gardens restored by July 2024). From inside, each lapse read as a family's own choice. *Adjusted, conditional:* if Kunlun's outdoor work sites (instruments, the drill site) stand away from its warm interior, keeping them is permitted and paid in distance, and a site left untended reads as a keeper's own choice. No layout is written (row 49; spine REQ-11), so this stays conditional. | R1 L37, L57; R2 L32 | Row 12 **ADDS** (a second, spatial form of the same tolerance), conditional; list item (a) **ADDS** a candidate | (1) The center pulls. (2) The outlying sites lapse. (3) Restoring them needs sponsors from outside (R1 L37). Carried by the research; for Kunlun, provisional on REQ-203. |

### #81 · Great St Bernard Hospice (2,469 m)

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 205 | **STRENGTH** | (i) **The hardest season is the busiest.** The hospice now receives about 8,000 guests in winter against about 6,000 in summer, though winter access is on skis or snowshoes only. *Adjusted:* a real comparable for CF-2: Kunlun's costliest season, the polar night, is also its best observing season, and a place whose hardest season carries its heaviest use is not a contradiction. (ii) **A daily observation series kept by members of the house.** A canon takes daily precipitation and cloud observations for the national weather service; the oblate skis out daily to assess the snowpack and reports to the national avalanche institute; records run from 1817; an automatic station has reported every ten minutes since 1982. *Adjusted:* an unbroken series that outlives every observer. It restates Kunlun's function, so it counts once with G3 (item (g)). | R1 L127, L138, L139, L155; R2 L110, L113 | CF-2 **SUPPORTS**; rows 14 and 17 **SUPPORT** (counted once with G3) | (i) (1) Winter is busier. (2) Winter volunteers are needed October to May (R1 L139, L155). (3) The winter house works as one "household" of canons, oblate, lay staff and volunteers (R2 L110). Carried by the research. |
| 206 | **DEFICIT** | **Through its hard season the house makes nothing it runs on.** For about eight months no motor vehicle reaches the pass (road closed from about mid-October to early June). Winter runs on stock laid in (about 20 freezers of frozen meat and vegetables, dry goods, cheeses ripened in the cellar), topped up by counted air resupplies: one planned in 2020 once 600 kg of frozen bread ran out; three in winter 2025–26, each dated. *Adjusted:* a real comparable for Kunlun's supply question. *Divergence stated:* whether Kunlun's one road, Hwy 37, closes in the dark months is not written (contract REQ-12), so stock-and-airlift is a comparable to test, not a finding; and the pick needs freezers in its cold, while Kunlun's cold keeps for nothing (CF-1). What heats the hospice is in neither round (REQ-202). | R1 L134, L143, L177; R2 L111, L112 | Rows 7 and 15 **SUPPORT**; row 56 **ADDS** a comparable (provisional); CF-1 **SUPPORTS** by contrast | (1) Stock is laid in. (2) Resupplies are counted events, each recorded by date (R2 L111). (3) Storms trap the house; after days of snowfall it was cut off by avalanche danger, "no one up or down" (R2 L112). Carried by the research; for Kunlun, conditional on contract REQ-12. |
| 207 | **STANDING COST** | (i) **Warmth contracts in the cold season.** In winter the offices move to the crypt because the church is too hard to heat; the winter gathering places are the dining-and-reception room with its stove, the crypt and the library-lounge; the hospice is the only open building at the pass. *Adjusted:* part of the cost in row 8 may be paid by shrinking the warmed space, so that in the dark months the city's shared rooms are where the warmth is. Provisional: no layout is written (row 49). (ii) **Clearing does not transfer.** The pass takes about 2,285 mm of precipitation a year and 11 to 13 m of snow; upper floors are buried and dug out. Kunlun takes about 18 mm water equivalent a year with no drift (row 11, spec L114 as the spine cites it). The comparable that makes snow a dominant cost differs by two orders of magnitude, and so does the old winter guides' marker-pole work (four killed in 1845 setting the poles), which exists against drift. | R1 L134, L169; R2 L110, L112, L114, L122, L130 | Row 8 **ADDS**; row 49 **ADDS** (provisional); row 11 **NARROWS** (the snow-clearing comparable does not apply) | (i) (1) Fewer rooms are heated. (2) Prayer and gathering move into them (R2 L110, L130). (3) Winter is lived as one household (R2 L110). Carried by the research. |
| 208 | **GRUDGING TOLERANCE** | **A gift that narrows when demand outruns it.** After the 1893 road brought up to 700 meals a day, free lodging ended for motorists with a separate hotel in 1925, "as it was no longer possible to feed and accommodate everyone free of charge"; today free lodging has ended but tea is always available, and the house calls itself "a place of hospitality, not a hotel." In 1595 the provost told the paid winter guides that the constitutions owed them only a quarter loaf and that falling alms prevented more. Nobody forbade the old free service; it narrowed, and the shortfall fell on those working its margin. *Adjusted:* a service given by disposition rather than order (CF-4) is permitted to grow until its cost outruns what gives it; then it does not stop, it narrows to a token that keeps the disposition visible. That is a third failure mode beside the spine's collapse and lapse (row 54): **narrowing**. *Provisional:* whether Kunlun's function is ordered or chosen waits on §22 at its source (`DR-147` item 1; REQ-201). | R1 L138, L158; R2 L110, L122 | CF-4 **NARROWS** (pending §22); rows 54–55 **ADD** a third failure mode; list item (a) **ADDS** a candidate | (1) A free service. (2) Demand outruns it (the 1893 road; 700 meals a day). (3) A paid house is split off and a token kept (the 1925 hotel; tea always) (R1 L138; R2 L110). Carried by the research. |

### #82 · Mount Kailash kora

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 209 | **STRENGTH** | **Does not apply here, because** the circuit exists because the summit is closed and the effort turns horizontal (no recorded ascent; climbing prohibited; circuits counted). Kunlun stands on the high point of its own site (row 1: "the highest and coldest site on the continent", as admitted), so there is no closed center for the city to go around. | R1 L223, L228, L247 | none moved | — |
| 210 | **DEFICIT** | **Does not apply as a capability, because** the summit's closure is a rule (an expedition ban announced in 2001; no climbing equipment on the paths), and a prohibition is a policy, not a capability (`02` §3.3). *Divergence stated:* Kunlun's closure to humans rests first on physics (spec L91 as the spine cites it) and then on a protective ban grounded in the early humans' deaths (`DR-148` item 3), not on a rule laid on a sacred summit. | R1 L228, L262 | Row 5 (the physical fact) untouched; a Phase 7 comparable only (HF-209) | — |
| 211 | **STANDING COST** | **A standing rescue service for those the outdoors can kill.** A police station at 4,810 m handles about 700–800 rescues a year, 100–200 people in a single day one October; a 2022 blizzard search used 118 rescuers over 26 hours, three saved, two dead; hotels are asked to tell the police when guests leave at night; walkers are told not to walk the circuit in bad weather. *Adjusted:* where a resident left in the cold can die, someone must keep watch for those who go out: a standing cost the spine does not list, paid by a named body, not by those who go out, and rising with the number who go out (the instrument tenders, observers and drill-site workers of row 12). No mechanism or temperature is written. | R1 L235, L262 (R1 L265, UNVERIFIED, not leaned on) | STANDING COST quadrant **ADDS** a candidate (beside rows 8–9); row 12 **NARROWS** ("nobody else can see how near a worker is to it": reporting departures is how that limit becomes partly visible; as a rule, it is Phase 7's); frame Q-5 and spine RF-9 still govern the cold reading | (1) People go out into lethal conditions. (2) A standing rescue station is built for them. (3) Departures become reported events (R1 L235). Carried by the research. |
| 212 | **GRUDGING TOLERANCE** | **The cost read as worth.** On the circuit the hardship is built into the meaning (a symbolic death and rebirth along the route; a Horse-year circuit counted thirteenfold; full prostration circuits of about three weeks); walking is the norm and riding is allowed but brings far less merit; one walker had done 800 circuits, aiming at 1,000. *Adjusted, structure only* (faith waits, `DR-140`; the input's care note, "structure only"): the act Kunlun permits and punishes, standing still outdoors (row 12), can be read inside the place not as a cost but as the measure of the act's worth. Then residents do more of it than the work needs, and the cost reads as their own chosen merit: `02` §3.2's stronger answer. **G7 here agrees with G2's row 12 from an independent root** (a practice of walkers, not physics). | R1 L223, L247; R2 L201 | Row 12 and CF-3 **ADD** (the mechanism by which the cost is not seen as a cost); list item (a) **ADDS**; provisional on frame Q-5 (spine RF-9) and on Phase 6 | (1) Hardship is worth. (2) People exceed the minimum: counted circuits, prostrations, 800 circuits (R1 L247). (3) A rescue service must stand ready, and deaths recur (the 2022 blizzard) (R1 L235). Carried by the research. |

### #83 · Qoyllur Rit'i, Peru

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 213 | **STRENGTH** | **Order kept by its own participants.** A lay brotherhood (statute 1960) and a council of the pilgrim "nations" write the rules and codes of conduct and provide food; the bear-figures enforce them; in 1973 about 30 brotherhood members ran the festival with "never any civil guard on duty." The council (2003; about 300 dance groups) is the widest civic network in its region, and its dancing occupations of the city (2007, 2016) led to a protected area of 3,641 ha (2010). *Adjusted:* the spine finds no author for anything Kunlun keeps (row 47); the pick shows a keeping function at a remote high site authored by those who do it and holding for decades without an outside enforcer. Government and law wait for the DCI (brief §4 item 12), so the form goes to Phase 7. | R1 L324, L326; R2 L272, L278, L291 | Row 47 **ADDS** (a comparable author: the doers); CF-4 **NARROWS** (its provisional consequence, "nothing written would hold it if the city's own interest moved": self-made rules can hold a chosen practice) | (1) The participants make the rules. (2) Their organization becomes the region's widest civic network (R2 L278). (3) It wins protection for its site from the state (R2 L272, L291). Carried by the research. For Kunlun, the third step runs against the under-reporting expected at row 56: NOT SETTLED. |
| 214 | **DEFICIT** | **A practice held only by doing lapses when the chain of doers breaks.** The oldest dance, once the majority and still the escort of the image, fell to 8 groups among more than a hundred by 2008; its register of ritual phrases is learned only after years of dancing. The scholars give two reasons: a sense of low standing attached to the dance, and conversions that broke the chain of cargo-holding; a group with more standing displaced it as escort. *Adjusted:* Kunlun's practices were relearned at the founding and are held only by doing; no tradition crossed the gap. A characteristic failure is added: a practice displaced from its own role by a form carrying more standing, while a few hands keep the old one. | R2 L278, L279 | CF-5 **SUPPORTS**; rows 21 and 59 **SUPPORT**; list item (d) **ADDS** | (1) Learned only by years of doing. (2) The chain breaks. (3) Another form takes its role (R2 L279). Carried by the research. |
| 215 | **STANDING COST** | **A yearly charge borne in turn.** Each dance group's sponsor-organizer (carguyoq), elected each year at the foot of the valley, organizes and pays for the group's pilgrimage; overall organization rotates among the nations each year. *Adjusted:* the spine names no payer for Kunlun's distributed costs (row 43); the pick shows a recurring cost paid by an elected holder in yearly turn. A candidate form for Phases 3 and 7, not a finding. (The festival's waste, 22 t in 2019 and over 200 t in 2016, which the sources do not reconcile, does not apply: no gathering of outsiders is written for Kunlun.) | R1 L325, L329; R2 L284 | Row 43 **ADDS** a candidate form (provisional) | First step only: no line says what holding the charge costs or earns the holder (group cost figures NOT FOUND, R2 L306). |
| 216 | **GRUDGING TOLERANCE** | **Does not apply here, because** the tolerance the rounds show (the host community bears the event's garbage and open-air toilet use while the brotherhood keeps all stall rents at the sanctuary, on the community's land) needs another body's gathering on the place's ground, and no admitted line puts one on Kunlun's ground; no human can be present (spec L91, as cited). The ice custom is a prohibition (carrying ice forbidden; some still taken illicitly), so it belongs to Phase 7, not to this frame (`02` §3.3). | R2 L272; R1 L314, L351 | none moved | — |

### #84 · Camino de Santiago credential and compostela

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 217 | **STRENGTH** | **A record whose worth is its dated, unbroken sequence.** Within the qualifying distance, a stamp at the start and the end of every stage, with dates; the credential "does not generate any rights", yet in practice it is the ticket into the public hostel network. *Adjusted:* a record is a record only while it is unbroken, and its proof is the sequence, not any single entry. *Divergence stated:* the pick proves one traveler's passage; Kunlun's records are of the sky and the ice, kept by residents who stay. The pick counts only its last stretch; a sky record has no qualifying stretch, so the crowding at the threshold that the rule produced does not follow. | R1 L397, L400, L401, L420 | Rows 17 and 55 **SUPPORT** | First step only for Kunlun: the rule's later effects run through a threshold Kunlun's record lacks. |
| 218 | **DEFICIT** | **A continuity record shows its gaps only to whoever checks it.** "Many loose stamps without control"; pre-stamped credentials sold online for €15–30 (2024); the office answered that the certificate confers no right and planned to extend the two-stamps-a-day rule; the cathedral chapter declared its own credential the only valid one (2015); a federation's GPS-stamped digital credential carries a notice that the cathedral office may refuse it. *Adjusted:* a gap is found only if the record is checked against something outside it, and a record nobody checks can have its gaps covered. Checking needs someone with standing over the record, and the spine names none (row 47). *Not a shadow:* fraud is not good faith (`02` §3.2). | R1 L421; R2 L360 | Row 54 **NARROWS** ("found later by whoever reads the record" becomes "found if someone checks it"); row 47 **ADDS** | (1) Checking is loose. (2) Continuity is counterfeited. (3) The authority tightens the rule and claims sole power to issue (R2 L360). Carried by the research. |
| 219 | **STANDING COST** | **Shelter kept open below cost as a public service.** 75–79 public hostels, about 3,400–3,500 beds, open all year, a flat €10 a night; fees cover about 25% of spending; average occupancy about 20–21%; about €27 of subsidy per pilgrim-night; the regional audit office called it inefficient, and the regional government answered that it is "a public service, not a hotel business." *Adjusted:* if Kunlun's warmth and charge come from the parent (row 56, provisional), the parent's accounts will show a cost with no return, and the city's remedy rests on the parent keeping to the public-service reading. Row 56's expected shadow, under-reporting, would then meet an auditor's question from above. | R2 L341; R1 L408 | Row 56 **ADDS** (how an outside remedy is argued over); list item (c) **ADDS** | (1) Shelter below cost. (2) Auditors call it inefficiency. (3) It is defended as a public service (R2 L341). Carried by the research. |
| 220 | **GRUDGING TOLERANCE** | **Does not apply as a capability, because** the order of admission to shared shelter (walkers, then riders, then cyclists, then travelers with support vehicles), one night only, no reservations, and exclusion from the whole network for a rule-breaker are written rules (`02` §3.3). The one permitted-but-made-expensive element, the credential's request that groups with vehicles and cyclists lodge elsewhere, has no Kunlun object on admitted lines: who would be asked to rest elsewhere is not written. Handed to Phase 7 beside "who allocates warmth and charge" (spine row 74). | R1 L401, L408, L432 | none moved in the frame; Phase 7 (HF-209) | — |

### #85 · Kōyasan

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine row / item, and how | Third order (LAW 0) |
|--:|---|---|---|---|---|
| 221 | **STRENGTH** | **A high place that forms its own practitioners in residence.** Candidates spend 100 days of practice in a closed training hall before becoming priests (open to the public one day a year); the university's priest path runs through it; there is a separate admission track for temple successors; the high school keeps dormitories and a religion course. *Adjusted:* a second real-world form for list item (d): the remedy for a practice not handed down can be the place's own formation in residence. **Not a claim that Kunlun has a school** (spine Q-8): pick 4's note excluded a university setting for that pick only. | R2 L403, L404 | Row 59's capacity half **ADDS** a form; row 61 and row 25 left standing | (1) A closed 100-day hall. (2) The institutional form holds. (3) The other form, learning by living and working in a temple house, had dwindled to a single schoolboy by 2022 (R2 L404). Carried by the research: the form built into the house's routine upkeep is the one that faded. |
| 222 | **DEFICIT** | **A mountain that could not renew its people in place.** Until 15 June 1906 a written list forbade women to reside, children under seven to live there, and family registers to be kept on the mountain; it was lifted 35 years after the national abolition. *Adjusted:* what renews Kunlun is not in it; it renews by arrival (row 40). *Divergence stated, on the point that makes it a ban:* the mountain's exclusion was a rule, and a decree ended it; Kunlun's exclusion of humans rests on physics (spec L91 as cited), with a protective ban behind it as a safety measure (`DR-148` item 3), so no decree can end its physical half. The excluded met the mountain at its edges (women's halls at the seven entrances; a ridge path for worship from afar): UNVERIFIED, recorded as a comparable for row 58 and not leaned on. | R1 L501; R1 L502 (UNVERIFIED) | Row 40 **SUPPORTS**; rows 5 and 58 **SUPPORT** by divergence; a pointer to `DR-148` item 3 | (1) No births on the mountain. (2) The population came by training and service (R2 L403). The research's next step is a decline over time (R1 L483), an earlier-state comparison this pass does not run (brief §4 item 10). |
| 223 | **STANDING COST** | **Does not apply here, because** the place's standing costs in the rounds are guest service (lodging as the main industry; a temple-funded staffing service that sends workers to the houses most in need by reservation data) and a daily meal offering at fixed hours (UNVERIFIED). Kunlun has no guests on admitted lines, and a daily rite would be faith, which waits (`DR-140`). The staffing mechanism goes to Phase 3 as a comparable only (HF-205). | R2 L412; R1 L487, L496 | none moved | — |
| 224 | **GRUDGING TOLERANCE** | **Does not apply here, because** the drift of the temple lodgings toward luxury (some rooms over ¥150,000 a night for two; "from spaces of prayer toward wellness-oriented places") follows paying guests, whom Kunlun does not have on admitted lines. | R1 L487; R2 L415 | none moved | — |

*G7 for this unit by quadrant: STRENGTH 201, 205 (two), 213, 217, 221 · DEFICIT 202 (two), 206, 214, 218, 222 · STANDING COST 203, 207
(two), 211, 215, 219 · GRUDGING TOLERANCE 204, 208, 212 · does not apply: 209, 210, 216, 220, 223, 224.*

---

## Convergence inside this unit

*Two or more of this unit's picks doing the same thing for the same reason, with the connection checked from the rounds (`DR-141` item 3;
places sharing a root count once). Convergence across units is Stage B's.*

| # | Practice | Picks and lines | Connection checked | Standing |
|--:|---|---|---|---|
| CV-201 | **A remote keeping community renews by arrival and training, not by birth on the site.** | #79: monks celibate and almost all foreign nationals on annual residence permits (R1 L27, L70). #81: a congregation of 27 members, 23 of them priests; a simple profession in 2026 (R2 L119). #85: no women residing, no children under seven, no family registers before 1906; priests formed in a 100-day hall (R1 L501; R2 L403). | #79 and #81 share a root (Christian monastic celibacy): **counted once.** #85's rule is a separate purity regime with no connection found: **independent.** Same reason in both: a religious rule of separation. | **Candidate: two independent instances, same reason.** For Kunlun the reason differs (robots; renewal by arrival or fabrication rests on frame AS-5, provisional), so it is evidence for the mechanism among the picks, not for Kunlun doing it for their reason. Bears on rows 35 and 40. |
| CV-202 | **A fixed daily round of offices that work and guests are fitted around.** | #79: the day starts at 04:00, offices at set hours, prayer balanced against serving pilgrims (R1 L60). #81: a bell five times a day; hospitality "revolves around the moments of prayer and not the other way round" (R1 L158; R2 L110). #85: morning service and offerings at fixed hours (R1 L487, L496, L517). | #79 and #81 share the Christian hours: **counted once.** #85 independent, but its times are **UNVERIFIED.** | **Candidate, weak:** one firm instance and one unverified. Bears on row 10 (a night kept by agreement, which the work is fitted around) and on spine RF-13 (whether the relay breaks the shared night), NOT SETTLED. |
| CV-203 | **Paid work brought by visitors is shared out by turn, for fairness.** | #82: a village company assigns yak, horse and porter work by lottery, drawn again once every eligible villager has had a turn, at published prices (R1 L234; R2 L200). #79: one tribe of the area shares "work, transport and escort rights, and guiding work is allocated to ensure fairness" (R2 L39; mechanism not described). | No connection found (different regions and traditions): **independent.** Same reason: fair shares of work that visitors bring. | **Candidate, two independent instances, one mechanism undescribed** (the monastery town's own guide rotation was NOT FOUND, R2 L62). For Kunlun it bears only where the city has scarce work worth sharing out: §22's mandated share (`DR-147` item 1) or the night watch (row 18). Phases 3 and 7 (HF-205). |
| CV-204 | Rules made and enforced by the place's own people. | #83 (R1 L324, L326); #79 (customary law and fines, a seasonal grazing closure above about 1,700 m; R1 L66; R2 L51). | Independent, but **different reasons** (order at a festival; protecting grazing and trees). | **Not a convergence.** |
| CV-205 | The hard season as the busy or valued season. | #81 (R1 L138); #83, the night ascent as the peak (R1 L342); #82 (R1 L223). | Independent, but **different reasons** (ski access; ritual timing; merit). | **Not a convergence.** |
| CV-206 | A keeping house on a hostile site supplied from outside by gift. | #79 (R1 L41); #81 (R1 L159; R2 L111). | **Shared root** (the alms economy of Christian houses): counts once. | **Not a convergence** (one instance). |
| CV-207 | The place keeps its dead, or a record of them. | #79 (R1 L48; R2 L56); #81 (R2 L122, L141, L142); #82 (R1 L242, L249); #83 (R1 L342); #85 (R1 L495, L512, partly UNVERIFIED). | **Not run:** a convergence here would be a finding about how the dead are handled, which is reserved (`DR-149`). | **Reserved:** pointer only (RF-201). |

---

## What the unit could move in the spine

*A proposal for Stage B, never a rewrite. "Leave standing" is a result.*

| # | Spine part | What this unit's research would move, add or leave standing | Grounds |
|--:|---|---|---|
| MV-201 | **(a) The grudging-tolerance quadrant** (row 27 "Silent at names-only"; row 42 "the thinnest quadrant") | **Adds three provisional candidates:** cost read as worth (212); a gift narrowed to a token (208); the outlying site paid in distance (204, conditional on a layout). Only 212 agrees with an existing row (G2's row 12) from an independent root, so only 212 is proposed to count; 208 and 204 are held. G7's GT is no longer silent on this unit's research. | 204, 208, 212; Q-202 |
| MV-202 | **(b) CF-4 and row 13** | **Moves nothing until §22 is read at its source** (`DR-147` item 1: 26.2% mandated, 43.6% free; REQ-201). Once read, this unit offers: a third failure mode for a chosen service, **narrowing** (208); a remote house serving national observing services daily on terms the rounds do not give (205 ii; NOT SETTLED); a self-kept function holding for decades without an enforcer (213); a service kept below cost and defended as public (219). | 205, 208, 213, 219; `DR-147` item 1 |
| MV-203 | **(c) The supply's address** (row 56) | **Leaves "in the parent, provisional" standing and supports it** with two real comparables: a closed season run on stock and counted airlifts (206), and a below-cost public network argued over by auditors (219). Partly answers spine row 65's call for "a real culture that heats a still, cold, high place from outside": the supply half is in the rounds, **the heating half is not** (REQ-202). | 206, 219; R2 L111, L341 |
| MV-204 | **(d) Row 21's remedy; rows 25, 59, 61** | **Supports CF-5 and row 59** (a practice lives only while it is done, and lapses when the chain of doers breaks, 214). **Adds a second real form** for row 59's capacity half: formation in residence by the place itself (221), and the record re-read by a new instrument (201). Row 25 and row 61 stay standing (diffuse, provisional), since 221 is not a claim about Kunlun's learning. | 201, 214, 221 |
| MV-205 | **(e) Row 9 and row 26** | In these picks the keeping of instruments and records is a **named duty of named members**, with outside partners (205 ii; 201). This supports row 17's "named, visible work" reading on the cost side of the named axis. It **adds one named standing cost the spine lacks:** a recovery service for those the outdoors can kill (211). Row 26's authority note: this unit is silent. | 201, 205, 211 |
| MV-206 | **(f) The shape** (rows 51–52) | **Leave both labels standing.** Reading W withholds the picks, so it is unchanged. In reading F, this unit adds standing-cost candidates (211; 207 i) and thickens grudging tolerance provisionally (212), which reinforces "cost-dominant" and leaves grudging tolerance thinnest. No strength is added that is not already a cost seen from the other side. | 207, 211, 212 |
| MV-207 | **(g) Shared roots** | **This unit is largely independent of G3:** its picks are journeys and keeping houses, not observatories. Only 205 ii (the weather series) and 201 (the library) restate the function, and they count once with G3. Inside the unit, #79 and #81 share a Christian monastic root; #84's credential shares a root with the route credential at #81's pass (R2 L147, UNVERIFIED count). | RF-203; CV-201, CV-206 |
| MV-208 | **Rows 24–27** | Row 24: supported in kind only by 205 ii. Row 25: left standing. Row 26: silent. Row 27: from silent to provisional candidates (MV-201). | as above |
| MV-209 | **The named axis** (row 64) | **Leave standing; supported by contrast.** The pass in #81 needs about 20 freezers to keep its stock, while Kunlun's cold keeps for nothing (206; CF-1); the weekly act in #79 and the yearly turn in #83 are "everything that must keep running" (203, 215). | 203, 206, 215 |
| MV-210 | **Deficit addresses** (rows 56–62) | Row 56 supported (MV-203). Row 58 gains one UNVERIFIED comparable (edge halls, 222), not leaned on. Row 59's "nowhere at all, for the handed-down form" supported (214), its capacity half widened (MV-204). Rows 57, 60, 61 untouched. **The count stands at six.** | 214, 222 |
| MV-211 | **`DR-147` item 2 (the early humans)** | No move. Picks bear only as pointers: deaths at high crossings kept in a place's record (RF-202), and the dead kept at the place (RF-201). Nothing is invented (`DR-148`, `DR-149`). | RF-201, RF-202 |

---

## Cautions

**Transcriptions and vivid details that do not follow** (Step 3.5):
- **CA-201** · #81's rescue dogs (and the brandy-keg image, which R1 L142 calls largely a 19th-century myth): no human crossing to rescue
  in a robot-only city. Do not carry.
- **CA-202** · #83's ice carried down from the glacier, and its bottled-water substitute: vivid for a city that cores very old ice, but it
  does not follow. No admitted line makes the dome's ice an object of devotion or says it is retreating, and coring is a scientific act
  (spine row 14). Do not import as a rite.
- **CA-203** · #82's circuit around a closed summit (209): Kunlun is its own high point.
- **CA-204** · #84's credential as a "passport" for residents or travelers: carry only "the dated, unbroken sequence is the proof" (217).
- **CA-205** · #85's pre-1906 taboo list as Kunlun rules: a transcription, and on the wrong ground (222).
- **CA-206** · #79's two-population compact (203) and #81's and #85's hospitality to guests: Kunlun hosts no humans (spec L91; brief §4
  item 2), and robot travelers passing through the city are not written. Do not infer a hospice role.
- **CA-207** · The valley color of #81 (a carnival, a ham, a general's unpaid debt) and #85's corporate memorials: interesting, not earned.

**Sensitive histories** (as the rounds report them; none carried): #79: the state development project (demolitions; the tribe's cemetery
bulldozed and remains moved, dated 2021 or 2022 by source; homes reportedly demolished without compensation), the 2025 land ruling, the 2025
leadership crisis, a presidential suspension of works (September 2025), an agreement announced in October 2026 and not yet signed (R1 L71;
R2 L33, L56). #82: access controls, and reports from an exile-linked outlet and a news site, unconfirmed by officials, that pilgrims must
register with security offices (R1 L252; R2 L218); destruction in 1966–76 (R1 L254); the 2026 permit frictions and the disputed border
territory (R2 L203, L206), reported neutrally with no position taken. #81: the congregation's 2024 archive review identified five abuse cases
between 1955 and 1983 (R1 L168). #83: standing and identity questions as the scholars state them (R2 L279); the mining concessions conflict
(R2 L291); families of people killed in 2023 protests bringing petitions to the sanctuary (R1 L355). #85: the exclusion of women to 1906; the
2026 tax investigation (R2 L416).

**UNVERIFIED facts a contribution touches:** the edge halls (R1 L502; 222, not leaned on); the daily offering and fixed service times (R1
L487, L496, L517; 223 and CV-202); altitude deaths each season (R1 L265; 211, not leaned on); the mechanism of fair guide allocation in the
monastery's area (R2 L39, "not described"; CV-203); the credential count on #81's route (R2 L147; MV-207). Dates in conflict: #79's founding
(548–565 or 528), the cemetery (2021 or 2022), #83's ice ban (2000 to about 2005), #83's brotherhood (1940, 1948 or 1960).

**Mortuary material** is recorded only, as the rounds themselves mark it (R1 L48, L168, L242; R2 L141): see RF-201.

**WANTED documents that would change a contribution:** Quaglia's history of the hospice and the historical dictionary article (R1 WANTED 1,
2; R2 WANTED 12): the winter guides' pay and duties, so 208's narrowing could be checked against the house's own terms. The Brönnimann and
Brugnara series (R2 WANTED 10): 205 ii. The Cusco book Part 2 and the two scanned journal articles (R2 WANTED 1, 2): the bear-figures'
practice and the procession, for 213 and 215. The audit office's own text (R2 WANTED 5): 219's figures, read from a press report only. The
town's population documents (R2 WANTED 7): resident priest counts, for 222. The garden book (R1 WANTED 6): garden numbers and inheritance,
for 204.

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Proposals MV-201 to MV-211: (a)–(g), rows 24–27, the shape, the axis, the addresses, and the pointer on `DR-147` item 2. | this file §5 |
| HF-202 | **Step 2 amendment** | CF-4 re-read under `DR-147` item 1: 208 (narrowing), 213 (self-kept order) and 219 (a service below cost) bear on it only after §22 is read at its source. | 208, 213, 219; REQ-201 |
| HF-203 | **Step 3** | The supply comparable: stock and counted airlifts through a closed season (206); what heats the hospice (REQ-202); whether Hwy 37 runs through the dark months (contract REQ-12). | 206; spine row 65 |
| HF-204 | **Step 3** | The Unrecognized Instrument (Step 3.6): can Kunlun's held records yield more under a new reading instrument (201), and does the city form its practitioners in residence (221)? Both bear on row 59's capacity half. | 201, 221 |
| HF-205 | **Phase 3** | Sharing out work by turn (CV-203), by need from data (a staffing service allocating by reservation data, R2 L412), and a yearly charge in turn (215), tested against §22's 26.2% mandated and 43.6% free. | CV-203, 215, 223 |
| HF-206 | **Phase 4** | Warmth contracting into shared rooms in the dark months (207 i); the hardest season as the busiest (205 i); the recovery service as part of daily life (211). | 205, 207, 211 |
| HF-207 | **Phase 5** | A tie kept by a recurring shared act (203): the working tie with the one neighbor on the highway against the subnet tie with no road and no act (row 29); contact with humans outside the city (222, UNVERIFIED comparable). | 203, 222 |
| HF-208 | **Phase 6** | The cost read as worth (212); the record's continuity and who checks it (217, 218); the record re-read (201); a practice displaced from its role (214). | 201, 212, 214, 217, 218 |
| HF-209 | **Phase 7** | Reporting departures (211); priority for warm shelter (220); self-made rules and a credentialed corps (213, 216); the exclusion's form and its ground (210, 222; `DR-148` item 3); any rule on removing holdings (202; Step 1 REQ-6); who checks the record (218). Law waits for the DCI. | 202, 210, 211, 213, 216, 218, 220, 222 |

---

## Reserved findings, requests and questions for the developer

### Reserved findings (RF)

- **RF-201 — The dead at the picks: a pointer bundle for the reserved question, never an answer.** #79: an ossuary of the monks' bones, and
  "the monks' greatest fear is being denied burial there" (R1 L48); the tribe's cemetery moved for a development (R1 L71; R2 L56). #81: a
  morgue blessed in 1708 after an avalanche destroyed it, and the hospice's right to bury those who died in a defined zone (about 1750) (R2
  L141), with the crossing's dead recorded by date (R2 L122, L142). #82: charnel grounds on the route; a burial site closed because of
  roaming dogs; dying there held auspicious (R1 L242, L249). #83: silence for the dead at dawn (R1 L342). #85: about 2 km of graves and
  memorials and a candle memorial (R1 L495, L512, partly UNVERIFIED). **Bears on** `DR-147` item 2 (d)–(e), `DR-148` items 1–2, `DR-149`,
  contract row 34 and spine row 50. **By `DR-148` item 2 the standard is the robots' own, not one taken from a human culture, so none of
  these sets it.** No mechanism, rite, layout or monument is written. *Target:* after the DCI is fully complete (`DR-149`), which is
  outside this brief's handed-forward forms (Q-205). **Not adopted.**
- **RF-202 — Deaths at high crossings as part of a place's own record.** #82's 2022 blizzard (two dead; R1 L235); #81's dated avalanche
  deaths (1845, 1874, 1937; R2 L122, L142). Bears on `DR-147` item 2 (c) and `DR-148` item 3 (the early deaths are the experience behind the
  ban). Histories, dates and numbers wait (`DR-16`). **Not adopted.**
- **RF-203 — This unit is largely independent of G3** (MV-207). *Would decide:* how much independent weight Stage B gives G7 in the
  comparison. **Not adopted.**
- **RF-204 — Narrowing as a third failure mode** beside collapse and lapse (208). *Would decide:* row 54's failure axis and CF-4's
  consequence. **Not adopted;** pending §22.
- **RF-205 — A recovery service as a standing cost** (211). *Would decide:* whether the STANDING COST quadrant gains a row. **Not adopted;**
  provisional on frame Q-5.
- **RF-206 — The cost read as worth** (212), in agreement with G2's row 12 from an independent root. *Would decide:* whether the still-watcher
  shadow (CF-3) gains a second generator. **Not adopted;** spine RF-9 still governs.
- **RF-207 — A record checked from outside** (218). *Would decide:* whether row 54's "found later" needs an author (row 47). **Not adopted.**

### Requests (REQ)

- **REQ-201 — §22 of the industry sheet, at its source** (carries spine REQ-7; required by `DR-147` item 1 before the amendment writes from
  it). *Holds back:* MV-202, HF-202, 208's placing. *Sensitivity:* high.
- **REQ-202 — What heats the Great St Bernard hospice in winter** (fuel and power): in neither round. *Holds back:* the heating half of
  MV-203 and of spine row 65's call. *Sensitivity:* moderate.
- **REQ-203 — A physical layout** (carries spine REQ-11). *Holds back:* 204 and 207 i. *Sensitivity:* moderate.
- **REQ-204 — The WANTED documents** listed under Cautions. *Holds back:* 204, 205 ii, 208, 213, 215, 219, 222. *Sensitivity:* low to
  moderate.
- **REQ-205 — To the orchestrator: the graph hook.** It fired on most tool calls with "Prefer `graphify query`"; disregarded under `DR-145`
  item 2 with `DR-6`, and recorded so the carve-out stays visible.

### Questions for the developer (Q)

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-201 — May a pick whose mechanism is religious (the merit of a hard circuit; a round of offices) give its structure to Kunlun's
  capability frame before the faith stage (`DR-140`)?** **Recommended answer (PROVISIONAL):** yes, structure only, labeled as such, never as
  belief or rite; Phase 6 decides whether the residents read their costs that way.
- **Q-202 — Should Stage B write this unit's grudging-tolerance candidates into row 27?** **Recommended answer (PROVISIONAL):** write all
  three as provisional candidates; count only 212 in the shape, because only it agrees with another generator from an independent root
  (G2's row 12); hold 208 until §22 is read and 204 until a layout exists.
- **Q-203 — Does a standing recovery service (211) belong in the spine's standing-cost quadrant now?** **Recommended answer
  (PROVISIONAL):** list it as a G7 candidate, provisional on frame Q-5, with no temperature or mechanism; any rule form (reporting
  departures) goes to Phase 7.
- **Q-204 — Are the picks' human burial practices admissible even as pointers, given `DR-148` item 2?** **Recommended answer
  (PROVISIONAL):** yes, as pointers recording what these real places did, never as a source of the robots' standard; held for the work after
  the DCI (`DR-149`).
- **Q-205 — To the orchestrator: the brief allows handed-forward targets of Step 2 amendment, Step 3 or Phase N; where does an item go whose
  target is "after the DCI" (`DR-149`)?** **Recommended answer (PROVISIONAL):** record it as a reserved finding with its target stated, as
  RF-201 does, and not as a handed-forward row.

---

*Note above the PROOF blocks: no positional line was judged to carry a name this brief forbids. Entry 5's middle line is a search query in
Devanagari script naming the pick's own route places and a religion, not a sign, a symbol, another location or a demonym, so no EXEMPT line
follows any block. Entry 2's last admitted line is blank, and its LLAST field is left blank.*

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
QUOTE: The second answer is the stronger one, and it is the shadow.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **G7 cannot move G2's physics.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K14.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K14`: Kunlun, candidate list (pilgrimage sites and journeys at height or remoteness)
LMID: - **#79** St Catherine's Monastery, Sinai // claim to test: A remote monastery that keeps one of the oldest libraries and receives pilgrims (K1). // care: none
LLAST: - **#85** Kōyasan // claim to test: A monastery town on a mountain plateau that lodges pilgrims in temples (K4, K10). // care: none
QUOTE: Tiers are the developer's; do not judge them.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K14_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 600
L1: # Kunlun_K14 — Inspiration place research, Round 1
LMID: 25. `कैलाश परिक्रमा डेरापुक चरण स्पर्श यम द्वार गौरीकुंड डोल्मा ला यात्री अनुभव हिंदू परंपरा` (Hindi) — travel/blog sources only.
LLAST: - **WebFetch calls:** 113 (79: 29 · 81: 26 · 82: 15 · 83: 14 · 84: 19 · 85: 10), including failed/refused requests. Six PDFs saved by WebFetch were read locally with pdftotext (Barry Foundation dossier; Cusco culture-directorate book Part 1; Decree 45/2001; ACIR 2025 note; Le Puy guide; Kōyasan University newsletter 134).
QUOTE: Organized rescue by canons and dogs belongs to the past (last dog rescue recorded 1955; canons "rarely" asked to search today).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K14_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 503
L1: # Kunlun_K14 — Inspiration place research, Round 2
LMID: 21. `Kailash Mansarovar Yatra 2026 guidelines dos and don'ts yatris alcohol prohibited photography ...` — newsonair (opened); conduct rules not found.
LLAST: - **Below the per-pick precedent of ~30 searches:** every pick closed under 30; each section names the further angles tried and states that they returned nothing new, and why it closed (primary documents or peer-reviewed articles answered the threads, or the remaining gaps died at the sources or behind refusing servers).
QUOTE: "No other organization — trade union, party or religious — can convene a similar representation in the Cusco region."

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: The standard is the robots' own, not one taken from a human culture.
