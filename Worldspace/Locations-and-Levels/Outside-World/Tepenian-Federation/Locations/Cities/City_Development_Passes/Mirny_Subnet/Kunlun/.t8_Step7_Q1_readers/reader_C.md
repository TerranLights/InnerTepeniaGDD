# T8 Round 1 — Kunlun, Step 7 (QA: the gates), sub-unit Q1 — reader C

*Scope: the Step -1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3. Every item numbered from 201.
No pass file was edited. No web research. The graph tool was not used; its hook fired on every Read and was disregarded under `DR-145`
item 2, with `DR-6`. Status: PROPOSED; nothing here is declared complete.*

## 0 · Reading log

- Brief `T8_brief_07_Step7_Q1.md` read in full.
- List file `.t8_required_07_Step7_Q1.txt` read: 16 entries (matches the brief's count; the brief and the list agree on every path and span).
- `wc -l` (whole files): Step_7.md 39 · .t8_Step7_sweeps.md 986 · Phase_7.md 54 · 02_Spine 762 · 00.1 660 · 00_Frame 770 · 01_Inherited 490 · 02.2 641 · 03_Research 665 · Phase_02 482 · Phase_03 545.
- E1 Step_7.md, whole, 39 lines — first "# Kunlun — Datasheet · Step 7"; middle (20) "| 11 | Plausibility |"; last (39) "Tier C figures, which several gates will check against." DONE.
- E2 QA sheet 1-362 + 364-365 (364 lines) — first "# QA Gates — Full Text"; middle pos 182 = L182 "> protects** rather than how hard"; last L365 blank (checked with sed). DONE.
- E3 runbook 2936-2977 (42 lines) — first "# Step 7 — QA"; middle pos 21 = L2956 "> 2. **Verify by spot-check"; last L2977 blank (sed). DONE.
- E4 `04` 96-422 (327 lines) — first "# Part I — The carried gates"; middle pos 164 = L259 "> faculty that produced the error."; last L422 blank (sed). DONE.
- E5 Phase_7.md 1-20,22-46,48-54 (52 lines; three Reads) — first "# Kunlun — Datasheet · Phase 7 (Order)"; middle pos 26 = L27 "| Why ice core is half, not zero"; last L54 "counterculture derivation,". DONE.
- E6 Extent 603-604,627 (3 lines; two Reads) — first "| City | Subnet | Census I"; middle pos 2 = L604 "|---|"; last L627 "| **Kunlun** | Mirny | 148,497 | 15 | 21". DONE.
- E7 Rulings 1527-1528,1602,1612,2095-2121 (31 lines; four Reads) — first L1527 "| **Developer, verbatim** | **Headcount:**"; middle pos 16 = L2106 "## `DR-148` ·"; last L2121 "| **Files** | ... 17:08. |". DONE. L1527-1528 and L1602 are multi-location rows: read for Kunlun's clauses only.
- E8 Spine 1-23,89,95-500 (430 lines; three Reads) — first "# Kunlun — ULM Step 2: the spine"; middle pos 215 = L285 "  thing that can be cut without anything breaking"; last L500 blank (sed). DONE.
  Notes: rows 1-77; CF-1 to CF-9; status PROPOSED (L10); row 13 uses national 0.0%/69.8% (pre-`DR-147`); row 16 by hand 30.2% x 148,497 = 44,846 OK; day counts 131+133+50+51 = 365 OK; §5 density 9,899.8 / 7,071.3 OK; shape counts W 4·6·5·1 and F 6·7·8·3 recounted from the row lists OK; address count 3+2+1 = 6 OK.
- E9 Contract 1-493 (493 lines; Reads 1-250, 251-493) — first "# Kunlun — ULM Step −1: the input contract"; middle 247 "| G4 | Founding condition |"; last 493 "*The datasheet's fact rows (DS L30–43)". DONE.
  Notes: §5 COVERAGE claim 1-261 walked by hand row by row: continuous, no gap, no overlap. Entry-4 spans: 14 spans, 336 lines, summed by hand OK. G8 1+14+9 = 24 rows OK; 15.09% x 148,497 = 22,408 OK. Status PROPOSED (L12). Past-human items RF-6, Q-5, Q-7 predate `DR-147`.
- E10 Frame 1-578 (578 lines; Reads 1-290, 291-578) — first "# Kunlun — ULM Step 0: the frame"; middle 289 "- every **capability and hazard** finding: altitude"; last 578 "population field) against contract L46, L283, L286;". DONE.
  Notes: declaration block L86-146; G0-1 to G0-48; RF-1 to RF-26; AS-1 to AS-12; DD-1 to DD-15. Hand checks: 123,449+11,777+13,271 = 148,497 OK; DD-14 -647.5/12 = -53.96 OK; RF-23 18.4-7.3 = 11.1 and 20.8-7.3 = 13.5 OK.
- E11 Step 1 1-236 (236 lines; one Read) — first "# Kunlun — ULM Step 1: the audit of what is inherited"; middle 118 "| 40 | The outpost was too remote"; last 236 "Industry source rows behind DS L32–35 (A, B, C).". DONE.
  Notes: Gate 9 first run rows 57-81 recounted: 12 hold, 13 one-sided, 25 total OK. Hand checks: row 17 77.12/15 = 5.14 OK; row 23 3,725+1,596 = 5,321, 0.700, 3.58% OK; row 97 44,809+38,883+64,805 = 148,497 OK, 64,805/103,688 = 62.5% OK; row 98 38,674/148,497 = 26.0% OK.
  Cross-file: Phase_7 DS L22/L25 carry 26.8%/44.6% and a two-thirds 44,072 (35.7%). By hand 37.5% x 71.4% = 26.8 (the old distinctive tier), 37.5% x 69.8% = 26.2 (current); 44,072 = 35.7% x 123,449 (the pre-`DR-68` total). Current two-thirds: 103,688 x 0.5 = 51,844 (34.9%).
- E12 Step 2 amendment 1-476 (476 lines; Reads 1-240, 241-476) — first "# Kunlun — ULM Step 2 amendment (Stage B2)"; middle 238 "| 105 | Light, warmth and radio kept off"; last 476 "| 240 | **After the run** | After the DCI is fully complete". DONE.
  Notes: tally 24+24+28+17+2 = 95 OK; raw 119+103+120+74+2 = 418 OK; labor by hand: 44,809+38,883+64,805 = 148,497; 31,106+7,777+15,553+10,369 = 64,805; 44,809-2,339 = 42,470 = 28.6% of 148,497 OK. The spine is not rewritten (L12).
- E13 Step 3 1-471 (471 lines; Reads 1-240, 241-471) — first "# Kunlun — ULM Step 3: Research, aimed at what Step 2 named"; middle 236 "| 120 | Natural cold used as free storage"; last 471 "B7 HF-1 to HF-5. (C)". DONE.
  Notes: L167 cites `DR-151` "as the brief names it" (not on my list). No per-pick four-way accounting on admitted lines. Radius of a 15 km² disc = sqrt(15/3.1416) = 2.19 km; of 21 km² = 2.59 km.
- E14 Phase 2 1-333 (333 lines; Reads 1-170, 171-333; a single Read was refused for size) — first "# Kunlun — ULM Step 4, Phase 2: composition and arrival"; middle 167 "| 59 | **Guard on rows 50 and 58.**"; last 333 "| 126 | **After the run** | Datasheet corrections:". DONE.
  Notes: hand checks row 43 11,777+13,271 = 25,048 OK; row 52 22,415+8,405+8,405 = 39,225, 26.41% OK; row 53 22,415+100,865+25,217 = 148,497 OK; row 109 0.60 x 103,688 = 62,213 (41.9%), 15,553 (10.5%), 25,922 (17.5%) OK.
- E15 Phase 3 1-397 (397 lines; Reads 1-150, 151-275, 276-397) — first "# Kunlun — ULM Step 4, Phase 3: surface and texture"; middle 199 blank (sed); last 397 "| 181 | **After the run** | Reconcile against the withheld megasheet file". DONE.
  Notes: row 60 18/0.31 = 58 mm and 24.14/0.31 = 78 mm OK; row 137 -63.4 against -38.3 = 25.1 OK; row 69 41.9% OK.
- E16 sweeps, whole, 986 lines (Reads 1-250, 251-500, 501-750, 751-986) — first "# Kunlun — Step 7 mechanical sweeps"; middle 493 "02.1_G7_Unit_Kunlun_K10.md:49:generator"; last 986 "```" (sed). DONE.
  Notes: station-builder hits in my files counted by hand, 42 of 277 lines (list in Gate C). Known denials at spine L169-170 and Step 1 L98 are NOT in the hit list.
- Sheet-validation openings (brief §3, cited lines only): `04` L84-92 (the governing test) and L5-8 (the LAW 0 line), one Read each; `04` L423 (the sheet's L5 claim that Part III begins there), one Read. The runbook's L2941-2944, which sheet L361 cites, lie inside entry 3's span and were already read.
- Positional checks: `sed -n` on each listed file at its admitted positional lines (first, middle, last), inside the spans only. No other command.
- MANIFEST: 16 of 16 entries read.

## Canon opened

| # | Entry | File | Span | Status |
|--:|--:|---|---|---|
| 201 | 1 | `…/Kunlun/Datasheets/Step_7.md` | FULL, 1–39 | ✅ OPENED first (DRAFT, Tier U index; citation-only) |
| 202 | 2 | `Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md` | 1–362, 364–365 | ✅ OPENED, one Read per span; validated (rows 219–230) |
| 203 | 3 | `00_RUNBOOK.md` | 2936–2977 | ✅ OPENED |
| 204 | 4 | `04_QA_Gates_and_Differentiation.md` | 96–422 | ✅ OPENED |
| 205 | 5 | `…/Kunlun/Datasheets/Phase_7.md` | 1–20, 22–46, 48–54 | ✅ OPENED, one Read per span |
| 206 | 6 | `Extent_and_Density_Per_City.md` | 603–604, 627 | ✅ OPENED, one Read per span |
| 207 | 7 | `DEVELOPER_RULINGS_LOG.md` | 1527–1528, 1602, 1612, 2095–2121 | ✅ OPENED, one Read per span |
| 208 | 8 | `…/Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED, one Read per span |
| 209 | 9 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | 1–493 | ✅ OPENED (two contiguous Reads) |
| 210 | 10 | `…/Kunlun/00_Frame.md` | 1–578 | ✅ OPENED (two contiguous Reads) |
| 211 | 11 | `…/Kunlun/01_Inherited.md` | 1–236 | ✅ OPENED |
| 212 | 12 | `…/Kunlun/02.2_Step2_Amendment.md` | 1–476 | ✅ OPENED (two contiguous Reads) |
| 213 | 13 | `…/Kunlun/03_Research.md` | 1–471 | ✅ OPENED (two contiguous Reads) |
| 214 | 14 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED (two contiguous Reads) |
| 215 | 15 | `…/Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED (three contiguous Reads) |
| 216 | 16 | `…/Kunlun/.t8_Step7_sweeps.md` | FULL, 1–986 | ✅ OPENED (four contiguous Reads) |

- **REFUSED:** nothing. **Not opened:** any pass file outside my sub-unit (no cited range was needed); the spec; the census; the
  Register; `16` §22; the city's culture, robot-culture, personality, megasheet and vision files; the symbol files; the differentiation
  table; `Test_Runs/`; the memory folder; the graph output.
- Lines naming other locations (rulings L1527–1528, L1602; `04`'s worked cases; the sweeps' bundle lines) were read as method or national
  canon only; nothing about another location is carried here.

**Datasheet rows (entries 1 and 5 against live sources; the live source governs; nothing corrected).**

| # | Datasheet line | Live line | Result |
|--:|---|---|---|
| 217 | Step_7 DS L15: Gate 6 in-run is "within-location duplicates only + Part III.4 substitutes" | `04` L167: substitutes **3 and 4 only**; substitute 1 deferred; substitute 2 not run | **DIFFERS** (the DS omits the restriction; the live line governs) |
| 218 | Step_7 DS L19: Gate 10 points to "`Review_Panel` Tier U content" | sheet L359: that name "no file has"; corrected 2026-11-18 to `Review_Panel_Full_Text_Quick_Reference.md` | **DIFFERS** (stale pointer) |
| 219 | Step_7 DS L27–28: the governing test | `04` L86–87 | **MATCHES** |
| 220 | Step_7 DS L30–33: the extent row at L627 is "a 2026-09-05 snapshot" | extent L627 now carries the live Census I, 148,497, 15 and 21 km² (frame DD-6) | **DIFFERS** (dated); the live row is used |
| 221 | Step_7 DS L33–35: Gate F to verify Step_-1.md's excluded-section boundaries through Step 4 | contract rows 75–85 (L480–490): Step_-1.md's addresses are offset +11; the live excluded sections are spec L21 and L227–247 (contract L58) | **DIFFERS**; Gate F below runs on the contract's live boundaries |
| 222 | Phase_7 DS L22, L25: §22 "Mandate 26.8% / Free 44.6%" | rulings L2100 (`DR-147` item 1): §22 governs at 26.2% mandated, 43.6% free; by hand 37.5% × 71.4% = 26.8 (the pre-`DR-90` distinctive tier) and 37.5% × 69.8% = 26.2 | **DIFFERS** (stale basis; see erratum 203) |
| 223 | Phase_7 DS L25: two-thirds of each "44,072 (35.7%)" | by hand 44,072 = 0.357 × 123,449 (the pre-`DR-68` total); on §22's current distinctive tier, two-thirds of astronomy and of ice core is 0.5 × 103,688 = 51,844 (34.9% of 148,497) | **DIFFERS** (not recomputed, though the row says counts were recomputed) |
| 224 | Phase_7 DS L24: 31,106 + 7,777 = 38,883 | am. row 178 (L352); by hand 0.30 × 103,688 = 31,106.4; 0.075 × 103,688 = 7,776.6 | **MATCHES** |
| 225 | Phase_7 DS L28: the 10% sector, "local survival at 4,093 m" | rulings L2111 (`DR-148` item 3, `DEC-1202`); am. row 195 | **DIFFERS in standing:** held, not used in-run |

---

## Gate verdicts

| Gate | Verdict | One line |
|---|---|---|
| 0 | **FAIL** | Every file's completion claim holds (all eight PROPOSED); open-item lists carry items `DR-147` to `DR-149` resolved (erratum 203) |
| 1 | **PASS** | Phases 2–3 answer every section they name; each absence says why; scans verified against positive controls |
| 2 | **PASS** | `00b`'s arithmetic test run twice (Phase 2 row 109, Phase 3 row 151) and hand-checked; first impressions written from upkeep |
| 3 | **FAIL** | Step 3 row 170 reads §22's free share as free time; am. row 137 says it is sector work (erratum 201) |
| 4 | **PASS** | Swapped onto real-world plateau-station and mountain-observatory types; weakest: Phase 3 row 120 |
| 5 | **PASS** | Flows read as relation only; where outbound discards land is unwritten (handed on) |
| 6 | **NOT RUN** | Not among Q1's gates; within-location candidates handed to Q4 |
| 7 | **FLAG** | No per-pick changed/ornamented/withheld/omitted record on any admitted line |
| 8 | **PASS** | Candidates named; mine: the spine's two-kind standing cost (rows 54–55) |
| 9 | **PASS** | Second run on six mechanisms; fires on three, recorded (RF-201 to RF-203) |
| 10 | **NOT RUN** | The Review Panel is Step 8 |
| 11 | **FLAG** | Density hand-checked (9,899.8 / 7,071.3 per km²); three texture claims priced against it and flagged; seven cleared |
| C | **FAIL** | Station-builder denials (erratum 202); `DR-147` applied to some files, lagging in others (erratum 203) |
| F | **PASS** | Type, band, status and temporal frame held; excluded spec sections not used in Phases 2–3 |
| I | **PASS** | Classes counted: Originated 4 (8 with candidates) against Inflected 10 |
| P | **N/A** | Runs on a parent's pass; this city has no written children |
| G | **PASS** | Three anchors, conflicts mined (CF-1 to CF-9), nulls recorded, deficits researched after the profile |

---

## Gate by gate

### Gate 0 — Does the completion claim match the file? (sheet L36–42 = `04` L102–108)

*Checked:* each file's status line; each file's open-item list against `DR-147` to `DR-149` (rulings L2095–2121); forward references to Step 7.

```
contract L12  | **Status** | **PROPOSED; not declared complete.** Every result below is Proposed. |
frame L10     > **Status: PROPOSED; not declared complete.** Every result below is Proposed.
Step 1 L12    **Status: PROPOSED; not declared complete.**
spine L10     **Status: PROPOSED; not declared complete.**
am. L12       | **Status** | **PROPOSED; not declared complete.** ... The spine (`02_Spine.md`) is not rewritten; this file sits beside it. |
Step 3 L12    | **Status** | **PROPOSED; not declared complete.** Every recommended answer is PROVISIONAL. |
Phase 2 L10   - **Status:** PROPOSED; not declared complete.
Phase 3 L9    - **Status: PROPOSED; not declared complete.**
```

*Inward (claims):* **hold** in all eight; no file claims completion. Round 2/3 claims are not checkable on this list.
*Outward (open items resolved elsewhere):*

| # | File and line | Open item as the file states it | Resolved at | Result |
|--:|---|---|---|---|
| 226 | spine L316 | "Open after the test: CF-4 (pending `16` §22) and CF-7 (two canon statements)" | rulings L2100 items 1–2; am. rows 147, 148 | **Stale** in the file; recorded only in the amendment |
| 227 | spine L151, L157, L487 (rows 13, 19, 70) | national mandate 0.0%, free 69.8% | rulings L2100 item 1; am. rows 132, 137, 158 | **Stale** (am. row 158 replaces row 70) |
| 228 | contract L97; L224 (row 47) | "Known deaths, memorials, incidents: none admitted"; the human-founding conflict "a culture pass must not adjudicate (Q-5)" | rulings L2100 item 2; am. rows 187–194 | **Stale** (ruled; the pass now writes the burial ground) |
| 229 | frame L322 (G0-10) | "The past-human question stays the developer's" | rulings L2100 item 2 | **Answered** by the developer |
| 230 | Step 1 L180 (row 80) | "Not used: the pass writes the city robot-only from its founding" | rulings L2100 (unchanged at the height; early humans before the founding) | **Holds** for founders; narrowed by am. row 192 |

*Forward references to Step 7:* spine row 76 (L493), Phase 2 row 124 (L331), Phase 3 row 180 (L396): **run below at Gate 9.** Step 3
L467–468: a Step 7 row withdrawn in Round 3; its question stays Step 3 Q-42 (not on my list).
**Verdict: FAIL**, on the outward half only: the stale items are rows 226–229, written up once as erratum 203 (shared with Gate C).

### Gate 1 — Coverage (sheet L44–59 = `04` L110–125)

*Checked:* each section Phases 2 and 3 name; the absences each declares; the generator-vocabulary sweep as the instrument.

| # | Phase | Section | Result | Outcome class |
|--:|---|---|---|---|
| 231 | 2 | A composition; B arrival modes and mix; C native and transplanted; E who is not here; band variance; axis; expressions; disciplines | answered (rows 41–116) | pass |
| 232 | 2 | D Borrowed Form | "Not run in this phase" with its reason (L239: no later category yet) | covered in substance, absent in term |
| 233 | 2 | the language supporting tier | not computed; reason stated (L89, REQ-1) | absent, explained |
| 234 | 3 | A formalize; B sound, smell, feel, first impressions; C split; D seam; E seasons; F Retroactive Mechanism; expressions; T3 | answered (rows 52–171) | pass |
| 235 | 3 | architecture in the ordinary sense | "absent here for a stated reason, not covered in substance" (L187–190) | absent, explained |
| 236 | 3 | smell | "the thinnest sub-field, and the reason is stated" (L228) | covered in substance, absent in form |
| 237 | 3 | MUST OPEN megasheet file | REFUSED, conflict recorded (L60; Q-3) | absent, explained |

*Instrument (raw output, excerpted; 652 lines omitted, reason: lines in files outside Phases 2–3, kept for Q2–Q4):*
```
04_Phase_02_Composition_and_Arrival.md:239:capability
04_Phase_02_Composition_and_Arrival.md:307:operating system
04_Phase_03_Surface_and_Texture.md:192:capability
04_Phase_03_Surface_and_Texture.md:211:standing cost
04_Phase_03_Surface_and_Texture.md:213:standing cost
04_Phase_03_Surface_and_Texture.md:351:operating system
```
*Counts for my other files (counted by hand from the same section):* contract 20 · frame 7 · Step 1 1 · am. 18 · spine 57 · Step 3 10
(method files: expected). *Instrument verified:* it returned 658 hits overall (L946), so it can find a hit. In Phase 3, L211 ("the
imposed half of the standing cost") and L213 ("managed coexistence at a standing cost") put method vocabulary into phase prose: a
plain-language note for Step 9, not a coverage defect. **No term is "absent and unexplained."** **Verdict: PASS.**

### Gate 2 — General population (sheet L61–66 = `04` L127–132)

*Checked:* every first-impression, dress, music, visitor and per-population row in Phases 2–3; the inherited rows behind them.

```
Phase 2 L305 (row 109): astronomy is 60% of the distinctive 103,688, about 62,213 workers, 41.9% of 148,497; ice-core science about
15,553 (10.5%) ... **Most residents (about 58 in 100) are not in astronomy;**
Phase 3 L344 (row 151): astronomy is about 41.9% of residents ... **The observatory's cold, dark interior is not the city's general texture**
Phase 3 L261 (row 109): **What they are doing: upkeep, not the eyepiece.**
Phase 3 L264 (row 112): The observatory's own first impression is scoped, not general (`00b` L172–174).
```
*By hand (one row):* 0.60 × 103,688 = 62,212.8; ÷ 148,497 = 41.89%; 100 − 41.9 = 58.1. **Matches.** Dress: national clothing only,
"no origin uniform (dress waits)" (Phase 2 row 116). Music: waits (`DR-140`). Visitor: robots only (Phase 3 row 103). Per-population
culture: each finding scoped to the population its source describes (Phase 2 row 110). Band-1 inversion: not applicable (Band 4).
**Verdict: PASS.**

### Gate 3 — Internal contradiction, inside my files only (sheet L68–75 = `04` L134–141)

*Phase 4 is not on my list, so the Ordinary Life read is Q2's or Q4's. Checked here: every pair of statements across my eight files.*

```
03_Research L315 (row 170): | The resident outside the function, and the free share (43.6%, §22) | Free time | A reserve of practice
when the paid watch thins (am. 60) |
02.2 L287 (row 137): In §22 free means free of the national-need mandate, not unallocated time: every distinctive worker sits in one
of four sectors (60 + 15 + 15 + 10 = 100, L2264), and 38,883 of the 64,805 are the function's own unmandated science halves ... The
resident outside every sector has no §22 line
04_Phase_02 L307 (row 111(a), expression): A resident who was made for the relay and spends her free share elsewhere
```
**Contradiction:** Step 3 row 170 attaches §22's 43.6% to the resident outside the function and calls it free time; the amendment says
the 43.6% is sector work (38,883 of it the function's own unbooked science) and the resident outside every sector has no §22 line.
Phase 2 row 111(a) uses "free share" for a resident's own time. **FAIL** (erratum 201).
*Checked and cleared:* spine rows 13/19/70 and CF-4/CF-7 against the amendment (recorded as supersession, Gate 0); spine row 2's
"~131 days of unbroken dark" against Step 3 row 226's "~32 days of unbroken visible-light dark" (recorded as a narrowing proposal);
Phase 3 rows 56 and 57/74 (3–5 m/s canon beside 1.5–4.2 m/s comparables: Step 3 row 249 keeps canon in-run); spine row 4 against
Phase 3 rows 130–131 (August coldest; L132's July note a slip, contract RF-23); Phase 2 row 109 against am. row 178 (62,213 = 2 × 31,106).

### Gate 4 — Swap test (sheet L77–82 = `04` L143–148)

*Partners (real-world types, never a city of this universe):* (a) an inland polar-plateau research station with an overwintering crew;
(b) a high mountain observatory with a residence below its summit. Peer-free question: *would this be true anywhere?*

| # | Finding | Survives (a)? | Survives (b)? | Reading |
|--:|---|---|---|---|
| 238 | Spine row 64 (the named axis: the cold keeps what lies still; the keepers cost) | in kind, yes | no (no deep cold store) | Partly generic; the pass already counts the comparables once with G2 (am. row 102); its own part is the robot keepers warmed at every rest |
| 239 | Phase 2 L284 (row 107: drawn robots, buried humans) | no | no | Strong |
| 240 | Phase 3 L151–153 (the city is its own weather) | in kind, yes (a lid at any calm plateau station) | no | Partial; its own part is a population that does not breathe |
| 241 | Phase 3 L282 (row 120: the keepers put on their coats to go *in* to work) | **yes, unchanged** (any station with a cold store) | yes (any cold observatory dome) | **Weakest under the swap** |
| 242 | Phase 3 L296 (row 127: the city forgets by snowfall) | in kind, yes | no | Partial; candidate standing already |
| 243 | am. L282 (row 132: half the first purpose booked by §22) | no | no | Strong (Kunlun's own §22) |

**Weakest:** row 241. It also covers part of the deferred Gate 6: a finding this generic is the one most likely to be shared.
**Verdict: PASS**, with the weakest finding sent to Step 8 (row 297).

### Gate 5 — Cross-location consistency (sheet L84–88 = `04` L150–154)

*Checked:* what flows and where it lands, from canon only (Phase_7 DS rows; spine rows 28–32; Step 3 rows 47, 54, 117).

```
Phase_7 DS L31: Astronomy 60% | Plus ice core 15% + religious 15% + facility 10% = 100% with no commercial, education, food, or manufacturing at all.
Phase_7 DS L33: Health = **Y** (named/described); Constr, Food, Educ, Admin, Utils = **absent**.
spine L231 (row 32): **Up** to orbital structures; **along** the plateau on Hwy 37; **out** to cities across the region (chambers, L203, while the outpost ran); **not down**
03_Research L233 (row 117): | Discards returned to the coast along the supply line | B3 F20 | one protocol | **1** |
```
*Coherence:* exports (contact, records, chambers while the outpost ran) and imports (the supply) agree with the industry rows: no food or
manufacturing sector, and the utilities gap matches the spine's silence on the supplier (row 44). *Shared environment:* plumes stay
within ~1 km under the lid (Step 3 row 44), so nothing reaches a neighbor; radio goes up; **outbound discards leave by the supply line,
and where they land is not written** (handed to Phase 5, row 299). *New categories* ("post-mortem apparatus", "warmed charging places",
"the made night") are named and cross-referenced to their rulings or rows. **Verdict: PASS.**

### Gate 6 — Duplicate institutions — NOT RUN

Not among Q1's gates (brief §3). Within-location candidates found while reading, for Q4 (row 296): Phase 3 row 178 (L394) lists "The
warmed charging places and warm rest rooms" as two places to name, while row 115 (L277) puts warmed charging places "wherever residents
rest": possibly one institution twice. The against-siblings half is terminal.

### Gate 7 — Research accounting (sheet L148–151 = `04` L214–217)

*Checked:* am. L57–260 (the whole-list profile and convergence) and Step 3 L164–183 (prioritization) for a per-pick record.

```
02.2 L210–212: **Tally of this merge** (a merge artifact, not a shape reading; G2 Q-29): STRENGTH 24 · DEFICIT 24 · STANDING COST 28 · GRUDGING
TOLERANCE 17 · placement open 2 = 95 rows ... The groups' raw rows: STRENGTH 119 · DEFICIT 103 · STANDING COST 120 · GRUDGING TOLERANCE 74, plus 2 placement open = 418
03_Research L183 (row 85): | Weighs least | Ornament rows, kept as each bundle marks them, carrying nothing (B1 11, B2 8, B3 several, B4 8, B5 6, B6 26 not CHANGES, B7 8) | C247 |
rulings L2101: The Step 2 amendment (before Step 3, once the 93 pick rows are done)
```
Both counts are of finding rows, not picks. **No admitted line records each pick as changed, ornamented, withheld or omitted, or gives the
share that changed a finding,** so the 70–80% test cannot run here. Withheld items with a stated hold do exist (am. RF-1's pointers on
the dead; Step 3 rows 158, 162, 165). **Verdict: FLAG** (REQ-201): if the group and unit files carry no per-pick record, Q4 should
record a FAIL with the fix "compile the 93-row table".

### Gate 8 — Standout recorded, candidates (sheet L153 = `04` L219)

| # | Candidate | Where | Why |
|--:|---|---|---|
| 244 | **The two-kind standing cost: warmth fails loudly and at once; the record lapses silently and for good** | spine L399–404 (row 55), L385–397 (row 54); narrowed, not overturned, by am. rows 155–156 | It organizes every later phase, it came from three readers independently, and it survived the §22 re-read |
| 245 | "The city's only human population is its dead, in a place living humans may not reach" | Phase 2 L249 (row 91), L262–264 (row 103) | The sharpest single composition fact; fails every swap |
| 246 | "Sunless is not dark": ~131 sunless days, ~32 of unbroken visible-light dark | Step 3 L175 (row 77) | It corrects the spine's own reading of its sky |
| 247 | The reserve: "a built object whose whole cost is paid so that it is never used" | Phase 3 L328 (row 142) | Vivid, but candidate standing only |

**My pick: row 244.** **Verdict: PASS** (candidates for Q4 to choose from).

### Gate 9 — Asymmetry, second run (sheet L155–175 = `04` L221–241)

*First run:* Step 1 rows 57–81 (on inherited material; 12 hold, 13 one-sided, recounted). *Second run, here, on the mechanisms this
pass wrote and handed to Step 7* (spine row 76, L493; Phase 2 row 124, L331; Phase 3 row 180, L396):

| # | Mechanism (row) | Against side written? | Durable? | Route back? | Result |
|--:|---|---|---|---|---|
| 248 | The pull of arrivals (Step 1 row 74; spine row 19; Phase 2 rows 64, 99) | Only as an unwritten side: "placeless" (Phase 2 L257) | not written | not written | One-sided; **already recorded** as shadow (Phase 2 row 111(a); Step 1 RF-6) |
| 249 | The founding launch: could a founder return? (Phase 2 row 62) | "whether the robots who came chose to go or were sent is not written" (L179) | — | not written | One-sided; open as Phase 2 Q-1 |
| 250 | Stillness outdoors (spine row 12; am. row 131; Phase 3 row 92) | yes: the one who stays pays privately | until rescued | in part: "cannot recover alone" (am. row 127); rescue only a candidate (am. row 68) | Both sides written in part; holds |
| 251 | The record's continuity (spine rows 17, 54; am. rows 43, 155) | yes: a night not observed is lost | yes | in part: "filled only in part from an independent record of the same sky" (am. row 43) | **Holds** |
| 252 | **The separate reserve** (Phase 3 rows 141–142) | **no:** who may draw on it, and who is refused while it stands untouched, are not written | not written | not written | **Fires (second run)**: a reserve with no author has no appeal (RF-201) |
| 253 | **The lifting practice** (Phase 3 row 127) | yes in kind: what is not raised goes under | yes: "buried in order" | only by digging (Phase 3 row 154, an UNVERIFIED inference); who decides is unwritten | **Fires**: a "no route back" nobody chose (RF-202) |
| 254 | **The made night as a warmth schedule** (Phase 3 rows 144–146; spine row 10) | yes: "charges alone, cold or dear" (L349) | standing | not written | **Fires**: the out-of-step keeper has no written remedy (RF-203); on contested ground |
| 255 | The store's exhaustion (Step 3 rows 3, 256; Phase 3 row 132) | yes: everyone, "on a date anyone could read" | until resupply | in the dark, "overland on a closed road, or not at all" (Step 3 L427) | Both sides written; holds |

**Verdict: PASS**: the second run was run and fired on three mechanisms this pass wrote, each recorded as a reserved finding for Phase 7;
none is a FAIL, because each is candidate standing and was handed to Step 7 by its own file.

### Gate 10 — The Review Panel — NOT RUN (Step 8).

### Gate 11 — Plausibility (sheet L186–218 = `04` L252–284) — the weakest gate, reported as such

*Mechanical sub-check, one row hand-checked against its source (extent L603, L627):*
```
L603: | City | Subnet | Census I | @10k | @7k | Site |
L627: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
```
*(Raw output above: sweeps L983–985, whole section.)* By hand: 148,497 ÷ 15 = 9,899.8; ÷ 21 = 7,071.3. **Matches** the sweep, the spine
(L435–436) and the frame (L177–178). The area was computed from the population at the band's raw densities, so no divergence can show
(spine L437–439).

**Flagged** (priced against ~9,900 per km²):

| # | Claim | Priced | Scale question |
|--:|---|---|---|
| 256 | The instruments in a "ring of separation" with light and warmth kept in, under a ~14 m lid where plumes run ~1 km sideways (Phase 3 rows 63, 105, 110; Step 3 row 44) | a 15 km² disc has a radius of about 2.19 km (21 km² gives 2.59 km); a 148,497-robot town at urban density fills it; a station's "tens to hundreds of meters" of separation (Step 3 row 116) is a station figure | Station-scale separation asserted of a city: the ring must sit outside the built extent or above the lid, or the record pays (Phase 3 row 155 already names that cost as a shadow) (RF-204) |
| 257 | "The dark season is a sealed town on a store" (Phase 3 row 136) | the store must carry warmth and charge for 148,497 through ~131 sunless days at a mean of about −54 °C; the comparables are stations stocked for nine months (Step 3 row 3) and one high city fed by a 1,076 km line (Step 3 row 6) | Crew-scale storage asserted of a Band 4 city; provisional in the file; Step 8 to test (Q-203) |
| 257a | Astronomy as 41.9% of residents, about 62,213 workers (Phase 2 row 109; Phase 3 row 69) | real crews of about 85–100 per facility (am. row 36); the file itself reads the sector "broadly (instrument care, data, records)" | National accounting on flat working values read as who is seen working where; guarded, still flagged for Step 8 |

**Cleared** (each checked, nothing to flag): (1) no breath clouds in the cold (physiology L9 via Phase 3 row 108, canon); (2) altitude costs
a resident nothing (am. row 122, canon); (3) a whole-city charging night (physiology L334–338, national canon); (4) "about 58 in 100 are
not in astronomy" (hand-checked at Gate 2); (5) the burial ground in the city (rulings L2100, L2112); (6) about 6–8 cm of snow a year (18 ÷
0.31 = 58 mm; 24.14 ÷ 0.31 = 78 mm; Step 3 row 213); (7) no origin row is a majority (22,415 ÷ 148,497 = 15.09%).
**Verdict: FLAG.**

### Gate C — Canon check, federated (sheet L233–274 = `04` L299–340)

*(1) Three tiers, paths named.* Each file names its canon (contract L22–36; frame L21–63, including the universe repo at its entries
6–8; Phase 2 L21–64, the national law at entry 10). Negative results name their paths, except Phase_7 DS L35, L44–46 ("zero hits",
"Re-verified this turn", undated), a Phase 7 matter handed on (row 298).
*(2) Shared constants at their source:* Census I 148,497 (census L529 via frame G0-3; extent L627, read here); 2564–2812 (timeline L1 via
frame); the tower's completion ~2688 (README L49–53 via frame); ~131 / ~133 days (spec L117–118, recounted at E8). **Held.**
*(3) Applied lists (`M-312`, sheet L267):* `DR-147` item 1 (the labor figure) and item 2 (the early humans) changed facts. Files that still
state the old fact: spine L151, L157, L296–299, L316, L329, L362–364, L383, L393, L396, L465, L487; contract L97; frame L322; Phase_7 DS
L22, L25. The amendment records the supersession; by `DR-147` (L2101) no spine, datasheet or sheet is edited mid-run. Recorded as the gate
requires: **FAIL, with the files that lag** (erratum 203).
*(4) The station-builder scan, denials as well as assertions* (runbook L2944). Raw output, excerpted (235 lines omitted, reason: lines in
files outside Q1):
```
00.1_Step_MINUS-1_Input_Contract.md:44: - **Position in the world:** present. ~80°25'S, 77°07'E, on the dome summit of the ice sheet, ~4,093 m (spec L20, L25, L89). The real station named on L20 and its operator are a GPS coordinate only (`DR-19`, rulings L552
00.1_Step_MINUS-1_Input_Contract.md:247: | G4 | Founding condition | Register L64; rulings L780, L807; spec L169, L179, L181; rulings L631, L645, L661; brief §4 items 1, 4, 5 | **PARTIAL** | **Who:** the launching community's founding stock (Künnarantaiga and M
00.1_Step_MINUS-1_Input_Contract.md:280: | L20–L20 | ADMITTED | G2 | Position and coordinates. The real station and its operator are a GPS coordinate only, never a cause (`DR-19`, rulings L552; `DR-24`, L631; `DR-7`, L352). |
00.1_Step_MINUS-1_Input_Contract.md:319: | L89–L89 | FLAGGED | G2 | **Admitted:** the dome's height and its physical qualities (calm, dry, stable air; old, deep ice; the edge of habitability). **Not used:** the real station's founding, operator and year, other 
00.1_Step_MINUS-1_Input_Contract.md:467: | 69 | Founders | Founders come only from the Register (L64), on relation and geography, never on the station (`DR-19`, L552). The real station's operator (L20, L89, L169) is a coordinate only | ADMITTED as on the Regist
00.1_Step_MINUS-1_Input_Contract.md:485: | 80 | DS L23–25: `## Founding Population Resolution` at "L160–170", founders line "L168", quoting a station-operator founders wording | spec L171–181; the founders line is L179, rewritten to the Register's founders; the
00.1_Step_MINUS-1_Input_Contract.md:606: | G4's persistence test (what would remain if the operator left) | C (G4) | — | G4 |
00_Frame.md:257: RF-3); G4 PARTIAL (founders from the Register's row as the contract copied it; never the real station's operator,
00_Frame.md:374: | 4 | Founding (founders from the Founding Register only) and events (never the Background-Lore vignettes or Course of Events) | The Register is **not** on this list (REQ-1). Founders are taken only from brief §4 items 1
00_Frame.md:569: | DD-9 | DS L15: names the real station and its operator as the "real-world basis" | `DR-19`, rulings L552: a station's builder or operator is a coordinate only, never a cause, identity, founder or tie (contract L44) | L
01_Inherited.md:80: | 2 | Position ~80°25'S, 77°07'E, on the dome summit of the ice sheet, at ~4,093 m. The real station named on the line, and its operator, are a coordinate only | spec L20, L25 (altitude clause), L89 (physical clauses); r
01_Inherited.md:96: | 18 | A founding nation is legitimate on geography and access. A real station's operator is a coordinate only and is never a reason, at any tier, in any file. Where the operator's nation is also geographically close, it
01_Inherited.md:106: | 28 | What the city could not inherit: a tradition, which passes person to person and which no one carried across the gap; and the station's operator as a reason for its founders, identity, culture or ties | rulings L63
01_Inherited.md:160: | 60 | **Founding legitimacy**, an admission of nations as founders (rows 15, 16, 18) | Yes: the stock and the Sinian Federation, on relation and geography (Register L64) | Yes: the real station's operator is never a rea
01_Inherited.md:170: | 70 | **Inheritance from the station**, a conversion of station material into the city's own (rows 26–29) | Yes: records, research, equipment, techniques, results (rulings L645, L661) | Yes: a tradition cannot cross, an
01_Inherited.md:219: | 94 | DS L29: a real-world airstrip row that names the real station's operator nation as a column value | Rulings L552 (`DR-19`): the operator is a coordinate only; frame RF-25 holds the skiway as a Step 3 lead, inherit
01_Inherited.md:227: | 102 | DS L38: founding "established by" the real station's operator in 2009, citing spec "L167–169" with the operator "as builder" at "L78" | Spec L78 is blank; the operator appears at L20 and L89 (an offset of +11). S
01_Inherited.md:247: run by an operator of that origin (spec L20, L89; not reproduced). *Would decide:* citation discipline. A finding about the founding
01_Inherited.md:272: L247) found that the living observing program would not remain if the operator left. So any observing custom is "kept since the
01_Inherited.md:436: | Row 102 (detail) | Spec L169 does not name the operator | A (17) | B, C (confirmed at spec L169) |
02.2_Step2_Amendment.md:292: | 142 | **Rows 24–27** (L198–201, G7 provisional from names only) | Replaced by this whole-list profile. **Row 24** narrows to researched strengths that do not restate G3: residence at the instruments, the free cold belo
02.2_Step2_Amendment.md:405: | 190 | **Whose founding** | Both lines belong to the node period before the founding; founders come only from the Register (`DR-19`). The humans who died were of the two collaborating stocks `DR-147` item 2(a) names, as
02.2_Step2_Amendment.md:448: | 219 | **The GPS law, names and coincidences:** operators, funders and countries of picks are pick facts; the real station's operator is used nowhere; a pick in a country behind an origin row or an early stock is a coor
02.2_Step2_Amendment.md:462: | 226 | **Step 3** | Physics: what the city observes (light, radio, both; which bands; whether observing by light is confined to the dark months), from the site's physics, never from the real station's operator (`DR-19`)
02.2_Step2_Amendment.md:494: | Q-11 | What does the city observe by, and may the relay interfere with observing? | G1 Q-9, Q-10; G2 Q-3, Q-14; G4 Q-2; G5 Q-3, Q-20 | A Q-8 · B Q-107 · C Q-211 | Unwritten in-run; Step 3, from the site's physics, neve
02.2_Step2_Amendment.md:544: | RF-14 | Shared roots and counting cautions (G7 shares G3's root in part; the foundation root; scale); the authority relation as an award through an operator, on a term | G1 RF-5, RF-7; G2 RF-4; G3 RF-4, RF-8; G4 RF-17,
02_Spine.md:68: real site (L31), on a list whose compiler says to verify any detail before treating it as load-bearing (L5). **The operator column
02_Spine.md:81: location) were read as method or national canon only; nothing about another location is carried. The real station's operator appears
02_Spine.md:165: operator is never a cause (`DR-19`). The date waits (`DR-16`).
02_Spine.md:673: | 86 | DS L29: the skiway row, quoted with its operator column | Entry 11 L31 | **Agrees** as text; the operator is a coordinate only and is not reproduced (`DR-19`) | A 73 · B DD-108 · C 207 |
03_Research.md:227: | 111 | An onward line built by or for a remote site | B2 F25, F27, F28 | no shared operator shown; a possible shared funder | **2 firm**; 3 if unconnected | A54 · B202 · C270 |
03_Research.md:271: | 142 | The real operator's haul, field season, staffing, program, history or station name | `DR-19`, `DR-24`: the site, not the operator; logged not used by every bundle | B3 Q-11; all seven | A83 · C299 |
03_Research.md:506: | Q-25 | Is the real operator's own logistics run usable as site-access physics? | B3 Q-11 | As season and distance physics only; held until ruled | A Q-25 · B Q-126 · C Q-218 |
04_Phase_02_Composition_and_Arrival.md:102: | 9 | NNS sheet L8–13 (builder a coordinate only; founders only from the Register, `DR-19`) | NNS law L5, L7, L9 (the sheet gives the file, no lines) | **MATCHES** (condensed; NNS law L9 adds time-zone proximity and prac
04_Phase_02_Composition_and_Arrival.md:103: | 10 | NNS sheet L34–45 (builder ≠ exile origin; provenance, not ethnicity) | NNS law L32, L39–43, L54–57 | **MATCHES**; the sheet omits the source's worked-example row (L44–45), a condensation | A-46, B-131, C-265 |
04_Phase_02_Composition_and_Arrival.md:105: | 12 | NNS sheet L54–61 (the divergence operator) | NNS law L72–97 | **MATCHES** (condensed; same operator list, L91; its worked case names other locations, read as method only) | A-48, B-133, C-266 |
04_Phase_02_Composition_and_Arrival.md:158: | 50 | **Why the Sinian Federation leads.** Kunlun "was set up in part through a joint agreement by the Sinian Federation" (developer, rulings L1527); Option A (L1528 item 5). The city was exempt from the national rule t
04_Phase_02_Composition_and_Arrival.md:159: | 51 | **The founders, from the Register only** (`DR-19`): the founding stock of the one neighbor on the highway (Künnarantaiga and Mongolia), plus the Sinian Federation; status ✅; `DR-34`, `DR-35`; "Not founders": none 
04_Phase_02_Composition_and_Arrival.md:224: | 80 | **What ethnic material is admissible now, and what waits** | **Named, not refused:** the founding stock (row 51) and the 24 rows as ancestry. **Not transplanted:** no dish, music, dress, game, slang or drinking sc
04_Phase_02_Composition_and_Arrival.md:226: | 82 | **The divergence operator, led by the five that vary** (runbook L2182–2205) | **Separation:** ~1,200 km+ from its subnet's coast with no road to it (Step 1 row 7; spine row 29); one road, one way in, through the o
04_Phase_02_Composition_and_Arrival.md:240: | 89 | **The predicted gaps, docketed, not blocking** (phase spine L253–256), for the phases that will meet them: **(a)** the human half of every national robot–human pairing practice (the shared night, the leisure histo
04_Phase_03_Surface_and_Texture.md:144: | 50 | L23: data period "every full year 1991–2025" | READER L6 says the same, but L7 (2005–2026) and L9 (21 years per month) imply 2005–2025 (spine RF-4; Step 3 row 248) | **DIFFERS:** a label conflict carried over from
```
*Instrument check:* two denials I know exist are **not** in the output: spine L169–170 ("never because of the station") and Step 1 L98
("never grounded on the station"), because neither line holds "operator" or "builder". The term set misses "station"-only denials
(RF-205). False positives: "divergence operator" (Phase 2 L105, L226). *Read in context, the hits sort into:* rule statements (contract
L44, L280; Step 1 L106, L160; spine L165): legal; refusals to use operator material (Step 3 L271; Phase 3 L144; Step 1 L219, L227):
legal; and **denials or assertions tied to a specific property: violations under runbook L2944** (erratum 202):

```
spine L168–170: The Sinian Federation leads because the city was set up in part through a joint agreement by it (`DR-85`; brief §4 item 4), never because of the station (Step 1 RF-1).
contract L247: **Why the Sinian Federation leads:** the city was set up in part through a joint agreement by the Sinian Federation (`DR-85`; brief §4 item 4; spec L25, L82), never because of the station.
contract L467: The Sinian Federation's lead rests on `DR-85`, an in-world joint agreement (brief §4 item 4), and on the Register's basis, never on the station
Step 1 L96 (row 18): A national rule, applied here because the top-tier origin nation and the real station's operator coincide (RF-1)
Step 1 L98 (row 20): The developer's re-ruling; never grounded on the station (contract row 69)
Phase 2 L158 (row 50): The row stands on two grounds, neither the station ... Never because of the real station: its operator is a coordinate only (`DR-19`)
am. L405 (row 190): The collaboration is the developer's canon of that period, not a reading of the real station's operator.
```
Step 1 L96 is an assertion, not a denial: it states that the operator's nation is the top-tier row's, which identifies the operator
by its link to a composition row. *Held, not in the erratum:* the contract's persistence test at L247 ("would each remain if the operator
left") uses the operator as a sorting device for what is inherited and what began with the city. Whether that counts is the developer's
call (Q-201).
*(5) Other checks:* redirect stubs: the concept-art folder is "one empty placeholder file" (Phase 3 L58), checked by listing. Rank order:
§22 over Half B (rulings L2100; am. L362–364) and the Register over the spec for founders, each stated. Beyond this location: the national
death question is reserved (rulings L2120). New things are named and cross-referenced (Gate 5). `DR-151` (Step 3 L167) is **not checkable**
here (REQ-204).
**Verdict: FAIL** (errata 202, 203).

### Gate F — Frame integrity, run whole (sheet L276–291 = `04` L342–357), against the declaration (frame L86–146)

| # | Check | Declaration | Evidence | Result |
|--:|---|---|---|---|
| 258 | Type | "Settlement + (none declared)"; Restricted "PROPOSED, not adopted" (frame L91–93) | Phases 2–3 answer the settlement phases; the Restricted questions are answered only as far as canon goes (who may not enter: Phase 2 row 90; who decides: DCI; what it costs: reserved, Phase 2 row 92) | **Holds**; nothing writes the modifier as adopted |
| 259 | Band | 4 (frame L94); decomposition deferred | Phase 2 row 105 writes the city whole and says the patterning is deferred; no sub-location, quarter or concentration | **Holds**; the station-scale texture claims are Gate 11's flags (rows 256–257), not a band failure, since each is provisional and scaled (am. row 220; Step 3 row 104) |
| 260 | Status | Living (frame L100) | at its height; no decline, no ruin; Census II absent and not read as change (Phase 2 row 42) | **Holds** |
| 261 | Temporal frame | Second Interwar, at the height, pre-war side; Act 2 inferred (frame L101–107) | Spec excluded sections are L21 and L227–247 (contract L58; the live boundaries, row 221). Phases 2–3 cite spec L24, L25, L26, L89, L91, L103, L108–111, L114, L117–120, L126–137, L150–153, L159, L169, L173, L179, L213, L214, L216, L258 (those I met in reading; not an exhaustive list) and none inside L21 or L227–247 (Phase 3 L42: "the post-war `Status:` and L227–247 are not inputs"). The national tower is named by role only. Present-day geomagnetic and satellite facts are refused (Step 3 rows 87, 89, 138, 145). Tower-name sweep (§5) returned nothing; no positive control is shown, so that zero is **unverified** (REQ-202) | **Holds** |

**Verdict: PASS.**

### Gate I — Inheritance classification (sheet L293–321 = `04` L359–387)

*The pass never wrote the classes (Step 1 row 104, Q-13), so the walk is done here.*

| Class | Elements (row) | Count |
|---|---|--:|
| Determined | the national language as dominant (Phase 2 row 60); currency; calendar (frame AS-2); robot physiology (AS-9); the human prohibition (Phase 2 row 90); §22's mandate (am. row 178); census tiers (Phase 2 row 45) | 7 |
| Inflected | the made night (spine row 10); warmed charging places (Phase 3 row 89); rescue as work (am. row 127); cold clothing and the glove's trade (Phase 3 row 90); senses' lean (Phase 3 row 81, held); build (Phase 2 row 86); a fabrication chamber (Phase 2 row 66, provisional); the supporting language tier (not computed); Act 2 identity (Phase 2 row 83); the human–robot baseline with no co-present form (Phase 2 row 89(a)) | 10 |
| Originated | the observing program (Step 1 RF-5); the ice-core program; the chamber outpost, shared (spine row 20); traditions "kept since the city's founding" (Step 1 row 29) | 4 |
| Originated, candidate | the dark-and-quiet discipline; the lifting practice; the reserve; the made night as a warmth schedule (Phase 3 rows 78, 127, 141, 146) | 4 |
| Unclassable | the early humans' post-mortem apparatus: reserved until after the DCI (rulings L2120); the national question is open (frame AS-12) | flag carried |

**Ratio:** Originated 4 (8 with candidates) to Inflected 10, under 3:1 either way. No local climate, currency or calendar is invented.
Originated items go to Gate 6 (row 296). **Verdict: PASS.**

### Gate P — Parent reconciliation — N/A (a parent's gate; this city has no written children, brief §3).

### Gate G — Generator honesty, the spine's generator table run whole (sheet L339–353 = `04` L405–419)

| # | Question | Evidence | Result |
|--:|---|---|---|
| 262 | ≥3 generators, independent? | Anchors G2, G3, G4 (spine L97–105). Shared roots named and counted once: G2/G3 on seeing and ice; G4/G5 on the launch; G3/G5 on the relay; G8 downstream of G3 and G4. After `DR-147`, G4's early-period lines (the communications node) share a root with G3's relay; they add no W entry (am. row 161) | **Yes** |
| 263 | Each to a full profile before comparison? | §1 profiles G2, G3, G4, G7 and G5 separately (L113–247); the comparison follows at §2 (L251) | **Yes**; G7's full profile came later and the shape was re-read (am. row 161) |
| 264 | Conflicts mined, not smoothed? | CF-1 to CF-9, each through the both-are-true test; two left open (L316), both now ruled (am. rows 147–148) | **Yes** |
| 265 | Nulls recorded? | G4's grudging tolerance silent (row 23); G7's silent at names-only (row 27); G6 absent, "none is sited here" (row 46); row 6 not addressed (L419) | **Yes** |
| 266 | Deficit researched after the profile? | Step 3 "aimed at what Step 2 named" (Step 3 L1, L5), dated 2026-12-01 against the spine's 2026-11-29 | **Yes** |
| 267 | Unrecognized Instrument after the profile? | Step 3 §6 (L303–323), candidates only, "Run after the profile, never before" | **Yes** |

*Counts recomputed:* W 4·6·5·1; F 6·7·8·3 (7·8·9·3 with G7) from the row lists at L350–353; addresses 3 + 2 + 1 = 6 (L422–423).
**Verdict: PASS.**

### Sheet validation (`QA_Gates_Full_Text_Quick_Reference.md`, as it stands 2026-12-02; only lines used)

| # | Sheet line(s) | Cited source and line | Result |
|--:|---|---|---|
| 268 | L5 (Parts I–II at `04` L96–L419; Part II at L288; Part III at L423) | `04` L96, L288, L423 (L423 opened for this check) | **MATCHES** |
| 269 | L13–16 (LAW 0 line) | `04` L5–8 (opened) | **MATCHES** |
| 270 | L18–26 (governing test, two failure modes) | `04` L84–92 (opened) | **MATCHES** |
| 271 | L36–42 Gate 0 · L44–59 Gate 1 · L61–66 Gate 2 · L68–75 Gate 3 | `04` L102–108, L110–125, L127–132, L134–141 | **MATCHES** word for word |
| 272 | L77–82 Gate 4 · L84–88 Gate 5 · L90–146 Gate 6 | `04` L143–148, L150–154, L156–212 | **MATCHES** |
| 273 | L148–151 Gate 7 · L153 Gate 8 · L155–175 Gate 9 | `04` L214–217, L219, L221–241 | **MATCHES** |
| 274 | L186–218 Gate 11 | `04` L252–284 | **MATCHES** |
| 275 | L222–231 Part II head · L233–274 Gate C | `04` L288–297, L299–340 | **MATCHES** |
| 276 | L276–291 Gate F · L293–321 Gate I · L323–337 Gate P · L339–353 Gate G | `04` L342–357, L359–387, L389–403, L405–419 | **MATCHES** |
| 277 | L361 + L364 (the runbook's Step 7 rules, "L2941–L2944") | runbook L2941–2944 | **MATCHES** at L364 ("what it flagged.**" = L2942's end); L363 is outside the admitted span (cut on the list), so the middle of the copy is **NOT CHECKABLE** here |
| 278 | L359 (Gate 10 pointer) | not used (Gate 10 not run) | not checked |

---

## Errata

201. **Gate 3.** `03_Research.md` L315 (row 170) reads: "The resident outside the function, and the free share (43.6%, §22) | Free time".
     Against `02.2_Step2_Amendment.md` L287 (row 137): §22's free share is "free of the national-need mandate, not unallocated time", all of
     it sector work, and "the resident outside every sector has no §22 line". **Corrected statement, PROPOSED:** "The resident outside every
     sector (no §22 line; am. row 137) | For an unrelated reason: time no line allocates (unwritten) | ...". And `04_Phase_02...` L307,
     row 111(a)'s expression: "spends her free share elsewhere" → "spends her own time elsewhere". Applied after the run; no edit mid-run.
202. **Gate C (`DR-19`; runbook L2944, denials as well as assertions).** Lines that tie the real station or its operator to a specific
     property by denial or by assertion: `02_Spine.md` L168–170; `00.1_Step_MINUS-1_Input_Contract.md` L247 ("never because of the
     station") and L467 ("never on the station"); `01_Inherited.md` L96 ("the top-tier origin nation and the real station's operator
     coincide") and L98 ("never grounded on the station"); `04_Phase_02...` L158 ("neither the station"; "Never because of the real
     station"); `02.2_Step2_Amendment.md` L405 ("not a reading of the real station's operator"). **Corrected statement, PROPOSED:** strike
     each clause and state the ground positively only: the lead rests on `DR-85`'s joint agreement and the Register's relation and
     geography; the early collaboration is `DR-147`'s canon of the node period. Step 1 row 18 keeps `DR-19`'s text as a national rule, with
     no sentence saying why it applies here.
203. **Gates 0 and C (`M-312`: a ruling applied to some files and not others).** `DR-147` item 1 (§22: 26.2% mandated, 43.6% free) still
     lags at `02_Spine.md` L151, L157, L296–299, L329, L362–364, L383, L393, L396, L465, L487, and at `Datasheets/Phase_7.md` L22, L25
     (26.8% / 44.6%; the two-thirds figure 44,072 = 35.7% of the pre-`DR-68` total). `DR-147` item 2 (the early humans) still lags at
     `02_Spine.md` L306–309, L316; contract L97, L224; frame L322. **Corrected statement, PROPOSED, after the run (`DR-147`, L2101):** add
     to each spine line a pointer to the amendment row that supersedes it (rows 132, 137, 147, 148, 155–158); correct Phase_7 DS L22 to
     "Mandate 26.2% / Free 43.6%" and L25's two-thirds figures to 51,844 each (34.9% of 148,497); mark contract L97 and frame G0-10
     answered by `DR-147` item 2.

---

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 279 | **Q4** | Errata 201–203, with sources, for the Review Panel's brief as facts |
| 280 | **Q4** | Gate 7: look for a per-pick changed/ornamented/withheld/omitted record in the group and unit files and reconcile it with `DR-147`'s 93 pick rows; if none exists, record FAIL (REQ-201) |
| 281 | **Q4** | Run the station-builder scan again with "station" (and "never because", "not a reading of") added to the terms; apply erratum 202's test to Q2's and Q3's files (RF-205) |
| 282 | **Q4** | Run erratum 203's applied-list check on Phases 4–10 and Steps 5–6 (REQ-203) |
| 283 | **Q4** | The tower-name sweep's zero has no positive control (REQ-202) |
| 284 | **Q4** | Step_7 DS differences (rows 217, 218, 220, 221) and Phase_7 DS differences (rows 222, 223, 225), for the after-run correction list |
| 285 | **Step 8** | Gate 4's weakest finding: Phase 3 row 120 (row 241) |
| 286 | **Step 8** | Gate 11's flags: the ring of separation at ~9,900 per km² (RF-204); the sealed town on a store (Q-203); 62,213 astronomy workers (row 257a) |
| 287 | **Step 8** | Gate 9's second-run fires: the reserve, the lifting practice, the out-of-step keeper (RF-201 to RF-203) |
| 288 | **Step 9** | Record the instrument gap (RF-205) and Phase 3's method vocabulary in phase prose (L211, L213), under the recording law |
| 289 | **Terminal check** | Gate 6's against-siblings half; the swap partner for row 241, if a sibling shares it |

## Questions for the developer (PROVISIONAL)

- **Q-201.** Does runbook L2944's denial rule reach guard clauses tied to one property ("leads because of the agreement, never because of
  the station"), and the persistence test that sorts inherited from originated by asking what would remain "if the operator left"?
  *Recommended:* yes for the clauses (erratum 202); the persistence test is reworded to "what the city took up from the inherited plant
  and what began with the city", with no operator in it.
- **Q-202.** After the run, should the spine carry pointers to the amendment rows that supersede it, or is the amendment's own line ("this
  file sits beside it", am. L12) enough? *Recommended:* add the pointers; a reader who opens only the spine meets 0.0% and 69.8%.
- **Q-203.** Is "a sealed town on a store" (Phase 3 row 136) a form to keep testing at 148,497 residents, or should the supply's form stay
  wholly open until the infrastructure files are read? *Recommended:* keep it provisional and let Step 8 test it beside the continuous-line
  form (Step 3 row 6), adopting neither.
- **Q-204.** Where should the per-pick research accounting (Gate 7) live for a ULM run whose picks are researched in units and groups?
  *Recommended:* one table in the amendment's group files, compiled before Step 7.

## Reserved findings (RF)

- **RF-201.** The separate reserve (Phase 3 rows 141–142) has no written author. Who may draw on it, and what happens to a resident short
  of charge in the dark while it stands untouched, are unwritten: a reserve with no author has no appeal. For Phase 7.
- **RF-202.** The lifting practice (Phase 3 row 127): what goes under is decided by no written author; the only route back is digging
  (UNVERIFIED inference). For Phases 6–7.
- **RF-203.** The made night as a warmth schedule (Phase 3 row 146): the out-of-step keeper "charges alone, cold or dear", with no written
  remedy. On contested ground (Phase 3 row 144). For Phase 7.
- **RF-204.** Density against layout: a 15–21 km² extent (radius about 2.19–2.59 km as a disc) at about 9,900 per km², under a ~14 m lid
  with plumes running ~1 km, cannot keep a station-scale ring of tens to hundreds of meters around its instruments. Any layout must put the
  instruments outside the built extent or above the lid.
- **RF-205.** The station-builder scan's term set misses denials worded with "station" alone (spine L169–170; Step 1 L98).
- **RF-206.** Gate 6 within-location candidate: "warmed charging places" and "warm rest rooms" (Phase 3 rows 115, 178) may be one
  institution named twice.

## Requests (REQ)

- **REQ-201.** The group and unit files' per-pick accounting, with the 93-row count (Gate 7).
- **REQ-202.** A positive control for the tower-name sweep (§5).
- **REQ-203.** The `DR-147` applied-list check on the files outside Q1.
- **REQ-204.** `DR-151` read at its source (Step 3 L167 cites it "as the brief names it").

---

*Note on the PROOF blocks.* The block for entry 7 (the rulings log) needs an EXEMPT line, because its L1 is a positional line that names
other locations. That block is placed first, so that nothing follows the final QUOTE line. The others follow in list order.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 1527-1528,1602,1612,2095-2121
LINES: 31
L1: | **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
LMID: ## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **(1) The labor figure** (`DEC-1167`, `DEC-1192`): **§22 of the industry sheet (`16`) governs: 26.2% mandated, 43.6% free**, with the national Half B figures (mandate 0.0%, free 69.8%) quoted beside it as the national accounting only.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: Check the target, never the claim; fails in both directions

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/QA_Gates_Full_Text_Quick_Reference.md
LRANGE: 1-362,364-365
LINES: 364
L1: # QA Gates — Full Text Quick Reference (Step 7, 17 gates)
LMID: > protects** rather than how hard the panel was run, so **a low `unmet` count is not a soft panel** — it usually means the location's problems are absences it
LLAST: 
QUOTE: **Divide the population by the area. That is the whole technique.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2936-2977
LINES: 42
L1: # Step 7 — QA
LMID: > 2. **Verify by spot-check, not by re-reading the logic.** The wrong column survived four readings of the
LLAST: 
QUOTE: **The station-builder scan looks for denials as well as assertions.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 96-422
LINES: 327
L1: # Part I — The carried gates
LMID: > faculty that produced the error. **Record what it flagged *and* what it cleared**, so a later external catch
LLAST: 
QUOTE: A ruling applied to some sources and not others is recorded as a Gate C failure, with the files that lag.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_7.md
LRANGE: 1-20,22-46,48-54
LINES: 52
L1: # Kunlun — Datasheet · Phase 7 (Order)
LMID: | Why ice core is half, not zero | Corrected from an "under-argued as pure science" reading — Dome A holds some of the oldest ice on Earth; the half-split keeps the paleoclimate-for-its-own-sake portion free | `16_Per_City_Three_Tier_Run.md` §22 |
LLAST: counterculture derivation, sanction-proportionality pricing — this phase's actual content.
QUOTE: §22's own individual determination (Mandate 26.8% / Free 44.6%) ran later and is the governing figure, itself provisional

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Extent_and_Density_Per_City.md
LRANGE: 603-604,627
LINES: 3
L1: | City | Subnet | Census I | @10k | @7k | Site |
LMID: |---|---|--:|--:|--:|---|
LLAST: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |
QUOTE: | **Kunlun** | Mirny | 148,497 | 15 | 21 | **Dome A** |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: **The city's past cannot be lost by neglect; its present record can.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-493
LINES: 493
L1: # Kunlun — ULM Step −1: the input contract
LMID: | G4 | Founding condition | Register L64; rulings L780, L807; spec L169, L179, L181; rulings L631, L645, L661; brief §4 items 1, 4, 5 | **PARTIAL** | **Who:** the launching community's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation. Kunlun is robot-only, so "founding nation" is the robots' learned origin (Register L64; rulings L780, L807; `DR-11`). **Basis:** relation (launched from the one neighbor on the highway, via Hwy 37) and geography (the coast the city faces is the Sinian Federation's nearest; "gap 1" undefined, REQ-9), consistent with `DR-19` (rulings L552). **Why the Sinian Federation leads:** the city was set up in part through a joint agreement by the Sinian Federation (`DR-85`; brief §4 item 4; spec L25, L82), never because of the station. **With what:** the station's infrastructure, records, research, equipment and techniques (spec L169; rulings L631, L645, L661), including the ice-core work and the seed archive (brief §4 item 5). *Persistence test (C):* the station infrastructure, the ice cores and drill site, the climate records and the observatory's structure would each remain if the operator left; the living observing program would not, so the program is the city's own, begun with the city. **Without what:** no admitted line names a founding lack (REQ-10). **When:** after the treaty (L169); the date waits (RF-17). **Under what constraint:** open. L179's founding-constraint sentence conflicts with L91 (Q-7). The real station's operator is never a cause. | A (present → PARTIAL in R3) · B · C |
LLAST: *The datasheet's fact rows (DS L30–43) match the live spec at L1, L20, L22–27 and L33–34 (A §7 note).*
QUOTE: **Why the Sinian Federation leads:** the city was set up in part through a joint agreement by the Sinian Federation (`DR-85`; brief §4 item 4; spec L25, L82), never because of the station.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-578
LINES: 578
L1: # Kunlun — ULM Step 0: the frame
LMID: - every **capability and hazard** finding: altitude does not bind a robot's body (no respiratory system, physiology L9),
LLAST: population field) against contract L46, L283, L286; DS L22 (repository scope) against Repo_Scope L5–18, L23.
QUOTE: Every result below is Proposed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-236
LINES: 236
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: | 40 | The outpost was too remote for its own dedicated power and ran on "residual overflow" from the national tower's continent-wide regulated grid | spec L205, first sentence only | HC, pre-war clause only | Contract L403 admits this clause; the destruction clause is later-era and excluded (contract Q-6). The cited grid file is not on this list | A26, B134, C234 |
LLAST: Industry source rows behind DS L32–35 (A, B, C).
QUOTE: The developer's re-ruling; never grounded on the station (contract row 69)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-476
LINES: 476
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 105 | Light, warmth and radio kept off an instrument's field, because they degrade the observing | G2 #83: 6 (light); G4 #82: 4 (its on-site rules one diffused practice); G6 K16 row 38: 2; G6 #61 not pooled | root (a) joins G2's #8/#18 legs with G4's on-site-rules leg: once | **6 (G2's)**, not summed; split: C 9 provisional with G4's legs; B: the diffusion caution (G2 #85; G4 #82), unchecked, would bring it to one | rows 50, 79; 2's third order, 8, 12, CF-3 | A84 · B201 · C274 |
LLAST: | 240 | **After the run** | After the DCI is fully complete: how these robots handle death, the early humans' post-mortem apparatus and any monument (`DR-149`); the pointers on the dead gathered by every group | G1 RF-1; G2 RF-2; G3 pointer block; G4 RF-1; G5 RF-11; G6 RF-1, #123 | A186 · B264 · C386 |
QUOTE: The resident outside every sector has no §22 line; the tolerance stays a mechanism, its size unwritten

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-471
LINES: 471
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 120 | Natural cold used as free storage | B4 F21, (c); B7 F35, F36, F48; B5 F29, F57 | all on G2's root; the mine archive and seed sites share a custody root | **Counted once with G2**, never an independent generator; B7 writes 2 on G2's root; am. 102 stands as written | A63 · B208 · C279 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: The resident outside the function, and the free share (43.6%, §22)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-333
LINES: 333
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 59 | **Guard on rows 50 and 58.** The early collaboration touches no census row: Australia's Notable row and the Sinian Federation's Primary row are rows of robots at the height, placed by heritage and by `DR-85`; no listed line ties either row to the node period, and the Register names founders alone. A row in either stock's country carries no weight from the node period (am. row 190; Q-10). Whether `DR-85`'s joint agreement and `DR-147`'s collaboration are one arrangement is asked, not assumed (Q-11) | rulings L1527, L2100; am. row 190 | C-guard, A-Q6, C-Q201 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: Never because of the real station: its operator is a coordinate only (`DR-19`)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-397
LINES: 397
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: 
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: **The dark season is a sealed town on a store (provisional).**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps.md
LRANGE: FULL
LINES: 986
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K10.md:49:generator
LLAST: ```
QUOTE: 148,497 ÷ 15 km² = 9,900 per km² (the @10k column) · 148,497 ÷ 21 km² = 7,071 per km² (the @7k column)
