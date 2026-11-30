# Reader A — Kunlun, Step 2 amendment, Stage A: G7 profile of research unit Kunlun_K07

## 0 · Reading log
- Output file created first, with Write. List file read with Read: 7 entries, as the brief says.
- Entry 1 (runbook) read, two Reads: 2540-2568 (29 lines), 2614-2624 (11 lines); 40 lines. first 2540 "# Step 2 — Build the spine"; middle position 20 = L2559 "   > other quarantined them. **Never report..."; last L2624 "it.**".
- Entry 2 (generators file) read, four Reads: 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66); 223 lines. first L106 "# 2. The generator stack"; middle position 112 = L379 "A location's function is what it is *for*..."; last L636 blank (checked with sed: blank).
- Entry 3 (spine) read whole, two Reads (1-385, 386-762); wc -l 762, last line ends with newline; the Read display's 763 is phantom. first L1 "# Kunlun — ULM Step 2: the spine..."; middle position 381 = L381 "     conditions their work needs.** On the cost-dominant..."; last L762 "| SP-24 | **The EXEMPT mark...".
- Entry 4 (unit input) read whole: wc -l 11. first L1 "# Research unit `Kunlun_K07`..."; middle L6 "- **#34** Svalbard Global Seed Vault..."; last L11 "- **#39** Frozen Zoo, San Diego...". Six picks, rows 34-39.
- Entry 5 (R1) read whole, two Reads (1-262, 263-569); wc -l 569, display's 570 phantom. first L1 "# Kunlun_K07 · Inspiration place research · Round 1..."; middle position 285 = L285 "### F. NOT FOUND" (pick 36's); last L569 "All six picks researched under the Round 1 brief...".
- Entry 6 (R2) read whole, three Reads (1-250, 251-460, 461-659); wc -l 659, display's 660 phantom. first L1 "# Kunlun_K07 · Inspiration place research · Round 2..."; middle position 330 = L330, blank (checked with sed: blank; L329 also blank, L331 "Angles tried that added nothing new: a VIR plaque..."); last L659 "All six picks researched under the Round 2 brief...".
- Entry 7 (rulings log) read, one Read: 2095-2121, 27 lines. first L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2..."; middle position 14 = L2108 "| | |"; last L2121 "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered)...".
- All 7 entries read. No positional line carries a name this brief forbids; no EXEMPT line is needed. The graph hook fired on Read calls; disregarded under `DR-145` item 2, with `DR-6`.

### Working notes (before writing)
- The unit is the archive strand of Kunlun (spine L151: spec L5, L9, L13; brief §4 item 5). Agreement with rows 14 and 17 therefore counts once with G3 (spine list item (g)); the unit's own weight is in its divergences.
- Line checks done by hand: warmest monthly mean −34.9 °C (spine L119) lies below the −18 °C and −20 °C storage figures (R1 L34, L329) in every month; the site's record low, −77.0 °C (spine L120), lies far above the cryogenic −156 °C to −196 °C (R1 L407).

---

## Canon opened

Every entry was opened with Read at its exact absolute path, at its admitted span, one Read per span (the two whole research rounds and
the spine in consecutive pages). **The brief and the list agree:** seven entries, the same files and the same spans; the list governs.

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K07.md` | FULL, 1–11 | ✅ OPENED |
| 5 | `…/Cities/Research_Logs/Kunlun_K07_Inspiration_Place_Research_R1.md` | FULL, 1–569 | ✅ OPENED |
| 6 | `…/Cities/Research_Logs/Kunlun_K07_Inspiration_Place_Research_R2.md` | FULL, 1–659 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none.
- **Not opened:** the contract, the frame, Step 1, the spec, the industry sheet's §22, the symbol files, any other unit's picks or rounds,
  any other city's files, `Test_Runs/`, the memory folder, the graph output. Where a finding needs one of them it is a request (REQ).
- **Exposure.** Entries 2, 3 and 7 carry lines that name other locations (method examples, the spine's subnet and neighbor lines, the
  ruling's background paragraph): read as method or national canon only; nothing about another location is carried. Entry 7 names the
  early humans' two stocks; they are written here only as "the two collaborating stocks" (no demonyms). The research rounds name real
  places, people and institutions; they are the picks and are named as such. No research place shares a name with a Tepenian location
  that this output uses. Neither round's slang file was opened.
- **Graph hook:** fired on Read calls ("graphify-out/graph.json exists but may be STALE…"); disregarded under `DR-145` item 2, with `DR-6`.

**Generators used:** **G7** only, the real-world inspiration generator, citing the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md`
L250, as the spine cites it (spine L88; the contract itself is not on this list). Profiled against the spine's own G2, G3, G4, G5 and G8
rows as the spine states them (entry 3), never re-run. Census I governs the band (Band 4, spine L436); the place is written at its height.

---

## Claims tested

