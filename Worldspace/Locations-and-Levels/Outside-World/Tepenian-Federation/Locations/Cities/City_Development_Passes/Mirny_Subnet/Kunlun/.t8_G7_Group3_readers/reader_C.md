# Kunlun · Step 2 amendment · Stage B1 · G7 group 3 (K06, K07, K08) · reader C

## 0 · Reading log
- (started 2026-11-30) Brief read in full. List file read: 7 entries, matching the brief.
- Entry 1 runbook, spans 2540-2568 (29) + 2614-2624 (11) = 40 lines. First "# Step 2 — Build the spine" (2540); middle = 20th = L2559 "> other quarantined them. **Never report a shape..."; last L2624 "it.**". DONE.
- Entry 2 generators file, spans 106-124 (19) + 240-309 (70) + 357-424 (68) + 571-636 (66) = 223. First L106 "# 2. The generator stack"; middle = 112th = L379 "the two are usually different things. A research station's..."; last L636 BLANK (checked with sed). DONE.
- Entry 3 spine, FULL, wc -l 762. Read in three parts (1-260, 261-510, 511-762). First L1 "# Kunlun — ULM Step 2: the spine..."; middle = L381 "conditions their work needs.** On the cost-dominant question..."; last L762 "| SP-24 | **The EXEMPT mark on entry 10's..." DONE.
- Entry 4 K06, span 68-426 = 359 lines, one Read (allow_large, the span exceeds the default size). First L68 "## Claims tested"; middle = 180th = L247 "| 59 | **(a) The grudging-tolerance quadrant** |..."; last L426 "---". DONE. Picks #25, #31, #32, #33, #40, #41; items 1-86; RF-1..13; REQ-1..8; Q-1..20.
- Entry 5 K07, span 64-381 = 318 lines. Too large for one Read even with allow_large; read in TWO consecutive Reads (64-213, 214-381), together exactly the span, nothing outside it (a deviation from "one Read per span", forced by the tool's size limit; noted in Canon opened). First L64 "## Claims tested"; middle = 159th = L222 "## HANDED FORWARD"; last L381 "---". DONE. Picks 34-39; items 1-70, HF-1..15; RF-1..19; REQ-1..6; Q-1..14.
- Entry 6 K08, spans 70-352 (283) + 450-515 (66) = 349 lines. Span 1 too large for one Read; read in TWO consecutive Reads (70-164, 165-352), together exactly the span; span 2 in one Read. First L70 "## Claims tested"; middle = 175th = L244 "---"; last L515 "  rule." DONE. Picks #42-#47; rows 1-114; RF-1..18; REQ-1..7; Q-1..17.
- Entry 7 rulings, span 2095-2121 = 27 lines. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle = 14th = L2108 "| | |"; last L2121 "| **Files** | ...(`DEC-1203` marked answered)...". DONE.
- Positional lines re-checked with `sed -n 'Np'` (entries 1-7). Self-report: on one check (entry 4 L247) the sed output was piped through `cut -c1-80` for display only; nothing below rests on it.
- All 7 entries read. Writing the synthesis.
- Round 2 field repair (DR-117 item 2): the entry 2 PROOF LMID field was "the two are usually different things. A research station's function is research; its standing cost is heat," (that is file L380, a slip of one line); it is now "A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and", re-read with `sed -n '379p'` at file L379 (N = 223, middle = 112th line of the admitted set = L379). Nothing else changed.

## Canon opened

The list file governs; it agrees with the brief on all 7 entries and every span (no disagreement to report).

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED (three Reads, whole file) |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K06.md` | 68–426 (359 lines) | ✅ OPENED, one Read |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K07.md` | 64–381 (318 lines) | ✅ OPENED, **two consecutive Reads** (64–213, 214–381) |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K08.md` | 70–352, 450–515 (349 lines) | ✅ OPENED; span 1 in **two consecutive Reads** (70–164, 165–352), span 2 in one |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED, one Read |

**Deviation, stated:** standing line 2 asks for one Read per span. Entries 5 and 6 (span 1) exceeded the Read tool's size limit even with
the large-read option, so each was read as two back-to-back Reads that together cover exactly the span and nothing outside it. No line
outside any admitted span was read. No other file was opened. The graph hook was disregarded under `DR-145` item 2, with `DR-6`.

**Generators used:** **G7** only (real-world inspiration), the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as
the spine cites it (spine L88: "deferred to Step 3 in the contract; profiled here provisionally"). This piece synthesizes group 3's
Stage A profiles (units K06, K07, K08) under `DR-138` item 2, `DR-144`, `DR-146` and `DEC-1205` (a) with its addendum (PROVISIONAL).
G2, G3, G4, G5 and G8 are cited only as the spine states them.

**How to read the tables.** "K06 row N", "K07 row N", "K08 row N" are the numbered rows of the unit files; the research line (R1/R2) is
given where the unit row gives one. "Spine row N" is the spine's own series. Standing is copied from the unit row: **finding** (no
qualifier in the unit file), **candidate**, **conditional**, **provisional**, **contested**, **held for Step 3.6**, **NOT SETTLED**, **does
not apply**. No candidate is promoted. "Merged" marks a contribution two or more units give for the same mechanism. No group
contribution CONTRADICTS a spine row (K07's one early CONTRADICTS on row 6 was settled as ADDS inside K07).

## Group G7 profile by quadrant

### STRENGTH

| # | Contribution to Kunlun (as the units write it; merged where the same) | Standing | Unit rows (research lines) | Spine rows, and how |
|--:|---|---|---|---|
| 201 | **Merged.** What a real archive must build, buy or heat (a −36 °C freezer and a −20 °C line for ice; −18 °C for seed; a heated plate vault), Kunlun's cold gives as its ordinary state on every monthly mean; storage costs nothing, and the store is visited, not lived in; only reading, cataloging, copies and continuation cost. | finding (K06 row 26 a real-world comparable on monthly means only, daily extremes not admitted) | K06 row 19 (R1 L196, L209), K06 row 26 (R1 L285, L295–297); K07 row 7 (R1 L24, L34, L41–45; R2 L21, L81); K08 row 7 (R1 L20, L29, L49, L80, L82) | Row 1, CF-1, row 37 **SUPPORTS** (all; K06 with a figure); row 14 **ADDS** processing at the source (K06 19); row 17 **NARROWS** to the box record and intake (K07 7); named axis row 64 **NARROWS** "what lies still" to the physical deposit, not its derived copies (K08 7) |
| 202 | **Merged.** A holding set in a keeping medium needs no power and no keeper to stay as placed; in a lean winter what is already kept is untouched by a supply shortage; the keeper's work moves from preserving to choosing what goes in and recording where. | finding | K06 row 32 (R1 L346, L367–368, L380); K07 row 12 (R1 L145–155; R2 L158) | Row 1, CF-1, row 37 **SUPPORTS**; row 55 **SUPPORTS** (K07) |
| 203 | **Merged.** Keeping at the source avoids the cold chain: results go out, material stays; what leaves in the cold is the dearest export, and any human use of what Kunlun keeps passes through that leg. | finding (K08's keeper-carried tables rest on a popular-style source, R1 L464) | K06 row 27 (R2 L276; R1 L297), K06 row 19 third order; K08 row 37 (R1 L461, L464) | CF-9 and row 32 **ADDS** (K06) / **SUPPORTS** (K08); row 58 **SUPPORTS** (K06); row 1 **SUPPORTS** (K08) |
| 204 | **Merged.** The kept record's worth arrives later, to later questions: claims are tested against it; collect before the use is known; the oldest records gain value with age, and Kunlun's oldest are those it did not make. | finding (K07's long-lived-keeper step provisional on frame RF-4, reserved) | K06 row 1 (R1 L26, L33, L54; R2 L25, L60); K07 row 29 (R1 L475–476, L501–502); K08 row 17, first half (R1 L153, L156, L201; R2 L162) | Row 14 **ADDS** questions as well as things to keep (K06); row 13 and CF-4 **SUPPORTS** as a stance, not a mandate (K07); row 20 **SUPPORTS**, row 55 **ADDS** "it appreciates" (K08) |
| 205 | **Merged.** A record or machine can be made to be read and repaired by someone nobody taught: a self-documenting clock, a reading guide on every reel, a record made to a stated standard. | K06: **held for Step 3.6**; K07: **candidate** (no retrieval case, untested); K08: finding | K06 row 37 (R1 L414, L422, L437, L446); K07 row 12, second half (R1 L155; R2 L235); K08 row 17, second half (R1 L153, L156) | Row 59's capacity half and list (d) **ADDS** (all); row 9 **ADDS** a design route (K06); row 21 bears |
| 206 | The air draws instruments others own; residents tend them for absent owners. Counts once with G3. | finding | K06 row 7 (R1 L124; R2 L118) | Row 2 **SUPPORTS**; row 14 **ADDS** "instruments to run" |
| 207 | The layout follows the air: the threat to the instrument air is the city's own works, not the weather. Divergence: the pick's calm threshold (<2 knots) lies below Kunlun's 3–5 m/s mean. | finding (Kunlun's emissions unwritten) | K06 row 8 (R1 L137–142) | Row 2 **SUPPORTS** and **ADDS** |
| 208 | Dry air as an archive strength: a laboratory sited for dryness, seed life lengthened by dry and cold, custody without curation. The dry air is free; a warm drying room is not. | finding, pending Step 3's humidity physics; the seed-life rule's reach below −20 °C not in the research | K07 row 20 (R1 L329, L338, L360), K07 row 24 (R1 L407, L413; R2 L448–450) | Row 6 **ADDS** its first consequence, a strength face on the archive (K07 Q-8); row 1, row 2, axis **SUPPORTS** |
| 209 | The keepers teach their own successors, outside any university setting. | finding | K07 row 25 (R2 L462; R1 L331) | Row 25 **SUPPORTS**; row 59's capacity half and list (d) **ADDS**; row 61 **NARROWS** (reopened, K07 Q-10) |
| 210 | A keeping rule held by the keepers themselves, with no one outside to enforce it, held under the hardest shortfall. Never a heritage; the mechanism only. | finding as a mechanism; whether Kunlun's keeping is unordered **NOT SETTLED** (§22) | K07 row 16 (R1 L209, L213, L224, L235, L266, L270, L273; R2 L287) | CF-4 and list (b) **SUPPORTS** as mechanism only; row 47 **NARROWS** (the author can be the keepers' own rules); row 1 **SUPPORTS** |
| 211 | The still air gives in the open what a windy observing site had to dig for; instruments need no shelter, so their watchers stand in the cold. | finding (divergence) | K08 row 24 (R1 L263, L300) | Row 2 **SUPPORTS** (once with G3); CF-3 **SUPPORTS** |
| 212 | Precision from a large fixed instrument; whether old ice carries one is a Step 3 question. | finding (counts once with G3) | K08 row 39 (R1 L447–448, L461) | Rows 2, 14 **SUPPORTS** |
| 213 | A lost practice was rebuilt by about ten years of reconstruction, for the care of old things. | **NOT SETTLED** whether it rested on records alone | K08 row 40 (R1 L473; R2 L421) | Row 59's capacity half **ADDS** a real case |
| 214 | A continuous watch held for centuries by an outside duty with a penalty: the kind of enforcer reading F lacks. Structure only; its law waits for the DCI. | finding (contrast) | K08 row 43 (R1 L534, L562, L568; R2 L496) | CF-4 **NARROWS**; row 54 **SUPPORTS** by contrast; row 18 and spine RF-13 **SUPPORTS** |
| 215 | The sky-watching office keeps the public time; the trade that cannot rest with the city keeps its time. A parallel, not an answer. | candidate keeper (a parallel) | K08 row 44 (R1 L562; R2 L496–499) | Row 10 **ADDS**; row 18 / spine RF-13 **ADDS**; row 4 **SUPPORTS** by divergence |
| 216 | The ice keeps abandoned infrastructure usable (a drill casing intact after three decades). Physics, not provenance. | **candidate** | K06 row 20 (R1 L203–204, L244) | Rows 20, 22 **SUPPORTS**; CF-1 **ADDS** (it may have kept the inheritance) |
| 217 | Watching the sky and keeping a deep-time record began as one inquiry. | **candidate**; not adopted (K06 RF-1) | K06 row 2 (R1 L31; the book UNVERIFIED) | Row 13's split **ADDS** a candidate reading |

*Does not apply (STRENGTH):* none in any unit.

### DEFICIT

| # | Contribution | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 218 | **Merged.** What the cold keeps grows faster than what is cataloged or read: capture outruns reduction, the uncataloged share grows by default, and the cold removes the urgency to read. The characteristic keeping failure is the missing or unread entry, not decay. | finding | K06 row 3 (R2 L27, L60; R1 L53; R1 L40 UNVERIFIED, not needed); K08 row 18 (R1 L131, L172, L200–205) | Row 17 **SUPPORTS** and **NARROWS** (location, not condition) (K06); row 55 and the plain statement **NARROWS**: lost to finding (K06); row 1's other face **ADDS**, no separate deficit (K08); row 40 **SUPPORTS** (K08) |
| 219 | **Merged.** The object survives; its reading may not. A passive record is fixed when written and unproven until read, and can be kept by someone who cannot read it. | finding | K06 row 33 (R1 L369–371; R2 L319, L324); K07 row 13 (R1 L124, L137, L155, L161; R2 L151, L159) | CF-5 and row 21 **SUPPORTS** (both); row 55 **NARROWS** (legibility can be lost) (K06); row 20 and row 14 **NARROWS** (K07); row 59's capacity half **ADDS** (K06) |
| 220 | **Merged.** The practice lives in its carriers: the result (tables, cores) survives, the practice leaves with its practitioners. On the parallel the remedy is a working site with newcomers in it, not a school. | finding (K06 reader C's equipment-descendant reading held for Step 3.6, K06 Q-5) | K06 row 21 (R1 L203, L210–211, L244; R2 L211 UNVERIFIED in detail); K08 row 33 (R1 L358, L364; R2 L334) | Rows 21, 59 **SUPPORTS**; CF-5 **SUPPORTS** (K08); row 25 **NARROWS**, row 61 **NARROWS** (candidate), list (d) **ADDS** (K06) |
| 221 | A sealed store does not look inside and does not renew; with no flora and no growing ground, every accession comes from outside and every renewal leaves the city; of a bank's four functions, the cold gives one ("don't change it"). | K07 row 8 **conditional** on the archive's unwritten terms; rows 21, 26 finding (physical inference from the spine) | K07 rows 8 (R1 L22–24, L47, L65; R2 L81), 21 (R1 L322, L324, L338), 26 (R1 L408, L415, L420, L434; R2 L455) | Row 40 **SUPPORTS** with a mechanism; row 15 **ADDS** a new object; Step 1 row 75 **ADDS** the other side; CF-9 **SUPPORTS**; row 40 and CF-9 **ADDS** precision (row 26) |
| 222 | Living holdings lose stock without their specialists; an inherited living collection may arrive with losses already in it; what cannot be frozen is not kept by cold and would cost warmth. | finding (steps 2–3 inference) | K07 row 17 (R1 L213, L228, L233, L235, L271; R2 L258) | Rows 21, 40, 59 **SUPPORTS**; row 20 **NARROWS**; row 1, CF-1, axis **NARROWS** ("what lies still" = what keeps at rest when frozen); list (d) **ADDS** |
| 223 | The makers' marks are the only trace of their practice, and tidying erases them. | finding (placement split: also GT row 262, two objects, K08 Q-3) | K08 row 9 (R1 L74, SOURCED clause only; R2 L62) | Row 21 and row 59's capacity half **ADDS** |
| 224 | The method fixed to persons: if the founders are still resident at the height, the same keepers hold their reading of the papers across the whole record, and a change of method meets them. | **provisional** risk (on frame RF-4, reserved); hereditary form does not apply | K08 row 45 (R1 L529, L552, L558, L573 UNVERIFIED as phrased, L574; R2 L502) | Row 21 **ADDS**; row 40 **SUPPORTS**; row 59 bears |
| 225 | **Merged.** Supply comes from outside, in windows, and what the closed season uses is laid in before it; a keeping paid by a grant must ask for its shortfall and ends with the grant; one historical district was supplied by order. | K06 row 10 finding; K06 row 34 **candidate** (RF-9); K08 row 26 finding | K06 row 10 (R1 L108, L120–122; R2 L119, L121 UNVERIFIED), K06 row 34 (R1 L354); K08 row 26 (R1 L283, L288, L303; R2 L252) | Rows 7, 15, 38, 56 **SUPPORTS** in kind; row 44 stands; row 15 **NARROWS** by counter-case (K06 34) |
| 226 | The place's own running may spoil the condition its work needs, so it cannot run at full and observe at full in the same air at once. | **conditional** (on what Kunlun's supply emits, unwritten) | K06 row 9 (R1 L138–139; R2 L118) | Row 2 **NARROWS**; CF-2, CF-3 **SUPPORTS**; row 49 **ADDS** a candidate principle |
| 227 | A keeper the cold never forces to choose: no cooling cost forces discarding, so orphan holdings accumulate; space is not free on any admitted line. | finding (narrowed form, K06 Q-9) | K06 row 28 (R2 L268; R1 L295, L308) | Row 1's other face and spine Q-3 **SUPPORTS**; **ADDS** the orphan |
| 228 | A gap in a repetition record is made by a decision, found afterward, and filled only in part from an independent record of the same sky. | finding | K08 row 8 (R1 L20, L79; R2 L62) | Rows 54–55 **SUPPORTS**; row 54's "Recoverable? no" **NARROWS**; CF-4 **NARROWS** (this lapse had an author) |
| 229 | A keeping held by one person's favor or patronage ends or fades with that person, and memory later gives the slow lapse an author and a date. Kunlun's keeping has no such holder (divergence); its reason to keep, the air, cannot leave. | finding (divergence); the salvage half does not apply | K08 rows 27 (R1 L288; R2 L248), 34 (R1 L358, L381, L392), 41 (R1 L442–444, L464, L477–478; R2 L407) | Rows 47, 54, 55 **SUPPORTS**; CF-4 **NARROWS**; the shadow **ADDS** (row 41); row 2 **SUPPORTS** |
| 230 | A site that lacked its record's inputs made them at home, and the plant crossed into upkeep; on Kunlun's lines no such crossing is written. | finding | K08 row 25 (R1 L270–273, L301) | Row 15 **SUPPORTS** and **NARROWS** |
| 231 | Membership across a gap: friction attaches to a link; Kunlun's subnet tie has no link, so it goes slack without a voice. | divergence note only | K08 row 28 (R2 L234, L236, L247, L267) | Rows 29, 60 **SUPPORTS** by divergence; spine row 65 **NARROWS** |
| 232 | A clock driven by the day–night swing and reset by the sun gets neither for most of Kunlun's year; Kunlun's night can be checked against the sky only on the ~101 days with both edges. | **does not apply here**; contribution by divergence | K06 row 38 (R1 L422) | Row 4 **SUPPORTS**; row 10 **SUPPORTS** by contrast; row 57 **SUPPORTS** |

*Does not apply (DEFICIT):* K06 row 38 (written above as divergence); K07 row 30 (a cryogenic or cell store; Kunlun's as written is seed,
kept by ambient cold; conditional only); K07 row 26's hazard deficits (tornado, flood, dam); K08 row 27's personal-holding failure (absent);
K08 row 34's salvage half; K08 row 45's hereditary transmission.

### STANDING COST

| # | Contribution | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 233 | **Merged.** Keeping instruments and archives in a hard place is a **named, visible trade held by a few**, often for decades, with its credit easily lost: technicians running others' instruments, a three-person crew, building caretakers and custody by a handful, one engineer over 24 years. | finding | K06 rows 12 (R1 L124; R2 L118–119), 29 (R1 L290, L298, L309, L317; R2 L275); K07 rows 9 (R1 L39, L45, L64; R2 L30, L47), 27 (R1 L407, L415, L420–421; R2 L455); K08 row 11 (R2 L35) | List (e) **ADDS** (all); rows 9, 17 **SUPPORTS** (K06 12); row 55 **SUPPORTS** (K06 29; K07 27); row 22 **SUPPORTS** (K07 9); row 9 **NARROWS** toward a named trade (K08 11) |
| 234 | **Merged.** Cataloging and reading regenerate, come in pulses around new material and episodes of funding, and grow with the archive, not the sky; a catalog backlog is recoverable later while the cold holds the object. | finding | K06 rows 4 (R1 L53–54, L63; R2 L61 UNVERIFIED), 29; K08 row 10 (R1 L35–40, L49–50, L71, L74–75) | Row 17 **SUPPORTS**, **NARROWS** (episodic) (K06) and **ADDS** (reading as its own cost; the catalog of the catalog) (K08); row 54's recoverability **NARROWS** (K06 4); list (e) **ADDS**; row 59's capacity half **ADDS** (K08) |
| 235 | Knowing a seed still lives costs warmth: testing warms the seed to native conditions, on a fixed cycle; the catalog carries provenance and terms. | finding (steps 2–3 inference) | K07 row 22 (R1 L323, L331, L338; R2 L345) | Row 17 **NARROWS**; CF-1 **SUPPORTS** on a new object; list (e) **ADDS**; CF-2's third order and row 55 **SUPPORTS**; axis **NARROWS** (K07 RF-10) |
| 236 | **Merged.** Keeping the record legible is a recurring cost: re-reading by keepers who still understand it, and keeping the record of how the record was made. | finding (K06's next step reserved, `DR-149`) | K06 row 35 (R1 L370, L375; R2 L323–324, L364); K08 row 10 (the process record, R1 L74–75) | Row 17 **ADDS** a second continuity cost; CF-1 **SUPPORTS**; list (e) **ADDS** |
| 237 | A passive store still needs deliberate inspection to know it is keeping; inherited structures lose the knowledge of themselves. | finding (the pick's fungus not assumed to carry, K07 RF-4) | K07 row 14 (R1 L153; R2 L150, L161) | Row 22 **SUPPORTS**; row 21 **ADDS** (the seam reaches buildings); row 17 **NARROWS**; row 55 **SUPPORTS** |
| 238 | **Merged.** At Kunlun the store's one hazard is the keepers' own warmth, so the archive is the one place where bringing warmth harms what is kept; store and warm work stand apart. | K07 row 9 finding with an inference third order; K06 row 26's step is an inference, **not adopted** (K06 RF-8) | K07 row 9 (R1 L39, L45, L64; R2 L30, L47); K06 row 26, third order | CF-1 **ADDS** a third object; row 22, row 17 **SUPPORTS** |
| 239 | Where warmth is scarce it gathers the watch, the one line out and rest into one room; holdings and keepers live at different temperatures. | candidate for Phase 4, **not a layout** | K07 row 18 (R1 L224–225, L233, L271; R2 L261, L276) | Row 8, CF-1 **SUPPORTS**; row 49 a pointer only |
| 240 | **Merged.** In a shortfall the keeping and record work thins first, by lapse, while the visible work and the institution go on (record projects on "life support"; posts cut; the winter watch down to four). Counter-case: keepers who did not cut it (K07 row 19). | finding (as an outcome) | K06 row 39 (R1 L425, L438, L442; R2 L399, L401); K07 row 22 (R2 L345); K08 row 46 (R1 L557, L559; R2 L496) | Row 55, row 54 **SUPPORTS** (K06); CF-2's third order **SUPPORTS** (K07, K08); CF-4 **ADDS** the question (K06); row 12, CF-3 **SUPPORTS** (K08) |
| 241 | A record of the place's own disturbance is kept beside the science. | finding | K06 row 11 (R1 L139–140) | Row 17 **ADDS**; row 1, spine RF-7 **SUPPORTS** |
| 242 | The heavy line is a ground line, even where aircraft exist. | finding (partly UNVERIFIED) | K06 row 13 (R1 L108, L121, L122; R2 L121) | Row 30 **SUPPORTS** on its admitted ground; row 56, list (c) **SUPPORTS** |
| 243 | Where drift exists, clearing is a named, metered cost; it does not size Kunlun's. | finding (in kind) | K06 row 14 (R1 L115, L120) | Row 11 **SUPPORTS** in kind |
| 244 | A rotation can make a distributed cost visible day by day. | candidate mechanism (one root across two picks, once) | K06 rows 15 (R1 L143, L152), 22 (R1 L238; R2 L205) | Row 43 **ADDS** a candidate; row 8 the opposite case |
| 245 | Removal is deliberate work, and nothing left on Kunlun's surface hides itself. | finding | K06 row 23 (R1 L123, L231, L239; R2 L200) | Row 1's other face **SUPPORTS** and **ADDS** (the city's own leavings); row 11, spine RF-7 **SUPPORTS** |
| 246 | The week is made by agreement and kept by a recurring shared marker; structure only, the marker's form waits. | finding (structure; K06 Q-6) | K06 row 24 (R1 L219; R2 L203 UNVERIFIED snippet) | Row 10 **SUPPORTS** and **ADDS**; row 4 **SUPPORTS** |
| 247 | The community of keepers must itself be renewed, gathered again and again. | finding (mechanism only) | K06 row 40 (R1 L431, L446; R2 L400, dues UNVERIFIED) | Row 40 **ADDS** |
| 248 | The next keepers are formed inside the observing institution, at a recurring cost (two picks, one root, counted once). | finding | K08 rows 35 (R1 L371, L376, L391), 38 (R1 L391, L441, L450–451, L455) | List (d) **ADDS**; row 25 **NARROWS**; rows 59, 61 **ADDS** |
| 249 | A commitment owed outward holds work where no order does, and its holding starves renewal. No admitted line makes Kunlun's record a share of a joint program. | finding as a form; for Kunlun **NOT SETTLED** (`DR-147` item 1) | K08 row 20 (R1 L193, L196, L199; R2 L165) | CF-4 **ADDS** / **NARROWS**; row 54's "what enforces it" **NARROWS**; CF-5 **SUPPORTS** |
| 250 | Keepers calibrated like instruments: each keeper's error is measured and carried in the record. | finding (step 3 on frame RF-4, reserved) | K08 row 21 (R1 L171; R2 L122, L134–135) | Rows 9, 17 **ADDS**; row 14(3) **SUPPORTS** by divergence |
| 251 | Keeping the dark: a city at its own observing site must keep its own glow off its sky, or stand its instruments apart. | **provisional** | K08 row 22 (R2 L124, L152) | Row 2 **ADDS**; CF-3 **NARROWS**; row 49 bears |
| 252 | Two records kept apart so each checks the other; a silent lapse or error shows as a disagreement, at the price of a doubled keeping. | finding | K08 rows 29 (R1 L279), 47 (R1 L559, L562) | Row 17 **ADDS**; rows 54–55 **NARROWS** |
| 253 | The sky work is paid for in something else its patron values (an exchange, not a lord's labor). | finding (exchange form) | K08 row 30 (R1 L258, L283, L286; R2 L252) | Row 13 **SUPPORTS** (through K08 row 57) |

*Does not apply (STANDING COST):* K07 row 31 (the frozen collection's culture work; its cost type counted under K07 row 22); K07 row 9's
melt failure; K07 row 27's and K06 row 29's refrigeration-plant half (conventional regime); K08 row 30's forced-labor half; K06 row 14 as a
size for Kunlun's clearing.

### GRUDGING TOLERANCE

| # | Contribution | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 254 | Every use spends the holding the cold kept for nothing, and the drawing reads as ordinary research; what nobody claims stays at the keeper's cost. Any rule on who may draw is Phase 7's. | K06 row 5 **candidate** (leans on R1 L40, UNVERIFIED in detail); K06 row 30 candidates on SOURCED lines (one root, K06 conv 55) | K06 rows 5 (R1 L40, L33), 30 (R1 L306, L308; R2 L275) | List (a) **ADDS**; row 1's other face, CF-9 **SUPPORTS** |
| 255 | A keeping nobody orders may be housed at the margin, paid in making do. | **candidate; contested**, narrowed (Kunlun's space unwritten) | K06 row 6 (R1 L21; R2 L25) | Row 31 **SUPPORTS** in shape |
| 256 | Necessity may override the protected air near the instruments, permitted and logged, paid in the record's quality. | **conditional** (on row 226) | K06 row 16 (R1 L138, L140–143) | List (a) **ADDS** |
| 257 | A shared, fixed capacity overdrawn by nobody's ban: a long warm rest in the dark months taken from everyone. | **conditional** (supply unwritten) | K06 row 17 (R1 L143, L152) | Row 8 **ADDS**; list (a) **ADDS** |
| 258 | The tender's own presence disturbs the instrument; structure only, the human-breath form does not transfer. | **conditional; contested** | K06 row 18 (R2 L118; R1 L141) | Row 12, CF-3 **SUPPORTS** in kind |
| 259 | **Merged.** Keeping the continuous work through the shared rest is permitted; its workers pay in absence from the common rhythm and in charge, and it reads as the job or as their own choice. | finding (K06 counted once with spine row 18's object; K06's dinner line rests on one memoir) | K06 row 25 (R1 L210, L219; R2 L189, L192, L203); K08 row 14 (R1 L38) | Row 18 and spine RF-13 **SUPPORTS**; row 12 **SUPPORTS** in kind |
| 260 | **Merged.** Time in the cold is limited only by each worker's own judgment, and the in-person cold watch is the post few take; the cost reads as the post's own hardship. Structure only; never grounds the robot cold reading. | K06 finding (structure); K08 **provisional** | K06 row 31 (R1 L309; R2 L292); K08 row 48 (R1 L557) | Row 12, CF-3 **SUPPORTS** |
| 261 | Keeping beyond what is asked, at the keeper's own cost (at Kunlun, her own warmth and charge in a lean winter), read as devotion. No death of a resident written. | finding (B's narrowing held for Stage B, K07 Q-6) | K07 row 19 (R1 L209–210, L231, L273; R2 L287) | Rows 12, 19, CF-3 **SUPPORTS**; list (a) **ADDS**; CF-2 **NARROWS** (K07 RF-6) |
| 262 | Handling is the only wear on what lies still; a good-faith program's erasure has no author, reads as care, and is found afterward. | finding (on one pick, K08 Q-3) | K08 row 12 (R2 L60, L62) | List (a) **ADDS**; row 1 **ADDS** (authorship of damage); row 21 bears |
| 263 | The maker drops out of the record and the keepers' skill is read as rote; the record keeps the result and sheds the keeper. | finding (two picks, one root, counted once, K08 conv 69) | K08 rows 13 (R1 L39, L76; R2 L35, L62), 23 (R1 L164; R2 L132–133, L139) | Row 42 **ADDS**; row 17 **ADDS** / **NARROWS**; row 47 **SUPPORTS** |
| 264 | The keeping leans on those it does not employ and puts them out first when it tightens; the loss reads as the end of a favor. | **NOT SETTLED** (until §22) | K08 row 15 (R1 L50; R2 L40–42, L63) | Rows 19, 48 **ADDS**; list (a) **ADDS** a candidate |
| 265 | An unattended instrument moves the paid stillness off the keeper; the shadow stays where watching is done in person. | **provisional** | K08 row 16 (R1 L54; R2 L30) | Row 12, CF-3 **NARROWS** |
| 266 | The long series squeezes other work, the forming of new keepers first; the cost reads as dedication. | finding | K08 row 19 (R1 L193, L205; R2 L165) | Row 40 **SUPPORTS**; rows 21, 25, 61, 42 **ADDS** |
| 267 | Residence that follows the work (a resident without work has no place): recorded as a narrowing of row 19 only. | recorded, **not adopted** (K07 RF-1) | K07 row 10 (R1 L50; R2 L37, L40) | Row 19 **NARROWS** |

*Does not apply or silent (GRUDGING TOLERANCE):* K06 rows 36, 41 (does not apply); K06's #25 game nights and destructive-sampling policy
(does not apply); K07 row 11 (not carried); K07 rows 15, 23, 28 (silent); K07 row 32 (not written, split; K07 RF-12); K08 rows 31, 49 (does
not apply: coercions and prohibitions); K08 rows 36, 42 (silent).

**Counts:** STRENGTH 17 · DEFICIT 15 · STANDING COST 21 · GRUDGING TOLERANCE 14 (67 contributions); merged from two or more units: 16
(rows 201–205, 218–220, 225, 233, 234, 236, 238, 240, 259, 260). Restatements of G3's keeping or observing count once with G3 (K06 Q-20,
K07 RF-17, K08 RF-7): rows 201, 204, 206, 211, 212 in part.

### Pointers for the early humans (`DR-147` item 2, `DR-148`, `DR-149`): pointers only

No mechanism, rite, layout or monument is invented; how these robots handle death, and so the post-mortem apparatus and any monument,
waits until after the DCI (`DR-149`). The units' pointers are gathered here unchanged: **K06 rows 42–47** (altitude illness as real-world
texture for the early humans' deaths, corroborating `DR-147` item 2(c) with no number, date or name; a completion moment held as
remembrance; remains moved to a second resting place; a death recorded inside the record; refuse left in the ice assuming permanent burial,
no property of the burial site written from it, K06 Q-14; a grove held as a living monument); **K07 RF-7** (a burial rule for residents only;
a miners' memorial; a staff committee charged with preventing death; a portrait gallery and a named cultivar; the frozen collection's intake
from dead animals does not bear); **K08 rows 50–55** (mourning leave bent around a continuous duty; an office that set burial dates and
sites; burials of keepers and patrons, several UNVERIFIED; human altitude limits and hauled supply at high stations; closures of a place to a
category, the one safety-framed case a social rule later lifted; uncredited keepers re-credited by naming). **CF-7 read as two objects**
(`DR-147` "Consequence", rulings L2101) is supported only as a real comparable (K06 row 42; K08 row 53; K08 RF-11). The ban on human presence
stays a safety measure, not a memorial or a punishment (`DR-148` item 3; K06 row 41; K07 RF-19; K08 row 54).

## Convergence across the group

`DR-141` item 3 (entry 1 L2620): unconnected places, same practice, same reason, count each; a shared root counts once; connection
checked, not assumed. **What I could check:** each unit mapped its own roots; **no unit file records any connection between its picks and
another unit's picks**, except one possible shared funder (row 210). Where I count across units I count on that record only, and mark the
count provisional for Stage B, which sees all six groups.

| # | Practice, and the same reason | Legs (unit rows) | Connection checked | Counted as | Bears on |
|--:|---|---|---|---|---|
| 201 | **The object survives; the means to use it does not survive by itself** (usability lives in people or a living apparatus: a catalog, readers, specialists) | #25 and #40 (K06 conv 50); #35 and #36 (K07 conv 39); #45 (K08 row 33) | Inside units: K06 and K07 each found their pair unconnected. Across units: no link among #25, #40, #35, #36, #45 recorded in any file (#40's partner #41 and #35's site partner #34 are not legs here) | **Five independent legs, provisional** (cross-unit independence rests on the files' silence) | Row 55's plain statement; CF-5; row 21; group rows 218–220, 236–237 |
| 202 | **The site or medium keeps for free what a built store must pay for** (to cut the cost of storage) | #40 with #41 once, #32 (K06 conv 48); #34 with #35 once, #38 (K07 conv 38) | Inside units: as each unit counted. Across: no link recorded between K06's and K07's legs | **Four legs, provisional**. Counter-cases inside the group: #25 and #33 build their keeping (K06), #42 heats its vault (K08 row 7) | Row 1; CF-1; row 37; the named axis; group rows 201–202, 208 |
| 203 | **Records built for a reader without the practice** (readers who share no language or practice with the makers) | #40/#41, one root (K06 conv 57); #35 (K07 row 12) | No link recorded between #40/#41 and #35 | **Two legs, provisional**. #43's stated standard (K08 row 17) served joining contemporaries' records: a different reason, not counted | Row 59's capacity half (Step 3.6); group row 205 |
| 204 | **The craft is formed at the work, not in a school** | K06 conv 49 (#25, #32, #33: two, grouping open); K07 conv 46 (#37, #38, #39, #36: candidate); K08 conv 62 (#42–#47: shared practice) | The practice recurs in all three units, but the reasons differ (K07, K08 say so) or are unstated | **Shared practice, not convergence evidence** across the group; K06's internal "two" stands as K06 counted it | List (d); rows 25, 59, 61; group rows 209, 220, 248 |
| 205 | **The keeping work thins or is cut first in a shortfall, while the institution goes on** | K06 conv 51 (not settled); K07 conv 40 (two, weak); K08 conv 59 (two, outcome) | Reasons not established as the same; each unit calls it an outcome | **An outcome that recurs, not evidence**; counter-case K07 row 19 | Row 55; CF-2 (K07 Q-7); group row 240 |
| 206 | **Duplicate records** | K07 conv 34 (safety, no single store trusted: three); K08 conv 56 (checking, a record cannot check itself: two, provisional on K08 Q-17); K06 RF-6 (twin cores drilled so neither waits: a scheduling reason) | Three different stated reasons | **Not merged**; each unit's count stands for its own reason | Rows 17, 54–55; group row 252 |
| 207 | **Upkeep is paid from above or outside** | K06 rows 10, 13; K07 proposal row 50 (every store paid from above, for the archive only); K08 conv 66 (candidate) | The reason is the readers' reading (K08) | **Candidate only** | Row 56; list (c); group rows 225, 242 |
| 208 | **The keeper's cost read as devotion, choice or the job** | K06 rows 25, 31; K07 conv 45 (candidate); K08 rows 13, 14, 48 | Reasons differ in kind (abstention under famine; vocation under low pay; overwork; a cold post) | **Not counted** (K07 Q-12) | Row 12; CF-3; row 19; group rows 259–261, 263 |
| 209 | **A rhythm kept by agreement where the sky gives none** | K06 conv 54 (not convergence); K07 HF-15 (host-town material, open); K08 conv 65 (candidate) | One root or different reasons in each unit | **Not counted** | Row 10; group rows 215, 246 |
| 210 | **A possible cross-unit root: one national science funder** | K06 RF-13 (funds #31, #33; gave #25 and #41 a grant each; the camps flights in kind); K08 row 72 and row 76 (#42's digitizing) | A shared funder, not a shared practice; whether it is a shared root is open (K06 Q-17) | **No root counted yet** | List (g); spine row 26's note (Q-203) |

**Unit-internal convergences, carried with their counts.** K06: conv 48 (two), 49 (two, grouping open), 50 (two), 51 (not settled), 52
(once), 53 (once), 54 (not convergence), 55 (once), 56 (once), 57 (once), 58 (not convergence). K07: conv 33 (two), 34 (three), 35 (three),
36 (three), 37 (two), 38 (two), 39 (two), 40 (two, weak), 41 (one), 42 (one root), 43 (once), 44 (two), 45 (candidate), 46 (candidate). K08:
conv 56 (two, same reason, a third leg unstated), 57 (two, provisional), 58 (two), 59 (two, an outcome), 60 (candidate), 61 (two), 62
(shared practice), 63 (once), 64 (two; NOT SETTLED whether from records alone), 65 (candidate), 66 (candidate), 67 (NOT SETTLED), 68 (a
prohibition, Phase 7), 69 (once).

## What the group would move in the spine

*A proposal for Stage B, never a rewrite.*

| # | Spine target | The group's proposal | Agree / conflict (unit rows) |
|--:|---|---|---|
| 201 | **(a) Grudging tolerance** | **Thicken it:** G7's row 27 is no longer silent; group rows 254–267 offer candidates. Written entries on sourced lines: 259, 260, 261, 262, 263, 266; the rest candidate, conditional, provisional or NOT SETTLED. | **Agree** it thickens (K06 row 59; K07 row 48; K08 row 70). **Conflict on thinness:** K07 row 48 says "The quadrant stays the thinnest"; K06 row 59 and row 64 say spine row 42 weakens on reading F (stands on W) and the qualifier may no longer hold; K08 row 70 says shared silence row 42 may narrow to G4 alone. Stage B counts under spine Q-12. |
| 202 | **(b) CF-4 and row 13** | **Leave standing until §22 is read at its source** (`DR-147` item 1). The group supplies a reading frame: forms that hold a keeping, each with its failure: a person's favor (fades), a standing provision (delays a lapse), an order with a penalty (holds, renews only from inside), a commitment owed outward (holds, starves renewal), a decision inside the host (a gap), a self-held rule (held under shortfall); and "under authority" in K06's picks meant funded and permitted, not ordered. | **Agree** on deferral (K06 row 60; K07 row 49; K08 row 71). Readings differ in direction, not in kind: K06 row 2 (candidate) would **soften** row 13's split (one inquiry); K08 row 57 (provisional) **supports** it (astronomy carried by what the patron needs); K07 rows 16, 29 support keeping by disposition, against K07's policy-dependence counter-cases (R1 L24, L27; R2 L345). |
| 203 | **(c) Supply address (row 56)** | **Leave "in the parent" standing**, supported in kind; the supplier stays unwritten. | **Agree** (K06 row 61; K07 row 50, for the archive only; K08 row 72). |
| 204 | **(d) Rows 21, 25, 59, 61** | **Narrow row 25:** "no university setting" is not "no teaching"; the practice forms at the work or inside the keeping institution. **Support row 21**, and add later failures on both sides of the seam (group rows 222–224, 266). **Feed row 59's capacity half** for Step 3.6 (group rows 205, 213, 219, 223; K07 row 12; K08 rows 10, 17). | **Agree** on row 25 and row 59 (K06 row 62; K07 row 51; K08 row 73). **Conflict on row 61:** K06 row 62 and K06 Q-18: stays diffuse until Step 3, not withdrawn; K07 row 51 and K07 Q-10: reopen it, the lack may not be a deficit at all for a keeping function; K08 row 73 and K08 Q-9: may move toward an address inside the city's own institution, no kind named. |
| 205 | **(e) Rows 9 and 26** | **Answer the trade question for this group: named, visible, small trades** (group row 233), plus one design route that removes upkeep (row 205, K06 row 37). | **Agree** on the trade (K06 row 63; K07 row 52; K08 row 74). **Conflict on row 26's authority note (spine Q-9):** K06 row 63 and K06 Q-19: a **standing cost** (annual permits, reporting, the funder's approval of exceptions; R1 L123, L139; R2 L206); K08 row 72 and K08 Q-10: a **project relation, not a standing cost** (one weak case, R1 L49–50); K07 row 47 and K07 RF-14: not this unit's to settle, but the authority owns or funds the store and the keeper is exposed to its cuts. All three note their picks are not the official picks 1 and 3. |
| 206 | **(f) The shape (rows 51–52)** | **F stays cost-dominant**; the group adds most to the standing cost; W is untouched (it withholds the picks). Most entries share G3's root and count once. | **Agree** (K06 row 64; K07 row 53; K08 row 75). K06 and K08 add that grudging tolerance becomes less thin; K07 that F leans further cost-dominant. |
| 207 | **(g) The shared-root check** | Each unit's root map stands (K06 preamble and row 65; K07 row 54; K08 row 76). The theme (an archive, ice cores, a sky record) counts once with G3; the mechanisms count by their roots (K06 Q-20; K07 RF-17; K08 RF-7). The one possible cross-unit root is the funder (convergence row 210). | **Agree.** |
| 208 | **Rows 24–27** | **Add, not replace.** Row 24 gains strengths that do not restate G3: free cold below every real storage line (group row 201), the medium that keeps (202), worth that arrives later (204). Row 25: as (d). Row 26: as (e), the authority note unplaced. Row 27: as (a). | **Agree** (K06 row 66; K07 row 47; K08 row 77). |
| 209 | **The named axis (row 64) and its plain statement; row 55** | **The axis sentence stands.** **The plain statement narrows** ("The city's past cannot be lost by neglect; its present record can."): the past cannot be lost *physically* by neglect, but it can be lost to finding and to understanding (K06); the cold slows, not stops, the aging of living holdings, does not reach cryogenic holdings, and knowing a holding's state costs warmth, so the seed archive straddles the axis (K07); "what lies still" is the physical deposit, its copies keep running, handling is the only wear, and kept is not read (K08). K08 row 17 adds that the past appreciates. | **Agree** the sentence stands and the plain statement narrows (K06 row 67; K07 row 55; K08 row 78). No unit offers a new clause; K06's candidate clause stays a question (K06 Q-10). |
| 210 | **Row 54 (the divergence axes)** | "Recoverable? no" narrows to: a catalog backlog is recoverable while the cold holds the object (K06 row 68); a gap in observation is not recoverable by the city's own means, in part only through an independent record of the same sky (K08 row 79). "Who is told: nobody" narrows to "unless the city keeps two records" (K08). "What enforces it" gains an order and an outward commitment (K08). | **Agree in direction** (K06 row 68; K08 row 79); K07 adds collapse, not lapse, only for a cryogenic strand, conditional (K07 RF-11). |
| 211 | **Row 17 ("only the cataloging costs")** | **Narrows:** testing (which costs warmth), inspection, custody, legibility, separation from the keepers' warmth, a disturbance log, keeper calibration and a doubled record all cost (group rows 234–238, 241, 250, 252). | **Agree** (K06 rows 4, 11, 35; K07 row 58; K08 rows 10, 21, 29). |
| 212 | **Row 6 (no moisture)** | Gains its first consequence: a strength face on the archive (dry air lengthens seed life, makes drying cheap); run the both-are-true test on one property, two objects. | K07 row 57, single unit; K08 row 25 corrected at source that row 6 draws no consequence for its own case. No conflict. |
| 213 | **CF-2's third order** | Write that in a lean winter the record **can** be cut without anything breaking; whether it is depends on the keepers. K08 adds a provisional slack season (the light months) for reading, forming and upkeep, if Step 3 confirms observing by light. | **Both sides kept:** K08 row 46 and group row 240 support the thinning; K07 row 19 and K07 RF-6 give keepers who did not cut (K07 Q-7). |
| 214 | **Deficit addresses (rows 56–62)** | Row 56 supported; rows 57, 58, 59 stand (59's capacity half fed); row 60 supported by divergence (K08 row 28); row 61 as (d). **A candidate new deficit:** the archive cannot renew its living holdings on its own site, address outside the city, candidate in the parent, PROVISIONAL; if adopted, the in-the-parent addresses become three and row 62's under-reporting warning covers it (K07 row 56; K07 Q-14: G3's archive strand, counted once). | **Agree** on rows 56–60 (K06 row 69; K08 row 80). The new deficit is K07's alone. |
| 215 | **Row 10 (making a night); rows 19, 47; CF-3** | Row 10: a made week (K06 row 24) and a candidate clock-keeper (K08 row 44), Order questions. Row 19: K07 row 10 narrows (not adopted); K08 row 15 adds a possible content (NOT SETTLED). Row 47: the author can be the keepers' own rules (K07 row 16); a self-owning or ownerless archive held (K07 RF-15; K06 RF-10). CF-3: a second reason the observer stands far out (K08 row 22, provisional) and a narrowing where instruments run unattended (K08 row 16). | No conflict. |
| 216 | **G7 cannot move G2's physics** | Stands; every divergence is stated, not imported. | **Agree** (K06 row 70; K08 row 82). |

## Cautions carried

| # | Kind | Caution | Unit rows |
|--:|---|---|---|
| 201 | Transcription | The picks' communal life is not carried: weekly parties, national-dish nights, a sauna, bets on depth, costume parties, a bar and its bottles, a membership card, token-holder meetings, ceremonies, host-town fairs, festivals, quotas and house rules; an observatory's parties and lawn games. Only mechanisms are offered; dishes, music, dress, drink and celebrations wait for the cultural synthesis and after (`DR-140`). | K06 Cautions; K07 rows 59–60; K08 rows 84, 87 |
| 202 | Transcription | **Kunlun is a city of 148,497, not an observatory, a household, a court or a bureau**; no pick's whole life is carried (K08 row 83, RF-8). The siege in costume (keepers guarding food) is not carried: Kunlun's residents run on electric charge (K07 row 59). Hven as a fief and the bureau as a hereditary state monopoly are not carried; the bureau is structure only, its state is never a cause, heritage or trait (`DR-19`). | K07 row 59; K08 rows 83, 85, 86 |
| 203 | Vivid details that do not follow | Drift burial and marker poles; snow rising ~3 ft a year; polar bears; rain; water limits from melting snow; a stadium and its game nights; the 400,000-volume library; the sextant's underground slit; a mountain vault as an image; the "Robotic" station scenario (unattended instruments, not resident robots); radar crews who never went outside; the signed plate cover (a question); the error figure "just as you do for a machine" (earned only by row 17). | K06 Cautions, RF-3; K07 row 61; K08 rows 87, 88 |
| 204 | Human, not robot | Every line about cold, warmth or the body is about humans or seed; nothing physiological is carried (the vault coordinator warmed by lifting; altitude illness; paired call-and-record work whose human reason may not bind a robot). | K06 row 31 note, K06 Q-11; K07 row 11, RF-3; K08 row 89 |
| 205 | Sensitive histories (as the rounds report them; none carried, no name of the dead) | Indigenous material and land-claim research in the tree-ring collections; a 2005 congressional demand; religious persecution in the salt district; polar bears shot; an abandoned military camp's waste; siege deaths, hunger and the ration system; a founder's death in prison; a miners' memorial; discrimination against beet-working families; an 1878 eviction; wars driving deposits; a wage dispute; labor drafted and land fenced at a high station; recruitment by conquest; a patron killed by his son; executions in a calendar case; a director removed under racial laws; a 2025 demolition of a neighborhood. | K06 Cautions; K07 row 62; K08 row 90 |
| 206 | UNVERIFIED lines a contribution leans on | K06: R1 L40 (row 254's first leg), R1 L121 and R2 L121 (rows 225, 242), R2 L203 (row 246), R1 L241 (RF-6), R2 L211 (row 220), R2 L61 (row 234), R2 L400 (row 247), R1 L346 (RF-10). K07: R2 L25 (row 201's service building), R2 L548 (the levy's scope), R1 L71 (a burial rule, pointer). K08: about 250,000 untouched plates; the logbooks clause (only the sleeves clause used); the one-tenth endowment share; family stagnation as phrased (row 224); the childhood visit (roots); the keeper leaving with the tables (row 203); burials at two sites (pointers). | K06 Cautions; K07 row 63; K08 row 91 |
| 207 | Figures whose basis is unstated, or extended | §22's 26.2% mandated and 43.6% free are quoted from `DR-147`; no admitted line says whether they are raw or adjusted by Kunlun's own factor; 26.2 + 43.6 = 69.8 = 100 − 30.2. The seed-life doubling rule (stated near −20 °C) is not in the research below it; no lifetime computed. Monthly means only; daily extremes not admitted. Headcount and sample figures ten years apart. | K07 REQ-2, rows 64, 67; K08 RF-18; K06 Cautions (Arithmetic), REQ-8 |
| 208 | Speaker and source context | A vocation quote is a host-organization keeper's, not the frozen collection's staff; "Soon, we can just lock up and leave" is a tourism operator's reaction, not about job loss; one search result carried instructions aimed at AI summarizers and was ignored; *Frozen Annals* is one founder's memoir. | K07 rows 66, 68; K06 Cautions (Memoir bias) |
| 209 | Inferences resting on the spine or the frame | Rows resting on CF-2's inference that observing by light needs the polar night (K08 rows 10, 46, 79); on frame RF-4, reserved (K08 rows 21, 32, 45; K07 row 29); on frame Q-5 (K08 rows 16, 48; K06 row 31). Physical inferences not research: the supply spoiling the air (K06 rows 8, 9), the city's warmth as the archive's only warming risk (K06 RF-8), no lubrication suiting cold (K06 row 37), the daily swing in the polar night (K06 RF-11), an unheated store following the seasons (K07 RF-18), fungus at a dry site (K07 RF-4). | K06 Cautions; K07 row 65; K08 row 92 |
| 210 | Conflicts inside the rounds, unresolved | Retrieval times for the film archive; "same coal mine"; the frozen collection's founding year. | K07 row 69 |
| 211 | WANTED documents | Tree-ring loan pages; the station guide and travel policy; the camps' oral histories and diaries; the ice facility's tour presentation and freezer story; the salt-mine niche article; *Heritage Futures* and the vault's plant page; the film foundation's statutes and any independent film test; the seed bank's model agreements; the frozen collection's backup pages; two siege books; a cemetery regulation; works on plate annotations, the sky program's labor, two bureaus' measurers, the endowment passage, the bureau's reforms and statutes, Hven's assistants, the endowment's redirection, the Samarkand letters. Through the developer only. | K06 Cautions, REQ-3, REQ-5; K07 row 70, REQ-6; K08 row 93, REQ-5 |
| 212 | Brief breaches, self-reported | K08 RF-17 (a `grep -c` count and some piped `sed` calls by its readers; nothing rests on them); this reader's one `cut` on a `sed` display (reading log). | K08 RF-17; this file |

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 201 | **Step 2 amendment** | The group's convergences (rows 201–210 above) and each unit's internal counts and root maps, for Stage B's cross-group count; the funder question. | K06 row 71; K07 HF-1; K08 rows 94, 99 |
| 202 | **Step 2 amendment** | The grudging-tolerance candidates and the shape note, counted under spine Q-12 with shared roots once. | K06 row 72; K07 HF-5; K08 row 96 |
| 203 | **Step 2 amendment** | CF-4, row 13, row 19 and row 54 re-read against §22 at its source, with the group's forms of holding a keeping as a reading frame; no form adopted first. | K06 row 73; K07 HF-6; K08 row 95 |
| 204 | **Step 2 amendment** | The plain statement under the named axis and row 55 narrowed (lost to finding and understanding; the straddle; kept is not read); row 54 narrowed; row 17 narrowed. The axis sentence stands. | K06 row 74; K07 HF-2, HF-7; K08 row 96 |
| 205 | **Step 2 amendment** | Row 26 and spine Q-9: the three readings of the authority note, checked against the units that hold official picks 1 and 3. | K06 row 75; K07 RF-14; K08 row 99 |
| 206 | **Step 2 amendment** | Row 25 narrowed; row 61's address (three proposals, row 204 above). | K06 row 74; K07 Q-10; K08 row 97 |
| 207 | **Step 2 amendment** | Row 6's strength face, with the both-are-true test. | K07 HF-3 |
| 208 | **Step 2 amendment** | The candidate deficit "the archive cannot renew its living holdings on its own site", recounting row 62's in-the-parent addresses. | K07 HF-4 |
| 209 | **Step 2 amendment** | Item (e): keeping as a named trade held by few, uncredited; inspection as the catalog's regenerating cost. | K08 row 98; K06 row 63 |
| 210 | **Step 2 amendment** | The early-humans pointers (altitude, hauled supply) beside `DR-147` item 2(c) and CF-7 read as two objects, as corroboration only; the death pointers handed to no in-run target. | K06 row 76; K08 row 100 |
| 211 | **Step 3** | Verify the UNVERIFIED lines contributions lean on; the WANTED documents, through the developer. | K06 row 77; K07 REQ-6; K08 REQ-5 |
| 212 | **Step 3** | Physics: what the city's warmth and charge supply and a resident's presence put into still air, and whether its light spoils its sky; how often the air falls below 2 knots; how far instruments stand from the warm interior; the archive's depth, steadiness and separation from warmth; daily maxima against the −20 °C ice line; the dome's firn; whether any season closes access; whether ice carries a large fixed instrument; whether anything degrades in store in this cold and dryness; absolute humidity and indoor seed drying; seed life far below −20 °C. | K06 row 78; K07 HF-8; K08 rows 103, 106 |
| 213 | **Step 3** | Step 3.6, the Unrecognized Instrument: do Kunlun's inherited records carry their own key, its equipment a self-documentation or part of the practice, its process records the makers' marks; do its keepers teach and write reports; the real cases of rebuilding a practice. | K06 row 79; K07 HF-9; K08 row 104 |
| 214 | **Step 3** | What Kunlun's archive is on its own terms (custody or active bank; depositors, ownership, intake and outflow; where testing and regeneration happen; any cryogenic or unfreezable strand); what Kunlun's records are made on. | K07 HF-10; K08 row 105 |
| 215 | **Step 3** | What Kunlun observes and by what means, and its observing season, before any year split is used; whether another keeper holds a record of the same sky (relation only). | K08 rows 101, 102 |
| 216 | **Step 3** | A real case of supply by seasonal window to a high, cold, still interior site, for the spine's supply research. | K06 row 80 |
| 217 | **Phase 2** | Rhythm, structure only: the made week beside the made night; the sky's turning points; a date kept by agreement against the sky; the observing / reading-and-upkeep year split if Step 3 confirms it. | K06 row 81; K07 HF-15; K08 row 107 |
| 218 | **Phase 3** | Labor, after §22 is read: curation booked project by project; cataloging in pulses; testing's warmth against the residents'; custody, inspection and intake as named trades; keeper calibration; forming practitioners; the winter watch; the outbound cold leg; growth and legibility as the archive's cost. | K06 row 82; K07 HF-11; K08 row 108 |
| 219 | **Phase 4** | Daily life: a few named keepers; working in the keeping cold; warmth gathering the watch and rest; rotation for distributed costs; the continuous worker absent from the shared rest; leavings that stay visible; the record made twice; each keeper's error in the record; the in-person cold watch; the made night's marker, its form open. | K06 row 83; K07 HF-12; K08 row 109 |
| 220 | **Phase 5** | Relations: results go out, material stays; any human use of what is kept passes the outbound leg; the ground line as the heavy line; whether the sky record is shared under a common standard or counted on by others. Nothing about the neighbor on the highway is characterized. | K06 row 84; K08 row 110 |
| 221 | **Phase 6** | Meaning: the record as a court of appeal; worth that arrives later; kept but unfindable or unreadable; the maker absent from what is kept; a cleaning pass that could erase the founding seam; a lapse remembered as an event with an author; devotion without its memorial side. | K06 row 85; K07 HF-13; K08 row 111 |
| 222 | **Phase 7** | Rules kept out of the capability frame: allocation and drawdown; custody and access; protected instrument zones and anti-littering; limits on shared capacity and on time in the cold; rotation; who keeps the clock; the record kept twice; keepers bound to the place; closures framed as safety beside `DR-148`. Law waits for the DCI. | K06 row 86; K07 HF-14; K08 row 112 |

*Not handed to any in-run target:* the pointers on the dead (K06 rows 43–47, K07 RF-7, K08 rows 50–55), gathered for the work after the DCI
(`DR-149`; K08 row 114). Phase 10: none (K08 row 113).

## Questions, consolidated

*Every recommended answer is PROVISIONAL until the developer rules. Every unit question is named once.*

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|--:|---|---|---|
| 201 | May Stage B read CF-4 against §22 with the group's forms of holding a keeping (self-held rule, standing provision, order, outward commitment, a host's decision), and do the coerced forms stay out? | K07 Q-4; K08 Q-2; K08 Q-13 | Yes, as a reading frame only, after §22 is read at its source; adopt no form first. The siege case serves for the self-held rule only; Hven's owed labor stays "does not apply" (needs a lord and a subject population). |
| 202 | Does the plain statement under the named axis narrow, and is any clause added to the axis? | K06 Q-1; K06 Q-10; K07 Q-13 | Narrow the plain statement (lost to finding and to understanding; the seed archive straddles: storage free, viability not); keep the axis sentence; add no clause ("reading spends what keeping saved" stays a question). |
| 203 | Is row 26's authority note a standing cost, a tolerance or a project relation? | K06 Q-19; K08 Q-10 | Hold it unplaced (spine Q-9); record K06's standing-cost reading, K08's project-relation reading and K07's exposure pattern, and settle it against the units holding official picks 1 and 3. |
| 204 | What happens to row 61 (no university setting, diffuse)? | K06 Q-18; K07 Q-10; K08 Q-9 | Not withdrawn; keep it diffuse and provisional; record that for a keeping function the remedy may lie in the work itself; name no address kind until Stage B reads the address axis and Step 3.6 runs. |
| 205 | How are thin or institutional links counted (a shared funder; a reported influence)? | K06 Q-15; K06 Q-17; K08 Q-7 | Count once, conservatively, where a link is recorded (a reported influence); a shared funder is recorded for Stage B and counts as a root only once a practice is shown to descend from it; where no link is recorded, keep the count with its grouping open. |
| 206 | Is a contribution whose theme restates the function G7's or G3's? | K06 Q-20; K07 Q-14 | The theme counts once with G3; G7's own weight is the mechanism, counted by its roots (the candidate archive-renewal deficit goes to G3's archive strand, grounded by the picks). |
| 207 | Do an outcome, an unshared reason or a pick's later state count as convergence evidence? | K06 Q-16; K07 Q-12; K08 Q-1 | A pick's later state is research evidence for a mechanism, weighed as an outcome; a recurring outcome without a shared stated reason is not convergence evidence; devotion stays a candidate. |
| 208 | Do "accuracy" and "preventing falsification" count as one reason? | K08 Q-17 | Yes, at the level "a record cannot check itself", with the variant named; Stage B rules. |
| 209 | Where one case reads two ways, are both written? | K06 Q-2; K08 Q-3; K08 Q-6 | Yes, on different objects: depletion a tolerance, any drawing rule Phase 7's; the erasure a tolerance and the lost route a deficit; the winter watch a standing cost and the in-person post a tolerance. |
| 210 | Do conditional entries resting on an unwritten space or physics fact stand? | K06 Q-3; K06 Q-4; K08 Q-5 | As narrowed or conditional candidates only (structure; no Kunlun form); the city's own light held reserved as a standing cost until Step 3. |
| 211 | The salt-mine archive's rent-free room with growth paid by the project: tolerance or standing cost? | K06 Q-12 | Standing cost. |
| 212 | Is the keepers' cost in the siege case a shadow read as devotion, or did it stop being one once seen? | K07 Q-6 | Write the devotion reading; keep the committee narrowing for Stage B as a candidate only. |
| 213 | Is "the maker drops out of the record" a tolerance or a Phase 6 meaning item? | K08 Q-15 | A tolerance candidate, checked against row 19 (a different object); its meaning side also to Phase 6. |
| 214 | May G7 evidence support row 12's shadow while the robot cold reading stays Proposed? | K06 Q-11 | Yes, for the structure only; it never grounds the robot physiology. |
| 215 | May a real-world comparable figure be stated beside Kunlun's own? | K06 Q-8 | Yes, flatly, on monthly means only. |
| 216 | May a pick's host town or host organization be drawn on? | K07 Q-3 | The institution is the pick; host lines may ground a mechanism only where they bear on its keeping, follow from Kunlun's lines, and count once with the pick. |
| 217 | How is the dead material handled in-run? | K06 Q-14; K07 Q-5; K08 Q-14 | Pointers only, in one reserved list for after the DCI; no property of the burial site; a keeper's cost written only as warmth and charge, with no death of a resident and no commemoration. |
| 218 | May structural rhythm findings enter (a made week, a year split, a candidate clock-keeper)? | K06 Q-6; K08 Q-12; K08 Q-16 | As structure and candidate only; content waits for the cultural synthesis; the year split waits for Step 3; who keeps the clock stays an Order question. |
| 219 | Should row 54's "Recoverable? no" narrow? | K08 Q-11 | Yes: not by the city's own means; in part through an independent record of the same sky (a relation question for Phase 5). |
| 220 | Is CF-2's third order a tendency or a possibility? | K07 Q-7 | A possibility: the record can be cut; whether it is depends on the keepers. |
| 221 | What is Kunlun's archive: sealed custody or an active bank; where are testing and regeneration; any cryogenic strand? | K07 Q-2; K07 Q-9; K07 Q-11 | Hold open until Step 3; write "kept as a catalog"; regeneration outside the city; no cryogenic strand written. |
| 222 | May row 6 read as a strength for the archive? | K07 Q-8 | Yes, on a second object, through the both-are-true test, pending Step 3. |
| 223 | May inherited equipment carrying part of the practice narrow row 21? | K06 Q-5 | Not at Step 2; a lead for Step 3.6. |
| 224 | Are twin checking records a deficit now? | K06 Q-7 | A reserved finding until Step 3. |
| 225 | Is Kunlun's keeping limited by capacity? | K06 Q-9 | The narrower form: the cold puts no pressure to discard; capacity unsettled; the orphan stands. |
| 226 | What G7 evidence may be read onto row 13's split now? | K06 Q-13; K08 Q-8 | The patron-pays convergence as provisional support (two legs); the "ranked below lapses first" reading not now, revisited after §22. |
| 227 | Pick 37's claim label. | K07 Q-1 | The round's own label, with the correction stated. |
| 228 | Is the signed plate cover a custom Kunlun can earn? | K08 Q-4 | Not carried in-run; Phase 4 may test a practice on Kunlun's own terms if it arises. |

### Reserved findings, consolidated (found, not adopted)

| # | Finding | Unit RFs |
|--:|---|---|
| 201 | Pointers on the dead and the early humans' altitude limits (reserved list) | K06 RF-4, RF-12; K07 RF-7; K08 RF-11, RF-16 |
| 202 | Physical inferences for Step 3: calm keeps emissions near; monthly means against storage lines; the city's warmth as the archive's one risk; the clock's daily swing; fungus unlikely at a dry site; doubling rule's reach; a store following the seasons; solar of little help in the dark (UNVERIFIED); the city's light on its sky; things left on the surface stay exposed | K06 RF-2, RF-5, RF-7, RF-8, RF-11; K07 RF-4, RF-8, RF-16, RF-18; K08 RF-12 |
| 203 | The basis of §22's figures; `DR-147` item 1 moving the ground under CF-4 | K08 RF-13, RF-18; K07 REQ-2 (Round 3 finding) |
| 204 | Guards for Stage B: the station's "Robotic" scenario is not resident robots; every body line is human or seed; the unit shares G3's root by selection; scale divergence (an institution against a city) | K06 RF-3; K07 RF-3, RF-17; K08 RF-7, RF-8 |
| 205 | Row 13: one inquiry joining the sky and the deep record | K06 RF-1 |
| 206 | Twin records as a check; a cross-check lineage counted as one leg | K06 RF-6; K08 RF-4 |
| 207 | Row 47: an archive ownerless by law (UNVERIFIED); an archive that owns itself | K06 RF-10; K07 RF-15 |
| 208 | Supply by order; the funder linking this group to the official picks; the authority pattern | K06 RF-9, RF-13; K07 RF-14 |
| 209 | Row 19 and renewal: residence presupposing work; a community renewed only by arrival; owed labor resented; vocation as the keeper's price | K07 RF-1, RF-2, RF-12; K08 RF-2 |
| 210 | Named-axis qualifiers: "what lies still" free only between wakings; two failure modes by store type; copies fail where the deposit does not | K07 RF-10, RF-11; K08 RF-15 |
| 211 | Row 6's first consequence; CF-2's counter-case; one of two archives lowers the alarm | K07 RF-6, RF-9, RF-13 |
| 212 | The record keeps the error; tidying erases the route back; a gap's cost rises with time; the authorless lapse remembered with an author | K07 RF-5; K08 RF-1, RF-3, RF-14 |
| 213 | A closure as a safety measure; two 1953 events one root; a seed archive in a city that eats nothing; inferences on CF-2 and frame RF-4 | K07 RF-19; K08 RF-5, RF-6, RF-9, RF-10 |
| 214 | Brief breaches self-reported | K08 RF-17 |

### Requests, consolidated

| # | Request | Unit REQs | Sensitivity |
|--:|---|---|---|
| 201 | §22 of the industry sheet and `04` §3 at their source, with the basis of the figures | K06 REQ-1; K07 REQ-2; K08 REQ-1 | High |
| 202 | Kunlun's own archive lines (holdings, depositors, ownership, withdrawal, testing, outflow) | K07 REQ-4 | High |
| 203 | The WANTED documents, through the developer | K06 REQ-3, REQ-5; K07 REQ-6; K08 REQ-5 | Moderate |
| 204 | The city's warmth and power supply and what it emits; the robot physiology (presence near instruments; a partner to read and record; lighting) | K06 REQ-4, REQ-6; K08 REQ-3 | Moderate |
| 205 | A physical layout and the archive's depth | K07 REQ-5; K08 REQ-2 | Moderate |
| 206 | What Kunlun observes, by what means, in which season; what its records are made on | K08 REQ-4, REQ-6 | Moderate / low |
| 207 | Daily maxima and warm-season extremes; the dome's firn | K06 REQ-7, REQ-8 | Low to moderate |
| 208 | The contract's G7 row (L250), cited through the spine only | K07 REQ-1 | Low |
| 209 | To the orchestrator: the graph hook, disregarded under `DR-145` item 2 with `DR-6` (also fired in this reading) | K06 REQ-2; K07 REQ-3; K08 REQ-7 | Low |

## PROOF blocks

*No positional line carries a forbidden name, so no EXEMPT line is needed. Entries 5 and 6 were read in consecutive Reads (Canon opened).*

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
QUOTE: The second answer is the stronger one, and it is the shadow.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **The city's past cannot be lost by neglect; its present record can.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K06.md
LRANGE: 68-426
LINES: 359
L1: ## Claims tested
LMID: | 59 | **(a) The grudging-tolerance quadrant** | **Thicken it.** G7 is no longer silent here. New candidates: every use spends the holding (item 30, SOURCED; item 5 leans on UNVERIFIED lines; one root, item 55), whose harm is authorless and falls on readers not yet present (`02` §3.2); a shared capacity overdrawn by nobody's ban (item 17, conditional); necessity near the instruments, logged (item 16, conditional). Entries that **support** an existing one rather than add: the continuous worker absent from the shared hour (item 25, on spine row 18's object, counted once with it); no written limit on time in the cold (item 31, spine row 12); the tender's presence (item 18, contested, Q-4). Contested and narrowed: the keeping housed at the margin (item 6, Q-3). Spine row 42 (grudging tolerance as the thinnest quadrant) weakens on reading F and stands on reading W, which withholds the picks. | items 5, 6, 16, 17, 18, 25, 30, 31; R1 L138–143, L210, L306, L308, L309; R2 L192, L275 | A 43, B (a), C (a) |
LLAST: ---
QUOTE: No mechanism, rite, layout or monument is invented here.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K07.md
LRANGE: 64-381
LINES: 318
L1: ## Claims tested
LMID: ## HANDED FORWARD
LLAST: ---
QUOTE: **Q-13 — Does the seed archive sit on the free side of the named axis, or straddle it?**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K08.md
LRANGE: 70-352,450-515
LINES: 349
L1: ## Claims tested
LMID: ---
LLAST:   rule.
QUOTE: **Recommended answer (PROVISIONAL):** yes, as pointers in a reserved list, never cited as answers in-run (`DR-149`).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).
