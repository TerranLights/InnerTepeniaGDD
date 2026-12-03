# Weekly To-Do — Current

**Started 2026-07-23.** A short working shortlist pulled from the much larger `TODO.md` backlog — items the
developer wants to actually work through over the next several days. Each entry below cross-references its
full write-up in `TODO.md` for context; this file is the queue, not a replacement for the fuller entries.
When an item here is finished, resolve it in `TODO.md`/`DONE.md` as usual and strike it here (or clear the
file and start a fresh one for the next stretch of work).

---

## TOMORROW, 2026-11-02: the developer's list *(set 2026-11-01, evening)*
Handoff for the session: `Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/TEPENIA_Research_Tracker_and_Handoff.md`, section "START HERE".
- [ ] **All the population-related issues** (15 items, with where each sits, and China's share in every city): `Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Population_Work_Prep_2026-11-02.md`. The Sinian Federation research and the Russia-split rulings come first; the entries in the 2026-10-31 section below are the same items.
- [~] (decided 2026-11-02, `DR-86`: done except the comparison sentences and the founding-wave tag, whose proposals await the developer; see tracker S.0i) **The sheets and topics that need the developer's decisions:** the Founding Register row in every Pre-Trip's Phase 2 table; the "data, not pointers" rows (75 `Phase_3` rows citing spec prose by range only; 30 `Step_3` research-pointer rows); monthly precipitation tables versus the annual text (7 cities logged: Santa Luce, Halley, Cape Adare, Dumont d'Urville, Mawson, Temirötkel, Rothera); comparison sentences inside the specs; "column" versus "row" wording in the method files; what the "(founding wave)" tag means (5 Peninsula cities); how to quote each city's own industry shares for the remaining cities (ledger SH-013); **Byrd's monthly climate table** (checked 2026-11-01, options A–C in `Research_Logs/Byrd_Climate_Table_Check_2026-11-01.md`) together with Byrd's precipitation question.
- [ ] **Puerto Abrigo's "TBD" post office** (spec L219, L241 against `16` §14; ledger PA-S06; a culture claim, so in hours).
- [ ] **The gateway labels for Zukelli and Scott** ("gateway claim not yet researched" on their Founding Register rows; the 2026-10-03 Ross Sea gateway logs in `Research_Logs/` are the place to start).
- [ ] **Santa Luce's robot-culture sheet** (`Local_Robot_Culture/Halley_Subnet/Santa_Luce.md` does not exist; Step 5 of its run reads it; culture work, so in hours).
- **Ruling recorded (`DR-84`, 2026-11-01):** a pending new name does not hold up a city's ULM, CST or RWBEM run or its data synthesis (Dumont d'Urville, Zukelli, Dome Fuji and the rest); the naming comes later.
- [x] (done 2026-11-01 evening) Mechanical and single-city items: the five old README spec links fixed; Scott's record highs and lows checked against NCEI (all 24 match, no change); Byrd's climate table checked against NCEI and the reconstruction (fails; nothing edited, options for the developer); the megasheet-count wording ("7 entries, 6 files and 1 subfolder") applied in 23 Pre-Trip sheets and 18 `Phase_3` sheets; sheet verifier 0 failures for every city still to run.

## ⭐ November push: prepare the guiding documents before Oct 29 *(added 2026-10-21)*
Tracking file and guide: `Dev-Road-Map/November_To-Do.md` (checklist, decisions needed, run plan).
- [ ] Work through the preparation checklist (N-1 to N-12) and take the developer's decisions (D-1 to D-8)

## TONIGHT, 2026-10-31 after 23:00: real research on new populations — China is the Sinian Federation *(added 2026-10-31)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Contrapunto); memory `project_population_research_sinian_federation`.
- [ ] Developer, Contrapunto walk-through: *"after all of these data sheets and instant references and everything, after all of this is done, later tonight, after 11 o'clock p.m. (because that's when my weekly model allotment replenishes), we need to go through and I need you to do real research in order to determine the new populations of some of the actual places, because in the timeline of the First and Second Interwar Periods, what we currently know to be 'China' is no longer China; it's the Sinian Federation, and some of the territories have been fragmented away into other countries, which means that its population is now different."* Do real, full research (LAW 0-R: no recalling; query each place from several angles; log dead ends) on which territories split away from today's China and what each of the successor states' populations would be; then decide with the developer how the new populations feed the census and the Upper Earth composition files. Starts after 23:00, after the datasheet walk-through is finished for the evening. Filed as data research, not culture synthesis.
- [ ] **Second reason (developer, pasted the same evening):** *"Another part of the reason is just for pure practical world building reasons. In a lot of cities, China just clearly dominates, and this would cause the country to end up leaning towards one major culture. Ideally, I would like to get it so that perhaps it's not exactly, precisely, equally multicultural, but it's generally multicultural. Like, the various cultures are roughly, fairly represented, instead of just one culture clearly dominating the entire country. This doesn't mean that we need to add more people from the smaller percentage countries. Just, if the country leans so obviously towards China, it defeats the purpose of it being a fundamentally international country, populated by people from international cultures. The two exceptions to this are Zhongshan and Kunlun, because those are cities that are actually set up by the Sinian Federation, and so it makes sense that they would so heavily lean towards being Chinese."* **Clarification (developer, final wording; it corrects an earlier same-evening wording that said "5% or less"):** *"consider raising the headcounts of populations at about 5% or MORE where that is what makes the mix generally multicultural. Populations at about 5% or less can generally stay roughly where they are (since they're such tiny minorities…"* So the aim is a generally multicultural mix, roughly fair rather than equal, where no single culture clearly dominates a city. Where that calls for it, raise the headcounts of populations at about 5% or more of a city; populations at about 5% or less stay roughly where they are. Zhongshan and Kunlun are exempt (set up by the Sinian Federation, so they stay heavily Chinese).
- [ ] **Pergamino, a data point for the composition research (walk-through, 2026-10-31):** the Founding Register names Uruguay as Pergamino's first founder, but Uruguay is absent from Pergamino's spec tier lists and per-nation table (spec L36–L59; census Section A entry). Resolve it in the composition re-derivation, not by a separate edit.
- [ ] **Puerto Abrigo, a data point for the population work (walk-through, 2026-10-31):** the census cut Puerto Abrigo to 929 (Census I) on 2026-09-05 and holds the subtracted 127,958 (Census I) and 95,215 (Census II) in `Official_Population_Census.md` §D-OVERFLOW "awaiting redistribution". Rows still on the old 128,887: `09_Per_City_Baseline_Run.md` L77, `16_Per_City_Three_Tier_Run.md` L281, L184 and §14, and later tables in `Upper_Earth_Immigration_Composition.md` (L1004, L1252, and the older cap-working tables). Current figures: 929 people, workforce about 701, required about 249, §14 counts about 287 / 20 / 393. The sheets' rows are labeled "pre-Gate 11". Decide the redistribution first, then refresh these rows; do not refresh them separately.
- [ ] **Palmer City, data points for the population work (walk-through, 2026-10-31):** (a) Census II humans (180,688) exceed Census I humans (165,912), a retention of 108.91%, and neither the spec nor the census explains it; (b) the spec's and census's 43-nation roster includes China (a Notable-tier nation), so the Sinian Federation research bears on it; (c) the island cap of 364,000 stays as a design limit (developer ruling 2026-09-05).
- [ ] **Byrd, research and data points (walk-through, 2026-10-31):** (a) **Research (developer): look up the monthly means in Ohio State's reconstructed Byrd temperature record (1957–2025)** — as soon as possible, ideally after 23:00 tonight, more likely tomorrow — and check or replace the spec's table Mean column (`Specs/Byrd subnet/Byrd.md` L172–L183), then write the checked values into `Phase_3.md` (today the READER file has N/A for every month and the table is labeled unchecked); (b) Byrd's Russia share (Notable) is pending the Russia split — research log `Research_Logs/Russia_Split_Proportions_RS4_Byrd_and_Palmer_2026-10-29.md`, no ruling; (c) `Upper_Earth_Immigration_Composition.md` has no city-level Byrd section, and its subnet block (L381–L385) still reads the old tiering (USA and Japan Primary); (d) the label "Byrd / Ross Ice Shelf" in that file (heading L381–L385; subnet total rows L804, L900, L1019, L1267) should read West Antarctic Ice Sheet (the census rows were corrected 2026-10-31).

## ALSO FIRST, 2026-11-01 from 05:00: Amundsen Station — much deeper research and inspiration picks; make it a proper town *(added 2026-10-31)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Amundsen Station); memory `project_amundsen_station_proper_town`. This settles the audit's open question (AS-S07) about the spec's "skeleton crew" and "never primarily a population center" wording: the developer's decision is a town.
- [ ] Developer, Amundsen Station walk-through: *"Also, tomorrow, I want to work with you on doing much, much more further and deeper research into Amundsen Station, as well as possible inspiration picks, because I would really like to turn that into an actual proper location. The overseeing and management of the Arcanet nexus, as well as the maintenance and upkeep of Amundsen Tower, would require a huge staff base. Then, since they are there for months up to possibly years at a time, there would need to be additional residents who are there as support to the staff base. For example, there would need to be cooks, engineers, maintenance workers, and these are maintenance workers who maintain the infrastructure of, let's say, septic and sewage treatment, electrical grid management, etc., etc., things like that. All those computer scientists and computer server engineers wouldn't live in a vacuum. It would need to be an actual proper town. So, this is something that we should begin working on in great depth tomorrow."* Scope for tomorrow: full research (LAW 0-R) into the real station and comparable places; the inspiration-picks research; the staff base for the Arcanet nexus and Amundsen Tower; the support residents (cooks, engineers, maintenance workers for septic and sewage treatment and electrical-grid management, computer scientists and server engineers) and the rest of a proper town; and who the residents are. **The population does NOT change (developer, 2026-10-31): *"The population of Amundsen Station wouldn't change. It would still be a very small population. It's simply that it's not exclusively computer scientists and computer server managers."*** So the work is about the makeup of the very small population, not its size; the census figures (6,857 / 4,891) and the Maritime fleet and Space workforce rows stay as they are. The spec's "skeleton crew" and "never primarily a population center" lines (L15, L150, L158) are NOT edited before this work. Research files already exist: the six 2026-10-29 files in `Research_Logs/` (canon inventory, real-world research, surface-and-subsurface town precedents, town precedents brief, developer framing, evening-wave briefs).
- [ ] **Amundsen Station B-round research, launched 2026-11-01 (six parallel real-world units; nothing about the fictional city is written in them; no picks, no ranking):** B1 the big Antarctic stations as communities (McMurdo, the Pole's support trades, social life, food, art); B2 water, sewage, heat, power and emergency services in cold remote towns and their staffing ratios; B3 how many people operate big technical installations (CERN, ITER, nuclear sites, data hubs, observatories, vaults) and the communities around them; B4 remote contract and rotation-worker communities (Kwajalein, Ascension, Ny-Ålesund, Longyearbyen, Pituffik, offshore, mining camps, polar-night company towns); B5 the Timbuktu manuscript libraries (developer-added pick, never researched) and other record-keeping communities; B6 how multinational treaty-run facilities govern themselves and balance staffing; B7 morale and long confinement (added after the developer's note: *"We can't just keep them alive. We need to keep them from climbing the walls."* Amundsen Station must be a proper location, on a small scale). Output files `Research_Logs/Amundsen_B1_…` to `Amundsen_B7_…_2026-11-01.md`. **All seven units finished 2026-11-01 (files in `Research_Logs/`, about 740 KB; slang notes B1 and B6 in `slang_found/`; nothing committed yet).** Next: the developer chooses and tiers the inspiration picks (the 104-row draft `Inspiration_Place_Research/candidates/Amundsen_Station.md` was written from memory, unverified, and still needs its uncertain rows checked), then the town's makeup is worked out.
- [ ] **Amundsen Station C-round research (2026-11-01, nine more units, all stopped by the shared web-search budget at about 11:50 MST: 1,000 WebSearch calls per session, setting `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION`; nothing was worked around).** Files `Research_Logs/Amundsen_C1_…` to `Amundsen_C9_…_2026-11-01.md`. **Finished:** C2 network relay and timekeeping; C3 roads, junction towns and leave hostels (first-pass depth on items 1, 2, 5); C8 festivals, light, food, music, arts (first-pass depth). **Partial, resume from each file's PROGRESS block:** C1 (not reached: company-built towns, Three Gorges, Bratsk, pumped-storage stations); C4 (not reached: freeze-dried supply, pressure-cooker practice, appetite; extreme-cold equipment failures); C5 (not reached: Trans-Siberian track gangs and Hydro-Quebec crew culture, Forth Bridge post-2011 team, Brooklyn Bridge crew); C6 (item 6 beyond nuclear control rooms, and item 7 labor law and ethics); C7 (item 7 mutual aid; Navy and station anniversary days); C9 (Dejima, Bergen Bryggen, Whittier, Kowloon, Seattle Underground, Paris quarries; rows 29, 38, 54, 62, 66, 67, 89, 99, 102 answered from earlier files only). Developer to decide: raise the search limit or wait for a refill, then resume the units. **Developer, 2026-11-01:** the research may run longer than two hours; no need to stop.
  - [x] **Resumed 2026-11-01 from 14:39 (fresh quota; the developer waived the hours window for this resumption):** all nine C units resumed or given second angles, plus a new B-round gaps file (`Amundsen_B_Round_Gaps_Followup_2026-11-01.md`). Ten agents, 495 searches, none refused. Every open item has now been run; what remains is in each file's NOT FOUND list. Full log: `TEPENIA_Research_Tracker_and_Handoff.md` section 8 (renamed 2026-11-01 from `AMUNDSEN_Research_Tracker_and_Handoff_2026-11-01.md`).
  - [ ] **Next (developer-led):** review the B and C results together as short per-unit digests, then tier the inspiration picks (tracker section 5).
- [ ] **Ice-Cold Buddhism at Amundsen Station (developer ruling, walk-through, 2026-10-31):** *a modest number of Ice-Cold Buddhists live and work at the station; their belief system makes them a natural fit for research, maintenance and support staff; the station is not a fundamental center of the religion — the location is scientific, mechanical and engineering in nature.* The research files `Reference/Real-World/Ice-Cold_Buddhism_Research/03_Systems_Thinking_and_Interdependence.md` L120 and `08_Synthesis_Doctrine_Notes.md` L120 (and `09_Vocabulary_Sheet.md` L55) still call the religion "centered at the South Pole". Decide whether to reword them; carry the ruling into tomorrow's Amundsen Station work.

## FIRST, 2026-11-01 from 05:00: Esperanza — site size and population research *(added 2026-10-31)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Esperanza items 7 and 12).
- [ ] Developer, Esperanza walk-through: *"that's something that we'll need to look into and do full research on and calculations for tomorrow morning. So there's a possibility that perhaps maybe we might need to make some population adjustments and relocate numbers elsewhere."* Two parts. **(a) Site size:** Esperanza has no declared extent; at 1,902,205 it needs 190 km² at 10,000/km² or 272 km² at 7,000/km²; Hope Bay is 5.6 × 3.7 km; the extent file reserves James Ross Island's Ulu Peninsula (about 250–312 km² of ice-free ground) for it (`Extent_and_Density_Per_City.md` L460–470, L464, L606); the spec has no extent statement; the Step 0 and Step 1-and-2 sheets do not yet carry this as an open question (add it after the research). **(b) Medical-institutes figures:** `National_Medical_and_Care_Institutes.md` L173–L177 still use the old census and the old whole-workforce basis ("1.88 M city"; 350,155 workers; "four million students"); on the Division-of-Industry file's Esperanza section the numbers would be 1.90 M, 211,198 workers (25% of the 844,793 distinctive tier) and about 2.5 million students; the `Phase_4.md` row copies L176 as it stands. **Edit neither before the research is done.** **Also:** Marambio's spec L58 ("Esperanza carries 1,878,287 people with no declared extent…") quotes Esperanza's old population; update it after the research.
- [x] (done 2026-11-01) Esperanza site-size and education-figures research finished; log: `Locations/Cities/Research_Logs/Esperanza_Site_Size_and_Education_Figures_2026-11-01.md`. Findings: Hope Bay's own ice-free ground is about 4 km² (the 5.6 × 3.7 km is the water); no ice-speed data found near Hope Bay; the Ulu Peninsula (about 250 km²) is 62–92 km from Hope Bay; education sector 211,198 workers (about 2.5 million students at 1:12; 7.1× its own need) on the §11 basis.
- [ ] **Developer chose Option D (2026-11-01): a combination** — a smaller Esperanza on Hope Bay plus Tabarin Peninsula plus ice, with some relocation of population. Needs the population work first (China/Sinian Federation research and the redistribution). **HELD until then:** NMCI L173/L176, Division-of-Industry README L189, the `Phase_4` NMCI row, Marambio spec L58, and the Esperanza extent declaration. Still open: an ice-speed/thickness search (velocity dataset) for the Hope Bay–Tabarin ice, and the Ulu Peninsula's role in Option D.

## LATER (probably 2026-11-02 or 11-03): Byrd — the same depth of research as Amundsen Station *(added 2026-11-01)*
- [ ] Developer, 2026-11-01: *"do this same degree and depth of research for the city of Byrd, since Byrd will need to carry an entire DLC on its own, just like Amundsen Station will. We probably won't do that today, maybe tomorrow, or maybe the day after, but it will need to be done, and it should be done to approximately the same degree as Amundsen Station."* Byrd is DLC 2's sole city (`Storyline/DLC_Overview.md` L139–L145). Pattern: canon inventory, real-world site research, underground and town precedents, topic units like the Amundsen B and C rounds, then picks for the developer to tier. Memory: `project_byrd_deep_research_like_amundsen`. Do not start unasked.
- [ ] **Course of action written 2026-11-01 (~16:45):** the CURRENT ITEM at the top of `Research_Logs/TEPENIA_Research_Tracker_and_Handoff.md` (section 0; the file was then named `AMUNDSEN_Research_Tracker_and_Handoff_2026-11-01.md`): three site units and ten topic units, about 820 searches in four waves, with four questions for the developer (hours, post-war topics, Red Deer and Regina, not reading the Amundsen files).
- [x] (done 2026-11-01, under the developer's hours waiver, over two evening sessions) All 13 Byrd research units written (S1–S3, T1–T10). Status, flags and next steps: tracker sections 0.8 and 0.9. Next (developer-led): canon inventory and framing, review, the Byrd–Amundsen pair check, tiering the picks.

## FIRST, 2026-10-31 from 05:00: Janbogo teahouse-wording fixes *(added 2026-10-30; must happen before Zukelli resumes)*
**Done together with the developer, while awake (developer, 2026-10-30): each change shown before it is applied, then logged.** Plan, inventory and drafted replacements: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Janbogo_Teahouse_Wording_Plan_2026-10-30.md`; change log (open questions, order of work, verbatim before/after): `Janbogo_Teahouse_Wording_Log_2026-10-31.md` in the same folder. Author's instruction (binding): `media/y-files/session-instructions/Janbogo - not a city of teahouses.md`.
- [x] (done 2026-10-31 07:17–08:12, together) Read the instruction file; confirm the open questions in the plan (2: remove the quoted "entire city of teahouses" example from four lists; 3: leave the chaykhana pick; 4: files outside the Janbogo run)
- [x] (done 2026-10-31, together; change log `Janbogo_Teahouse_Wording_Log_2026-10-31.md`) Apply in order: `Local_Cultures/Janbogo_Subnet/Janbogo.md` and `Local_Robot_Culture/Janbogo_Subnet/Janbogo.md` (read last, Step 5), then the spec (10 lines drafted, stays 219 lines), `16` §28, the Division of Industry sweep, `OBSERVATIONS` and `00b`, then the pass sheets' counts (`Phase_8`, `Phase_7`); clean removals, no changelog notes; megasheets, Background-Lore and the Run 9 archive are not edited
- [x] (done 2026-10-31 08:12: 0 matches in all eight in-scope files, verifier 0 FAIL) Re-run the author's grep and the sheet verifier; report which files changed
- [x] (done 2026-10-31) Reference copies `City_Master_Reference/Janbogo_Subnet_Reference.md` (L304, L311) and `Split_Extracts/Janbogo_Subnet_Reference_EXTRACT.md` (L423, L430): Aquarius → Taurus and the teahouse label replaced
- [ ] **Address the teahouse framing in these files when we get to them (developer, 2026-10-31):** the Janbogo catalog (`Neo-Races-and-Cultures/Janbogo_Subnet/Janbogo/Janbogo_Catalog.md`), the Casey catalog, Zukelli's culture files (`Local_Cultures/Janbogo_Subnet/Zukelli.md` and `Local_Robot_Culture/Janbogo_Subnet/Zukelli.md`), Concordia's `District_Refugee_Diaspora_Composition.md` (also says "Majyao's Original Teahouse" and a recreated teahouse in the Leo district) and the three DLC 6 Janbogo questline candidates (04, 07, 16). Also flagged: `City_Vision_Notes/Janbogo.md`. The megasheets, Background-Lore and the Run 9 archive are not edited. Rule and wording patterns: `Janbogo_Teahouse_Wording_Log_2026-10-31.md`
- [ ] **Future design note (developer, 2026-10-31):** when Janbogo's setting is designed, make sure to include teaware (the culture file's visual-arts line keeps "ceramics, particularly teaware")

## After the lessons-into-rules edit *(added 2026-11-04, `DR-118`)*
- [ ] Commit the rule edits (8 edited files + `Amendment_Layer_Rules.md`) after an American English sweep, then `graphify update .`; nothing is committed yet
- [ ] Refresh the stale runbook-line citations: `Stepwise_Execution/01_Spine/S06`–`S12` (their "Origin" stamps), the Step 9 and Step 10 quick references, `T8_Standard_Entries.json` (`Tools/build_t8_standard_entries.py`), and Casey's and the pre-seeded Pre-Trips/datasheets (`Tools/remap_line_citations.py <paths> --base 8777bb5f`, report first); list in `Research_Logs/Lessons_Into_Rules_Edits_Preview_2026-11-04.md` section 8
- [ ] Refresh the Derivation Mechanisms copies of the edited files and record it in that repo's `SYNC_RECORD.md` (ask before committing or pushing there)

## Mirny spec: three founding lines *(added 2026-11-04, `DR-108`)*
- [ ] **In a 05:00–14:59 window, showing each change to the developer before applying it:** correct the Mirny spec's founding-population line (L174), founders line (L251) and city-name line (L252) to follow `Founding_Register.md` (four exile groups; Idelsk-Uralia the founding nation and also an exile group). The text comes from the Register. Detail: `DECISIONS_NEEDED_FROM_DEVELOPER.md` DEC-008.

## Finished cities: Pre-Trips, datasheets and a fresh analysis *(added 2026-10-30)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Shirayuki); plan in memory `project_reanalyze_finished_cities`.
- [ ] Create the Pre-Trip and datasheet files for the cities that have none: Shirayuki and Sinheung (neither), Zhongshan Opus and Sonnet (Pre-Trip exists, no datasheets), Concordia (neither; it uses the district method, confirm first)
- [ ] **2026-10-31, 05:00–14:59:** Concordia's cultural sheet: restate the census (L11–12) and the polar-night figure (L57); draft the eight founding rewrites and show them before editing (`Concordia-City/Amendment_Notes_2026-10-30_Manual_Input_Audit.md`)
- [ ] **FIRST, before the new runs (developer, 2026-11-04):** review the finished cities against their changed data, one city at a time, each in a fresh session on its own terms, 05:00–14:59, using the Davis plan (`DR-104`: one reader per item in the amendment note's section F; re-derive only what flips). Concordia's districts are later. Plan and expected flips: `MASTER_Process_Tracker.md`, `📍 RESUME HERE`, first block. Order proposed (change if you want):
  - [ ] Davis (Phase 2 first; then Phase 5, Phase 8E and Phase 9 language)
  - [ ] Sinheung (Phase 9 retention first; then Phases 2 and 8)
  - [ ] Shirayuki (three small items)
  - [ ] Zhongshan, Opus (Phase 8 sections 8.1 and 8.8, the closing axis, QA Gate 4 and the Step 6 cell)
  - [ ] Before each: a fresh dated amendment note once the population work has settled; build the missing Pre-Trip and datasheets (Shirayuki and Sinheung neither exist; Zhongshan Opus and Sonnet have no datasheets)
  - [ ] ⏸️ Concordia's 13 districts: later, by the district runbook

## Possible: full, more thorough inspiration-pick research for the cities *(added 2026-10-30)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Denison item 1); memory `project_inspiration_place_research_all_cities`.
- [ ] Developer, Denison walk-through: "there's a moderately decent chance that we may need to go through the cities and do full, more thorough researches for inspiration picks, similarly to the way we did for Relung Panen, Amundsen Station, and so on." A possibility, not a ruling. Decide at the end of the walk-through, once it shows how many cities' picks files are partial (Denison's first research file stopped at the search limit)

## Composition file: older Temirötkel rows *(added 2026-10-31)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Temirötkel item 11).
- [ ] `Upper_Earth_Immigration_Composition.md` still carries older Temirötkel rows with "(island cap)" and pre-ruling totals (L841, L886, L1002 (123,656 / 256,100), L1137, L1250 (85,199 / 164,957), and others); L1002's combined 256,100 differs from the census's 225,376. Address in the composition-file rework

## City specs: sentences that compare a city to other cities *(added 2026-10-30)*
Detail: `Universal_Location_Methodology/Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` (Relung Panen item 6; Mirny item 6).
- [ ] Decide what to do with the comparison sentences inside the city specs (e.g. Mirny spec L82 "20 of the 37 cities are colder", which also has the wrong city count; Relung Panen spec L14, L31, L93). They stay for now; address them when the comparison stage begins **Byrd (2026-10-31):** `City_Cross_Subnet_Relationships.md` L176 and L228 and `City_National_Connections.md` L570 and L581 ("Ariun Nuur and Byrd share a USA + Japan Primary pairing") are now false (Byrd's Primary is USA and Canada since 2026-07-06); fix them at the comparison stage.

## Core systems follow-ups *(added 2026-10-18)*
Detail: `TODO.md`, "Core systems — follow-ups from the 2026-10-18 cleanup". Decisions: `Game-Mechanics/Core-Mechanics/Core_Systems_Cleanup_Decisions_2026-10-18.md`.
- [ ] Consolidate the three Neural Overclock documents into one; revisit the name "Hyperthread"
- [ ] Write the full entry for the new Nerve movement perk; decide the separate movement pool; perk/trait/skill rename pass
- [ ] Reputation system design (scope, earning and losing, thresholds, terminology)

## Held-back uncommitted work *(added 2026-10-18; ✅ committed and pushed the same day)*
Detail and file counts: `TODO.md`, section "Uncommitted work held back from the 2026-10-13 commit".
- [x] OOLSD library (4 modified, ~74 new files) — commit or leave local → ⏩ moved 2026-10-23: `/home/kuroskalacs/Documents/Doll-Fi/media/Literature/books/CurrentNovelDocs/worldbuilding/Object_Oriented_Location_Synthesis/``RESUME_HERE.md`
- [x] PTSD research edits + `11_Dark_Humor_Source_Leads` and `11a`–`11d` — commit or leave local
- [x] Dark Humor Research folder (65 new files) — commit or leave local
- [x] Wisconsin oral histories: only the README and `.gitignore` untracked (transcripts already ignored) — commit them
- [x] Concept art: 3 Gemini images, District 09 — commit or leave local
- [x] Map working stash: 187 new files (render archives, `.bak` copies, raw shapefiles) — decide what to keep
- [ ] Confirm the GitHub repo is private (`gh` is not installed here); branch `run15-…` not yet merged to `main`

---

# 🔺🔺🔺 TOP PRIORITY — **BUILD ALL 37 LOCATIONS AND THEIR CULTURES. NOTHING ELSE PROCEEDS.**

**Developer ruling, 2026-09-04:** ***"Absolutely nothing else can happen until we've completed the Locations
and per-city Cultures, and I need to make sure to do this right."***

⭐⭐⭐ **WHY, in full, and every specific system it gates (weapons, districts, factions, robot religions,
subnet regional identity, and more):** **`Universal_Location_Methodology/WHY_CITIES_ARE_THE_ROOT.md`**
*(developer's own words, verbatim, 2026-09-14)*.

**▶ TRACKER — status, per city, by subnet:** **`Dev-Road-Map/Location_and_Culture_Build_Tracker.md`**

- [ ] ⏰ **TODAY after 15:00 — audit Zhongshan + Shirayuki, and double-check Mirny's and Casey's quick-reference
  sheets** *(set 2026-09-16)*. **Full agenda, scope, the five defect shapes to hunt, and the contamination
  ordering constraint:** **`Universal_Location_Methodology/AUDIT_AGENDA_2026-09-16_after-1500.md`**
  ⛔ **Task A contaminates the orchestrator for Davis — read the ordering box before starting.**

- **Mode: WARM** → `Universal_Location_Methodology/Run_Modes_Warm_and_Cold.md`
- **One step at a time** → `Universal_Location_Methodology/Stepwise_Execution/` *(29 units)*
- **Now:** Mawson, first pass, Phase 4 next. **0 of 36 complete.** ⏳ **~1–1.5 months.**
- ⛔ **LAW 0 governs the pace. Half a day to a full day per city is the expected cost, not a problem.**

---

# ⚠ ULM — next actions *(items 0, 2 and 3 SUPERSEDED by the warm-mode ruling above)*

0. ~~**▶ RUN SHIRAYUKI, COLD — a fresh session.**~~ ⛔ **SUPERSEDED 2026-09-04.** Cold runs are now the
   periodic *validation* instrument, not the production path — and **Shirayuki's review demoted to `DRAFT`**
   *(scope pin fails; 23 joined sources)*. → `Run_Modes_Warm_and_Cold.md`
1. **Finish the `§C.1` split extracts.** Halley + Janbogo built. **Mawson/Byrd/Amundsen + Mirny need one more
   reader each; Palmer needs re-mapping.** → `00_RUNBOOK.md` §C.1
2. **Run 14 — Casey, cold.** Prep + review ready; **a fresh session must run it.**
   → `Archive/ULM_Records/Test_Runs/Casey_ColdRun_Prep_2026-09-02.md`
3. **Re-run Shirayuki, cold.** Its review is **`CONFIRMED` + pinned** — setup is already paid for.
   → `Pre-Contamination_Reviews/Shirayuki_Pre-Contamination_Review.md`
4. **Work Casey's escalation ladder** (86 split lines) to get its review to `CONFIRMED`.

**⛔ Before any cold run: check `00_RUNBOOK.md` `Step −2`'s leak register.** Runs 12 and 13 were both burned.
→ record: `Test_Runs/RUN_LOG.md` · findings: `Test_Runs/OBSERVATIONS_and_Methodology_Findings.md` M-87–M-109

### ⏸️ Needs a developer ruling
- **Exposure ledger** (M-89) — only check that catches a compositional leak; per-run cost
- **`01_Frame_Typology_and_Inheritance.md` line 65** — genericize Casey's `Resettled` mention, or leave skipped
- **A deliberate thin-Settlement run?** — 32 of 37 cities are stub-tier (M-100)
- **`CGRM-001` Denison geology** — parked → `Canon_Gap_Resolution_Method/Gap_Registry.md`


# 🔍 FULL-CORPUS GRAPHIFY REBUILD — 2026-09-01. Leads worth a look, not yet triaged.

**`/graphify .` rerun across the entire 2,995-file corpus** (10,221 nodes, 15,242 edges, 1,356 communities).
Full outputs in `graphify-out/` (`graph.html`, `GRAPH_REPORT.md`, `graph.json`). The items below are the
graph's own flags — cross-file links and unresolved edges the developer hadn't necessarily connected by hand.
**Not triaged against the Governing Priority Sequence below; read opportunistically, don't let this jump the
queue.**

> ### ⛔ **THIS SECTION CARRIES AUTHORED TITLES AND IS A CONTAMINATION SURFACE FOR COLD RUNS.**
> ***A graph edge is named by the titles it connects, and in this corpus a title is a conclusion*** (M-88).
> **This exact section leaked a subject's spine to a cold run on 2026-09-02.** **One title is redacted below.**
> **If you are starting a cold pass on any location, SKIP THIS SECTION** — nothing in it is a to-do.

**Surprising Connections** (semantically-similar or referenced pairs the graph surfaced on its own):
- `Concordia City Color-Coded Map by District` ↔ `Concordia City Main Quest Trajectory Map` — semantically
  similar (an image map and the HTML quest-trajectory map).
- `Dome Fuji (City)` ↔ `Distinguishing Overlapping Profiles` — a Dome Fuji concept-art image linked to the
  cross-district Enneagram comparison doc.
- `Shirayuki` ↔ `Sinheung` — semantically similar (both Mirny subnet).
- `Lazar` → `Belgrano Highway Extension (2611-2614)` — EXTRACTED reference from the Halley-subnet Lazar sheet
  to the Antarctica highway map.
- `Hwy 59 - Atlantic Throughway (Arcanet Connection Line)` ↔ `Michelle Stanton (Built the Arcanet)` —
  semantically similar.

**Suggested Questions** (AMBIGUOUS-confidence edges the graph flagged as worth resolving by hand):
- What is the exact relationship between `Sinheung` and `Janbogo`?
- What is the exact relationship between `Brother/Sister Ilkay` and `The Decision to Stop Sending Humans Up
  (vignette)`?
- What is the exact relationship between `Shirayuki Suggestion #11` ⛔ *[title redacted 2026-09-03 — it is an
  authored, conclusion-bearing title; full text in `graphify-out/GRAPH_REPORT.md`]* and `Ayako Hayashi
  (pre-Concordia origin candidacy)`? — flagged as the single most interesting one: it crosses from a
  Mirny-subnet city suggestion doc into the Ayako Hayashi origin-candidate pipeline.
- What is the exact relationship between `Argentine Air Force Base (1969, dormant)` and `2564 Exile Founding
  Flight`?
- What is the exact relationship between `Favi della Torre` and `Narrative Ghost (Trait)`?
- What is the exact relationship between `BG3 Target Category Triage (6 Outcomes)` and `Condition/Status
  Effect Mapping — Open Gap`?

---

# 🔴🔴🔴 THE GOVERNING PRIORITY SEQUENCE — set 2026-09-01, supersedes everything below until changed

**Developer instruction, 2026-09-01.** The Universal Location Methodology (ULM) type-diversity phase — the
prior top priority — **is downgraded to Long-Term Priority**, effective now. Its own entry further down this
file is marked accordingly; it is not abandoned, just no longer the thing the next several sessions should
default to. **The new sequence, in this order:**

### Stage 1 — Architect the mechanism to procure currently-unavailable, necessary information

**Very likely already substantially built, not starting from zero**: `Worldspace/Canon_Gap_Resolution_
Method/` (9 files: `00_RUNBOOK.md`, `00_Design_Proposal.md`, `01_Intake_and_Triage.md`,
`02_Acquisition_Paths.md`, `03_Deposit_Discipline.md`, `04_Verification_Gates.md`,
`Developer_Ruling_Queue.md`, `Gap_Registry.md`, `Resolution_Log.md`, plus `Test_Runs/`) — built 2026-08-31,
specifically as "the project's separate system for *acquiring* canon that does not exist yet, as distinct
from the synthesis methodologies that consume canon." Seven acquisition paths, three governing laws (LAW A —
an open gap is not a defect; LAW B — where a fact lands matters as much as whether it is true; LAW C — the
method is not its test cases), and a greppable conclusion-tier marker already validated on one real ruling
(DRQ-03, same-day). **The next session's first job is to confirm whether this system is actually complete and
ready to run at scale, or whether "architecting the mechanism" means extending/hardening it further** — read
`00_RUNBOOK.md` and `00_Design_Proposal.md` first and make that call explicitly rather than assuming either
way.