| # | Row | Place | Claim to test (entry 4) | What the rounds found |
|--:|--:|---|---|---|
| 1 | 34 | Svalbard Global Seed Vault | A cold, deep backup of seeds deposited by many nations, where the host holds the building and the depositors keep ownership. | **CONFIRMED and NARROWED.** The deposit agreement keeps ownership with the depositor (Art. 5.1) and the vault with the host state (R1 L20). Narrowed: the depositors are genebanks, not nations (R1 L21); it holds the **third** copy, a backup of a backup (R1 L22); boxes stay sealed, and the host does no viability testing or regeneration (R1 L23); the host's liability excludes regeneration (R1 L24). R2 counts 69 openings to the end of 2025 (R2 L21) and gives the rule in the custodians' own words, "We never open the boxes" (R2 L81). |
| 2 | 35 | Arctic World Archive | Data stored on film inside a disused mine, as a long-term record. | **CONFIRMED, with corrections (NARROWED).** Film in a closed coal mine, confirmed (R1 L122). Corrected: the operator changed (private company, then a self-owning foundation in 2025, R1 L123; R2 L149); "long-term" is the vendor's lifetime claim, with no independent test found (R1 L124; R2 L151, still NOT FOUND); it runs on fees, not as a public good (R1 L125). |
| 3 | 36 | Vavilov Institute collection, siege of Leningrad | Staff who guarded the collection and starved rather than eat it: a record kept at the cost of the keepers. | **CONFIRMED in substance, CORRECTED in detail.** The institute's archive-based history confirms staff died keeping the stored seed untouched, "more than 20" (R1 L209). Four corrections (R1 L210–213): no single death toll; not all the dead were keepers or died of hunger; the collection was also kept by evacuation and duplication; losses did occur (about 10% of the grain). R2 adds a framing that counts front-line deaths (R2 L250) and corrects a popular retelling: the tuber keeper survived the siege (R2 L251). |
| 4 | 37 | Millennium Seed Bank, Wakehurst | A global partnership banking wild seed from many countries under shared agreements. | **CORRECTED.** The agreements are bilateral, not shared (R1 L320, L322), and the default is that seed stays in its country of origin, with up to half duplicated at the bank (R1 L324). |
| 5 | 38 | National Laboratory for Genetic Resources Preservation, Fort Collins | A cryogenic backup collection for a national gene bank. | **CONFIRMED and broadened.** Name verified (R1 L406). A backup, but not only cryogenic: conventional vaults at −18 °C plus liquid-nitrogen storage (R1 L407); also a working distribution center, shipping "almost daily, or at least weekly" (R1 L408); also animal and microbial collections (R1 L409, L418). R2: opened 1958, expanded 1992 (R2 L447); holds other genebanks' duplicates without curating them (R2 L450). |
| 6 | 39 | Frozen Zoo, San Diego | A frozen cell archive as a catalog of living things. | **CONFIRMED and sharpened.** A liquid-nitrogen bank of living cell lines, gametes and embryos (R1 L474); it catalogs **individuals**, not species (R1 L475); it was built before any use existed (R1 L476). R2 finds a backup site about 30 miles away (R2 L544). |

---

## G7 by pick and quadrant

*Every contribution is a statement about Kunlun, adjusted to Kunlun (a robot-only city at its height, Census I, ~4,093 m, monthly means
−34.9 °C to −64.2 °C, air "essentially devoid of moisture", one of the nation's two deep seed archives kept as a catalog: spine §1.1,
L151). "Bears on" names the spine row or list item and how. The whole unit shares G3's archive root (spine L151), so any contribution
that only restates rows 14 or 17 counts once with G3 (list item (g)); the unit's independent weight is in its divergences.*

### Pick 34 · Svalbard Global Seed Vault

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 7 | **STRENGTH** | **The cold the vault must buy, Kunlun's archive has for nothing.** The vault keeps seed at −18 °C inside rock that sits near −3 °C, its cooling on local power (unverified), and its repair moved the technical installations out of the tunnel "to cut heat loss". Kunlun's warmest monthly mean (−34.9 °C) lies below that storage figure in every month, so the one running cost of the pick's store, holding it below −18 °C, is done at Kunlun by the site. **Divergence stated:** the pick's store is cold by machine; Kunlun's is cold by place. | R1 L34, L49 (UNVERIFIED), L64; R2 L25 | Row 1, row 17, CF-1: **SUPPORTS**, and sizes the margin | (1) The archive needs no cooling supply. (2) So it does not draw on the supply that pays the residents' warmth and charge (row 8); the pick shows the reverse pressure: the keepers' warm activity is what the store must be kept from (R2 L25). (3) So at Kunlun the archive and the keepers' warm spaces stand in tension of heat, not of supply. *Physical inference; the layout is unwritten (row 49); Step 3 checks an unheated store's temperature against the site mean (HF-6).* |
| 8 | **DEFICIT** | **The store does not renew what it holds.** The host does no viability testing or regeneration; regeneration is the depositor's, and the host's liability excludes its cost. Adjusted: seed kept by Kunlun's cold still ages, and on admitted lines the site gives no warmth or moisture of its own (rows 6–7); the pick's model puts the regrowing with whoever deposited, outside the store. Whether Kunlun's archive regenerates at all is unwritten (REQ-1). | R1 L23, L24 | Row 40: **SUPPORTS** ("what renews it is not in it"); row 15: **ADDS**; Step 1 row 75 (the archive written only from the deposit side, spine L270): **ADDS** the other side | (1) The archive keeps but does not renew. (2) Renewal falls to depositors or other places; the first withdrawal came after loss elsewhere (R1 L47). (3) The archive's long-run worth rests on work it does not do. *The research carries the withdrawal case; a redeposit of regrown seed is UNVERIFIED (R1 L47).* |
| 9 | **STANDING COST** | **The record and the building, not the holding, are the continuous work, and they are two named trades.** Two databases on separate servers, backed up daily to two places; every box numbered, photographed and confirmed to its depositor; regular openings (69 to the end of 2025); the building's caretaker a separate public body, monitoring continuously and escorting all work. Adjusted: at Kunlun the cataloging and the care of the store are the archive's costs; the pick shows them held by two different trades. **Divergence stated:** the pick's keepers fly in for openings and none lives on site; Kunlun's keepers are its residents. | R1 L39, L41, L42, L45; R2 L21, L30 | Row 17: **SUPPORTS** (only the cataloging costs); list item (e): **ADDS** (a named, visible, split trade) | (1) The record regenerates daily. (2) It is paid by a small named trade, the building by another. (3) Silent in the research. |
| 10 | **GRUDGING TOLERANCE** | **Residence that follows the work.** In the host town living there is permitted, but there is "no social assistance" and residence presupposes a place to live and self-support; most housing comes with a job, and losing the job loses the housing. There it is a rule (a policy, which `02` §3.3 sends to Phase 7). Adjusted: only the **shape** transfers, a place where nothing holds a resident who has no work; at Kunlun no such rule is written. | R1 L50; R2 L40 | Row 19: **SUPPORTS** the shape, **NARROWS** its form (unwritten shape at Kunlun, not policy); with `DR-147` item 1 the free share it rests on is §22's 43.6%, not 69.8% | (1) The non-working resident has no place. (2) In the pick she leaves: about a quarter of the town changes each year, "the air of a camp" (R2 L37). (3) **Does not follow at Kunlun:** turnover rests on a short-staying population, and Kunlun's founding generation can still be resident at the height (spine L152); leaving is unwritten (spine SP-11). |

