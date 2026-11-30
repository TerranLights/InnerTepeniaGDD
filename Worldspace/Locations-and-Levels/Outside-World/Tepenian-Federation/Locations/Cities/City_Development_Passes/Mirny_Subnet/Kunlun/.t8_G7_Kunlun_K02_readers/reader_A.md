# Reader A — Kunlun K02, G7 profile (Step 2 amendment, Stage A)

## 0 · Reading log
- Output file created. Brief read in full. List file read: 7 entries, matching the brief's §0 item 3 exactly (paths and spans).
- Entry 1 (runbook, 2540-2568 + 2614-2624; 40 admitted lines) read, one Read per span. First "# Step 2 — Build the spine"; middle (20th, file line 2559) "   > other quarantined them. **Never report a shape…"; last (file line 2624) "it.**" (checked by sed).
- Entry 2 (generator file, 4 spans: 19 + 70 + 68 + 66 = 223 admitted lines) read, one Read per span. First "# 2. The generator stack"; middle (112th = span 3's 23rd = file line 379) "A location's function is what it is *for*…" (corrected after the sed check: a first note had taken line 380); last (file line 636) blank (checked by sed: empty line).
- Entry 3 (spine, whole) read in two Reads (the tool's page cap). wc -l = 762; the Read display showed a phantom line 763 (empty); sed confirms line 762 is the SP-24 row and the file ends with a newline. First "# Kunlun — ULM Step 2: the spine…"; middle ((762+1)//2 = 381) "     conditions their work needs.** On the cost-dominant question…"; last (762) "| SP-24 | **The EXEMPT mark on entry 10's last PROOF line**…".
- Entry 4 (unit input, whole): wc -l = 11; Read showed a phantom empty line 12. Six picks: #26, #27, #28, #30, #94, #95. First "# Research unit `Kunlun_K02`: Kunlun, candidate list…"; middle (6) "- **#26** La Rinconada, Peru (~5,100 m)…"; last (11) "- **#95** Chuño freeze-drying on the Andean altiplano…".
- Entry 5 (R1, whole) read in three Reads (1–220, 220–409, 410–609; line 220 read twice, a blank line). wc -l = 609. First "# Kunlun_K02: Inspiration place research, Round 1"; middle (305) "### A. Snapshot" (the Leadville section); last (609) "- **WebFetch calls:** 113 (including refused, failed and redirected attempts).". Note: R1 L480 carries a search string naming a real-world analog station whose name is also a Tepenian location; nothing from it is used.
- Entry 6 (R2, whole) read in three Reads (1–200, 201–370, 371–542). wc -l = 542. First "# Kunlun_K02: Inspiration place research, Round 2"; middle (271) "| 27 | Potosí jóvenes cultura urbana rock grupos…" (a search-log row; it carries a place-derived adjective, so its PROOF block takes an EXEMPT line); last (542) "- **WebFetch calls:** 126 (including refused, failed, redirected and timed-out attempts).".
- Entry 7 (rulings, 2095–2121; 27 admitted lines) read in one Read. First (2095) "## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2…"; middle (14th = 2108) "| | |"; last (2121) "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered)…".
- Positional lines checked with sed inside each admitted range (entry 1 L2559, L2624; entry 2 L379, L636; entry 3 L381, L762; entry 4 L6, L11; entry 5 L305, L609; entry 6 L271, L542; entry 7 L2108, L2121). No graph-hook notice appeared on any tool call in this session.
- All 7 entries read. Writing below.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED (two Reads, the tool's page cap) |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K02.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K02_Inspiration_Place_Research_R1.md` | FULL, 1–609 | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K02_Inspiration_Place_Research_R2.md` | FULL, 1–542 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none. **Brief and list agree** on all seven entries, paths and spans.
- **Not opened:** everything else, including the city's culture, robot-culture, personality, megasheet and vision files, the spec, the
  contract, the frame, Step 1, the symbol files, `16` §22, the slang files the rounds point to, `Test_Runs/`, the memory folder and the
  graph output. Where this file cites a spec line, a contract or frame item, or a Step 1 row, it cites it **as the spine (entry 3) carries
  it**, never from the source.
- **Exposure.** Lines that name other locations (the spine's subnet and highway lines; R1 L240 and L480, R2 L396, which name real-world
  places or stations whose names are also Tepenian location names) were read and nothing from them is carried. No real station's builder
  or operator appears in this unit's research. No graph-hook notice appeared; had one appeared, it would have been disregarded under
  `DR-145` item 2, with `DR-6`.
- **Rulings carried in from entry 7:** `DR-147` item 1 (the labor figure is `16` §22: 26.2% mandated, 43.6% free; Half B's 0.0% / 69.8%
  is the national accounting only), item 2 (early humans joined the robots at the communications site; many died, mostly of altitude
  sickness, also of a lack of supplies; buried at what became Kunlun; a monument only possible); `DR-148` (the monument held; the subject
  is the "post-mortem apparatus", by the robots' own standard; the ban on human presence is a safety measure, not a memorial or a
  punishment); `DR-149` (how these robots handle death is solved only after the DCI is fully complete). **Nothing below invents a
  mechanism, rite, layout or monument.**

**Generators used:** **G7** only, the real-world inspiration generator, as the Step −1 contract's G7 row gives it
(`00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at its L88: deferred to Step 3 in the contract and profiled there
provisionally from the official picks' names), now run on one research unit's whole pick list (`DR-138` item 2; `DR-144`; `DR-146`). G2, G3, G4, G5 and G8 are read only
as the spine states them, as the object each contribution is adjusted to.

---

## Claims tested

| Row | Place | Claim to test (entry 4, verbatim) | What the rounds found | Round and lines |
|--:|---|---|---|---|
| #26 | La Rinconada, Peru (~5,100 m) | "People live past the edge of comfortable habitation for a reason they chose (gold), and pay for it in chronic mountain sickness (K1, K9)." | **NARROWED.** The cost is real and measured (about 14% met chronic-mountain-sickness criteria, 44.1% excessive erythrocytosis, 1,594 residents). Narrowed three ways: the population rotates (median stay 3 years; most keep a home lower down); "chose" is partly a push from the poorest farming provinces; altitude is one cost among silicosis, mercury, collapse, homicide and trafficking. No resident-built body formed around the altitude itself; researchers built the altitude apparatus. Round 2 lets the verdict stand and adds the settings (fire without water, neighbors as shelter, self-rescue). | R1 L26, L44, L51, L70, L82; R2 L22, L26–28, L60 |
| #27 | Cerro de Pasco, Peru (~4,300 m) | "A high mining city where chronic mountain sickness (Monge's disease) was first described and studied (K1)." | **CONFIRMED, and widened.** Monge presented the first case in 1925 (the patient's town of origin is UNVERIFIED); the town was the base of a chain of altitude research (the 1921–22 expedition and the 1927 counter-expedition, which separated acute exposure from native adaptation); national institutes followed (1931, 1961; the 1972 site lab UNVERIFIED); the world's diagnostic cutoffs came from work there (UNVERIFIED at primary). Narrowed: the institutions were national and company bodies, not residents' own; heavy metals have displaced altitude illness as the dominant health fight. | R1 L127, L159, L164; R2 L109, L118 |
| #28 | Potosí, Bolivia (~4,090 m) | "A colonial silver city at almost exactly this elevation, sustained for centuries at the edge (K9)." | **CORRECTED.** Elevation about 4,067 m nominal (sources 4,050–4,090 m). "Sustained" was **never self-sustained**: by a forced-labor draft over a wide highland region, imported mercury, engineered high reservoirs, then tin and other ores. Continuous occupation since 1545 is real. | R1 L219, L229–230; R2 L195 |
| #30 | Leadville, Colorado, and its 1896 Ice Palace | "A high mining town that built a giant ice palace to draw winter visitors, a festival invented on purpose (K3)." | **CORRECTED, and widened.** Built on purpose after the 1893 silver crash, it **failed** as an economic device (day-trippers with packed lunches; the plan to rebuild yearly dropped). Widened: invented events became the town's answer to each bust (1949 ski joring, Boom Days, burro race; the 1983 race). R2: the repeated 250,000 visitor figure traces to a paper of 4 Jan 1896 (not a season count, by the round's own inference). | R1 L303, L314, L337; R2 L283, L313 |
| #94 | Biosphere 2, and HI-SEAS on Mauna Loa | "Sealed or simulated habitats that test whether a small group can live at the margin (K4, K6)." | **NARROWED (split).** Biosphere 2 found the **material** margin (oxygen to 14.2–14.5%, about 4,080 m equivalent; chronic hunger); HI-SEAS found the **social** margin (cohesion, boredom, loneliness over 4–12 months). Dense explicit house rules (K6) and factions or sustained conflict (K4) confirmed for both. | R1 L396, L412, L439, L443; R2 L365, L394 |
| #95 | Chuño freeze-drying (the altiplano) | "Food preserved by night frost and dry, thin air: the climate itself used as the preserver (K12)." | **CONFIRMED, and refined.** The preserver is the **combination** of hard night frost and dry daytime sun above about 3,800 m, June–July; running river water is a second preserver for the white form; the process also **detoxifies** bitter potatoes; storage claims run from two years to decades (the range is the finding). Round 2: a whole season fails when frost does not come; one community turns 48% of its harvest into it. | R1 L493, L496–499, L506; R2 L440, L446–447 |

---

## G7 by pick and quadrant

*Every contribution is a statement about Kunlun at its height (148,497 robots, Census I; ~4,093 m; mean about −54 °C; ~131 days of
polar night; still air; the observing, the relay, the archive and the ice; the outpost; Hwy 37), adjusted to Kunlun, as the spine states
those things. "(inference)" marks a step the research does not itself carry. Contributions are numbered 1 onward across all tables.*

### #26 La Rinconada (care note honored: "living at the limit" only, not the economy; entry 4 L6)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **1 · An emergency at the limit is met first by whoever is there.** When a block burned, "only the residents of Tres de Mayo organized to help" and neighbors and small hostels took in the burned-out; when water filled a gallery's only exit, about 200 trapped miners pumped and swam themselves out with no outside body named. *Adjusted:* Kunlun's own lines give it no help within reach (one road, Hwy 37, row 30; a supplier unwritten, row 44), so the first refuge for a resident whose rest fails in the cold (row 8) is the nearest warm interior that is not her own. A capacity the place has without noticing it: mutual refuge. | R2 L27, L53, L60 | Row 8: **ADDS** (the response to "what fails first"); row 44: SUPPORTS | (1) Help comes from neighbors, not services (R2 L27). (2) The outside body's absence is noticed and resented ("civil-defense bodies … were criticized for giving no visible help", R2 L27). (3) *(inference)* At Kunlun, a resident's safety in a lapse depends on who rests near her, so the city's unwritten layout (row 49, spine REQ-11) becomes a safety question. |
| **DEFICIT** | **2 · The emergency's remedy is the place's scarcest good.** Fires there burn whole blocks because "the lack of water was the main problem"; the town has no municipal water. *Adjusted:* at Kunlun the remedy for a cold failure is warmth, which is exactly the thing the site does not give (row 7) and the thing the city must account for (row 7, "warmth, not food or space"). Characteristic failure: a local failure that spreads because its remedy is the scarce good. | R2 L27; R1 L47 | Rows 7, 8: **SUPPORTS**, and **ADDS** the spread | (1) Fire burns "dozens" of homes (R2 L27). (2) The stores each home keeps because of the scarcity (gas cylinders) fed the fire (R2 L27). (3) Not carried: no admitted line says what Kunlun's "stores laid in" (row 7) are. |
| | **3 · No resident-built institution around the altitude:** *does not apply here, because* altitude costs a robot nothing (row 3, spec L91 as the spine carries it). It bears only on the early humans, who died mostly of altitude sickness (`DR-147` item 2): a pointer, not a finding (RF-2). | R1 L26, L44, L82 | Row 3: SUPPORTS (by divergence) | — |
| **STANDING COST** | **4 · Living at the limit by rotation:** *does not apply here, because* the research's reasons to rotate are bodily (chronic mountain sickness) and the cost of living there, and altitude costs a robot nothing; no admitted line gives Kunlun's residents a home elsewhere. **Divergence stated:** Kunlun is a settled limit, not a rotating one. | R1 L26, L51, L70; R2 L26 (pickers sampled: 62% keep a second home, 78.3% under two years) | Row 14 ("one life can span the whole record"): **SUPPORTS**, by divergence | Not carried. |
| | **5 · A rest-place that does not hold warmth turns the cold into a standing illness.** Corrugated-metal housing "does not insulate against the cold"; respiratory illness is recurrent; the cold season brings a state cold-weather brigade. *Adjusted:* every resident's nightly cost (row 8) depends on how well her rest-place holds warmth, so the cost is not uniform across residents. Provisional: no layout or fabric is admitted (row 49), and the cold reading is the frame's Proposed one (spine REQ-4). | R1 L43, L50, L67; R2 L26 | Row 8: **ADDS** (the cost varies by the rest-place) | (1) Uninsulated housing. (2) Recurrent respiratory illness (R1 L50). (3) An outside brigade arrives seasonally (R1 L43); not carried to Kunlun (no admitted outside response). |
| **GRUDGING TOLERANCE** | **6 · Held out by the care note:** *does not apply here, because* the research's clearest permitted-but-punished arrangement (pickers working on verbal permission, "with no responsibility taken by the miners") belongs to the economy, which the input excludes. Recorded so Stage B sees it was read and left (Q-1). | R2 L63; entry 4 L6 | Row 19: none taken | — |

### #27 Cerro de Pasco

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **7 · The limit as a natural laboratory: the place where a reference is measured.** "The altitude made the city a natural laboratory": foreign expeditions, then institutes, a lab at the site (UNVERIFIED) and the world's diagnostic cutoffs (UNVERIFIED at primary). *Adjusted:* Kunlun's still, dark, dry air is an instrument (row 2) and its records are kept series (row 14); the site's extremity is what makes it the place where a record is taken. **Restates the function: counts once with G3** (list (g)). | R1 L127, L159 | Rows 2, 14: **SUPPORTS** (one root with G3) | (1) Expeditions came for the condition. (2) Institutions were built around it (R1 L127). (3) Its measures became the world's reference (UNVERIFIED). Not carried further. |
| **DEFICIT** | **8 · What is unlivable for one population is the native condition of another: acute exposure is not adaptation.** The 1921–22 expedition concluded that high-altitude dwellers had restricted capacity; the 1927 counter-expedition distinguished "acute exposure from native adaptation". *Adjusted:* the human exclusion (rows 5, 58) is a fact about a human body at the site, not about the site's livability for its residents (row 3). This is the real-world shape of the re-reading `DR-147` orders: CF-7 as **two objects**, the early humans (for whom altitude was the defining constraint, and of which many died) and the robots (unaffected). | R1 L127 (SOURCED via the 2020 review) | CF-7: **SUPPORTS** the two-object re-reading; row 5: **NARROWS** ("no survivable presence for a human" is the human's limit); row 58: SUPPORTS | (1) Outsiders measured the residents by their own acute exposure. (2) The residents' own scientists corrected it (R1 L127). (3) *(inference)* A human reading of Kunlun by a human body's limit misreads the city: a Relations matter (HF-6). |
| | **9 · The resource consumes the ground the city stands on:** *does not apply here, because* Kunlun's chief resource is a condition, not a material, and using it does not use it up (row 2). **Divergence stated.** | R1 L135, L160 | Row 2: **SUPPORTS**, by divergence | — |
| **STANDING COST** | **10 · A basic supply bought from outside, at a multiple of its price, for generations.** Water trucked at 25 times the city price, about six hours a week in one neighborhood; most homes almost unheated; safe piped water reaching 64,000 residents "for the first time" only from 2025. *Adjusted:* Kunlun's warmth and charge come from beyond its site or from stores (row 7) and its supplier is unwritten (row 44): on this case a city can persist for generations with its basic supply as a standing, outside-bought cost. | R1 L143; R2 L112 | Rows 8, 44: **SUPPORTS** | (1) Supply trucked. (2) Residents ration. (3) Many leave for lower cities (R1 L166; R2 L123); not carried (no admitted line on leaving, spine SP-11). |
| | **11 · A need declared with no payer stays unmet.** The relocation law declared a public necessity, "passed unanimously, but named no payer"; never implemented. *Adjusted:* where a cost has no named payer (rows 43, 44), it persists unpaid. | R1 L165 | Rows 43, 44: **SUPPORTS** | (1) The law passes. (2) The study stalls; nothing is built (R1 L165). (3) A repeal is proposed (UNVERIFIED). Not carried. |
| **GRUDGING TOLERANCE** | **12 · Living beside the hazard as everyday life** (children's football beside the pit; water settled with bleach): *does not apply here, because* no admitted Kunlun line names a contaminant or a consuming pit. The shape (a hazard folded into routine) is already row 12's. | R1 L164, L167 | — | — |
| | *Pointers only:* feast sponsorship and reciprocity (R2 L141, L143) wait for faith and holidays (HF-9); the cemetery, All Saints and the Rancas memorial day are pointers to the reserved question (RF-1). | — | — | — |

### #28 Potosí

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **13 · Founding works that outlast their purpose and become the city's basic supply.** Reservoirs begun in 1573 to drive silver mills still supply the city: "the colonial machine still decides when taps run". *Adjusted:* Kunlun began with the station's infrastructure, records, research, equipment and techniques (row 20); on this case an inheritance can become the later city's basic provision, beyond its first purpose. | R1 L230, L248; R2 L202 | Row 20: **SUPPORTS**, **ADDS** (the inheritance can become basic provision) | (1) Works built for one purpose. (2) Still the city's water 450 years on (R1 L230). (3) The founding's capacity sets the modern city's supply limit (R1 L248; R2 L202). *For Kunlun a question, not a finding:* no admitted line gives the inherited infrastructure's capacity (Step 1 REQ-4, via row 22). |
| **DEFICIT** | **14 · Sustained for centuries, never self-sustained.** Kept going by a forced-labor draft, imported mercury, engineered reservoirs, then other ores. *Adjusted:* SUPPORTS row 15 (the work makes nothing the city runs on) and row 56 (the supply's address, in the parent). **Divergence stated:** the research's draws are labor and a reagent; Kunlun's, on its own lines, are warmth and charge (row 7). The labor draw does not apply. | R1 L219, L229 | Rows 15, 38, 56: **SUPPORTS** | (1) Draws on a wide region. (2) The draft's home villages bore the cost: population fell, communal ties weakened (R1 L229). (3) Long-run effects in former draft districts (UNVERIFIED). Not carried: no admitted line says who bears Kunlun's supply. |
| **STANDING COST** | **15 · The inheritance's upkeep never ends, and its lapse can be a flood.** Upkeep by communal work parties; partial failures in 1600 and 1619; in 1626 the main dam burst after drought and heavy rain, killing at least 350; an 1870 count found 10 lagoons good, 3 fair, 5 poor, 3 destroyed. *Adjusted:* SUPPORTS row 22 ("a debt that never closes") and ADDS that a kept-up inheritance can fail all at once, and that its state can be counted over time. | R1 L230 | Row 22: **SUPPORTS**, **ADDS** | (1) Communal upkeep. (2) Partial failures, then a catastrophic one (R1 L230). (3) The city's water still waits on the same works (R1 L230, 2024 rationing). Kunlun: row 22's payer and state stay unwritten (Step 1 REQ-4). |
| **GRUDGING TOLERANCE** | **16 · Being outdoors in the cold is permitted; the cost falls on the one who stays still, and someone patrols for it.** In May 2025 two men who drank heavily died of hypothermia; police patrol for people outdoors and move them indoors. *Adjusted:* SUPPORTS row 12 (stillness outdoors, paid privately) and ADDS, for Order, whether anyone at Kunlun watches for the still resident outside. The round marks the deaths "recorded as fact only": only the patrol, a living practice, is used. | R2 L201 | Row 12, CF-3: **SUPPORTS**; Phase 7: ADDS a question (HF-8) | (1) The cold kills the still outdoors. (2) Police patrol (R2 L201). (3) Unclaimed bodies go to common graves (R2 L201): a pointer to the reserved question (RF-1), not carried. |
| | **17 · A watch kept by living beside what is watched, unprovided.** Women guards live in one room beside the tunnel mouths with their children, guarding dynamite and tools; 84.55% lack potable water, 81% have no written contract. *Adjusted:* whoever keeps a continuous watch at Kunlun (the relay, row 18; the observing through the made night, row 10) may keep it at the post, outside the city's warmth provision: permitted, unprovided. Provisional (spine REQ-9, REQ-11). | R1 L234; R2 L200 | Rows 18, 41: **ADDS** | (1) The guard lives at the post. (2) Without water, contract or insurance (R1 L234). (3) Some inherited the job from their mothers (R1 L234): a kinship root, **does not apply** to Kunlun. |
| | **18 · The defining workers kept at the edge of their own town** (out of the main plaza; diminutives): *does not apply here, because* no admitted Kunlun line writes a divide between the function's workers and the rest; carrying it would be transcription. | R2 L198, L207 | — | — |

### #30 Leadville and its 1896 Ice Palace

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **19 · Inventing a reason to come after each bust:** *does not apply here, because* festivals wait for the stage after the cultural synthesis (`DR-140`; brief §4 item 12) and no human visitor can enter (row 5). Handed forward (HF-9). The ice palace as a building is a vivid detail that does not follow (Cautions). | R1 L303, L314, L337 | — | — |
| **DEFICIT** | **20 · Equipment made for lower places does not work at the site.** The highest-elevation hospital's leak-testing equipment for one instrument "did not work at that altitude"; services were dropped, staff fell from 145 to 98, and county and state bailouts followed. *Adjusted:* ADDS to row 9 and list (e): keeping instruments at Kunlun costs not only upkeep but equipment that does not function there at all; *(inference)* the city's engineering (the chambers at the outpost, row 14) is where a competence for adapting equipment to the site would sit. | R2 L287 | Row 9, list (e): **ADDS**; row 14: ADDS (inference) | (1) Equipment fails at altitude. (2) Services cut, losses (R2 L287). (3) Outside bailouts (R2 L287). Kunlun: (2)–(3) not carried; payer unwritten (row 44). |
| | **21 · Hardship reported upward to win outside money.** Officials and non-profit leaders "use the town's 'hard luck' reputation and poor statistics to win grant money" while resenting negative portrayals. *Adjusted:* row 56 expects **under-reporting** where the remedy lives in the parent; this case shows **over-reporting** where the remedy is won by application. A both-are-true candidate with contribution 25 (Q-4). | R2 L317 | Row 56's shadow: **NARROWS** (a candidate conflict) | (1) Poor figures are an asset in applications. (2) The same figures are resented in the press (R2 L317). (3) Not carried: how Kunlun's supply is booked is unwritten (spine REQ-5). |
| **STANDING COST** | **22 · Clearing split between a named crew and every resident's duty, with written courtesy rules.** The street crew plows from about 2 a.m. at 4 inches, school and emergency routes first; residents keep shoveled snow on their own property, move vehicles every 48 hours, and must not take a spot a neighbor has cleared. *Adjusted:* row 11 leaves Kunlun's deposit unsized and row 43 its payer unwritten; if the deposit proves a material cost (spine REQ-6), this is a real-world answer to who pays: a named trade for shared ways, each resident for her own frontage. **Scale caution:** a heavy-snowfall regime (156.9 in a year) against ~18 mm water equivalent and no drift. | R2 L289; R1 L309 | Rows 11, 43: **NARROWS** (conditional on REQ-6) | (1) A crew on a fixed trigger. (2) Shift limits; residents' duties (R2 L289). (3) A rule that protects a neighbor's labor. Not carried until REQ-6. |
| **GRUDGING TOLERANCE** | **23 · Housing at the edge, far from the center, that loses warmth; its cost reads as the family's own.** Immigrant families cluster in three 1960s mobile-home parks miles from town; steel frames conduct cold; propane cost was a women's group's main topic; spouses without cars are confined; residents asked for "more places to warm up". *Adjusted:* SUPPORTS rows 12, 19 and 41, and ADDS distance from the warm interior as a permitted, privately paid cost. Provisional: no layout (row 49, spine REQ-11); the cold reading is Proposed (spine REQ-4). | R2 L286, L290, L294 | Rows 12, 19, 41: **SUPPORTS**; row 49: ADDS a reason to ask | (1) Uninsulated, far. (2) Heating cost dominates; the carless are confined (R2 L286). (3) "the premise of the resort economy is to hide these people" (R2 L294): the cost is invisible to the town's own picture. Kunlun (3): SUPPORTS row 19 ("placed nowhere") and row 42. |

### #94 Biosphere 2, and HI-SEAS

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **24 · Supply that arrives without contact.** HI-SEAS water was "delivered every few weeks **without human contact**". *Adjusted:* if anything reaches Kunlun from a human counterparty, a delivery made without contact keeps every contact outside the city (row 5; Step 1 RF-3 as the spine carries it). Provisional: what arrives and how is unwritten (row 32). | R1 L430 | Rows 32, 58: **ADDS** (Phase 5, HF-6) | Not carried: the research gives the practice only. |
| **DEFICIT** | **25 · Closure fails from inside, and the outside remedy is admitted late.** Oxygen fell to 14.2–14.5%, traced to soil microbes and unsealed concrete inside the structure; pure oxygen was injected only "after the crew agreed they had reached a dangerous point"; seed stocks not grown inside were eaten; a returning crew member's bag of supplies drew criticism (UNVERIFIED). *Adjusted:* SUPPORTS row 15 and row 56's address, and is the real-world shape of row 56's expected shadow, **under-reporting**: the remedy was taken only at the danger point. A both-are-true candidate with contribution 21 (Q-4). | R1 L412, L413 | Rows 15, 56: **SUPPORTS** | (1) A closure ideal. (2) The drain was in the habitat's own fabric (R1 L412). (3) The outside remedy was accepted only once danger was agreed (R1 L412). Kunlun (2): *(inference)* a warmth deficit's drain may lie in the city's own fabric; not admitted. |
| | **26 · The social margin of a small crew** (cohesion wearing at 6–12 months; tolerance for habits thinning near six months): *does not apply here, because* Kunlun is a city of 148,497 at Census I, not a crew, and nothing closes it to its own residents. | R1 L439; R2 L382 | — | — |
| **STANDING COST** | **27 · What goes off first is decided, by rule.** On low-energy days the HI-SEAS crew turned off heat, cooking appliances and the treadmill; the composting toilet was never switched off; the research station handbook ranks "safety, sim, science, public relations, comfort" in that order and forbids touching the power system except in a safety emergency. *Adjusted:* row 8 says what fails first in a lapse is "the charge itself, for every resident at once"; on these cases the first thing stopped is **chosen**, by a written order, and comfort goes before the work. At Kunlun a resident's warmth and charge are safety (the write rule), not comfort; so on this order the record (the chosen half, row 55) is cut after comfort and before safety. NARROWS CF-2's third order ("the record is the one thing that can be cut"): it is not the first, where comfort exists to cut. Who sets the order is Phase 7's. | R2 L371, L394; R1 L430 (the device detail UNVERIFIED) | Row 8: **ADDS**; CF-2 (3): **NARROWS**; row 55: SUPPORTS | (1) Low power. (2) Comfort and exercise off, sanitation on (R2 L371). (3) The order is written down (R2 L394). |
| | **28 · Critical systems have a named keeper; routine chores rotate.** Only the crew engineer empties the toilet; nobody touches the power system outside a safety emergency; kitchen, cleaning and equipment chores rotate; when the composting toilet broke, two crew members cleaned it out by hand. *Adjusted:* row 9 and list (e) ask whether keeping running parts is a named trade or distributed: these cases split it, named for the critical, rotated for the routine. | R2 L371, L394 | Row 9, list (e): **ADDS** | (1) A named keeper. (2) When the system broke, crew did it by hand (R2 L371). (3) Not carried. |
| | **29 · A closure held by agreement, not by lock, broken under pressure.** "Airlocks were never locked and managers periodically reminded the crew they could leave at any time"; the closure was broken by an injury, by eating seed stocks, and by letting samples through. *Adjusted:* SUPPORTS row 10's third order: a condition kept by agreement (the clock-kept night) can be held differently, and gives way where pressure meets it. | R2 L368; R1 L413 | Row 10: **SUPPORTS** | (1) Agreement, not lock. (2) Breaks under need (R1 L413). (3) In the second mission, former crew opened the airlocks (R1 L414). Not carried beyond (2). |
| **GRUDGING TOLERANCE** | **30 · The divide between those who would spend on the work and those who would spend on staying closed.** About six months in, the crew split into two groups of four over management and research priorities, "one side wanting more science and less closure"; they still ate together; a toast "to the traitors" was refused. *Adjusted:* row 55 finds two kinds of standing cost (the imposed warmth, the chosen record); this is a real case where the two kinds became two parties. ADDS for Phases 4 and 7. Small-group caution: a crew of eight, not a city. | R1 L443; R2 L381, L387 | Row 55: **ADDS** | (1) A split over priorities. (2) The shared table held (R2 L387). (3) Some later stopped speaking (R2 L395, UNVERIFIED). Not carried. |

### #95 Chuño freeze-drying

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order (LAW 0) |
|---|---|---|---|---|
| **STRENGTH** | **31 · The climate itself is the preserver, with no energy spent.** Frost and dry sun preserve the potato for years ("preservation without industrial energy" is named as part of food sovereignty); one community turns 48% of its harvest into it as a reserve said to keep "up to twenty years". *Adjusted:* SUPPORTS row 1 ("cold storage costs nothing here"), CF-1 and the named axis (row 64), from a root independent of the spine's. **Divergence stated:** this keeping transforms what it keeps (it detoxifies; zinc falls by 69% or more and protein substantially), while Kunlun's keeps things as placed (row 1). | R1 L493, L536; R2 L447, L467 | Row 1, CF-1, row 64: **SUPPORTS** | (1) The frost preserves. (2) The store lasts years (R1 L493). (3) It is the reserve against a failed season (R2 L446–447). Kunlun (3): its cold does not fail by season (every monthly mean below −34 °C, row 1), so its keeping carries no reserve-against-famine logic: divergence. |
| **DEFICIT** | **32 · When the frost fails, the season fails:** *does not apply here, because* the site's cold does not fail by season (row 1). The divergence strengthens row 1. | R2 L446; R1 L531 | Row 1: **SUPPORTS**, by divergence | — |
| **STANDING COST** | **33 · The preserver is free; using it costs the coldest nights.** Whole families move up to the frost grounds and "work at night when cold is most intense"; trampling, weeks of river soaking; women and children carry most of the work. *Adjusted:* SUPPORTS CF-1 and row 17 (the archive's keeping is free; only the cataloging costs), and CF-2 (the work season and the costliest season are the same). **The named axis's two halves, in one real practice.** | R1 L496–497, L506, L514 | CF-1, CF-2, row 17, row 64: **SUPPORTS** | (1) Work at night in the frost. (2) Borne most by women and children (R1 L514). (3) The young leave and the shared work weakens (R1 L535; R2 L468). Kunlun (3): not carried (no admitted line on leaving); bears on row 40 (renewal) by parallel only. |
| **GRUDGING TOLERANCE** | **34 · Whoever uses the cold in person pays in her own body, and it reads as the work.** Producers "sleep in plastic tents at down to −15 °C"; "Only with a good frost is good chuño made". *Adjusted:* SUPPORTS row 12 and CF-3 (stillness outdoors; a cost that reads as a personal choice or a feature of the job, not a hazard of the place), from an independent root. Provisional on frame Q-5, as row 12 is. | R1 L506 | Row 12, CF-3: **SUPPORTS** | (1) Tents in the frost. (2) Waiting days for frost is part of the season (R1 L506). (3) Not carried. |

*Contributions by quadrant (written entries, "does not apply" excluded): STRENGTH 5 (1, 7, 13, 24, 31) · DEFICIT 6 (2, 8, 14, 20, 21,
25) · STANDING COST 9 (5, 10, 11, 15, 22, 27, 28, 29, 33) · GRUDGING TOLERANCE 5 (16, 17, 23, 30, 34); 25 in all. "Does not apply"
entries: 9 (3, 4, 6, 9, 12, 18, 19, 26, 32). 17's kinship strand is a "does not apply" inside 17 and is not counted separately.*

---

## Convergence inside this unit

| # | Practice | Picks and lines | Same reason? | Connection, checked from the research | Counts | Bearing on Kunlun |
|--:|---|---|---|---|---|---|
| C-1 | **The defining competence is learned by accompanying practitioners in the work, not at a school** | La Rinconada: ore sorting "is taught and learned by experience, miner to miner", newcomers "learn by watching" (R1 L38, L78). Potosí: skill learned by accompanying the father, judged by the ability "to make the mine produce" (R2 L205). Chuño: sorting taught at harvest by a grandfather and a mother; the knowledge "is not learned at school" (R2 L444, L450). | Yes: the competence is judged only in the work. | **Not settled.** The rounds do not check a link. The two mining cases are artisanal mining in one highland region (no link checked); chuño is farming. Kinship carries it in Potosí and chuño; non-kin watching in La Rinconada. | **Twice at most** (the mining pair once until checked; chuño once). | Row 21, row 59, row 61, list (d): see the next section. Kinship transmission **does not apply** to a robot city; watching does. |
| C-2 | **Women barred from the mine galleries by belief** | La Rinconada (R1 L73), Cerro de Pasco (R1 L156, L167), Potosí (R1 L254) | Yes (a belief about the mine's luck). | **Shared root:** R1 L73 itself reports the belief as "found across" the region's mines. | **Once.** | **Does not apply:** a prohibition (`02` §3.3, Phase 7), and Kunlun's only exclusion is a safety measure from experience (`DR-148` item 3, `DEC-1201`). Recorded as a place closed to a category of people (RF-4). |
| C-3 | **Offerings to the mountain or underground figures before work** | La Rinconada (R1 L56–58), Cerro de Pasco (R1 L156; R2 L142), Potosí (R1 L243) | Yes. | **Shared regional root** (the rounds treat them as one practice family). | **Once.** | Faith waits (`DR-140`): pointer only (HF-9). |
| C-4 | **A festival created on purpose to draw visitors** | Leadville: the Ice Palace and the 1949 events (R1 L303, L337). Potosí: the miners' carnival begun by company staff in 1940 (R1 L242) and turned into a commercial event for tourism in the 1970s (R2 L228); the 1984/1987 refounding of the August festival (R2 L226–227). Chuño: a festival in another country created to keep the practice visible (R1 L520, UNVERIFIED snippet; R2 L457). | Leadville and Potosí's 1970s turn: yes (tourism). Chuño's: a different reason (visibility). | **Not settled.** No link between Leadville and Potosí is reported; Leadville's palace has its own root in earlier palaces (R1 L314, UNVERIFIED). | **Leadville and Potosí: a candidate independent pair** (twice, if independence holds). | **Does not apply in-run:** festivals wait (`DR-140`), and no human visitor can enter (row 5). Pointer (HF-9). |
| C-5 | **A basic supply that the site cannot give, delivered or rationed** | La Rinconada: no municipal water, a tanker daily (R1 L47). Cerro de Pasco: water trucked at 25 times the price (R1 L143). Potosí: rationing from the founding reservoirs (R1 L230; R2 L202). HI-SEAS: water delivered, showers rationed (R1 L430; R2 L393). | Partly: mining contamination for the first two; capacity and drought for Potosí; no source at all for HI-SEAS. | The two mining-contamination cases: **not checked**. The others: different reasons. | **Not a convergence for the same reason** across all four; the mining pair once. | Water itself has no admitted use at Kunlun (row 6). The general shape SUPPORTS rows 8 and 56 (contributions 10, 13). |
| C-6 | **Leaving: rotation, return for feasts, work elsewhere** | La Rinconada (R1 L63, L70; R2 L31), Cerro de Pasco (R1 L156; R2 L123), Leadville (R1 L316) | **No:** the reasons differ (bodily rotation; return for feasts; commuting for wages). | — | **Not a convergence.** | No admitted Kunlun line on leaving (spine SP-11). |

*Convergence across units is Stage B's, not this file's.*

---

## What the unit could move in the spine

*Proposals for Stage B. The spine is not rewritten.*

| Spine item | What this unit would do | Grounds |
|---|---|---|
| **(a) The grudging-tolerance quadrant** (the thinnest; row 27 silent) | **Moves row 27 from silent to five entries** (16, 17, 23, 30, 34). Three of them SUPPORT G2's row 12 and CF-3 from independent real-world roots (16, 23, 34); two ADD (17: a watch kept at the post, unprovided; 30: the two kinds of cost as two parties). All stay provisional where row 12 is (frame Q-5; spine REQ-4, REQ-11). | R1 L234, L443, L506; R2 L201, L286, L294 |
| **(b) CF-4 and row 13** | **Leaves standing.** No pick in this unit is a facility under a national authority, so it is silent on the authority note. `DR-147` item 1 (§22: 26.2% mandated, 43.6% free) already moves CF-4, row 13 and row 19's free share; nothing here bears on §22. The forced-labor draft (#28) is **not** a ground for reading §22's mandated share (Cautions). | entry 7 L2100; R1 L229 |
| **(c) The supply's address** (row 56) | **Leaves the address standing ("in the parent")** and SUPPORTS it twice (14, 25; with 10 on persistence). **Adds a both-are-true candidate on its shadow:** under-reporting (Biosphere 2 took the remedy only at the danger point, 25) against over-reporting (Leadville wins outside money on its hard-luck figures, 21). *Single property:* the remedy lives outside. *Different objects:* the place's picture of itself (kept intact by under-reporting) and its application for the remedy (won by over-reporting). Which object Kunlun has depends on how its supply is booked (spine REQ-5). | R1 L412; R2 L317 |
| **(d) Row 21's remedy, row 25's and row 61's address** | **NARROWS row 59.** "Nowhere at all, for the handed-down form" holds **across the founding gap only.** On C-1, a defining competence forms by accompanying practitioners in the work; adjusted to a robot city (kinship does not apply), newcomers can learn by watching the founders. Third order (inference from row 21 plus C-1): (1) after the founding, practice passes by watching; (2) the founders' own practice was relearned from paper, so what newcomers watch carries the founding seam; (3) the founders' reading of the papers, misreadings included ("a technique misread from a record and repeated faithfully", row 21), becomes the city's first handed-down practice. **SUPPORTS row 61's diffuse address:** the picks that have formal schools (#27, #28, #30; R1 L142, L235, L318, all UNVERIFIED) still form their defining competence in the work. | R1 L38, L78; R2 L205, L444, L450 |
| **(e) Rows 9 and 26** | **ADDS:** some equipment does not work at the site at all (20); critical systems get a named keeper and routine chores rotate (28). This touches the named axis's cost side: the keeping of running things is part named trade, part distributed. | R2 L287, L371, L394 |
| **(f) The shape** (rows 51–52) | **Leaves both labels standing.** Reading W has no G7. On Reading F with G7, by the spine's counting rule, this unit's five grudging-tolerance entries would raise that quadrant from 3 to at most 8, while its nine standing-cost entries would raise standing cost from 9 to at most 18; **F stays cost-dominant**, and grudging tolerance stops being silent in G7. Whether it stays the thinnest quadrant depends on how Stage B counts shared roots across units (strength would rise from 7 to at most 12). | counts above; spine L348–353 |
| **(g) The shared-root check** | Inside the unit: C-2 and C-3 are shared roots (once each); C-1 and C-4 not settled; contribution 7 restates the function and counts once with G3. Biosphere 2, HI-SEAS and the research station handbook belong to one connected analog community (R2 L377; R2 L395, UNVERIFIED), so #94's strands count as one pick. | R1 L73; R2 L377, L395 |
| **Rows 24–27** | Row 24 (precision kept in the worst conditions): this unit is silent on precision instruments (no observatory pick); 7 SUPPORTS it at one root with G3. Row 25 (no university setting): NARROWED as in (d). Row 26 (operating burden): ADDS (20, 27, 28). Row 27: moves from silent to five entries, as in (a). | as cited |
| **The named axis** (row 64) | **Leaves standing and SUPPORTS it from an independent real-world root:** chuño is the axis in one practice: the frost keeps for nothing (31), the people who use it pay in the coldest nights (33, 34). The divergence (chuño transforms what it keeps; Kunlun's cold keeps as placed) is stated, not hidden. | R1 L493, L506; R2 L467 |
| **The deficit addresses** (rows 56–61) | Row 56: SUPPORTS, plus the shadow candidate in (c). Row 57: no bearing. **Row 58: SUPPORTS, and NARROWS its ground:** real cities hold permanent human populations at 4,067–4,330 m (R1 L131–132, L219) and settlements at about 5,000 m (R1 L30–31), with annual means of 1.3–5.5 °C (R1 L32, L133); so on G7 the **altitude half** of the exclusion binds mainly the unadapted newcomer (8), and the **cold half** carries the rest. The address stays "nowhere at all (earned: physics)" on L91's combination (Q-2). Row 59: NARROWS, as in (d). Row 60: no bearing. Row 61: SUPPORTS, as in (d). | as cited |
| **`DR-147` item 2 and CF-7** | **SUPPORTS the two-object re-reading** (8): the research separates acute exposure from native adaptation, and lowlanders at about 4,080 m equivalent showed altitude-sickness symptoms in half a crew (R1 L412). This is support for plausibility only; it gives no number, date or name (`DR-16`), and the elevation match is a vivid coincidence, not a ground (RF-3). | R1 L127, L396, L412, L432 |

---

## Cautions

- **Transcriptions refused.** (1) The forced-labor draft (#28) as a model for the mandated labor share: a coerced draft from a wide
  outside region is not a share a city's own workforce owes; the draft grounds nothing about §22 (`DR-147` item 1). (2) The town's
  divide against its miners (18). (3) The mine's gender exclusion (C-2). (4) A small crew's social margin carried to a city of 148,497
  (26). (5) The rotating population (4).
- **Vivid details that do not follow (Step 3.5).** (1) **Elevation coincidences:** Potosí's ~4,067 m and Biosphere 2's ~4,080 m oxygen
  equivalent against Kunlun's ~4,093 m; altitude costs the residents nothing (row 3), so a matching number carries nothing (RF-3).
  (2) **The ice palace** as a building method: interesting, unearned; no admitted line says the city builds with ice (RF-5).
  (3) **Mine spirits, offerings and festival characters:** faith and holidays wait (`DR-140`).
- **Sensitive histories, as the rounds report them** (used for no contribution except where cited): the forced-labor draft and its
  demographic toll (R1 L229); child labor and deaths on the mountain (R1 L233; R2 L209–210); trafficking and homicide at La Rinconada
  (R1 L74–75); heavy-metal poisoning of children (R1 L164); the 1960 Rancas killings (R2 L145); the 1879 exclusion of residents of one
  origin from Leadville (R1 L342); the unmarked pauper graves (R2 L295). None is reproduced as a trait of anyone.
- **UNVERIFIED items a contribution leans on.** 7 (the 1972 site lab; the world cutoffs); 25 (the criticized bag of supplies; the
  contribution stands on R1 L412, SOURCED, without it); 27 (R1 L430's device detail; the contribution stands on R2 L371 and L394,
  SOURCED); 30's third order (R2 L395); C-4 (R1 L314, L520); (d)'s schools (R1 L142, L235, L318). The CMS prevalence figures for
  Cerro de Pasco (R1 L127) are UNVERIFIED and no contribution uses them.
- **Data conflicts the rounds left open,** none leaned on: La Rinconada's temperature claims (R2 L32); Leadville's architect, ice source
  and start date (R2 L313); Climax's reopening year (R1 L315).
- **WANTED documents that would change a contribution:** "Hypoxia City" (R1 L590) for 8 and RF-2; Heinicke et al. 2021 (R2 L533) for
  27–29 (how mission-specific house rules formed); the Wintermission report (R2 L530) for 23 ("more places to warm up"); the SENAMHI
  2021 report (R2 L535) for 31–34 (frost reading); the remaining Absi chapters (R2 L538) for C-1 and 17.
- **Care note on #26:** only "living at the limit" was taken; the picker arrangement was read and left (6; Q-1).

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 1 | **Step 2 amendment** | Grudging tolerance: row 27 from silent to five entries (16, 17, 23, 30, 34), three supporting row 12 and CF-3 from independent roots, all provisional where row 12 is. | list (a) |
| 2 | **Step 2 amendment** | Row 56's shadow: the under- / over-reporting both-are-true candidate (21, 25), not adopted until the supply's booking is known. | list (c); Q-4 |
| 3 | **Step 2 amendment** | Row 59 narrowed (the handed-down form is absent across the founding gap only; the founders' reading becomes the first handed-down practice); row 61 supported. | list (d); C-1 |
| 4 | **Step 2 amendment** | CF-7's two-object re-reading supported (8); row 58's ground narrowed (altitude binds the unadapted newcomer; the cold carries the rest). | `DR-147` item 2; Q-2 |
| 5 | **Step 2 amendment** | Row 8 and CF-2 (3): what goes off first is chosen by a written order; the record is cut after comfort and before safety (27). Row 9 / list (e): equipment that does not work at the site (20); named keeper for the critical, rotation for the routine (28). | list (e); CF-2 |
| 6 | **Phase 5** | Relations: a human reading of the city by a human body's limit (8); supply arriving without contact (24). | rows 5, 32, 58 |
| 7 | **Phase 4** | The rest-place's fabric and its distance from the warm interior as a cost that varies by resident (5, 23); the neighbor's warm interior as the first refuge (1); the two kinds of cost as two parties (30). | rows 8, 12, 19, 55 |
| 8 | **Phase 7** | Who watches for the still resident outside (16); who sets the order of what goes off first (27); whether the watch at the post is provided for (17). | rows 12, 18, 47 |
| 9 | **Phase 6** | Faith, holidays and festivals, **no earlier than the stage after the cultural synthesis** (`DR-140`; brief §4 item 12): offerings (C-3), festivals created on purpose (C-4), feast sponsorship and reciprocity (R2 L141, L143). Pointers only; nothing taken. | C-3, C-4 |
| 10 | **Step 3** | Check the site's physics where a contribution waits on it: whether the cold reading (frame Q-5) holds for row 12's supports; Kunlun's physiological altitude against the real high cities' (row 58's narrowing, Q-2), by research, not recall. | rows 12, 58 |
| 11 | **Step 3** | The Unrecognized Instrument (Step 3.6): whether the city already holds, in its watched practice, a handed-down form that began with the founders (list (d)). | row 59 |

---

## Reserved findings, requests and questions

### Reserved findings (RF)

- **RF-1 · Pointers to the reserved question of the dead** (`DR-147` item 2(d)–(e); `DR-148` items 1–2; `DR-149`). Recorded as
  pointers for the work after the DCI, **never as answers**: unmarked pauper graves of the 1880s at Leadville, memorialized in 2023
  (R2 L295); a memorial day for the 1960 Rancas dead declared by ordinance in 2026 (R2 L145); All Saints practices in two picks (R2 L144,
  L231); unclaimed hypothermia dead to common graves (R2 L201); a cemetery said to be the world's highest (R2 L117, UNVERIFIED). No
  mechanism, rite, layout or monument is drawn from them.
- **RF-2 · The early humans and altitude.** The research shows newcomers at about 4,000–5,000 m suffering acute and chronic altitude
  illness (R1 L26, L127, L432; Biosphere 2's half-crew symptoms at about 4,080 m equivalent, R1 L412) and a closed habitat running short
  of food (R1 L411). This supports the plausibility of `DR-147` item 2(c) and adds nothing to it: no number, date or name (`DR-16`).
- **RF-3 · Elevation coincidences** (Potosí ~4,067 m; Biosphere 2's ~4,080 m equivalent; Kunlun ~4,093 m) are vivid details that do not
  follow for robots. **Not adopted.**
- **RF-4 · Places closed to a category of people.** The unit's exclusions rest on belief (C-2), prejudice (R1 L342) or an experiment's
  rule (R1 L442). Kunlun's ban on human presence rests on experience and safety (`DR-148` item 3); its reason borrows from none of them.
  **Not adopted.**
- **RF-5 · Ice as a building material** (Leadville). **Not adopted;** Step 3 physics only if ever wanted.
- **RF-6 · Row 19 must be re-read under `DR-147` item 1.** Its "69.8% … free (≈ 103,700 workers)" is the national accounting; §22's
  free share is 43.6%. Contribution 23's support for row 19 holds on either figure; contribution 26's scale remark does not rest on it.

### Requests (REQ)

- **REQ-1 · The WANTED documents listed under Cautions,** for 8, 23, 27–29, 31–34 and C-1. *Sensitivity:* moderate.
- **REQ-2 · `16` §22 at its source** (carries spine REQ-7; `DR-147` item 1), before Stage B re-reads row 19 beside contribution 23.
  *Sensitivity:* moderate.
- **REQ-3 · To the orchestrator:** no graph-hook notice appeared in this reader's session; recorded so the carve-out's use is visible.
  *Sensitivity:* low.

### Questions for the developer (Q)

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-1 · #26's care note: may the picker arrangement (verbal permission, no responsibility taken) be used as a grudging tolerance?**
  **Recommended answer (PROVISIONAL):** no; it is economy, which the care note excludes; keep it read and left.
- **Q-2 · Real permanent human populations live at Kunlun's elevation (R1 L131–132, L219). Does Stage B write the human exclusion as
  resting chiefly on the cold, with altitude binding the unadapted newcomer?** **Recommended answer (PROVISIONAL):** yes, as a G7 reading
  beside spec L91's "combined altitude and cold"; it agrees with `DR-147` (the early humans died mostly of altitude sickness: acute
  exposure); no spec is edited mid-run (`DR-147` consequence), and Step 3 checks the site's physics (HF-10).
- **Q-3 · Faith, holiday and festival material from this unit: where does it go?** **Recommended answer (PROVISIONAL):** carried by
  pointer only to the stage after the cultural synthesis (`DR-140`); nothing from it enters the Step 2 amendment (HF-9).
- **Q-4 · Row 56's shadow: under-reporting, over-reporting, or both on different objects?** **Recommended answer (PROVISIONAL):** hold
  both as a candidate (the place's picture of itself; its application for the remedy), not adopted until spine REQ-5 shows how the supply
  is booked.
- **Q-5 · To the orchestrator: do place-derived adjectives on positional PROOF lines (entry 4's last line; entry 6's middle line) need
  an EXEMPT line?** **Recommended answer (PROVISIONAL):** yes, the conservative form, as the spine's Q-18 recommends; both blocks are
  placed first below.

---

## PROOF blocks

*Note: the PROOF blocks for entries 4 and 6 are followed by EXEMPT lines (standing line 5), so they are placed first; the remaining
blocks follow in list order, and nothing is written after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K02.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K02`: Kunlun, candidate list (settlements and provisioning at the edge of habitable altitude and climate)
LMID: - **#26** La Rinconada, Peru (~5,100 m) // claim to test: People live past the edge of comfortable habitation for a reason they chose (gold), and pay for it in chronic mountain sickness (K1, K9). // care: A harsh informal mining town; take only "living at the limit," not the economy.
LLAST: - **#95** Chuño freeze-drying on the Andean altiplano // claim to test: Food preserved by night frost and dry, thin air: the climate itself used as the preserver (K12). // care: none
QUOTE: A harsh informal mining town; take only "living at the limit," not the economy.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K02_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 542
L1: # Kunlun_K02: Inspiration place research, Round 2
LMID: | 27 | Potosí jóvenes cultura urbana rock grupos música potosina escena artistas colectivo cultural Casa de la Cultura talleres juventud | snippets |
LLAST: - **WebFetch calls:** 126 (including refused, failed, redirected and timed-out attempts).
QUOTE: Officials and non-profit leaders told Klick they **use the town's "hard luck" reputation and poor statistics to win grant money** while resenting negative media portrayals (Klick 2015, SOURCED).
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
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K02_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 609
L1: # Kunlun_K02: Inspiration place research, Round 1
LMID: ### A. Snapshot
LLAST: - **WebFetch calls:** 113 (including refused, failed and redirected attempts).
QUOTE: - Water had to be manufactured at altitude for the silver mills; the 16th-century reservoirs became the modern city's drinking water, so the colonial machine still decides when taps run (sources above). [K1, K5]

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
