# Reader A — Kunlun, ULM Step 2 amendment, Stage B1: G7 synthesis of group 1 (Kunlun, Kunlun_K01, Kunlun_K02)

## 0 · Reading log
- Output file created (Write). Reading the list file next.
- List file read: 7 entries; matches the brief's §0 item 3 exactly (paths and spans). Brief and list agree; nothing to settle.
- Entry 1 (runbook, 2540-2568 + 2614-2624) READ, two Read calls. Admitted set 29 + 11 = 40 lines. First (2540) "# Step 2 — Build the spine"; middle (#20 = L2559) "   > other quarantined them. **Never report a shape ..."; last (L2624) "it.**".
- Entry 2 (generators, 106-124 + 240-309 + 357-424 + 571-636) READ, four Read calls. Admitted set 19 + 70 + 68 + 66 = 223. First (106) "# 2. The generator stack"; middle (#112 = L379) "A location's function is what it is *for*. ..."; last (L636) blank.
- Entry 3 (spine, whole) READ: the file's display cap split it, so two Read calls (1-385, 386-end); whole file, nothing outside it. The Read display showed 763 lines; `wc -l` gives 762 and `sed -n '763p'` prints nothing, so the display's line 763 was the phantom final line. Corrected: first (L1) "# Kunlun — ULM Step 2: the spine ..."; middle (#381) "     conditions their work needs.** On the cost-dominant ..."; last (L762) "| SP-24 | **The EXEMPT mark on entry 10's ...". (An earlier note here gave #382 and L763; both were wrong and are replaced by this line.)
- Entry 4 (unit Kunlun, 60-309) READ, one Read call (allow_large; the span is over the default display cap). 250 lines. First (L60) "## Claims tested"; middle (#125 = L184) "---"; last (L309) "---". Unit rows 1-102, RF-1 to RF-14, REQ-1 to REQ-7, Q-1 to Q-14.
- Entry 5 (unit K01, 52-301) READ in two Read calls (52-176, 177-301): the single-span read was refused by the tool as too large even with allow_large, so standing line 2 ("one Read per span") could not be met for this span; the two calls together cover exactly the span, nothing outside it. 250 lines. First (L52) "## Claims tested"; middle (#125 = L176) blank; last (L301) "---". Unit items 1-107, RF-1 to RF-15, REQ-1 to REQ-6, Q-1 to Q-13.
- Entry 6 (unit K02, 71-310) READ in two Read calls (71-190, 191-310), for the same reason as entry 5 (single-span read refused as too large); exactly the span. 240 lines. First (L71) "## Claims tested"; middle (#120 = L190) "(2) Leaving in general (rotation, return for feasts, ..."; last (L310) "---". Contributions 1-41, CV-1 to CV-9, CA-1 to CA-8, HF-1 to HF-19, RF-1 to RF-14, REQ-1 to REQ-4, Q-1 to Q-13.
- Entry 7 (rulings, 2095-2121) READ, one Read call. 27 lines. First (L2095) "## `DR-147` · ✅ **KUNLUN'S STEP −1 ..."; middle (#14 = L2108) "| | |"; last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED ...".
- Positional lines checked with `wc -l` and `sed -n 'Np'`, inside admitted ranges only. **Disclosed (recording law):** on two of those checks the `sed` output was piped through `cut -c` or `head -c` to shorten the display (never applied to a file); the brief names only `wc -l` and `sed -n 'Np'`. Nothing was read through them; every PROOF field below is copied from the Read display and confirmed against the full `sed` line.
- No graph-hook notice appeared in this reader's session.

**Citation key used below.** Unit `Kunlun` is cited as **KUN**, `Kunlun_K01` as **K01**, `Kunlun_K02` as **K02**: "KUN row 12" is that file's row 12; "K01 row 24" is K01's item 24; K02's contributions are "K02 row N", its own series as "K02 CV-3", "K02 HF-5", "K02 CA-2". Research lines (R1, R2) are that unit's. Spine rows are "spine row N"; "list (a)–(g)" is the spine's §1.4 list. **Standing words**, as the unit files give them: *written* (the unit's ordinary proposed contribution), *provisional*, *candidate*, *conditional*, *held*, *pointer*, *does not apply*. Nothing here is promoted. Pick numbers (#5, #26) are each unit's own.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL (762 lines) | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun.md` | 60–309 (250 lines) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K01.md` | 52–301 (250 lines; two Read calls, see log) | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K02.md` | 71–310 (240 lines; two Read calls, see log) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

**Generators used:** **G7** only, the real-world inspiration generator, as the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it (spine L88–89: deferred to Step 3 in the contract, profiled provisionally in the spine; `DR-138` item 2). G2, G3, G4, G5 and G8 appear only as the spine rows a contribution bears on. G1 not opened (`DR-8`). **Not opened:** everything off the list (the research logs R1/R2, §22, the candidate list, the culture, megasheet and vision files, `Test_Runs/`, the memory folder, the graph output). The units' provenance tables lie outside their spans and were not read.

---

## Group G7 profile by quadrant

*Every row is a statement about Kunlun as the spine states it (robot-only, 148,497 at Census I, ~4,093 m, mean about −54 °C, ~131 days of polar night). Merged rows give the mechanism once and cite every unit row; variants each unit adds stay beside it. A row that restates G2's physics or G3's function counts once with that generator (spine row 24's note; K02 Q-1; KUN row 64; K01 row 70). Bearing words are the unit files' own.*

### STRENGTH

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 1 | **The city is home at the work site: no base below, no mid-level, no rotation, no home elsewhere (divergence stated).** At the picks the human body's altitude limit sets living quarters 1,400–2,150 m below the work, and remote observing then empties the mountain. Kunlun's residents pay nothing for the altitude, so keepers live where the instruments stand, a fault and its fixer are near at every hour, and the dark season's continuity is not broken by travel. Any split returns only as warm interior against cold instruments (layout unwritten). | written; one root with G2 (spine row 3) | KUN rows 5, 15; K01 rows 7, 18 | row 3 SUPPORTS (by divergence); row 14 ADDS (what it does not notice it is good at); row 24 NARROWS and ADDS: its edge is **presence**, not precision alone (KUN row 15); CF-2 bears (K01 row 7) |
| 2 | **Observing as a service for requesters who never come.** Operators collect what others asked for; the records leave over a link. Whether anyone outside sends Kunlun requests is not written. | conditional | KUN row 6 | row 14 SUPPORTS; row 13 and list (b) ADD (a user need, not a mandate); row 17 NARROWS; row 18 ADDS; row 32, CF-9 SUPPORTS (counted once) |
| 3 | **The site's air is a condition, and it is not used up by use.** | written; no independent weight (G2's root) | KUN row 14; K02 row 11 (as divergence) and K02's rows 24–27 proposal | row 2 SUPPORTS (counted once) |
| 4 | **The keepers build and mend their own instruments; engineering that stays sits beside engineering that leaves.** K02 adds the self-repair form: crews inside make and repair what they need. What comes in from outside is matter, not skill (inference). | written | KUN row 24; K02 row 30 (its self-repair half) | row 14 SUPPORTS and ADDS; row 24 SUPPORTS; rows 15, 32 bear |
| 5 | **An inherited installation outlasts its first purpose and is taken up by a later one; what crosses is plant, not practice.** At the comparables the same staff turned a ring to new work, a later use inherited an older site's siting, and a habitat outlived its builders. **Kunlun's case is a change of hands without people:** no one who worked the equipment came with it. K02 adds that old works can come to govern daily life for centuries, and that their working life depended on unbroken upkeep, which Kunlun's founding did not carry; K02 row 29 adds that the seam includes what was never handed over. Nothing dated (`DR-16`). | written | KUN row 25; K01 row 8; K02 rows 15, 29 | row 20 SUPPORTS, NARROWS (KUN row 25; K02 row 15) and ADDS (K02 row 15); row 21 SUPPORTS (by contrast); row 22 SUPPORTS |
| 6 | **The defining record predates the institution.** A weather station's plates came before the lab; at Kunlun the site's communications-node period came before the city (`DR-147` item 2(a); `DR-148` item 3), and the city began with records older than itself. | written | K01 row 25 | row 20(3) SUPPORTS; row 21(2) SUPPORTS |
| 7 | **The site's oldest use may not be the one ranked first.** Its first use was communications, the nation's kind of need; the use the city ranks first may be the newer. Rests on the early node and the relay being one kind of work. | written, hedged | K01 row 26 | row 13 ADDS; row 20 SUPPORTS |
| 8 | **Heritage is a claim continuity earns.** A lab run without a break may claim heritage; Kunlun, where no practice crossed, may not. | written | K01 row 27 | row 21 and CF-6 NARROWS (by contrast) |
| 9 | **Practice formed at the working station; teaching followed the work.** | written | K01 rows 28, 46 (one root, counted once) | row 25 SUPPORTS and NARROWS; row 59's capacity half and list (d) ADDS (for Step 3.6, never before) |
| 10 | **One site, two purposes: watching the sky and tracking objects in space**, its time shared between a science purpose and a national mission, the national task booked separately. Whether Kunlun's relay and astronomy share instruments is not written; the defense side does not carry. | written | KUN row 31 | row 13 ADDS (a real form for its split); row 28 SUPPORTS; CF-4, list (b) bear |
| 11 | **Long tenure: one keeper can span the whole record.** A staff-heavy institution whose people stay for decades; at Kunlun the founding generation can still be resident at the height (frame RF-4, reserved), and keepers live at the site rather than handing over across generations. | written | KUN row 32; K01 row 31 (its divergence clause) | row 24, row 14(3) SUPPORTS; row 25 NARROWS (staff, not students); spine Q-8 SUPPORTS; row 21(3) would narrow (KUN row 61) |
| 12 | **The highest point as a platform for many instruments whose readings leave as they are made.** | written; once with G3 where it restates the function | K01 row 35 | rows 2, 14, 24, 37, CF-9, CF-3 SUPPORTS |
| 13 | **The cold keeps for nothing, and at Kunlun without a season; a long kept record becomes a reference others read through, and reading it costs.** Divergences stated: the comparables' frost alternates with sun and transforms what it keeps, and their keeping ends at a thaw; Kunlun's cold holds still, keeps things as placed, and on admitted figures does not thaw. | written; once with G2 (K02 Q-1); K01 row 40's chronology rests on UNVERIFIED lines | K01 row 40; K02 rows 24, 38 | row 1, CF-1, row 17, row 37, row 64 SUPPORTS; STRENGTH ADDS a reference others route through (K01 row 40); row 24 gains "the keeping is unconditional here" (K02 proposal) |
| 14 | **The site's conditions made the place a laboratory others came to (divergence stated):** at the comparable outsiders ran the science and residents were its subject; at Kunlun the residents are the observers. | written; once with G3; one root inside K02 (K02 CV-3); 1972 lab and cutoffs UNVERIFIED | K02 row 8 | rows 2, 14 SUPPORTS; rows 13, 21 SUPPORTS by contrast |
| 15 | **An acute failure at the limit is met first by whoever is near** (neighbors, self-rescue), not by an outside body: at Kunlun the nearest warm interior that is not the resident's own. | written | K02 row 1 | row 8 SUPPORTS and ADDS; row 56 NARROWS (chronic remedy in the parent, acute one next door); row 44 SUPPORTS |
| 16 | **Observing need not be seasonal: radio observing runs day and night.** CF-2's inverted year holds for observing by light only; Kunlun's bands are unwritten. | written (a narrowing) | K01 row 19; the same premise is KUN row 27's Step 3 check (KUN row 93) | CF-2 and row 2 NARROWS |

*Does not apply (STRENGTH):* K02 row 23 (inventing a reason to come after each bust). *Conditional, does not apply as written:* K01 row 45 (a place's own "normal").

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 17 | **A high site makes none of what it runs on; supply comes from beyond along one line, through infrastructure someone else keeps, and a lean supply cuts the record, not the place.** A real comparable for "in the parent", never a ground for Kunlun's supplier, which stays unwritten. Variants kept: one event on the one line takes the supply down, and contact and warmth would then fail together (KUN row 16, inference); a store refilled on a schedule along one road, its span at the pick 2.0–2.7 weeks on raw 2009 figures (K01 row 10, the pick's figure, not Kunlun's); when supply is in doubt the science stops first (K01 row 20); a local failure spreads where its remedy is the scarcest good (K02 row 2, candidate only); sustained for centuries, never self-sustained (K02 row 16); closure fails from inside and the outside remedy is admitted late, at a public price (K02 row 32). | written (K02 row 2's spread: candidate) | KUN row 16; K01 rows 10, 20; K02 rows 2, 16, 32 | rows 7, 15, 30, 38 SUPPORTS; row 56 SUPPORTS (stays provisional); row 44 NARROWS to what Step 3 must find, a store's span and a haul rhythm (K01 row 10); list (c) SUPPORTS; CF-2(3) SUPPORTS (K01 row 20); row 6 ADDS a question (K02 row 2) |
| 18 | **In the dark season there is no daily window for upkeep:** upkeep and observing compete for the same dark hours. | written | KUN row 7 | row 4 and CF-2 ADD; CF-2 NARROWS (with row 33); row 10 SUPPORTS; folds under row 57's address (KUN row 67) |
| 19 | **The work earns nothing, and Kunlun has no visiting public** to defend its dark: its keeping rests on the residents alone (inference). | written | KUN row 8 | row 15 SUPPORTS; ADDS a divergence |
| 20 | **Funding follows the users: the facility re-sorts itself around whoever pays.** On this form the mandated share (`DR-147` item 1) follows the parent's needs and astronomy, ranked first, sits in the share nobody orders: **the work the city ranks first is the most exposed.** A form only; §22 governs. | written; provisional until §22 is read | KUN row 26 | row 15 SUPPORTS; CF-4 NARROWS (to "which work does the mandate cover?"); row 13, list (b) bear |
| 21 | **No yearly intake of people to be formed; specialists arrive already formed.** Trades are renewed by residents already there or by arrivals drawn by the function, whose source is unwritten. K02 places the same mechanism under STRENGTH (competence selected before arrival). | written; K02's half provisional on frame AS-10 | KUN row 33; K02 row 30 | row 25 NARROWS (to "no intake"); row 40 SUPPORTS; row 35 SUPPORTS; row 61 SUPPORTS (K02) |
| 22 | **Learning that is not a curriculum** (members teach members; the last practitioners set the next round). | held (KUN Q-2) | KUN row 34 | would NARROW rows 25, 61, list (d), row 19; row 48 |
| 23 | **Equipment made for lower ground can fail at the site**, a second cause of row 9's cost beside the cold; the city's engineering is where adaptation would sit (inference). | written; Step 3 checks | K02 row 25 | rows 9, 26, list (e) ADDS; row 14 ADDS (inference) |
| 24 | **Parts come from far away; the real station closes for winter, and Kunlun cannot:** a failed part waits on the one road, in the dark months too. | written; steps 2–3 inference; season dates UNVERIFIED | K01 row 41 | rows 9, 15 SUPPORTS |
| 25 | **One way in: a blocked road leaves the keepers in place and cuts what they live on**, so failure moves toward warmth, not the record. | written | K01 row 29 | rows 29–30 SUPPORTS in kind |
| 26 | **The remedies, and even the tests, for a place's own hazards sat outside it.** | written | K02 row 10 | rows 56, 60 SUPPORTS |
| 27 | **Hardship reported outward to win outside money**, against row 17's late admission: one address, two objects (the place's picture of itself; its application for the remedy). | both-are-true candidate; no label | K02 row 26 (with K02 row 32) | row 56's expected shadow (candidate) |
| 28 | **Altitude binds human bodies only; what is unlivable for one body is the native condition of another.** Every pick's altitude rules and illness are human; adapted humans also carry a measured burden; people live permanently at about 3,600–4,000 m, so spec L25's ceiling clause is narrowed, not met, on altitude alone. Kunlun's exclusion stands on spec L91's altitude **and** cold together, with the protective policy and the early deaths behind it (`DR-147`; `DR-148` item 3). For the early humans: pointers only; no number, date, name or mechanism. | does not apply to the residents (KUN row 17; K01 rows 9, 47; K02 row 3); written (K02 row 9) | KUN row 17; K01 rows 9, 47; K02 rows 3, 9 | CF-7 SUPPORTS `DR-147`'s two-object re-read; row 5 SUPPORTS and NARROWS (a human body's limit, K02 row 9); row 58's ground NARROWS (KUN row 17; K01 row 47); spec L25 narrowed (K01 row 47) |

*Does not apply (DEFICIT):* KUN row 18 (no one else holds the site; listed under DEFICIT / GRUDGING TOLERANCE); K01 row 9 (human altitude illness), K01 row 30 (the melt), K01 row 36 (water), K01 row 37 (ground that thaws), K01 row 47 (to the residents); K02 row 3 (to the residents), K02 row 11 (the work consuming its ground), K02 row 39 (when the frost fails).

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 29 | **Keeping running things is a named, visible trade, while warmth stays everyone's and unnamed.** A workshop at the work site (KUN row 9); round-the-clock coverage by a rotating trade written in a log (KUN row 28; K01 row 31); a small, cross-trained, long-serving crew holding the order of what is cleared first (K01 row 14); critical systems with a named keeper and routine chores rotated (K02 row 34). **Scale caution:** station-scale crews do not settle a city of 148,497 (K01 row 42; K02 row 34). | written | KUN rows 9, 28; K01 rows 14, 31, 42; K02 row 34 | list (e) ANSWERS for instruments and access; row 9 SUPPORTS and NARROWS (likely named, not distributed); rows 17, 18 SUPPORT; row 26 SUPPORTS; row 43 NARROWS for this cost only; row 55 sharpened: a **named** half and an **unnamed** half (KUN row 9); row 54 SUPPORTS (loss found afterward as a gap in the log) |
| 30 | **Provision and rest on more than one schedule: the shared night becomes a standing courtesy of quiet, and the supply has no off-hour.** Night keepers rest and charge at other hours; the support side works to the minority's hours. | candidate (KUN row 10); written (K01 row 11) | KUN row 10; K01 row 11 (same facility as row 50, see G-1) | row 8 ADDS; row 10 NARROWS and ADDS (the made night need not be one night); row 18, spine RF-13, CF-2 SUPPORT / ADD |
| 31 | **Retired instruments, and anything set down, leave only by someone's work.** On the dome nothing is carried off by weather, so the ground near the best seeing fills unless removal is recurring work (inference). | written | KUN row 19; K02 row 24 (its accumulation step) | spine Q-3 ADDS and NARROWS toward "a standing cost in kind"; row 1's accumulation face SUPPORTS; row 11 ADDS a second object |
| 32 | **An authority relation with a term must be kept and renewed.** Termed awards and a lease with an end date; a support body paid by its users lapses with them. Unplaced where no term is given (NOIRLab); one comparable's lease is perpetual and does not support it. | written; provisional (KUN Q-3) | KUN rows 20, 29; K01 row 13 (the same lease as KUN row 20: one root) | row 26 and spine Q-9 placed as standing cost where termed; row 55 SUPPORTS (lapse); CF-4 to be re-read against §22 |
| 33 | **A run season and a build season:** on the spine's reading of observing by light, the dark is the run season and the light, also the least cold, the build season; a skipped build season shows as gaps in the next dark season's record. | written; candidate on CF-2 pending Step 3 physics (row 16) | KUN row 27 | CF-2 ADDS and NARROWS; row 9 ADDS (a season); row 12 ADDS |
| 34 | **The user pays by the log:** the institutional draw could be booked to the work while residents' warmth stays unbooked, so the city could know what its work costs and not what its living costs. **Placement split:** KUN sends the same practice, from the same facility's fuel log, to Phase 7 only. | candidate (K01); Phase 7 only (KUN) | K01 row 12; KUN row 21 | rows 43, 55 ADDS (K01); rows 43, 47, 74 bear in Phase 7 (KUN) |
| 35 | **Upkeep paid from service income, with fixed shares routed up to the parent:** a research body's relation to its parent as a booked ledger, not an order; if the service's demand falls, the research lapses first. | written; a form, read beside §22 | K01 row 48 | CF-4, list (b), (c) ADDS a comparable; row 13 ADDS |
| 36 | **Keeping an old installation current by periodic refits.** | written | KUN row 35 | row 22 SUPPORTS |
| 37 | **A physical inheritance's upkeep never closes, and it fails at once (collapse), while records and observing fail by lapse.** | written | K02 row 17 | row 22 SUPPORTS and ADDS; rows 54, 55 ADDS (the failure-mode axis); row 31 SUPPORTS; list (e) |
| 38 | **The habitable interior is manufactured, and idle equipment still draws:** cutting the record in a lean winter does not cut the instruments' whole cost. | candidate on two UNVERIFIED lines | K01 row 21 | row 8 SUPPORTS; row 55 SUPPORTS; CF-2(3) NARROWS; row 9 ADDS |
| 39 | **The condition is booked as pay only where workers have a home elsewhere;** at Kunlun it has nothing to attach to, so nobody can bargain over it. | written; provisional (frame G0-5) | K01 row 22 | row 8 SUPPORTS (by divergence) and ADDS; row 56's under-reporting SUPPORTS |
| 40 | **Warmth priced by season and posted:** a contrast Kunlun does not have on admitted lines. | written | K01 row 38 | CF-2 SUPPORTS and ADDS; row 8 ADDS a contrasting comparable; row 74 ADDS |
| 41 | **A basic supply bought from outside at a multiple of its price, for generations** (with row 17). | written | K02 row 12 | rows 8, 44, 56 SUPPORTS |
| 42 | **The fabric of the rest-place sets the size of the warmth cost**, so the cost is not uniform across residents. | written; provisional | K02 row 5 | row 8 ADDS; row 49, spine REQ-11 bear |
| 43 | **On a short supply, what is shed first is decided by a written order someone keeps.** At Kunlun warmth is not comfort, so the comparables' comfort-first order does not carry; CF-2's third order stands. | written | K02 row 33 | row 8 ADDS; CF-2(3), row 55 SUPPORTS; row 47 ADDS |
| 44 | **A closure held by agreement, not by lock, gives way where pressure meets it.** | written | K02 row 35 | row 10 SUPPORTS |
| 45 | **The preserver is free; using it costs the coldest hours** (the named axis's two halves in one practice, from an unrelated root). K01 row 40's second order says the same of reading a kept record. | written | K02 row 40; K01 row 40 (second order) | CF-1, CF-2, row 4, row 17, row 64 SUPPORTS |
| 46 | **The snow code does not follow at Kunlun's scale;** the form is narrowed (slow and cumulative), the size left to spine REQ-6. | conditional | K02 row 27 | row 11 NARROWS (form only); row 43 pointer |
| 47 | **Upkeep by a sole keeper** funded by users and, at the end, by loyalty. | candidate; possibly vivid (K01 row 80) | K01 row 32 | rows 22, 43 ADDS a candidate |
| 48 | **A need declared with no named payer stays unmet.** | held, pointer pending §22 | K02 row 13 | rows 43, 44, CF-4's open part |

*Does not apply (STANDING COST):* KUN row 11 (keeping two places); KUN row 36 (the host town's costs); K02 row 4 (living at the limit by rotation). *Not carried:* K01 row 23 (apportioned duty, a surrounding community's).

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 49 | **The keepers on another clock pay in the city's company:** the night crew rests while the city works, meets it only at the handoff, and reads the cost as the job; off-clock work is served on the day clock's terms; the keepers' cost reads as dedication. **The work the city ranks first is done by the residents its day sees least.** | written, provisional on frame AS-9 (KUN row 12, two independent picks at the least); candidate (K01 rows 15, 31) | KUN row 12; K01 rows 15, 31 | list (a) ADDS; rows 27, 42 ADD; row 10 NARROWS (a rotation, not a clock of one's own); rows 10, 18, spine RF-13 SUPPORT; row 55 ADDS; row 54's "who is told" sharpened |
| 50 | **Rest at all hours under a standing quiet rule, beside one shared night:** the resters' rest is paid for by everyone near them, in restraint. | written | KUN row 22 (same facility as row 30) | row 10(3) NARROWS; spine RF-13, spine Q-6 bear; list (a) ADDS; row 12 (evidence) |
| 51 | **Called out of rest:** an interrupted overnight recharge, read as the work; what it costs a robot is not written. | written; provisional on AS-9 and G0-5 | KUN row 30 | list (a) ADDS; rows 7, 8, 18, RF-13 bear; row 55 ADDS |
| 52 | **A watch kept at the post, outside the city's warmth provision:** permitted, unprovided. | written; provisional | K02 row 19 | rows 18, 41 ADDS |
| 53 | **The still watcher's shadow holds only while no public exposure rule exists.** Real high sites write the limit (a dose, a partner, a check); a ruled limit is a policy and leaves the frame (`02` §3.3); a limit kept by practice would leave row 12 a true tolerance. | condition (K01 rows 16, 24); written (K02 row 36); candidate (K01 row 33) | K01 rows 16, 24, 33; K02 row 36 | row 12 and CF-3 NARROWS (their standing depends on Phase 7); list (a) ADDS the condition |
| 54 | **Stillness outdoors narrowed by working from inside:** the reason to work from elsewhere is cold, not altitude; the outdoor stillness falls on fewer acts, above all the resident who watches the sky with her own eyes. | candidate; provisional on frame Q-5 and a layout | KUN row 23 | row 12 and CF-3 NARROWS |
| 55 | **Resting outside the kept warmth is permitted and paid privately** (a second object for row 12: where the rest is taken); someone may patrol for the still resident outside; waiting in the cold reads as the work. | written, provisional on frame Q-5 (K02 rows 6, 18); provisional support only (K02 row 41) | K02 rows 6, 18, 41 | row 12, CF-3 SUPPORTS and ADDS; Phase 7 ADDS a question (K02 row 18); row 42 SUPPORTS (K02 row 41) |
| 56 | **The resident outside what the city provides: permitted, unprovided, and absent where decisions are made.** If warm interiors differ in fabric or distance, the difference is paid by those in the poorest fabric. | written; the fabric half conditional | K02 row 28 | rows 12, 19, 41 SUPPORTS; row 47 ADDS; row 8 conditional |
| 57 | **The city's own light against its own sky:** no town stands outside Kunlun, so the only light near its instruments in the polar night is its own; whoever lights the dark pays nothing herself. | candidate (REQ-2 below) | KUN row 13 | list (a) ADDS; rows 27, 42 ADD; row 2 NARROWS; CF-2 ADDS; row 12 ADDS |
| 58 | **A cap yields to the emergency at a named keeper's discretion;** rescue is paid in others' comfort and read as hospitality. Same object as row 15 (who absorbs a shortfall), another quadrant. | candidate | K01 row 39 | list (a) ADDS; row 8 ADDS |
| 59 | **Access to the oldest holdings permitted, finding them made costly by concealment.** | candidate; transcription risk | K01 row 44 | list (a) ADDS; row 1(3) SUPPORTS |

*Does not apply (GRUDGING TOLERANCE):* KUN row 18; KUN row 37 (pending Q-15 below); K01 rows 34, 43, 49; K02 rows 7, 14, 20 (divergence: at Kunlun the cost is placelessness, not dishonor; supports row 19), 21, 37 (a pointer). *Held:* K02 row 22 (own-account work, UNVERIFIED). *Prohibitions sent to Phase 7:* K01 row 17.

**Counts:** STRENGTH 16 · DEFICIT 12 · STANDING COST 20 · GRUDGING TOLERANCE 11 (59 rows). **Merged from two or more units (15):** rows 1, 3, 4, 5, 11, 13, 17, 21, 28, 29, 30, 31, 32, 34, 45.

---

## Convergence across the group

*`DR-141` item 3 (entry 1 L2620): unconnected places, same practice, same reason, count separately; a shared root counts once. Connections checked only from what the unit files record. **Cross-unit links found:** (i) KUN's Maunakea mid-level facility and K01's #5 Hale Pōhaku are one facility (both quote its "sleeping at all hours" rule: KUN row 22, R2 L130; K01 row 11, R2 L22); (ii) KUN row 20's Maunakea lease and K01 row 13's master lease both end in 2033: one lease; (iii) the mid-level center named for a person who died is the same pointer in KUN row 39 and K01's #5 note; (iv) K01 row 70 records #22's air-shower experiment as begun by a scientist from KUN's pick 4 university (UNVERIFIED); (v) KUN's pick-1 region (the brotherhoods), K01's two La Paz institutes and K02's four highland picks: whether these are one region is **not recorded**, so they are counted once until checked.*

| # | Practice, and its reason | Unit rows and internal counts | Connection checked | Group count | Bears on |
|--:|---|---|---|---|---|
| G-1 | **The place makes room for a crew that keeps the instrument's hours** (day sleeping, night provision, quiet at all hours), because the instrument's working time overrides the human day | KUN row 43 (two, three if the mid-level facility is independent); K01 row 60 (one: #5 and #6 share a partner); K01 row 11 | Link (i): K01's #5 is KUN's mid-level facility, and #6 joins it by K01's shared partner, so K01 adds no root. NOIRLab and CHESS share a funder only | **At least two** (NOIRLab; CHESS); **three** if the mid-level facility (with #6) is independent of NOIRLab | rows 30, 49, 50; spine rows 10, 18, RF-13 |
| G-2 | **A practice is learned by working beside the one who does it, not at a school**, because the practice lives in the doing | KUN row 46 (three, Q-10); K01 row 61 (one: one university); K02 CV-2 (at most two, possibly one) | Observatory cases (NOIRLab, CHESS) independent; the regional cases (KUN's brotherhoods; K01's university; K02's highland picks) unchecked against each other (link v): counted once | **At least three** (NOIRLab; CHESS; the regional root once); **up to six** if the regional cases prove unconnected | rows 9, 21, 22; spine rows 21, 25, 59, 61; list (d) |
| G-3 | **A remote high site is supplied from beyond along one line**, because it makes none of what it runs on | KUN row 52 (two); K01 row 53 (four); K02 CV-1 (held as a shape: its immediate causes differ) | Link (i): KUN's mid-level fuel log is K01's #5, counted once; KUN's two NOIRLab sites once; K01's #6, #22, #23 separate operators | **Five** for the stated reason (NOIRLab; Maunakea mid-level / #5; #6; #22; #23), or four if #5 and #6 are joined by their partner; K02's four stay a shape, not counted | rows 17, 41; spine rows 7, 15, 38, 56 |
| G-4 | **A small named on-site trade carries the upkeep** | KUN row 45 (two; reason: precision parts are needed where the instrument runs); K01 row 59 (three; reason inferred: a remote site, few hands); K02 row 34 (one pick) | No cross-unit root found | **Not summed:** the reasons differ or are inferred. Two for KUN's stated reason; K01's three stand on an inferred reason | row 29; list (e) |
| G-5 | **Living below the work, base apart from summit**, a divergence Kunlun does not take | KUN row 49 (two); K01 row 51 (two) | Link (i): Maunakea's levels and #5 one root; #6 joins by partner; #22 independent; Kitt Peak's reason is mixed ("cannot, or need not") | **Two** for the altitude reason (Maunakea / #5 / #6 once; #22); three with the NOIRLab bases on a mixed reason | row 1; spine row 3 |
| G-6 | **Altitude is the defining constraint on human presence** | KUN row 53 (two); K01 row 52 (a physical cause; five places); K02 rows 3, 9; K02 CV-3 (the apparatus built by outsiders, once) | A physical cause, not a diffused practice | **Grounds the constraint, not a practice,** in all three units | row 28; CF-7; spine rows 5, 58 |
| G-7 | **Cold, dry, high places keep long records; the climate is the preserver** | K01 row 54 (three, one strand UNVERIFIED); K02 row 38; KUN silent (KUN RF-8) | No connection recorded between K02's farming practice and K01's stations | **Four independent**, all on G2's root: real-world comparables, not an independent generator (K02 Q-1) | rows 13, 45; spine rows 1, 37, 64 |
| G-8 | **An installation turned to a new purpose** (KUN: the first program ended) / **a humble post first, science after** (K01: someone had to be there first) | KUN row 54 (two); K01 row 55 (four); K02 rows 15, 29 (no count) | Link (iv) concerns a different practice (the lab's origin, not the antenna's reuse); otherwise none | **Not summed: two reasons.** Two and four, separately | rows 5, 6; spine row 20; `DR-147` item 2(a) |
| G-9 | **The science's continuation hangs on an outside funder's term or choices**, because the research does not pay for itself | KUN row 50 (once: one funder); K01 row 63 (three: #22 and #29 once) | Link (ii): one lease; Maunakea holds a NOIRLab program, so K01's #5 is counted with KUN's funder root; K02 RF-14 a pointer, not counted | **Three** (the national funder root; #22/#29; #23) | row 32; spine row 55; CF-4 |
| G-10 | **An invisible bodily limit made public by rule** | K01 row 56 (one); K02 row 36 (the analog stations' rules) | Reasons differ (hypoxia; a simulation's protocol) | **Not summed**; recorded | row 53 |
| G-11 | **A place closed to a category of people for their protection** | K01 row 62 (one); KUN row 42 (pointer); K02 RF-12 (contrast) | — | **Pointers only:** Kunlun's ban is a safety measure from experience (`DR-148` item 3) | RF-3 below |
| G-12 | **Help in an acute failure comes from those on hand** | K02 CV-7 (weak, at most two); K01 row 58 (a hut's rule) | Reasons differ | **Not summed**; weak | rows 15, 58 |

**Unit-internal convergences carried, with their counts:** KUN row 43 (two, or three) · row 44 upkeep out of working time (two) · row 45 (two) · row 46 (three) · row 47 standing gathering of peers (two; Q-18) · row 48 host town (three; a divergence) · row 49 (two; divergence) · row 50 (once) · row 51 dark-sky rule (once until checked) · row 52 (two) · row 53 (two) · row 54 (two); not counted: rows 55, 56, 57. K01 row 51 (two) · row 52 (constraint) · row 53 (four) · row 54 (three) · row 55 (four) · row 56 (one) · row 57 small on-mountain workforce (two; a pointer, RF-27) · row 58 science stops, plant kept (two) · row 59 (three) · row 60 (one) · row 61 (one) · row 62 (one) · row 63 (three). K02 CV-1 (shape) · CV-2 (at most two) · CV-3, CV-4, CV-5 (once each) · CV-6 invented festivals (candidate, up to three; does not apply in-run) · CV-7 (weak) · CV-8 uninsulated shelter (two) · CV-9 the young leave (weak).

---

## What the group would move in the spine

*A proposal for Stage B2, never a rewrite.*

| # | Spine part | Where the units agree | Where they differ (both sides, with unit rows) |
|--:|---|---|---|
| P-1 | **(a) Grudging tolerance** (rows 27, 42) | All three move row 27 off "silent at names-only" (KUN row 58; K01 row 64; K02 (a)). Row 12's ground stands; the condition that its shadow holds only while no rule is written (row 53) is shared by K01 and K02 and not opposed by KUN | **Standing of what enters:** KUN admits one entry, the night crew, two independent picks at the least (KUN Q-4); K01 carries candidates only (K01 Q-4); K02 writes entries 6, 18, 19, 28, 36, 41 but would not count supports as new entries (K02 Q-11). Whether the quadrant stays the thinnest: each unit leaves it to Stage B |
| P-2 | **(b) CF-4 and row 13** | `DR-147` item 1 moved CF-4's premise before any G7 (KUN row 59; K01 row 65; K02 (b)); G7 offers forms only, after §22 is read at its source; Kunlun's agreement terms are never written from them | KUN proposes re-reading CF-4 as "which work does the mandate cover?", astronomy likeliest in the free share, and finds that the authority funds through an operator, so list (b)'s "the observatory answers to the nation" branch does not hold (KUN row 59). K01 offers ledger forms and decides nothing (K01 row 65); K02 leaves it standing and refuses the forced-labor draft as a ground (K02 (b); RF-29) |
| P-3 | **(c) The supply's address** (row 56) | "In the parent" supported, provisional, by all three (KUN row 60; K01 row 66; K02 (c)); no unit gives a local source | K02 narrows it for acute failures (row 15) and adds the under-/over-reporting candidate (row 27); K01 names what Step 3 must find (row 17) |
| P-4 | **(d) Rows 21, 25, 59, 61** | Row 59's "nowhere at all" stands for the handed-down form (KUN row 61; K02 (d)); its capacity half gains mechanisms from all three (rows 9, 21; G-2) for Step 3.6 | **Row 61 (CONFLICT):** KUN leaves it standing, diffuse and provisional (KUN row 61, Q-14, its own readers split); K01 narrows it toward "in its own present" as a candidate (K01 row 67); K02 SUPPORTS the diffuse address (K02 (d), row 30). **Row 25:** KUN narrows to "no yearly intake" (KUN row 65); K01 narrows to "practice formed at the working station" (K01 row 67); K02 keeps the note and would add the supply deficit to it (K02 rows 24–27 proposal). **Row 21's third order:** KUN would narrow it if the relearners are resident at the height (KUN row 61); K02 keeps row 21 and offers "the seam happens once" as a Step 3 proposal (K02 (d)) |
| P-5 | **(e) Rows 9 and 26** | Instrument and access upkeep is a named trade; warmth's payer stays unwritten (row 29) | **Row 26's authority note:** KUN places it as standing cost where termed (KUN row 62); K01 does not reach it (K01 row 68); K02 leaves it untouched. **Deep cold's cost to instruments:** not covered by any unit of this group (KUN row 62; K01 rows 21, 30, 37 touch draw and thaw only; K02 row 25 is altitude design) |
| P-6 | **(f) The shape** (rows 51–52) | W untouched; F stays cost-dominant; grudging tolerance less thin (KUN row 63; K01 row 69; K02 (f)) | Counting bases differ (K02 (f) gives raw upper bounds; K01 counts supports once); Stage B2 recounts under the spine's rule |
| P-7 | **(g) The shared-root check** | Each unit ran it internally (KUN row 64; K01 row 70; K02 (g)) | Cross-unit links (i)–(v) above are new at this stage and must be applied before any B2 count |
| P-8 | **Rows 24–27** | Row 24 supported and widened by all; row 27 moved (P-1) | Row 24: KUN narrows "extreme" to altitude for humans and names presence as Kunlun's edge (KUN row 65); K02 adds "keeping unconditional" and "not used up", once with G2. Row 26: see P-5; K02 would add its rows 5, 17, 25, 33, 34 |
| P-9 | **The named axis** (row 64) | Left standing by all three | KUN supports the second half and is silent on the first (KUN row 66; RF-12); K01 supports both, sharpens "for nothing" (no thaw at Kunlun) and bounds row 55 in scope (a failed keeping cannot be bought back) (K01 row 72); K02 supports both from an independent root (row 45), divergence stated |
| P-10 | **Deficit addresses** (rows 56–62) | Row 56 supported; row 57 stands (row 18 folds under it, KUN row 67); **row 58's address stands, its ground worded as altitude and cold together (spec L91) with the protective policy** (KUN row 67; K01 row 73; K02 addresses row); row 60 supported (K02 row 10); the count of six is unchanged | Row 61: P-4 |
| P-11 | **CF-7** | All three support `DR-147`'s two-object re-read (KUN row 68; K01 row 74; K02 CF-7 row); K01 and K02 propose closing it on objects | — |
| P-12 | **CF-2** | All keep the inverted year for observing by light | KUN holds the run-and-build year as a both-are-true candidate pending physics (KUN row 89, Q-9). **CF-2's third order:** K01 narrows it (idle equipment still draws, row 38; K01 Q-9); K02 says it stands as written (row 43; K02 Q-10). Different objects (how much the cut saves; what is cut first), so both can stand: for B2's both-are-true test |
| P-13 | **Row 10, the made night** | All three move it the same way: KUN narrows (a rotation, row 49); K01 narrows and adds (many nights, row 30); K02 supports its third order (row 44) | — |
| P-14 | **Row 13 and the relay** | — | KUN adds one site's time shared between science and a national mission (row 10); K01 adds the nation's kind of need as possibly the oldest use (row 7, hedged) and a possible conflict inside G3, relay emissions against observing, for Step 3 (K01 row 75) |
| P-15 | **Rows 20, 22, 35, 54, 55** | — | K02: physical inheritance fails by collapse (W), records by lapse (F) (row 37); row 20 narrowed by KUN row 25 and K02 row 15; row 35 narrowed: Kunlun's turnover, if any, cannot come from altitude (K02 row 4) |
| P-16 | **Row 19 and the free share** | Re-read under `DR-147` item 1 (K02 RF-6; KUN row 34, held; K01 row 57's pointer) | — |
| P-17 | **"G7 cannot move G2's physics"** | Stands in all three (KUN row 69; K01 row 76; K02) | — |

---

## Cautions carried

| # | Kind | What | Unit rows |
|--:|---|---|---|
| C-1 | **Transcription** | The human apparatus: base town and summit, the mid-level dormitory, stepped hours, rotations, oxygen, exams. Its reason is a body Kunlun's residents do not have; only a cold-adjusted short distance survives, as a candidate (row 54) | KUN row 70; K01 row 77; K02 CA-1 (5) |
| C-2 | **Transcription** | The surrounding peoples' and host towns' practices (sacred-mountain disputes and ceremonies, community funds and offerings, saint's feasts and dance brotherhoods, mining ritual life, festivals). They belong to those peoples; Kunlun has no prior population at its site; faith, holidays, music and festivals wait (`DR-140`). Only mechanisms are taken (G-2 uses how the brotherhoods learn, not the dance) | KUN row 71; K01 row 78; K02 CA-1 (1)–(3), (6)–(8) |
| C-3 | **Vivid details that do not follow** | Meals, night lunches, signed-for food, fees, bottled water; anonymous hacks; sun alignments; mascots; the walk of about 20 km (evidence of a kind of cost only); fires that burn whole blocks (a Step 3 question only); food purposes (robots charge; they do not eat on any admitted line); superlative naming; the sole keeper (row 47) and the unmarked oldest tree (row 59) unless earned | KUN rows 72, 73; K01 rows 79, 80; K02 CA-2, CA-3 |
| C-4 | **An invention, named and not carried** | "The city's instruments stand on the early humans' burial ground." Layout is unwritten; the burial's form is reserved (`DR-149`) | KUN row 74 |
| C-5 | **Coincidences** | The national language shares a name with one comparable island's language (a costume); one real-world name in KUN's R2 L102 coincides with a Tepenian location's name (not used anywhere); elevation matches at about 4,067 m and 4,080 m carry nothing for robots | KUN rows 75, 80; K02 CA-2 (1); RF-6 |
| C-6 | **Wording** | "Heritage": not carried; continuity earns it, and Kunlun's practice did not cross (row 8) | KUN row 76; K01 row 27 |
| C-7 | **Not carried** | Defense strands; astrotourism and visitor centers (no human may be present); a claimed geomagnetic force (check the physics, do not assume it) | KUN rows 77, 78, 79 |
| C-8 | **Scale** | Crews of four to eight and station staffs of tens do not settle a city of 148,497 (rows 29, 52; K02's small-team dynamics) | K01 row 42; K02 row 34; K02 CA-4 |
| C-9 | **Sensitive histories** (as the rounds report them; none carried) | Leases and land disputes, arrests, strikes, a 1965 killing of miners, water cutoffs and land exchanges, forced labor and child labor, heavy-metal poisoning, trafficking, paupers' graves. Ethnic and immigrant groups at the picks: only structural mechanisms used; no stock carried (`DR-19`) | KUN row 81; K01 row 81; K02 CA-5 |
| C-10 | **UNVERIFIED lines a contribution here leans on** | Row 13 (K01 row 40's chronology length, crossdating, calibration); row 14 (K02 row 8's site lab and cutoffs); row 17 (K01 row 20's power plant); row 24 (K01 row 41's season dates); row 38 (K01 row 21's survival mode and 60% draw); cross-unit link (iv) in the convergence head note (K01 row 70); K02 row 22 is held for this reason. Rows that rest on SOURCED halves are marked so in their units (KUN row 82; K02 CA-6) | KUN row 82; K01 row 82; K02 CA-6 |
| C-11 | **Dated sources and open discrepancies** | The mid-level house rules are a 2012 document (rows 30, 34, 50); open dates and figures in the rounds (exposure year, inauguration date, decree number, rotation pattern, palace figures); none is leaned on | KUN row 83; K01 row 83; K02 CA-7 |
| C-12 | **Figures whose basis is the pick's, or unstated** | K01 row 10's 2.0–2.7 weeks is the pick's own store on raw 2009 figures, not a Kunlun figure; K01 row 57's on-mountain hands are not a Kunlun figure (RF-27); §22's basis is stated on no admitted line (RF-8); K02's shape figures are raw upper bounds with no shared-root deduction (K02 (f)); one comparable's population is an official census against unofficial estimates (K02 addresses row); a repeated visitor figure is a newspaper item, not a season count (K02 claims row #30) | K01 rows 10, 57; KUN RF-14; K02 RF-6, (f) |
| C-13 | **WANTED documents** | Each unit lists documents that would change a contribution (house rules, budget documents, environmental assessments, station histories, crew-limit studies, frost-sign reports); not fetched by any other route | KUN row 84; K01 row 84; K02 CA-8 |

---

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| HF-1 | **Step 2 amendment** | CF-4 re-read as "which work does the mandate cover?" once §22 is read at its source, with G7's forms as candidates only (rows 20, 35; row 10's shared time; KUN's reserved access and separate national-work body) | KUN row 85; K01 row 65; K02 HF-7 |
| HF-2 | **Step 2 amendment** | The grudging-tolerance entries and candidates (rows 49–59) for list (a), spine rows 27 and 42 and the shape count; row 12 and CF-3 under the no-rule condition (row 53) | KUN row 86; K01 row 88; K02 HF-1, HF-6 |
| HF-3 | **Step 2 amendment** | Spine row 26 and spine Q-9: the authority note as standing cost where termed, unplaced where not (row 32) | KUN row 87 |
| HF-4 | **Step 2 amendment** | Rows 25 and 61 and row 59's capacity half (P-4's conflict included) | KUN row 88; K01 row 90 |
| HF-5 | **Step 2 amendment** | CF-2: narrowed to observing by light (row 16); the run and build seasons (row 33); the idle-draw narrowing of its third order (row 38) beside K02's "stands" (row 43) | KUN row 89; K01 row 87 |
| HF-6 | **Step 2 amendment** | Row 58's ground (altitude and cold together, with the protective policy) and CF-7 as two objects (row 28); G4 and `DR-147` item 2(a): a utilitarian post first, science after (G-8) | KUN row 90; K01 rows 86, 92; K02 HF-3 |
| HF-7 | **Step 2 amendment** | Row 10 as several nights (rows 30, 44, 49, 50) | K01 row 89; K02 HF-4 |
| HF-8 | **Step 2 amendment** | Row 56: "in the parent" supported; acute failures next door; the under-/over-reporting candidate; row 44 narrowed to a store's span and a haul rhythm (rows 15, 17, 27) | K01 row 91; K02 HF-2 |
| HF-9 | **Step 2 amendment** | Row 19 and §22: the free share's object; the small on-mountain workforces as a pointer (RF-27) | K01 row 93; K02 HF-7 |
| HF-10 | **Step 2 amendment** | Row 13: the nation's kind of need as possibly the oldest use (row 7); the possible relay-against-observing conflict inside G3, held for Step 3 | K01 rows 94, 95 |
| HF-11 | **Step 2 amendment** | Rows 20, 22, 35, 54, 55: the failure-mode split (row 37) and the narrowings of rows 20 and 35 | K02 HF-4 |
| HF-12 | **Step 2 amendment** | Rows 9 and 26 and list (e) (rows 23, 29, 37, 43); the rows 24–27 proposals; the counting rule for G7 contributions on G2's physics (Q-4) | K02 HF-5 |
| HF-13 | **Step 2 amendment** | The claims-tested tables, the shared-root results and the convergence tables, with this file's cross-unit links (i)–(v), for B2's cross-group check | KUN row 91; K01 row 85 |
| HF-14 | **Step 3** | The Unrecognized Instrument (Step 3.6) on row 59's capacity half: relearned from records at the founding, then passed by accompaniment inside the city (G-2), peers telling their work, crossdating as a candidate (RF-24); check G-2's regional root first | KUN row 92; K01 row 99; K02 HF-14 |
| HF-15 | **Step 3** | Physics: Kunlun's observing bands and whether observing by light is confined to the dark months; whether the relay and observatory share instruments or interfere; whether the early node's work is the relay's | KUN row 93; K01 row 98 |
| HF-16 | **Step 3** | What deep cold costs precision instruments and their keepers: uncovered in this group (REQ-7) | KUN row 94 |
| HF-17 | **Step 3** | Check, not assume, the site's position for radio and its geomagnetic position (`DR-147`, entry 7 L2102) | KUN row 95 |
| HF-18 | **Step 3** | Verify the UNVERIFIED lines (C-10) and read the WANTED documents if the developer supplies them | KUN row 96; K01 row 96 |
| HF-19 | **Step 3** | A real cold, still, high, year-round station's power through a long dark season; a real installation's order of shedding loads; the draw nobody books inside a building's own fabric | K01 row 97; K02 HF-13 |
| HF-20 | **Step 3** | Equipment fit for the site: what fails at Kunlun's cold and air pressure, and whether its engineers adapt it (row 23) | K02 HF-8 |
| HF-21 | **Step 3** | What a robot city in dry air at about −54 °C uses water for, fire included (row 17's K02 variant) | K02 HF-9 |
| HF-22 | **Step 3** | The physical inheritance: what it is, its state at settlement, how it fails (rows 5, 37) | K02 HF-10 |
| HF-23 | **Step 3** | Who helps a resident whose reserve runs out outside (rows 15, 55; G-12) | K02 HF-11 |
| HF-24 | **Step 3** | The warm interior's fabric; whether the dry air alone freeze-dries anything; Kunlun's air pressure and physiological altitude by research; whether frame Q-5's cold reading holds | K02 HF-12 |
| HF-25 | **Phase 2** | The inverted year for the crew: observing through the polar night, heavy upkeep in the light months, which are least cold; no daily upkeep window in the dark; a cold-season charge as a contrast; work done in the coldest hours because the product needs them | KUN row 97; K01 row 100; K02 HF-15 |
| HF-26 | **Phase 3** | Economy forms after §22: the mandated share's object; time-share forms; user-pays logs; service income with shares passing up; booking the condition as pay or price; renewal by arrivals already formed; in-house making and what comes in as matter | KUN row 98; K01 row 101 |
| HF-27 | **Phase 4** | Daily life: rest on two or more schedules and quiet at all hours; a supply with no off-hour; the trades on another clock; the keeper called out of a recharge; the named trade beside the unnamed warmth; the gathering of peers; the neighbor's warm interior as first refuge; resting outside the kept warmth; the rest-place's fabric; the resident outside provision; what stops first when the crew is short-handed; the two kinds of cost as two parties (pointer only) | KUN row 99; K01 row 102; K02 HF-16 |
| HF-28 | **Phase 5** | Relations: no host town; one road and an outside supply as a single point of failure; a road cut shows first in supply; the site's two purposes; contact with humans only outside a city closed to them; a human reading of the city by a human body's limit; supply arriving without contact | KUN row 100; K01 row 103; K02 HF-17 |
| HF-29 | **Phase 6** | Keeping as identity: the operators' log; long tenure and one life spanning the record; the cold keeps for nothing and the reading costs; the record older than the institution; the reserve kept for others | KUN row 101; K01 row 104; K02 HF-18 |
| HF-30 | **Phase 6** | Pointers only, the work held: the dead and closed places for the post-DCI work (`DR-149`; RF-1); altitude illness for the histories after the ULM (`DR-16`; RF-2); faith, holidays and festivals no earlier than the stage after the cultural synthesis (`DR-140`) | K01 rows 105, 106; K02 HF-18 |
| HF-31 | **Phase 7** | Order: who keeps the clock and whether staggered rest stands beside it; outdoor light against the record; shared supply logged per unit; the watch's rotation; removal of retired instruments; exposure rules or a limit kept as practice; who watches for the still resident outside; the order of shedding; warmth priced or allocated; emergency shelter; radio emission rules; places closed to a category of people as comparables only, supporting `DR-148` item 3's reading of the ban as a safety measure. Law waits for the DCI | KUN row 102; K01 row 107; K02 HF-19 |

---

## Questions, consolidated (every recommended answer PROVISIONAL)

| # | Question | Merges | Recommended answer (PROVISIONAL) |
|--:|---|---|---|
| Q-1 | *To the orchestrator:* do positional PROOF lines carrying a place-derived adjective, or a nation name inside a pick's name, need an EXEMPT line? | K01 Q-1; K02 Q-13 | Mark them EXEMPT, the conservative form; name such an institute by a neutral short form in text. Not applicable to merged files, which copy no PROOF blocks |
| Q-2 | *To the orchestrator:* are each pick's notes its "claim to test"? | KUN Q-1 | Yes where the input carries no other field; align the brief's wording (REQ-8) |
| Q-3 | Grudging tolerance: what enters as an entry, what as a candidate, and do supports count? | KUN Q-4; K01 Q-4; K02 Q-11 | Row 27 is no longer silent. The night crew (row 49) may enter as a provisional entry (two independent roots at the least, resting on the spine's own rows 8 and 10); the others go as candidates; supports are not new entries; the quadrant's rank is B2's count across all groups. *The units' own answers differed: KUN, yes for the night crew; K01, candidates only; K02, count by the spine's rule, supports not entries.* |
| Q-4 | How are shared roots counted: G7 on G2's physics, picks sharing an organization, one facility in two units? | K02 Q-1; KUN Q-6 | Once with G2 where a contribution rests on the site's physics; once where the practice is one organization's; and one facility named in two units (link i) counts once |
| Q-5 | May a pick's surroundings, or a care-noted economy, feed G7? | K01 Q-6; K02 Q-2 | The facility first; surroundings only as marked comparables, as an abstracted mechanism with a Kunlun driver, never the practice; care-noted economy material stays read and left |
| Q-6 | Are the base-town split and "rest below the work" findings about Kunlun? | KUN Q-12; K01 Q-2 | Yes, as stated divergence (row 1); a cold-adjusted short distance survives only as a candidate pending a layout (row 54) |
| Q-7 | Is the "(under authority of the NSF)" note a standing cost? | KUN Q-3 | Yes where the relation has a term (row 32); unplaced where none is given; held for Kunlun until §22 is read |
| Q-8 | May G7's forms (booking by function, reserved access, shared time, a national-work body, service-income shares), the host country's guaranteed share and a payerless law bear on CF-4? | KUN Q-8, Q-13; K02 Q-5 | As candidate forms only, after §22 at its source; never as Kunlun's agreement terms (spine row 23); the guaranteed share stays a reserved finding (RF-9); the payerless law a pointer |
| Q-9 | Is CF-2's inverted year Kunlun's working year? | KUN Q-9; K01 Q-8 | Narrow CF-2 to observing by light; hold the run-and-build year as a candidate until Step 3 sets the bands (HF-15) |
| Q-10 | May the relay and the observatory conflict at the site? | K01 Q-5 | A Step 3 physics check; if interference is possible, a conflict inside G3 for the both-are-true test (band, hour); decide nothing alone |
| Q-11 | CF-2's third order: does the idle draw or the shedding order change it? | K01 Q-9; K02 Q-10 | It stands as written; the idle draw is a narrowing note, not a row, until verified; the shedding order adds only that an order exists and someone keeps it (Phase 7) |
| Q-12 | Is CF-7 closable as two objects, and is the human altitude material pointers only? | K01 Q-3; K02 Q-3 | Yes on both; it supports plausibility and adds no figure, date or name (`DR-16`) |
| Q-13 | Which ground carries Kunlun's exclusion of humans? | K01 Q-13; K02 Q-4 | Spec L91's altitude and cold together, with the protective policy and the early deaths behind it; L25's ceiling clause narrowed, revised after the run; no in-run edit |
| Q-14 | Where do the dead, faith and festival pointers live? | K01 Q-7; K02 Q-6, Q-7 | In the reserved-question record for the post-DCI work (`DR-149`), each marked a human culture's practice, never a standard (`DR-148` item 2); faith and festivals by pointer to the stage after the cultural synthesis |
| Q-15 | Does pick 4's note withhold only the campus or also its self-organized learning and residence culture? | KUN Q-2 | The campus and its student and residence life; members teaching members may be taken, adjusted and provisional; the residence-culture reading is not carried |
| Q-16 | Does spine row 61's diffuse address stand? | KUN Q-14 (with K01 row 67 and K02 (d)) | Leave it diffuse and provisional until the developer rules; record the three readings (KUN stand; K01 toward "in its own present"; K02 supported) for B2 |
| Q-17 | How does the learning-by-accompanying convergence count? | KUN Q-10; K02 Q-12 | Transmission mechanism only (no faith content); at least three across the group, up to six once the regional root (link v) is checked |
| Q-18 | Is the standing gathering of peers two or three? | KUN Q-11 | Two; the open networking gathering has a different reason |
| Q-19 | Is the shared supply logged per user a standing-cost candidate or Phase 7 only? | KUN Q-7 (against K01 row 12's placement) | Phase 7, as a real comparable for who allocates warmth and charge; K01's reading (the work's cost visible, the living cost not) kept as a note on row 34, not as a standing-cost row |
| Q-20 | May a light-keeping tolerance be written before it is known whether residents need outdoor light? | KUN Q-5 | Hold it as a candidate (row 57); write no light level or rule until REQ-2 |
| Q-21 | Does a limit kept by practice transfer to Kunlun's cold reserve? | K01 Q-10 | As a candidate beside the rule condition (row 53), provisional on frame Q-5; rule or practice is Phase 7's |
| Q-22 | Is the seasonal heating supplement a standing cost or a tolerance? | K01 Q-11 | Standing cost (row 40), recorded as a contrast Kunlun does not have |
| Q-23 | May concealment of the oldest holdings be carried? | K01 Q-12 | As a candidate with its transcription risk; cut unless a Kunlun line earns it |
| Q-24 | Row 56's shadow: under-reporting, over-reporting, or both? | K02 Q-9 | Both, as a both-are-true candidate on two objects; no label until the supply's booking and the city's speaker are written |
| Q-25 | May the UNVERIFIED weekend-miner strand stand alone? | K02 Q-8 | No; hold it (RF-30) |

### Reserved findings, consolidated

| # | Finding | Merges |
|--:|---|---|
| RF-1 | Pointers on the dead and on closed places, never answers (`DR-147` item 2(d)–(e), `DR-148`, `DR-149`); the "instruments on the burial ground" invention named and not carried | KUN RF-4, RF-10; K01 RF-4; K02 RF-3 |
| RF-2 | The early humans and altitude: the picks' illness and its remedies (descent, acclimatization, oxygen) fit `DR-147` item 2(c) as plausibility only; no number, date or name | K01 RF-2; K02 RF-2 |
| RF-3 | Every real exclusion researched is graded or rests on belief or a rule; Kunlun's is protective, from experience, and absolute | K01 RF-13; K02 RF-12 |
| RF-4 | The picks' extremity is human-defined; the group's largest yield is divergence: one mechanism at most from any pick | KUN RF-3; K01 RF-1 |
| RF-5 | Shared roots inside each unit, and links (i)–(v) across units | KUN RF-2; K01 RF-14 |
| RF-6 | Elevation and name coincidences carry nothing | K02 RF-5 (with KUN row 75) |
| RF-7 | The authority relation is a funding award through an operator, on a term; a facility can exist at a funder's pleasure | KUN RF-7; K02 RF-14 |
| RF-8 | §22's basis is stated on no admitted line; row 19 re-read (by hand at the raw percentages: 0.436 × 148,497 = 64,744.7 free; 0.262 × 148,497 = 38,906.2 mandated, as K02 records) | KUN RF-14; K02 RF-6 |
| RF-9 | An agreement owing a share of an instrument's time; no founder or cause drawn (`DR-19`) | KUN RF-6 |
| RF-10 | The order of a site's purposes, an earlier-state reading not run in-run (with row 7) | KUN RF-5 |
| RF-11 | The city's own light is the only threat to its sky, if residents need light | KUN RF-1 |
| RF-12 | KUN is silent on the axis's first half; K01 and K02 supply it (rows 13, 45) | KUN RF-8 |
| RF-13 | Anonymous marks on a surface that keeps them | KUN RF-9 |
| RF-14 | Clean air drawing seekers, and a claimed force the astronomers denied | KUN RF-11 |
| RF-15 | One site, two purposes | KUN RF-12 |
| RF-16 | Removal as a duty | KUN RF-13 |
| RF-17 | Observing against the relay's emissions | K01 RF-3 |
| RF-18 | Radio observing runs day and night | K01 RF-5 |
| RF-19 | The instruments' idle draw | K01 RF-6 |
| RF-20 | The condition booked as a wage or a price | K01 RF-7 |
| RF-21 | Apportioned upkeep as a payer model; the supply-cut sanction never carried | K01 RF-8 |
| RF-22 | The comparables' keeping condition can fail by thaw; Kunlun's margin is physical reasoning, unresearched | K01 RF-9 |
| RF-23 | Kunlun's preserving condition does not alternate | K02 RF-11 |
| RF-24 | Crossdating as a candidate instrument for row 59 | K01 RF-10 |
| RF-25 | A population at an extreme site may keep its own "normal" | K01 RF-11 |
| RF-26 | Altitude alone does not exclude humans near Kunlun's height | K01 RF-12 |
| RF-27 | Real high observatories keep tens of people at the instruments; not a Kunlun figure | K01 RF-15 |
| RF-28 | Acute failures resolved from inside give under-reporting a mechanism | K02 RF-1 |
| RF-29 | The forced-labor draft is not a model for the mandated share | K02 RF-4 |
| RF-30 | Free time spent on the same work, on one's own account (UNVERIFIED) | K02 RF-7 |
| RF-31 | Ice as a building material | K02 RF-8 |
| RF-32 | Contactless resupply across the human ban | K02 RF-9 |
| RF-33 | Small-team dynamics as a picture of the relay's team, and of two kinds of cost as two parties | K02 RF-10 |
| RF-34 | Invented festivals and morale celebrations | K02 RF-13 |

### Requests, consolidated

| # | Request | Merges | Holds back |
|--:|---|---|---|
| REQ-1 | **§22 of the industry sheet at its source** (`DR-147` item 1) | KUN REQ-1; K01 REQ-3; K02 REQ-2 | rows 20, 32, 35, 48; P-2; RF-8 (high) |
| REQ-2 | **The robot physiology file and its cold companion** (outdoor light; an interrupted recharge; frame Q-5; a place-specific normal) | KUN REQ-4; K01 REQ-5; K02 REQ-1 | rows 42, 49–57; RF-25 (high) |
| REQ-3 | **The WANTED documents** (C-13), for the developer | KUN REQ-7; K01 REQ-6; K02 REQ-4 | several rows; none overturns one |
| REQ-4 | **The relay's physical form and Kunlun's observing bands** | KUN REQ-3; K01 REQ-4 | rows 2, 10, 16, 33; RF-17, RF-18 |
| REQ-5 | **A physical layout** (the distance from warm interior to instruments) | KUN REQ-5 | rows 1, 54, 56 |
| REQ-6 | **The site's air pressure** | K02 REQ-3 | row 23 |
| REQ-7 | **To Stage B2: does any other group cover keeping instruments, and their keepers, in deep cold?** This group does not | KUN REQ-6 | list (e); HF-16 |
| REQ-8 | *To the orchestrator:* the brief's wording on the pick notes | KUN REQ-2 | nothing |
| REQ-9 | `WHAT_TO_LOOK_FOR.md` (the kind codes the input cites) | K01 REQ-1 | nothing here |
| REQ-10 | *To the orchestrator:* process disclosures (K01's readers' shell commands; this reader's two piped displays and three split reads, §0) | K01 REQ-2 | nothing |
| REQ-11 | *To the orchestrator:* no graph-hook notice appeared in K02's readers' sessions or in this reader's | K02 note | nothing |

---

*Note on the PROOF blocks: no positional line below carries a name this brief forbids, so no EXEMPT line is needed and the blocks run in list order. Entry 3's LINES is the `wc -l` count (762), not the Read display's 763.*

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
QUOTE: **Independent convergence among unconnected inspiration places is evidence; places that share a root count once**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun.md
LRANGE: 60-309
LINES: 250
L1: ## Claims tested
LMID: ---
LLAST: ---
QUOTE: **Picks 1 and 2 share a root wherever the practice is NOIRLab's**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K01.md
LRANGE: 52-301
LINES: 250
L1: ## Claims tested
LMID: 
LLAST: ---
QUOTE: #22 and #29 share an owner (one university, UMSA; R1 L250, L493), a city (La Paz) and a foreign research partner (R1 L266, L502).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K02.md
LRANGE: 71-310
LINES: 240
L1: ## Claims tested
LMID: (2) Leaving in general (rotation, return for feasts, commuting) is not one practice: the reasons differ (A). (3) Free time spent on the
LLAST: ---
QUOTE: **A shared root is not excluded:** all three are highland communities of one region, and #26 and #28 share mining customs the research reports across that region's mines (R1 L73).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: The standard is the robots' own, not one taken from a human culture.