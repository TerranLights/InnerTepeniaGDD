# Kunlun — ULM Step 4, Phase 3 (surface and texture) — T8 Round 1, reader C

## 0 · Reading log

- Brief read in full (T8_brief_04_Phase_03.md, 158 lines). Output file created first.
- List file `.t8_required_04_Phase_03.txt` read: 17 entries, matching the brief's count and spans.
- wc -l of whole-file entries: e1 29 · e2 183 · e5 507 · e6 261 · e7 222 · e8 17 · e9 261 · e10 184 · e11 660 · e12 770 · e13 490 · e14 762.
- Entry 1 (Datasheets/Phase_3.md, FULL, 29 lines) read. First "# Kunlun — Datasheet · Phase 3"; mid L15 "| Altitude/environment texture, stated directly"; last L29 "quotes above are raw material for that work" (L28 is "between founding-era build and later pressure"). Cites spec L89, L150–153, L158, L159; READER L1–L17; concept art empty; megasheet withheld.
- Entry 2 (Robot_Physiology_Quick_Reference.md, FULL, 183 lines) read. First "# Tier U Reference — Robot Physiology"; mid L92 (first noted wrongly; corrected by the sed check below); last L183 "- ⏸️ **Not decided (research):** robot sustenance". Lines USED are checked in the sheet-validation table (sources opened at cited lines, logged below).
- Entry 3 (00_RUNBOOK.md 2662–2752, 91 lines) read in one Read. First "# Step 4 — Write the phases"; mid L2707 "> | | |"; last L2752 "> to go check whether it was correctly refused".
- Entry 4 (03_The_Phase_Spine.md 82–272 then 472–533, 191+62 = 253 lines) read, one Read per span. First L82 "# 0. Why eleven, and why these"; mid (127th) L208 "| Phase | Check against — by CLASS |"; last L533 (blank, to check with sed).
- Entry 5 (Robot_Physiology_and_Cultural_Practices.md, FULL, 507 lines) read in one Read. First "# Robot Physiology and Cultural Practices"; mid L254 "> actually be, worked from what a robot" (to check with sed); last L507 "> write that a robot left in the cold **can** die". Kunlun named at L379 (human-forbidden, safety) and L408; L409 names Kunlun's scientists in a joint chamber outpost (partner not used). Sheet-validation sources in entry 5 are checked from this read (entry 5 is itself listed, whole).
- Entry 6 (00b, FULL, 261 lines) read. First "> # ⚠ ULM COPY"; mid L131 (blank, to check with sed); last L261 "baseline stated beside it."
- Entry 7 (00d, FULL, 222 lines) read. First "> # ⚠ ULM COPY"; mid L111 "> **A district operates on its own sincere"; last L222 "*secretly awful*, the proportion is wrong".
- Entry 8 (READER/Kunlun.md, FULL, 17 lines) read. First "# Climate Reference: Kunlun"; mid L9 "**Rebuilt:** 2026-10-21"; last L17 "_Source: BAS READER". Datasheet rows L23–L24 match it figure for figure.
- Entry 9 (Specs/Mirny subnet/Kunlun.md, FULL, 261 lines) read in one Read. First "# Kunlun"; mid L131 "| Jun | −56.9 | −79 | −63.4" (to check with sed); last L261 "- **Vosora Lashár Tanslock's connection". Datasheet quotes (L89, L150–L153, L158, L159) checked against it: all match as quoted. Post-war sections (L227–L247) are not inputs (§C.8a); the person names at L222–L223 and L258–L261 are not used. Line dispositions to be taken from entry 11.
- Entry 10 (Robot_Cold_Physiology.md, FULL, 184 lines) read. First "# ROBOT COLD PHYSIOLOGY"; mid L92 "> ***Stopping is the dangerous act.***"; last L184 "*Full research record including verbatim". Its regional name for the cold interior is read as national canon only and not used.
- Entry 11 (00.1 Step −1 contract, FULL, 660 lines) read in three consecutive Reads (1–315, 316–475, 476–660). First "# Kunlun — ULM Step −1: the input contract"; mid L330 "| L100–L103 | ADMITTED | G2 | Mean −54 °C"; last L660 "| Effective altitude (L91, L150) |". Handed row L541 = REQ-12 (network volume; "Phases 3 and 5 run thinner").
  - Working notes (entry 11): spec dispositions used here — ADMITTED L100–103, L108–109, L117–120, L139, L145, L150, L191, L201, L214; FLAGGED L5–7, L24, L25, L89, L91, L99, L104, L110–111 (design-grade), L114 (katabatic conflict, Q-11), L126–137 (derived columns design-grade; notes L132/L136 conflict), L151 (stability admitted; ranking not used), L152 (held), L153 (moisture admitted), L159, L169, L173, L179, L203, L205 (pre-war clause), L213, L215 (not used); DEMOTED L163, L207; EXCLUDED L155–162, L175, L185–195 (except L191), L222–223, L227–247, L253, L259–260. G2 present; G3 present; G4 PARTIAL; G5 PARTIAL; G6 absent; G7 deferred to Step 3; G8 present; G1 deferred. RF-12 (derived columns), RF-13 (retention basis), RF-14 (effective altitude basis), RF-22 (katabatic), RF-23 (notes column), REQ-5 (layout), REQ-8 (what cold does to robots), REQ-12 (network volume), REQ-18 (city's own power).
- Entry 12 (00_Frame.md, FULL, 770 lines) read in three consecutive Reads (1–260, 261–520, 521–770). First "# Kunlun — ULM Step 0: the frame"; mid L385 (blank, to check with sed); last L770 "*The readers' PROOF blocks are not copied here".
  - Working notes (entry 12): Band 4; extent 15 km² @10k / 21 km² @7k (by construction); Living; Act 2 inferred (Q-3); typicality property 4 (no human half: shared night, mixed ossuary have no co-resident human half); AS-3 prohibition physical first; AS-4 siligel by shipment; AS-5 a chamber installed; AS-6 power: supply must carry 148,497 through ~131 sunless days at −54 °C, source not assumed; RF-14 build and senses lean to local need; RF-15 what cold costs (write a robot left in the cold can die, never how or below what temperature); RF-16 the night; RF-17 siligel chain; RF-25 real-site skiway (Step 3); Q-5 hazard wording (cold binds as preparation, energy cost, threshold hazard, never a gate).
- Entry 13 (01_Inherited.md, FULL, 490 lines) read in two consecutive Reads (1–250, 251–490). First "# Kunlun — ULM Step 1: the audit of what is inherited"; mid L245 "  a founder on the Register's geography basis"; last L490 "stand in the readers' own files."
  - Working notes (entry 13): inventory rows 41–46 (climate, wind, snow deposit, polar night, monthly table limits, stability/dryness); RF-3 (all human contact outside the city), RF-5 (observing program the city's own, begun with the city), RF-6 (pull has an unwritten not-drawn side; non-specialist residents), RF-7 (seed archive deposit side only), RF-8 (outpost last in line for power); Q-2 heritage wording (people "drawn by the function"); Q-10 archive neither store nor record yet.
- Entry 14 (02_Spine.md, FULL, 762 lines): first chunk 1–250 read. First "# Kunlun — ULM Step 2: the spine". Working notes: 264 days without sunrise+sunset (72.3%); May–Aug avg −63.4, Nov–Jan avg −38.3; row 1 (what lies still is kept; ground outside is a ledger; ~180 mm w.e. a decade; cold storage costs nothing, only warmth); row 2 (air is an instrument); row 4 (year runs against the city's demand, CF-2); row 7 (site gives no warmth/power); row 8 (warmth and charge every rest); row 9 (running parts); row 10 (making a night by clock); row 11 (the deposit; drift absent); row 12 (stillness outdoors is the one thing residents may not practice, CF-3); row 13 split (astronomy first has no admitted parent need; CF-4); row 14 (every product a record or link); row 17 (continuity; lapsed catalog noticed by nobody); row 18 (relay may break the shared night, RF-13); row 19 (resident function does not hold); row 21 (papers without the practice; seam at the founding in the datasets); row 22 (inheritance kept up); rows 24–27 G7 provisional; row 29 (membership without the subnet's road); row 31 (outpost last in line); row 32 (direction: up, along, out; not down); rows 33–36 G8.
  - Chunks 251–500 and 501–762 read (three consecutive Reads in all). Mid L381 (to check with sed); last L762 "| SP-24 | **The EXEMPT mark". Handed rows: L487 = row 70 (to Phase 3: Half B base 30.2%, mandate 0.0%, free 69.8%; function as chosen work; what moves on Hwy 37; unwritten inflow; after REQ-7, REQ-8); L578 = REQ-7 (`16` §22 and `04` §3; holds back Phase 3). Working notes: CF-1 (cold free for holdings, charged to keepers); CF-2 (dark: instrument and bill); CF-3 (place rewards stillness in everything except its residents); CF-5 (site keeps things, founding kept no practice); named axis row 64 "The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost."; row 55 (past safe without anyone; present record depends on work nothing orders); silences rows 42–50 (layout, who pays, supply, dead); RF-7 (surface keeps traces); RF-8 (calm withholds wind; dark withholds sun); RF-13 (relay/observing against the shared night); RF-16 (outpost tied to the tower's years).
- Entry 15 (02.2_Step2_Amendment.md, spans 1–21 and 262–479, 21 + 218 = 239 lines) read, one Read per span. First L1 "# Kunlun — ULM Step 2 amendment (Stage B2)"; mid (120th) L360 "about 100 is about 389 either way" (to check with sed); last L479 (blank, to check with sed). Handed rows: L308 = row 158 (Phase 3 handoff replaced with §22: base 30.2% 44,809; mandated 26.2% 38,883 = half astronomy 31,106 + half ice core 7,777; free 43.6% 64,805; distinctive 69.8% 103,688; relay/archive booking, who orders the mandate as Phase 3 questions); L331 = row 169 (materials in the cold: embrittlement, lubricant failure, elastomer glass transition, seizure, coolant leaks → Phases 3 and 4); L335 = row 173 (warmed charging places as built form → Phase 3; no threshold); L391 = row 186 (Phase 3 handoff replaced, row 158); L469 = row 233 (Phase 3: §22 figures and sectors; booked/free halves; warmed charging places as built form; materials in the cold; named trades; booking and payer forms as candidates; the reserve; support tier inside the baseline). Working notes: §22 sectors astronomy 60 · ice core 15 · faith-and-pilgrimage 15 (content waits) · altitude-legacy medical and facility maintenance 10 (held, row 195); early humans of the communications-node period buried at what became Kunlun (`DR-147` item 2); burial ground a place in the city at its height, form reserved until after the DCI (`DR-149`); row 120 (cold keeps discards as freely as holdings); row 121 (city's own light/heat may wear the condition, held); row 123 (no daily upkeep window in the dark); row 125 (dry air: archive strength, static); row 129 (several nights by coordination); row 130 (the city's own leavings); row 131 (safer moving than resting on canon; shadow conditional); row 133 (residence at the instruments; engineering that stays); row 135 (record costs); row 145 (keepers' own warmth the archive's one warming hazard; tending crosses a temperature line); row 146 (CF-2 narrowed to observing by light; radio day and night; light-months build season candidate); cautions 210–225 (no human apparatus; no vivid details unless earned; no robot temperature).
- Entry 16 (03_Research.md, span 1–565): chunk 1–190 read. First "# Kunlun — ULM Step 3: Research". Working notes (every row a real-world comparable or site physics, never a Kunlun fact, none adopted; standing as each bundle gives): row 1 wind 1.5–4.2 m/s at 4 m; row 3 store laid in once a year, fails by exhaustion on a readable date; row 4 liquid stores kept warm; row 5 cogeneration, one failure takes warmth and charge together; row 9 instruments a warmth load; row 10 no access in the dark; row 11 polar night mostly twilight with a daily noon swell (shoulder weeks, not midwinter); row 12 moon up ~9–11 of each ~27 days; row 13 aurora in ~45% of night images, low to one side; row 14 unbroken visible-light dark ~32 days, near-IR ~74–88; row 15 cloud-free 83% (2017), >90% June; row 18 pressure altitude ~4,390–4,540 m; row 39 firn at 10 m ~−58 °C, no season (ONE SOURCE); coldest air at the snow; row 41 dryness a built practice for seed; row 42 instruments need heat, frost on optics (heat clears it, spoils the image), ice jams gears, frost clearing a daily task, thin air derates cooling, static; row 43 crossing into warmth costs (condensation, 8–24 h wait); row 44 inversion >70% of the time, turbulent layer ~14 m, exhaust runs low and sideways to ~1 km, soot falls within a few km, snow throws light back up, no prevailing wind direction, flat summit: protection is a ring, not a sector; row 45 radio quiet managed; row 47 removal by the supply line's return, net accumulation 22–24 mm w.e., surface density 300–310 kg/m³, ~6–8 cm snow a year, marks go under within years (UNVERIFIED), surface reworked at cm scale; row 48 ice moves ~10 cm a year, instruments on firn drift, buildings leveled; row 49 dry in amount, saturated in effect: frost outdoors, static indoors. Rows 50–76 substitute institutions (row 55 snow cave at ~−52 °C; row 56 heat-making equipment in a separate building; row 73 heated housings; row 75 re-leveling).
  - Chunk 191–380 read. Notes: row 86 pristine figures are what the dome offers before the city spends it; row 92 canon closes Hwy 37 through the deep polar night (length asked); row 98 keepers resident, mend in the dark, paying in outdoor stillness; row 102 equipment effects written for equipment only; row 105 Kunlun inverts habitation at a distance: the summit is the town (am. 107); row 136 refuse the human apparatus (quiet signs, midnight meal); cuts rows 149–165 (no aurora as spectacle, no hoar-crystal imagery, no ice fog over the city, no −82.5, no indoor-humidity figure); 3.6 candidates rows 166–178 (row 173 the falling supply store as a visible gauge; row 175 the buried ground's ledger; row 174 relay alarm as lapse signal); row 179 pressure 574–586 hPa; row 184 winter air at 1 m up to ~10 °C colder than at 2 m; row 185 density 300–310; row 186 accumulation 22–24 mm long means; row 195 wind medians 2.0–2.4 m/s; row 196 winter wind measured once, anemometers freeze; row 197 no prevailing direction; row 213 ~6–8 cm snow a year (0.6–0.8 m a decade); row 216 ρ ≈ 0.91 kg/m³.
  - Chunk 381–565 read (three consecutive Reads inside the span). Mid L283 "| 149 | The magnetic conjugate point" (to check with sed); last L565 "| REQ-14 | To the orchestrator, procedural". Handed row L459 = row 267 (Phase 3 built form, candidates only, no layout: instruments on towers/masts above the lid at a stand-off; a ring of separation; light kept indoors; upward link as infrastructure; relay distance/aiming/shielding; antenna upkeep; warmth from the plant, a separate reserve, stores kept warm; removal by the outbound line; instruments' own inflow; stores below ground; sealed dryness; earthing and bonding on ice; equipment adaptation; foundations, re-pointing, leveling, lifting; insulated heated enclosures; an acclimation space; a spares store; which instruments are winter-capable). Notes: row 223 surface keeps by burial; exhaust trace held days to a week; row 224 cost lies in access, not holding; row 227 altitude bills equipment (cooling, arcing); row 228 noon glow, moon, aurora; row 229 frost on exposed surfaces; row 233 three outside clocks; row 242 summit almost dead flat (2.7 m relief), nothing in the ground separates city from instruments; row 245 instruments' anti-frost heat degrades their own record; row 251 static a handling matter of warm rooms, ice gives no earth; row 254 lid ~14 m, sideways plumes, snow reflector, skyglow falls with distance: ring not sector, cost is everyone's; row 256 acute help in the dark overland on a closed road or not at all; row 257 crossings cost time and joint wear; Q-18 write supply form only; Q-20 write no combustion at the city; Q-22 buried cold usable as site physics, no store place/depth; Q-23 equipment effects never a robot body; Q-24 no interior humidity figure.
- Entry 17 (04_Phase_02_Composition_and_Arrival.md, span 1–402) read in two consecutive Reads inside the span (1–200, 201–402). First "# Kunlun — ULM Step 4, Phase 2"; mid L201 "creates no group exempt from the shared charging night"; last L402 "- Art. IV.2.4 (the human forfeiture not a penalty)". Handed rows: L239 = row 88 (Borrowed Form not run; "Phases 3–10 unwritten"); L305 = row 109 (§22 figures parked; downstream uses Phases 3, 4; most residents not in astronomy); L316 = T4 SHED (the sky and supply go to Phases 3 and 4); L329 = row 122 (Phase 3: any chamber as built form; the parked §22 figures).
- Sheet validation openings: every source the sheet cites for the lines used is entry 5 or entry 10, both on this list whole, so no file outside the list was opened. The rulings lines the sheet cites (L2003, L2014, L2034, L2036) were not opened.
- Positional check: `sed -n 'Np'` run on every entry's first, middle and last admitted line (and on L272 and L472 of entry 4, L21 and L262 of entry 15); `wc -l` run on entries 15–17 (641, 665, 482: the admitted spans stop short of each file's end). Corrections from the check: entry 2's middle line is L92 "aren't produced sexually. Genuine internal pleasure-receptor"; entry 5's L254 confirmed; blanks confirmed at entry 4 L533, entry 6 L131, entry 12 L385, entry 15 L21 and L479. Every PROOF field below was compared read-only against these outputs.
- MANIFEST: 17 of 17 entries read.

---

*Conventions.* Every row, in every table below, is numbered in one series from 201; questions (Q-), reserved findings (RF-) and
requests (REQ-) are each numbered from 201. "Contract", "frame", "Step 1", "spine", "am." (the Step 2 amendment), "Step 3" and "Phase 2"
name this pass's own Proposed files (entries 11–17), never inherited canon; spec lines ("spec L…") are used only as the contract's §5
disposes them. **Standing marks:** *canon* (a ratified line as dispositioned, or a ruling); *Proposed* (this pass's earlier finding);
*comparable* (Step 3's real-world or site-physics row, at its bundle's standing, never a Kunlun fact); *candidate* (written here, not
adopted); *inference* (physics reasoned here, unresearched, held). No research was run. The national tower is referred to by its role
only. No other location is named except a relation Kunlun's own lines give (the Mirny subnet; Hwy 37; the one neighbor on the highway,
unnamed while contract Q-1 is open; the airport outpost). Write rule throughout: a robot left in the cold can die; never how or below
what temperature (physiology L506–507).

## Canon opened

| # | Entry | File | Admitted span | Status |
|--:|--:|---|---|---|
| 201 | 1 | `…/Kunlun/Datasheets/Phase_3.md` | FULL, 1–29 | ✅ OPENED first (DRAFT, Tier C, citation-only; its differences below) |
| 202 | 2 | `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` | FULL, 1–183 | ✅ OPENED second; validated (rows 236–254) |
| 203 | 3 | `00_RUNBOOK.md` | 2662–2752 | ✅ OPENED |
| 204 | 4 | `03_The_Phase_Spine.md` | 82–272, 472–533 | ✅ OPENED, one Read per span; the Phase 3 MUST OPEN block before writing |
| 205 | 5 | `Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` | FULL, 1–507 | ✅ OPENED, before the cold file (spine L192–193) |
| 206 | 6 | `Disciplines/00b_General_Population_Discipline.md` | FULL, 1–261 | ✅ OPENED |
| 207 | 7 | `Disciplines/00d_Shadow_Proportion_Discipline.md` | FULL, 1–222 | ✅ OPENED |
| 208 | 8 | `Reference/Real-World/Climate Data/READER/Kunlun.md` | FULL, 1–17 | ✅ OPENED (MUST OPEN) |
| 209 | 9 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261 | ✅ OPENED (MUST OPEN), used only through contract §5; post-war sections L227–247 not inputs |
| 210 | 10 | `Robot_Biology_and_Culture/Robot_Cold_Physiology.md` | FULL, 1–184 | ✅ OPENED |
| 211 | 11 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three consecutive Reads, no line skipped |
| 212 | 12 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, three consecutive Reads |
| 213 | 13 | `…/Kunlun/01_Inherited.md` | FULL, 1–490 | ✅ OPENED, two consecutive Reads |
| 214 | 14 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED, three consecutive Reads |
| 215 | 15 | `…/Kunlun/02.2_Step2_Amendment.md` | 1–21, 262–479 | ✅ OPENED, one Read per span (its G7 tables not admitted, not read) |
| 216 | 16 | `…/Kunlun/03_Research.md` | 1–565 | ✅ OPENED, three consecutive Reads inside the span (size; Step 3 Q-45) |
| 217 | 17 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–402 | ✅ OPENED, two consecutive Reads inside the span |

The brief and the list agree on all 17 entries and every span. **Not opened:** the spec's culture and post-war lines as inputs; the
census, Register, rulings log (including the sheet's cited rows L2003, L2014, L2034, L2036), highway, airport and relationship files;
`16` §22 (it reaches this phase through am. rows 176–180); the faith research folder DS L14 names; the city's culture, robot-culture,
personality, megasheet and vision files; the symbol files; `Test_Runs/`; the memory folder; the graph output. Lines in listed files that
name other locations were read as method or national canon only; nothing about another location is carried. **Graph tool:** not used;
the hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6`.

**The phase's MUST OPEN rows** (spine L476–490):

| # | Address | Result |
|--:|---|---|
| 218 | **P Climate (READER, alias-keyed)** | ✅ **OPENED** (entry 8): the dome's weather station ~7 km from the site (L5); monthly means L15; annual −53.9 °C with no stated basis (spine RF-3); its period labels disagree (L6 against L7, L9; spine RF-4). The spec's ~−54 °C governs (contract L330) |
| 219 | **P `Specs/`** | ✅ **OPENED** (entry 9), read through the contract's line dispositions; the post-war `Status:` and the sections at L227–247 are not inputs (§C.8a); their absence is no gap |
| 220 | **P Concept art** | **OPENED AND EMPTY, a result:** the orchestrator listed the folder (brief §3): one empty placeholder file only, unchanged since 2026-07-08; DS L22 agrees ("EMPTY", checked 2026-10-23). This reader ran no command on the folder (it is not on the list). No image informs or constrains any finding below |
| 221 | **P `Davis_Geosciences_Research/`, "where applicable"** | **n/a:** the folder belongs to another location (another location: not used; DS L8) |
| 222 | **⛔ Megasheet `*_Physical_Infrastructure_Attributes.md`** | **REFUSED, conflict recorded:** the spine's MUST OPEN block names it (spine L487–488) while the standing facts withhold the megasheet folder from every run (runbook L2685–2686; brief §3). DS L12 records that the file exists; it was not opened. The phase is written without it; whatever built-form canon it holds is unknown here (REQ-202) |

**Generators used:** **G2** physical and environmental (contract L245, present) carries this phase: the climate, the air, the ground,
the sky, the lid · **G3** function (L246, present): the instruments, the archive, the relay as built and kept things; §22's labor through
am. rows 176–180 · **G5** network position (L248, PARTIAL): the one gate on Hwy 37, the road's closure, the supply's form · **G4**
founding condition (L247, PARTIAL): the inherited station plant (the seam) and the early humans' burial ground (am. row 193) · **G8**
(L251) counted once, downstream of G3: one body for every resident · **G7** none new: carried from the amendment and Step 3 at their own
standing (comparables and site physics only) · **G6** (L249) absent: **none is sited here** · **G1** (L244) deferred to Phase 10, not
opened (`DR-8`).

### Handoff sweep (the rows the orchestrator found addressed to Phase 3)

| # | File | Line | Row | How this phase takes it up |
|--:|---|---|---|---|
| 223 | Contract (11) | L541 | REQ-12: network volume, what moves on Hwy 37 and how much; holds back Phases 3 and 5 | **In part.** No volume is written (none on any admitted line). What Phase 3 can write is the supply's *form* as a candidate (a store laid in while the road is open, a reserve kept apart and warm, removal outbound; Step 3 rows 3, 50–54, 241) and what that form looks and feels like (rows 290, 331). Volume stays carried (REQ-204) |
| 224 | Spine (14) | L487 | Row 70: Half B (base 30.2%, mandate 0.0%, free 69.8%); the function as chosen work; what moves on Hwy 37; the unwritten inflow; after REQ-7, REQ-8 | **Taken up as replaced:** am. row 158 replaces it with §22 (`DR-147` item 1), used at rows 283, 319. Half B's 0.0% and 69.8% are quoted only as the national accounting. Inflow and road volume stay unwritten (row 223) |
| 225 | Spine (14) | L578 | REQ-7: `16` §22 and `04` §3; holds back Phase 3 | **In part:** met for §22 by am. row 159; `04` §3 is not on this list and stays carried |
| 226 | Am. (15) | L308 | Row 158: the Phase 3 handoff replaced with §22's figures; the relay's and archive's booking, and who orders the mandate, as Phase 3 questions | **Taken up** (rows 283, 319). The two questions stay open: no admitted line books the relay or the archive or names who orders the mandate (am. L369–371); law waits for the DCI (Q-206) |
| 227 | Am. (15) | L331 | Row 169: materials in the cold (embrittlement, lubricant failure, elastomer glass transition, seizure, coolant leaks) to Phases 3 and 4 | **Taken up** for equipment and moving parts (rows 279, 301), never for a robot's death; Phase 4 keeps the daily trade |
| 228 | Am. (15) | L335 | Row 173: warmed charging places as built form (Phase 3); no threshold, rate or temperature | **Taken up** (rows 278, 318): infrastructure, not hospitality (cold file L47); no site, layout or figure |
| 229 | Am. (15) | L391 | Row 186: the Phase 3 handoff (spine row 70) replaced by row 158 | **Taken up**, as row 226 |
| 230 | Am. (15) | L469 | Row 233: §22's figures and sectors; booked and free halves; booking and who could withdraw it; warmed charging places; materials in the cold; the named trades; booking and payer forms; the reserve; the support tier inside the baseline | **In part.** Taken up: §22 (rows 283, 319), warmed places (row 278), materials (row 279), the named trades as candidates (row 312). **Not taken up:** booking and payer forms (law; Phase 7), the reserve's size (REQ-204), the support tier: 28.6 of the 30.2 baseline points rest on terms no admitted line states (spine RF-12, am. row 177) |
| 231 | Step 3 (16) | L459 | Row 267: built form, candidates only, no layout (towers above the lid at a stand-off; a ring of separation; light kept indoors; the relay's distance and shielding; warmth from the plant; a reserve; stores kept warm; removal outbound; stores below ground; sealed dryness; earthing on ice; re-leveling; heated enclosures; an acclimation space; spares; winter-capable instruments) | **Taken up as candidates, no layout, no figure** (rows 280–281, 310, 317–318, 327); every item stays a form until a layout exists (REQ-201) |
| 232 | Phase 2 (17) | L239 | Row 88: Borrowed Form not run; no later category yet written | **Taken up:** Phase 3 meets one predicted gap, the human half of every pairing practice (Phase 2 row 89 (a)); nothing is borrowed: the city's surface holds no human-shaped thing, and the empty slot stays a result (row 314) |
| 233 | Phase 2 (17) | L305 | Row 109: §22 figures parked, downstream Phases 3 and 4; most residents not in astronomy | **Taken up** (rows 312, 319, 343): the general first impression is upkeep, not the eyepiece |
| 234 | Phase 2 (17) | L316 | T4 SHED: the sky physics and the supply go to Phases 3 and 4 | **Taken up:** the sky (noon swell, moon, aurora, bands) at rows 313, 333; the supply's form at rows 290, 331 |
| 235 | Phase 2 (17) | L329 | Row 122: any chamber in the city as built form (frame AS-5; REQ-6); the parked §22 figures | **In part:** the chamber stays PROVISIONAL (frame AS-5, Q-9); its only canon texture is national (the *Ex Machina* reference; construction "genuinely takes time", physiology L434); no site or room written (row 282). §22 at row 233 |

### Sheet validation (`Robot_Physiology_Quick_Reference.md`, as it stands on 2026-12-01; only lines used)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| 236 | L4 (general file 507 lines; cold file 184) | `wc -l` on entries 5 and 10 | **MATCHES** (507; 184) |
| 237 | L11–16 (no respiration; human-looking; skin at hands, face, ears; clothing; coats; gloves; insulation against dexterity) | the general file (header L3–4; no line given), read whole as entry 5: L9, L25–57 | **MATCHES** (condensed) |
| 238 | L18–19 (dressed or not dressed, never gated by her body) | general L47–51 | **MATCHES** in substance (the sheet's own wording of L49–50) |
| 239 | L23–24 (altitude nothing; cold a great deal) | cold L12–14 | **MATCHES** |
| 240 | L26–29 (plating; 5–10% rate; the three-way trade-off) | cold L23–37 | **MATCHES** |
| 241 | L30–32 (the death spiral; warmed shelters as infrastructure) | cold L39–51 | **MATCHES** |
| 242 | L33–36 (capacity reduction; plating; output sag) | cold L55–73 | **MATCHES** |
| 243 | L37–39 (embrittlement; lubricant failure below ~−40 °C; elastomer glass transition) | cold L77–83 | **MATCHES**; the sheet omits the source's worked example (L81) |
| 244 | L40–43 (safer moving than resting; staged movement) | cold L87–104 | **MATCHES**; the source puts the staged-movement practice under a regional heading (L99–104), read as national canon only |
| 245 | L69–71 (downtime; a shared night; leisure as sanity; the ULM writes the day's structure) | general L329–342; rulings L2003, L2034 | **MATCHES** at general L329–342. The rulings citations: **NOT CHECKABLE**, multi-city rulings row: checked by the orchestrator (L2034 so recorded by Phase 2 row 16; L2003's scope is not visible without opening it). Brief §4 items 10–12 state the same |
| 246 | L84–86 (two locations forbid humans; a safety measure) | general L379, L408 | **MATCHES** (the other location named there: not used) |
| 247 | L118–121 (personality, build, language at fabrication; build tracks local economic character) | general L420–426 | **MATCHES** |
| 248 | L143–147 (senses vary by robot and lean to place) | general L446–448 | **MATCHES** |
| 249 | L148–151 (a charging robot dreams; flight mode) | general L450–467 | **MATCHES** |
| 250 | L155–156 (processing siligel is exothermic; warmth costs siligel) | general L484–491 | **MATCHES** |
| 251 | L157–161 (cold can probably kill; write never how or below what temperature) | general L495–507 | **MATCHES** |
| 252 | L44–46 (open items; cold death settled in part) | cold L129–140; general L495–507 | **MATCHES** |
| 253 | L174–177 (charge is electric charge from the supply) | rulings L2014, L2034, L2036 | **NOT CHECKABLE**, multi-city rulings row: checked by the orchestrator. Brief §4 item 12 states the same. The sheet's L172 says the general file does not yet carry it: entry 5, read whole, confirms the lag (recorded, not corrected) |
| 254 | L179–182 (everyday life waits; no national music form) | rulings L2034 | **NOT CHECKABLE**, multi-city rulings row: checked by the orchestrator; brief §4 item 12 agrees |

### Where the datasheet (entry 1) differs from a live source (the live source governs; nothing corrected)

| # | Datasheet line | Live line | Result |
|--:|---|---|---|
| 255 | DS L8: MUST OPEN "4 of 4", the geoscience folder n/a | spine L479–488: five addresses, one "where applicable" | **MATCHES** |
| 256 | DS L12: the megasheet file "EXISTS … Re-verified to exist this turn" (undated) | withheld; not opened | **NOT CHECKABLE**; the conflict is row 222 |
| 257 | DS L14: a faith research folder flagged as the city's major research input "at Phase 6" | not on the list; faith waits (brief §4 item 12; contract RF-16) | **Not used**; recorded |
| 258 | DS L15: spec L89 quoted | spec L89; contract L319 (physical clauses admitted) | **MATCHES** as text |
| 259 | DS L16: spec L151 quoted with "when it is −68°C and perfectly calm" | contract L359 admits the stability clause only; no line I read gives a basis for −68 °C: it sits between the polar-night monthly means (−61.4 to −64.2 °C, READER L15) and the records (−72 to −77 °C, spec L129–133) | **DIFFERS in standing**; the figure is not used (Q-207) |
| 260 | DS L18: spec L150's effective altitude, no caveat | contract RF-14; Step 3 row 18: pressure altitude ~4,390–4,540 m (raw formula, row 212) | **DIFFERS in standing**; carried with the caveat, and only for equipment and visitors |
| 261 | DS L19: spec L152's satellite figure | contract L360: held; Step 3 row 162: a skin temperature in small basins, not the summit's air | **DIFFERS in standing**; not used |
| 262 | DS L20: spec L158 quoted, read as design framing | contract L366: L158 EXCLUDED | **DIFFERS in standing**; not used |
| 263 | DS L21: spec L159 with "one of the few locations in Tepenia" | contract L367: the comparison not used | **DIFFERS**; only the observatory's deep-space access is carried |
| 264 | DS L23–24: READER rows (annual −53.9; "every full year 1991–2025") | READER L6–9, L15 | **MATCHES** as text; the period is mislabeled (spine RF-4; Step 3 row 248: 2005–2025) and −53.9 has no stated basis (spine RF-3) |
| 265 | DS L22: concept art EMPTY | brief §3 (the orchestrator's listing) | **MATCHES** |

---

## 1 · A — Formalize first: the sensory and built material already present under other headings

**Axis, named before the content (runbook L2690; PROVISIONAL, Q-201): *the city is its own weather.*** Nothing on the dome moves, sounds,
fogs, glows or warms unless the city did it; and under a still lid, what the city does stays where it was done.

| # | Material already present | Where it lives (the heading it sat under) | Standing |
|--:|---|---|---|
| 266 | **The resident body, the ordinary condition first** (spine L196–198): no respiratory system, no breath (physiology L9); human-looking, realistic skin at hands, face and ears over visible synthetic structure (L27–36); clothing ordinary and near-universal, functional and fashionable; coats, gloves, layering (L38–51); heavier gloves cost fine control (L53–57) | physiology, Appearance and Clothing | canon |
| 267 | **Senses:** hearing and vibration sense wider than a human's, structurally (L187); which way, whether cold is felt as discomfort or only registered, and whether air sensing amounts to smell vary by robot and lean to what the home place needs (L446–448) | physiology, Physiology Basics; Rulings of 2026-11-15 | canon |
| 268 | **The shared night:** robots stop for overnight recharging; a city where everyone rests at once (L334–338); a charging robot dreams (L456); the city's night held by clock for ~264 days (spine rows 4, 10); several nights by coordination (am. row 129) | physiology, Downtime; spine G2 | canon; Proposed |
| 269 | **The climate record:** monthly means −34.9 °C (Jan) to −64.2 °C (Aug), ten of twelve below −40 °C; records −31.2 / −77.0 °C; winds 3–5 m/s at a wind minimum; ~15–20 mm water equivalent a year (spec L100–104, L126–137 measured columns; READER L15; spine §1.1) | spec Annual Climate; READER | canon |
| 270 | **The air:** calm, dry, exceptionally stable; "essentially devoid of moisture" (spec L89, L151, L153, admitted parts) | spec Geographic Basis; Notable Weather | canon |
| 271 | **The ground:** "snow is a deposit, not weather"; "what falls, stays"; no whiteout under a clear sky: "when visibility closes, something is actually falling" (spec L108–111, L114 admitted parts; L110–111 design-grade) | spec Precipitation regime | canon |
| 272 | **The sky:** polar night ~Apr 18 → Aug 26 (~131 days); midnight sun ~Oct 17 → Feb 26 (~133 days); ~101 days with both a sunrise and a sunset (spec L117–120; spine §1.1) | spec Annual Climate | canon |
| 273 | **Site physics, researched:** a surface inversion over 70% of the time and a turbulent layer ~14 m deep; plumes run low and sideways; snow throws light back up; no prevailing wind direction (Step 3 rows 44, 187, 197); the summit almost dead flat, 2.7 m of relief (row 242); the coldest air lies at the snow, at 1 m up to ~10 °C colder than at 2 m in winter (rows 39, 184); firn at 10 m ~−58 °C with no season (row 39, ONE SOURCE); noon twilight swell, a lunar month, aurora low to one side (rows 11–13); ~32 days of unbroken visible-light dark (row 14) | Step 3, 3.1 and 3.6 | comparable (site physics) |
| 274 | **The surface over time:** ~6–8 cm of snow a year, ~0.6–0.8 m a decade (row 213, computed); density 300–310 kg/m³ (row 185); reworked at centimeter scale; marks go under within years (row 47, UNVERIFIED); the ice moves ~10 cm a year; buildings on firn are leveled for good; instruments drift in pointing (row 48) | Step 3 rows 47–48 | comparable |
| 275 | **The inherited plant:** settled on the station's infrastructure (spec L169); records, research, equipment and techniques taken up as the city's own (Step 1 row 27); "the plant crossed, not the practice" (am. row 138) | spec Founding; Step 1; am. | canon; Proposed |
| 276 | **Named places:** the observatory (L213); the ice-core drill site (L214); the seed archive, kept as a record (L5, L9); the communications infrastructure that reaches orbit (L173, L258); "Additional locations: TBD" (L216), the pass's own null | spec Notable Locations; Economy | canon |
| 277 | **The town is the summit** (Step 3 row 105; am. row 107): habitation and instruments stand on one flat top, not at a distance | Step 3, 3.4 | Proposed |
| 278 | **Warmed charging places** as infrastructure, not hospitality: let a robot's charge fall too far in deep cold and she cannot recover on her own (cold file L39–51; am. row 173) | cold file §1 | canon (built form, no site) |
| 279 | **Equipment in the cold:** embrittlement (a knock that dents at −10 °C cracks at −50 °C), lubricants near-solid below ~−40 °C, seals lose flexibility and coolant leaks (cold L77–83); frost on optics, ice in gears, some instruments stop in winter, frost clearing a daily task (Step 3 row 42); a cost at every crossing into warmth (row 43) | cold file §3; Step 3 | canon; comparable |
| 280 | **The lid's consequence:** what the city emits stays in the layer its instruments look through; protection is by distance, height above the lid or at the source, a ring, not a sector (Step 3 rows 44, 254) | Step 3 | comparable; Proposed |
| 281 | **Built-form candidates** handed by Step 3 row 267 (row 231 above) | Step 3 HANDED FORWARD | candidate |
| 282 | **A fabrication chamber,** PROVISIONAL (frame AS-5; physiology L432): the national visual reference is *Ex Machina*'s synthesis sequence; construction "genuinely takes time" (L434) | physiology Notes | provisional |
| 283 | **Labor, §22** [DoI derivation] (am. rows 176–180): baseline 30.2% (44,809); booked half of astronomy and half of ice-core science 26.2% (38,883); free 43.6% (64,805); within the distinctive tier, astronomy 60, ice-core 15, a faith-and-pilgrimage sector 15 (content waits), an altitude-legacy medical and facility maintenance sector 10 (held, am. row 195) | am. labor figure | Proposed, on flat national working values |
| 284 | **The burial ground of the early humans:** a place in the city at its height; site, extent, layout, marking and form reserved until the DCI is fully complete (`DR-147` item 2, `DR-148`, `DR-149` via am. rows 187, 193) | am. early humans | canon (place only) |
| 285 | **The one gate:** every written route in runs along Hwy 37 through the one neighbor (spine row 32; Phase 2 row 75); canon closes the road through the deep polar night, its length asked (Step 3 row 92); air access a summer act at most (row 239) | spine; Step 3; Phase 2 | Proposed; provisional |

**Absent, and explained** (spine L148–152): no admitted line describes any building's form, material, height or color; no layout exists
(contract REQ-5); the concept art is empty (row 220); the megasheet is withheld (row 222). So **architecture in the ordinary sense is
absent here for a stated reason, not covered in substance:** this phase writes texture from physics, function and canon, and every
built form stays a candidate (REQ-201).

---

## 2 · B — The four sensory sub-fields, separately (the city at its height)

*Robots are the whole living population, dressed, sheltered and mobile (row 266). Humans at the height: **none is sited here** (no living
human may be present, physiology L379); for the early humans of the period before the founding, canon gives only that the altitude was
their defining constraint and that many died (am. rows 188, 191); no sensory content is written for them (`DR-16`).*

### 2.1 Sound

| # | Finding | Grounds | Standing | Expression |
|--:|---|---|---|---|
| 286 | **No weather in the sound.** Winds of 3–5 m/s (spine), medians of 2.0–2.4 m/s in the measured months (Step 3 row 195), no prevailing direction (row 197), no drifting snow (L114). The standing note of the outdoors is not wind: **any sound outside was made by the city or by someone in it** | spec L103, L114; Step 3 rows 195–197 | canon; comparable | heard |
| 287 | **The residents make no breath and no cough.** What is heard of a robot outdoors is her movement; and because a robot in the cold is safer moving than resting (cold L87–97), the street sounds of passage, not of loitering | physiology L9; cold L87–104 | canon | heard |
| 288 | **The city's machines are the outdoor sound, but their kind is unwritten.** Warmth and charge come from one supply (Step 3 row 5, form only); no combustion is written at the city (Step 3 Q-20); the plant's technology is unwritten (spine REQ-5), so its sound is too. Running parts in the cold are a named concern: seizure is a real failure mode (cold L82) | Step 3 rows 5, 42; cold L82 | comparable; canon | heard (unsized) |
| 289 | **The made night is heard.** The whole city stops to charge together (physiology L336–338), at a time set by clock, not sky (spine row 10): a city-wide quieting by agreement; exceptions by trade, conditional (the relay, spine row 18; the observing night, spine RF-13) | physiology L334–338; spine rows 10, 18 | canon; Proposed | heard, done |
| 290 | **The store's season is heard.** Bulk arrives in the open season and is drawn down through the dark (Step 3 rows 3, 240): arrivals and haulage in the light months, none in the dark | Step 3 rows 3, 240 | comparable; provisional | heard |
| 291 | **Static indoors.** Dry, warmed interiors build static; ice gives no earth (Step 3 rows 49, 251): a snap at a handle or a tool, a handling matter of the warm rooms | Step 3 rows 49, 251 | comparable | heard, handled |
| 292 | **Candidate: what a resident hears that no human here could.** Robots hear and feel vibration across a wider range (L187); which way leans to local need (L448). Upkeep is the commonest work (row 312) and a seizing bearing is a failure to catch early (cold L82): a lean toward low frequencies and vibration is this place's candidate (RF-203; Phase 9) | physiology L187, L448; cold L82 | candidate | heard |
| 293 | **Inference, held: the lid carries sound.** Under a surface inversion, sound bends back toward the ground, and thin air carries it more weakly; whether a still night here carries footfall or machinery far is unresearched (RF-201) | Step 3 rows 44, 179 (physics only) | inference | — |

### 2.2 Smell

| # | Finding | Grounds | Standing | Expression |
|--:|---|---|---|---|
| 294 | **Smell is a register some residents have and others do not.** No respiratory system (L9); internal air handling for thermal regulation and sensory input (L297); whether air sensing amounts to smell varies by robot (L448). Which way this city's robots lean is its own finding, from its own needs (RF-203) | physiology L9, L297, L448 | canon | — |
| 295 | **The outdoor air carries almost nothing.** It is "essentially devoid of moisture" (L153) and every monthly mean is below −34 °C; there is no soil and no plant on the dome. *Inference:* little is volatile at these temperatures | spec L153; READER L15 | canon; inference | sensed (absence) |
| 296 | **What there is, the city made, and it stays near its source.** Plumes lie low and sideways under the lid (Step 3 row 44, ONE SOURCE); an exhaust trace stays in the snowpack days to a week (row 223). *What* the city emits is unwritten: no combustion is written (Step 3 Q-20), and whether the city releases water vapor is asked (Step 3 REQ-4) | Step 3 rows 44, 223; Q-20 | comparable; conditional | sensed (conditional) |
| 297 | **Indoors, the smell waits.** Coolant, robot vapor products and the drinking scene are national institutions whose local placement is the cultural synthesis's (frame RF-7; `DR-140`); no interior smell is written | physiology L273–325; brief §4 item 12 | deferred by ruling | — |
| 298 | **The thinnest sub-field, and why:** physics empties the outdoors, and rulings defer the indoors. A null with its reason (spine L148–152) | — | result | — |

### 2.3 Feel

| # | Finding | Grounds | Standing | Expression |
|--:|---|---|---|---|
| 299 | **The cold drains, then stiffens.** Outdoors a resident's capacity shrinks while she is cold and returns when warm; recharging is safe only warm; peak output sags even with charge left: "a cold robot cannot lift, sprint or strike as hard" (cold L55–73); joints stiffen as lubricant thickens (L82). Whether she feels it as discomfort or only registers it varies (L448). **The place is felt as a reserve running down** | cold L55–83; physiology L448 | canon | felt, done |
| 300 | **A still cold, felt from the ground up.** No wind, so no wind-driven chill; the cold is the air's own and steady. The coldest air lies at the snow (Step 3 row 39), in winter up to ~10 °C colder at 1 m than at 2 m (row 184): feet and lower legs pass through the coldest stratum; equipment at ground level sits colder than equipment on a mast | spec L103; Step 3 rows 39, 184 | canon; comparable | felt, handled |
| 301 | **The place is felt as one you keep moving through.** Stopping is the dangerous act (cold L92–97): outdoors is crossed, not stayed in (spine §6); stillness outside is paid for privately (spine row 12, CF-3, on canon per am. row 131) | cold L87–104; spine row 12 | canon; Proposed | done |
| 302 | **The glove trade, everywhere fine work is outdoors.** Insulation against dexterity is a gradient (physiology L53–57): tending instruments, the drill site and running parts costs warmth or precision | physiology L53–57 | canon | handled |
| 303 | **The crossing is the felt edge of the city.** Frost forms on what is carried between warm and cold; equipment brought in from the cold waits out condensation (real stores: 8–24 h); seals and joints wear at each crossing; static in the warm rooms (Step 3 rows 43, 49, 257). **For equipment and carried things only; nothing here is written for a robot's body** (Step 3 Q-23) | Step 3 rows 43, 49, 257 | comparable | handled, done |
| 304 | **Dry in amount, saturated in effect:** frost on exposed surfaces outdoors, static indoors (Step 3 rows 49, 229) | Step 3 rows 49, 229 | comparable (saturation ONE SOURCE) | seen, felt |
| 305 | **The ground underfoot:** flat (2.7 m of relief), dense surface snow (300–310 kg/m³), reworked only at centimeter scale, no drift and no sastrugi shown at the summit (Step 3 rows 185, 242; RF-7 of Step 3); the ice moves ~10 cm a year, so floors on firn are re-leveled and instruments re-pointed (rows 48, 75) | Step 3 rows 47–48, 75, 185, 242 | comparable | felt, done |
| 306 | **Altitude is not felt by a resident;** it bills equipment instead (cooling derated, clearance against arcing; Step 3 row 227) | physiology L379; cold L12–13; Step 3 row 227 | canon; comparable | — |
| 307 | **Warmth shared is warmth spent.** Processing siligel releases heat, so keeping oneself or someone else warm burns more of it (physiology L489–491) | physiology L484–491 | canon | felt, done (Phase 4) |
| 308 | **Humans:** none living; no human comfort, oxygen or acclimation apparatus belongs to the city (am. row 210) | physiology L379; am. row 210 | canon | — |

### 2.4 First impressions (general population first, `00b` L248–249)

| # | Finding | Grounds | Standing | Expression |
|--:|---|---|---|---|
| 309 | **Who has a first impression here at all:** a robot arriving by Hwy 37 through the one neighbor, most likely in the open season (Phase 2 rows 67, 112, provisional); or a robot made here, whose first impression is an interior and the city's clock, not the sky (Phase 2 row 68; provisional on AS-5) | Phase 2 rows 67–68, 112 | provisional | entered |
| 310 | **What the newcomer by road sees, in the light months:** sun around the clock (Nov–Jan), means −35 to −44 °C; a flat white top with nothing in the ground to set the town apart from its instruments (row 277; Step 3 row 242); nothing drifted against a wall, things sunk a little level into the snow instead (rows 271, 274); *candidate:* instruments on masts above the lid at a stand-off, a ring of separation (Step 3 row 267) | spec L117–120; READER L15; Step 3 rows 242, 267 | canon; comparable; candidate | seen |
| 311 | **Whom she sees:** robots only, dressed for the cold, moving rather than standing, with no breath showing in the cold air (physiology L9, L40–45; cold L87–97); no human body anywhere (Phase 2 row 112) | physiology L9, L379 | canon | seen |
| 312 | **What they are doing: upkeep, not the eyepiece** (`00b`: the headline institution is not the general answer). On §22, ~58 of every 100 residents are not in astronomy (Phase 2 row 109); the baseline 30.2% keeps the city running. *Candidates for the visible named trades:* clearing what lands, re-leveling and lifting, frost clearing, tending running parts and antennas (Step 3 rows 42, 47–48, 75; spine rows 9, 11) | am. rows 176–180; Phase 2 row 109; Step 3 | Proposed; candidate | seen, done |
| 313 | **What she meets if she stays into the dark:** the shoulder weeks' noon twilight swell; about a month of true dark at midwinter; the moon up ~9–11 days of every ~27; aurora low to one side of the sky in about 45% of night images (Step 3 rows 11–14). *Cut, not written:* aurora as spectacle (Step 3 row 149) | Step 3 rows 11–14, 149 | comparable | seen |
| 314 | **What is absent at first sight:** wind, drift, a horizon feature, a human. The human half of every national pairing practice has no co-present form (Phase 2 row 89 (a)); nothing is borrowed to fill it. The burial ground is the one human trace, its form reserved (row 284) | Phase 2 rows 89, 112; am. row 193 | result | seen (absence) |
| 315 | **The observatory's own first impression is scoped, not general** (`00b` L172–174): the deep-space sky (spec L159, L213) is a keeper's impression, not a newcomer's; she arrives in the light | spec L159, L213 | canon | — |
| 316 | **Humans:** a human's first impression of the city cannot be had; a mixed party parts before the city (Phase 2 Q-22); where is not written | physiology L379; Phase 2 row 112 | canon | hooked |

---

## 3 · C — The public/institutional split

| # | Register | Finding | Grounds | Standing |
|--:|---|---|---|---|
| 317 | **Street level (public)** | Warmth-seeking: every rest must be taken warm (spine row 8); warmed charging places are infrastructure (row 278); the outdoors is crossed (row 301); the street is dark and quiet in the polar night if the city keeps its light in for the instruments (candidate, Step 3 rows 44, 267) | spine row 8; cold L46–51; Step 3 | canon; candidate |
| 318 | **Inside the institutions** | Kept at the cold, on purpose: the archive's keeping is done by the cold, and the keepers' own warmth is its one warming hazard; tending crosses a temperature line (am. row 145); ice cores want −50 °C (Step 3 row 39, VERIFIED); a store below the surface would sit at ~−58 °C with no season (ONE SOURCE; no place or depth written, Step 3 Q-22). The observatory keeps its optical path at ambient, because the heat that clears frost spoils the image, while its electronics need heat to work (Step 3 rows 42, 73, 245): cold rooms with small warmed boxes. The relay keeps a thin channel always on (Step 3 row 32) | am. row 145; Step 3 rows 32, 39, 42, 245 | Proposed; comparable |
| 319 | **The split, named: warm public, cold institutions.** The usual split inverts: **the keepers put on their coats to go *in* to work.** Who is inside: §22 books half of astronomy and half of ice-core science as national need (38,883); no admitted line books the relay or the archive (am. L369); the baseline upkeep (44,809) works mostly on the public side (rows 283, 312) | am. rows 145, 176–180 | Proposed (candidate where it rests on Step 3) |
| 320 | **Second-order (candidate):** the crossing cost (row 303) concentrates on the institutional trades: each trip into the cold rooms and back is a crossing, so the keepers pay in time and wear what the street does not (Step 3 rows 43, 257) | Step 3 rows 43, 257 | candidate |
| 321 | **Not split here:** the faith-and-pilgrimage sector (15%, content waits, `DR-140`) and the held medical-and-maintenance sector (am. row 195) are not written as interiors | am. rows 180, 195 | deferred |

---

## 4 · D — The seam

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 322 | **A visible seam in the built form: none is sited here.** No admitted line gives a boundary between founding-era build and later additions, and no crisis era is in frame (G6 absent, contract L249) | contract L249; spec L169 | result |
| 323 | **The plant crossed; the practice did not.** Whatever station plant stands is older than the city (spec L169; am. row 138), but no line places it or says what it looks like | spec L169; am. row 138 | canon (unsited) |
| 324 | **Candidate: a seam would be vertical.** The surface keeps by burial in order (~6–8 cm a year; Step 3 rows 47, 223); structures on firn are leveled for good or lifted (rows 48, 75). So age here would show as depth or as a lifting history, not as a line along a street (RF-204) | Step 3 rows 47–48, 75, 213 | candidate (inference) |
| 325 | **The seam the pass already has lies in the record, not the walls:** sharp where the work has no test, soft where the sky referees, perhaps one per layer (spine row 21; am. row 139; Step 3 rows 26, 237) | spine row 21; Step 3 row 26 | Proposed |
| 326 | **A seam in time, held as a place:** the early humans' burial ground predates the founding (the node period, `DR-148` item 3) and stands in the city at its height (am. row 193); its form reserved | am. rows 187, 193 | canon (place only) |

---

## 5 · E — Seasonal variance: the worst point, and whether it is the same place

| # | Finding | Grounds | Standing |
|--:|---|---|---|
| 327 | **The worst point:** the polar night's whole months, May–August, average −63.4 °C; August's mean is the coldest, −64.2 °C; the record low, −77.0 °C, fell in June (spine §1.1; spec L131). Canon closes the road through the deep dark (Step 3 row 92, its length asked); no air access in the dark (row 10) | spine §1.1; Step 3 rows 10, 92 | canon; provisional |
| 328 | **The worst point is not an event; it is a level falling.** No storm season exists to mark it (calm all year; winter wind measured once, Step 3 row 196). What marks it is the store drawn down from what was laid in, at its lowest at the dark's end, beside the last of the observing (Step 3 rows 3, 246); a stored supply fails by exhaustion, late, on a date anyone could read (row 3) | Step 3 rows 3, 196, 246 | comparable; provisional |
| 329 | **The same air, the same ground, a different sky.** Stillness, dryness and the deposit do not change with the season (rows 269–271); the light does: 24 h sun in the light months, the noon swell in the shoulder weeks, about a month of true dark at midwinter in the coldest, clearest weeks (Step 3 row 14), the moon and aurora | Step 3 rows 11–14 | canon; comparable |
| 330 | **A closed company.** Through the dark the population is the one present when the road closed, plus any robot made here (Phase 2 rows 67, 113, provisional); no arrival is heard (row 290) | Phase 2 rows 67, 113 | provisional |
| 331 | **The light months are the working season:** arrivals by road; heavy upkeep and a build season in the least cold (candidate, am. row 146); solar work at the instruments (Step 3 row 14); the made night still kept, since there is no sunset (row 268) | am. row 146; Step 3 row 14 | candidate |
| 332 | **Is it the same place? Yes, sealed.** Its sound and the feel of its air do not change; its light and its flow do. The worst point is the same city with the door shut and a gauge falling, at the time its sky is best | rows 327–331 | Proposed |

---

## 6 · F — Retroactive Mechanism

| # | Part | Finding | Grounds | Standing |
|--:|---|---|---|---|
| 333 | **Established, unexplained** | The air is "still, cold, and dry in a way that produces extraordinary astronomical seeing conditions" (spec L151, admitted clause), and "when visibility closes, something is actually falling" (L114). Canon states that still, cold and clear arrive together; it does not say why | spec L114, L151 | canon |
| 334 | **The physical system that produces exactly that** | Under a clear sky with almost no wind, the snow loses heat to the sky and chills the air above it; nothing mixes it, so the coldest, densest air pools at the surface under a lid, with smooth, stable air above it. The bundles give the lid (an inversion over 70% of the time; a ~14 m turbulent layer) and the coldest air at the snow (Step 3 rows 39, 44, 184); the radiative cause is reasoned here (inference) | Step 3 rows 39, 44, 184, 187 | comparable; inference |
| 335 | **Second order, for free** | **The lid holds whatever the city releases at ground level, its warmth, light thrown up off the snow, plumes and any vapor, in the very layer its instruments look through** (Step 3 row 44 chain). So the property that makes the dome an observatory makes **the city its own weather**: on its best nights the only thing changing the air above it is itself | Step 3 rows 44, 254 | comparable; Proposed (the axis) |
| 336 | **Third order, and the hook** | The city's surface follows from its instruments' needs: light kept in, warmth kept in, emitters at a stand-off or above the lid (candidates; their rules are Phase 7's). And the one way the city's visibility could close without anything falling would be its own vapor freezing out under the lid; Step 3 cut ice fog as an image, conditional on water vapor no admitted line releases (row 163). **Hooked:** a haze on a clear, still night would be the city's own doing (RF-205; REQ-203) | Step 3 rows 163, 267; spec L114 | candidate; conditional |

---

## 7 · Every finding pushed to an expression; the two disciplines; the failure modes

| # | Finding | Expression | Discipline / standing |
|--:|---|---|---|
| 337 | No weather sound; no breath (rows 286–287) | **Heard:** a still outdoors in which every sound has a maker; **seen:** no breath shows in the cold | general population: every resident |
| 338 | The made night (row 289) | **Done, heard:** the city goes quiet together at a set hour, light outside or not | general population |
| 339 | The reserve running down; moving, not standing (rows 299–301) | **Done:** residents cross the outdoors at a working pace and do not linger; one who stands still to look up pays privately (spine CF-3) | general population; the shadow is the spine's, unchanged |
| 340 | The crossing (row 303) | **Handled:** frost on a tool brought in; a part left to wait before use; a snap of static at a door | equipment only |
| 341 | Warm public, cold institutions (row 319) | **Entered:** a keeper dresses to go *in*; the cold rooms with small warmed boxes | scoped to the institutional trades (`00b` L172–174) |
| 342 | The worst point as a level falling (row 328) | **Seen, hooked:** a store drawn down that anyone can read; the road shut | provisional |
| 343 | Upkeep as the commonest sight (row 312) | **Seen:** clearing, re-leveling, frost clearing, tending running parts | `00b` arithmetic: ~58 in 100 not in astronomy (Phase 2 row 109) |
| 344 | The city as its own weather (rows 335–336) | **Hooked:** a haze with no snowfall is the city's fault; a light left burning near the instruments is noticed | candidate |
| 345 | **Shadow candidate (`00d`), one only:** the dark, quiet public outdoors of the polar night is a byproduct of keeping light and warmth in for the instruments. *Unintended* (the rule, if any, serves the record); *unnoticed* (residents read it as the place's calm); *discoverable* (ask why the streets are dark when the sky needs only the sky dark). No villain; the surface stays true: warm, working interiors and an unbroken record | candidate; conditional on the light-keeping practice (Phase 7) (RF-206) | proportion: a narrow edge, not the operating system |
| 346 | **Failure mode 1, checked:** the observatory's texture is not the general answer (rows 312, 315) | — | `00b` |
| 347 | **Failure mode 2, checked: texture the physical constraint does not support, refused:** wind noise, blizzards, drift, a whiteout under a clear sky, sastrugi at the summit, ice fog as an image, aurora as spectacle, hoar-crystal imagery, breath plumes, combustion smell, any human comfort apparatus, any robot temperature, rate or threshold (spec L103, L114; Step 3 rows 149–165; am. rows 210–214) | — | refused |

**T4 - SHED:** the per-nation rows and the composition's tiers, the arrival modes, the language tier, the founders, the treaty articles, the seed archive's reason, the relay's form and bands, the supply's fuel, technology and quantity, the observatory's findings, the labor figure beyond who is seen working where, faith, dishes, music, dress styles and the drinking scene, and the geomagnetic and orbital geometry.

## T3 position coverage

| # | Position | The row of this phase that covers it |
|--:|---|---|
| 348 | the Child | row 309 (a robot made here: her first impression is an interior and the city's clock) |
| 349 | the Lover, as a position | row 314 (no human body; a human partner's absence has no co-present form) |
| 350 | the Parent | |
| 351 | the Ruler | |
| 352 | the Elder | |
| 353 | the Mentor | row 292 (candidate: hearing a seizing part, learned at the upkeep work) |
| 354 | the Passer-Through | rows 309–310 (the newcomer by road, in the light months) |
| 355 | the Neighbor | row 309 (the one way in runs through the one neighbor on the highway) |
| 356 | the Lover faculty | row 339 (the one who stands still outside to look up, and pays) |

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 357 | **Phase 4** | The reserve running down outdoors; moving, not lingering; the glove trade at every fine task; the crossing's cost in time and wear; warmth shared is warmth spent; the made night heard; upkeep as the commonest day (clearing, re-leveling, frost clearing, running parts); the closed company of the dark and the store falling; the keepers' trips into cold rooms | rows 287, 289, 299–303, 307, 312, 320, 328, 330 |
| 358 | **Phase 5** | First impressions for the visitor: robots only, by Hwy 37 through the one neighbor, in the light; a flat white top, nothing drifted, no breath, no human; the mixed party parting before the city; the road shut in the dark | rows 309–316, 327 |
| 359 | **Phase 6** | The burial ground as a place the city holds, form reserved; the seam that lies in the record; age as depth (candidate) | rows 284, 324–326 |
| 360 | **Phase 7** | Forms only, law waiting for the DCI: whether light and warmth are kept in near the instruments, and who decides; emitters at a stand-off; the made night's hour; who reads the store | rows 317, 336, 345 |
| 361 | **Phase 9** | Senses leaning to this place's needs (vibration, low frequencies; whether air sensing is smell), as a tendency only | rows 292, 294; RF-203 |
| 362 | **Phase 10** | Places nameable once seen: the observatory, the drill site, the archive, the relay's infrastructure, the warmed charging places, the cold rooms, the burial ground (form reserved); no layout yet; no person names | rows 276, 278, 284, 318 |
| 363 | **Step 5** | Check this phase's surface against the city's own culture material and the withheld prior extrapolation, last, as a check only | all |
| 364 | **After the run** | DS L16's −68 °C and DS L18–21's standings (rows 259–263); READER's period label (row 264) | rows 259–264 |

## Questions for the developer (Q), each recommended answer PROVISIONAL

| Q | Question | Recommended answer (PROVISIONAL) |
|--:|---|---|
| Q-201 | **The axis wording:** "the city is its own weather"? | Adopt it: it rests on canon (calm, "what falls, stays", L103, L114, L151) and Step 3's lid; it names no supplier, payer or layout; delete every other place's name and it stands |
| Q-202 | May this phase name a sensory lean for the city's robots (vibration, low frequencies) from its upkeep need? | Write it as a candidate tendency only and hand it to Phase 9 (frame RF-14; Phase 2 RF-9); never an identity marker |
| Q-203 | Is the built seam "none is sited here", with a vertical seam held as a candidate? | Yes; no admitted line gives a boundary; the burial-order reading stays a candidate until a layout exists |
| Q-204 | The concept-art folder is empty: should the developer's own images or notes be added before Phase 10 names places? | Yes, if any exist; until then every built form stays a candidate |
| Q-205 | The megasheet's physical-infrastructure file exists and is withheld: should its built facts reach a later list, after the culture material is read? | Read it last, as a check, at Step 5 with the other withheld material; never as an input here |
| Q-206 | The relay's and the archive's booking, and who orders §22's mandate (am. row 158's Phase 3 questions) | Unanswerable in Phase 3: no admitted line; law waits for the DCI; carry to Phase 7 |
| Q-207 | DS L16 carries spec L151's "−68°C": keep it? | Not as a figure: no basis is stated; the measured means and records govern |

## Reserved findings (RF): found, not adopted

| RF | Finding | Would decide |
|--:|---|---|
| RF-201 | **The lid and thin air in the sound field:** under an inversion, sound bends back toward the ground; at ~574–586 hPa it is carried more weakly (inference, no bundle row) | whether a still night carries the city's sounds far |
| RF-202 | **Footfall on cold dense snow** (300–310 kg/m³ at −35 to −64 °C) may squeak or crunch; unresearched | the street's commonest sound |
| RF-203 | **Senses lean to the place's needs:** vibration and low frequencies for the upkeep trades; whether air sensing amounts to smell here | the residents' sensory tendency (Phase 9) |
| RF-204 | **Age as depth:** the oldest build lower or lifted, by burial order | where the seam is, if any |
| RF-205 | **The city's own haze:** vapor freezing out under the lid would be the only way visibility closes without anything falling (conditional on Step 3 REQ-4) | a hook, and a rule for Phase 7 |
| RF-206 | **The dark public outdoors** as a byproduct of keeping light in for the instruments (row 345) | the shadow's form, if the practice is written |

## Requests (REQ)

| REQ | Request | Holds back | Sensitivity |
|--:|---|---|---|
| REQ-201 | A physical layout (contract REQ-5; spine REQ-11; Step 3 REQ-2): where the warm interiors, the cold rooms, the instruments, the drill site, the archive and the burial ground sit, and how far apart | every built form here; rows 310, 317–320, 324 | high |
| REQ-202 | The withheld megasheet's physical-infrastructure facts, at Step 5 as a check (row 222) | built form | moderate |
| REQ-203 | Whether the city releases water vapor, and the air of a warmed interior (Step 3 REQ-4) | rows 296, 336; RF-205 | moderate |
| REQ-204 | The supply's form, technology and reserve, and road volume (contract REQ-12; spine REQ-5; Step 3 REQ-5) | the sound and smell of the plant (rows 288, 296); the store's look (row 328) | high |
| REQ-205 | Canon on any building's form or material (no admitted line gives one) | the city's look | moderate |

---

**Note on the PROOF blocks.** They follow in list order. Entry 8's block is followed by an EXEMPT line (standing line 5: its last line
carries a place-derived name); that block is not the last, so nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_3.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Phase 3 (Surface & Texture)
LMID: | Altitude/environment texture, stated directly | *"Dome A is one of the best sites on Earth for optical astronomy (the air is calm, dry, and exceptionally stable), for ice core drilling (the ice sheet here is among the oldest and deepest on the continent), and for the study of conditions at the extreme edge of Earth's habitability."* | `Specs/Kunlun.md` L89 |
LLAST: quotes above are raw material for that work, not a substitute for it.
QUOTE: EMPTY — `.gitkeep` only, 1 file(s) total

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md
LRANGE: FULL
LINES: 183
L1: # Tier U Reference — Robot Physiology & Cultural Practices
LMID: aren't produced sexually. Genuine internal pleasure-receptor network, not purely symbolic. Courtship customs
LLAST: - ⏸️ **Not decided (research):** robot sustenance at cities that do not process siligel (`DEC-616`).
QUOTE: **Processing siligel is exothermic, so warmth costs siligel.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2662-2752
LINES: 91
L1: # Step 4 — Write the phases
LMID: > | | |
LLAST: > to go check whether it was correctly refused or simply missed. **A pass may not proceed to Step 5 with a
QUOTE: - **Push every finding to a physical or behavioral expression.** The violation is usually the gameplay.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 82-272,472-533
LINES: 253
L1: # 0. Why eleven, and why these
LMID: | Phase | Check against — by CLASS |
LLAST: 
QUOTE: **Failure modes.** Writing the sensory profile of the location's *headline institution* as the general answer.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md
LRANGE: FULL
LINES: 507
L1: # Robot Physiology and Cultural Practices
LMID: > actually be, worked from what a robot is physically made of, with published sources.
LLAST: > write that a robot left in the cold **can** die, never how or below what temperature.
QUOTE: Humans are kept out of these locations the way people keep each other out of a minefield, not the way a closed club keeps people out.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00b_General_Population_Discipline.md
LRANGE: FULL
LINES: 261
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: 
LLAST: baseline stated beside it.
QUOTE: A city's most *famous* work is almost never its *biggest* work.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00d_Shadow_Proportion_Discipline.md
LRANGE: FULL
LINES: 222
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: > **A district operates on its own sincere conception of what "doing good" means and what a proper community
LLAST: *secretly awful*, the proportion is wrong — regardless of how well-sourced each individual finding is.
QUOTE: The Shadow is a **byproduct**, never the operating principle.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Climate Data/READER/Kunlun.md
LRANGE: FULL
LINES: 17
L1: # Climate Reference: Kunlun
LMID: **Rebuilt:** 2026-10-21 (this file was an 8-line "not in READER" stub; the station is in READER). Years per month in the normal: 21–21.
LLAST: _Source: BAS READER (Reference Antarctic Data for Environmental Research), https://legacy.bas.ac.uk/met/READER/aws/Dome_A.All.temperature.html — cite as Turner et al. (2004), Int. J. Climatol. 24, 191–211. Raw page archived in `to-be-integrated/climate data CURL/reader_2026-10-21/`._
QUOTE: **Annual mean temperature:** -53.9°C
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: **Regime:** **PLATEAU** — *snow is a deposit, not weather*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Robot_Biology_and_Culture/Robot_Cold_Physiology.md
LRANGE: FULL
LINES: 184
L1: # ROBOT COLD PHYSIOLOGY — what extreme cold actually costs a robot
LMID: > ***Stopping is the dangerous act.*** **Cooling means capacity collapse, stiffening joints, and — past the
LLAST: *Full research record including verbatim search strings: `…/Locations/Cities/Research_Logs/Climate_Data_Research_Log.md`, Session 8.*
QUOTE: ⭐ **This is the exact opposite of human cold survival, where you shelter, still yourself and conserve.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: **Admitted:** cold and altitude are the hazard; air movement is close to irrelevant; ~90% retention; no whiteout under a clear sky.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: The prohibition is "a genuine safety measure" (physiology L379): the altitude and cold together would kill a human, and robots are unaffected by that combination.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: FULL
LINES: 490
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID:   a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the
LLAST: stand in the readers' own files.
QUOTE: There is no whiteout under a clear sky; when visibility closes, something is actually falling

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-21,262-479
LINES: 239
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: about 100 is about 389 either way (a comparable, never transferred). *(A, B, C; all three confirmed at source in Round 3)*
LLAST: 
QUOTE: rescue as work (Phase 4) and warmed charging places as built form (Phase 3); no threshold, rate or temperature

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-565
LINES: 565
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 149 | The magnetic conjugate point in the north; a bent mast; a camera shell; the orbital rings as a named proposal (physics only); moonlit outdoor work from blogs; moon halos; aurora as spectacle; record temperatures; a 1979–80 solar run's history | Does not follow from a Kunlun line | B1 | A · B227 · C302 |
LLAST: | REQ-14 | To the orchestrator, procedural: the graph hook fired and was disregarded under `DR-145` item 2, with `DR-6`; fetch-tool copies left unopened; verbatim search strings carrying shared names kept and marked | B2 REQ-4; B3 REQ-7; B4 REQ-6; B5 REQ-2; B6 REQ-4 | low | A REQ-14 · B REQ-106, REQ-112 · C REQ-212 |
QUOTE: What the city emits stays in the layer its instruments look through.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-402
LINES: 402
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: creates no group exempt from the shared charging night; any exception is by trade (spine RF-13). **Humans:** one past arrival, ending in
LLAST: - Art. IV.2.4 (the human forfeiture not a penalty): row 71.
QUOTE: **No human body anywhere in the city; one gate, robots only.**
