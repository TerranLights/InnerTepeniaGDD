# Kunlun ULM Step 3, Stage 3B (Step 3 proper) — T8 Round 1, reader B

*Status: PROPOSED, not declared complete or ready. Every recommended answer is PROVISIONAL. Items are numbered from 101 in every
series (rows, Q, RF, REQ). "B3 F12" = bundle 3, finding row 12; "sp." = the spine (`02_Spine.md`); "am." = the Step 2 amendment
(`02.2_Step2_Amendment.md`). Standings are copied as each bundle gives them; none is raised.*

## 0 · Reading log

- Brief read whole. List file read with Read: 14 entries; the list and the brief agree on every entry and span.
- How the spans were read: the dispatch message asked for large files and spans in chunks so no Read is refused; every span was read in
  consecutive chunks that stay inside it (never outside an admitted range). This departs from standing line 2's "one Read per span" for
  the long spans only, at the dispatcher's instruction; recorded here so the verifier sees it.
- Entry 1 `Datasheets/Step_3.md`, whole: 13 lines (`wc -l` 13; `sed -n '13p'` returns the text; line 14 does not exist). First "# Kunlun —
  Datasheet · Step 3 (Research)"; middle line 7 "|---|---|---|"; last line 13 "names a real deficit to aim at, and Step 3 itself
  runs." It is dated: it says no research log exists and Step 2 has not run (live: both exist). Recorded at row 302.
- Entry 2 runbook 2569–2661 (93 lines). First "# Step 3 — Research, aimed at what Step 2 named"; middle line 2615 "the one least like the
  others. **Look at each pick ..."; last line 2661 blank (checked by `sed -n '2661p'`).
- Entry 3 generators 357–570 (214 lines). First "# 3. The capability frame — four quadrants"; middle line 463 "| **One absence** | One
  quadrant empty ..."; last line 570 blank (checked).
- Entry 4 spine, whole (762 lines; `wc -l` 762), five chunks. First "# Kunlun — ULM Step 2: the spine ..."; middle line 381 "     conditions
  their work needs.** On the cost-dominant question ..."; last line 762 "| SP-24 | **The EXEMPT mark ...". (An earlier note in this log
  gave the wrong middle line; corrected by `sed -n '381p'`.)
- Entry 5 amendment, whole (641 lines), six chunks. First "# Kunlun — ULM Step 2 amendment (Stage B2) ..."; middle line 321 "| 166 |
  **Row 55's third term** ..."; last line 641 "| *Slips corrected* | ...".
- Entry 6 Research_Logs `README.md`, whole: 135 lines (`wc -l` 135; line 136 empty by `sed`). First "# Research Logs — one per location";
  middle line 68 blank (checked); last line 135 "> prevent.*". (An earlier note in this log said 136; corrected.)
- Entry 7 rulings 2095–2121 (27 lines). First "## `DR-147` · ✅ **KUNLUN'S STEP −1 ..."; middle line 2108 "| | |"; last line 2121 "| **Files**
  | ...". Lines naming peoples or other places read as canon only.
- Entry 8 bundle 1, 41–54 + 269–542 (14 + 274 = 288). First line 41 "## Questions researched"; middle (144th) line 398 "| DE-4 | A
  separation distance ..."; last line 542 "*A REQ 1 is carried as Q-3. ...".
- Entry 9 bundle 2, 44–54 + 317–659 (11 + 343 = 354). First line 44 "## Questions researched"; middle (177th) line 482 blank (checked);
  last line 659 "  the list), and each is on the documents wanted list. ...".
- Entry 10 bundle 3, 54–73 + 320–618 (20 + 299 = 319). First line 54 "## Questions researched"; middle (160th) line 459 "## Dead ends";
  last line 618 "| 8 | Reliability L44 ...".
- Entry 11 bundle 4, 57–74 + 315–588 (18 + 274 = 292). First line 57 "## Questions researched"; middle (146th) line 442 "- **Scope, not
  contrast ..."; last line 588 "| REQ-6 | To the orchestrator, procedural ...".
- Entry 12 bundle 5, 49–66 + 312–638 (18 + 327 = 345). First line 49 "## Questions researched"; middle (173rd) line 466 "- **Scale:** every
  case is a site ..."; last line 638 "  unbooked keeping can be named or left open. ...".
- Entry 13 bundle 6, 37–50 + 269–493 (14 + 225 = 239). First line 37 "## Questions researched"; middle (120th) line 374 "| D11 | ...";
  last line 493 "| REQ-4 | To the orchestrator, procedural ...".
- Entry 14 bundle 7, 46–60 + 339–666 (15 + 328 = 343). First line 46 "## Questions researched"; middle (172nd) line 495 "| Heat kept away
  from a cold store ..."; last line 666 "| 9 | L44–46 (open items ...".
- All 14 entries read. Positional lines checked with `sed -n 'Np'` inside the admitted ranges; no other command was run on any file.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 (read first) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 | ✅ OPENED |
| 3 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 357–570 | ✅ OPENED |
| 4 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 5 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 6 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (`DR-147` to `DR-149`) | ✅ OPENED |
| 8 | `…/Kunlun/03.1_Step3_Bundle_1.md` | 41–54, 269–542 | ✅ OPENED |
| 9 | `…/Kunlun/03.1_Step3_Bundle_2.md` | 44–54, 317–659 | ✅ OPENED |
| 10 | `…/Kunlun/03.1_Step3_Bundle_3.md` | 54–73, 320–618 | ✅ OPENED |
| 11 | `…/Kunlun/03.1_Step3_Bundle_4.md` | 57–74, 315–588 | ✅ OPENED |
| 12 | `…/Kunlun/03.1_Step3_Bundle_5.md` | 49–66, 312–638 | ✅ OPENED |
| 13 | `…/Kunlun/03.1_Step3_Bundle_6.md` | 37–50, 269–493 | ✅ OPENED |
| 14 | `…/Kunlun/03.1_Step3_Bundle_7.md` | 46–60, 339–666 | ✅ OPENED |

**Not opened:** the bundles' search logs and provenance tables; the research log itself; the spec, contract, frame and Step 1; the
unit and group files; the city's culture, robot-culture, personality, megasheet and vision files; the symbol files; `Test_Runs/`; the
memory folder; graph output. No web search or fetch was run. The graph hook fired on every Read and was disregarded under `DR-145`
item 2, with `DR-6`. Lines in entries 3, 5, 7 and the bundles that name other locations were read as method or national canon only.

**Generators used** (the contract's rows as the spine cites them, spine L85–91, with the amendment's L48–53): **G2** (contract L245,
present) · **G3** (L246, present) · **G4** (L247, PARTIAL) as the three anchors · **G5** (L248, PARTIAL) and **G8** (L251, counted once,
downstream of G3) in support · **G7** (L250) as the whole researched pick list through the amendment's profile (`DR-138` item 2,
`DR-144`, `DR-146`) · **G6** (L249) absent, "none is sited here" · **G1** (L244) deferred to Phase 10, not opened (`DR-8`). The
bundles' comparables are real-world research for Step 3, not a new generator; comparables on the site's physics count once with G2.

---

## 1 · 3.1 Research the deficit

*Each deficit as the spine's §4 addresses it (rows 56–61) and as the amendment amends it, with the conflicts it carries. Findings keep
their bundles' standings. "Contrast" is what the real case writes against Kunlun.*