### Pick 35 · Arctic World Archive

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 11 | **STRENGTH** | **A record kept by the place alone.** The vault is "cool, dry and dark" and "needs no electricity now or in the future"; its environment "completely passive", its film "an immutable medium", written once. The mine is about −4 °C. Adjusted: Kunlun's cold, dark and still dry air are far deeper than the mine's, so a non-living record set down at Kunlun (film, cores, paper, data) is kept by the site with no supply. | R1 L124, L147, L155; R2 L158 | Row 1, row 37, row 55 ("the city's past cannot be lost by neglect"), axis row 64 first half: **SUPPORTS** | (1) The record needs no power. (2) Retrieval is by hand from the store, with a write latency of five to six months between deposits (R2 L159): cheap to keep, slow to use. (3) So the cost sits with access, which is the keepers' side (CF-1). |
| 12 | **DEFICIT** | **A kept record cannot update itself and must carry the means to read it.** Each deposit is "a dated snapshot"; every reel carries a human-readable index and guide. Adjusted: Kunlun's inherited records came with no one who had done the work (row 21); the pick shows the deficit a passive record carries and the keepers' answer, writing the reading guide into the record itself. | R1 L145, L155, L164 | Row 21: **SUPPORTS**; row 59's capacity half: **ADDS** (a record designed to be read by someone who never learned the practice; for Step 3.6, HF-7) | (1) The record answers only the questions it was written for. (2) A reader without the practice relearns from what the record carries. (3) Where no guide was written, a technique is misread and repeated faithfully (row 21's own characteristic failure). |
| 13 | **STANDING COST** | **Passive is not upkeep-free, and inherited industrial infrastructure costs without return.** The survey found ammonia about six times the mainland averages and "visible fungal growth on the plywood floor of the storage container", with a recommendation to replace it with steel; the mining structures around the archive need "near-constant upkeep", generate no revenue, and knowledge of them "is being lost". Adjusted: Kunlun's inheritance holds "provided it's maintained" (row 22), and its founders took infrastructure with no one who had run it (row 21). **Divergence to check:** whether Kunlun's far deeper cold removes the decay the mine showed is a Step 3 physics question (HF-6). | R2 L150, L161 | Row 22: **SUPPORTS**; row 21: **SUPPORTS** (knowledge lost with the workers); row 17: **NARROWS** (the cold keeps, but the store's own materials still need inspecting) | (1) Upkeep never ends. (2) At the pick it is paid by a visitor tax (R2 L161, UNVERIFIED). (3) Kunlun hosts no human visitor (brief §4 item 2), so its payer stays unwritten (row 43). |
| 14 | **GRUDGING TOLERANCE** | **Silent in the research.** The pick's access terms (filming only when accompanied, access only through paid packages) are rules, which go to Phase 7 under `02` §3.3, not to this frame. | R2 L189 | — | — |

### Pick 36 · Vavilov Institute collection in the siege of Leningrad