### Stage 2 — Use the mechanism to gather what the cities actually need

**A live, ready-to-run starting point already exists**: 14 LIVE gaps are triaged and waiting in
`Canon_Gap_Resolution_Method/Test_Runs/2026-08-31_Seed_CapeAdare_and_Highway37.md`, and 3 rulings are queued
in `Developer_Ruling_Queue.md`. **Cape Adare is the developer's own named example of a city genuinely short on
base-level information** — it has the highest TBD-density of all 35 outer cities (11 in its own Specs file
alone, per the Universal Location Methodology's own Run 7 selection criteria). Scope is not limited to Cape
Adare — every city with real, load-bearing gaps should go through this stage — but Cape Adare is the concrete
place to start, since its gaps are already triaged and waiting.

### Stage 3 — IN PARALLEL with Stage 2 — orbital infrastructure logistics and architecture

**Build and develop the logistics/architecture of orbital infrastructure**, covering both the **Second
Interwar Period** (pre-war, active construction/operation) and the **post-Long Night War** period (whatever
state it's actually in after the war). **This is close to a genuine from-scratch build, not a gap-fill** —
checked 2026-09-01: `Worldspace/Locations-and-Levels/Outside-World/Orbital-Infrastructure/` and
`Neo-Races-and-Cultures/Orbital_Cryptograph_Helix_Era/` are both currently empty stub folders (a bare
`README.md` each). **What already exists to build from**: `Theoretical-Calculations/Orbital_Infrastructure_
Mass_Budget.md`, `to-be-integrated/Conversation with Grok - theoretical logistics for orbital
infrastructure.rtf` (staging-tier, not yet promoted), the `[[project_orbital_infrastructure_stages]]` memory
(3-stage build already sketched, tilt cause still open), and `Theoretical-Calculations/Amundsen_Tower_Space_
Fountain_Design.md` (the construction-logistics model orbital infrastructure presumably connects to).
**Real, already-flagged dependency**: `[[project_orbital_composition]]` — who actually lives there — is
explicitly reserved as a high-token task for a dedicated fresh session; this stage can define the
logistics/architecture without it, but a full orbital *culture* pass (Stage 4, for orbital locations
specifically) is gated on it.

### Stage 4 — AFTER Stages 1-3 are done — populate the city specs with real, lived-in cultures

**Human and robot both**, per the developer's own framing. This is the actual Local_Cultures/Local_Robot_
Culture full-population work across the 35 outer cities (most currently have Specs/census/physical-
infrastructure material but not a complete lived culture write-up) — the `City_Megasheet_Compilation_Guide.md`
pipeline and `Local_Cultures/CITY_CULTURE_TEMPLATE.md`'s 32-section template are the existing instruments for
this. **Deliberately sequenced last**: doing this before Stages 1-3 means writing culture on top of gaps
(exactly the failure the Canon Gap Resolution Method exists to prevent) and without the orbital infrastructure
context that at least some cities' own economies/logistics depend on.

**Standing note on the ULM's own place in this sequence**: the ULM is a *synthesis* instrument (it consumes
canon and produces culture from it) — Stage 4 is presumably where it gets used again, once Stages 1-3 have
supplied it with real input rather than gaps. Its own type-diversity testing phase (the six untested Types)
remains real, valuable work, just no longer the thing to default to next — see its entry under Long-Term
Priority below.

---

# 🔴🔴 HIGH PRIORITY — Necessary-industry gap-filling across all 36 cities

**Set to high priority by the developer, 2026-08-31**, after a corpus-wide sweep measured it — and after the
developer independently arrived at the same gap from ordinary life: *"just the other day, while I was out in
town (as I live in a city where there's constantly construction happening everywhere), I thought to myself,
'What about construction?' So I'm glad you caught that on this sweep."*

**Full findings and the per-city matrix: `Cities/Division_of_Industry_Sweep_2026-08-31.md` §4.4.**

## The measurement

| Necessary industry | Cities missing it (of 36) |
|---|---|
| **Utilities / water / sanitation / waste** | **36 — every single city** |
| Food production | 33 |
| Municipal administration / governance | 33 |
| **Construction / building** | **32** |
| Healthcare *(incl. robot maintenance as a civic service)* | 29 *(a floor — a stricter match pushes this toward 35)* |
| Education | 18 |

**Thirteen cities are missing all six:** Amundsen Station, Byrd, Belgrano, Halley, Dome Fuji, Temirötkel, Casey,
Ariun Nuur, Pergamino, Marambio, Puerto Abrigo, Rothera, Signy.

## Why this is high priority and not housekeeping

**This is not scattered oversight — it is a corpus-wide blind spot in how these economies were originally
composed**, and every missing industry is load-bearing *specifically* in an Antarctic city:

- **Construction** — every structure is built and maintained against conditions that actively destroy
  buildings. **Denison's entire civic identity is wind-engineering, and it still has no construction sector.**
- **Utilities** — water is ice, waste cannot be landfilled, heat is survival infrastructure. Concordia's own
  canon calls dome-and-corridor heating *"the survival precondition"* — **and nobody's economy runs it.**
- **Healthcare** — including the robot-population equivalent: maintenance, repair, coolant/siligel supply as
  *civic services* rather than personal habits.
- **Food** — only Davis (35%) and Esperanza (15%) produce any. **~30 cities have no stated food source**, which
  either implies an enormous unstated national dependency on Davis or is simply a gap.

## How to approach it *(suggested, not settled)*

1. **Do NOT simply append six line-items to every city.** That would produce 36 identical economies and undo
   the differentiation the whole methodology exists to protect. **Each city's version of "construction" or
   "utilities" should reflect its own conditions** — Denison's construction is wind-engineering; Byrd's is
   underground excavation; Dumont d'Urville's is bridge-and-channel work.
2. **Apply `00b`'s object-colonization rule while doing it** — write the sector's general breadth first, then
   name the city's signature instance as a scoped specialization inside it.
3. **Percentages must be rebalanced, not inflated** — every city currently sums to exactly 100% (verified), so
   adding sectors means taking share from existing ones. **This is the part that needs real judgment**, and is
   why this is a genuine pass rather than a find-and-replace.
4. **Consider running it through the Canon Gap Resolution Method** — 36 scopes × ~6 gaps is exactly the kind of
   demand-driven queue that system was built for, and it would be its first large-scale use.

**Two smaller items from the same sweep, tracked separately:** Scott's education sector is object-colonized
(commemoration of St. Robert standing in for schools, in a city explicitly described as a good place to raise a
family); Puerto Abrigo sits at 40% heritage-themed and needs a scale judgment rather than a bug fix.

---

# ⬇ DOWNGRADED TO LONG-TERM PRIORITY, 2026-09-01 — TYPE-DIVERSITY PHASE: a handful of new location test runs,
one per untested Type

**No longer the top priority.** See "🔴🔴🔴 THE GOVERNING PRIORITY SEQUENCE" near the top of this file for
what supersedes it (canon-gap acquisition → city info-gathering, in parallel with orbital infrastructure →
full city culture population). **This section's own content is unchanged and still accurate** — the six
untested Types (Polity, Structure, Vessel, Natural feature, Network locus, Interstitial) remain real,
valuable follow-up work, and Run 11 (the Sanay Maritime Shipping Port, completed 2026-08-31 the same night
this section was written) drew the same "exemplary" developer verdict Run 10 did — just not the thing to pick
up *next*. Resume this list once the Stage 1-4 sequence above is far enough along that the developer wants to
return to it, or explicitly reprioritizes again.

**Developer instruction, 2026-08-31, given directly after Run 9 closed:** *"it seems as though the Universal
Location Methodology appears to be ready. Before I sign off on using it in actual full production, I'd like
to do some follow-up cold test runs on different types of locations."*

> ### **→ Start a FRESH session and read
> `Worldspace/Locations-and-Levels/Universal_Location_Methodology/Test_Runs/RESUME_HERE.md` in full, and
> follow it.** It was rewritten 2026-08-31 specifically for this phase — the axis has changed from
> input-richness (what every run through Run 9 tested) to **location Type itself.**

**What the next session needs to know, in one line**: six locations have been run so far, and five of them
are Settlement type (Zhongshan ×2, Sinheung, Cape Adare, Janbogo) with one Corridor (Highway 37). **Seven of
`01_Frame_Typology_and_Inheritance.md`'s nine primary types remain completely untested** — Polity,
Installation, Structure, Vessel, Natural feature, Network locus, Interstitial. **The task is to run this
methodology, cold and complete, on one location per untested Type — a handful of new test runs, one
example-run per location-type — before the developer will sign off on using it in full production.**

**`RESUME_HERE.md`'s own §2 now carries a full candidate table** for all seven untested types, including
three with strong existing canon footholds already named in the methodology's own worked examples
(**Structure → Amundsen Tower**, **Network locus → a Halley-subnet Arcanet region**, **Interstitial →
Concordia's Hub / Axis Mundi**) and guidance for the harder cases (Polity, Installation, Vessel, Natural
feature) where a subject may need to be identified or, for Vessel specifically, may not yet exist in
developed-enough canon to run against at all.

**Standing pacing instruction, unchanged and still governing**: *"if it takes a month to get it right, then
we spend a month testing and refining it."* **One Type per run, one run per fresh session** — do not treat
"seven Types remain" as a reason to rush any single one of them. This is a multi-session mandate; the next
fresh session picks ONE Type from the table, states its choice and typicality declaration, and runs it all
the way through (all eleven applicable phases, all sixteen gates, the Zodiac Lens family via the 12-parallel-
subagent pattern, the Review Panel, the deferred Gate 6 comparison) — exactly the depth Janbogo got, not a
lighter pass because more remain in the queue.

---

## Active Threads as of the 2026-08-16 → 2026-08-24 outage stretch

- [ ] **⭐ URGENT — Wu Xing generating/overcoming cycles missing from `Robot_Elementals.md`.**
  *(Flagged 2026-08-30, during the Universal Location Methodology build.)* **Deliberately set aside for now,
  not fixed** — do the first couple of Universal Location Methodology test runs *without* this first, since
  those runs may themselves surface information relevant to how the elementals should relate that isn't
  obvious yet from theory alone.

  **What's missing:** `Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/
  City_Symbolic_Substrate/Robot_Elementals.md` does not document the Wu Xing generating (Wood→Fire→Earth→
  Metal→Water→Wood) or overcoming (Wood→Earth→Water→Fire→Metal→Wood) cycles for its five Wu Xing-descended
  members. **Why it matters:** if documented, the element symbol system would move from THIN to RICH for
  those five members and would supply real inter-city relational geometry — the direct equivalent of what
  zodiac oppositions/squares do for districts, which is currently the *only* thing generating inter-location
  relationships anywhere in the project (per `00e` §6 in the district runbook).

  **Why it's not being fixed now:** it needs a developer ruling on how the system's non-Wu-Xing members —
  Air, Electricity, Magnetism — relate to a five-member cycle they were never part of, and that
  ruling changes an existing canon reference file. Not a documentation task alone; a design decision. See
  `02_Generators_Capability_and_Symbols.md` §6.4 in the Universal Location Methodology for the full
  registered-systems context this sits inside of.

- [ ] **STANDING HABIT — cross-check `Districts/Cross_District_Differentiation_Table.md` on every district pass,
  and keep it updated.** *(Developer instruction, 2026-08-29.)* Not a task to complete; **a habit to maintain.**

  **What it is.** One page giving each completed district's answer per category — capability shape, music,
  counterculture, records, food, transition, dissent grammar, shadow — so a new district can be checked against
  **one file** instead of by re-reading six or ten `Full_Extrapolation.md`s.

  **Why it matters more than it looks.** `00c` Gate 6(b) requires every new district to be checked for
  near-collisions against every district already finished. **That cost rises with each district, and it has
  already failed once**: the Power Core and the Yards were written a day apart and given nearly the same food
  custom — *feed someone after a bad shift without comment* — and the check did not catch it, because checking
  a sixth district against five predecessors by re-reading them is precisely the check that gets skipped when
  it is expensive. Both files now carry an inline distinction and the table records the miss.

  **The habit, concretely:**
  - **Before** writing a category for a new district, read that category's row. If the answer rhymes with any
    existing entry, either differentiate it **inline in the district's own finding** or change it.
  - **After** completing a district, add its column **in the same commit** as the pass.
  - **When a category reaches five or six entries and starts to feel crowded, add it as a new row** rather than
    waiting for a collision.

  **Why this is worth protecting:** the governing rule of the whole methodology is *never carry one location's
  answers into another — if two places produce similar-shaped answers, at least one is wrong.* **This table is
  the only mechanical instrument enforcing that rule**, and it will be most valuable exactly when there are
  enough districts that nobody can hold them all in mind — which is the point at which collisions become
  invisible and the districts quietly homogenize.

- [ ] **⚠ FULL graphify rebuild with semantic extraction — NOT `--update`. Diagnosed 2026-08-29.**
  Deferred by the developer to a later session; recorded here with the measurements so it is actionable rather
  than a reminder.

  **The problem is coverage, not configuration.** The enforcement config is already maximal — a `PreToolUse`
  hook in `.claude/settings.json` runs `graphify hook-guard` on `Bash|Grep` **and** `Read|Glob`, firing on
  essentially every lookup, plus the `CLAUDE.md` rule. **The graph is being consulted first and is returning
  bad answers.** Measured node counts in `graphify-out/graph.json`:

  | File | Lines | Nodes in graph |
  |---|---|---|
  | `District_Megasheets/01_Cancer/Cancer_Full_Extrapolation.md` | ~900 | **45** |
  | `Worldspace/Characters/Dolls/Character_Development_Methodology_-_DRAFT_Ideas.md` | 3,459 (17 books) | **1** |
  | `…_Villains_and_Antiheroes_-_DRAFT_Ideas.md` | 1,194 (4 books) | **7** |

  **The two largest extraction files in the repo are indexed at roughly 1/45th the density of a comparable
  district file.** Large consolidated files appear to be summarized into near-nothing by semantic extraction.
  **Real consequence, 2026-08-29:** a graph query for Weiland's twelve shadow archetypes returned *Shadowrun*
  and *Minmax Build* nodes, and I concluded the material was unextracted. It was — 585 lines of it, including
  all twelve names with full profiles. **The book was then partly re-mined from source unnecessarily.**

  **Two further findings from the same diagnosis:**
  - **Raising `--budget` does not fix it.** Tested at 8000 against the default ~2000 on the same query: same
    irrelevant start-nodes, still no hit. Truncation is a real but secondary problem; **coverage is primary.**
  - **`graphify update .` is AST-only and costs no API calls** — meaning **it adds essentially nothing
    semantically for a prose repo like this one.** If the repeated `/graphify .` runs took the update path,
    that would explain why they appeared to accomplish nothing. **A rebuild must run full semantic extraction.**

  **Also badly stale:** graph last built **2026-08-29 00:33**. None of that day's substantial new files —
  `00f_Review_Panel.md`, `King_Warrior_Magician_Lover_Extraction.md`, `Book_Extraction_Index.md`, or the Scorpio
  and Aries full passes — are in it at all (zero hits each).

  **Interim workaround already in place:** `Reference/Real-World/Book_Extraction_Index.md` makes all 23 book
  extractions findable without depending on the graph. **Grep the consolidated DRAFT files directly** rather
  than querying for their contents until the rebuild lands.

  **When rebuilding, worth testing:** whether splitting or chunking the two DRAFT files at extraction time
  produces usable node density, since their current representation is the single worst coverage gap in the
  graph.

Two parallel threads were in progress across a run of Claude weekly-limit resets coinciding with power outages
at the developer's home. Recorded here as a resume point in case of another outage.

- [x] **`/graphify` knowledge-graph build over the full GDD corpus — COMPLETE 2026-08-24**
  Built a full knowledge graph of this repo via the `graphify` skill: 2,763 files detected, 2,504 semantically
  extracted (259 confirmed legitimate empty dev-stub templates), yielding **9,128 nodes, 14,195 edges, 1,142
  communities**. Outputs: `graphify-out/graph.json`, `graphify-out/GRAPH_REPORT.md`, `graphify-out/graph.html`.
  Full checkpoint history (B1–B15 extraction, C0–C6 graph build) in `graphify-out/BUILD_PLAN.md`. Verified
  correct post-build (node/edge counts cross-checked against the report, cache re-confirmed at 2,504/2,763,
  no regression).

  **Superseded same day by a full `--update` catch-up run, also 2026-08-24, after the STP-06 "Hao" character
  work (below) landed:** incremental detection found 267 files changed since the above build (2 code, 265
  docs) — far more than just Hao's 7 files, since ~260 other docs across the repo had drifted out of sync with
  the graph. Ran the full 13-parallel-subagent semantic re-extraction, merged via `build_merge`, verified no
  real data loss (1,898/1,901 "missing" nodes confirmed as legitimate duplicate-ID cleanup where the source
  file is still represented elsewhere; the 3 genuinely at-risk nodes — Mountain Pass Airport and two Dome
  Fuji/Sanay concept-art images — backed up to `graphify-out/orphaned_nodes_backup_2026-08-24.json` before
  forcing the write). **Current state: 8,192 nodes, 14,027 edges, 1,235 communities.**

  **A real bug was hit and fixed during this run, worth remembering:** the rebuild initially wrote generic
  `Community N` placeholder labels over ~1,400 previously-curated community names. First-pass recovery
  attempt used `graphify`'s own `remap_communities_to_previous()` hub-overlap matching against the pre-update
  backup (`graphify-out/2026-08-24/.graphify_analysis.json` + `.graphify_labels.json`, both auto-preserved by
  graphify's own backup step) — but the first fix was itself subtly wrong: it checked "does an old label exist
  for this community's final numeric ID," not "did this ID arise from a genuine overlap match," so ~299
  communities with **zero real overlap** to anything old still coincidentally landed on an old ID and
  inherited a wrong, unrelated label. Caught by the developer explicitly asking to verify names actually match
  content. Fixed properly by re-deriving the match set directly (only crediting communities that appear in the
  greedy overlap-matching's `matched_new_ids`, not just "some old label exists at this ID") — **936 of 1,235
  communities got a verified, correct recovered label; the other 299 were left as honest generic placeholders**
  rather than guessed/borrowed ones, since they're genuinely new content with no prior name to recover.
  Spot-checked 10 of the 936 against their actual node content — all correct.

  **What the 299 generic ones actually are, for context:** overwhelmingly small clusters (113 are single-node,
  54 are pairs) totaling 1,203 nodes, almost entirely the ~250 previously-unindexed doll-character template
  stub files (`Personal_Background/Timeline.md`, `Loyalties.md`, `Relationships.md`, etc. — mostly boilerplate
  `[Character Name] — X` scaffolding with no real content yet) that this update run was the first to ever
  process. Not mislabeled real content — genuinely new, mostly-empty clusters that never had a name to recover
  in the first place.

  **⏸️ DEFERRED TO SATURDAY 2026-08-29 — full labeling scan, not yet started.** Developer requested a full,
  complete scan of the entire graph JSON to verify/assign accurate labels across the board — not just filling
  in the 299 generic ones, but actually re-checking the whole label set for correctness, since the bug above
  proved labels can silently drift wrong. **Why deferred:** developer is at 94% of their weekly Claude Pro
  model allotment as of Tuesday 2026-08-25, too tight to safely start a task this size. **Why Saturday
  specifically:** developer is switching from Pro to the Max5x plan this Saturday (2026-08-29) — see
  `[[project_tier_switch_opus_2026_08_29]]` memory — which resets the budget picture entirely (Opus access,
  5-hour session windows, much larger weekly allotment). **Resume point:** `graphify-out/graph.json` currently
  has 1,235 communities; 936 have verified-correct recovered labels, 299 have honest generic placeholders. The
  task on Saturday is a genuine full pass — re-verify the 936 (spot-check basis established this session
  showed all correct, but only 10/936 were actually checked) and properly name the 299 new ones (per Step 5 of
  the `/graphify` skill: read each community's node list, assign an accurate 2-5 word label from actual
  content, regenerate `graph.json`/`GRAPH_REPORT.md`/`graph.html`). No GEMINI_API_KEY/GOOGLE_API_KEY is
  configured, so this labeling has to be done by the host assistant reading community contents directly
  (as this session's `graphify label .` run confirmed: "no LLM backend configured, keeping placeholders").

- [x] **District Culture Development Plan — SUPERSEDED, 2026-08-31. Now 12/13 districts complete and
  QA-passed** (Cancer, Taurus, Leo, Scorpio, Aries, Capricorn, Aquarius, Libra, Gemini, Pisces, Sagittarius,
  Virgo) — only the Hub remains, deliberately deferred by the developer. The audit's own Category A (8 stale
  phase-counts) and Category D (3 false status claims) fixes below were both completed 2026-08-29 and are now
  marked resolved directly in `Districts/District_Culture_Plan_Audit_2026-08-24.md`. **The entry below is the
  historical 2026-08-24 snapshot, kept for context — it no longer reflects current state.** Everything past
  this point in the item is stale.

- [ ] *(Stale, retained for historical context only — see the resolution note directly above)* **District
  Culture Development Plan — 3/13 districts through all 8 phases, 1/13 QA-passed**
  `Worldspace/Locations-and-Levels/Concordia-City/Districts/District_Culture_Development_Plan.md` — an 8-phase
  gap-closing pass (Architecture, Sensory Profile, Export Culture, Religious/Philosophical Landscape, Fashion,
  Arcanet Culture, Visitor Experience, Ordinary Daily Life, Thematic Breadth Catalog, Native Culture incl.
  siligel cuisine/music/arts/human-robot relations/counterculture/private life/municipal holidays,
  Robot-Specific Culture) across all 13 Concordia districts, closing the same template gaps the outer cities
  already have filled. **Status:** Cancer, Taurus, and Leo have all started; **only Cancer has completed
  Phase 7 (Native Culture) and passed the completion QA gate** (`Phase_Instructions/00c_Completion_QA_Checklist.md`).
  Taurus and Leo predate Phase 7, the research-first rule, and the general-population-not-professional-role
  discipline, and have not been QA'd. **10 districts** (Aquarius, Aries, Capricorn, Gemini, Libra, Pisces,
  Sagittarius, Scorpio, Virgo, and the remaining district) haven't been started at all. See the plan file's
  own checklist (bottom section) for exact per-phase counts. **Explicitly gated follow-on, not yet started:**
  a full Robot Universals triage pass, district by district, once all 13 clear all 8 phases.

  **⚠️ AUDITED 2026-08-24 — read `Districts/District_Culture_Plan_Audit_2026-08-24.md` before resuming this.**
  A full verification pass was run over the plan as applied to Cancer, comparing the discarded first-pass
  results against the 2026-08-16 from-scratch rewrite and checking every load-bearing citation against source.
  **The rewrite holds up** — all 8 real-world picks genuinely researched, Gate 1's mechanical check passes, the
  diaspora arithmetic and every cross-file citation verified accurate, and Findings I-VII integrate cleanly
  with VIII-XXI with no contradictions. **Issues found, none fatal**, and per developer instruction 2026-08-24
  **left unfixed for a closer look together on Saturday**:

  - **The Plan file + `Phase_Instructions/` phase-count and status drift.** Phase 7 (Native Culture) was
    inserted 2026-08-16 and Robot-Specific renumbered 7→8, but the downstream cleanup was never swept. A full
    grep classifies **19 items into five categories** (full tables with exact file:line and before/after text
    are in the audit file, §Issue 1&2):

    - **⭐ Category D — 3 false status claims. FIX THESE FIRST, BEFORE ANYTHING ELSE IN THIS ITEM.** These are
      not counting errors; they are factually wrong statements about project state, sitting in the exact files
      a new session opens to orient itself.
      · **D1** `Phase_Instructions/00_Index.md:62-66` — *"No other district/phase combination has been executed
      yet as of this writing."* Cancer has all 8 phases **and** a passed QA gate; Taurus and Leo have all 8 each.
      · **D2** `Phase_Instructions/08_Phase_8_Robot_Specific_Culture.md:104` — *"All 13 districts: blocked
      pending Phases 1-7. Do not attempt Phase 8 for any district…"* Read literally, this forbids work already
      done three times.
      · **D3** *(most harmful item in the whole audit)* same file, **:137**, in a section literally headed
      **"8. Worked example"** — *"None yet … no district has cleared that gate."* **Cancer's Finding XVII is a
      completed, QA-passed Phase 8 worked example.** A Saturday session opening this file to start a new
      district would think it was pioneering the phase from nothing, and would lose the Swap Test framing, the
      Inheritance/Iceberg tagging convention, and the honest-scope-note pattern Cancer already established.
    - **Category A — 8 genuinely stale phase counts, safe to change.** Per-district headers in the Plan (lines
      336, 352, 363, 365, 376, 538) plus `00_Index.md:9` and `00b_General_Population_Discipline.md:3`.
      Plan line 538 contradicts its own section heading three lines above it.
    - **Categories B + C — 7 strings that are CORRECT. DO NOT TOUCH.** Six are `Phases 1-7` meaning *Phase 8's
      prerequisite range* (a correct range, not a stale total); one is Plan line 14's historical re-audit note,
      which describes the pre-renumber world and **is the explanation for why the 8th phase exists at all.**
    - **Category E — 1 pointer needing a decision** (`01_Phase_1_...md:27` names a block that doesn't exist
      under that name).

    **A bulk find-and-replace is unsafe** — it would corrupt all seven Category B/C strings, *and* would still
    miss D1 entirely, since D1 contains no phase-count string to match on. Hand-fix only.
  - **Finding XII's palette** cites the diaspora file for "warm tones" content that **does not exist there**
    (zero color/palette hits in that file), and sits in mild tension with the Mega-Init's established
    white-and-green palette.
  - **`Cancer/README.md`** bills itself as the "Complete Megasheet" but was **compiled 2026-07-09** and is
    missing all of Findings VIII-XXI — ~90% of the district's cultural content. Needs a decision on whether
    district READMEs are meant to be periodically recompiled.
  - Minor ordering/cosmetic items, and one haze-mechanism nuance worth a deliberate confirm.

  The audit file carries exact file:line references with before/after text, explicit **do-not-change** lists
  with reasoning, the six carried-forward open items from Cancer's own file, and a recommended sequencing —
  including **audit Taurus and Leo against the same checklist before extending the plan to new districts**,
  since both are marked complete but have never passed the QA gate.

- [x] **⭐ SATURDAY 2026-08-29 — build the universal Cultural Synthesis Methodology instruction set — RESOLVED,
  2026-08-31. This is what became the Universal Location Methodology
  (`Worldspace/Locations-and-Levels/Universal_Location_Methodology/`).** It carries exactly the three
  separable layers this entry asks for below: **the universal core** (`01`'s Type/Band/Status/Frame/Position
  declaration block, type-agnostic by construction), **a pluggable input layer** (`02`'s registered-not-
  built-in generator stack — G1's symbolic substrate is explicitly optional and system-agnostic, exactly
  generalizing the zodiac-is-Concordia-only / Planet+Element-is-cities-only pattern this entry itself names
  as the worked example of the trap to avoid), and **the output template** (`03`'s eleven phases, with a
  per-Type applicability table — mandatory/optional/replaced/not-applicable — rather than one fixed
  32-section template). **The orbital case this entry flags as needing special handling is explicitly
  covered**, not as a blocker: `01` §1.1 gives "An O'Neill Cylinder — Settlement + modifiers *enclosed*,
  *orbital*" as a worked type assignment, and `01` §1.2's modifier table covers exactly the closed-
  environment/minimal-travel constraints this entry describes. **What is NOT yet done, honestly**: this is
  the methodology, not a completed orbital pass — actually running it against a real orbital neo-culture is
  still gated on `[[project_orbital_composition]]` ("who lives there"), unchanged from this entry's own
  original caveat. As of 2026-08-31 the methodology has been run cold to completion on six locations across
  two Types (Settlement, Corridor), with a seventh Type (Installation) in progress — see
  `Universal_Location_Methodology/Test_Runs/RESUME_HERE.md` for current status. **Original entry retained
  below for its own historical design reasoning, which is still accurate and worth keeping** — the
  three-layer requirement, the "generalize from the questions, never the structure" warning, and the orbital
  neo-culture standard it sets are all still the governing logic behind the ULM as actually built.

  **The deliverable:** take the cultural synthesis methodology already expanded and proven on the **Cancer**
  district and generalize it into a **massive, intricate, repeatable instruction set that works for any
  setting** — any of the 13 Concordia districts, any of the 35 outer Tepenian cities, DLC locations, and
  **possibly orbital-infrastructure settlements** as a third, genuinely different setting class.

  **Why now and not earlier:** Cancer is the first location taken all the way through with real research, the
  general-population discipline, the generative toolkit, and a passed QA gate — so for the first time there is
  a complete, verified worked example to generalize *from* rather than theorize about. Its audit
  (`Districts/District_Culture_Plan_Audit_2026-08-24.md`) confirms the pass holds up, which is what makes it
  safe to treat as the reference standard.

  **What already exists and feeds this — most of the raw material is written, it needs assembling:**
  - `Worldspace/Locations-and-Levels/Cultural_Synthesis_Techniques.md` — **already scoped deliberately
    general** ("Concordia districts, the 35 outer Tepenian cities, DLC locations, or a location in any future
    project"). 14 named techniques, each a *question with a structure*, each with a divergence table. Has a
    governing filter (Characteristic Plausibility) and a player-facing test. **This is the core; the new
    instruction set should be built around it rather than duplicating it.**
  - `Worldspace/Locations-and-Levels/Real-World_Basis_Extrapolation_Method.md` — its sibling: supplies the raw
    material (concrete web research on a location's real-world influence picks) that the techniques operate on.
  - `Districts/Phase_Instructions/` — 11 files: `00_Index`, `00b_General_Population_Discipline`,
    `00c_Completion_QA_Checklist`, and `01`–`08` per-phase how-tos.
  - `Districts/District_Culture_Development_Plan.md` — the *what* and *what order*, incl. the 32-section
    template audit and the phase-dependency reasoning.
  - `Districts/00b_Two_Stage_Methodology.md` — Stage 1 (organic pre-war formation) vs Stage 2 (war fallout).
  - `.../City_Megasheets/City_Megasheet_Compilation_Guide.md` — the **outer-city** master pipeline
    (synthesize → invent → cross-reference) that the district plan was itself mirrored from.
  - `.../Local_Cultures/CITY_CULTURE_TEMPLATE.md` — the 32-section template.
  - `.../Local_Robot_Culture_Methodology/` — 4 files, the outer-city robot-culture parallel.
  - **Cancer's own `Cancer_Full_Extrapolation.md`** — the QA-passed worked example, Findings VIII-XXI.

  **The key structural insight to build on:** there are already **two parallel instantiations** of the same
  underlying method — the outer-city Megasheet pipeline and the district 8-phase plan — and the district one
  was *explicitly mirrored from* the city one. Two independent instantiations of one method is exactly the
  raw material for abstracting a general third. The real work is separating **what is genuinely universal**
  (the technique toolkit, the general-population discipline, the Swap Test, the phase-dependency logic, the
  "invent, but traceable to something established" posture, the QA gates) from **what is setting-specific**
  (the 32-section template's per-setting Covered/Phase/Absorbed/N/A classification, Concordia's enclosed-air
  shared-environment consequences, the Arcanet-culture phase, the district-vs-city Visitor Experience framing).

  **⭐ THE GOVERNING ARCHITECTURAL CONSTRAINT — developer instruction, 2026-08-29.** This methodology must work
  for **any location, any setting**: a Concordia district, one of the 35 outer cities, a state or country, an
  orbital-infrastructure location, or something not yet invented. **Different location types do not have the
  same base information available**, and the method must never assume a substrate that only some settings have.

  Build it as **three separable layers**:

  1. **The universal core** — the questions every location must answer, the generative techniques, the binding
     disciplines, the QA gate. This layer is the same everywhere and must reference **no** type-specific input.
  2. **A pluggable input layer** — whatever substrate that location type happens to have. This varies
     enormously, and the core must degrade gracefully when a given input is simply absent:
     - *Concordia districts:* the **zodiac substrate** (`Districts/Zodiac_Personality_Substrate/`), the
       Enneagram group assignment, `District_Refugee_Diaspora_Composition.md`, `Historical_Pressures.md`
     - *The 35 outer cities:* the GPS site and inherited infrastructure (`DR-24`), `District-Inspirational-Influences.md`-style
       picks, BAS READER climate data, `Official_Population_Census.md`, founders from `Founding_Register.md`
     - *Orbital settlements:* closed-environment constraints, population origin, minimal-inter-location-travel
       — and **no real-world analog and no zodiac**
     - *States/countries:* not yet defined
  3. **The output template** — also type-varying (the 32-section city template vs. its district adaptation).

  **The zodiac is the worked example of why this matters.** It applies to **Concordia's 13 districts and
  nothing else** — no city, country, or orbital location draws on it. If it leaks into the universal core, the
  method silently assumes a 12-fold structure with built-in aspect geometry that no other setting has, and
  produces nonsense the moment it is pointed at a city.

  **Related trap, worth stating explicitly:** the zodiac substrate is *unusually* productive — it generated the
  Concordia accountability finding, the dignity-based flaw generator, and a complete inter-district conflict
  geometry. That productivity is tempting to generalise from, and doing so would be a mistake: it comes
  precisely from the rigid 12-fold structure and pre-existing relational geometry that make it non-portable.
  **Generalise from the *questions* it answered, never from its structure.**

  **The orbital case — developer clarification, 2026-08-24. An earlier draft of this note framed this as the
  methodology's hardest blocker on the grounds that orbital settlements have no real-world orbital analog to
  research the way Epidaurus or Arcosanti were researched. That framing was wrong and is corrected here:
  orbital settlements do not need other orbital settlements to derive a basis from. It was never an obligatory
  input.** What the derivation actually needs is three things:

  1. **Who lives there** — the population itself.
  2. **What sort of culture — more precisely and more in-universe-consistently, what sort of "neo-culture"** —
     they have.
  3. **How such a people would live, operate, function, and build their lives in what is effectively a closed
     environment**, with only minimal physical commuting/travel/transportation between separate orbital
     infrastructure locations.

  From those three, derive/extrapolate/synthesize the **localized orbital neo-cultures**. The closed-environment
  constraint set *is* the generative input — it does the job real-world comparanda do for a surface city. A
  population plus a specific set of conditions, run forward over generations, produces a distinct people; that
  is the same logic the neo-culture project already runs on, just with conditions supplied by the environment
  rather than by a real-world parallel community.

  **This is already anticipated in canon — do not build it from scratch.** `Neo-Races-and-Cultures/` is the
  established home for exactly this, and its README already scopes the orbital case as **Phase 3**: *"extend
  the same method to the orbital infrastructure population that carries the Cryptograph Helix timeline
  forward."* `Neo-Races-and-Cultures/Orbital_Cryptograph_Helix_Era/` exists as a **reserved, currently empty
  folder** waiting for it. Relevant existing method files: `_Method/Cultural_Iceberg_Method.md` (Hall's
  surface/deep-culture sorting — a sorting framework, so it applies unchanged regardless of where the raw
  material came from), `_Method/Human_Universals_Culture_Framework.md` (Brown's universals as a believability
  floor and a question-generator), and `_Method/City_Types_Reference.md`.

  **The neo-culture standard to hold to,** per that README: a genuine new people — *"a real, new 'third thing,'
  culturally distinct from any of the origin populations that fed into it,"* the way Taiwanese, Singaporean,
  Québécois, and Afrikaner are real distinct peoples rather than variant flavors of a parent nationality. The
  developer's own worked example is a *"Zhongshanese"* people. Orbital neo-cultures should meet the same bar,
  and should be **localized** — plural, differing between orbital locations, not one undifferentiated "orbital
  culture." The minimal-inter-location-travel constraint is precisely what would make them diverge from each
  other, so it is a generative asset, not just a hardship to describe.

  **Useful precedent for a setting that doesn't fit the standard input shape:** `Neo-Races-and-Cultures/`
  already flags **Concordia** as needing different treatment, since its population is drawn from every other
  city rather than having its own founding-nation composition. Orbital is the second such case. Whatever the
  general instruction set does about input-shape variation should cover both.

  **Real dependency to be aware of:** item 1 ("who lives there") is not yet answered — orbital population
  composition is its own unstarted, deliberately-reserved high-token task ([[project_orbital_composition]]).
  The methodology can be *built* without it, but an actual orbital neo-culture pass is gated on it.

  **Constraints that must survive generalization** (all currently binding, all learned the hard way):
  never carry one location's answers into another (if two places produce similar-shaped answers to the same
  technique, at least one is wrong); general population by default, narrow professional/ritual cases scoped
  explicitly; actually run the research rather than working from memory; the template is a **floor, not a
  ceiling** (new religions/factions/whole new categories are legitimate discoveries); and new work that
  contradicts old work must **say so in the text** rather than silently rewriting canon.

---

## This Week's Absolute Top Priority *(set 2026-08-09, through ~2026-08-16)*

Three items the developer named as the most direly urgent work of the week, in this order. See
`project_weekly_top_priorities_2026_08_09` memory for full context — these take precedence over everything else
in this file, including the rest of "High Priority" below, until done or explicitly reprioritized.

- [ ] **1. Historical vignette audit against Robot Universals + national canon — starting 2026-08-12**
  Take the completed *Robot Universals* reference book (`DerivationMechanisms/Characters/Robot-specific/Robot_Universals/`)
  together with everything now known about the country/national canon, and re-check the existing historical
  vignettes to see whether they still hold up — and whether they can now be improved given everything learned
  since they were written. Independent of items 2-3 below; can run in parallel with them. **Developer confirmed
  2026-08-11 this is starting tomorrow (2026-08-12).**

- [x] **2. Synthesize a working character-creation methodology model — COMPLETE 2026-08-09, see `DONE.md`**
  `Worldspace/Characters/Dolls/Character_Development_Methodology_-_DRAFT_Ideas.md`'s brainstorm is now a full
  5-stage pipeline (`Methodology/01`–`05`) plus a scale-driven `00a`/`00b` intake layer, with
  `00_Overall_Process_Scaffold.md` refreshed to match. Full writeup in `DONE.md`. Unblocks item 3 below.

- [ ] **3. Re-pass existing Companion/Romance questlines using the new methodology**
  Once item 2 produces a working model, run it against the Companion and Romance questlines already written
  for the existing Dolls, to check whether they still hold up and whether they can now be improved with the
  sharper toolkit. Depends on item 2's output. Broader in scope than the existing "Doll Character Spec /
  Companion-Romance backstory depth" entry further down (which lists only the six companions still missing
  this pass entirely) — this is a re-pass across *all* existing companion/romance questlines, not just the
  unfinished ones.

---

## High Priority

- [x] **DLC city Physical Infrastructure deep-dive — Methodology #1 AND Methodology #2 COMPLETE for all 34 non-Byrd cities**
  Completed 2026-07-30, directly following Byrd's own deep-dive (`Byrd_Physical_Infrastructure_Attributes.md`,
  80 attributes/57 Findings) — the source of `DLC_City_Under_Questline_Design_Method.md`'s own Input 9.
  Byrd got this treatment because it's a single-city DLC carrying full internal complexity alone; every other
  DLC city across all 5 subnets has now gone through the identical two-part process. **Methodology #1 (Base
  Attributes)** — first-principles derivation from each city's own governing facts, then a cross-city
  comparison round. **Methodology #2 (Cross-Referenced Extrapolation Findings)** — combining those attributes
  against each city's own existing lore for multi-order-effect Findings, same "Combining → 2nd/3rd/4th-order
  effect" format Byrd's own file uses, appended directly into each city's own Attributes file. Depth scaled
  per city rather than uniform in every subnet: each subnet's own hub/story-anchor city (or split of 2-3
  cities, confirmed per-subnet against `DLC_Overview.md`, asking the developer directly whenever that file
  left the central location ambiguous) got Mawson-level depth; every other city got proportionate, moderate
  treatment reflecting its own existing depth, never a token pass. **Final totals — every city now has a
  `[City]_Physical_Infrastructure_Attributes.md` file combining both methodologies:**
  - **Mawson subnet:** Dome Fuji 16 Findings, Mawson 13 (deepest), Temirötkel 7
  - **Mirny subnet:** Mirny 11 (deepest), Kunlun 8, Ariun Nuur 8, Casey/Davis/Shirayuki/Sinheung/Zhongshan 7 each
  - **Halley subnet:** Neumayer 11, Sanay 10, Troll 9 (three deep-treatment cities), Halley/Santa Luce/Belgrano/
    Lazar/Utstein 8 each
  - **Janbogo subnet:** Janbogo 10, Fort McMurdo 10 (two deep-treatment cities), Cape Adare/Denison/Dumont
    d'Urville/Scott 8 each, Zukelli 9
  - **Palmer subnet:** Palmer City 16 (deepest, single clean hub per `DLC_Overview.md`), Esperanza/Juan
    Carlos/Puerto Abrigo/Rothera/Contrapunto/Signy 8 each, Marambio 7

  This entire high-priority item is now fully resolved — the natural next step, whenever picked up, is
  actually running `DLC_City_Under_Questline_Design_Method.md` against this material (Byrd is still the only
  city confirmed ready to run it with zero fallbacks, but all 34 other cities now have real Input 9-equivalent
  material of their own for the first time).

- [ ] **The Long Night War's inciting incident — three identities still TBD**
  Core premise established 2026-07-04 (a diplomat assaulted a gynoid, killed in self-defense — who she is is undetermined,
  possibly `TBN [SE-031]`, author 2026-12-02); the three specific identities involved are not yet chosen. See `TODO.md`'s "Decision Required" section.

- [x] **Capricorn's core injustice — RESOLVED 2026-07-29 as "The Narrow Door." This entry was stale; corrected 2026-08-29.**
  This tracker said "4 contenders shortlisted, none chosen" for a month after the decision was actually made.
  `Districts/Deep_Dives/06b_Capricorn_Alternative_Conditions.md` line 79 carries the confirmation, and
  `DONE.md` records it too — only this file was out of date. **The resolution is a composite of three
  independently-true mechanisms, not a single pick:** Option #2 (guild patronage over merit) + Option #7
  (calibration/scheduling drift), together called **nAlpha**, with Option #8 (a physical master-workstation
  ceiling mistaken for policy) layered on top as a separately-true condition. The layers compound rather than
  merely coexist — scarcity turns nAlpha's mild bias into near-total exclusion, and the resulting homogeneous
  master pool is the only body with authority to recalibrate the schedule or fund an expansion, so neither ever
  happens. **The distinctive result: the injustice is invisible from the inside, not merely unaddressed** —
  each layer looks like an ordinary, reasonable problem of its own kind.
  *(Note: `nAlpha` is real project vocabulary — part of an nAlpha-through-nEpsilon option-combination naming
  convention also used in `Deep_Dives/10c_Pisces_Black_Market_Origin.md`. It is not a typo; do not "fix" it.)*

- [ ] **Byrd↔Janbogo aviation refueling stop — needs a real fix**
  See `TODO.md`'s "Decision Required" section for the underlying problem.

- [x] **Cross-district non-malice audit — COMPLETE, actually finished 2026-07-29, see `DONE.md`**
  This line was stale — `Cross_District_Non_Malice_Audit.md` itself already stated all 9 of 9 items resolved
  and promoted, predating this Weekly To-Do file's own 2026-07-23 creation. Caught and fixed 2026-08-11.

- [ ] **Per-district inter-city conflicts — measure, assess, derive, and synthesize** *(flagged 2026-07-31)*
  Using `District_Refugee_Diaspora_Composition.md`'s own weighted composition per district, work through what
  "cultural conflicts" would plausibly arise (a) **between different refugee-diaspora populations sharing the
  same district** (e.g. two source cities whose established values or social norms genuinely clash, not just
  differ) and (b) **between a district's refugee-diaspora population(s) and that district's own native/local
  population and established culture**. This is a distinct pass from the diaspora file's own "brought with
  them" transplant framing (which is about what each community contributes) and from the Deep Dive diaspora
  findings (which chase implications, not necessarily friction) — this pass is specifically about identifying
  and naming genuine points of tension. Natural companion to the item below, and further raw material for
  Under-Questline generation once both passes exist.

- [ ] **Per-district inter-city friendships — measure, assess, derive, and synthesize** *(flagged 2026-07-31)*
  The positive counterpart to the conflicts item directly above. Using `District_Refugee_Diaspora_Composition.md`'s
  own weighted composition per district, work through what "cultural crossovers" — genuine common ground,
  not just peaceful coexistence — would plausibly arise (a) **between different refugee-diaspora populations
  sharing the same district** (e.g. two source cities whose established values or social practices actually
  reinforce or complement each other) and (b) **between a district's refugee-diaspora population(s) and that
  district's own native/local population and established culture**. Same distinction as the conflicts item:
  this is about identifying and naming specific, genuine points of connection — ways people would actually
  find common ground — not a repeat of the diaspora file's own "brought with them" transplant framing or the
  Deep Dive findings. Further raw material for Under-Questline generation once both passes exist.

- [ ] **Per-district ordinary daily life — measure, assess, derive, and synthesize** *(flagged 2026-07-31,
  starting 2026-08-12)*
  Go through each of the 13 districts and work out what an ordinary resident's actual day-to-day life is
  like — daily routines, mundane concerns, personal struggles, and forms of personal escapism/downtime —
  distinct from whatever that district's own defining civic identity or institutional purpose is. Explicit
  example from the developer: Scorpio residents cannot plausibly spend every waking moment in a death ritual
  confessing their grief; people have lives outside of a district's headline function, and those ordinary
  lives are currently underexplored across the corpus. This is a third, distinct pass alongside the conflicts
  and friendships items directly above — not about inter-community dynamics at all, but about what any single
  resident's own life actually consists of day to day. Further raw material for Under-Questline generation
  (and general NPC/character writing) once all three passes exist. **Developer confirmed 2026-08-11 this is
  starting tomorrow (2026-08-12), alongside the vignette audit above.**

- [ ] **District Main vs. Under-Questline candidates — generate more** ⭐ *(unblocked 2026-08-08 — see below)*
  Structure and both governing files (`District_Main_Questlines.md`, `District_Under_Questline_Design_Method.md`)
  are established; each district currently has only its *first* main-questline candidate. Main questlines:
  generate several candidates per district using the existing Internal-Conflict format, then narrow to
  exactly one. Under-Questlines: generate a floor of 5 (ideally 15-20) per district, anchored to a
  "significant starting point" (a named figure or a data-point at a significant location) — and, unlike main
  questlines, **keep all of them**, no narrowing. See `project_district_questline_production_workflow`
  memory for the full workflow. **Updated 2026-07-31 — new input material ready:** `District_Refugee_Diaspora_Composition.md`
  (weighted diaspora composition + specific named cultural transplants per district) and the matching
  2026-07-31 diaspora-informed extension of all 13 `Deep_Dives/[NN]_[District]_Deep_Dive.md` files (4-5 new
  findings each) give this generation pass real, specific, named hook material it didn't have before — see
  `TODO.md`'s own new entry for the full picture. **This item was deliberately held pending a thorough robot
  culture foundation, per the developer's own explicit sequencing decision — that foundation (the "Robot
  Universals" reference book, `DerivationMechanisms/Characters/Robot-specific/Robot_Universals/`) is now complete as of
  2026-08-08, so this is unblocked and ready to actually run.** Not yet run.

- [ ] **Doll Character Spec / Companion-Romance backstory depth — psychological depth and inner conflict**
  ⭐ *(unblocked 2026-08-08, same reason as above)*
  Also deliberately held pending the robot culture foundation — much of what the Character Spec and
  Companion/Romance Fill-In sheets ask about (kinship, build, personality formation) was unresolved for
  robots specifically until Robot Universals was finished. Now unblocked. Relevant material: the fill-in
  templates themselves (`Worldspace/Characters/Dolls/Character_Spec_Fill-In_Sheet_Template.md`,
  `Worldspace/Characters/Dolls/Companion_and_Romance_Questline_Fill-In_Sheet_Template.md`, and the composite
  `z-template/` folder), and TODO.md's own existing "Remaining named Doll characters — personality and
  backstory development" entry (Medium Priority — Character Development) listing the six companions still
  needing this pass: Kendra Heinrich, Meyzan Yocazhda, Michelle Stanton, Salagéa Aparast, Vosora Lashár
  Tanslock, and Calethina.

- [x] **Character Development Methodology — psychological depth & inner conflict, instruction sheet — COMPLETE
  2026-08-09** *(flagged 2026-08-08)*
  Duplicate of Top Priority item #2 above — same gap, same resolution. See `DONE.md`.

- [ ] **Villain/Anti-Hero supplement sheet — extraction complete 2026-08-11, organizing pass still open**
  A second, separate document specifically for villains and anti-heroes, sitting alongside the main
  character-creation methodology rather than replacing or forking it — antagonist/anti-hero design has
  distinct concerns (irredeemability thresholds, sympathetic-villain calibration) that don't map cleanly onto
  the protagonist/companion-focused arc machinery the main methodology is built around. **This line was stale**
  (said "not yet started — no file exists yet"): the file
  `Worldspace/Characters/Dolls/Character_Development_Methodology_-_Villains_and_Antiheroes_-_DRAFT_Ideas.md`
  exists (1194 lines) and **all four queued books are now fully mined** — *Bullies, Bastards And Bitches*
  (Morrell, all 12 chapters + appendix), *Fallen Heroes: Sixteen Master Villain Archetypes* (Cowden, full
  book), *The Anti-Hero in the American Novel* (Simmons, all 4 chapters + Conclusion), and *Heroes and
  Anti-Heroes in Medieval Romance* (Cartlidge, all 14 chapters + Introduction, finished 2026-08-11). Two
  further candidates (*The Biology of Horror*, Morgan; *Sixguns and Society*, Wright) are deliberately
  deferred, not forgotten. **What's actually still open:** the file's own status line still reads "pure
  brainstorm, not yet organized into an actual instruction sheet" — the extraction is done, the organizing
  pass into a real structured document is the one remaining piece of work. See
  `project_villain_antihero_supplement_sheet_flagged` memory (also due for a refresh).

---

## 2026-08-01 Backlog Batch

Pulled from `TODO.md`'s "Large backlog batch — flagged 2026-08-01" entry — see there for the full write-up
per item. Everything from that batch is included here **except** "expand upon individual city history
specs," which stays in `TODO.md` only for now.

**Combat & systems mechanics**
- [ ] **Sneaking and line-of-sight** — stealth/detection mechanics not yet designed.
- [ ] **More weapons** — expand the current weapon roster.
- [ ] **Armor and clothing** — a system for this doesn't yet exist.
- [ ] **Faction outfitting** — what specific factions actually wear/carry, distinct from the general
  armor/clothing system above.
- [ ] **Real-world scientific basis for BG3 damage types** — what objects/items would cause the
  scientifically-supported equivalent of each BG3 damage type (and comparable relative amounts), and what
  kind of setting each would characteristically be found in. Ties into `Per_City_Weapons`/`Damage_Types.md`.

**Worldbuilding — civic life & economy**
- [ ] **The actual legal mechanisms of how Tepenia deals with criminals** — courts, arrest, enforcement
  procedure; more detailed than the existing 3-tier outcome framework (`project_tepenian_criminal_justice_system`
  memory).
- [ ] **What kinds of festivals exist, generally** — beyond what's already scattered per-city/per-district.
- [ ] **Are there any homeless people in Tepenia**, and if so, what does that look like.
- [ ] **Where do cities/districts actually get their water.**
- [ ] **What standard is Tepenian currency actually based on** — deliberately the first domino; the actual
  *name* (see the separate "National currency name and mechanics" entry above/below) is downstream of this,
  not decided in parallel. Also: the old placeholder term for the currency has been removed repo-wide
  (2026-08-29) — don't reintroduce it in new writing; see the "National currency name and mechanics" `TODO.md`
  entry for why.
- [ ] **General standards of living, and the cost of things.**
- [ ] **What does it actually mean to be "rich" in Tepenia** — follows directly from the item above.
- [ ] **How is sewage and septic waste treated/handled.**
- [ ] **What other food-producing locations exist**, beyond what's already established (Davis's breadbasket
  role, etc.).
- [ ] **A general accounting of what currently exists across the project as flagged "side-content."**

**Documentation**
- [ ] **Go in and actually comment the code** — including pseudocode.

---

## Medium Priority

- [ ] **Companion Forbidden Traits pass — 3 companions remain, 1 in-progress**
  IT-021 [Fenny], FW-25 [Pink Lucy], and Lyuba Baranova all have existing romance stat gates and just need
  this pass done. Majyao Bisyugota is in-progress — Demagogue confirmed, but a new trait ("Broad Strokes,"
  `Character-Creation/Traits.md`) still needs its bonus finalized before her list can close out. See
  `Core-Mechanics/Forbidden_Trait_Design_Method.md` for the full process and `TODO.md`'s own tracking entry.

- [ ] **Implant procedure cost** — the reputation-gate requirement is set (`Permanent_MACHINE_Stat_Increases.md`);
  just needs an actual credit amount decided.

- [ ] **Block Stance's exact numbers** — AP cost and DT/DR bonus size (`Combat/Block_Stance.md`). Resolving
  this also unlocks finalizing Unstoppable Force's own effect.

- [ ] **Cold/storm gradient numbers for `World_Map_Boundaries.md`** — the Engine-gated mechanism is chosen;
  just needs actual figures.

- [ ] **Starting skill-point formula** — FNV's real formula is verified (2 + 2×stat + 0.5×Luck); just needs a
  decision on what (if anything) replaces the Luck term for Inner Tepenia.

- [ ] **Tentative Factions — design all 9 (including sub-factions)**
  FD-3 Veilkeepers, FD-4 Lattice/Bonded Lattice, FD-6 Reclaimers, FD-7 The Vigil (pending keep/redesign/cut
  decision), FD-8 Siligel Purists, FD-9 Neon Nomads, FD-10 Chorus of the Deep, FD-11 Memory Weavers, FD-12
  Iron Gardeners. See `Storyline/Endings/Secret-Endings/Faction_Devotion_Endings.md`.

- [ ] **National Holidays — various kinds**
  `Worldspace/National_Holidays.md` has 4 categories scaffolded (Civic/National, Persisted Aesthetic,
  Internationally-Transcendent, Celestial/Faction-Specific). Category 4 is the least resolved and has its
  own flagged dedicated-investigation need (which faction(s), what astronomical event, Kunlun-centered or
  not) — but scope for this pass is left open per the developer's own phrasing, not narrowed to Category 4
  alone.

- [ ] **Doll Enneagram gaps — review pass**
  **Momo (TCY-45) resolved 2026-08-11:** 4w5 Main + 9w1 Undercurrent (the project's first confirmed
  Undercurrent, see `Worldspace/Enneagram/Undercurrents.md`), Instinctual Subvariant still undetermined for
  both. **Eirwyn "Eira" Cardoss also resolved 2026-08-11:** 5w4 Main (Social) + 3w4 Undercurrent (Sexual), ~55%/45%
  split (a real deviation from the ~80/20 working baseline) — the first doll typed against the Off-World
  template, which had no Enneagram field until now. **HKD-172 also resolved 2026-08-11** (not
  originally on this list, but was also untyped): 9w8, Social. Two characters remain missing a type entirely:
  Maria (FR-03) and **Calethina** — flagged in the original TODO entry as "no standard README,"
  which is now stale (she has a full master `README.md` as of this session) but she still has no formally
  assigned Enneagram type, so worth confirming whether that's still a real gap or already implicitly
  answered by everything now written about her. Two missing a subvariant: Charlene (XT-17, 5w4) and Angelina
  (XT-21, 7w8). Broader pass: confirm existing subvariant assignments are correct across all typed dolls
  before Phase 3 personality work begins. Don't design companion perks, attraction profiles, or romance
  gates for the type-missing characters until this is resolved.

- [ ] **Lyuba Baranova — classify as anti-hero when her personal questline design begins** *(flagged 2026-08-11)*
  Additional lens layered on top of her standing recruitable/romanceable companion status, not a replacement
  for it. Apply the now-fully-mined `Character_Development_Methodology_-_Villains_and_Antiheroes_-_DRAFT_Ideas.md`
  supplement (Morrell, Cowden, Simmons, Cartlidge all complete) when charting her arc. Note also written
  directly into her own `README.md`'s Design Notes & Open Questions. She's not yet in active questline
  design — this is a forward flag for whenever that work actually starts (see the personal-questline queue in
  `TODO.md`: Fenny, Lyuba, Rui, plus DLC companions).

- [ ] **Wire existing methodology files to the new Enneagram entry point** *(flagged 2026-08-09)*
  `Worldspace/Enneagram/README.md` now exists as the designated link target for any character-creation
  methodology that needs Enneagram material (see `project_enneagram_deep_dive_folder_plan` memory). Not yet
  actually wired in anywhere — the Stage 1–5 pipeline in `Worldspace/Characters/Dolls/Methodology/` (Stage 3 in
  particular) and the `TepenianUniverseTimeline` seed-to-README process still don't cross-reference it.
  Deliberately deferred; low-risk, additive, easy to pick up whenever.

**Housekeeping done alongside this list, 2026-07-23:** Pergamino's post-Long-Night-War status — already
resolved in-session (Destroyed, targeted for its archive/customs function) but still sitting as an open
checkbox in `TODO.md` — has been moved to `DONE.md`.

---

## Long-Term Priority

- [ ] **Universal Location Methodology — type-diversity phase, resume when the current governing sequence
  allows** *(downgraded from Top Priority, 2026-09-01)*
  Six untested Types remain (Polity, Structure, Vessel, Natural feature, Network locus, Interstitial), one
  test run each, per `Universal_Location_Methodology/Test_Runs/RESUME_HERE.md`. Eleven locations run so far
  across Settlement, Corridor, and Installation (×2 — Mountain Pass Airport Run 10, the Sanay Maritime
  Shipping Port Run 11); both Installation runs drew an "exemplary" developer verdict. See the ⬇-marked
  section further up this file (its own original content, unchanged) for full detail, and see "🔴🔴🔴 THE
  GOVERNING PRIORITY SEQUENCE" near the top of this file for what takes precedence now.

- [ ] **Re-number the DLCs by release order — narrowed to 2 candidate orders, 2026-07-23, decision deferred**
  Both written into `Storyline/DLC_Overview.md`'s "Release Order vs. DLC Numbering" section. South Pole
  (DLC 1) confirmed last either way; release order and development order are explicitly decoupled, so neither
  candidate is blocked by the 4 subnet DLCs still lacking a real main-questline anchor.
  - **"Geometric"** — traces the continent's coastline in one rotational sweep from Concordia's own Janbogo
    subnet, nearly closing the loop before diving inward to the South Pole (the continent's actual center):
    Janbogo → Mirny → Mawson → Halley → Palmer → Byrd → South Pole.
  - **"Thematic"** — an emotional arc built from each subnet's confirmed meta-personality read (wound →
    response → destabilization → isolation → purpose → verdict, the verdict echoing the opening wound):
    Palmer → Halley → Mawson → Byrd → Mirny → Janbogo → South Pole.
  **Open:** which one actually becomes the release order — a spatial story vs. an emotional one, not both at
  once. Developer's own lean is toward Thematic, open to Geometric; deliberately not decided yet.

- [ ] **Amundsen Time Code (ATC) — geographic rationale finalized 2026-07-23, implementation still open**
  ATC is logically derived from EST's geographical stretch, exactly as UTC is derived from GMT's. Three
  finalized reasons, per `TODO.md`: (1) EST is the single longest-spanning real-world time zone (its
  farthest-north land is the world's farthest-north land, barring Greenland's tip); (2) EST contains New
  York City, one of history's largest and most ethnically/linguistically diverse settlements; (3) EST is
  *adjacent to* (not encompassing) the Antarctic Peninsula — the closest real-world time zone to Palmer
  City, Tepenia's first-settled ground. Named for Amundsen Station, the South Pole's geographically
  "centerless" neutral relay. Still open: in-game display, whether the Planetary Split Brain disrupted
  timekeeping consistency across subnets, and how ATC relates to polar night/midnight sun.


> 📎 **Derivation Mechanisms (line added 2026-10-29; nothing was moved).** The derivation methods (the ULM, CST, RWBEM and OOLSD location methods, the character methodology, the Enneagram and the symbolism data) are also **copied** into the universe-wide methods repo `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/` (see its `SYNC_RECORD.md`). **The files in this repo stay the working copies;** methods belong there, and results and tracking stay here. **Except the Enneagram (author, 2026-11-26):** the Derivation Mechanisms copy, `Characters/Enneagram/` (enter through its `README.md`), is the master; this repo's `Worldspace/Enneagram/` is an older copy, so don't work from it. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