| # | Deficit (spine / am. rows) | What the bundles found (row: standing) | The contrast it writes |
|--:|---|---|---|
| 101 | **Supply: no local wind** (sp. 7, 56, RF-8; am. 25) | B3 F23 low wind (VERIFIED; each figure ONE SOURCE); F24 winter wind measured once (ONE SOURCE); F26 the site's power builders ruled wind out, a later 10 kW design expected about 1 kW, no measured result (ONE SOURCE); F27 turbines rated to about −30 °C running, −40 °C standing (VERIFIED); F28 power density 2–48% of a windier plateau site (ONE SOURCE, by hand) | A windier plateau site puts wind first in a least-cost model (B3 F30, ONE SOURCE); here the dark withholds wind twice, by speed and by cold (B3 chain 1) |
| 102 | **Supply: no sun in the dark** (sp. 7, RF-8) | B3 F33 summer sun is a working supply at the site, none in the polar night (ONE SOURCE at the site; the dark months' zero is canon); F35 a sun-heated high town keeps only a short-term heat store (ONE SOURCE) | Where the sun heats, the store is short; here the coldest months have no sun, so any store must span the dark (B3 RF-9) |
| 103 | **Supply: from beyond the site, through a store** (sp. 56, 44; am. 25, 55, 96, 97) | B3 F1 plateau stations supplied in summer only, stocked for the rest (VERIFIED); F2 bulk supply by a few multi-week summer hauls (VERIFIED); F9 the site's own platform ran the dark on a store laid in once a year and stopped when it ran out (ONE SOURCE); F10 an undersized store failed (ONE SOURCE) | A stored supply fails by exhaustion, late, on a date anyone could read (B3 chain 2): a visible form of a cost the spine found invisible (sp. 8) |
| 104 | **The cold does not keep a liquid store** (am. 55) | B3 F11 fuel stores must be kept warm below their freezing points (VERIFIED; the polar fuel's two figures ONE SOURCE each) | Against sp. 1: the cold keeps what lies still and dry, not a liquid reserve |
| 105 | **Warmth and charge are one supply** (sp. 8) | B3 F14 heat is the power plant's by-product (VERIFIED; module figures ONE SOURCE); B5 F55 waste heat warms polar stations (VERIFIED); B5 F56 a data center heated a town (ONE SOURCE) | One failure takes warmth and charge together; for a resident that is the cold file's death spiral (B3 chain 3, as the bundle cites it) |
| 106 | **A real culture that heats a still, cold, high place from outside** (sp. 65) | B3 F36 a high-plateau city's gas liquefied far away, carried in, piped to 98% of households, price held by a subsidy (ONE SOURCE); F38 mountain huts supplied by helicopter, closed in winter (ONE SOURCE); F39 a product pipeline onto a high plateau (ONE SOURCE); F40 a far-north annual delivery (ONE SOURCE); F41 a sealift as the yearly heating-fuel delivery (VERIFIED, practice) | Each has winter sun, an open season, or can close; Kunlun has none of the three (B3 divergences): only the mechanism carries, supply from outside on a window, priced at a multiple, held by a payer outside |
| 107 | **Supply bought dear** (am. 73) | B3 F6 delivered fuel costs a multiple of its price; air delivery burns more fuel than it carries (ONE SOURCE each) | am. 73 gains sourced comparables; figures never transferred |
| 108 | **In a shortfall** (am. 60) | B3 F8 power and homes kept first, other uses shed (ONE SOURCE each) | The matching priority at the city is warmth and charge for rest; the record's work is what is shed (B3 chain 6) |
| 109 | **Instruments draw on the supply too** (am. 66; CF-1) | B3 F22 instruments bring a stocked cryogen or an electrical load (ONE SOURCE each); B7 F2 instruments need heat to work (VERIFIED); B7 F1 ordinary electronics are graded no colder than −55 °C (ONE SOURCE) | Instruments are a warmth load beside the residents, peaking in the same dark months (B3 chain 10; B7 chain 1) |
| 110 | **Access in the dark** (am. 16, 34) | B3 F44–F46 the real site's runway is a summer object; access season about a month; no winter flights on the plateau (VERIFIED summer-only pattern; limits UNVERIFIED); F4 a traverse fleet protected to about −50 °C (ONE SOURCE) | In the dark, acute help comes overland on a closed road or not at all (B3 chain 9) |
| 111 | **The day's edges: sunless is not dark** (sp. 4, 57; CF-2; am. 33) | B1 F9 ~32 unbroken dark days for visible light, none below −18° (VERIFIED); F11 the polar night is mostly twilight with a daily noon swell (VERIFIED, midwinter figures; shoulders by calculation); F12 no dark at the equinoxes (ONE SOURCE) | The sky gives no sunrise, but a daily light rhythm runs through most of the polar night |
| 112 | **A non-solar sky rhythm** (am. 123, REQ-11) | B1 F14 a lunar month runs through the polar night, the moon up throughout for about 9–11 days of each ~27 (VERIFIED); F15 the moon brightens the sky in i-band, negligible in J/H (VERIFIED, mechanism) | am. 123 answered: a monthly beat exists for the made night to keep or use (sp. 10) |
| 113 | **A lit edge to the dark** (sp. 2, 4) | B1 F17 aurora in about 45% of night images, mostly low to one side (presence VERIFIED; rates ONE SOURCE) | The dark sky is not uniform; filters remove the main lines |
| 114 | **The observing year by band** (CF-2; am. 18, 146) | B1 F1 the site's case is optical, infrared, terahertz (ONE SOURCE); F2 terahertz transparency exceptional (VERIFIED); F4 terahertz best in winter by dryness (VERIFIED; year-round claim UNVERIFIED); F5 infrared beyond 3 µm all year (ONE SOURCE); F6 solar work in the polar day (VERIFIED); F10 near-infrared dark ~74–88 days (ONE SOURCE, with calculation) | The inverted year holds for observing by light only; its peak is about a month at midwinter, in the coldest, clearest stretch (B1 chain 4) |
| 115 | **Clear nights** (sp. 2, 14) | B1 F16 night sky cloud-free 83% of the time in 2017, over 90% in June (VERIFIED; single years, a scope) | A night is lost to the instruments' state more often than to the sky (B1 chain 6) |
| 116 | **A third clock** (sp. 10; am. 51) | B2 F19 contact windows set by orbits, starting earlier each day (VERIFIED); B1 F41 polar orbits pass over a near-pole station every orbit (VERIFIED) | The relay keeps time by passes, beside the made night and the observing night (B2 chain 3) |
| 117 | **The night shift elsewhere** (am. 51, 77, 103) | B6 F1 crews sleep by day at many observatories (VERIFIED); F2 the routine passed down inside one family of institutions (ONE SOURCE); F4 the night duty older than every pick (ONE SOURCE); F9 count 1, forced by the sky (UNVERIFIED, reasoned) | Where the sky alternates, rest is pushed into the day; at Kunlun the polar night leaves no day to push it into (B6 RF-1) |
| 118 | **Human presence** (sp. 5, 58; am. 32, 124) | B4 F3 the pressure altitude is about 4,390–4,540 m against 4,093 m (inputs VERIFIED; figure computed); F4 cold columns make the air thinner than the height (effect VERIFIED; each cause ONE SOURCE) | The early humans' deaths (`DR-147` item 2(c)) rest on a real gradient; for the residents altitude costs the body nothing (B4 chain 7) |
| 119 | **A closure for the excluded's own safety** (am. 118, 194, 215; RF-2) | B6 F39 a volcanic exclusion zone, enforcement hardened after deaths (VERIFIED); F40 a town closed for asbestos (VERIFIED); F41 one pick's island closed partly for people's safety (VERIFIED, two secondary sources); F42 reactor buildings worked by machines (VERIFIED; RESERVED); F43 a fetal-protection exclusion struck down (VERIFIED); F45 high-altitude work graded, no flat ban found (regime VERIFIED; ban UNVERIFIED) | Real closures keep holdouts, patrols or contests; Kunlun's rests on lethality and needs none (B6 divergences) |
| 120 | **The practice not handed down: records without the doing** (sp. 21, 59; am. 26, 139) | B5 F1 a laser could not be built from papers alone (ONE SOURCE); F2 a lost material's capability rebuilt, the loss of people complicating it (VERIFIED; the records claim CONTESTED); F3 a faithful record omitted an undocumented impurity (ONE SOURCE; reserved) | A record can be followed faithfully and still fail where it omits what nobody knew mattered (B5 cause 2) |
| 121 | **Records plus a test rebuild a practice** (sp. 59 capacity half) | B5 F4 a calculating engine built from insufficient drawings works (VERIFIED); F12 a galley built from texts, learned at sea (VERIFIED); F5 a ship museum tests reconstructions by sailing (ONE SOURCE); F6 telescope makers learned from print, then a teacher (ONE SOURCE); F11 martial arts rebuilt from treatises (ONE SOURCE) | Where the result can be checked against the world, relearning works, with rival schools |
| 122 | **Records without a test split their readers** | B5 F7 a language revived from texts split into forms (ONE SOURCE); F10 performance rebuilt from treatises reflects present values (ONE SOURCE); F8 two languages, one rebuilt slowly from texts, one on an unbroken reading practice (ONE SOURCE each) | Without a test, readers rebuild in their own era's image and split, each on a different layer of the record (B5 cause 5) |
| 123 | **A computational practice relearned from records alone** | B5 F9 an ancient lunar computing practice recovered from tablets by readers over decades (ONE SOURCE each fact) | Against am. 118 and G5 #93's "no real case" (see rows 272, 296) |
| 124 | **The plant as a record** (am. 8, 138) | B5 F17 engineers read stored hardware by taking it apart and hot-fired a rebuilt unit (VERIFIED; archive gaps ONE SOURCE) | The equipment holds what the papers do not |
| 125 | **Own-era skills on an inherited instrument** (am. 139 route one) | B5 F18 wartime radar skills began an observatory (VERIFIED); F19 a communications dish converted to a telescope (ONE SOURCE); F20 volunteers restored an old dish with receivers of their own making (VERIFIED) | Founders skilled in their own era can rebuild a practice on an inherited plant |
| 126 | **Which reading holds** (am. Q-9) | B5 F15 the test decides: records plus testing rebuilt practice where it could be checked; where only people check, it split (UNVERIFIED, an inference; convergence count 3) | A proposed reading on two objects, not a resolution; Kunlun's sky "does not misreport itself" (sp. 1), so the seam would be sharp where the work has no test (B5 cause 1) |
| 127 | **Formation without a school** (sp. 61; am. 10, 25, 64) | B5 F34 a shrine renewed every twenty years hands the crafts on by the redoing (VERIFIED; age bands and a 124-year halt ONE SOURCE); F35 newcomers enter through simple productive tasks (ONE SOURCE); F36 a station's yearly handover carries an unwritten layer (ONE SOURCE); F37 an observatory's own training group (ONE SOURCE) | Formation happens at the work beside someone; Kunlun's founding had documents and no handover, and long lives force none: a schedule may be its substitute for mortality (B5 cause 8) |
| 128 | **Membership without a road** (sp. 29, 60; am. 47) | B5 F51 a capital reachable only by ferry and air, contested in votes for decades (VERIFIED); F52 a roadless territory held by air, a ship season and presence (ONE SOURCE); F53 an island polity with no connecting roads (ONE SOURCE) | Where others must travel to the member, the tie draws a contest; where the member reaches out, it holds quietly (B5 cause 13) |
| 129 | **A keeping nobody orders: what carries it** (CF-4 as narrowed, am. 147, 184) | B5 F41 a rite kept a lake's freeze dates for centuries (VERIFIED); F42 trade kept a river's breakup dates from 1693 (VERIFIED); F43 a wager keeps a record as a by-product (ONE SOURCE); F45 a volunteer network held by custom and recognized tenure (VERIFIED; awards ONE SOURCE); F34 a fixed cycle of redoing (VERIFIED) | Unordered keepings last when something else carries them; none of those carriers is on Kunlun's lines (B5 cause 9) |
| 130 | **How an unordered keeping lapses** (sp. 55; am. 37) | B5 F46 a stopped webcam lost a record (ONE SOURCE); F47 a service everyone used had one full-time keeper (VERIFIED); F48 a lone keeper overloaded (ONE SOURCE); F49 the longest direct carbon-dioxide record survived on its keepers (VERIFIED; further details UNVERIFIED); F44 a record held by decree (ONE SOURCE, the ordered contrast) | The unbooked keeping gains a booking, if ever, after a failure noticed far away (B5 cause 10) |
| 131 | **A decided closure from above** (am. 31, 166) | B6 F14 one payer's review recommended divesting several sites at once (VERIFIED); F37 a summit observatory threatened with closure for cost, saved by mobilization (ONE SOURCE) | The booked halves (§22) have a claimant who could close them; the unbooked can only lapse |
| 132 | **The relay's form** (sp. 18, RF-13; am. 52, 136) | B2 F1 run from one center (ONE SOURCE); F2 a radar line run unstaffed (ONE SOURCE); F3 an "unoccupied" station still housing visitors (ONE SOURCE); F4 run from elsewhere (VERIFIED); F6 lights-out, a hand on call (VERIFIED); F8 a staffed continuous complex (ONE SOURCE); F10 station staff as the comms watch (ONE SOURCE); F12 an unattended platform at the real site in continuous thin contact (ONE SOURCE); F16 follow the sun across longitudes (VERIFIED); F21 a thin channel always on, bulk waiting (VERIFIED, form) | Contact can be kept with nobody awake at the antenna; the relay breaks the shared night only where a fault needs hands before morning (B2 chain 2) |
| 133 | **The relay's onward line** (am. 46) | B2 F22 a satellite hop to others' ground stations (ONE SOURCE); F25 a doubled cable (ONE SOURCE); F29 the bulk record carried by hand (VERIFIED, carriage); F31 a crosslinked polar constellation (VERIFIED); F32 fiber off a quiet site (VERIFIED) | A remote site's worth is capped by its onward line; the bulk record would leave by the one road (B2 chain 5, a candidate) |
| 134 | **The site's radio position** (`DR-147` item 2(a); sp. 28) | B1 F40 HF across the cap blacks out in proton events (mechanism VERIFIED; latitude bound UNVERIFIED); F43 the geostationary arc at the horizon (VERIFIED); F47 no reach across the flat dome (UNVERIFIED, calculation); F48 the three nearest posts form no chain (ONE SOURCE, with calculation); B2 F52 the dome gives no height (VERIFIED) | What made the site a node rests on what it offers upward, not on horizontal reach (B1 chain 1; B2 chain 7) |
| 135 | **The archive's form** (am. 44; sp. 13, 17) | B7 F30 base and active collections (temperatures VERIFIED; roles ONE SOURCE); F31 custody, a black box (VERIFIED; intake rhythm ONE SOURCE); B3 F19 a vault's custody terms (core VERIFIED) | The form decides whether the keepers are custodians or a working bank's trade (B7 chain 6) |
| 136 | **Testing what is kept** (am. 53, 135) | B7 F32 a monitoring schedule (ONE SOURCE); F35 natural cold tested on a century schedule (ONE SOURCE); F33 each test spends seed (UNVERIFIED) | A custody that never tests will in time hold dead seed and not know it (B7 chain 7) |
| 137 | **Cold slows, does not stop** (sp. 1; am. 3, 120, 165) | B4 F17 kept seed still ages in the cold (general statement VERIFIED; deep-cold figures ONE SOURCE); B7 F34 the same (VERIFIED); B7 F52 film too (ONE SOURCE) | "Kept for nothing" holds for the cost of keeping, not for time |
| 138 | **What the cold can keep** (am. 38, 44) | B7 F38 only dry, orthodox seed keeps frozen (rule VERIFIED; shares ONE SOURCE); F40 a cryogenic strand is a supplied keeping (VERIFIED); F42 a living strand is warm and labor-bound (ONE SOURCE each); F43 regrowing on site needs a powered growing room (ONE SOURCE) | What lies still and keeps is dry, desiccation-tolerant matter; anything colder or alive must be kept going |
| 139 | **Two colds** (sp. 1; am. 3) | B4 F20 and B7 F26 firn at 10 m about −58 °C with no season (ONE SOURCE, one root); B4 F19 and B7 F46 ice cores want −50 °C (VERIFIED); B4 F22 the coldest air lies at the snow (VERIFIED) | The free store is dug, not set down: "no season" is true below the surface (B4 chain 2; B7 chain 5) |
| 140 | **Copies kept elsewhere** (am. 53) | B7 F45 a safety duplicate at a distant site (VERIFIED, practice); F37 a depositor withdrew, regrew and redeposited (withdrawals VERIFIED) | Outflow loops through a warm place where seed can be sown |
| 141 | **Dryness for seed** (sp. 6; am. 19, 125) | B4 F14 seed banks make dryness in a drying room and seal it (VERIFIED); F16 drier keeps longer only to an optimum, wetter in the cold (ONE SOURCE); F15 open seed in ice-saturated air would wet slowly (UNVERIFIED) | The site's gift for seed narrows to its cold; dryness is a built practice |
| 142 | **Running parts and instruments in deep cold** (sp. 9; am. 34, 67) | B7 F5 temperature swing as a load (VERIFIED); F8 frost on optics, and the heat that clears it spoils the image (VERIFIED); F9 ice in gears; no-motion design (VERIFIED); F10 some instruments at the real site stop in winter (VERIFIED); F12 spares decide winter (VERIFIED); F13 frost clearing a daily task (ONE SOURCE); B4 F5 thin air derates equipment (mechanism VERIFIED); B2 F7 antenna cold upkeep (ONE SOURCE each) | Instruments are kept by heat and by a named daily trade, and some are left to stop (B7 chains 1, 3) |
| 143 | **Every crossing costs** (am. 69, 145) | B7 F17 cycling pumps water into seals (ONE SOURCE); F18 cycling fatigues joints (ONE SOURCE); F19 retrieval from cold waits out condensation (VERIFIED); B4 F18 the risk sits at the crossing into warmth (VERIFIED) | The cost falls per crossing, not per hour (B7 chain 9) |
| 144 | **Keeping the dark and quiet** (am. 30, 50, 79, 95, 105) | B1 F21 an inversion lid most of the time (VERIFIED); F22 the turbulent layer ~14 m (VERIFIED); F24 a station's exhaust travels sideways ~1 km (ONE SOURCE); F26 soot falls within a few km (ONE SOURCE); F30 snow throws light back up (VERIFIED); F31 skyglow by distance (VERIFIED); F27 a 20 km dark sector at the geographic pole's station (VERIFIED, sector); B3 F15 the platform could not route exhaust away (ONE SOURCE) | With no prevailing wind and a ~14 m lid, protection is by distance in every direction, by height above the lid, or at the source: a ring, not a sector (B1 chain 7) |
| 145 | **Radio quiet beside a relay** (am. 45, 168(2)) | B2 F37 harm by coupling, not shared band (ONE SOURCE); F41 transmitters stand back, aimed and shielded (VERIFIED); F42 quiet by schedule and power (ONE SOURCE each); F45 a radio quiet zone (VERIFIED); F46 shielded buildings (VERIFIED); B1 F35 satellites leak into quiet bands (VERIFIED) | Coexistence is managed, at a standing cost; whether relay and observatory clash waits on bands (B2 chain 6) |
| 146 | **Orbital interference by light** (am. 45) | B1 F34 high-latitude twilight observing among the worst streaked (direction VERIFIED; sunlit shares UNVERIFIED) | The relay's partners stand in the observatory's sky (B1 chain 11) |
| 147 | **The deposit and the surface** (sp. 1, 11, RF-7; REQ-6) | B4 F33 net accumulation 22–24 mm w.e. a year (VERIFIED); F34 retention about 94–96% (5.7% ONE SOURCE; 3.7% UNVERIFIED); F35 surface density 300–310 kg/m³ (VERIFIED); F36 about 6–8 cm of snow a year (VERIFIED, computed); F28 the surface reworked at centimeter scale (ONE SOURCE each); F32 marks go under within years (UNVERIFIED, inference) | The surface keeps by burial, in order; the ground's ledger is read by digging (B4 chain 1) |
| 148 | **The ground moves** (am. 49, 54) | B4 F23 ice moves about 10 cm a year (ONE SOURCE); F26 instruments on firn drift in pointing (VERIFIED); F27 a building on firn is leveled for ever (ONE SOURCE); F25 the snow can carry a large instrument on prepared ground (ONE SOURCE) | A named, never-ending trade sits at every large instrument; its lapse shows as a slow tilt (B4 chain 8) |
| 149 | **Moisture and static** (sp. 6; am. 48) | B4 F8 the outdoor air is near saturation over ice (mechanism VERIFIED; the site's statement ONE SOURCE); F11 dry air builds static (VERIFIED); F12 static's wind-driven half is small here (calm VERIFIED; the split UNVERIFIED); F13 ice cannot earth static (ONE SOURCE); B7 F14 supersaturation measured at another dome (ONE SOURCE) | Dry in amount, saturated in effect: frost outdoors, static indoors (B4 chains 5, 6) |

*Spine row 6's address stays "not addressed" (sp. L419); rows 147–149 give it consequences, not an address.*

## 2 · 3.2 Substitute institutions

*Real workarounds for a missing formal capacity, each cited. Candidates only; none adopted.*

| # | Missing capacity at Kunlun | The real workaround | Bundle rows |
|--:|---|---|---|
| 150 | A local supply in the dark | A store laid in while access is open, sized to the longest cut, with a separate reserve plant and store | B3 F1, F2, F7, F9 |
| 151 | A rationing authority (unwritten) | Warmth-first shedding in a shortfall; substitution of fuels | B3 F8 |
| 152 | A separate heating system | Heat as the plant's by-product (cogeneration) | B3 F14; B5 F55 |
| 153 | A refrigerated reserve | Ground cold as a store (ice cellars; a snow cave archive) | B5 F57; B4 F21; B7 F48 |
| 154 | Continuous relay staff | Remote watch, alarms paging a hand, unattended running between visits | B2 F1, F2, F6, F12 |
| 155 | A partner node at another longitude (closed to city nodes by spec L258) | Follow the sun, the watch handed across the Earth's turn | B2 F16 |
| 156 | A thick always-on link | A thin channel always on plus bulk carried by hand or road | B2 F21, F29 |
| 157 | A dedicated radio telescope | Relay dishes time-shared with astronomy, the link first | B2 F35 |
| 158 | A quiet-zone law (law waits for the DCI) | Distance, aiming, shielding, schedules, reduced power, cable, monitors | B2 F41, F42, F46; B1 F25 |
| 159 | Teachers of the station's practice | Records plus a test; rebuilding the plant by taking it apart | B5 F4, F12, F17 |
| 160 | A school | Formation at the work through simple productive tasks; a scheduled redoing | B5 F34, F35 |
| 161 | Elders to carry the key | Records that carry their own key, simplest layer first; a living relay of knowledgeable people | B5 F24, F27, F28, F29 |
| 162 | A signature on the keeping | An initialed or signed log at each instrument | B5 F30–F33 |
| 163 | An order behind the unbooked keeping | A rite, a trade, a wager, recognized tenure, a fixed cycle as the carrier | B5 F34, F41–F45 |
| 164 | Paid keepers for a retired instrument | Volunteers who keep it running and keep long records | B5 F20, F39 |
| 165 | A tester inside a custody vault | The depositor tests; the keeper only holds | B3 F19; B7 F31 |
| 166 | A second site of the same holdings | A safety duplicate at a distant site | B7 F45 |
| 167 | A road to the subnet's coast | Scheduled carriers and presence in the member communities | B5 F52 |
| 168 | Frost-proof optics | Heat against frost, at a cost to the image; daily cleaning as a named task | B7 F8, F13 |
| 169 | Cold-rated moving parts | Designs with no moving parts; heated shutters | B7 F9 |
| 170 | A still foundation | Re-pointing, re-leveling and periodic lifting | B4 F26, F27 |
| 171 | A booking for an unbooked service | A booking that arrives after a failure noticed at the far end | B5 F47 |

## 3 · 3.3 Prioritization (by difference, not tier)

**The whole pick list was researched** (LAW 0-P; `DR-144`, `DR-146`; every row, every tier, profiled in the amendment, which is the top
of the whole-list chain, `DR-151` as the brief states it). **Tiers set how prominently a pick figures in the place, never how deeply it
was researched** (`DR-145`; entry 2 L2615). The bundles here research the deficits Step 2 named; they are weighed by how far each moves
something the spine and amendment wrote, not by any pick's tier.

| # | Bundle and findings | Why it weighs, by difference | Weight |
|--:|---|---|---|
| 172 | **B3** (supply), F1–F11, F14, F23–F33, F44–F46 | It reaches the spine's largest hole (row 44, REQ-5, the highest-sensitivity request): the dark withholds both wind and sun, so the supply's form is seasonal and stored; nothing else could change row 56's ground | Highest |
| 173 | **B1** (observing physics), F9–F17, F21–F31, F36–F43 | It moves the spine's own physics: "~131 days of unbroken dark" becomes ~131 sunless days with ~32 dark ones; a lunar month and a noon swell exist; protection of the instruments is a ring | High |
| 174 | **B5** (the Unrecognized Instrument), F15, F17–F20, F34, F41–F49, F51 | It answers the practice deficit's capacity half and CF-4's narrowed object with real mechanisms, and is the only bundle that sharpens rather than softens a deficit (`02` §4.2) | High |
| 175 | **B4** (site physics), F3, F17, F20, F33–F36, F38 | It sizes the deposit, gives the buried cold, and flags the climate record's non-uniformity | High |
| 176 | **B7** (deep cold, the archive), F2, F8–F10, F26, F30–F38, F40 | It makes the instruments a warmth load (a fourth object in CF-1) and splits the archive by form | High |
| 177 | **B2** (relay), F1–F21, F48–F51 | Its forms are real but conditional on canon not yet written (the orbits, the bands, L258); it narrows, it does not settle | Moderate |
| 178 | **B6** (checks), F9, F10–F14, F20–F27, F39–F41 | It changes counts and roots, not content, except row 118's shared negative; it weighs most where it lowers a count | Moderate (on counts: high) |

*The least-like finding is B1 F9 ("sunless is not dark"): it is the one that contradicts the spine's own reading of its sky.*

## 4 · 3.4 The source is not a specification

### 4.1 Divergences the bundles record (Kunlun need not follow)

| # | Source and what does not carry | What carries, if anything | Bundle |
|--:|---|---|---|
| 179 | Pristine site figures (seeing, clear fraction, layer, sky brightness, radio quiet) measured with no settlement present | What the dome offers before the city spends it | B1 divergences |
| 180 | Present-day geomagnetic degrees; the pole wanders | Position as present-day site physics, without degrees in the city's description | B1 F39; Q-101 |
| 181 | Today's satellites, the real station's capped data plan, another program's sectors and approvals | Orbital geometry; forms for Phase 7 | B1; B2 divergences |
| 182 | Human crews, flights, shifts, labor law; remote control from another continent | Who is awake while the others rest; any remote watch is inside the city | B2 divergences |
| 183 | Low-elevation geostationary links at lower polar latitudes | Nothing at the dome (the arc grazes the horizon) | B2 F24, F50 |
| 184 | Diesel, jet fuel, batteries, kWh figures, traverse durations | Forms only: a store laid in, a reserve apart, warmth as a by-product, warmth-first shedding, removal along the supply line | B3 divergences |
| 185 | Huts and towns that close or have winter sun | Supply from outside by a scarce carrier at a multiple of the price | B3 F35, F37, F38 |
| 186 | The airport list's real-world airstrip claim | Canon's host list governs; the season unwritten | B3 RF-1, RF-2 |
| 187 | Genebank set points (−18 °C; 5–10 °C) | The mechanism: dry first, seal, then cold; ambient below ground is the store | B4; B7 divergences |
| 188 | The real site's unattended winters | Kunlun's keepers are resident; a winter fault need not wait for summer | B7 F11 |
| 189 | Rites, wagers, votes, awards, subsistence cellars, public foundations | A carrier other than the science; a cold-store mechanism | B5 divergences |
| 190 | "Fifteen generations", "family custom" | The mechanism transfers, the timescale does not (centuries-long lives) | B5 divergences |
| 191 | Day sleeping and meal customs; evictions; self-settlers; robots as tools | Who rests when; a ban that keeps a population and excludes humans by physics | B6 divergences |
| 192 | Human handling steps (gloves, frostbite, staff comfort) | Nothing for a robot body (sp. L20) | B7 divergences; B7 F22 |
| 193 | Off-world passive cryogenic cold; a coastal greenhouse's figures | The possibility and its kind of cost only | B7 F43, F44 |
| 194 | Scale: crews of a few to hundreds, archives and volunteer bodies of thousands | Mechanisms only; the city is 148,497 (am. 220) | all seven |

### 4.2 Independent convergence across the bundles (`DR-141` item 3; entry 2 L2620)

*Connections checked only from what the bundles record; a shared root counts once; where bundles counted differently, the count that
claims least is written and the split named. Comparables on the site's physics count once with G2.*

| # | Practice, and the same reason | Legs (bundle rows) | Connection as recorded | Count written (claims least), split |
|--:|---|---|---|---|
| 195 | A summer bulk haul to a plateau station with a dark-season store, because cold dark stops access | B3 F1, F2 | traverse practice may have diffused between programs (unchecked) | **1**; 3 provisional (B3) |
| 196 | A seasonal bulk window with a store sized to the cut | B3 F1, F40, F41 | separate states and systems | **3** (B3) |
| 197 | A high, cold place heated with energy from outside along one line | B3 F36, F38, F39 | three unconnected roots | **3** (B3) |
| 198 | Heat from the power plant's waste heat | B3 F14; B5 F55 | B3: a diffused engineering practice; B5: two unconnected programs (as verification, not a count) | **1**; split: B5's two programs would give 2 |
| 199 | Discards returned along the supply line | B3 F20 | one protocol | **1** |
| 200 | A remote node run unattended or from a center | B2 F1–F4, F6, F12, F14 | agencies may share a diffused practice | **3 firm** (B2) |
| 201 | A thin always-on link plus bulk carried physically | B2 F12, F21, F29 | a possible shared program (unopened snippet) | **1** (B2) |
| 202 | An onward line built by or for a remote site | B2 F25, F27, F28 | a possible shared funder | **2 firm**; 3 if unconnected (B2) |
| 203 | Emitters kept off a quiet instrument's field by distance, shielding or ground line | B1 F25, F27; B2 F32, F41, F45, F46 | one science community; mitigation may diffuse | **1 until checked** (B1, B2); split: am. row 105 holds 6 on the picks' legs, a different leg set |
| 204 | A relay's form displaced by its era's carrier | B2 F13, F15 | unconnected owners | **2** (B2) |
| 205 | Plateau sites chosen for dry, still, cold, dark air | B1 convergence (a) | one site-testing literature | **1**, with G2 |
| 206 | Static from dry air | B4 F11 | two unconnected bases | **2** (B4) |
| 207 | Designing to the firn's bearing and settlement | B4 F25, F27 | not checked | **1** (B4) |
| 208 | Natural cold used as free storage | B4 F21; B7 F35, F36, F48 | the mine archive and seed sites share a custody root | **1 with G2** (B4); B7 writes 2, counted once with G2; am. row 102 stands at 3 firm on the picks |
| 209 | Relearning tested against the world | B5 F4, F5, F6, F11, F12, F17 | no recorded tie | **3** (B5, least claimed) |
| 210 | Records alone lose the unwritten | B5 F3, F7, F10 | no shared institution found | **3** (B5); am. row 99 holds 4 on the picks |
| 211 | A record without its key is nearly unreadable | B5 F25, F26 | unconnected | **2** (B5) |
| 212 | Volunteers keep retired instruments and long records | B5 F20, F22, F39, F45, F6 | the dish pair unchecked | **1** for the dish pair; 3 on the wider set (split named, B5 Q-3) |
| 213 | Practice carried from another purpose to an instrument | B5 F18, F19 | training partners not checked | **1** (B5) |
| 214 | A record kept by a non-scientific carrier | B5 F41–F44, F49, F50 | reasons differ | **not pooled**; the wager pair 2 (B5) |
| 215 | The crew keeps the instrument's hours | B6 F1–F9 | diffused inside one family of institutions; one cross-institution pair connected at founding | **1, as a forcing by the sky, not a convergence** (B6; am. row 103) |
| 216 | A closure for the excluded's own safety | B6 F39, F40, F42 | unconnected in country, hazard, era | **not counted** (not picks; evidence for the ban's form only) |
| 217 | Frost kept off optics by heat, at a cost | B7 F8 | separate teams, one community | **1** until checked; 2 at most (B7) |
| 218 | Frost cleared daily or by heat | B7 F8, F13 | different programs and continents | **2** (B7); split: B7's own frost row writes 1, so the claims-least reading across both rows is 1 for the heat practice, 2 for clearing |
| 219 | Cold slows but does not stop decay | B7 F34, F52; B4 F17 | unconnected fields | **2** (B7) |
| 220 | A copy kept elsewhere against loss of one site | B7 F45 | unconnected institutions | **2** (B7) |
| 221 | Instruments stopped or failing in winter cold | B7 F9, F10 | two legs share the real site | **2** (one per site, B7) |

## 5 · 3.5 The two failure modes

| # | Risk | Kind | Reason | Bundle |
|--:|---|---|---|---|
| 222 | The human apparatus (shifts, day sleep, meals, dormitories, rotations, oxygen, visitor economies) | transcription | Every piece answers a human body; no human may come | B2; B6; am. 210 |
| 223 | Station-scale figures as city figures (a 50 m stand-off, 1 kW modules, crews of 2–90) | transcription | Scale caution (am. 220) | B1; B2; B3 |
| 224 | A rite, a wager, a vote, an award, a cellar as Kunlun's own | transcription | Faith, occasions and law wait (`DR-140`; DCI) | B5 |
| 225 | Geomagnetic degrees as the city's number | transcription | The pole wanders; the city's height is centuries later | B1 F39 |
| 226 | Robots as machines at work where humans cannot go | transcription | Invites the robot-as-machine image the cautions refuse | B6 F42 (RF-149) |
| 227 | Cut: the magnetic conjugate point; the bent mast; the orbital rings as a named proposal; moon halos; aurora as spectacle; record temperatures; the solar run's history | vivid | Does not follow from a Kunlun line | B1 |
| 228 | Cut: the moon-landing broadcast, polar bears, bare-handed bolts, cable sabotage, pay in coffee, laundry by helicopter, tourism | vivid | Only the mechanisms carry | B2 |
| 229 | Cut: superlatives, "first in history" landings, a reactor's nickname, brake fluid freezing, a hut cat, solar toilets, jet fuel in home tanks | vivid | Each survives only as mechanism | B3 |
| 230 | Cut: "coldest place" framing, buried stations, a statue on the snow, hoar imagery, snack food | vivid | Does not follow | B4 |
| 231 | Cut: the capacitor lead, the impurity mystery, the shrine's timber and elders, the disc's cover, the god's footprints, the island capital's traffic lights | vivid | Interesting, not following | B5 |
| 232 | Cut: the midnight lunch, the "Astronomers Sleeping" sign, the donor's call, the snakes' legends, the flood's freezer trucks | vivid | Does not follow | B6 |
| 233 | Cut: the war behind a withdrawal, "doomsday" framing, the clinics' embryos, tin pest, DNA half-lives, the regrown ancient plant, film centuries claims | vivid | Weak or does not follow | B7 |
| 234 | Cut here: the early node "renovated first" by named peoples, and any national reading of the comms posts | transcription | Background only (`DR-147` L2102); founders only from the Register (`DR-19`) | entry 7 L2102 |
| 235 | Cut here: the "deep in the polar cap" wording | vivid/unsupported | Not supported in corrected coordinates (row 252) | B1 F38; B2 F54 |
| 236 | Cut here: the snow cave's "global common" governance as Kunlun's access rule | transcription | Law waits for the DCI | B7 F48 |
| 237 | Cut here: the plateau city's gas subsidy as Kunlun's payer | transcription | Founders and ties never from a pick's country (am. 219; `DR-19`) | B3 F36 |

## 6 · 3.6 The Unrecognized Instrument (entry 3 §4.2; bundle 5)

*Run after the profile, never before. Found second it **sharpens** the deficit. Each is a candidate with its bundle rows; **none is
adopted** (B5 Q-4).*

| # | What the city may already hold | The deficit it would answer | Why it sharpens, not softens | Bundle rows |
|--:|---|---|---|---|
| 238 | **The relay keepers' skills** (radio work, receivers, tracking) | Formation for radio observing; the practice deficit's capacity half | Held until what the city observes by is written; nothing makes relay keepers observers in-run | B5 F18–F21, cause 6; B2 F35 |
| 239 | **The upkeep trade reading the inherited plant** by repairing it | The station's lost practice (sp. 59) | Taking an inherited instrument apart spends the inheritance (sp. 22): learning and keeping pull against each other | B5 F17, cause 3 |
| 240 | **The daily cataloging as a living reading practice**, with the founders' own era's skills | Records alone lack a surviving reading practice | The city may already hold the carrier records alone lack, and never noticed | B5 F8, F9, cause 4; am. 139 |
| 241 | **The sky as referee** | Which relearned methods hold | Sharp only where a test exists: the relay and the catalog have no referee | B5 F15, cause 1; B1 F16 |
| 242 | **The resident outside the function as a reserve of practice** | Thinning of the paid watch (am. 60) | The one placed nowhere (sp. 19) may be the one who still knows how | B5 F6, F20, F39, F45, cause 12 |
| 243 | **The machines' waste heat** | A local share of warmth (sp. 56) | It puts a heat source near the instruments it must be kept from (am. 50, 69) | B5 F55, F56, cause 14; B3 F14 |
| 244 | **The cold that keeps the archive, as a supply reserve** | A reserve held by the cold (am. 55) | Only dry, still matter keeps; a liquid or charge reserve must be kept warm (row 104) | B5 F57, F29, cause 15; B4 F20 |
| 245 | **The falling store, read by anyone** | Visibility of the distributed warmth cost (sp. 8, am. 63) | The supply's own form would make visible what the spine found invisible | B3 F9, chain 2 |
| 246 | **The ground's buried ledger** | A record of what the city did, readable by digging | The city's own leavings and traces become a stratigraphy nobody chose to keep | B4 F32, chain 1; B1 F24, chain 8 |
| 247 | **The upward function of the early node** carried by the later relay | Why the site was a node | The relay may be the oldest continuous practice on the site, unrecognized as such | B1 chain 1; B2 chain 7; `DR-147` item 2(a) |
| 248 | **The thin always-on channel as a lapse signal** | Lapse without a signal (am. 37) | The relay announces its own failure; the catalog never does (B2 chain 2) | B2 F21, chain 2 |

## 7 · Cross-bundle reconciliation

| # | Point | Bundle A side | Bundle B side | Settled at (claims least) or left open |
|--:|---|---|---|---|
| 249 | Surface air pressure | B1 F49: 586 hPa (ONE SOURCE); B3 F25: 574 hPa (ONE SOURCE); B7 F6: 574 hPa (ONE SOURCE) | B4 F1: 574–586 hPa (VERIFIED) | Each figure ONE SOURCE; the span 574–586 hPa written as two single-source figures until a source settles the range's standing |
| 250 | The −82.5 °C record (July 2005) | B1 RF-10, B4 F39, B7 F29: ONE SOURCE (B7: attribution unclear) | B3 F48: UNVERIFIED (not found at the page by one reader) | **UNVERIFIED**; the spec's −77.0 °C governs in-run; a check after the run |
| 251 | 10 m firn about −58 °C | B3 F47: VERIFIED | B4 F20, B7 F26: ONE SOURCE (one root) | **ONE SOURCE** |
| 252 | The dome's place in the polar cap | B2 F54, HF2: "deep in the polar cap" (dipole, ONE SOURCE plus computation) | B1 F38: in corrected coordinates near the cusp latitude; "deep in the polar cap" not written | **Not written**; dipole and corrected figures side by side, the corrected one ONE SOURCE pending its reading method (Q-101, Q-102) |
| 253 | Dipole distance ~4.8° | B1 F36: VERIFIED | B2 F54: ONE SOURCE plus computation | **ONE SOURCE** until a source settles |
| 254 | Geostationary satellite at ~0.9° | B1 F43: VERIFIED (geometry, visibility limit) | B2 F50: UNVERIFIED (by hand) | The ~81.3° visibility limit VERIFIED in both (B2 F48); the 0.9° elevation **UNVERIFIED** (calculation) |
| 255 | Radio horizon from a mast | B1 F47: ~23 km at 30 m, 41 km at 100 m (UNVERIFIED, calculation; one reader's 30/49 km not reproduced) | B2 F53: 22.6 km and ~41 km (formula VERIFIED; figures by hand) | Agree: ~23 and ~41 km; the figures UNVERIFIED (calculation) |
| 256 | Distances to the three posts | B1 F48: 439, 555, 519 km (calculation) | the research log's 445, 556, 523 km (cited in B1 F48, B2 F53) | **Left open** (B1 RF-6); no finding turns on it |
| 257 | Polar orbits on every pass at the site | B1 F41: VERIFIED; B6 F47: mechanism VERIFIED | B2 F51: VERIFIED at those latitudes, UNVERIFIED at the site itself | **UNVERIFIED at the site** (inference from latitude) |
| 258 | Wind at the site | B1 F18, B3 F23, B4 F12: low, year-variable (VERIFIED, means) | — | Agree; spine's 3–5 m/s fits 2015–2016 only (B3 RF-4) |
| 259 | Winter wind | B1 F20, B4 F41: no winter record, anemometers freeze (VERIFIED) | B3 F24: one winter measured at a mast, 4.5 m/s (ONE SOURCE) | Both stand on different instruments: **"low in the measured months; winter measured once"** (B3 chain 12) |
| 260 | Prevailing direction | B1 F19: none (ONE SOURCE; the network paper conflicted) | B3 F15: none (ONE SOURCE) | Agree at **ONE SOURCE** |
| 261 | A turbine at the real site | B3 F26: a design expected about 1 kW; no measured result reported (ONE SOURCE) | B4 RF-12: "did not work at all" (reserved, passed on) | **Left open**, both given; written: no measured result is reported |
| 262 | Annual mean | B1 F50: −50.4 °C (2005–2020, ONE SOURCE); B3 F47: −51.7 °C at 2 m (ONE SOURCE) | B4 F38: two halves differ by several degrees (data ONE SOURCE) | The spec's ~−54 °C governs in-run; record not shown uniform; after the run |
| 263 | 1 m against 2 m | B3 F47, B4 F22: winter 1 m about 10 °C colder (VERIFIED in B4) | B7 F25: average difference 1.1 °C (ONE SOURCE) | Both true: average ~1.1 °C, winter up to ~10 °C |
| 264 | Boundary layer ~14 m | B1 F22: VERIFIED; B4 F22: VERIFIED | B3 F32: ONE SOURCE (one collaboration) | **ONE SOURCE** until a source settles (the narrower) |
| 265 | Accumulation | B4 F33: 22–24 mm w.e. (VERIFIED) | B3 F49: 1–3 cm w.e. (ONE SOURCE); B7 F27: 1–2 cm, 1.25–1.5, 3.4 (ONE SOURCE) | Consistent: B4's range sits inside the short records; design grade 18 mm below the long means (B4 Q-3) |
| 266 | Surface snow density | B4 F35: 300–310 kg/m³ (VERIFIED) | B3 F49, B7 F27: under 0.2 g/cm³ (ONE SOURCE) | **Left open with both**; B4's working value, the older figure recorded as an outlier |
| 267 | Air moisture | B1 F2, B4 F7: absolutely dry (VERIFIED) | B4 F8: near saturation over ice (mechanism VERIFIED; the site's statement ONE SOURCE); B7 F14: ONE SOURCE (another dome) | Two objects (amount; saturation); at the site the saturation statement is **ONE SOURCE** |
| 268 | Warmed indoor humidity | B4 F10: ~0.10% at 20 °C from −53.9 °C (ONE SOURCE formula, computed) | B7 F24: ~0.14% at 15 °C from about −54 °C (UNVERIFIED, inference) | Different warm temperatures; no contradiction once the basis is stated; **UNVERIFIED** |
| 269 | Cogeneration count | B3: counts once (diffused trade) | B5 F55: VERIFIED on two unconnected programs | Fact VERIFIED; convergence **1** (row 198) |
| 270 | The unattended platform's power | B2 F12: jet fuel and solar, or diesel engines | B3 F9, RF-16: two platform versions | Not a contradiction (two versions) |
| 271 | Plate counts | B5 F25: 435,763 and 429,274 | B6 F49: ~250,000 undigitized UNVERIFIED | Both counts given; "untouched" stays **UNVERIFIED** |
| 272 | Relearning from records alone | B5 F9: a computational practice recovered from tablets (ONE SOURCE) | am. row 118 and G5 #93: no unit supplies it | Bundle research against a pick-list result: not a cross-bundle conflict; proposed at row 296 |
| 273 | Seed vault terms; ice at −50 °C; seed aging; the snow cave; static | B3 F19, B4 F17, F19, F21, F11 | B7 F31, F34, F46, F48, F20 | **Agree** at the same standings |
| 274 | Water vapor medians | B1 F3: 0.141/0.233 mm ONE SOURCE; 0.16/0.19 UNVERIFIED | B4 F7: 0.16/0.19 UNVERIFIED | Agree |
| 275 | Polar-night start | B1 F13: 15 April (ONE SOURCE) | spine ~Apr 18 | Definitional (B1 RF-7); no correction |

## 8 · Proposed amendments to the spine and to the Step 2 amendment

*Written as proposals beside the named rows; nothing here rewrites either file.*

| # | Row (present text) | Proposal: moves, narrows, adds, or stands | Bundle rows |
|--:|---|---|---|
| 276 | **Spine row 2** (~131 days of unbroken dark) | NARROW: ~131 sunless days; ~32 days of unbroken dark for visible light around midwinter; near-infrared ~74–88; terahertz needs no dark | B1 F9, F10, F4; B1 Q-6 |
| 277 | **Spine row 4, rows 10, 57; am. 33, 123, 129** | NARROW: no sunrise or sunset; a daily noon glow through most of the polar night; a monthly moon; aurora. Row 57's address stands for the sunrise only. ADD a sky-given beat for row 10's made night | B1 F11, F14, F15, F17; B1 Q-7 |
| 278 | **CF-2; am. 146** | NARROW to band-dependent darkness; the peak is about a month at midwinter in the coldest, clearest stretch; ADD a supply face: the supply's low point at the dark's end | B1 F9–F16, chain 4; B3 chain 1 |
| 279 | **Spine row 6; am. 19, 48, 125** | NARROW: dry in amount, near saturation over ice; frost outdoors; static from handling in warm rooms; seed dryness made in a drying room, kept to an optimum | B4 F7–F16; B7 F14, F24 |
| 280 | **Spine row 7, RF-8** | NARROW row 7 to the dark months (summer sun works); RF-8 checked: wind too low and too cold to carry a dark-season load, winter measured once; moves from inference to sourced judgment | B3 F23–F28, F33, chain 12; B3 Q-6 |
| 281 | **Spine row 56's address** | STANDS "in the parent, PROVISIONAL", now on a researched ground; local-share candidates (machines' heat, the cold store) do not move it | B3 chain 1; B5 F55–F57; B5 Q-2 |
| 282 | **Spine row 44; am. 25, 55, 66** | NARROW the silence to a form: a store laid in while access is open, spanning at least the road's closure, a separate reserve; a liquid or charge reserve must be kept warm. Supplier, fuel and quantity stay unwritten | B3 F1, F2, F7, F9, F11, chain 5; B3 Q-5, Q-9 |
| 283 | **Spine row 11, REQ-6, SP-1, SP-8** | ADD: measured 22–24 mm w.e. a year; retention ~94–96%; density ~300–310 kg/m³; ~6–8 cm of snow a year, ~0.6–0.8 m a decade; design grade kept in-run | B4 F33–F36; B4 Q-3, Q-4 |
| 284 | **Spine row 1, RF-7** | NARROW "kept" to "buried in order"; the ledger is a stratigraphy read by digging; ADD a chemical trace lasting days to a week | B4 F32, chain 1; B1 F24, chain 8 |
| 285 | **Spine row 1; am. 3, 120, 165(c)** | NARROW: "no season" holds below the surface (~−58 °C at 10 m); kept seed still ages; only dry, orthodox seed keeps frozen; stored ice changes at its surface | B4 F17, F20; B7 F26, F34, F38, F47 |
| 286 | **CF-1; am. 145** | ADD a fourth object: instruments are a warmth load, and their anti-frost heat spoils their own record | B7 F2, F8, chain 1; B7 RF-1 |
| 287 | **Spine row 9; am. 34, 67** | ADD: electronics grades, temperature swing, ice in gears, a cold restart, derating by thin air; NARROW am. 67: some machines are left to stop | B7 F1–F12; B4 F5 |
| 288 | **Spine row 3; am. 122** | STANDS for robot bodies; NARROW its scope: altitude bills equipment (cooling, arcing) | B7 F6; B4 F5; B7 Q-5 |
| 289 | **Spine row 18, RF-13, REQ-9, Q-6; am. 52, 136** | Held conditional; the real forms side by side; ADD the orbits' clock and L258's sole node: a handover stays open for the onward ground link only | B2 F1–F21, chains 1–3; B2 Q-1, Q-4 |
| 290 | **Spine row 28, RF-5, frame RF-25** | NARROW "ice skiway" to "a prepared summer snow runway at most"; air access a light-months resource; canon's airport governs | B3 F44–F46; B3 Q-2 |
| 291 | **Spine row 30; am. 34, 16** | ADD: the line is seasonal in real physics; acute help in the dark comes overland or not at all; still provisional | B3 F1, F4, chain 9; B3 Q-1 |
| 292 | **Spine row 59 capacity half; am. 139, Q-9** | ADD the test-decides reading as a proposal beside both readings (UNVERIFIED, count 3); the seam is sharp where untested | B5 F15, cause 1; B5 Q-1 |
| 293 | **Spine row 60; am. 47** | NARROW: "slack without a contest" holds for members no one must travel to; holds for Kunlun, condition written | B5 F51–F53, cause 13; B5 Q-8 |
| 294 | **CF-4 as narrowed; am. 147, 184** | ADD: none of the real carriers of an unordered keeping is on Kunlun's lines (relay and archive only); booking after failure as a candidate path | B5 F41–F49, causes 9, 10; B5 Q-6 |
| 295 | **Am. 166 (third failure term)** | ADD candidates to the merged set: drift (moving ground); booking after failure; exhaustion of a store | B4 RF-4; B5 cause 10; B3 chain 2 |
| 296 | **Am. row 118; am. RF-2; G5 #93** | NARROW to the pick list; one pick's closure is mixed (people and wildlife); outside the picks such closures exist (forms for Phase 7 only); relearning from records alone has a real computational case | B6 F39–F41; B5 F9; B6 Q-9 |
| 297 | **Am. convergence roots and rows 102, 103, 104, 109** | Root (a) reaches pick 2's NOIRLab-program legs; group 3's funder probably root (a) (join UNVERIFIED; no written count moves); root (b) includes the lab; root (c) touches (b) at the agency only. Row 103's note becomes a forcing by the sky, count 1; row 104 3 → 4 a candidate; row 109's root-(a) legs once (one review) | B6 F9–F14, F20–F27, F29, F31; B6 Q-1, Q-3–Q-8 |
| 298 | **Am. 38, 44** | am. 38 NARROWS: an active bank is kept warm, not by the cold; am. 44 narrows to "cannot regrow without a powered growing room" | B7 F30, F43; B7 Q-8 |
| 299 | **Am. 45, 168(2)** | NARROW from conflict to managed coexistence at a standing cost; waits on bands and on whether the relay transmits | B2 F37, F41, F42; B2 Q-5 |
| 300 | **Am. 50, 79, 95** | ADD a physical ground: a ~14 m lid, no prevailing wind, sideways plumes, snow as a reflector; a ring, not a sector | B1 F19–F31, chains 7, 9 |
| 301 | **Spine §1.1 figures (−54 °C, −77.0 °C, the READER period)** | STAND in-run; record a caution (non-uniform record), the −82.5 °C check, and the period 2005–2025 for after the run | B4 F37–F39; B4 Q-1, Q-2, Q-5 |
| 302 | **Entry 1, the Step 3 datasheet** | Dated: it says no research log exists and Step 2 has not run; correct after the run with the other datasheets | entry 1 L8, L12–13; B1 RF-9; B5 Q-9 |

## 9 · 3.7 The research log

The search strings (verbatim), the sources opened and rejected, the dead ends and where each died, the open threads and the documents
wanted are in the seven bundle files (their search logs and provenance tables, not admitted to this piece). The research log
(`Cities/Research_Logs/Kunlun_Research_Log.md`, one file per location, appended, never rewritten: entry 6 L86) names them by pointer
entries; this piece adds no search. Open threads carried: B1 OT-1–OT-19; B2 1–23; B3 OT-1–OT-23; B4 1–21; B5 1–24; B6 T1–T14; B7 1–18.

## 10 · HANDED FORWARD

| # | Target | Row handed forward | Bundle rows |
|--:|---|---|---|
| 303 | **Phase 2** | The inverted year by band: visible-light core month at midwinter, near-infrared shoulder, thermal infrared all year, terahertz winter by dryness, solar in summer; the noon swell; the lunar month; aurora; the orbits' clock of passes shifting daily; a stocking season and a drawing season; the haul window; the supply's low point at the dark's end; the crew's hours set by agreement through the polar night | B1 HF7; B2 HF4; B3 HF2; B6 H9 |
| 304 | **Phase 3** | Built form, candidates, no layout: instruments on masts above the lid at a stand-off, a ring of separation; light kept indoors; the upward link as infrastructure; the relay's distance, shielding, aiming and carriers; antenna cold upkeep; warmth from the plant, a separate reserve, stores kept warm, removal by the outbound line, the instruments' inflow; stores below ground; sealed dryness; earthing on ice; equipment adaptation; foundations, re-pointing, leveling, lifting; insulated heated enclosures; an acclimation space; a spares store; which instruments are winter-capable | B1 HF8; B2 HF5; B3 HF3; B4 (Phase 3); B7 HF6 |
| 305 | **Phase 4** | Daily life: who keeps the passes; the remote watch inside the city; visits in the light months; the tending trip; the backlog between windows; exhaustion as the failure; warmth and charge lost together; keeping the reserve warm; what is shed first; dry warm rooms and static; frost; snow to clear; the crossing into warmth; formation at the work; a scheduled redoing; the handover's unwritten layer; recognized tenure; the log at every instrument; frost and ice-dust clearing as a named trade; winter repair as an outdoor stop; intake, inventory, the retrieval wait | B2 HF6; B3 HF4; B4 (Phase 4); B5 H10; B6 H9; B7 HF7 |
| 306 | **Phase 5** | Relations: up to polar orbits by pass; none across the plateau by line of sight; space-weather outages felt at the far end; the onward link (satellite hop, ground hop, cable, constellation, carriage, the road); partner nodes, none named; the relay's time booked at the far end; a seasonal road; air for urgency and road for bulk; discards going out; copies kept elsewhere and return to the depositor; the journey as the warmest stage | B1 HF9; B2 HF7; B3 HF5; B7 HF8 |
| 307 | **Phase 6** | Keeping: custody without testing; the cold keeps for free but not for ever; the ground as a stratigraphy found by digging; records that carry their own key; kept but unread; the founders' first work as learning to read; several seams; a record carried by something other than its science; a record read once holds the unasked questions; a holding's history as part of its worth; the archive holding both halves of the axis | B3 HF6; B4 (Phase 6); B5 H11; B6 H10; B7 HF9 |
| 308 | **Phase 7** | Forms only, law waits for the DCI: a dark-and-quiet ring, emitter checks, schedules and logs, duty cycles, devices near instruments, power cut when no outdoor work; who decides what rides the thin channel; who reads the store and allocates the reserve; the archive's outflow and who may open, test, withdraw or regrow; who settles rival readings of the station's methods; who signs a log; closure forms grounded in safety (no entry; entry by permission beside a round-the-clock watch), never as reasons, models, memorials or punishments | B1 HF10; B2 HF8; B3 HF7; B5 H12; B6 H11; B7 HF10 |
| 309 | **Step 7** | Gate 9's second run gains mechanisms this research writes: the store that fails by exhaustion; the orbits' clock beside the made night; the scheduled redoing as a handover; the ring of separation | B3 chain 2; B2 chain 3; B5 cause 8; B1 chain 7 |
| 310 | **After the run** | Check: READER L6, spec L145, DS L27–28 to 2005–2025 (already approved, `DR-147` L2101); spec L91's effective altitude against ~4,390–4,540 m; the design grade against 22–24 mm; the record low (−82.5 °C, UNVERIFIED); the record's colder later years; the research log's post distances; the Step 3 datasheet; the airport file's L54–56 | B4 (After the run); B1 RF-6, RF-9; B3 RF-1; B5 Q-9 |

*The bundles' Step 3B rows are taken up in this piece (sections 1–8). None hands a row to Step 5; spine row 75 stands.*

## 11 · Questions, reserved findings and requests, consolidated across the seven bundles

### Questions for the developer (every recommended answer PROVISIONAL)

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|---|---|---|---|
| Q-101 | Which geomagnetic figure stands, and may degrees be written? | B1 Q-1, Q-2; B2 HF2 | Corrected figure for aurora and cusp, dipole beside it; no degrees in the city's description; "deep in the polar cap" not used |
| Q-102 | Are pages the fetch tool saved, read with Read, and arXiv HTML renderings admissible? (orchestrator) | B1 Q-3; B2 REQ-5, REQ-6; B4 REQ-3; B5 REQ-2; B7 REQ-5 | Admissible as the tool's own output, rows resting on them marked; else those parts drop to UNVERIFIED |
| Q-103 | Does `DR-147` item 2(a)'s "positioning for radio" read as upward reach and quiet? | B1 Q-4; B2 Q-8; B4 RF-13 | Yes, provisionally; no HF, line-of-sight or geostationary role written; the developer's own reason governs if it differs |
| Q-104 | In what orbits do the orbital structures sit; is contact by windows? | B1 Q-5; B2 Q-2, Q-3 | Leave unwritten; describe contact in passes; flag if geostationary (~0.9° at best) |
| Q-105 | Reword spine row 2 and narrow CF-2 by band? | B1 Q-6 | Yes, beside the spine (row 276) |
| Q-106 | Narrow spine row 4? | B1 Q-7 | Yes (row 277) |
| Q-107 | Spine L120's 3–5 m/s against measured means? | B1 Q-8; B3 RF-4 | Keep; write the spread beside it |
| Q-108 | Record that the three posts form no chain? | B1 Q-9 | Yes; no relay chain for the early node |
| Q-109 | The −82.5 °C record against −77.0 °C? | B1 Q-10; B3 Q-4; B4 Q-5; B7 Q-6 | Spec governs in-run; UNVERIFIED; check after the run |
| Q-110 | EXEMPT marks for place adjectives and URL names? (orchestrator) | B1 Q-11; B2 Q-12; B3 Q-13; B4 Q-11 | Settle once in the standing lines; URLs are addresses; real-world names need none |
| Q-111 | May the relay's form stay unadopted? | B2 Q-1 | Yes; row 18 conditional |
| Q-112 | Does L258 rule out every handover of the orbital watch? | B2 Q-4 | Rules out a city node; a non-city node is the developer's call |
| Q-113 | Does the relay transmit upward? | B2 Q-5 | Hold; the interference half turns on it |
| Q-114 | The onward carrier? | B2 Q-6 | All candidates; none written |
| Q-115 | May real forms (logged transmissions; safety closures) inform Phase 7 before the DCI? | B2 Q-7; B6 Q-10 | As candidate forms and comparables of the kind of ground only, never law, model or reason |
| Q-116 | How are diffused, unchecked or funder-shared legs counted? | B2 Q-9, Q-10; B3 Q-12; B5 Q-3; B6 Q-1, Q-2, Q-4 | Once until the connection is checked; a sky-forced practice is a forcing, not a count; a funder root once only for practices the funder decides |
| Q-117 | Standing of the ~10% data-by-satellite figure? | B2 Q-11 | ONE SOURCE |
| Q-118 | Hwy 37's closed season? | B3 Q-1 | Canon's words only until ruled; if a shorter closure is chosen for play, the realism-versus-fun law decides it and is named |
| Q-119 | Kunlun's airport against the real site? | B3 Q-2 | Host list governs; season unwritten; L56 not adjudicated |
| Q-120 | The real site's temperatures and the record's colder later years? | B3 Q-3; B4 Q-2 | Spec governs; record side by side; caution after the run |
| Q-121 | May the supply's form (a store laid in, a reserve kept warm) be written? | B3 Q-5, Q-9 | Yes, form only; never fuel, technology, supplier or quantity |
| Q-122 | Narrow spine row 7 to the dark months? | B3 Q-6 | Yes |
| Q-123 | Do the instruments draw on the residents' supply? | B3 Q-7 | Hold both forms until what the city observes is written |
| Q-124 | Combustion at the city, or charge brought in; the machines' heat? | B3 Q-8; B5 Q-2 | No combustion written; machines' heat and the cold store as candidates; row 56 unmoved |
| Q-125 | The archive's form; any living or cryogenic strand; a growing room? | B3 Q-10; B7 Q-1, Q-4, Q-8 | Unwritten in-run; forms side by side; "one more catalog" fits a base keeping; none sited unless a Kunlun line adds one |
| Q-126 | Is the real operator's logistics run usable as site-access physics? | B3 Q-11 | As season and distance physics only; held until ruled |
| Q-127 | The READER data period? | B4 Q-1 | 2005–2025, January 2005 partly covered; after the run |
| Q-128 | Accumulation and density for spine REQ-6? | B4 Q-3, Q-4 | Design grade kept in-run; 22–24 mm and 300–310 kg/m³ recorded beside it |
| Q-129 | The satellite cold figure? | B4 Q-6 | Stays held; a surface temperature in small hollows, never the summit's air |
| Q-130 | The early humans' altitude? | B4 Q-7 | Check spec L91 after the run; no number in-run (`DR-16`) |
| Q-131 | Spine row 6 and am. row 19 wording? | B4 Q-8, Q-9 | As row 279; held conditional on site humidity |
| Q-132 | May the buried cold (~−58 °C) be written as site physics or as a store? | B4 Q-10; B7 Q-2 | As site physics, ONE SOURCE; no store or depth until a layout exists |
| Q-133 | The test-decides synthesis: standing and use? | B5 Q-1 | UNVERIFIED, count 3, a proposed reading, not a resolution |
| Q-134 | Which Unrecognized Instrument candidates go forward? | B5 Q-4 | All, none adopted; written as sharpening |
| Q-135 | May a scheduled redoing or a carrier done for its own sake inform Kunlun while faith waits? | B5 Q-5, Q-7 | As mechanism only; no rite, occasion, interval or calendar |
| Q-136 | Record that none of the real supports of an unordered keeping is on Kunlun's lines? | B5 Q-6 | Yes, for the relay and archive only |
| Q-137 | Does a roadless member tie hold without a contest? | B5 Q-8 | Yes for Kunlun, condition written |
| Q-138 | Correct the dated Step 3 datasheet? | B5 Q-9; B1 RF-9 | After the run, with the other datasheets |
| Q-139 | Roots: pick 2 under root (a); group 3's funder; the lab in root (b); group 5 #83; row 104? | B6 Q-3, Q-5, Q-6, Q-7, Q-8 | As row 297; joins provisional until the unit files name the legs |
| Q-140 | Row 118 and RF-2 wording? | B6 Q-9 | As row 296 |
| Q-141 | The "250,000 untouched plates" and "one labeling body"? | B6 Q-11 | Figure UNVERIFIED; once per designating body |
| Q-142 | May a leg's identity be inferred from its group row? | B6 Q-12 | Not as fact; mark "identity inferred" |
| Q-143 | Is each deep seed archive the other's safety copy; who tests? | B7 Q-3 | Ask; no relation written |
| Q-144 | Do equipment effects bear on a robot's body? | B7 Q-5 | No; equipment only; the body stays as canon has it |
| Q-145 | How humid is a warmed interior? | B7 Q-7 | Hold until a Kunlun line sets it |

### Reserved findings (found, not adopted)

| RF | Finding | Merges |
|---|---|---|
| RF-101 | Geomagnetic figures are of their era; a conjugate point with no in-world use; a "−81°58′" figure in a summary only | B1 RF-1, RF-12; B1 F39 |
| RF-102 | Moving parts stick in the cold at the real site | B1 RF-2; B4 F6; B7 F9 |
| RF-103 | The snowpack holds exhaust chemistry; marks go under within years | B1 RF-3; B4 RF-5 |
| RF-104 | Upward links through the cusp may flicker | B1 RF-4 |
| RF-105 | Satellite sunlit shares are calculation only | B1 RF-5 |
| RF-106 | Post distances differ by 1–6 km | B1 RF-6 |
| RF-107 | Polar-night dates are definitional | B1 RF-7 |
| RF-108 | Several annual means; the record's colder later years; suspect pressure months | B1 RF-8; B3 RF-3; B4 RF-1, RF-11 |
| RF-109 | The Step 3 datasheet is dated | B1 RF-9 |
| RF-110 | The −82.5 °C reading | B1 RF-10; B7 RF-9 |
| RF-111 | A modeled boundary layer over 30 m against a measured ~14 m | B1 RF-11 |
| RF-112 | The plume's peak NOx (1000× against 100×) | B1 RF-13 |
| RF-113 | Contact kept with nobody awake at the antenna | B2 RF-1 |
| RF-114 | L258's sole node against continuity as a network property | B2 RF-2 |
| RF-115 | HF a poor onward carrier | B2 RF-3 |
| RF-116 | The dipole distance on a sourced pole | B2 RF-4 |
| RF-117 | Nil relief; no line of sight from the summit | B2 RF-5 |
| RF-118 | The two-tier channel's priority rule as who decides | B2 RF-6, RF-7 |
| RF-119 | An onward line built for a relay first | B2 RF-8 |
| RF-120 | The relay's form tied to its equipment's generation | B2 RF-9 |
| RF-121 | The airport file's L54–56 and the dated "no airfield" | B3 RF-1, RF-2, RF-12 |
| RF-122 | A press report of meters-thick snow (not used) | B3 RF-5 |
| RF-123 | A working robot's heat as house heat (inference) | B3 RF-6 |
| RF-124 | Wind too little and too cold; a turbine said not to work | B3 RF-7; B4 RF-12 |
| RF-125 | Altitude derates combustion and equipment | B3 RF-8; B4 F5; B7 F6 |
| RF-126 | A heat store across the dark is the unlikely form | B3 RF-9 |
| RF-127 | The line runs both ways | B3 RF-10 |
| RF-128 | Fuel cold limits split; traverse volumes and durations; platform versions | B3 RF-13–RF-16 |
| RF-129 | Sastrugi in the dome's area, not shown at the summit | B4 RF-2 |
| RF-130 | The dry warm interior as the site of static and over-drying | B4 RF-3; B7 RF-6 |
| RF-131 | Drift as a failure form | B4 RF-4 |
| RF-132 | The city's structures may make drift | B4 RF-6 |
| RF-133 | The free store lies below the surface; height is warmer | B4 RF-7, RF-8; B7 RF-3 |
| RF-134 | The −98 °C surface figures | B4 RF-9 |
| RF-135 | Static is self-made | B4 RF-10 |
| RF-136 | Relearning that is too correct | B5 RF-1 |
| RF-137 | UNVERIFIED rows carry nothing | B5 RF-2 |
| RF-138 | "Count 1 until checked" convergences may rise | B5 RF-3 |
| RF-139 | The plant as record | B5 RF-4 |
| RF-140 | Rival reconstructions without a test | B5 RF-5 |
| RF-141 | The free tier as a reserve of practice | B5 RF-6 |
| RF-142 | A mountain telescope reopened by an institute | B5 RF-7 |
| RF-143 | Eclipse records as a sky referee | B5 RF-8 |
| RF-144 | The human night-shift form does not carry | B6 RF-1 |
| RF-145 | Polar orbiters on every revolution as a ground for the node | B6 RF-2 |
| RF-146 | Graded exclusions are contested; closures exist outside the list | B6 RF-3, RF-4 |
| RF-147 | Group 3's funder; a customer relation; a 110% sum; an 1888 handbook; a flood's freezing | B6 RF-5, RF-6, RF-7, RF-9, RF-10 |
| RF-148 | Machines where human presence is lethal (held) | B6 RF-8 |
| RF-149 | An instrument's anti-frost heat degrades its record | B7 RF-1 |
| RF-150 | A cryogenic or living strand puts CF-1's two halves inside the archive | B7 RF-2 |
| RF-151 | A holding's pre-arrival history governs its keeping | B7 RF-4 |
| RF-152 | Tin pest, contested and weak | B7 RF-5 |
| RF-153 | Brittle ice held to relax under a cold that slows relaxation | B7 RF-7 |
| RF-154 | A cold film archive's claims | B7 RF-8 |
| RF-155 | A cold restart after an outage | B7 RF-10 |
| RF-156 | In a supply failure the passive archive outlasts the instruments | B7 RF-11 |
| RF-157 | Colder than every built store is not proportionally better | B7 RF-12 |

### Requests

| REQ | Request | Merges | Sensitivity |
|---|---|---|---|
| REQ-101 | The documents wanted, through the developer only (no shell downloads) | B1 REQ-1; B2 REQ-3; B3 REQ-3; B4 REQ-2; B5 REQ-1; B6 REQ-3; B7 REQ-4 | low to moderate |
| REQ-102 | A physical layout, now with measured distances to test | B1 REQ-2; B7 REQ-6 | high |
| REQ-103 | The developer's communications-network notes (the ~14 dB figure) on a later list | B1 REQ-3; B2 REQ-2 | low |
| REQ-104 | Whether the city releases water vapor; interior air and humidity | B1 REQ-4; B7 REQ-2 | moderate |
| REQ-105 | The orbital structures, their orbits, the relay's bands and power | B1 REQ-5; B2 REQ-1 | high |
| REQ-106 | To the orchestrator: the graph hook was disregarded under `DR-145` item 2, with `DR-6` | B2 REQ-4; B3 REQ-7; B5 REQ-2; B6 REQ-4 | low |
| REQ-107 | The site weather station's data (winter wind, radiation, humidity) | B3 REQ-1; B4 REQ-4 | moderate |
| REQ-108 | Kunlun's supply form and reserve (spine REQ-5) | B3 REQ-2 | high |
| REQ-109 | The airport file's context for L54–56; the highway file on L174's closure | B3 REQ-4, REQ-5 | moderate |
| REQ-110 | The research log on a later list | B3 REQ-6 | low |
| REQ-111 | Spec L100–114; contract REQ-15's held figure | B4 REQ-1, REQ-5 | moderate |
| REQ-112 | Search strings carrying shared names kept verbatim and marked | B4 REQ-6 | procedural |
| REQ-113 | Kunlun's own archive lines and record-keeping lines | B5 REQ-3; B7 REQ-1 | high |
| REQ-114 | The unit files' names behind inferred identities and UNVERIFIED lines | B6 REQ-1, REQ-2 | moderate |
| REQ-115 | The physiology file's clothing lines (sheet L13–19) | B7 REQ-3 | low |

---

*Note on the PROOF blocks below: no positional line carries a name this brief forbids, so no EXEMPT line is needed; the blocks follow in
list order and nothing is written after the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: This file is a status check, not a findings summary.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2569-2661
LINES: 93
L1: # Step 3 — Research, aimed at what Step 2 named
LMID: the one least like the others. **Look at each pick at least far enough to know what it would have given.** ⛔ **LAW 0-P (`DR-144`, 2026-11-19): the pick list is the WHOLE list, the official picks and every row of the location's candidate list, whatever its tier; tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched (`DR-145`): every ULM run researches every pick fully. Full statement in its own section at the end of this file.**
LLAST: 
QUOTE: **Independent convergence among unconnected inspiration places is evidence.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 357-570
LINES: 214
L1: # 3. The capability frame — four quadrants
LMID: | **One absence** | One quadrant empty | *What does it mean to lack this entirely?* |
LLAST: 
QUOTE: **Ask not only where a deficit lives but what stands between.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: **Cost-dominant stands; grudging tolerance stays the thinnest.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: **One file per location**, named `[Location]_Research_Log.md`, appended to across sessions — **never rewritten.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **Dates, numbers, names and the detailed history still wait for after the ULM (`DR-16`)**; the robots' own disposal of the dead stays reserved (contract row 34).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_1.md
LRANGE: 41-54,269-542
LINES: 288
L1: ## Questions researched
LMID: | DE-4 | A separation distance for building heat and seeing, or a plateau station's heat-island measurement (A S26, B S131, C s211, C s219; C f36) | SOURCES | A · B · C |
LLAST: *A REQ 1 is carried as Q-3. A REQ 4 and C REQ-204 are process reports, recorded by the orchestrator, and not copied.*
QUOTE: **Sunless is not dark.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_2.md
LRANGE: 44-54,317-659
LINES: 354
L1: ## Questions researched
LMID: 
LLAST:   the list), and each is on the documents wanted list. *Sensitivity:* low. *(C REQ-203; B's canon note.)*
QUOTE: **The relay's real forms, side by side** (row 227's clauses; nothing here chooses Kunlun's):

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_3.md
LRANGE: 54-73,320-618
LINES: 319
L1: ## Questions researched
LMID: ## Dead ends
LLAST: | 8 | Reliability L44 (Half B first-pass only; a city's DETERMINED section supersedes it) | none cited | NOT CHECKABLE as a rule; its description MATCHES `16` L2256's live heading | A · B · C |
QUOTE: What heats a real still, cold, high house is the power plant's own heat.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_4.md
LRANGE: 57-74,315-588
LINES: 292
L1: ## Questions researched
LMID: - **Scope, not contrast (entry 2 L2654):** the 2016–2025 cold (finding 38), the Dome A area's sastrugi (finding 28) and the supersaturation
LLAST: | REQ-6 | To the orchestrator, procedural: verbatim search strings carrying real-world site names shared with locations of this universe are kept verbatim and marked (search log note) | procedural | B REQ-104 |
QUOTE: **So about 6–8 cm of snow lands and stays a year.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_5.md
LRANGE: 49-66,312-638
LINES: 345
L1: ## Questions researched
LMID: - **Scale:** every case is a site, a family, a team or a volunteer body of up to a few thousand; none settles a city of 148,497 (am. row 220).
LLAST:   unbooked keeping can be named or left open. Sensitivity: high. *(B REQ-103)*
QUOTE: **Synthesis: the test decides which reading holds.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_6.md
LRANGE: 37-50,269-493
LINES: 239
L1: ## Questions researched
LMID: | D11 | Montserrat's emergency order text (S77) | SOURCES | A |
LLAST: | REQ-4 | To the orchestrator, procedural: the graph-tool hook fired on Read calls and was disregarded under `DR-145` item 2, with `DR-6` | — | low | A REQ-3 · B REQ-104 |
QUOTE: The count stays 1 (all three readers).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_7.md
LRANGE: 46-60,339-666
LINES: 343
L1: ## Questions researched
LMID: | Heat kept away from a cold store / an instrument's anti-frost heat | the vault's service building (P15); the anti-frost trade-off (P39, P44) | different objects (a store, an instrument) | **not pooled** | C |
LLAST: | 9 | L44–46 (open items: siligel, rates, plating repair, coolant; cold death settled in part) | cold file L129–140 / L131–140; the sheet's own end section | MATCHES for the four open items; the cold-death clause NOT CHECKABLE (the sheet's end section is outside L1–50) | A39 · B105 · C SV209 |
QUOTE: **Cold slows aging; it does not stop it.**