*Sensitive history (the rounds' own caution, R1 L204, R2 L246): starvation deaths among the institute's staff. Only mechanisms are carried.*

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 15 | **STRENGTH** | **A keeping held without outside enforcement, by the keepers' own written rules.** The city's food commissioner wrote that the staff "could have dealt with the collection as they saw fit, and no one would have asked them"; the institute's own management set and enforced the access rule (sealed rooms, group entry, keys in a safe, weekly checks) from its own 1941 orders. Also: today's working seed room "does not depend on any electricity or equipment". Adjusted: Kunlun does its function by disposition (CF-4), and under `DR-147` item 1 its mandated share is §22's 26.2%, which may be a share the city mandates for itself (spine L297–299). The pick is a real keeping an outside authority forgot, held by an internal mandate. **Never a heritage:** the mechanism may be the city's own, never inherited (brief §4 item 5). | R1 L223, L224, L266, L273 | CF-4 and list item (b): **ADDS** a mechanism for "the city mandates itself"; row 47 (no author): **NARROWS** (the author can be the keepers' own rules); row 1: **SUPPORTS** (storage without power) | (1) No outside enforcer. (2) The keepers' own rules held it. (3) It came through with losses, about 10% of the grain dead (R1 L213): a self-held keeping is held, not lapse-free. |
| 16 | **DEFICIT** | **Living holdings die without their practice, and what cannot be frozen cannot be kept by cold.** The potato collection had to be planted every season of the siege; collections handed elsewhere for lack of specialists "quickly lost the original stock"; the tuber basement "never dropped below zero"; most of a fruit station's varieties produce no seed that survives freezing, so a frozen vault could not take them. Adjusted: Kunlun's free cold keeps what tolerates freezing at rest; whatever must not freeze would cost warmth there, and whatever must be regrown needs growing ground the site does not give (rows 6–7). Kunlun's archive is written as a **seed** archive (spine L151), so this narrows what it can hold more than what it does. | R1 L228, L233, L235, L271; R2 L258 | Row 1, CF-1, axis row 64: **NARROWS** ("what lies still" is what keeps at rest when frozen); rows 21 and 40: **SUPPORTS** (a holding without its practice loses its stock) | (1) A collection splits into what freezes and what does not. (2) The unfreezable part would compete with the residents' warmth (row 8). (3) So the archive's free side is the seed, not the collection as a whole. *Provisional: the archive's contents beyond seed are unwritten (REQ-1).* |
| 17 | **STANDING COST** | **When warmth is scarce, the keeping's day gathers in the one warm room.** Room 12 was the only warm room (+10 to +16 °C), with the duty beds, the alarm and shelling log, and the only working telephone switchboard; 3–5 staff stood 24-hour duty from there. Adjusted: at Kunlun warmth, not food or space, is the scarce thing (spine L461, row 8); the pick is a real case of a keeping whose record and line out were kept where the warmth was. A candidate for Phase 4 (HF-9), **not a layout** (row 49 unwritten). **What does not transfer:** the pick's core tension, a holding edible to starving keepers, is absent: Kunlun's residents run on electric charge from the supply (brief §4 item 12), so the seed is not their sustenance (Cautions). | R1 L224, L225; R2 L276 | Row 8: **ADDS** a real comparable; row 49: pointer only | (1) Activity concentrates where warmth is paid. (2) The log and the contact line are kept there. (3) The keeping's record and contact live on the keepers' warm side, not in the cold store (CF-1). |
| 18 | **GRUDGING TOLERANCE** | **The keepers' cost read as their chosen virtue.** In the institute's own words, staff "did not use the grain and seeds … They chose torment and death to keep the priceless Vavilov collection"; no one outside required it (R1 L273). Adjusted: Kunlun's keepers pay in warmth, charge and stillness outdoors, never hunger; what transfers is `02` §3.2's stronger answer, a cost the place imposes that is told as the keeper's own choice. | R1 L273; R2 L287 | Row 12 and CF-3: **SUPPORTS** (the cost reads as personal choice); row 19: **SUPPORTS** | (1) The keepers bear the cost. (2) It is told as their choice. (3) So no one asks the place's shape to change: the shadow has no author. *The research carries the framing (R2 L287); the third step is `02` §3.2's own reading.* |

### Pick 37 · Millennium Seed Bank, Wakehurst

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 19 | **STRENGTH** | **Seed keeping built for places with power problems, and both of its levers lie on Kunlun's side.** The method is "deliberately low-tech so partners with limited resources or power problems can take part"; the vault is at −20 °C; "For every 1% drop in moisture and every 5 °C drop in temperature, a seed's life can roughly double." Adjusted: Kunlun is colder than −20 °C every month and its air is essentially without moisture (L153), and its scarce thing is warmth and charge (row 8): a low-power seed method fits it. **The rule's reach below −20 °C is not in the research** (Cautions). | R1 L329, L338, L360 | Row 1: **SUPPORTS**; row 6: **CONTRADICTS** (no moisture as an advantage to the archive; conflict for Stage B, Q-2); row 8: fits | (1) Seed lasts longer. (2) The archive's recurring work (retests, R1 L338) is paced by the seed's aging, which the site slows. (3) Silent in the research: by how much at −54 °C is not given. |
| 20 | **DEFICIT** | **Does not apply here, because** the pick's chief limits are cross-border (bilateral access-and-benefit agreements that "often don't capture all stakeholders", export law, seed staying in its country of origin), and Kunlun's archive is one of the **nation's** two deep seed archives. | R1 L322, L324; spine L151 | — | — |
| 21 | **STANDING COST** | **The catalog carries provenance and terms, and it is the keepers, not the store, that are cut under strain.** For each item the records keep consent documents, date of legal export, origin, provider and terms; every accession is dried, cleaned, X-rayed, germination-tested ("our last and most important process"), retested every 10 years and regenerated at 75% of initial viability. In 2014 a deficit put about 125 science and public-engagement posts up for cuts; the store stayed. Adjusted: Kunlun's catalog (spine L13 as row 17 cites it) is a record of where each holding came from and on what terms, plus a recurring test; when the city is short, the cataloging is what can be cut without anything breaking. | R1 L323, L338; R2 L345 | Row 17: **SUPPORTS** and fills its content; CF-2's third order ("in a lean winter the record is the one thing that can be cut"): **SUPPORTS**; row 55: **SUPPORTS** | (1) The catalog regenerates every test cycle. (2) Under strain its people are cut, while the store stays. (3) The gap shows later (the chosen half lapses, row 55): spine's own reading, which the research supports at (2). |
| 22 | **GRUDGING TOLERANCE** | **Does not apply here, because** the pick's tolerance-shaped material is public-facing (visitor rules, glass-walled labs for a paying public, the host village's leisure), and Kunlun can host no human public (brief §4 item 2). | R1 L345, L355 (UNVERIFIED); R2 L373–382 | — | — |

### Pick 38 · National Laboratory for Genetic Resources Preservation, Fort Collins

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 23 | **STRENGTH** | **(i) Dry air is what the pick chose its site for.** "The dry climate was a primary reason" for siting it; at about 30% relative humidity "seed drying takes little effort". Adjusted: Kunlun's air is "essentially devoid of moisture" (L153; spine row 6), the condition the pick sought. **(ii) The trade teaches itself.** Long tenures (two staff of 19 years, one of about three decades), and the staff built free online genebank training because "it is difficult to find training opportunities in university settings". Adjusted: at Kunlun the remedy for the missing practice is, on pick 4's note, not a university setting (row 25); here a keeping trade forms its own practitioners outside one. | R1 L413; R2 L455, L462 | (i) Row 6: **CONTRADICTS** (a deficit with no consequence becomes a strength for the archive; Q-2), row 1: **SUPPORTS**; (ii) rows 25 and 61: **NARROWS** (a teaching that is not a university setting), row 59's capacity half: **ADDS** | (i) (1) Drying costs little. (2) The site's gifts to the archive pile up on the holdings' side (cold, dry, still), not the keepers'. (3) CF-1 sharpens: the place serves the holdings and charges the keepers. *Relative against absolute humidity, and indoor drying conditions, are Step 3 physics (HF-6).* (ii) Silent past the second order. |
| 24 | **DEFICIT** | **Does not apply here, because** the pick's deficits are hazards (tornado and flood; samples kept above the worst expected flood; the 1997 campus flood; a dam break) with no counterpart in Kunlun's physical lines: winds of 3–5 m/s at a wind minimum and about 18 mm water equivalent a year (spine §1.1). | R1 L415, L434; R2 L455 | — | — |
| 25 | **STANDING COST** | **A cryogenic strand costs refills forever, wherever it is.** Cryotanks refilled weekly; oxygen in the cryo vault monitored continuously; the conventional vault at −18 °C, the cryogenic at −196 °C or about −156 °C in vapor; the vault locked every night. Adjusted: Kunlun's free cold (record low −77.0 °C) is far warmer than cryogenic, so anything its archive held in liquid nitrogen would cost exactly as anywhere. Whether Kunlun's archive has such a strand is unwritten (Q-3). | R1 L407, L420; R2 L455 | Row 1, CF-1, row 17: **NARROWS** (the free cold covers the conventional regime, not the cryogenic) | (1) A weekly refill that never ends. (2) Paid by a named small trade (a technician fills the tanks, R1 L420). (3) A cryogenic holding fails by **collapse** when the refill fails (pick 39, R1 L489): row 54's imposed failure mode, on an object the spine has as lapse-only. |
| 26 | **GRUDGING TOLERANCE** | **Silent in the research** for the laboratory: no staff behavior code found; its visitor rules are policy. The host city's tolerance-shaped material (occupancy and party rules, exclusion history) is human, policy and history, and is not carried. | R2 L492–495 | — | — |

### Pick 39 · Frozen Zoo, San Diego

| # | Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Bears on, and how | Third order |
|--:|---|---|---|---|---|
| 27 | **STRENGTH** | **Keeping for a use not yet known.** The founder's rule: "You must collect things for reasons you don't yet understand." Cells frozen in 1980 were cloned in 2020; cells frozen in 1988 gave a clone in 2020 carrying three times the living population's unique variation. The catalog's entries are individuals. Adjusted: Kunlun ranks first the work nobody above it asks for (row 13) and keeps a catalog (row 17); the pick is a real keeping whose founding rule is that the use comes later. | R1 L475, L476, L501, L502 | Row 13 and CF-4: **SUPPORTS** (keeping by disposition, without a present need); row 14: **SUPPORTS** | (1) The value arrives decades later. (2) The keeping cannot be justified by present use. (3) For long-lived keepers the later use may fall inside one keeper's working life (the pick's curator served about 40 years, R1 L483). *Provisional: robots' lifespans rest on frame RF-4, reserved.* |
| 28 | **DEFICIT** | **A cell archive fails all at once when its equipment fails.** Storage in liquid nitrogen at about −320 °F; a predecessor's mechanical failure "destroyed 300 samples, 'a year's work'"; a backup site about 30 miles away. Adjusted: Kunlun's free cold is not cryogenic (item 25), so a cell archive there would carry this deficit unchanged; and the site gives no power of its own (row 7). | R1 L482, L489; R2 L544 | Row 7: **ADDS**; row 54 (collapse against lapse): **ADDS** (the archive could hold both failure modes, on two kinds of holding) | (1) Equipment failure. (2) Loss of a year's work at once. (3) Answered by a second site: duplication (convergence item 32). |
| 29 | **STANDING COST** | **The catalog grows only by continuous skilled work.** About a month of culture per sample; 250–350 added a year; intake from deaths and veterinary exams; hand-written labels moving to barcodes; a team of four. Adjusted: at Kunlun the cataloging is the cost (row 17), paid by a small named trade. | R1 L482, L483, L487 | Row 17: **SUPPORTS**; row 55: **SUPPORTS** | (1) Growth is labor. (2) A small named trade pays it. (3) When attention lapses, intake stops first and nothing breaks: the catalog simply stops growing (row 55's lapse). |
| 30 | **GRUDGING TOLERANCE** | **Vocation as the keeper's price.** At the host organization, keepers' union wages sat below a county living-wage estimate, and a keeper said: "This is a career for me — it's my life's goal … it's been such a disappointment that they won't pay me a living wage." Adjusted: Kunlun has no wages on any admitted line; the shape that transfers is a keeping in which the keeper's devotion is what lets the cost go unnamed. *The speaker is a park keeper of the host organization, not Frozen Zoo staff (Cautions).* | R2 L562 | Row 12, CF-3, row 19: **SUPPORTS** | (1) Devotion makes the work possible. (2) Its cost reads as the keeper's own choice. (3) The cost became visible only when named collectively (a union and a rejected offer, R2 L562). |

*G7 (unit K07) by quadrant: STRENGTH 7, 11, 15, 19, 23, 27 (6) · DEFICIT 8, 12, 16, 28 (4) · STANDING COST 9, 13, 17, 21, 25, 29 (6) ·
GRUDGING TOLERANCE 10, 18, 30 (3) · does not apply 20, 22, 24 (3) · silent 14, 26 (2).*

---

## Convergence inside this unit

*`DR-141` item 3 (brief §4 item 15): unconnected places doing the same thing for the same reason count each; places sharing a root count
once. Connection checked from the rounds only.*

| # | Practice | Picks and lines | Same reason? | Connection, checked | Counts |
|--:|---|---|---|---|---|
| 31 | **Living holdings are retested and regrown even when kept cold** | 34 (regeneration left to depositors, R1 L23); 36 (potatoes planted every season; 100,000 accessions sent out for regeneration, R1 L233, L235); 37 (retest every 10 years, regenerate at 75%, R1 L338); 38 ("keep it alive", retested over time, R1 L420) | Yes: the material ages and dies | 34, 37 and 38 share a root: 38 sends duplicates to 34 (R1 L407); 38's native-seed partner program began with 37's parent (R1 L422); 34's co-funder's head campaigned for 36's station (R1 L40, L277), a later tie, not the origin of 36's practice (siege, 1941–44) | **Two** (the genebank network once; the institute once) |
| 32 | **Safety duplication: no single store is trusted** | 34 (the third copy, R1 L22); 36 (an airlifted full duplicate; potatoes in two parallel plots, R1 L212, L233); 37 (up to half duplicated; two banks duplicating each other, R1 L324, L358); 38 (the national backup, itself duplicated onward, R1 L407; R2 L450); 39 (a backup site, R2 L544) | Yes: loss at one site | 34, 37, 38 share the network root; 36's siege duplication is independent in origin; no connection of 39 to the others is found in the rounds | **Three** · bears on spine L151 ("one of the nation's two deep seed archives") |
| 33 | **A holding kept with no power supply** | 35 ("needs no electricity", R2 L158); 36 (the seed room "does not depend on any electricity or equipment", R1 L266); 37 ("deliberately low-tech" for "power problems", R1 L360) | Yes: a store that needs no supply cannot fail by supply (35, 36 stated; 37 stated as partners' power problems) | 35, 36 independent; 37 in the network | **Three** · row 1, CF-1, row 55 |
| 34 | **The holding's value arrives on a later, unforeseen need** | 34 (first withdrawal, after loss elsewhere, R1 L47); 38 (a decade's screening found aphid resistance, R1 L423); 39 (clones from cells frozen decades earlier, R1 L476, L501–502) | Yes | 34 and 38 connected (R1 L407): once; 39 independent | **Two** · row 13, CF-4, row 14 |
| 35 | **The keepers' cost is read as chosen devotion** | 36 (R2 L287, with R1 L273); 39 host (R2 L562) | Yes, on different objects (hunger; wages): devotion to the work above its price | No connection in the rounds | **Two** · row 12, CF-3, `02` §3.2 |
| 36 | **The keeping trade trains its own practitioners** | 38 (GRIN-U, R2 L462); 37 (3,000+ scientists trained, R1 L331); 39 (a cell-culture training workshop, R1 L496); 36 (a detailed written report after every expedition, R2 L268) | **Not established:** only 38 states the reason (no training in university settings); 37's partners and 39's need for new scientists (R1 L505) are other reasons or unstated | 37 and 38 connected | **Candidate only**, not counted |
| 37 | **Care of the store split from care of the holdings** | 34 (a state property body as caretaker, a separate operator for the seed, R1 L39); 35 (security by the mine owner, R1 L159) | Yes | **Shared root:** the same town, and 34's forerunner first stored seed in 35's mine by agreement with the same mine owner (R1 L46) | **One** · list item (e) |

---

## What the unit could move in the spine

*A proposal for Stage B, never a rewrite.*

| # | Spine part | What K07 would move, add or leave standing | Grounds |
|--:|---|---|---|
| 38 | **Rows 24–27 (G7's provisional profile)** | **Add, not replace.** Row 24's strength ("precision instruments kept working where conditions are worst") gains an archive strand: the site's free cold below every storage figure, and dry air. Row 25's university note gains a real alternative, a trade that teaches itself. Row 26's operating burden gains named, visible upkeep (refills, monitoring, a caretaker body). **Row 27 (G7's grudging tolerance, silent) gains two provisional entries.** | Items 7, 19, 23, 9, 25, 13, 18, 30 |
| 39 | **List (a), the grudging-tolerance quadrant** | **Adds** two shapes: the keepers' cost read as devotion (items 18, 30; convergence 35, two independent), which strengthens row 12's and CF-3's shadow; and residence that follows the work (item 10), which strengthens row 19. Both are shapes, not written Kunlun costs; neither is a prohibition. | `02` §3.2; R2 L287, L562; R1 L50; R2 L40 |
| 40 | **List (b), CF-4 and row 13** | **Adds evidence, decides nothing.** A keeping held by the keepers' own rules when no outside authority asked (item 15) fits CF-4's open reading "the city mandates itself" (spine L297–299), which `DR-147` item 1 (§22's 26.2% mandated) makes live; the national-host form (items 7–9: a ministry owns, funds and is liable, R1 L39) fits the other. A keeping for a use not yet known (item 27) supports row 13's "work nobody above it asks for". CF-4 is re-read against §22 at its source (REQ-2). | R1 L39, L224, L273, L476; entry 7 L2100–2101 |
| 41 | **List (c), the supply's address (row 56)** | **Leaves it standing.** The unit shows that holdings can be kept with no supply (convergence 33) and that the keepers cannot; it gives no line on Kunlun's supply. One unverified host-town line (solar and batteries of little help in a roughly four-month dark, R2 L44) is held as a reserved finding (RF-3). | R2 L44 (UNVERIFIED) |
| 42 | **List (d), rows 21, 25, 59, 61** | **Moves row 61's diffuse address toward a candidate:** a keeping practice formed inside the trade (item 23 (ii)) and a record that carries its own reading guide (item 12), both for row 59's capacity half at Step 3.6. Row 21's deficit is **supported**: a collection without its specialists "quickly lost the original stock" (item 16). | R1 L145, L235; R2 L462 |
| 43 | **List (e), rows 9 and 26** | **Adds:** keeping stored material costs named, visible, small trades (a caretaker body; a tank-filler; a curator team of four), not a distributed cost. | Items 9, 25, 29; convergence 37 |
| 44 | **List (f), the shape (rows 51–52)** | **Probably leaves F's label standing (cost-dominant); proposes a recount.** Strengths added: the free cold sized against storage figures (item 7), dry air for the archive (item 23 (i); a conflict with row 6). Costs added: regeneration (item 8), the catalog's content (item 21), and, only if a cryogenic strand exists, refills (item 25). A candidate deficit is added (item 45). **W is unchanged:** it withholds the institutions, and every K07 finding runs through the archive. | Spine L345–358 counting rule |
| 45 | **The deficit addresses (rows 56–62)** | **A candidate new deficit:** *the archive cannot renew its holdings on its own site* (items 8, 16; convergence 31). **Address: in the parent, or with the depositors (PROVISIONAL)**, on the pick's two real models (regeneration by the depositor, R1 L23; regeneration sent out to stations, R1 L235). It would make the "in the parent" addresses three, sharpening row 62's warning that one habit of under-reporting would hide them together. Whether Kunlun's archive regenerates is unwritten (REQ-1). | R1 L23, L235, L338 |
| 46 | **The named axis (row 64)** | **Narrows its first half; keeps the wording.** "What lies still" is kept for nothing **only if it keeps at rest in the site's cold and dryness** (dry seed, film, cores, data). Living material that ages and must be retested or regrown, or must be held cryogenically or kept from freezing, belongs to "everything that must keep running". **So the seed archive straddles the axis:** its storage is free, its viability is not. The wording needs no change, since it names neither the seed nor the archive. | Items 7, 16, 21, 25; Q-1 |
| 47 | **Row 6 (no moisture)** | **Moves from a deficit with no consequence toward a conflict:** for the archive, dry air is a strength (items 19, 23 (i)). Run the both-are-true test: one property (dry air), two objects (residents, for whom no admitted line gives a water need; seed, for which dryness lengthens life). | R1 L338, L413; Q-2 |
| 48 | **List (g), the shared-root check** | Roots in this unit: the genebank network (34, 37, 38) **once**; 35 shares a site and a mine owner with 34 (R1 L46, L128), counted once for the custody split; 36 and 39 independent. **The whole unit shares G3's archive root** (spine L151): items that only restate rows 14 or 17 count once with G3. K07's independent weight is in items 16, 23 (i), 25, 28 and convergence 31: what the cold does **not** keep, and the dry air. | R1 L40, L46, L128, L277, L407, L422 |

---

## Cautions

| # | Kind | Caution |
|--:|---|---|
| 49 | **Transcription** | Pick 36 as a siege in costume: starving keepers guarding food. **Not carried.** Kunlun's residents run on electric charge (brief §4 item 12); its seed is not their sustenance. Only two mechanisms transfer: rules held without outside enforcement (item 15) and a cost told as chosen virtue (item 18). |
| 50 | **Transcription** | Pick 36's "Vavilov traditions" (R2 L268) are a continuous tradition handed person to person. Kunlun inherits records, research and equipment, **never a continuous tradition** (brief §4 item 5; row 21). The expedition-report habit may enter only as the city's own practice, at Step 3.6. |
| 51 | **Vivid details that do not follow** | The host towns' material: the polar town's alcohol quota, firearms and polar-bear rules, shoes off against coal dust, high turnover and families leaving at 16–17 (R1 L71; R2 L37, L42, L82–85); the seed bank's village showground, antiques fair and pubs (R2 L373–382); the laboratory city's breweries, bicycles and occupancy rules (R1 L429–430; R2 L493); the zoo park's safaris and festivals (R2 L569–571); cloning (R1 L501–503). They rest on human residents, wildlife, coal or a paying public that no Kunlun line gives. The drinking scene and festivals also wait for the cultural synthesis (brief §4 item 12). |
| 52 | **Sensitive histories** (as the rounds report them) | The siege deaths and hunger crimes (R1 L204–259; R2 L246, L286); the 1991 mine death (R2 L152; the name withheld by the round); discrimination against beet-worker families (R2 L463–464); the 1878 eviction of the valley's band (R2 L560); a wage dispute (R2 L562). None is carried; item 30 uses the wage line only for its shape. |
| 53 | **UNVERIFIED lines a contribution leans on** | The vault's cooling power source (R1 L49) and its post-2023 power (R2 L44, NOT FOUND); the service building's completion (R2 L25); the heritage upkeep's visitor tax (R2 L161); visitor rules at the seed bank (R1 L355). Each is marked where used; none carries a contribution alone. |
| 54 | **Rule extended beyond the research** | The seed-life rule ("every 5 °C drop … roughly double", R1 L338) is quoted from a news report at a −20 °C vault. Its reach to −54 °C is **not in the research**; no lifetime is computed here. |
| 55 | **Physical inferences for Step 3** | An unheated store's temperature against the site's monthly means (item 7); relative against absolute humidity and indoor drying (item 23); whether material decay seen at about −4 °C occurs at Kunlun's cold (item 13). All are inferences from research plus spine lines, not research about Kunlun. |
| 56 | **Speaker caution** | Item 30's quote is a park keeper of the host organization (R2 L562), not Frozen Zoo staff; the shape is used, not the speaker's job. |
| 57 | **Source caution in the rounds** | One search result for pick 39 carried instructions aimed at AI summarizers; the researcher ignored it and used nothing from it (R1 L527, L548). Nothing here rests on it. |
| 58 | **WANTED documents that would change a contribution** | Harrison 2017 and *Heritage Futures* (fieldwork at the vault and its operator; R1 L553, R2 L646): would test items 9–10 and the custody split. The archive foundation's statutes and board (R2 L650): would test item 40's authorship reading (RF-5). Kew's model agreements (R1 L561; R2 L652): would test item 20. The zoo alliance's science pages on the backup site (R2 L655): item 28. Any independent piqlFilm test (R2 L650): item 11's lifetime. |

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-1 | **Step 2 amendment** | The named axis's first half narrowed: the cold keeps for nothing only what keeps at rest when frozen and dry; the seed archive straddles (storage free, viability not). Wording unchanged. | Item 46; Q-1 |
| HF-2 | **Step 2 amendment** | Row 6 against the archive's dry-air strength: run the both-are-true test (one property, two objects). | Items 19, 23, 47; Q-2 |
| HF-3 | **Step 2 amendment** | Candidate deficit "the archive cannot renew its holdings on its own site", address in the parent or with the depositors, PROVISIONAL; recount row 62. | Items 8, 16, 45 |
| HF-4 | **Step 2 amendment** | Two grudging-tolerance shapes for G7 (row 27): the keepers' cost read as devotion; residence that follows the work. | Items 10, 18, 30, 39 |
| HF-5 | **Step 2 amendment** | CF-4 re-read against §22 (`DR-147` item 1) with the self-held keeping (item 15) and the keeping for a use not yet known (item 27) as real forms of "the city mandates itself". | Items 15, 27, 40 |
| HF-6 | **Step 3** | Physics checks: an unheated store at Kunlun against the site's monthly means; absolute humidity and indoor seed drying; material decay at deep cold; seed longevity below −20 °C. | Items 7, 13, 19, 23; Cautions 54–55 |
| HF-7 | **Step 3** | The Unrecognized Instrument (Step 3.6) on row 59's capacity half: a record that carries its own reading guide (item 12); a trade that trains its own (item 23 (ii)); a written report after each expedition (R2 L268), as the city's own, never inherited. | Items 12, 23, 42 |
| HF-8 | **Step 3** | What Kunlun's archive holds (seed only, or also a cryogenic or unfreezable strand), whether it regenerates and where, and its outflow rule (Step 1 REQ-6, as the spine carries it, L491). | Items 8, 16, 25; REQ-1; Q-3 |
| HF-9 | **Phase 4** | The warm room as the keeping's center: a real comparable for warmth as the scarce thing (row 8), written as daily life, never as a layout. | Item 17 |
| HF-10 | **Phase 7** | Real forms of an internal mandate (sealed rooms, group entry, keys held, a health-watch committee, R1 L224, L231) for the keepers' own rules; and a place closed to a category of people by a safety decision (the vault closed to all but staff for 12 months by the local fire authority, R1 L61) beside `DR-148` item 3's safety reading of the ban. Law waits for the DCI. | Items 15; RF-2 |
| HF-11 | **Phase 2** | Rhythm only: a community that keeps a date by agreement against what the sky shows (the sun's-return gathering stays on 8 March although part of the town sees the sun earlier, R1 L58), beside row 10's clock-kept night. The festival itself waits for the stage after the cultural synthesis (brief §4 item 12). | R1 L58; row 10 |

---

## Reserved findings, requests and questions for the developer

### Reserved findings (RF)
- **RF-1 — Pointers for the reserved question of how these robots handle death** (`DR-147` item 2, `DR-148`, `DR-149`; spine row 50).
  **Pointers only, never answers; no mechanism, rite, layout or monument is invented.** (a) A polar town's cemetery used only as an
  urn grove, burial only for those who were resident (R2 L88); the dying usually flown away (R1 L71, UNVERIFIED). (b) A memorial listing
  124 miners who died at work, with flowers left on Christmas Eve (R2 L152); a closure kept as "a dignified ending" (R2 L162). (c) A
  portrait gallery of the institute's siege dead inside its working building, and a cultivar named for its chief keeper (R1 L263–264).
  These bear on `DR-147` item 2 (d) and (e) and `DR-148` items 1–2, for the work `DR-149` places after the DCI. **Not adopted.**
- **RF-2 — A closure as a safety measure.** The vault was closed to all but its two operators for 12 months by the local fire
  authority after a security report (R1 L61). Bears on `DR-148` item 3 (the ban on human presence is a safety measure, not a memorial or
  a punishment). **Not adopted;** Phase 7 (HF-10).
- **RF-3 — Solar and batteries of little help in the polar dark** (R2 L44, UNVERIFIED). Would bear on the spine's RF-8 and row 56.
  **Not adopted.**
- **RF-4 — A community renewed only by arrival.** The polar host town has few elderly residents, sends births and complex care away and
  changes about a quarter of its people a year (R1 L48; R2 L37, L43). Would bear on rows 35 and 40, where renewal rests on frame AS-5,
  provisional. **Not adopted;** turnover does not follow for long-lived robots (item 10).
- **RF-5 — An archive that owns itself.** The film archive became "an independent, non-profit, and self-owning foundation" (R1 L123;
  R2 L149). A real form of row 47's "no author for anything the city keeps". **Not adopted;** statutes WANTED.
- **RF-6 — Two kinds of holding, two failure modes.** A store kept by the site fails by lapse; a store kept by equipment fails by
  collapse (items 25, 28; R1 L489). Would bear on row 54 if Kunlun's archive had a cryogenic strand. **Not adopted** (Q-3).

### Requests (REQ)
- **REQ-1 — Kunlun's own archive lines** (spec L5, L9, L13, seen here only through the spine, L151): what it holds, whether it
  regenerates, who deposits and who may withdraw. *Holds back:* items 8, 16, 25, 45; HF-8. *Sensitivity:* high.
- **REQ-2 — The industry sheet's §22, at its source** (`DR-147` item 1). *Holds back:* item 40 and HF-5. *Sensitivity:* high.
- **REQ-3 — The contract's G7 row (L250).** Cited through the spine only. *Sensitivity:* low.
- **REQ-4 — To the orchestrator: the graph hook** fired on Read calls; disregarded under `DR-145` item 2, with `DR-6`. Recorded so the
  carve-out stays visible. *Sensitivity:* low.

### Questions for the developer (Q)
*Every answer is a recommendation and PROVISIONAL until the developer rules.*
- **Q-1 — Does the seed archive sit on the free side of the named axis, or straddle it?** **Recommended answer (PROVISIONAL):** it
  straddles: its storage is kept by the cold for nothing, its viability is not (retests and regrowing). Keep the axis wording, which names
  neither, and record the straddle under it (HF-1).
- **Q-2 — May row 6 (no moisture) be read as a strength for the archive?** **Recommended answer (PROVISIONAL):** yes, as a conflict on
  two objects for Stage B's both-are-true test, pending Step 3's humidity check (HF-2, HF-6).
- **Q-3 — Does Kunlun's archive have a cryogenic or unfreezable strand?** **Recommended answer (PROVISIONAL):** write none; it is
  unwritten. If one is ever set, it pays refills or warmth like anywhere and fails by collapse, not lapse (items 25, 28; RF-6).
- **Q-4 — May a pick's host community be drawn on, or only the pick's institution?** **Recommended answer (PROVISIONAL):** both may be
  read, as `DR-138` item 2 allows, but only a mechanism that follows from Kunlun's own lines is carried; nearly all host-community
  material rests on human residents and does not follow (Cautions 51).

---

## PROOF blocks

*No positional line in any entry carries a name this brief forbids, so no EXEMPT line is needed and the blocks run in list order.*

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
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K07.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K07`: Kunlun, candidate list (seed banks and living-material archives)
LMID: - **#34** Svalbard Global Seed Vault // claim to test: A cold, deep backup of seeds deposited by many nations, where the host holds the building and the depositors keep ownership (K1, K8). // care: Obvious; its value is the deposit rules, not the image.
LLAST: - **#39** Frozen Zoo, San Diego // claim to test: A frozen cell archive as a catalog of living things (K8). // care: none
QUOTE: claim to test: A cold, deep backup of seeds deposited by many nations, where the host holds the building and the depositors keep ownership (K1, K8).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K07_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 569
L1: # Kunlun_K07 · Inspiration place research · Round 1 (seed banks and living-material archives)
LMID: ### F. NOT FOUND
LLAST: All six picks researched under the Round 1 brief and written up; every pick ticked only after its section was fully written. Finished 2026-11-29.
QUOTE: - **Why here:** "the dry climate was a primary reason" for siting the NSSL in Fort Collins; average relative humidity about 30%, so seed drying takes little effort.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K07_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 659
L1: # Kunlun_K07 · Inspiration place research · Round 2 (seed banks and living-material archives)
LMID: 
LLAST: All six picks researched under the Round 2 brief and written up; each pick was ticked only after its section was fully written. Finished 2026-11-29.
QUOTE: Staff built GRIN-U, free online genebank training, under a USDA NIFA grant, because "it is difficult to find training opportunities in university settings" (Gayle Volk).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
