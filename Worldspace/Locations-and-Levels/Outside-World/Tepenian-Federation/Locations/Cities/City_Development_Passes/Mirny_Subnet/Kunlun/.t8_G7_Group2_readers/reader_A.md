# Kunlun, Step 2 amendment, Stage B1, group 2 (K03, K04, K05): reader A

## 0 · Reading log
- List file read with Read: 7 entries, the same seven files and spans the brief names. Brief and list agree.
- Entry 1 (runbook, 2540-2568 then 2614-2624; 29 + 11 = 40 lines) read, one Read per span. First "# Step 2 — Build the spine"; middle (position 20 = L2559) "   > other quarantined them. **Never report" (leading spaces and quote mark, checked with sed); last (L2624) "it.**" (checked with sed).
- Entry 2 (generators file, 106-124, 240-309, 357-424, 571-636; 19 + 70 + 68 + 66 = 223 lines) read, one Read per span. First "# 2. The generator stack"; middle (position 112 = span 3 position 23 = L379) "A location's function is what it is"; last (L636) blank (checked with sed).
- Entry 3 (spine, whole; wc -l 762) read in three Reads (1-260, 261-510, 511-762). First "# Kunlun — ULM Step 2: the spine"; middle (position 381) "     conditions their work needs.** On the cost-dominant" (corrected on the sed check: my first note had copied L382's opening); last (L762) "| SP-24 | **The EXEMPT mark on entry 10's".
- Entry 4 (K03, 52-329; 278 lines) read in one Read. First "## Claims tested"; middle (position 139 = L190) "| # | Practice | Picks and lines"; last (L329) "---".
  - Working notes K03: S 7, 8, 14, 22, 28, 29, 33, 34, 39, 40 (15 dna). D 9, 23, 24, 35, 41, 42 (16, 17, 36 dna; 18 contrast). SC 10, 11, 12, 19, 20, 25, 26, 31, 37, 43. GT 13, 21, 32, 38, 44, 45 (46 dna); 27 open (Q-7). Conv 47-62. Moves 63-74. Cautions 75-91. HF 92-103. RF-1 to RF-13, REQ-1 to REQ-7, Q-1 to Q-11.
- Entry 5 (K04, 64-387; 324 lines) read in two Reads inside the span (64-173, 174-387), because one Read of the whole span exceeded the tool's size limit. **A deviation from standing line 2 ("one Read per span"), recorded here; nothing outside the span was read.** First "## Claims tested"; middle (position 162 = L225) "| MV-5 | **List (b), CF-4 and row 13**"; last (L387) "---".
  - Working notes K04: rows labeled U-1 to U-40. S U-1, 2, 3, 8, 9, 10, 16, 22, 23, 27, 28, 32. D U-4, 11, 17, 29, 33 (dna U-12, 18, 24, 34). SC U-5, 6, 13, 14, 19, 25, 30, 35, 36, 37. GT U-7, 20, 26, 31, 38, 39, 40 (U-15 support only; U-21 dna). CV-1 to CV-16, MV-1 to MV-16, HF-1 to HF-16, RF-1 to RF-17, REQ-1 to REQ-4, Q-1 to Q-14.
- Entry 6 (K05, 63-414; 352 lines) read in three Reads inside the span (63-172, 172-281, 282-414), for the same size reason; **the same recorded deviation; nothing outside the span was read** (L172 was displayed twice, inside the span). First "## Claims tested"; middle (position 176 = L238) "  `DR-140`) or a prior people." (two leading spaces, checked with sed); last (L414) "---".
  - Working notes K05: S 7, 8, 21, 22, 23, 33, 34, 42, 43, 54, 61, 62, 63. D 9, 10, 11, 12, 24, 25, 35, 44, 45, 46, 55, 64, 65. SC 13, 14, 26, 27, 28, 36, 37, 47, 56, 57, 58, 66, 67. GT 15, 16, 17, 29, 30, 38, 39, 48, 49, 50, 68; #20 GT silent. Dna by pick: 18-20, 31-32, 40-41, 51-53, 59-60, 69. Conv 70-84. Moves 85-100. Cautions 101-115. HF-1 to HF-18. RF-1 to RF-15, REQ-1 to REQ-7, Q-1 to Q-20.
- Entry 7 (rulings, 2095-2121; 27 lines) read in one Read. First "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle (position 14 = L2108) "| | |"; last (L2121) "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED".
- Every positional line was re-printed with `sed -n 'Np'` inside its range before the PROOF blocks were written; unit line counts checked with `wc -l` (K03 423, K04 480, K05 516; only the admitted spans used).

**How rows are cited.** `K03 row 10` is item 10 of the K03 profile; K04's rows carry its own labels, so `K04 row U-7`; "K03 rows 10, 13" abbreviates "K03 row 10, K03 row 13". R1/R2 lines are the unit's own research lines, as the unit row gives them. "Spine row N" and CF/RF/Q without a unit prefix are the spine's. **Pick key** (real-world inspiration places, named here once and cited by number after): K03: #7 Paranal Observatory and the Residencia, #8 Cerro Tololo and La Silla, #13 Pic du Midi de Bigorre, #14 Lick Observatory, #15 Mount Wilson Observatory, #21 Special Astrophysical Observatory. K04: #9 Sphinx Observatory, Jungfraujoch (HFSJG), #10 Sonnblick Observatory, #11 Ben Nevis Observatory, #12 Mount Washington Observatory, #50 First International Polar Year far-north stations, #51 International Geophysical Year and the World Data Centers. K05: #16 Roque de los Muchachos and the La Palma Sky Law, #17 Flagstaff (Lowell Observatory), #18 Green Bank (National Radio Quiet Zone), #19 Karoo Central Astronomy Advantage Areas, #20 Sutherland (SALT), #78 Aoraki Mackenzie Dark Sky Reserve and Mt John, Tekapo.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K03.md` | 52–329 (278 lines) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K04.md` | 64–387 (324 lines); two Reads inside the span | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K05.md` | 63–414 (352 lines); three Reads inside the span | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED |

**Generators used:** **G7** only (real-world inspiration; the contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine
cites it at spine L88), read through this group's three unit profiles. The spine's other generators (G2, G3, G4, G5, G8) are cited only as
the spine rows the contributions bear on; none was re-run. **No research, no web call, no graph tool** (the hook was disregarded under
`DR-145` item 2, with `DR-6`). The units' provenance tables are not on the list and were not opened. **Exposure:** the rulings span and the
unit files name other locations and a demonym pair; they were read as national canon or method only, and nothing about another location
is carried. The real stations' operators appear only as the unit files' research facts about the picks, never as a cause at Kunlun
(`DR-19`). The national tower appears nowhere in this file. **REFUSED:** nothing.

---

## Group G7 profile by quadrant

*Every row is a statement about Kunlun at its height (robot-only, Census I, 148,497), as its unit writes it, adjusted to the spine;
merged only where two or more units give the same mechanism. "Standing" copies the unit's own marking; an unmarked unit row is a
"contribution". Conditions (i) to (iii) are K05's: (i) whether Kunlun observes by light, radio or both; (ii) what a resident needs to see
by, and whether a resident or her charging emits; (iii) how far the instruments stand from the warm interior (K05 L84–90).*

### STRENGTH

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 1 | **One envelope keeps the warmth in and the city's light in;** what is inside costs the sky nothing, only what escapes counts. The humidity half of the pick does not apply. | K03: contribution; K05: conditional (i–iii), a physical inference | K03 row 7 (R1 L21, L31, L53–54); K05 row 54 (R1 L418) | Row 2, CF-2 ADDS; row 8 SUPPORTS; row 6 NARROWS (K03); row 49, CF-1 ADDS (K05) |
| 2 | **Warmth gathered into shared interiors is the commons;** gathering follows warmth. | contribution, resting more on inference | K03 row 8 (R1 L43–47; R2 L45, L50) | Row 8 SUPPORTS; row 49 ADDS a candidate |
| 3 | **The night workers' own shared, dim hour** inside the made night (mechanism only; never food). | contribution | K03 row 14 (R1 L154 UNVERIFIED, L161) | Row 18, spine RF-13 ADDS |
| 4 | **One height serves sky and line; a summit becomes a communications node.** Restates G3's relay and the site's air: counts once. | contribution; counts once with G3 | K03 row 22 (R1 L263, L278); K04 row U-3 (R2 L28, L30) | Rows 2, 13, 14, 28 SUPPORTS; row 18 ADDS (K04); row 49 ADDS a candidate, corridors (K03); bearing on `DR-147` item 2(a) held (K04 Q-2) |
| 5 | **A kept record becomes a service others route their day by;** those at the far end notice a lapse first. | contribution; counts once with G3 | K04 row U-22 (R1 L278, L295) | Rows 14, 28 SUPPORTS; row 17 ADDS |
| 6 | **Keepers resident beside the instruments, for long tenures,** carry the site's continuity. | contribution | K03 row 28 (R1 L355, L362–363) | Rows 9, 14 SUPPORTS; list (e) |
| 7 | **Practice formed at the instrument,** by working beside those who have it (K03), or by written rules plus brief training at a center (K04); not a school. Same mechanism placed DEFICIT by K05 (item 33). | K03: contribution; K04: narrowed | K03 row 29 (R2 L320); K04 row U-28 (R1 L343; R2 L295) | Row 25 NARROWS (K03); row 59's capacity half SUPPORTS weakly; its handed-down form stays "nowhere at all" (both); list (d) |
| 8 | **A keeping done by disposition survives its order's lapse through a body beyond the parent:** an institute of former staff and volunteers (#15), an association of members (#10), many small payers (#12), a board outside government with volunteers (#78). | contribution; K04 row U-23 partly UNVERIFIED, carried flagged, not counted | K03 row 34 (R1 L467; R2 L418); K04 rows U-8 (R1 L135–136), U-23; K05 row 62 (R1 L499) | CF-4 SUPPORTS and ADDS; row 47 ADDS (an author of the keeping); row 55 SUPPORTS (K03, K05) and NARROWS (K04 row U-23: the chosen half need not fail); spine row 65 answered in part |
| 9 | **The instruments' institution carries the settlement:** one budget, one account for roads, water and snow. Restates G3: counts once. | contribution; K05 row 33 a candidate payer (K05 Q-11) | K03 row 39 (R1 L537–539); K05 row 33 (R2 L222) | Rows 13, 14, 33 SUPPORTS; row 43 ADDS a candidate payer; row 56 and list (c) ADD a candidate "in itself" part for utilities other than power (K05) |
| 10 | **Observing moves indoors or home; instruments run without keepers present; the tending trade stays at the instrument.** | contribution | K03 row 40 (R1 L552); K04 row U-1 (R1 L43–44, L58; R2 L25) | Row 12 and CF-3: NARROWS (K03: the outdoor cost concentrates on a named trade) and ADDS (K04: the still watcher does what instruments already do, sharpening the shadow); both kept; list (e) |
| 11 | **Hands for work whose question is set elsewhere.** | provisional (K04 Q-1; Step 1 RF-5 governs) | K04 row U-2 | Row 14 ADDS; row 58, CF-9 SUPPORTS |
| 12 | **The second face of having no power of one's own:** no local combustion beside the instruments. | provisional, first order only | K04 row U-10 (R1 L139) | Row 7 ADDS a both-are-true face |
| 13 | **The record outlives the station and comes back to a later reader:** the values return, the practice does not. | contribution | K04 row U-16 (R1 L203, L207, L223) | Row 55 and the axis SUPPORTS; rows 20, 21, 37 SUPPORTS; row 59's capacity half SUPPORTS for values, NARROWS for practice |
| 14 | **A program's timetable serves as the station's clock; the layout follows the instruments.** | contribution (placement split inside K04, its S-5) | K04 row U-27 (R1 L343, L357) | Row 10 SUPPORTS and ADDS a candidate for who keeps the clock; row 57 SUPPORTS |
| 15 | **The clock-kept night can also carry the dark.** | contribution | K05 row 23 (R1 L158; R2 L125) | Row 10 ADDS |
| 16 | **A record made lasting by copies kept in more than one place.** | candidate, not adopted | K04 row U-32 (R1 L388, L398) | Row 13 ADDS a candidate; rows 1, 14, 55, CF-9 SUPPORTS |
| 17 | **The sky's protection is the city's own affair:** no outside population or industry on the site competes, opposes, is bought out or is blamed; the protection serves research alone. | contribution; K05 rows 21 and 43 narrowed in Round 3 | K05 rows 7 (R1 L23, L38, L60), 21, 43, 61; beside K03 row 15 (does not apply as an outward defense) and K03 RF-6 | Rows 1, 2, 10 ADDS; rows 13, 21, 59, 64 SUPPORTS |
| 18 | **A national body can pay for an instrument's conditions while ordering none of its labor.** | contribution: a distinction to test | K05 row 8 (R1 L38) | List (b), CF-4 NARROWS |
| 19 | **A keeping can settle into identity.** | candidate; identity only, Phase 6; not counted in-run | K05 row 22 | Rows 37, 73 SUPPORTS |
| 20 | **Contact and quiet share a site by band and power; quiet serves every receiver.** | conditional (i) | K05 row 34 (R1 L242, L257; R2 L227) | Rows 13, 18 ADDS |
| 21 | **The resource is a condition, kept by restraint.** Root stays G2's. | contribution | K05 row 42 (R1 L322, L335) | Row 2 SUPPORTS |
| 22 | **One approach is easy to keep dark.** | contribution | K05 row 63 (R1 L497) | Row 32 ADDS |

*Does not apply (STRENGTH):* K03 row 15 (the sky defended outward, as a defense; divergence stated). K04 and K05: none placed here.

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 23 | **Everything the site runs on comes from outside along one line, and help rides it too;** a stock bridges a cut; the local-sun step does not carry through the polar night. | contribution; K03's grid-tie line page-level UNVERIFIED | K03 row 9 (R1 L28, L33, L37–38; R2 L30); K04 row U-4 (R1 L22, L47; R2 L22–24, L44) | Rows 7, 15, 30 (still provisional), 32, 38, 56 SUPPORTS; spine RF-8 SUPPORTS by contrast; ADDS that the parent's remedy takes a physical form (K03) |
| 24 | **A local power source near the instruments would itself be restricted.** | contribution; one UNVERIFIED counter-case (K05 RF-12) | K05 row 55 (R1 L419–420, L425) | Row 56 SUPPORTS; spine RF-8 SUPPORTS |
| 25 | **Under an energy or supply squeeze, the routine the authority needs holds and the station's own research stops first.** | K03: contribution; K04 places it STRENGTH, provisional, first order | K03 row 41 (R1 L569–570); K04 row U-9 (R1 L121) | Row 55, CF-2's third order, row 56, CF-9 SUPPORTS; row 18 ADDS a risk (K03); row 13 ADDS a pressure case (K04) |
| 26 | **The record breaks where the keepers' supply breaks, not where the sky does.** | contribution | K04 row U-11 (R1 L120, L127, L154) | Row 15 SUPPORTS; CF-2's third order SUPPORTS and NARROWS its cause (K04 S-3); row 56 SUPPORTS; row 54 ADDS |
| 27 | **A keeping paid from above can be ended from above, by a decision argued and announced in advance;** a record is judged by yield, not continuity. K05 places the authority face as a standing cost (item 55). | contribution; which strand is exposed is split across units (§ moves, conflict 1) | K03 rows 24 (R1 L256, L298–299), 30 (R1 L357, L390); K04 rows U-17 (R1 L204, L206, L235), U-33 (R2 L355); K05 row 37 | CF-4 and list (b) NARROWS; rows 54–55 NARROWS (a decided closure beside collapse and lapse: K04, K05); row 13 SUPPORTS and ADDS; row 56's shadow NARROWS (a need reported loudly and refused, K04) |
| 28 | **The city's own living degrades its first condition:** a city on its instruments' ground is the nearest populated area. | K03: candidate new deficit and conflict, address unassigned (K03 Q-9); K05: conditional (i–iii) | K03 row 35 (R1 L480); K05 row 10 (R1 L26, L46, L57) | Row 2 NARROWS (K05; K05 Q-8); CF-2 and row 13 ADDS (K03); list (f) ADDS |
| 29 | **No distance between the city and its instruments:** the city does not live below them, and no quarter lies outside the radius such codes treat as strictest. | conditional (iii) | K05 rows 11 (R1 L27, L46, L48), 24 (R2 L122, L124) | Row 49, spine REQ-11 ADDS; CF-3 ADDS |
| 30 | **Renewal is thin, and the trained leave when conditions fall.** | contribution | K03 row 42 (R1 L553; R2 L485) | Rows 35, 40 SUPPORTS |
| 31 | **A summit with poor warmth harms its residents slowly** (human-world only; no robot mechanism written). | corroboration only | K03 row 23 (R1 L275–276) | Row 8 SUPPORTS |
| 32 | **Kept is not used, or read.** | contribution; volume count and digitization UNVERIFIED | K04 row U-29 (R1 L344) | Rows 40, 47 SUPPORTS and ADDS; row 14 NARROWS; rows 17, 55, CF-9 ADDS; a gloss under the axis |
| 33 | **The missing practice is met by a training base at the work, not a university;** the teachers already had the practice. | contribution; quadrant split (K05 Q-15); same mechanism as item 7 | K05 row 45 (R1 L351; R2 L298) | Row 25 SUPPORTS; row 59 NARROWS (capacity half open); row 61 a candidate "in itself", held (K05 Q-16) |
| 34 | **Use keeps a practice, an archive keeps its story; Kunlun has only the archive.** | contribution | K05 row 46 (R2 L302) | Row 21 SUPPORTS; list (d) ADDS |
| 35 | **The overhead sky is kept only from above:** aircraft by a declaration made above the place; orbiting emitters outside any rule the city keeps. | candidate; K05 row 44's first object rests wholly on UNVERIFIED R2 L318 | K05 rows 9 (R1 L26, L39, L49, L53), 44 | A new deficit candidate, address a candidate "in the parent" (K05 Q-7); rows 47, 62 SUPPORTS |
| 36 | **A quiet withholds the call for help.** | conditional (i, ii) | K05 row 35 (R1 L236, L251, L257; R2 L224) | Row 12, CF-3 ADDS |
| 37 | **The watch is always smaller than the rule.** | contribution; caseload UNVERIFIED | K05 row 25 (R1 L165, L190) | Rows 47, 55 SUPPORTS; list (e) ADDS |
| 38 | **A daily edge set by the sun cannot run here:** the handover and the protected dark must be keyed to the clock or the work. | K03: contrast only; K05: contribution | K03 row 18 (R1 L57, L183; R2 L49); K05 row 65 (R2 L426) | Rows 4, 57 SUPPORTS; row 10 ADDS |
| 39 | **The pick's summit is a workplace visited from below; Kunlun's is a home.** | divergence stated | K05 row 12 (R1 L66, L76; R2 L28 UNVERIFIED) | Row 3 SUPPORTS |
| 40 | **The dark has no second constituency.** | contribution; proposed fold into row 55 (K05 Q-18) | K05 row 64 | Rows 13, 55 SUPPORTS |

*Does not apply (DEFICIT):* K03 rows 16, 17, 36; K04 rows U-12, U-18, U-24 (a divergence note, K04 Q-9), U-34.

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 41 | **Keeping the city's own light off its instruments' sky:** a nightly discipline in two kinds, a restraint owed by everyone who lights anything and a watch kept by a named keeper; it lapses without a signal and the lost night cannot be recovered. | contribution; its kind split (K03 Q-2); K03 states it as the instrument's need only (K03 Q-3) | K03 row 10 (R1 L31, L54, L71; R2 L62–63); K05 rows 13 (R1 L44, L50, L56–58), 27, 66 | Row 55 SUPPORTS its two kinds and NARROWS "paid by a few" (both units); rows 17, 26, 54, list (e), (f) ADDS |
| 42 | **A radio quiet re-won daily from everyone near the instruments, against every new device.** | conditional (i, ii) | K05 row 36 (R1 L245–250; R2 L215) | Rows 10, 17, 39, spine RF-13 ADDS; row 55 NARROWS |
| 43 | **The made night is held twice:** the night trades rest by the city's day, someone is always awake, and warm rest is taken around the clock. K03 row 33 gives the same mechanism as a STRENGTH (a house built for two rhythms). | contribution; K05 row 14 leans partly on UNVERIFIED | K03 rows 11, 20, 33; K04 row U-19 (R1 L204–205); K05 row 14 (R1 L75) | Row 10 ADDS and SUPPORTS; row 18, spine RF-13 SUPPORTS; row 8 ADDS (warm rest at all hours; K03 RF-7) |
| 44 | **A dark keyed to the end of each use, not to a shared hour.** | candidate | K05 row 28 (R2 L125) | Row 10 ADDS |
| 45 | **Readiness for unscheduled calls.** | provisional | K04 row U-37 (R1 L396; R2 L373) | Row 18 ADDS; spine RF-13 SUPPORTS |
| 46 | **In a crisis a caretaker crew keeps the systems and the science stops;** at Kunlun a safe state keeps every resident's warmth and stops only the record: a lapse by design. | contribution; the resumption date UNVERIFIED | K03 row 12 (R2 L29, L132) | Rows 54–55, CF-2 SUPPORTS (K03 Q-4) |
| 47 | **The one line is kept by a named trade, or by its user under agreement with its owner.** | contribution | K03 row 19 (R1 L155; R2 L126); K04 row U-25 (road clause, R2 L231) | Rows 30, 43 ADDS; row 11 SUPPORTS by contrast |
| 48 | **A store sized to the longest cut, laid in against the line's closing;** its material half is kept for nothing by the cold, only its renewal costs. | contribution | K03 row 26 (R2 L224); K04 rows U-19 (stores, R1 L219), U-30 (R1 L352; R2 L301) | Rows 1, 7, 30, 56 SUPPORTS; rows 11, 43, 44 ADDS (K03); the axis and CF-1 SUPPORTS (K04) |
| 49 | **An unbroken record is kept by a handful of named people, whose tenure can span it;** the keeping has fixed duties (keep safe, copy, catalog, answer). | contribution; K04's 37-year technician UNVERIFIED | K03 row 25 (R1 L255, L275); K04 row U-35 (R1 L398; R2 L355) | Rows 17, 55 SUPPORTS; row 14 (3) SUPPORTS |
| 50 | **Keeping the instruments and the house is a named, visible custodial trade:** it repairs and makes parts on site, works to others' schedules, carries duties on top of its own work; life support and the record may be two trades. | contribution; station scale (K04 Q-3) | K03 row 31 (R1 L369–372; R2 L316, L320); K04 rows U-5 (R2 L22, L24), U-13 (R2 L104–105), U-25 (R2 L230) | Rows 9, 17, 18, 22, spine RF-13 SUPPORTS; row 43 ADDS a candidate payer; row 8 ADDS and NARROWS (two objects, the rest and the plant; K04 row U-25); list (e) |
| 51 | **The instruments sit at the outside cold; tending is cold work; keeping the city's warmth off them costs.** | contribution; its CF-1 bearing split (K03 Q-11) | K03 row 43 (R1 L552) | Rows 9, 54 SUPPORTS; row 12, CF-3, row 49 ADDS; CF-1 split |
| 52 | **When the keeping's order lapses, those who choose it carry it,** by a standing body renewed by appeal at each crisis. | contribution | K03 row 37 (R1 L467; R2 L402, L418); K04 row U-14 (R1 L133–136) | Rows 17, 55, CF-4 SUPPORTS and ADDS; spine row 65 ADDS; row 43 ADDS |
| 53 | **An upkeep that does not scale with use.** | leans on UNVERIFIED | K04 row U-6 (R1 L24) | Rows 17, 39 SUPPORTS; row 43 ADDS; spine RF-11 bears on it |
| 54 | **Hosting a shared record at the host's own cost is the ordinary form.** | contribution | K04 row U-36 (R1 L398; R2 L358–359) | CF-4 NARROWS; row 22 SUPPORTS |
| 55 | **The authority relation shows as a recurring threat of withdrawal:** a standing cost of continual justification, with a deficit face (item 27). | candidate placement (K05 Q-12) | K05 row 37 (R1 L238, L258; R2 L222, L245) | Row 26 and spine Q-9 SUPPORTS the standing-cost reading; list (b) ADDS |
| 56 | **Protection by doing less saves charge; protection by a narrower kind of light costs charge** (both-are-true). | conditional (ii) | K05 row 26 (R1 L59, L159) | Rows 8, 44, 56, CF-1 ADDS; CF-2 NARROWS |
| 57 | **Every new installation is tested against the instrument; large generation near it is restricted.** | conditional (i, iii for the radio part) | K05 row 47 (R1 L331, L335, L341) | Rows 22, 39 ADDS; row 56 NARROWS (reinforced by the function); list (c) ADDS |
| 58 | **The way to the instruments is made dark.** | conditional (ii) | K05 row 56 (R1 L424; R2 L378) | Row 12, CF-3 ADDS |
| 59 | **The hardest season must be stayed through.** | divergence stated | K05 row 57 (R1 L432) | CF-2 SUPPORTS |
| 60 | **Surface work near the instruments may have to be governed.** | a Step 3 check; one order only | K05 row 58 (R1 L419; R2 L386) | Row 11 ADDS |
| 61 | **In the polar night every arrival comes in the dark, in the observing season.** | provisional, with row 30 | K05 row 67 (R1 L424, L497) | Row 30, CF-2 ADDS |

*Does not apply (STANDING COST):* none placed here by any unit.

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 62 | **The city's own light and emissions near its instruments are permitted in practice; the cost lands on the record, unseen by whoever caused it;** it is corrected among neighbors, by asking, not by rule, and the public body's own occasions recur as breaches (pointer only). | K03 row 45, K05 rows 16, 29: contribution; K04 row U-7: provisional candidate (K04 Q-4); K05 row 39: conditional (i, ii) | K03 row 45 (R1 L575); K04 row U-7 (R1 L61, L73 UNVERIFIED; R2 L22); K05 rows 16 (R1 L57, L61, L93; R2 L61, L63, L71), 29 (R1 L166; R2 L126–127), 39 | Rows 27, 42, list (a) ADDS; row 12 ADDS; CF-3 SUPPORTS and NARROWS (K04: residents also disturb the record they keep); rows 47, 55, 64 SUPPORTS |
| 63 | **Each small emission is harmless alone and costly together;** nobody owns the sum. | conditional (i) | K05 row 48 (R1 L333–334) | Row 42 ADDS |
| 64 | **A newly lit part is permitted, and paid for by those who watch.** | contribution | K05 row 68 (R1 L498; R2 L426) | CF-3, row 12 SUPPORTS; list (a) ADDS |
| 65 | **Under a cumulative limit, the newcomer pays for everyone before it.** | contribution | K05 row 15 (R1 L46–47) | Row 42 ADDS |
| 66 | **Joining the record late is permitted, and costly.** | provisional; one source | K04 row U-39 (R1 L403) | Rows 19, 35 ADDS |
| 67 | **Whoever keeps the rule is the one most able to exempt itself.** | candidate; the laser show UNVERIFIED | K05 row 30 (R2 L127–128, L133) | Row 47 ADDS |
| 68 | **The elder emitter is tolerated, and the instrument adapts;** the relay may be the elder use of the site. | candidate (K05 Q-13) | K05 row 38 (R1 L243; R2 L227) | Row 13 ADDS an age order (K05's reader A read it NARROWS) |
| 69 | **Going outside is permitted; a practice that makes the outing known, or watches the lone worker, turns a private risk into a report;** where none is written, the cost reads as a personal choice. | K03: contribution; K05: counter-mechanism, not adopted; K04 row U-15 support only; K04 row U-26 UNVERIFIED, low weight, uncounted | K03 row 13 (R1 L35–36, L48, L71–72); K05 row 17 (R1 L77); K04 rows U-15, U-26 | Row 12, CF-3 NARROWS (K03, K05: the shadow holds only while no such practice is written); SUPPORTS (K04) |
| 70 | **Living out of reach is permitted; calling for help is made expensive.** Same shape as item 36. | conditional (i, ii) | K05 row 49 (R1 L339 UNVERIFIED part, L341) | Row 12, CF-3 ADDS |
| 71 | **The resident the function does not hold: permitted, unprovided,** and, by unit: she drifts away (K03 row 21), the lack is spoken from inside the work (K03 row 44), she is blamed when idle and absorbed into the work (K04 row U-38), or she lives under the work's rules without its reasons, with no outside institution to blame (K05 row 50). | contribution, mechanism only | K03 rows 21 (R1 L156; R2 L140), 44 (R1 L543, L551; R2 L481); K04 row U-38 (R2 L357); K05 row 50 (R1 L346; R2 L296–297) | Row 19 SUPPORTS; its unspeakable note NARROWS (K03 row 44, K04 row U-38); ADDS a second burden (K05); rows 35, 40, 47 SUPPORTS |
| 72 | **A door into the work for the non-specialist:** trained on site to fill unfilled nights, or placed in the record by watching, which runs through the punished act. | K03: candidate, placement open (K03 Q-7); K04: provisional | K03 row 27 (R1 L255–256, L285–286); K04 row U-40 (R2 L362–363) | Row 19 NARROWS and ADDS; rows 17, 55, 67 candidate; CF-3 SUPPORTS (K04); list (d) |
| 73 | **Keeping the other clock: night work costs the worker her share of the shared day.** | contribution | K03 row 32 (R1 L370, L376; R2 L314) | Row 27, list (a) ADDS; row 10, spine RF-13 SUPPORTS; row 12, CF-3 NARROWS |
| 74 | **Warmth allocated through where one may rest: an exclusion with no rule;** mechanism only, never the category. | contribution, mechanism only (K03 Q-10) | K03 row 38 (R1 L453–454; R2 L413, L435) | Rows 27, 47 ADDS; row 8, the axis SUPPORTS; rows 5, 58 divergence, no change |
| 75 | **The instrument stands away from the warmth; the keeper crosses and pays in cold;** easing that cost feeds item 62's. | contribution | K04 row U-31 (R1 L348–360) | Row 12, CF-1, CF-3 SUPPORTS; rows 27, 49 ADDS |
| 76 | **What is set down outside stays, and nobody owns its removal.** | provisional (K04 Q-7) | K04 row U-20 (R2 L173) | Row 1's other face, rows 11, 43, spine RF-7 ADDS |

*Does not apply (GRUDGING TOLERANCE):* K03 row 46; K04 row U-21; K05 #20's quadrant silent in the research (K05 L207).
*K05 places its does-not-apply entries by pick, not by quadrant:* K05 rows 18, 19, 20, 31, 32, 40, 41, 51, 52, 53, 59, 60, 69.

**Tally.** STRENGTH 22 (items 1–22) · DEFICIT 18 (23–40) · STANDING COST 21 (41–61) · GRUDGING TOLERANCE 15 (62–76): **76 rows**. **Given by
two or more units (merged): 22** (items 1, 4, 7, 8, 9, 10, 23, 25, 27, 28, 38, 41, 43, 47, 48, 49, 50, 52, 62, 69, 71, 72). Placed in
different quadrants by different units, kept in one row and noted: items 7/33, 25, 27/55, 43, 51/75.

---

## Convergence across the group

*Rule: `DR-141` item 3; entry 1 L2620; generator file L254. Places count separately only where unconnected and the reason is the same; a
shared root counts once; the connection is checked from what the unit files record. "No link recorded" means the unit files name none;
it is not proof of independence. I counted cross-unit legs as separate where no unit file records a link, and say so in each row.*

| # | Practice, and the reason | Places (unit rows) | Connection checked | Count |
|--:|---|---|---|---|
| 77 | **Light kept down for the instrument**, because artificial light degrades observing. | K03: #7/#8 once, #13, #21, #14 (K03 row 47; #14 UNVERIFIED). K05: #16, #17, #78 by the clock (K05 row 72); #20 (K05 row 54). | Inside units: #7/#8 one operator and one national law; #19/#20 one Act. Across units: the dark-sky designations of #8 and #13 (K03 row 47) and of #17 and #78 (K05 L251–253) appear to be one labeling body by the units' wording: **a shared root for designation practice, counted once**; both units record the lighting practices as the places' own, before or apart from the designations. #16 and #78 share a meeting series (K05 L253). No other cross-unit link recorded. | **Shared root counted once:** independent legs #7/#8, #13, #21, #16, #17, #78, #20 = **7**, plus #14 UNVERIFIED; #16/#78 flagged (meeting series); #15 a failure case, not an instance. |
| 78 | **Rest split between day and night workers**, because round-the-clock work puts people's rest at different times. | K03: #15, #7, #8, #14 (K03 row 48). K04: night watch at #10, #11, #12, #50, one disciplinary root (K04 CV-4). K05: #16, #20, #78 (K05 row 75; two legs UNVERIFIED). | K04 counts its meteorological stations once (a shared commission root). No cross-unit link recorded; the astronomical night shift could be one diffused professional practice (as K03 row 55 found for remote observing), not checked. | **Up to 8** (K03 4, K04 1, K05 3) if unconnected; **conservatively flagged** for Stage B2 as possibly one diffused practice among the observatories. |
| 79 | **One supply line, and a store laid in against its cut**, because the site yields nothing. | Stores: K03 #7, #13 (K03 row 54); K04 #10, #11, #50 (K04 CV-6). | No cross-unit link recorded; K04 links #9 and #10 only. The single-line shape is forced by the sites' physics (K04 CV-6): little independent weight. | **Stores: 5 independent.** Single line: shape only. |
| 80 | **When the parent stops paying, a constituency beyond the parent keeps the site**, because funding was withdrawn, threatened or short. | K03 #13, #15, #14 (K03 row 51); K04 #10, #51 (K04 CV-2); #12 UNVERIFIED. | No cross-unit link recorded; K04 notes a foreign donor to #10 founded "another observatory", not identified with any K03 pick (K04 L197). | **5 independent** (#12 uncounted). #78's board (K05 row 62) is a structure, not a rescue: not counted. |
| 81 | **A keeping ended or threatened by its payer's yearly cost**, judged without news. | K04 #11, #51 (K04 CV-2); K03 #13's budget closure plan (K03 row 24). | K03 grouped its parent-withdrawal cases as different reasons (K03 row 52, not counted); #13's stated reason (budget) is close to K04's. No link recorded. | **2 independent (K04)**; #13 a **possible third**, not counted until B2 checks the reason. |
| 82 | **A named keeper finds the interference while everyone else restrains**, because interference must be found by someone equipped to find it. | K05 #16, #17, #18, #78; #19/#20 (K05 row 71). | Inside K05 only. K03's and K04's named trades (K03 row 56; K04 CV-7) keep instruments, house and road: **a different practice and reason**, not counted here. | **4 independent** (K05), #19/#20 a fifth root. |
| 83 | **The observer leaves; the instrument runs without its keepers present.** | K03 #21, #8, #14, #7 (K03 row 55); K04 #9 (K04 row U-1). | One practice diffused across the profession (K03 row 55); #9's remote operation is not checked against it. | **Counts once** (shared root); #9 added to the same root, conservatively. |
| 84 | **A summit as a communications node**, because height serves the line. | K03 #13, #15 UNVERIFIED (K03 row 58); K04 #9/#10 once, #11, #12 (K04 CV-15); K05 #18's neighboring radio site (K05 row 34). | No cross-unit link recorded. | **Up to 5**, but it restates G3's relay: **counts once with G3**; bearing on `DR-147` item 2(a) held. |
| 85 | **A death in service changes the safety apparatus.** | K04 #12, #10 (K04 CV-11); K03 #13's avalanche and the safety custom after it (K03 RF-9). | No link recorded. | **3**, as a **pointer only** for `DR-148` item 3 (`DEC-1201`); no law written. |
| 86 | **The dead of a station are counted, listed or marked.** | K04 (CV-12); K03 rows 62, RF-10, RF-12; K05 RF-11, RF-14. | Not weighed. | **Not counted** by any unit; pointers only (`DR-149`). |
| 87 | **Practitioners formed at the instrument, not a school.** | K03 row 61 (not counted); K04 MV-7 (cases, no CV); K05 row 82 (weak). | Different reasons per K03 row 61. | **Not counted;** shape for list (d) only. All three units read it the same way for row 25 (item 92). |

**Unit-internal convergences carried (with their counts):** K03 row 47 light (4 + failure case); row 48 day and night (4; narrower quiet-by-day 2);
row 49 night shift's provision (3, one UNVERIFIED; mechanism only); row 50 caretaker crew (3); row 51 constituency beyond the parent (3);
row 52 shape only (not counted); row 53 emergency duty in staff work (2); row 54 single line 5, store 2; row 55 remote observing (once);
row 56 instrument-keeping trade (once, split); row 57 leaving for better pay (2); row 58 observing and broadcasting (2, one UNVERIFIED);
row 59 beds rationed (3); row 60 sunset handover (2, nothing carried); rows 61, 62 not counted. **K04** CV-1 record breaks at supply (2);
CV-2 threat 2, survival 2; CV-3 presence spoils measurement (2); CV-4 night watch (once); CV-5 records outlive keepers (2); CV-6 one line
4 (physics), stores 3; CV-7 named house and access trade (4); CV-8, CV-9 divergences; CV-10 output serves others' routine (2); CV-11
death changes safety (2); CV-12 not counted; CV-13 hosts others' work (2); CV-14 fallback for emergencies (2); CV-15 node (3); CV-16
occupation between readings (4, pointer). **K05** row 70 persuasion of the unaware (3); row 71 named keeper (4); row 72 clock-set dark
(3); row 73 zones by distance (5); row 74 earlier installations tolerated (3, one counter-case); row 75 rest split (3); row 76 movement
kept dark (3); row 77 quiet against the call 2, carved exception 4; row 78 lamp color (at most 3, pending RF-15); row 79 national body
pays for conditions (3); row 80 one root, not a convergence; rows 81, 83 candidates; row 82 weak; row 84 residents bear restrictions (2).

**A group-level shared root found:** #8's Tololo half is funded by the NSF (K03 RF-5, R1 L186) and #18 was founded as the national
science foundation's observatory (K05 row 91, R1 L238); both units point to the same authority behind the spine's official picks 1 and 3.
**Any practice that rests on that authority (funding strain, the authority relation, Tololo's halves of K03 rows 48, 49, 55) counts once
across this group and with the official picks' unit**, which Stage B2 holds. K05 row 80 already counts #17 and #18's funding strain once.

---

## What the group would move in the spine

*A proposal for Stage B2, never a rewrite.*

| # | Spine place | Where the units agree | Where they conflict (both sides, with unit rows) |
|--:|---|---|---|
| 88 | **(a) Grudging tolerance; row 27** | All three move row 27 off silent (K03 row 63; K04 MV-4; K05 row 85). Strongest group entry: item 62 (three units; K03 row 47 and K05 row 70 convergences). | **Row 42 ("thinnest quadrant"):** K03 row 63, it stays the thinnest but less thin; K05 row 85, it may no longer hold at G7; inside K04 (MV-4), its reader B says it may not survive a recount and its reader C says it may stand. B2 counts across units. |
| 89 | **(b) CF-4, row 13** | All three: `DR-147` item 1 moves the labor premise to §22 (26.2% mandated, 43.6% free), to be read at its source first; leave CF-4 open (K03 row 64; K04 MV-5; K05 row 86). Evidence offered that does not depend on the figure: a keeping dropped from above (item 27), a constituency beyond the parent (items 8, 52; convergence 80), a host's booked share (K03 row 64), a hosted archive at its host's cost (item 54), conditions paid apart from the work (item 18). **K04 and K05 independently propose withdrawal by decision as a third failure mode** beside collapse and lapse (K04 MV-11, RF-6; K05 row 86); K03 row 24 gives the same shape. | **Conflict 1, which strand an outside decision exposes:** K03 row 24, astronomy has no admitted parent need, so no authority above can stop paying for it; the exposure falls on the relay and the archive. K04 row U-17 and K04 Q-5, the decided-closure case bears on astronomy only, the strand least legible to a parent; K04 MV-5 places the relay and archive with the surviving stations. **Both stand until §22 shows which strands the mandated share covers.** Also: an age order beside the rank order (the relay possibly the elder use; K05 row 86, Q-13). |
| 90 | **(c) The supply's address, row 56** | All three leave "in the parent" standing (K03 row 65; K04 MV-6; K05 row 87). Added: a store sized to the longest cut, material half free (item 48); large generation near the instruments restricted, so the function also keeps the address outside (items 24, 57); a candidate "in itself" part for utilities other than power (item 9, K05). | K04 MV-6 **narrows the expected shadow** (a need reported loudly and refused, K04 row U-17); K03 and K05 do not address it. Not a conflict. |
| 91 | **(d) Rows 21, 25, 59, 61** | All three: practice forms at the instrument under people who already have it (items 7, 33); **row 59's handed-down form stays "nowhere at all"** (K03 row 66; K04 MV-7, "firmer"; K05 row 88). | **Conflict 2, row 59's capacity half:** K03 row 66, supported (after the founding generation the city can hand its own practice on); K04 MV-7, real cases for the values, only weak support for the practice; K05 row 88, NARROWED (relearning from records alone is not shown). **Conflict 3, row 25:** K03 row 66 narrows it to "a formation at the instrument, not a school"; K04 MV-2 leaves it standing (its readers A, C) or narrows it to "no remedy at all" (its reader B); K05 row 88 supports it and gives it a positive form. **Conflict 4, row 61's address:** K03, stays diffuse and provisional; K04 Q-14, held, three readings; K05 row 88 and Q-16, a candidate "in itself", held. |
| 92 | **(e) Rows 9, 26** | **Named and visible** in all three (K03 row 67; K04 MV-8, station scale; K05 row 89). K03 and K05 both add that the dark's keeping is also paid by everyone, so **row 55's "the chosen half is paid by a few" narrows** (K03 Q-2; K05 Q-9). | **Conflict 5, row 26's authority note:** K03 row 67 gives content, no placement; K04 MV-3, its reader A leaves it unplaced, its reader B reads a standing cost; K05 row 89 and Q-12, a standing cost of continual justification with a deficit face. Spine Q-9 governs until B2 places it. |
| 93 | **(f) The shape, rows 51–52** | All three: **W untouched; F stays cost-dominant** (K03 row 68, "more strongly"; K04 MV-9, "likely stands"; K05 row 90, "likely stays"); tolerance stops being silent for G7; counting is B2's under spine Q-12. | K05 row 90: conditional entries are not counted until K05 REQ-1 and REQ-2 are answered; K03 and K04 do not state a rule for conditionals. Not a conflict; a counting rule to adopt (Q-4 below). |
| 94 | **(g) Shared roots** | #7/#8 once (K03); #9/#10 once (K04); #19/#20 once (K05); designation practice once (item 77); remote observing once (item 83); the NSF root across #8 and #18 (group-level, above). | K04 counts #50 and #51 once until checked (K04 Q-12); no other unit has an unchecked pair. |
| 95 | **Rows 24–27** | Row 24 stands (K03 row 70, sharpened by the tending trade; K04 MV-1; K05 row 97); row 27 moves (all). | **Conflict 6:** K05 row 97, its reader C proposes narrowing row 24 (these picks keep conditions from neighbors' living, not operating in harsh conditions), not adopted; K03 row 70 sharpens it. |
| 96 | **The named axis, row 64** | **Leave standing**, no rewording (K03 row 72; K04 MV-12; K05 row 98). | **Conflict 7, glosses:** K04 MV-12 proposes "kept is not read"; K05 row 98 (its readers A, C) proposes extending "what lies still" to the sky's dark and quiet, against its reader B (the first half is about things set down); K03 row 72 holds the instruments under the axis's second half and offers a dark-sky nuance as reserved (K03 RF-3). Neither gloss adopted. |
| 97 | **Deficit addresses, rows 56–62** | Row 56 stays "in the parent"; row 57 stands (K03 by contrast, item 38; K04 via the clock); row 58 stands, the ban rests on physics and is a safety measure (K03 items 36, 38; K04 CV-11; K05 RF-4); row 60 **silent in all three units**. | **Conflict 8, address kinds:** K03 Q-9, the city's own light (item 28) gets no address because neither "in itself" nor "the city's own present" appears among the kinds the admitted spine lines name (spine row 62); K05 row 99 assigns "in itself" to the same mechanism (its row 10) and "inside the city" to the relay schedule. **New candidates offered:** the city's own light (item 28; K03, K05), the overhead sky (item 35; K05 Q-7), no ready call for help (item 36, a Phase 7 remedy), no distance between city and instruments (item 29, waits on a layout). The count of six changes only if B2 adopts one. |
| 98 | **New candidate conflict, G7 against G3** | K05 rows 44 (second object), 96: if any observing is radio, the city's own relay to orbital structures is its instruments' interference; real forms of coexistence are a schedule or a direction; quiet serves the relay's receiving side too. Conditional (i) and on the relay's form (K05 REQ-5). | Single unit; K04 Q-2 and K05 Q-13 both hold the relay's link to `DR-147` item 2(a) out of the run. |
| 99 | **Rows 2, 4, 10, 12, CF-1, CF-3** | Row 10 gains: two rest schedules (item 43), the clock as the dark's keeper (items 15, 44), the protected dark ended by the clock (item 38), a program clock (item 14). Row 12 and CF-3 gain G7 support, still provisional on frame Q-5 (spine RF-9). | Row 2: K05 row 92 narrows it conditionally ("living beside it may use it up"); K03 and K04 do not. Row 4: K05 row 93 may narrow it (non-solar sky signs, Step 3 physics). Row 12: item 10's two readings (narrows; sharpens) and item 69's narrowing. CF-1: item 51's split (K03 Q-11) beside K04 row U-31 (SUPPORTS). |

---

## Cautions carried

| # | Kind | Caution | Unit rows |
|--:|---|---|---|
| 100 | **Transcription** | A summit-station Kunlun: a lowland base town and daily bus, rotating crews and off-weeks, a company town with school, post office and canteen, custodian couples, a humidifying garden and pool, the human altitude rules and stay caps, a visitor and festival economy, priced summit nights, and any pick's legal machinery (technical office, glow formula, zone radii, lumen caps, fines, interference hunters). Kunlun is a resident robot city of 148,497 with no visitors and no rotation; every rule is policy for Phase 7. | K03 rows 75–79; K04 Cautions (L242–250); K05 rows 101, 102 |
| 101 | **Vivid detail that does not follow** | The founder buried in a telescope pier (cut); dining customs and night meals as food; the sunset gathering and the green flash; the high-wind walk; settlers reporting electromagnetic hypersensitivity turned into robots with a sensitivity (invention); the outpost sited away "for the sky"; the refuse gully itself; ice palaces, stunts, festivals and brands. | K03 rows 80–83; K04 Cautions (L254–260); K05 rows 103–107 |
| 102 | **Sensitive histories, as the rounds report them** | Road crews hired without contracts and a laborer named only by origin and trade; women kept from observing by a lodging excuse; labor and land disputes; railway construction deaths; a polar-year party's starvation; data-center bloc rivalry; land bought under threat of expropriation and families' graves; segregated housing and schools; a sacred-mountain lawsuit. **None carried; none used as a trait of anyone;** item 74 uses only a cost's form. | K03 rows 84–86; K04 Cautions (L269–276); K05 row 108 |
| 103 | **UNVERIFIED lines a contribution leans on** | K03: the grid tie, the 2020 resumption date, the night lunch, the valley city's lights, the protection zone, the antennas, the joint fund (K03 row 87: "no contribution rests on an UNVERIFIED line alone"). K04: the subsidy basis, the contamination page, wartime independence, the high-wind custom, #12's budget and fundraiser, the volume count, the 37-year technician (K04 Q-8: carried flagged, not counted). K05: item 35's satellite source (should not be adopted without a sourced line), the shift detail, the caseload, the laser show, the expensive satellite phones, the self-sufficient station. | K03 row 87; K04 Cautions (L277–282); K05 row 109 |
| 104 | **Figures whose basis is unstated, or constructed** | Kunlun's ~15 km² and 9,899.8 per km² are spine row 63's construction from the band's raw assumed density, never a measurement; light-cost reasoning on density leans on it. §22's 26.2% and 43.6% are quoted from `DR-147` item 1 (entry 7 L2100), not derived, and their basis (national or the city's own factor) is on no line read. The ~18 mm a year is the design-grade retained figure. The 14–21% caretaker floor divides counts of different years. Zone areas are circle areas from stated radii. The 1992 energy figures and the 240 → 320 nights are quoted. | K03 row 88; K04 Cautions (L283–289); K05 row 111 |
| 105 | **Absence of evidence, open source conflicts, quotations** | "No fine or prosecution found" is NOT FOUND, not a finding (K05 row 110). Dates the rounds left in conflict touch no contribution (K03 row 90; K04 RF-7). Phrases quoted in another language are translated and unquoted (K05 row 114). | K03 row 90; K04 RF-7; K05 rows 110, 114 |
| 106 | **Conditional on unwritten facts** | Every K05 entry marked conditional holds only if Kunlun observes by radio, or its residents and devices emit, or it lights at all (K05 row 113); items 1, 20, 28, 29, 36, 42, 56–58, 62 (K05 row 39), 63, 70 here. | K05 rows 113; K03 Q-3 |
| 107 | **Scale** | Every pick is a station or town of 2 to about 650 people; a station's arrangement speaks to Kunlun's named trades, never by itself to its whole population. | K03 row 77; K04 Cautions (L264–265), Q-3 |
| 108 | **WANTED documents that would change a contribution** | K03: staff-conditions brochures, the Pic du Midi winter-life books, the Lick oral histories, the Mount Wilson accounts, the SAO 50-year book, the protection-zone page. K04: the HFSJG statutes and contamination page, Diener 2022, the Sonnblick yearbooks, Böhm 1986, the Ben Nevis books and fund accounts, the Mount Washington reports, the 1957 data-center guide, the drifting station's report. K05: the Mackenzie lighting chapter, Flagstaff's 2026 slides, the Mt John handbook, the La Palma staff guide, the Green Bank thesis, radio monitoring at La Palma, the Karoo park plan, the 2024 household survey, the mining declaration. **Through the developer; no shell downloads.** | K03 row 91; K04 Cautions (L296–305); K05 row 115 |

---

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 109 | **Step 2 amendment** | Keeping the dark (item 41) and its radio form (item 42) as G7 standing costs, the city's own light as a deficit and conflict candidate (item 28), with convergence 77; their kind, the robot-sight condition and the address are the developer's and B2's. | K03 HF row 92; K05 HF-3, HF-5 |
| 110 | **Step 2 amendment** | Row 27 off silent and row 42 re-tested: count every unit's tolerances, unconditional and conditional apart (items 62–76). | K03 HF row 94; K04 HF-3; K05 HF-1 |
| 111 | **Step 2 amendment** | Re-read CF-4, row 13's third order, row 19's free share and reading F against §22 at its source, with conflict 1 and the evidence of item 89; weigh withdrawal by decision as a third failure mode beside collapse and lapse. | K03 HF row 95; K04 HF-2, HF-4; K05 HF-4 |
| 112 | **Step 2 amendment** | Shared-root counting: #7/#8, #9/#10, #19/#20 once; designation practice once; remote observing once; the NSF root across #8, #18 and the official picks once; #50/#51 once until checked. | K03 HF row 96; K04 HF-11 (Step 3 part), Q-12; K05 HF-5 |
| 113 | **Step 2 amendment** | Both-are-true pairs to test: the warmth that spoils the record against the cold that charges the tender (K04 rows U-7, U-31); the overhead and relay question as two objects (item 35, conflict 98); keeping the city's warmth off its instruments against CF-1 (item 51). | K03 HF row 93; K04 HF-5; K05 HF-2 |
| 114 | **Step 2 amendment** | The early humans' pointers (items 85, 86) recorded as **pointers only**, never in the capability profile or the shape. | K04 HF-6; K03 row 74 |
| 115 | **Step 3** | Physics: what Kunlun observes (light, radio, both), from the site's physics, never from the real station's operator; the relay's bands, pointing and need for continuous contact; whether orbital emitters show at the site; what a robot city gives off near its instruments; whether surface work matters to observing in still air; whether dry air spares outdoor instruments rime; whether the polar-night sky offers a non-solar working sign. | K03 HF row 97; K04 HF-7; K05 HF-6, HF-7, HF-9 |
| 116 | **Step 3** | The supply and the reserve: whether any local source could be sited without costing the sky; how long stores carry the city through a stopped line in the dark season; whether Kunlun's records are also deposited elsewhere. | K03 row 65; K04 HF-8, HF-9; K05 HF-8 |
| 117 | **Step 3** | Step 3.6, the Unrecognized Instrument: residents outside the function as the watch's reserve (item 72); whether the city already trains its own practitioners at its instruments (items 7, 33); what held chosen records for generations (items 8, 52); records re-read by newcomers (item 13). | K03 HF row 98; K04 HF-10; K05 HF-11 |
| 118 | **Step 3** | Real comparables: a population living inside a dark-sky or radio-quiet zone; light governed at the scale of a dense settlement on its own observing site; the day-and-night rest split for spine RF-13; the unchecked roots (#9/#10 beyond the network, #50/#51, the night watch). | K03 HF row 97; K04 HF-11; K05 HF-10, HF-12 |
| 119 | **Phase 2** | The inverted year, sharpened: the handover keyed to the clock; two nights; the light discipline and the dark-season arrivals concentrated in the polar night; a season that cannot be left; any custom for the ~101 days with sunrise and sunset, on Kunlun's own terms. | K03 HF row 99; K05 HF-13 |
| 120 | **Phase 3** | Exchange, supply and labor (after §22): the single line and the store; the reserve standard; what the city offers in a lean year; the custodial and tending trades; the watch as a named trade; who keeps warmth and supply; the road kept by its user. | K03 HF row 100; K04 HF-12; K05 HF-14 |
| 121 | **Phase 4** | Daily life: light kept in; the dim outdoors (conditional on robot sight); two rest schedules; the night shift's hour; the commons where warmth is paid; the temperature line every tending trip crosses; the daily power-down; the unaware lighter and the keeper who must ask; the keeper without the city's relief; occupation between readings (content waits, `DR-140`). | K03 HF row 101; K04 HF-13; K05 HF-15 |
| 122 | **Phase 5** | Relations: what Kunlun's joint agreement books, and to whom; the one approach on Hwy 37 and stores against its closing; the city as a fallback for others' emergencies along Hwy 37, stopping at the human; the height as a node; the relay's partners in the observing sky. | K03 HF row 102; K04 HF-14; K05 HF-16 |
| 123 | **Phase 6** | Keeping as identity; records that outlive their keepers and are re-read; a keeper's tenure spanning the record; keeping and reading as two jobs; the inherited record as the only reference for what the city has cost its sky. | K04 HF-15; K05 HF-17 |
| 124 | **Phase 7** | Every protection rule as policy (light, emission, surface work, arrivals, presence near instruments); persuasion before sanction; carved safety exceptions and a band for calls for help; who sets both ends of the protected dark and keeps the clock; who allocates warm rest; emergency duties written into work; the archive's outflow; the ban on human presence stays a safety measure, never an instrument measure, with no excluded category as a model. Law waits for the DCI. | K03 HF row 103; K04 HF-16; K05 HF-18 |

---

## Questions, consolidated (every recommended answer PROVISIONAL)

| # | Question | Merges | Recommended answer (PROVISIONAL) |
|--:|---|---|---|
| Q-1 | Keeping the dark (item 41): a narrowing of row 55, a third kind of standing cost, or row 55's lapse half; may it enter on G7 alone; and does the two-kind protection cost count as independent agreement with row 55? | K03 Q-2; K05 Q-9 | Enter it, provisional, as a **narrowing of row 55** (the chosen half is not only paid by a few); count it as grounding for row 55's structure and list (e), not as new shape entries. |
| Q-2 | Do Kunlun's robots need light outdoors, and does a resident or her charging emit what an instrument registers; may a G7 row rest on a mechanism whose Kunlun counterpart is unwritten? | K03 Q-3; K04 Q-4; K05 Q-3 | Answer it nationally, in the physiology file, before any phase writes outdoor life; meanwhile write keeping the dark as the instruments' need only, hold every such row as a provisional candidate, and write no resident as an interference source. |
| Q-3 | Does Kunlun's astronomy observe by light, radio or both? | K05 Q-2 | Leave it unwritten in-run; Step 3 researches it from the site's physics, never from the real station's operator; radio rows stay conditional. |
| Q-4 | How do conditional, UNVERIFIED-leaning and function-restating G7 rows count in the shape? | K04 Q-8, Q-13; K05 Q-5 | Carry them flagged; count none that is conditional or UNVERIFIED-leaning until confirmed; count function-restating rows once with G3; B2 counts across units by spine Q-12; no single unit relabels the shape. |
| Q-5 | Should a decided closure (withdrawal by decision) stand as a third failure mode beside collapse and lapse? | K04 Q-6; K05 row 86 (no Q) | Hold it as a reserved finding and B2's proposal; test it after §22 is read; write it at Kunlun only if Phase 7 shows who could decide to stop the record. |
| Q-6 | Where does the "under authority" note belong (row 26, spine Q-9)? | K05 Q-12; K04 MV-3 split | A standing cost of continual justification with a deficit face, placed only once B2 reads #18 beside the official picks 1 and 3 (a likely shared root). |
| Q-7 | When §22 is read, which strands does its mandate cover (astronomy, relay, archive), and does it fall on the instrument's conditions or on the work? | K04 Q-5; K05 Q-6; conflict 1 | Read §22 at its source first; test both questions there; until then hold K03 row 24's and K04 row U-17's readings side by side, astronomy-only for the decided-closure case. |
| Q-8 | How is the resident outside the function mapped: the non-specialist's door (placement), the idle-and-blamed mechanism, and #20's surplus reading? | K03 Q-7; K04 Q-10; K05 Q-17 | GRUDGING TOLERANCE, mechanism only, never a class of dependents; the non-specialist's door is a Step 3.6 candidate; #20's surplus reading is not written (no older population beside the work). |
| Q-9 | May mechanisms from sensitive exclusions (warmth allocated through rest; the night trades' separate life) be written, and is the exclusion parallel admissible beside Kunlun's ban? | K03 Q-10 | Yes, as mechanisms only, the allocator unnamed until Phase 7; the exclusion is admissible only as contrast and as the form of a cost, never a cause; no category named (`DR-148` item 3). |
| Q-10 | Is "what is set down outside stays, and nobody owns its removal" a tolerance or a vivid detail? | K04 Q-7 | A provisional tolerance resting on row 1 and L114, not on the gully; counted only as provisional. |
| Q-11 | May station-scale forms (a named upkeep trade; the institution as payer) inform row 8 or row 43 for a city of 148,497? | K04 Q-3; K05 Q-11 | Not by themselves: candidate forms beside row 43, counted once with G3 where they restate the function; Phases 3–4 decide with Kunlun's own lines. |
| Q-12 | Does formation at the instrument change rows 25, 59 and 61, and where does it sit? | K03 Q-8; K04 Q-14; K05 Q-15, Q-16 | Narrow row 25 to "a formation exists at the instrument, not a school"; row 59's handed-down form unchanged; row 61 stays a provisional diffuse candidate until Step 3.6, with "in itself" recorded beside it; the quadrant (STRENGTH or DEFICIT) does not change the content. |
| Q-13 | Should the new candidate deficits (the city's own light, the overhead sky, no second constituency) be offered, and with which addresses? | K03 Q-9; K05 Q-7, Q-18 | Offer the city's own light and the overhead sky to B2 as candidates with **no address assigned** until the address axis is read (conflict 8); fold "no second constituency" into row 55. |
| Q-14 | Is the relay the continuation of the early communications node, and is the overhead question two objects, the second a conflict to add? | K04 Q-2; K05 Q-13, Q-14 | Not in-run: that period waits (`DR-16`); record the precedents as comparables; hold the overhead question as two objects, the relay-against-observing conflict an open candidate conditional on what is observed and the relay's form. |
| Q-15 | Is keeping the city's warmth off its instruments a narrowing of CF-1, a support, or row 9 only? | K03 Q-11 | A narrowing of CF-1 with both halves standing: the cold is free; keeping warmth away and working in the cold cost. |
| Q-16 | How are shared roots counted across units (Tololo with official pick 1; #18 with official picks 1 and 3; unchecked pairs)? | K03 Q-5; K04 Q-12; K05 row 91 | Once, under `DR-141` item 3, applied by B2 across units; an unchecked pair counts once until Step 3 checks it. |
| Q-17 | Should the named axis carry a gloss ("kept is not read"; the sky's dark and quiet as "what lies still")? | K05 Q-19; K04 MV-12; K03 RF-3 | Leave the wording standing; take a gloss under row 64 only if B2 finds the same extension across groups. |
| Q-18 | Should row 2's "Using the stillness does not use it up" be narrowed? | K05 Q-8 | Yes, conditionally, to "observing does not use it up; living beside it may", pending what is observed, robot sight and a layout. |
| Q-19 | Does the real safe state count as support for row 55's two-kind cost? | K03 Q-4 | Yes, as G7 support with its divergence stated: the residents stay, so the imposed half does not shrink. |
| Q-20 | Are sun-keyed customs and festival-bound occasions (the sunset gathering, the host-village open day) carried? | K03 Q-6; K05 Q-10 | No, not in-run: contrast for rows 4, 10 and 57; festivals wait (`DR-140`). |
| Q-21 | May hands tending work whose question is set outside the city be written? | K04 Q-1 | A provisional candidate only; Step 1 RF-5 governs. |
| Q-22 | Is "no off-week below" a deficit or a divergence note? | K04 Q-9 | A divergence note; not counted. |
| Q-23 | Where does a dark-sky or radio-quiet rule belong? | K05 Q-4 | The rule in Phase 7; only its costs, tolerances and easements in the frame. |
| Q-24 | Should the early humans' memorial, burial and deaths-in-service lines appear in the amendment? | K04 Q-11 | Only as a reserved list of pointers, never in the profile or the shape; the robots' standard is their own (`DR-148` item 2). |
| Q-25 | Form questions: the claims tables' verdict words; the EXEMPT mark on a real-place positional line; translated quotations. | K03 Q-1; K05 Q-1, Q-20 | The word that claims least; the EXEMPT mark is harmless and not required where PROOF blocks are not copied; translate and unquote. |

### Reserved findings, consolidated (found, not adopted)
- **RF-1 · The labor figure moved** (`DR-147` item 1): the spine's rows 13 and 19, CF-4 and reading F rest on superseded figures; 100 − 26.2 − 43.6 = 30.2 (by hand), the spine's baseline. *(K03 RF-1; K04 RF-13)*
- **RF-2 · The early humans, pointers only:** human altitude rules and illnesses, supply deaths, a death that became a safety custom, a founder buried in a pier, an unnamed builder, burials and memorials at real sites, graves on land held for an instrument, a church's funerals. Bear on `DR-147` item 2(c)–(d), `DR-148`, `DR-149`; **no mechanism, rite, layout or monument.** *(K03 RF-4, RF-9, RF-10, RF-12, RF-13; K04 RF-2, RF-10; K05 RF-1, RF-11, RF-14)*
- **RF-3 · Closures to a category of people:** the picks close ground for the instrument or for visitors; Kunlun's ban rests on lethality and stays a safety measure; carrying an instrument reason or an exclusion's object into it would be transcription. *(K03 RF-11; K04 RF-11; K05 RF-4)*
- **RF-4 · Shared roots:** Tololo with official pick 1; #9/#10 one network; #12 and the polar year no shared operator; the 440 nm coincidence unexplained. *(K03 RF-5; K04 RF-12, RF-14; K05 RF-15)*
- **RF-5 · The relay and the site's oldest claim:** a height retired by a changed technique; the site's first use as a communications node (`DR-147` item 2(a)), so any radio observing would be the newcomer; quiet serves receiving of every kind. *(K04 RF-1; K05 RF-6, RF-8)*
- **RF-6 · Decided closure, a third failure form.** *(K04 RF-6; K05 row 86)*
- **RF-7 · The dark as a free good the city can spend; the threat to the sky comes from inside.** *(K03 RF-3, RF-6)*
- **RF-8 · Two schedules spread the warmth load over the clock.** *(K03 RF-7)*
- **RF-9 · The record as the ledger of the supply; kept is not read.** *(K04 RF-5, RF-8)*
- **RF-10 · Funding by subsidy, not use; row 7's second face (no local combustion).** *(K04 RF-3, RF-4)*
- **RF-11 · A resident as an interference source; a protected condition as a pull** (no robot sensitivity invented). *(K05 RF-7, RF-9)*
- **RF-12 · The overhead conflict on an UNVERIFIED source; a self-sufficient station as the one counter-case to "in the parent".** *(K05 RF-10, RF-12)*
- **RF-13 · Single-purpose protection; an industry pushed off the instruments' ground (not the outpost's reason); defining events at a pick (G6, not sited here); occasions as breaches; record anniversaries and summit customs** (wait for `DR-140`). *(K05 RF-2, RF-3, RF-5, RF-13; K04 RF-15)*
- **RF-14 · Divergence on radio reception at one summit; source conflicts left open; a real-world name matching a location of this universe, not reproduced; the K-codes undefined.** *(K03 RF-8; K04 RF-7, RF-16, RF-17)*

### Requests, consolidated
- **REQ-1 · §22 of the industry sheet at its source, with its figures' basis.** High. *(K03 REQ-1; K04 REQ-1; K05 REQ-4)*
- **REQ-2 · A physical layout** (instruments relative to the warm, lit interior and to where residents charge). High for items 1, 28, 29, 41, 51. *(K03 REQ-2; K04 REQ-4; K05 REQ-3)*
- **REQ-3 · The robot physiology file on sight and on emission.** High. *(K03 REQ-4; K04 REQ-4; K05 REQ-2)*
- **REQ-4 · What Kunlun's instruments observe; what the relay physically requires.** High; moderate. *(K05 REQ-1, REQ-5)*
- **REQ-5 · Kunlun's reserve standard against a cut-off; the terms of its joint agreement.** Moderate. *(K03 REQ-3, REQ-6)*
- **REQ-6 · The official picks' unit profiles, for the cross-unit root count.** Moderate. *(K03 REQ-5)*
- **REQ-7 · The WANTED documents (item 108), through the developer.** Low to moderate. *(K03 REQ-7; K04 REQ-3; K05 REQ-6)*
- **REQ-8 · Record items:** the K-code key (K04 REQ-2); no graph-tool notice in K05's sessions (K05 REQ-7). For this piece: the hook fired and was disregarded under `DR-145` item 2. Low.

---

*Note above the PROOF blocks: no positional line on this list carries a name the brief forbids, so no EXEMPT line is needed. Leading
spaces on entry 1's, entry 3's and entry 6's middle lines are part of the lines and are copied. Entry 2's last line is blank.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: When several inspiration places **with no connection to each other** do the same thing **for the same reason**, that is a decent argument that the thing happens in a city drawing on them.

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
QUOTE: **G7 cannot move G2's physics.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K03.md
LRANGE: 52-329
LINES: 278
L1: ## Claims tested
LMID: | # | Practice | Picks and lines | Same reason? | Connection checked | Counts | Readers |
LLAST: ---
QUOTE: **Tololo shares official pick 1's root.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K04.md
LRANGE: 64-387
LINES: 324
L1: ## Claims tested
LMID: | MV-5 | **List (b), CF-4 and row 13**, re-read under `DR-147` item 1 | **Does not settle CF-4; moves the frame of the question.** Under §22 (26.2% mandated, as the ruling states it) "no order at all" is withdrawn; the spine's rows 13 and 19, CF-4 and reading F rest on superseded figures (RF-13). For whatever part of the keeping is not mandated, the unit offers: survival forms (a body that exists for the keeping, U-8, U-14; a keeper's insistence, U-33, U-35; CV-2), failure forms (judged by yield and ended by decision, U-17, U-33), the ordinary form of a hosted archive (host's own cost, U-36, which narrows CF-4), and supply following the authority's need under pressure (U-9). The surviving stations serve someone's routine now (CV-10): Kunlun's relay and archive stand in that position; its first-ranked astronomy stands in the closed summit station's (Q-5). The spine's Q-5 posture ("the city's own choice that serves the nation") is the posture U-17 shows ending a record: Stage B should weigh it against §22. The subsidy-not-use funding of pick #9 (U-6, UNVERIFIED) bears on spine RF-11 (the model may count production owed, not services). | R1 L24, L121, L135–136, L206, L235, L398; R2 L355, L358; entry 7 L2100–2101 | A MV-6 · B MV-102 · C item 2 |
LLAST: ---
QUOTE: **#9 and #10 share a root.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K05.md
LRANGE: 63-414
LINES: 352
L1: ## Claims tested
LMID:   `DR-140`) or a prior people. The funerals at a much-visited church are a pointer only (RF-14). *(A 46 · B 133, B 135)*
LLAST: ---
QUOTE: **Across units (Stage B's):** #18's observatory was founded as a site of the national science foundation (R1 L238), the same authority the spine's official picks 1 and 3 carry in their notes (spine §1.4, row 26); this may be a shared root, to count once.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
