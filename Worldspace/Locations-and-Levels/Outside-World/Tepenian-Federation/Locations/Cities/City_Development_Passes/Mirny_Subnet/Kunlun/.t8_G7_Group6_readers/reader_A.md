# Reader A — Kunlun, Step 2 amendment, Stage B1, group 6 (Kunlun_K15, Kunlun_K16)

## 0 · Reading log
- Output file created first, with Write.
- Brief read in full (157 lines).
- List file read with Read: 6 entries, matching the brief's §0 item 3 (no disagreement between brief and list).
- Entry 1 `00_RUNBOOK.md` :: 2540-2568 (29 lines), 2614-2624 (11 lines) = 40 admitted lines, two Reads. First line 2540 "# Step 2 — Build
  the spine"; middle (20th) = 2559 "   > other quarantined them. **Never report a shape..."; last 2624 "it.**" (sed: no leading spaces). DONE.
- Entry 2 `02_Generators_Capability_and_Symbols.md` :: 106-124 (19), 240-309 (70), 357-424 (68), 571-636 (66) = 223 admitted lines, four
  Reads. First 106 "# 2. The generator stack"; middle (112th) = 379 "A location's function is what it is *for*..." (corrected by sed: my
  first note had named line 380's text); last 636 blank (sed: `$` only). DONE.
- Entry 3 `02_Spine.md` FULL: a single Read was cut at line 385 for size, so read in two consecutive Reads, 1-385 and 386 to the end. `wc -l`
  gives 762; the Read display showed a phantom line 763, and `sed -n '763p'` prints nothing. First 1 "# Kunlun — ULM Step 2: the
  spine..."; middle (381st of 762) "     conditions their work needs.** On the cost-dominant question..."; last 762 "| SP-24 | **The EXEMPT
  mark on entry 10's...". DONE.
- Entry 4 `02.1_G7_Unit_Kunlun_K15.md` :: 61-455 (395 lines). Read refused the whole span, then 61-260, for size; read in three consecutive
  Reads, 61-190, 191-325, 326-455, which together cover exactly the span. First 61 "## Claims tested"; middle (198th) = 258 "- Every food
  item (the Athos fasts..."; last 455 "---". DONE. Its "entry 7" is the rulings log, which is my entry 6.
- Entry 5 `02.1_G7_Unit_Kunlun_K16.md` :: 67-316 (250 lines), two consecutive Reads, 67-191 and 192-316. First 67 "## Claims tested"; middle
  (125th) = 191, blank (sed: `$` only); last 316 "---". DONE.
- Entry 6 `DEVELOPER_RULINGS_LOG.md` :: 2095-2121 (27 lines), one Read. First 2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle (14th) =
  2108 "| | |"; last 2121 "| **Files** | `Cities/Research_Logs/...` ... 17:08. |". DONE.
- The graph hook fired on every Read and was disregarded under `DR-145` item 2, with `DR-6`. No `grep` or `awk` was run on any file.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K15.md` | 61–455 (395 lines; provenance tables outside the span, not read) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K16.md` | 67–316 (250 lines; provenance tables outside the span, not read) | ✅ OPENED |
| 6 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines: `DR-147` to `DR-149`) | ✅ OPENED |

**Generators used:** **G7** only, the real-world inspiration generator (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md`
L250, as the spine cites it at its L88), profiled through the two unit files. Every other generator appears only as the spine's own rows.
**Not opened:** the research rounds R1 and R2 behind the unit files (their lines are cited as the units cite them), the contract, the frame,
the spec, the picks file and every other file. **Exposure:** lines that name other locations (the rulings span, the spine's method lines) were
read as canon or method only; nothing about another location is carried. Where a unit file's "entry 7" appears, it is my entry 6.
**Citation form:** `K15 row N` or `K16 row N`, with the research line the row gives (R1 or R2 of that unit).

## Group G7 profile by quadrant

*Standing is kept as the unit file gives it. "C" = contribution (a finding of that unit, never above Proposed); "cand." = candidate;
"prov." = provisional; "cond." = conditional; "held" = written by the unit as held; "offered" = offered, not adopted. A ★ marks a row
merged from both units. Spine rows are cited as "row N".*

### STRENGTH

| # | Contribution to Kunlun (as the units write it) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 1 | No human can work inside, so every repair, rescue and service done inside is the residents' own competence, taken up as duty, not hired (Mount Athos) | C | K15 row 7 (R1 L30, L80; R2 L61) | row 9 ADDS; row 14 SUPPORTS; row 43 NARROWS (never an outside human) |
| 2 | What is kept out lets the ground keep its own course; the only human marks are the early humans' own (`DR-147` item 2(b), 2(d)); pointer only | C; step (3) inference | K15 row 8 (R1 L74) | row 1 SUPPORTS; the reserved question: pointer only |
| 3 | An outer place carries supply and contact so the core keeps its purpose; whether the shared outpost does so is not written (Grande Chartreuse) | cand., prov. | K15 row 15 (R1 L142, L152; R2 L120) | rows 32, 56, 58 ADD a candidate form; row 18 SUPPORTS |
| 4 | A closed core kept by an outward-facing few the community assigns itself, with no outside body ordering it; a real form of "the city mandates itself" | cand.; not adopted; held for §22 | K15 row 16 (R1 L146, L168–L171; R2 L120, L133, L158) | row 43 ADDS; row 17 ADDS; CF-4 and list (b) NARROW |
| 5 | A bounded place with one way in is cheap to keep closed; Kunlun's way in runs through the one neighbor on the highway | C | K15 row 17 (R1 L142; R2 L120) | row 32 SUPPORTS; row 44 bears on it |
| 6 | A whole population can stop together; at Kunlun the stop (overnight recharging) is native and only its timing is agreed (Nyepi) | C | K15 row 21 (R1 L233, L235, L246, L248) | row 10 SUPPORTS and NARROWS |
| 7 | A long undivided span is held by a kept schedule and named timekeepers (the sleepless form does not transfer) (Rohatsu) | C | K15 row 27 (R1 L315, L337; R2 L287) | row 10 SUPPORTS, ADDS named timekeepers |
| 8 | A community can fix its own period of concentrated work by its own date, whatever the sky does | C | K15 row 28 (R1 L304, L318; R2 L310) | row 10 SUPPORTS; CF-2 ADDS (a held form; no darkness precedent) |
| 9 | A closed, still place keeps an unbroken record with almost no keepers, trustworthy by what did not enter it; divergence: Kunlun keeps by cold, as a city (Surtsey) | C | K15 row 34 (R1 L387, L397, L401, L406, L428; R2 L349) | rows 1, 37, 55 SUPPORT; row 14 SUPPORTS, once with G3 |
| 10 | A closed place costs every entrant except the population it is open to; the altitude costs residents nothing (Ilha da Queimada Grande) | C | K15 row 39 (R1 L492) | row 3 SUPPORTS |
| 11 | Divergence: the island's keepers left and the light is visited; Kunlun's keepers live at their instruments | C | K15 row 40 (R1 L491; R2 L415, L425) | row 14 SUPPORTS; row 24 NARROWS (precision kept by residence) |
| 12 | Standing earned by making the instrument, judged by a physical test on the sky (Stellafane); the self-made-over-bought ranking held apart | C | K16 row 4 (R1 L19, L50, L92, L99, L121) | row 14 ADDS; row 1 SUPPORTS; row 21 ADDS a second ground of authority; list (d) ADDS |
| 13 | Instrument-makers formed by making, outside any school: a precision craft relearned from print with kits and books, then taught in a class | cand. | K16 row 5 (R1 L35, L37, L50, L90–91; R2 L23) | rows 25, 61, list (d) ADD; row 59's capacity half ADDS; row 21 SUPPORTS |
| 14 | Free time becomes a craft that feeds the trade; under `DR-147` item 1 (43.6% free) a candidate place for the resident the function does not hold | C; step (3) inference | K16 row 6 (R1 L35, L89, L91; R2 L66) | row 19 ADDS; row 48 ADDS a candidate, not a fill; row 40 ADDS |
| 15 | Builds the instruments and talks to what it builds: restates G3's function | C; counts once with G3 | K16 row 18 (R1 L174, L194, L202) | rows 14, 24 SUPPORT, one root with G3 |
| 16 | A shared link others route through, wanted by more users than it has hours; whether Kunlun's relay serves several users is unwritten | C; cond. on K16 REQ-6 | K16 row 19 (R1 L174, L194, L196) | row 14 SUPPORTS and ADDS; row 28 SUPPORTS; row 47 ADDS a question |
| 17 | A small group builds for others on proven parts, new in one thing at a time; the inherited instrument set as reuse in kind | C | K16 row 31 (R1 L341, L344, L376) | rows 14, 20, 22 SUPPORT |
| 18 | Practitioners formed on the work, without a degree; standing earned by building | C; "the work itself" a cand. | K16 row 32 (R1 L345, L369) | rows 25, 61, list (d) ADD |

*Held, not a contribution:* K15 row 22 (a shared rest darkens the city's own sky; R1 L249; K15 Q-8). **Does not apply (STRENGTH):** none.

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 19 ★ | **Renewal runs through forming arrivals, and is bounded by the practitioners who form them**: Athos renews only by men who come and are formed around elders through a testing period; Stellafane's renewal is bounded by class capacity, not interest. At Kunlun renewal is by arrival (a pull) and by teaching, never a birth rate; the aging form does not apply | C (K15: placement split, K15 Q-2; K16: C) | K15 row 9 (R1 L39, L40; R2 L24, L35); K16 row 8 (R1 L51, L118, L121; R2 L23, L66) | row 40 SUPPORTS (both) and NARROWS (K15: by arrival and forming); row 35 SUPPORTS (K15); rows 25, 61 SUPPORT (K16); rows 21, 59 NARROW (K15) / SUPPORT (K16) |
| 20 ★ | **The text, or the written rule, does not carry the practice without a practitioner**: a fixed text read nightly inside a teacher's lectures (Rohatsu); practice lost, then written and governed by compliance (Jet Propulsion Laboratory); a copy run from written rules turned into paperwork within six months (Skunk Works) | C | K15 row 29 (R1 L314, L315, L334; R2 L310); K16 row 21 (R2 L225); K16 row 33 (R1 L346, L376, L390) | row 21 SUPPORTS (all three; K16 gives it a mechanism); CF-5 SUPPORTS (K16 row 33); row 59 NARROWS (K15: the record needs a reader who practices) / SUPPORTS (K16 row 33); spine row 65 ADDS a negative case (K16) |
| 21 | No porous category for humans: the labor that carries Athos's upkeep is the one population Kunlun cannot host; the keepers are the payers | C; third order prov. | K15 row 10 (R1 L46, L47 UNVERIFIED; R2 L29, L30, L38) | row 43 NARROWS; rows 15, 56, 58 SUPPORT |
| 22 | The place cannot be seen; any account of it given to humans is given outside it (the news-refusal half CONTRADICTS Kunlun and is not carried) | C; the account half a cand. | K15 row 18 (R1 L136, L152, L160; R2 L132) | row 58 SUPPORTS, ADDS; row 18 and CF-9: news rule CONTRADICTS, not carried |
| 23 | While everyone stops, nobody answers but the exempt | C | K15 row 23 (R1 L232, L246, L247; R2 L213) | rows 8, 17 SUPPORT |
| 24 | The stop cannot be total: an exemption list names what may not stop (at Kunlun: contact and the supply), and exemptions leak | C | K15 row 24 (R1 L236, L246; R2 L240, partly UNVERIFIED) | row 18, spine RF-13 SUPPORT; row 8 ADDS |
| 25 | Every need comes from outside, by way of the inhabited neighbor; supports the dependency's shape, never its size | C | K15 row 35 (R1 L393, L413, L414; R2 L349, L350) | row 56 SUPPORTS "in the parent"; rows 7, 15 SUPPORT; row 44 unanswered |
| 26 | A single lifeline mended only in one season; that Hwy 37 needs seasonal repair is on no Kunlun line | cand.; placement split (K15 Q-11) | K15 row 36 (R2 L351, L352) | row 30 ADDS a failure mode (prov.); rows 7, 56 SUPPORT |
| 27 | The installation's own keepers were the main threat to what the closure protects | C | K15 row 41 (R1 L494; R2 L415) | row 1, spine RF-7 ADD; K15 row 37 SUPPORTS |
| 28 | What lies still can be lost by being taken; nothing written says anything is taken from Kunlun | cand. | K15 row 42 (R1 L518; R2 L415) | row 55 NARROWS (cand.); row 47 ADDS a question |
| 29 | A closed place is known outside by story, mostly false | C | K15 row 43 (R1 L501, L520) | row 58 ADDS; row 32 ADDS |
| 30 | A keeping place can run for decades without a plan of its own, under an overlapping authority's rules; shape only (law waits for the DCI) | C | K15 row 44 (R1 L482; R2 L416) | row 47 SUPPORTS; list (b) bears on it |
| 31 | No retreat from the cold, and the cold season is the observing season; only the pick's older answer (stay, someone keeps the fire) is open | C | K16 row 7 (R1 L56, L58, L59; R2 L33–34, L46) | CF-2, row 4 SUPPORT; row 8 SUPPORTS by contrast |
| 32 | A practice held by a person leaves with her; the record outlives the group; at Kunlun the loss route is departure, not death | C; step (3) inference | K16 row 9 (R1 L38, L114, L118; R2 L64) | row 21, CF-5 SUPPORT; row 35 NARROWS |
| 33 | A national service held on another's order can be withdrawn: withdrawal from above, beside the spine's lapse from within; none placed until §22 is read | C; cond. on §22 | K16 row 20 (R1 L179, L181, L191, L253; R2 L197, L227) | CF-4, row 13, list (b) NARROW; row 56 SUPPORTS |
| 34 | Building for others and never seeing it run: engineering that leaves the city carries no word back from use | C; quadrant unsettled (K16 Q-10: deficit recommended; tolerance reading noted) | K16 row 34 (R1 L341, L370, L376) | row 14, CF-9 NARROW; row 32 ADDS; list (a) ADDS if a tolerance |

**Does not apply (DEFICIT):** K15 row 30 (Rohatsu as a darkness precedent: the date is an anniversary, not the dark; R1 L304, L318; R2 L306,
L312). The aging form inside K16 row 8 and the layoff form inside K16 row 20 are "does not apply" parts of contributions.

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 35 ★ | **Upkeep of instruments and their places is a named, visible, scheduled duty**: a monk's 04:00 weather reading as "one more obedience"; users' scheduled work parties (43 workdays in 2024), turret repair cycles, unpaid officers; Kunlun has no outside category to take it on, so it falls on residents, in the named form | C | K15 row 12 (R1 L43; R2 L60, L61); K16 row 10 (R1 L44, L50, L57, L102, L121; R2 L33, L46, L101) | row 9 SUPPORTS (both); row 22 SUPPORTS (K16); list (e) SUPPORTS (K15) / NARROWS toward named and visible (K16); row 43 ADDS a form (K15) / left standing at city scale (K16) |
| 36 ★ | **The city's own leavings accumulate, and only deliberate work removes them**, a standing cost on an object other than the snow: Surtsey's continuous removal of every trace; the lab's groundwater cleanup running for decades. At Kunlun nothing carries anything away, so what its work leaves stays until someone removes it; the payer is unwritten | C (K15 widening to heat and exhaust held for Step 3, K15 Q-12) | K15 row 37 (R1 L401, L402, L406, L426, L427; R2 L349, L350); K16 row 25 (R2 L222; R1 L254 UNVERIFIED, not leaned on) | row 1's other face, row 11, spine Q-3 ADD (both); spine RF-7 SUPPORTS (K16); row 43 NARROWS (K15); named axis SUPPORTS (K15) |
| 37 ★ | **Holding a shared rest needs a named waking few**: a rostered, visible crew and a list of what may not stop (Nyepi); for contact, one keeper a night at a single site, or a handover between sites (the Deep Space Network). Which applies at Kunlun depends on whether the relay is one node of several | C (K15 row 25: C; K16 row 22: C, cond. on K16 REQ-6) | K15 row 25 (R1 L232–L236; R2 L237, L238, L240); K16 row 22 (R1 L198; R2 L160, L188, L192) | row 10 SUPPORTS, ADDS a crew (K15); row 18 and spine RF-13 SUPPORT (K15) / NARROW to a conditional (K16); spine REQ-9, Q-6 ADD forms (K16); row 43 NARROWS (K15) |
| 38 ★ | **A kept record does not show its own loss**: a ~7% yearly decline inside an interval that could not confirm it (Queimada Grande); conventions numbered by those held, so missed years show only against the calendar and the keepers misstate them (Stellafane) | C | K15 row 46 (R1 L499; R1 L500 UNVERIFIED, second ground only); K16 row 14 (R1 L19; R2 L24) | rows 54–55 SUPPORT (both); row 17 SUPPORTS (K16); named axis SUPPORTS (K16) |
| 39 | A place whose time is its own must keep it and translate it at every contact; the sunset anchor cannot run at Kunlun | C; parts UNVERIFIED | K15 row 11 (R1 L78; R2 L68) | row 10 SUPPORTS, ADDS a translation cost; row 4 NARROWS; spine RF-13 ADDS |
| 40 | Per-person warmth by named labor does not transfer; what transfers is the contrast: invisibility is the form the cost takes at Kunlun, not a law | C; label split settled (K15 Q-6) | K15 row 19 (R1 L142, L168–L170) | row 8 NARROWS; row 43 NARROWS; row 10, spine RF-13 ADD |
| 41 | The place where the season's work is done must be made ready first | C | K15 row 31 (R1 L328, L333; R2 L288, L289, L312) | rows 9, 22 SUPPORT, ADD; row 40 SUPPORTS; CF-2 resemblance only |
| 42 | A function kept where no one lives, by automation and periodic visits; the relay's cost may be periodic upkeep, not a nightly watch | prov. | K15 row 45 (R1 L491; R2 L415, L425) | row 18, spine RF-13 NARROW (prov.) |
| 43 | A sole keep at one site is backed up elsewhere, and the copy has its own upkeep | C; placement split (K15 Q-14) | K15 row 47 (R1 L507; R2 L415, L424) | row 13 SUPPORTS; row 17 ADDS a question |
| 44 | Keeping the dark: the site's own activity is the cost; the rules are Phase 7's, only the cost is written | C; step (3) inference | K16 row 11 (R1 L93, L102, L106, L108, L118) | row 2's (3) NARROWS; CF-2 ADDS; rows 26, 39 ADD |
| 45 | The making-and-mending season falls in the light months, inverted from the pick | offered, not adopted (K16 Q-3) | K16 row 12 (R1 L56, L58; R2 L33–34) | CF-2 ADDS; rows 9, 12 NARROW |
| 46 | An observers' calendar keyed to the moon, beside the clock | cand.; Kunlun steps inference | K16 row 13 (R1 L56, L59; R2 L33) | row 10 ADDS a cand.; row 57 left standing |
| 47 | A station paid for from outside keeps its own reserve and rehearses losing a node; no rate, size or kind written | C | K16 row 23 (R1 L209; R2 L160, L179, L180, L192, L194, L203) | row 56, row 18 SUPPORT; row 7 SUPPORTS, ADDS; row 8 ADDS; list (c) ADDS |
| 48 | Provision around the clock for those on another clock | prov. | K16 row 24 (R1 L214; R2 L170, L172) | row 8 ADDS; row 10 SUPPORTS |
| 49 | A written list of what may never lapse, and a check-in that makes exposure visible | C; row 12 narrowing an inference | K16 row 26 (R2 L179, L192, L203) | rows 8–9 ADD; row 12 NARROWS (prov. on frame Q-5) |
| 50 | The site's own work interferes with its instruments; at Kunlun separation would be inside the city or by season | C | K16 row 27 (R2 L183) | row 39 ADDS; row 49 ADDS a reason a layout matters |
| 51 | Teaching the practice to every newcomer, and keeping it small: continuity of the practice beside continuity of the record | C; step (3) inference | K16 row 35 (R1 L320, L345, L346, L376; R2 L290) | row 17 ADDS; row 40 SUPPORTS; row 35 ADDS a G7 ground; row 21's (3) NARROWS |

**Does not apply (STANDING COST):** K15 row 13 (holding the closure to humans: Kunlun's is held by physics at no running cost; R1 L50,
L66–L69; R2 L37, L67); K15 row 32 (the sleepless core: CONTRADICTS row 8; R2 L287, L288; R1 L336 UNVERIFIED).

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 52 ★ | **Keeping a time other than the shared one is unforbidden; the one out of step pays alone, and it reads as her own choice or as the job**: in Bali the one out of step is reminded, not fined, and other calendars adapt inside the stop; at the lab teams kept another day's clock, rested when the city worked, and were sent home to sleep. At Kunlun the cost is rest (recharge) taken alone, outside the shared night; the human fatigue limit does not transfer | C | K15 row 26 (R2 L212, L219–L221, L239, L243, L244); K16 row 28 (R1 L214; R2 L176, L219) | row 10's (3), spine RF-13 SUPPORT (both) and ADD (K15); rows 27, 41, 42, list (a) ADD |
| 53 ★ | **The hardest stillness is optional, chosen and honored, and its cost reads as the chooser's own**: the hermits at Athos's harshest edge (vocation); optional night sitting and going without rest (devotion; dropouts read as personal failure); the turret brings the eye indoors, so standing still outside becomes the watch the work does not require | K15 row 14: C, prov. on frame Q-5; K15 row 33: prov., split (K15 Q-10); K16 row 15: cond. on K16 REQ-3, prov. on frame Q-5 | K15 row 14 (R2 L22–L24, L66; R1 L77); K15 row 33 (R1 L314, L329, L336; R2 L287, L288); K16 row 15 (R1 L42, L98; R2 L89) | row 12, CF-3 SUPPORT (all) and NARROW (K15 row 14: which reading holds, choice or honored hardship; K16 row 15: the shadow attaches to the unrequired watch); row 8 NARROWS (K15 row 33: forgoing rest costs charge); list (a) ADDS |
| 54 ★ | **Residents' unforbidden activity near the instruments, whose cost lands on the record, not on the one who acts**: a quiet kept by request (Chartreuse); open edge use the plan calls a considerable impact (Queimada Grande); moving and lighting near the instruments in the observing season, discouraged, not banned (Stellafane). CF-3's second object: the moving resident makes the still instruments pay | K15 rows 20, 48: held (K15 Q-7); K16 row 16: prov., held uncounted until Step 3 (K16 Q-2) | K15 row 20 (R1 L161, L171; R2 L138, L163); K15 row 48 (R1 L516; R2 L415, L416); K16 row 16 (R1 L93, L102, L106) | row 27: cand. only (K15) / ADDS (K16); CF-3 ADDS the second object (K16); CF-2 ADDS (K16) |
| 55 | Waiting for a window on a shared link: a user outside the priority is served at the margin and pays in waiting | cond. on K16 REQ-6 | K16 row 29 (R1 L196) | rows 41, 31's form SUPPORT; list (a) ADDS |
| 56 | At a site built for the work, life outside the work is permitted and barely provided; at Kunlun the unprovided part is a large share of a resident's life (43.6% free, `DR-147` item 1) | C; step (3) inference | K16 row 37 (R1 L352; R2 L301, L302) | rows 19, 41 SUPPORT; row 48 SUPPORTS the silence as a shape |

**Does not apply (GRUDGING TOLERANCE):** K15 row 38 (Surtsey's tolerated acts: a human cannot pass close; sanitation rules would not
follow); K16 row 36 (the secrecy tolerances: no admitted line makes Kunlun's work secret; its closure is a safety measure, `DR-148` item 3).
K16 row 34's tolerance reading is noted at row 34 above, not counted here. **K16 rows 17 and 30** (the convention as a gathering of visitors;
light-time delay, Family Days and clubs) are "does not apply" rows written with no quadrant.

**Counts.** STRENGTH 18 entries (18 unit rows; no merge) + 1 held · DEFICIT 16 entries (19 unit rows; 2 merged) · STANDING COST 17 entries
(21 unit rows; 4 merged) · GRUDGING TOLERANCE 5 entries (10 unit rows, 2 of them held; 3 merged). **Merged across units: 9** (rows 19, 20,
35, 36, 37, 38, 52, 53, 54). Does not apply: 1 · 1 · 2 · 2 by quadrant, plus K16 rows 17 and 30 with no quadrant.

## Convergence across the group

*Two or more places doing the same thing for the same reason. Connection checked only from what the unit files record (`DR-141` item 3;
entry 1 L2620); a shared root counts once. Rows 57–63 are this synthesis's own cross-unit checks, offered to Stage B2, never adopted.*

| # | Practice | Places, with unit rows | Same reason? | Connection, and how counted |
|--:|---|---|---|---|
| 57 | **Formation inside the practicing body, by a living practitioner, not by a school** | Athos's elders and testing period (K15 rows 9, 63; R1 L39; R2 L24); Rohatsu's text read inside a teacher's practice (K15 row 29); Stellafane class, lab apprenticeship, Skunk Works rotation (K16 rows 40, 49) | Yes: the practice passes by doing beside someone who already practices (K16 row 40 calls its own set "partly the same reason") | K15's two are different traditions with no line linking them (K15 row 53 counts them as two roots); K16's three are held **once, NOT SETTLED** (personnel links, K16 RF-13). No line links K15's set to K16's. **Counted three times** (Athos; Rohatsu; K16's cluster once). Bears on rows 21, 25, 59, 61 |
| 58 | **A written text or rule does not carry the practice alone** | Rohatsu (K15 row 29); Skunk Works copy run from the rules (K16 row 33) | Yes: the practice lives in its practitioners | No connection in either file. **Counted twice.** The lab's rules-after-loss (K16 row 21) supports it on a different claim and is not added. Limit: K16 RF-10 (a testable craft can be relearned from print; K16 row 5) |
| 59 | **Upkeep of instruments at a hard site as repeated, named work** | Stellafane workdays and the lab's maintenance center (K16 row 41, counted twice there); Surtsey's yearly trip for hut, weather station and boreholes and the lighthouse's maintenance visits (K15 row 64; R1 L406, L433; R2 L425) | Yes: exposed instruments degrade and their care regenerates. Athos's 04:00 reading is a duty of obedience, a different reason: **not counted** | Surtsey and Queimada Grande share a protected-area root for access only (K15 row 49); counted **once** together, conservatively. **Counted three times** (Stellafane; the lab; the two islands once) |
| 60 | **The site's nearest people and work are the first threat to what it keeps or observes** | Surtsey and Queimada Grande traces (K15 rows 41, 49, counted twice there); Stellafane light and the lab's test gear (K16 row 38, counted twice there) | **No, two reasons:** traces persist in ground that sheds nothing (K15); the instrument needs a quiet medium (K16) | No line links the two sets. **Not merged into one count**; each unit's count stands. Two reasons reaching one Kunlun consequence (row 1's other face; row 2's (3)) is agreement, recorded as such |
| 61 | **A kept record hides its own loss** | Queimada Grande monitoring (K15 row 46); Stellafane's count (K16 row 14) | Alike in kind (the record's own form conceals the gap), not stated alike in the research | No connection. **Candidate only, not counted**, until Stage B2 or Step 3 checks the reasons |
| 62 | **A group keeps a time apart from the surrounding one** | Athos and a Bali village, ritual (K15 row 51, twice); Stellafane's lunar meetings and the lab's other-day teams, work (K16 rows 13, 28) | **No:** ritual reckoning (K15) against the work's object setting the clock (K16) | Not merged. K15's count stands; K16's pair is not a counted convergence in its own file and is not counted here |
| 63 | **The closed or remote place is supplied from outside** | Athos, Chartreuse, Surtsey, Queimada Grande (K15 row 55, twice: two roots); a network complex "funded entirely" from the agency's budget (K16 row 23) | K15: the closed place cannot provide for itself; K16's reason is not stated alike | K15's count stands (twice); K16's case supports row 56 and is **not added** |

**No pick of the group's nine is closed to a category for that category's own safety** (K15 RF-4; K16 RF-9): the closures are religious,
conservation, secrecy, security or membership. A shared result, not a convergence: no G7 shape in this group may be cited for the basis of
Kunlun's ban (`DR-148` item 3 via `DEC-1201`).

**Unit-internal convergences carried, with their counts.**

| Unit row | Practice | Count |
|---|---|---|
| K15 row 49 | Traces of the admitted last; removing them keeps the ground kept | access rule once; traces twice |
| K15 row 50 | A shared stillness needs a named few awake | twice |
| K15 row 51 | A community keeps its own time | twice |
| K15 row 52 | A rule-based closure keeps measured openings | twice (two roots) |
| K15 row 53 | Closure or quiet by request for contemplative stillness | twice (two roots) |
| K15 row 54 | Intensive practice in the hardest season | once (one root) |
| K15 row 55 | Supplied from outside through a dependent outer place | twice |
| K15 row 56 | The account or a stand-in at the inhabited edge | candidate only (K15 REQ-7) |
| K15 row 57 | A closure ends in a marked release | two instances; reserved (holidays wait) |
| K15 row 58 | A whole category barred by rule | once (shared root) |
| K15 row 59 | A closure hardened after a breach | weak candidate |
| K16 row 38 | The instrument's medium protected from the site's own activity | twice |
| K16 row 39 | Competence shown in a made object | once, NOT SETTLED |
| K16 row 40 | Formation by doing, outside a university | once, NOT SETTLED |
| K16 row 41 | Upkeep of exposed instruments as named work | twice |
| K16 row 42 | Living kept thin at a site chosen for its work | not counted (causes differ; K16 Q-11) |
| K16 rows 43, 44, 45 | Builder uses what it builds; instrument outside, person inside; writing practice down | not counted (reasons differ, unstated, or conflict) |
| K16 row 46 | A 9/80 schedule | once (shared root); no weight |

## What the group would move in the spine

*Proposals for Stage B2, never a rewrite.*

| # | Spine part | The group's proposal | Agree / conflict (unit rows) |
|--:|---|---|---|
| 64 | **(a) Grudging tolerance** (rows 27, 42; CF-3) | Move row 27 from silent to populated: rows 52 and 53 above (merged), 55, 56, and row 54 held; row 34 if read as a tolerance. Row 42's "thinnest" is a recount for B2 | **Agree** (K15 row 60; K16 rows 47, 79; K16 Q-12). Complementary narrowings of CF-3: which reading holds, choice or honored hardship (K15 row 14), and where the shadow attaches, the unrequired watch (K16 rows 15, 58) |
| 65 | **(b) CF-4 and row 13** | Held: nothing written until §22 is read at its source (`DR-147` item 1). Six real forms side by side: custom layered into law, a yearly joint appeal, a self-assigned outward few (K15 rows 16, 61); a cancellable contract, a small group on trust and liaison, a volunteer institution that lapsed and was revived from outside (K16 rows 20, 52; K16 RF-6). "Mandated" need not mean "ordered from above" (K15); the question becomes who orders and who can withdraw (K16) | **Agree** on holding (K15 rows 61, 75; K16 rows 52, 80). No conflict; K16 adds withdrawal from above beside lapse from within |
| 66 | **(c) Row 56, the supply's address** | "In the parent" stays, supported; neither unit names a supplier; row 44 stays a silence. Forms added: a single lifeline with a seasonal repair window (K15 row 36); a closed place keeping its supply distributed (K15 row 62); a local reserve kept on site (K16 row 23) | **Agree** (K15 rows 62, 69; K16 rows 53, 64) |
| 67 | **(d) Rows 21, 25, 59, 61** | Row 21 stands, supported with mechanisms (row 20 above). Row 25: the remedy is not a school (both). Row 59's "nowhere at all" for the handed-down form stands; its capacity half gets candidates for Step 3.6. Row 61 stays diffuse and provisional. Row 21's (3) narrowed, by inference on frame RF-4 (reserved): at the height the founding generation can be the elders it lacked | **Agree** on rows 21, 25, 59's address and 61's address (K15 row 63; K16 rows 49, 50). **Differ:** K15 NARROWS row 61 (an absence a real closed community held as a value, K15 row 63) where K16 leaves it standing on firmer ground; **on row 59's capacity half K15 narrows it** (the record needs a reader who practices, K15 row 29) **and K16 feeds it** (a craft relearned from print with kits and books, K16 row 5). Both sides kept; the both-are-true reading for B2 is at Q-6 below |
| 68 | **(e) Rows 9 and 26; spine Q-9** | Instrument upkeep is named, visible and scheduled in every real case read (row 35 above); row 8's distributed warmth is a different object. On spine Q-9 both lean toward a standing cost (permits, results delivered free; a revocable contract) and neither settles it, since the note's own picks are outside this group | **Agree** (K15 row 64; K16 rows 51, 54; K16 Q-13) |
| 69 | **(f) The shape** (rows 51–52) | Both labels stand: W untouched (G7 is not in W); F stays cost-dominant, with standing costs added fastest; grudging tolerance thickens. K15 adds a divergence the canon lacks: the closure to humans costs nothing to enforce, held lethally by physics (K15 row 13; K15 Q-4). The recount is B2's (spine Q-12) | **Agree** (K15 row 65; K16 row 55) |
| 70 | **(g) The shared-root check** | Run inside each unit. G3 restatements count once (K15 row 34 on row 14; K16 row 18). K15's agreements with G2 on keeping count once with row 1 (K15 row 66, split). Personnel links are not practice roots (K16 RF-13). Cross-unit checks: rows 57–63 above | **Agree** (K15 row 66; K16 row 56) |
| 71 | **Rows 24–27** | Row 24: NARROWED by residence (K15 row 40) and ADDED to (K16 rows 4, 5, 6, 19, 31). Row 25: as (d). Row 26: given content (row 35 above; K15 row 37; K16 rows 10–14, 22–27, 35). Row 27: populated, as (a) | **Agree**; no conflict (K15 row 67; K16 rows 47, 48, 51) |
| 72 | **The named axis** (row 64; spine Q-15) | Supported, not reopened: the keepers' own leavings are kept as faithfully as the archive (row 36 above); the turret is the axis in one object; the record outlives the practice; a counted record hides its gaps. Nothing here names a supplier or a payer the axis avoids | **Agree** (K15 row 68; K16 row 63). K15's wider form (the keepers and their warmth are also what the keeping must be kept from) is put to the developer (K15 Q-12) |
| 73 | **The deficit addresses** (rows 56–61) | No address moves; the count is unchanged. Row 56 supported; row 58 supported by divergence (every closure in the group is a rule with openings or has a different reason); row 59's capacity half fed; row 57 left standing; row 60: K15's no-road decision does not carry, K16 untouched | **Agree** (K15 row 69; K16 row 64) |
| 74 | **Row 18, spine RF-13, REQ-9, Q-6** | Row 18 becomes conditional on the relay's form: a waking crew or one keeper a night (row 37 above), interval upkeep (K15 row 45), or a handover to another node (K16 row 22, a relation naming no node) | **Agree** on the conditional (K15 rows 45, 25; K16 rows 22, 60). K15 row 25 SUPPORTS row 18 under the watch form |
| 75 | **Row 8 (warmth and charge)** | Row 8 stands for Kunlun. Its ground narrows: invisibility is a property of the supply's form, not of every distributed warmth cost (K15 row 19; K15 RF-11); a never-lapse list would make it nameable (K16 row 26, inference) | **Differ in emphasis, not in content:** K15 NARROWS row 8's ground; K16 leaves row 8 standing for warmth (K16 row 54) and builds a payer of warmth only at building scale (K16 row 10) |
| 76 | **Row 1's other face, row 11, spine Q-3** | Add the city's own leavings as accumulation that only work removes, on its own object, unsized (row 36 above) | **Agree** (K15 rows 37, 73; K16 rows 25, 62). K15 Q-12 recommends its own provisional standing-cost row |
| 77 | **Row 2's (3), "Using the stillness does not use it up."** | Narrow: the use does not use it up; the city's own light, heat and activity can | **Differ in standing:** K16 writes it as a provisional standing cost on two independent picks (K16 rows 11, 38, 59); K15 holds the same question for Step 3 (K15 rows 20, 22, 48, 78; K15 REQ-5). Both kept; Q-1 below |
| 78 | **CF-2 (the dark: instrument and bill)** | CF-2 stands on Kunlun's own lines. No real practice in the group is timed to the dark | **Differ in direction, not in content:** K15 removes a precedent (K15 rows 30, 71; K15 Q-17); K16 supports and sharpens it: retreat from the cold is not open, the light months as the making season (offered), the observing season disciplines the city's own activity (K16 rows 7, 11, 12, 57) |
| 79 | **CF-3 and row 12** | Sharpened, both provisional on frame Q-5 (see 64) | **Agree** (K15 row 60; K16 row 58) |
| 80 | **Row 10 (the made night)** | Supported from many sides: the stop native and only its timing agreed; named timekeepers; translation at the boundary; a waking crew; a possible second calendar; provision for another clock | **Agree** (K15 rows 11, 21, 25, 27, 28; K16 rows 13, 24, 28) |
| 81 | **Row 14, CF-9, row 32 (direction)** | What the city sends out is the only check on what humans believe of it (K15 row 43); what it sends out needs word back from use (K16 row 34) | **Complementary**, opposite directions on the same edge (K15 rows 18, 43; K16 rows 34, 61) |
| 82 | **Row 55** | Candidate narrowing: loss by taking beside loss by neglect | K15 only (K15 rows 42, 70) |
| 83 | **Rows 19 and 48; `DR-147` item 1** | Neither unit writes 69.8% as Kunlun's free share; K16 uses §22's 43.6% with 69.8% quoted as the national accounting; candidate: the free-time maker | **Agree** (K15 RF-8; K16 rows 6, 66; K16 RF-2) |

## Cautions carried

| # | Kind | What | Unit rows |
|--:|---|---|---|
| 84 | Transcription, not carried | The Athos exclusion of women as a model for the ban (basis religious; Kunlun's is a safety measure, `DR-148` item 3); Athos and Nyepi governance and sanctions; a "day of silence" or winter retreat as a Kunlun festival; the sleepless week; the sunset-counted day; Surtsey's sanitation rules | K15 Cautions (R1 L30, L233, L255) |
| 85 | Transcription, not carried | Stellafane's clubhouse, emblem, dinners, convention, prizes and pins; the lab's peanuts, songs, Halloween, cleanroom suits, Family Days, another planet's day taken literally; Skunk Works secrecy, clearances, layoffs, name, logo, union terms. Only mechanisms are used | K16 rows 67, 68, 69 |
| 86 | Vivid details that do not follow | The liqueur as a product; Surtsey's seed ban beside the seed archive; "the week treated as one day"; a release day as a "return of the sun"; the snakes, fires and shipwreck; every food item; the resort village survey; the host town's rise and fall; a club president's polar years | K15 Cautions; K16 row 70 |
| 87 | Sensitive histories, recorded neutrally, none carried | Athos's exclusion and its contestation, an eviction dispute, tensions over pilgrims; the Chartreuse expulsions; a jailed tourist (name withheld); a forced guard barrier; a 1627 raid; shipwreck survivors and missing crew; demolished homes; snake trafficking; military products; chemical-exposure suits and groundwater contamination; layoffs and fires; historical exclusion of women and of workers by race; secrecy on families; the 1955 shuttle crash. Only row 36 above draws on one (residue persists), as a mechanism, no material named | K15 Cautions; K16 row 71 |
| 88 | UNVERIFIED lines a contribution leans on | Athos lay workers' labor, housing and state money, evacuations (row 21); clock tables and two wall clocks (row 39); hermits' baskets (row 53); Nyepi leavers and the facilities that kept data (rows 24, 52); Rohatsu adverse events (K15 rows 32, 33); the tomato's date (row 36); the reserve office (row 25); the Queimada Grande simulation (row 38, second ground only). K16: **none load-bearing**; UNVERIFIED parts of the groundwater record, the evacuation count and the off-site lighting mitigation are not used | K15 Cautions; K16 row 72 |
| 89 | Figures whose basis is unstated, or in conflict | `DR-147`'s 26.2% and 43.6%: raw national value or Kunlun's own factor not stated (K16 row 75); Athos caps, 300 a month against 300 a year (K15 REQ-3); the Nyepi guard breakdown does not reconcile, written only as "about 113" (K15 row 25); Stellafane's missed years, nine against ten (K16 row 14 uses the conflict itself); a closing year, a headcount, a mirror size, a contractor, a staff count (K16 row 73) | K15 Cautions; K16 rows 73, 75 |
| 90 | Labels and wording corrected at the source | A speaker written by role and years; "without a teacher" not on any line; "robot residents do not eat" removed; restoration not a lesser category; not every named observatory honors a member | K16 rows 74, 76 |
| 91 | WANTED documents | Athos lay-worker studies and the monastery time tables; the Athos charter; the Chartreuse Statutes on guests; the origin of the Rohatsu week; the 2026 joint appeal; the Queimada Grande council and its 1985 decree; a 2021 simulation; a study of the 1903 expulsion; the network's staffing history; a club history and the turret's design reason; two Skunk Works memoirs; an article on amateur makers in defense optics; the lab's design principles; remote test-site oral histories; the club's strategic plan; the lab's newsletter archive | K15 Cautions, K15 REQ-8; K16 row 77, K16 REQ-7 to REQ-9 |
| 92 | Inference marked as inference | K15 rows 8 (3), 22 (2–3), 25 (2), 34 (3), 36's Kunlun step, 37's widening, 46 (2); every **[inference]** step in K16's third-order column | K15 Cautions; K16 G7 tables |

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 93 | **Step 2 amendment** | Stage B2 reads this group profile beside the other five and the spine. | K15 row 77; K16 row 78 |
| 94 | **Step 2 amendment** | The grudging-tolerance candidates (rows 52–56 here) against rows 27 and 42 and CF-3, and the shape recount across all groups. | K15 row 74; K16 row 79 |
| 95 | **Step 2 amendment** | CF-4, row 13 and row 19's free share re-read against §22 at its source; the six real forms placed only after. | K15 row 75; K16 rows 80, 94 |
| 96 | **Step 2 amendment** | The city's own leavings as a standing cost on its own object (row 36 here), with the keeper as the main source of change; whether its wider form touches the axis. | K15 row 73; K16 row 62 |
| 97 | **Step 2 amendment** | Whether "the closure to humans costs nothing to enforce" is a strength or a stated divergence beside row 5. | K15 row 76 |
| 98 | **Step 2 amendment** | Row 21 and CF-5 with the readings on documents and practice; row 2's (3) against the city's own activity. | K16 row 81 |
| 99 | **Step 2 amendment** | Row 18 and spine RF-13 as conditional on the relay's form (row 74 here). | K15 row 74; K16 row 82 |
| 100 | **Step 2 amendment** | The second half of the inverted year (offered only), the observing season's discipline on the city's own activity, and instrument upkeep named while warmth stays invisible. | K16 row 83 |
| 101 | **Step 3** | The relay's form: continuous attention, interval upkeep, one node of several or alone, any structure reachable only through it; real remote stations' backup generation. | K15 row 78; K16 row 86 |
| 102 | **Step 3** | What the city observes; what counts as disturbance (light, heat, exhaust, vibration, radio, traffic) and over what distance; whether any instrument is read from inside; the turret's and the below-runway assembly's design reasons; whether the moon gives a rhythm through the polar night. | K15 row 78; K16 rows 85, 87 |
| 103 | **Step 3** | Whether Hwy 37 has a repair or access season. | K15 row 78 |
| 104 | **Step 3** | Step 3.6, the Unrecognized Instrument: can a practice be relearned from records alone (no case here without a practitioner; one craft from print with kits and books); the elder and small group; formation in the city's own trades; loss by taking through the archive's outflow. | K15 row 79; K16 row 84 |
| 105 | **Step 3** | Connection checks for K15 rows 56 and 59 and for rows 61 and 63 here; find a real closure grounded only in the excluded category's safety. | K15 row 80 |
| 106 | **Phase 2** | A concentrated period fixed by the city's own date; the year divided by light into an observing half and a making-and-repair half; two calendars, if Step 3 confirms the moon. | K15 row 81; K16 row 88 |
| 107 | **Phase 3** | The function done partly in free time (43.6%); the volunteer form; who pays the work party; who orders §22's mandated share and who can withdraw it; word of use coming back. After §22 is read. | K16 row 89 |
| 108 | **Phase 4** | The shared rest as native, only its timing agreed; nobody answering during it; the one out of step; per-person against distributed warmth; the waking crew; translators of the self-kept time; the still watcher's cost read as choice or honor; going without rest; upkeep as a named duty of belonging; the first warmer; provision for another clock; the unprovided free share. | K15 row 82; K16 row 90 |
| 109 | **Phase 5** | Relations only: the outer place as the city's face; every contact crossing a time boundary; supply through a dependent outer place; the account given to humans outside the city; the single lifeline; a night handover to another node, if one exists; the relay's partners; report coming back from where the chambers went; a lapsed practice revived at an outside partner's request. | K15 row 83; K16 row 91 |
| 110 | **Phase 6** | The ledger records the keepers; the extra stillness honored and uncounted; renewal by forming arrivals; a record kept uncontaminated; slow loss inside the record's noise; the stand-in face; making as belonging; standing by the instrument's verdict; the city's practice as its own invention around inherited papers; the founding generation as the first line. | K15 row 84; K16 row 92 |
| 111 | **Phase 7** | The picks' exclusion, access, light and night-movement rules as real-world forms only, kept out of the capability frame (`02` §3.3); who rosters the waking few, keeps the clock, allocates the relay's time and keeps the never-lapse list; the ban stays a safety measure, its legal form after the DCI. | K15 row 85; K16 row 93 |
| 112 | **Phase 10** | *Not for writing in this run.* The pointers on the dead, memorials and the early humans (row 2 here; K15 RF-2, RF-3; K16 RF-5, RF-8) wait for the work `DR-149` places after the DCI is fully complete. **Split kept:** K15 hands them to Phase 10 "or later"; K16 hands them to no phase of this run (Q-11). | K15 row 86; K16 row 95 |

## Questions, consolidated (all PROVISIONAL until the developer rules)

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|---|---|---|---|
| **Q-1** | May the city's own light, heat and activity near its instruments enter the profile before Step 3, and in which quadrant? | K15 Q-7, Q-8; K16 Q-2 | Both, on different objects: keeping the instruments' medium from the city's own activity as a provisional standing cost (K16 rows 11, 38: two independent picks); residents' near-instrument activity (row 54) held and uncounted; the shared rest darkening the sky a Step 3 check only |
| **Q-2** | Should row 18 be held conditional on the relay's form, and may a handover to another node be proposed? | K15 Q-13; K16 Q-7 | Yes: write the waking crew or single keeper, interval upkeep and handover side by side; no staffing pattern; the handover only as a Phase 5 relation, naming no node |
| **Q-3** | Renewal by arrival (K15 row 9) and the text read inside a teacher's practice (K15 row 29): STRENGTH or DEFICIT? | K15 Q-2, Q-9 | DEFICIT, as written: K16 places the same mechanisms under DEFICIT (K16 rows 8, 21, 33), so the group agrees |
| **Q-4** | The remaining quadrant splits: Surtsey's single pipeline; the backup kept elsewhere; the making season in the light months; building for others without seeing it run | K15 Q-11, Q-14; K16 Q-3, Q-10 | As each unit recommends: DEFICIT; STANDING COST; a standing cost's timing, offered only, with the year's division as a reserved finding; DEFICIT, with the tolerance reading noted |
| **Q-5** | How are the group's convergences counted where roots or reasons are uncertain (Athos and Chartreuse; the stand-in face; living kept thin; rows 57–63 here)? | K15 Q-15, Q-16; K16 Q-11 | Shared roots once; candidates not counted until their reasons are checked; differing causes not independent evidence; row 57 counted three times as stated, rows 61–63 not counted |
| **Q-6** | Do records carry a practice? K15 narrows row 59's capacity half (a text needs a practicing reader); K16 feeds it (a craft relearned from print with kits and books). | K16 Q-8, Q-9 (with K15 rows 29, 63) | Keep both and K16's two both-are-true readings (RF-10, RF-11). This reader's proposal for B2, not a finding: K16 RF-10's single property (whether the result is tested objectively) reconciles the two units, since the mirror is judged on a star and the contemplative practice is not; row 61 stays diffuse and provisional; Step 3.6 decides |
| **Q-7** | Which real forms may serve CF-4 when it is re-read against §22? | K16 Q-6 (with K15 rows 16, 61) | Hold all six side by side until §22 is read; if §22's 26.2% is a standing order, the contract form is recorded as not used |
| **Q-8** | Should row 27 move from silent to populated? | K16 Q-12 (with K15 row 60) | Yes, with rows 52, 53, 55, 56; row 54 held; row 34 only if read as a tolerance |
| **Q-9** | May the lab's contract relation settle spine Q-9 (the authority note)? | K16 Q-13 (with K15 row 64) | No: both units lean to a standing cost; settle it from the note's own picks |
| **Q-10** | "The closure to humans costs Kunlun nothing to enforce": strength or divergence; and may the picks' exclusion mechanisms serve as forms for the ban? | K15 Q-4, Q-5 (with K16 RF-9) | A stated divergence beside row 5; the mechanisms only in Phase 7 after the DCI, as forms of mechanism, never of reason |
| **Q-11** | Should the commemoration pointers be handed to any phase of this run? | K16 Q-5 (against K15 row 86's target) | No: hold them as reserved findings for the work `DR-149` places after the DCI; no phase of this run writes a monument, rite, mechanism or layout |
| **Q-12** | Does the removal of the city's own leavings enter the spine as its own standing-cost row, and does its wider form touch the axis? | K15 Q-12 (with K16 row 62) | Its own provisional row, on its own object, unsized; the wider form held for Step 3's physics check; the axis wording kept |
| **Q-13** | Single-unit questions carried unmerged | K15 Q-1, Q-3, Q-6, Q-10, Q-17; K16 Q-1, Q-4 | As each unit recommends: the EXEMPT mark conservatively; the sunset clock a divergence, not a ruling; Chartreuse warmth NARROWS; the sleepless week both, on different objects; CF-2's support from K15 removed; the self-made standard held as a reserved finding; the turret's design fact only |

### Reserved findings, consolidated (not adopted)

| RF | Finding | Unit sources |
|---|---|---|
| **RF-1** | Pointers on the dead and the early humans: their marks on the keeping ground and their burial; meals together on burial days; memorial tributes, named observatories, pins; a retired antenna kept as a monument; a farewell to a silent rover; deaths on a remote work site with no memorial; a network grown from portable stations (for the histories, `DR-16`). None is an answer; the standard is the robots' own (`DR-148` item 2) | K15 RF-2, RF-3, row 86; K16 RF-5, RF-8 |
| **RF-2** | No pick of the group is closed to a category for its safety; no shape here grounds the ban's basis | K15 RF-4; K16 RF-9 |
| **RF-3** | `DR-147` item 1 changes CF-4's premise; no free share of 69.8% is written; a candidate place for the free-time maker | K15 RF-8; K16 RF-2 |
| **RF-4** | Institutions run by disposition lapse; a lapse can be reversed from outside; Kunlun's lapses (nights of record) cannot | K16 RF-6 |
| **RF-5** | Invisible warmth is a form, not a law; the relay and the residents as claimants on one reserve | K15 RF-11; K16 RF-7 |
| **RF-6** | Information at the edge: the closed place's image is made outside it; engineering that leaves needs word back | K15 RF-13; K16 RF-12 |
| **RF-7** | Singles carried: a sunset clock cannot run; no darkness precedent; a marked release; one domain closed for a day; the closure that holds itself; loss by taking; the city's own light and its observing; the self-made ranked above the bought; a practice outlasting its employer; the year divides by light; the two both-are-true readings; personnel links | K15 RF-1, RF-5, RF-6, RF-7, RF-9, RF-10, RF-12; K16 RF-1, RF-3, RF-4, RF-10, RF-11, RF-13 |

### Requests, consolidated

| REQ | Request | Unit sources | Sensitivity |
|---|---|---|---|
| **REQ-1** | §22 at its source: who orders the 26.2%, and raw or adjusted figures | K15 REQ-4; K16 REQ-1 | **High** |
| **REQ-2** | Whether the city's own light, heat, exhaust or traffic affects its instruments, and a layout: how far the warm interior lies, whether any instrument is read from inside | K15 REQ-5; K16 REQ-3 | High for row 12 |
| **REQ-3** | The relay's form: one node of several; any structure reachable only through it | K16 REQ-6 | Moderate |
| **REQ-4** | The WANTED documents (Cautions row 91) | K15 REQ-8; K16 REQ-7, REQ-8, REQ-9 | Low to moderate |
| **REQ-5** | To the orchestrator: the graph hook fired here too and was disregarded under `DR-145` item 2, with `DR-6` | K15 REQ-2; K16 REQ-10 | Low |
| **REQ-6** | Singles carried: Hwy 37's repair season; connection checks; the K-codes; the Athos cap conflict; the moon's rhythm in the polar night; the turret's design reasons; the physiology file on light and cold | K15 REQ-1, REQ-3, REQ-6, REQ-7; K16 REQ-2, REQ-4, REQ-5 | Low to moderate |

## PROOF blocks

*No PROOF line here carries a name the brief forbids, so no EXEMPT line is needed. Entry 2's LLAST and entry 5's LMID are blank lines,
checked with `sed`.*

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
QUOTE: ⭐ **Independent convergence among unconnected inspiration places is evidence; places that share a root count once** (developer ruling `DR-141` item 3, 2026-11-17; stated in full in `00_RUNBOOK.md` Step 3, item 3.4, L2620).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K15.md
LRANGE: 61-455
LINES: 395
L1: ## Claims tested
LMID: - Every food item (the Athos fasts, the Chartreuse fast, Laba congee, solstice porridge, udon before night sitting: R1 L79, L169; R2 L288,
LLAST: ---
QUOTE: Kunlun's boundary against humans is held by physics at no running cost (L91), as the cold keeps the archive for nothing (spine row 1).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K16.md
LRANGE: 67-316
LINES: 250
L1: ## Claims tested
LMID: 
LLAST: ---
QUOTE: The count of three "nowhere at all" addresses is not changed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
