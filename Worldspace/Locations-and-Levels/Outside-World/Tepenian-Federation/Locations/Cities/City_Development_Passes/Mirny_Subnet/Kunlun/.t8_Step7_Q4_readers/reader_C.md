# T8 Round 1, reader C: Kunlun, ULM Step 7 (QA: the gates), the synthesis (Q4)

*Status: PROPOSED; not declared complete. Every recommended answer is PROVISIONAL. No pass file, datasheet or sub-unit file was
edited. Numbering: every series in this file runs from 201. Sub-unit rows are cited as Q1 row n, Q2 Erratum n / RF-n, Q3 E-n / row n.
Kunlun is described on its own terms; the only relations named are Hwy 37, the one neighbor on it (unnamed) and the shared airport
outpost (unnamed). The national tower appears by its role only.*

## 0 · Reading log
- (started 2026-12-02) brief read in full. List file `.t8_required_07_Step7_Q4.txt` read: 7 entries; entry 1 sits at `Datasheets/Step_7.md` (the brief says `Step_7.md`; the list governs, same file). Brief and list agree on count, order and spans.
- Entry 1 `Datasheets/Step_7.md`, whole, 39 lines (wc). First "# Kunlun — Datasheet · Step 7"; middle line 20 "| 11 | Plausibility |"; last line 39 "Tier C figures, which several gates will check against." Read first, before the primary sources.
- Entry 2 `00_RUNBOOK.md` 2936-2977, one Read, 42 lines. First "# Step 7 — QA"; middle (21st, L2956) "> 2. **Verify by spot-check"; last L2977 blank. Read.
- Entry 3 `04_QA_Gates_and_Differentiation.md` 96-422, one Read, 327 lines. First "# Part I — The carried gates"; middle (164th, L259) "> faculty that produced the error"; last L422 blank. Read.
- Entry 4 `07.1_Step7_Gates_Q1.md`, whole, 709 lines (wc), two Reads (1-360, 361-709). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q1"; middle L355 "pick as changed, ornamented, withheld"; last L709 "| 236 | Am. row 239's omission". Read.
- Entry 5 `07.1_Step7_Gates_Q2.md`, whole, 751 lines (wc), two Reads (1-380, 381-751). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q2"; middle L376 blank (confirmed by sed); last L751 "| 12 | Gate 4 partner rationale". Read.
- Entry 6 `07.1_Step7_Gates_Q3.md`, whole, 805 lines (wc), two Reads (1-400, 401-805). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q3"; middle L403 "P10 L352 (row 166): Line's Landing"; last L805 "| 270 | P9 row 35's proposed wording (E-11)". Read.
- Entry 7 `.t8_Step7_sweeps_run2.md`, whole, 2193 lines (wc); too large for one Read, so read in consecutive chunks 1-220, 221-440, 441-660, 661-890, 891-1490, 1491-2193. First "# Kunlun — Step 7 mechanical sweeps (orchestrator, raw output"; middle L1097 "02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance"; last L2193 a code fence. §1 ends L661 "TOTAL 654 lines"; §2 L663-2151 "TOTAL 1486 hits"; §3 "TOTAL 16 hits"; §4 7 files, no phase or step file; §5 "TOTAL 0 lines in the pass files" with a positive control of 2 lines; §6 the density rows. Read.
- Positional lines checked with `sed -n 'Np'` inside each admitted range. **Process note:** for display only, four of those `sed -n` outputs were piped into `cat -A` (to show line ends) and `cut` (to shorten); no file content was searched, and no command ran on this output file. No pass file was opened: no disagreement below needed a source read beyond the sub-unit files.

## Canon opened

| # | Entry | Admitted span | Lines | Status |
|--:|---|---|--:|---|
| 201 | `Kunlun/Datasheets/Step_7.md` | FULL | 39 | ✅ OPENED, first (citation-only; differences recorded at HF row 222) |
| 202 | `00_RUNBOOK.md` | 2936–2977 | 42 | ✅ OPENED (Step 7's live lines: raw output, the denial rule, hand-check one row) |
| 203 | `04_QA_Gates_and_Differentiation.md` | 96–422 | 327 | ✅ OPENED (Parts I and II, every gate) |
| 204 | `Kunlun/07.1_Step7_Gates_Q1.md` | FULL | 709 | ✅ OPENED |
| 205 | `Kunlun/07.1_Step7_Gates_Q2.md` | FULL | 751 | ✅ OPENED |
| 206 | `Kunlun/07.1_Step7_Gates_Q3.md` | FULL | 805 | ✅ OPENED |
| 207 | `Kunlun/.t8_Step7_sweeps_run2.md` | FULL | 2193 | ✅ OPENED; lines naming other locations or the real site read as raw output only, nothing carried |

Off the list: nothing opened. REFUSED: nothing.

## Gate verdicts, whole pass

Rule (brief §3): the narrowest sub-unit verdict governs; a gate one sub-unit did not run is credited to those that did.

| Gate | Whole pass | Q1 | Q2 | Q3 | Why (one line) |
|---|---|---|---|---|---|
| 0 Completion claim | **FAIL** | FAIL | FAIL | FAIL | No file claims completion; open items and self-checks lag what was resolved (`DR-147` items; Hwy 37's season; `06`'s list; P4 row 185; P10 L756): errata 206, 207, 211–214 |
| 1 Coverage | **FAIL** (on Step 7's instrument) | FLAG | PASS | FAIL | Every phase answered or its absence explained; run 1's sweeps failed known positives (case; terms; no tower control). Run 2 meets most of that (row 203 below); the FAIL is the instrument's, not the pass's |
| 2 General population | **FAIL** | PASS | PASS | FAIL | "Upkeep is the commonest work" (30.2%) against astronomy's 41.9%; the keepers called "a scoped minority" at 52.4%: errata 215, 216 |
| 3 Internal contradiction | **FAIL** | FAIL | FAIL | FAIL | Ordinary Life read last (Q2, Q3): the shared night, the route, the closure's length, the 2.70 factor, eating, siligel's tag, the open season, the focus, the free share: errata 201, 202, 208–210, 217–221 |
| 4 Swap test | **PASS** | PASS | PASS | PASS | Real-world partners only; weakest recorded: Phase 3 rows 120 and 127; P8 row 92; the closure shared / membership by wintering |
| 5 Cross-location consistency | **FLAG** | FLAG | FLAG | FLAG | Flows agree with the industry datasheet; where discards land is unwritten; the zero-human baseline against frame AS-4; one counterparty fact (Q2 RF-5) |
| 6 Duplicate institutions (within) | **FLAG** | NOT RUN (candidate handed) | FLAG | FLAG | Several catalog pairs may be one institution twice; the held 10% sector against the baseline's upkeep. Substitutes 3 and 4 run, 1 deferred, 2 not run (`06` L85–87, per Q3). Against-siblings half TERMINAL |
| 7 Research accounting | **FLAG** | FLAG | NOT RUN | NOT RUN | Credited to Q1: no per-pick changed / ornamented / withheld / omitted record on any admitted line; "several" is not a count |
| 8 Standout recorded | **PASS** | PASS | PASS | PASS | The human split (section below), named by all three sub-units in one form or another |
| 9 Asymmetry (second run) | **FLAG** | FLAG | FLAG | FLAG | Fires on mechanisms the pass wrote: membership with no written exit or lapse; the fetch against chosen stillness; the reserve; the lifting practice; the made night's out-of-step keeper |
| 10 Review Panel | **NOT RUN** | NOT RUN | NOT RUN | NOT RUN | Step 8 |
| 11 Plausibility | **FAIL** | FLAG | FLAG | FAIL | Station-scale singulars asserted of 148,497 (the Muster Room, the Link Point: erratum 222); density circular by construction; store, separation and company-of-a-dark flags |
| C Canon, federated | **FAIL** | FAIL | FAIL | FAIL | Three in-finding denial or assertion lines on the station (errata 203–205); the `DR-147` lag (206); `06`'s axis cell takes one of three held wordings (211) |
| F Frame integrity | **FLAG** | FLAG | FLAG | FLAG | Type, status, temporal hold; Band 4 slips to station-scale texture (counted once, at Gate 11); the orbital threshold open (frame Q-4) |
| I Inheritance classification | **FLAG** | FLAG | PASS | PASS | Every count under 3 : 1 (Q3's own tags 3 : 27); the inherited station plant fits no class (Q1 Q-10); Step 1 never classed its institutions |
| P Parent reconciliation | **N/A** | N/A | N/A | N/A | Runs on a parent's pass; Kunlun has no written children; decomposition deferred (`DR-4`) |
| G Generator honesty | **PASS** | PASS | PASS | PASS | G2, G3, G4 independent; profiles before comparison; CF-1 to CF-9 mined; nulls kept; deficits researched after |

**Gate 1, run 2 against run 1 (sweeps file, cited by line, not pasted again):**
- §1 station-builder: run 1 printed 277 lines; run 2, with "the station" forms, prints 654 (L661). Positive controls now met: spine L169 and
  L170 (sweeps L374–375) and Step 1 L98 (sweeps L48), the known denials run 1 missed (Q1 RF-1; Q2 RF-1).
- §2 vocabulary: run 1 658 hits; run 2, case-insensitive with more terms, 1,486 (L2151). Known cases now hit: spine L135–139 (L1693–1697),
  P9 L185 "booked" (L2010), `06` L163 "deficit address" (L2147). Still absent from the term list as printed: shadow, quadrant, third
  order, stake, the general answer, gameplay, written away from it, chosen half (Q3 REQ-5's list): RF-203.
- §5 tower name: "TOTAL 0 lines in the pass files" with a positive control of 2 lines on the city spec (L2185–2186). The zero now stands
  (Q1 REQ-3, Q2 REQ-4, Q3 REQ-6 met).
- §3 (16, all Step 3 bundle files) and §4 (no phase or step file) are unchanged from run 1.

## Errata

*Every FAIL from the three sub-units, deduplicated. PROPOSED; no pass file is edited in-run (`DR-147`, L2101 as the sub-units cite it).
These enter the Review Panel's brief as facts.*

| # | Gate | Source line(s) | Corrected statement (PROPOSED) | Credit |
|--:|---|---|---|---|
| 201 | 3 | **The shared night written as settled.** Phase 2 L309 (row 113); Phase 3 L345 (row 152), L388 (row 172), L212 heading (row 77); P4 L202 (row 84), L256 (row 119); P5 L267 (row 72); P10 L218 (row 78), L549 (row 348); against Phase 3 row 144, P4 rows 83, 170 ("not settled") | The city goes quiet at the hour, or hours, its clock sets (one night or several, unsettled: P4 Q-2; Phase 3 row 144); row 119 "each resident dreams alone while she charges, at the hour her clock sets", "all at once" struck; P5 row 72 "at the hour the clock sets for her"; P10 rows 78, 348 add the condition row 345 already carries | Q1 e1; Q2 Erratum 5; Q3 E-7 |
| 202 | 3 | **§22's free share read as free time.** Step 3 L315 (row 170); Phase 2 L307 (row 111(a)); against am. L287 (row 137) | The resident outside every sector has no §22 line; her unallocated time is unwritten; Phase 2 row 111(a) "spends her own time elsewhere" | Q1 e2 |
| 203 | C | Phase 2 L158 (row 50): a denial of the station set beside the top-tier row | "The row stands on two grounds: geography for the founding (Register L64) and the joint agreement for the lead (`DR-85`; Step 1 RF-1)." Denial struck | Q1 e3 |
| 204 | C | Spine L169–170 (G4 "Who"): "never because of the station" after the positive ground | The positive ground (the joint agreement, `DR-85`) stands alone; the clause and its pointer struck (runbook L2944) | Q1 e4 |
| 205 | C | Step 1 L96 (row 18): an assertion tying the operator to the top-tier row | Keep `DR-19`'s text as a national rule, "applied here as a guard (RF-1)", with no sentence saying why it applies here | Q1 e5 |
| 206 | 0, C | **The `DR-147` item 1 and item 2 lag** (`M-312`): `Datasheets/Phase_7.md` L22, L25 ("Mandate 26.8% / Free 44.6%"; the two-thirds figure 44,072, 35.7%); spine L151, L157, L296–299, L306–309, L316, L329, L362–364, L383, L393, L396, L465, L487; contract L97, L224; frame L322 (G0-10); `Step_1_and_2` datasheet L32–33; spec L91, L179, L215 and the census lines (Q1 rows 120–124) | After the run: Phase 7 datasheet to §22's live figures, 26.2% mandated (38,883), 43.6% free (64,805), baseline 30.2% (44,809), on 148,497; L25's two-thirds figures to 51,844 each, 34.9%; Half B's old shares quoted as superseded only; name the Phase 7 datasheet on the after-run list; a pointer from each stale spine line to its superseding amendment row (subject to Q1 Q-1); contract L97 and frame G0-10 marked answered by `DR-147` item 2. Counted once | Q1 e6; Q2 Erratum 6; Q3 E-16 |
| 207 | 0 | **Hwy 37's closure season still provisional after it became canon.** P4 L106 (row 23), L223 (row 100), L294 (row 143), L349 (row 176), L413 (row 208) | "Hwy 37's seasonal closure through the deep polar night is canon (Phase 5 row 16; SA §1 row 56); its length, who closes it and the store's form are provisional" | Q2 Erratum 1; Q3 E-13 |
| 208 | 3 | **One road, one gate.** P4 L293 (row 142), L277 (row 131), L79–80 | "One road, Hwy 37, reaching the city from both ends; the founding launch came through the one neighbor" (Phase 5 rows 14, 105; SA §1 row 63; P10 rows 140, 485); adoption follows P5 Q-11 | Q2 Erratum 2; Q3 E-10 |
| 209 | 3 | The dark's closed company "for about 131 days": P4 L294 (row 143); P8 L273 (row 70) | "through the closure, whose length is unwritten (Phase 5 row 16; Phase 7 row 40), inside a polar night of about 131 days" | Q2 Erratum 3 |
| 210 | 3 | The 2.70 factor stated as settled: P5 L216 (row 42), L339 (row 118) | Add "on Phase 4 row 160's reading, which am. row 177 disputes; not settled (Phase 4 Q-7)", as P6 row 58, P7 row 3, P8 row 86 write it | Q2 Erratum 4 |
| 211 | 0, C | `06` L185, L189 (row 69): the §3 Axis cell writes "the city is its own weather", one of Phase 3's three held wordings (P3 L151–152, P3 Q-7, DEC-1317) | "held: three provisional wordings; the choice is the developer's"; record that one of the three is Phase 10's own axis (RF-205) | Q3 E-1 |
| 212 | 0 | `06` L401 (S-1), L318 (Q-6), L296 (HF 101), L282 (row 92) still "pending" after REQ-4 was answered in the same file (L344) | S-1 "Phase 3's row supplied: the axis held in three provisional wordings"; Q-6 answered except the choice; HF 101 "check"; row 92 "held in three wordings, not departed from" | Q3 E-2 |
| 213 | 0 | P4 L370 (row 185): "never writes the made night as settled to one night", false of rows 84 and 119 | "rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 201 is applied" | Q3 E-3 |
| 214 | 0 | P10 L756: "No contradiction with Phases 1 to 9 was found." | "No contradiction was found by this phase's own check; Step 7 found the wording defects in its errata" | Q3 E-4 |
| 215 | 2, 3 | **"Commonest."** P4 L229 (row 106), L274 (row 128), L375 (row 190), L413 (row 208); P9 L220 (row 33); P10 L459 (row 263), L742 (row 498); against P4 row 77's own counts (astronomy 62,213, 41.9%; baseline 44,809, 30.2%) | "About 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; P10 row 263 "the upkeep hand (about 3 in 10 residents)"; never "upkeep is the largest sector" | Q3 E-5 |
| 216 | 2 | P10 L471 (row 275): the keepers "a scoped minority" | "a scoped trade: its two sectors hold about 52 in 100 residents by headcount (77,766 of 148,497), read broadly (instrument care, data, records); those who dress to go in to the cold rooms are fewer, with no share written"; P9 L393 (row 85) states the 52.4% and its broad reading | Q3 E-6 |
| 217 | 3 | P10 L665 (null 446) "robots do not eat" against P10 L383 (row 192) "eating is warming" and P4 L231 (row 108); P10 L490 (row 294) "the city's kitchen"; P4 L205 (row 87), L332 (row 168) quote the food layer's line unscoped | Null 446: "no human population; siligel is shipped (provisional) and taken with no meal"; P4 rows 87, 168 scope the quotation as the human food layer's; P10 row 294 "the city has no kitchen; its sustenance is a store and a handling trade" | Q3 E-8 |
| 218 | 3 | P9 L220 (row 33) "takes siligel shipped in"; P10 L383 (row 192) "Shipped in" | Add "(provisional, frame AS-4)", as P4 row 88 has it | Q3 E-9 |
| 219 | 3 | P9 L222 (row 35), its Done clause "a newcomer corrected by the cold, not by anyone"; the same at P9 L395 (row 87) | "a newcomer corrected by the cold in the crossing customs, and led to the clock's hour" | Q3 E-11 |
| 220 | 3 | `06` L113 (row 39), L117 (row 43): "Kunlun has none" reads as no open season | "the real cases are occupied only in an open season, or have winter sun or wind; Kunlun is occupied through every season, with no winter sun and little wind, and cannot be vacated" | Q3 E-12 |
| 221 | 3 | `05` L778 (Stage B row 60) "Silent in the pass"; L829 (row 100); L959 (Q-4): the observatory's focus | "carried at Phase 4 row 129 (L275) from §22 L2294–2301, focus TENTATIVE"; Q-4 becomes "keep the focus at TENTATIVE standing until §22's focus is settled?" | Q3 E-14 |
| 222 | 11 | P10 L300 (row 114) the Muster Room, "The one warm room everyone goes to if warmth fails"; P10 L350 (row 164) the Link Point, "The one place a resident sends and receives outward messages" | (a) "a warm room beside the Reserve where those near it go if warmth fails; how many is unwritten"; (b) "a place where residents send and receive outward messages through the relay; how many is unwritten". One scale error, counted once | Q3 E-15 |

*Datasheet differences (not gate FAILs; the live source governs; after-run list):* `Step_7.md` L3 (pointer cuts a sentence), L13 (Gate
4's partner rule inverted against `04` L144), L15 (Gate 6 substitutes unqualified against `04` L167), L19 (stale Review Panel pointer),
L31 (dated "snapshot" wording) and L31–32 (the older datasheets' 13.5 / 19.3 km², Q3 row 46), L33–35 (the `Step_-1` datasheet's addresses
sit off the live spec); `Phase_7.md` L17 (dated "not covered"), L28 (the held 10% sector), L35 and L44–46 (undated negatives), L37–39
(the superseded burden model) (Q1 rows 38–53; Q2 DD-1 to DD-15; Q3 rows 40–53).

## Flags

| # | Gate | Flag | Developer question (cited where already filed) |
|--:|---|---|---|
| 201 | 1 | Run 2's new §1 hits in phase files (for example P2 L187, L252; P4 L80, L240; P6 L248; P7 L319, L434; P8 L160; P9 L207, L240; P10 L356) are inheritance guards on the station's program, occupants or methods (`DR-25`, `DR-28`); none was read at source by any sub-unit | Q-201 (consolidates Q1 Q-9, Q2 Q-9 and Q-10, Q3 Q-2) |
| 202 | 1 | Ledger and method vocabulary in place claims ("booked", "unbooked", "the pull", "imposed") now counted case-insensitively in Phases 2–10 | Not a coverage defect; Q3 RF-1, RF-2; Step 9 plain-language note (HF row 220) |
| 203 | 3 | P4 row 83 "below freezing" against `DR-140` item 4 (no temperature written) | Filed: B2 Q-6 (SA §1 row 77); recommended "charging a cold cell does permanent damage" (Q3 row 97) |
| 204 | 3 | Firn about −58 °C at 10 m against a core store at about −50 °C (P10 rows 136, 175, 214; `06` row 38) | Filed: `05` L142, L179 (Q3 row 98) |
| 205 | 3 | P8 rows 30, 81 "before the made night's hour" without the one-or-several caveat (a wording lean) | Folded into erratum 201's after-run wording (Q2 HF-1) |
| 206 | 5 | The zero-human baseline (Phase 7 datasheet L37–38: coolant and siligel production in the city) against frame AS-4 (siligel shipped) | Filed: Q1 Q-2 (REQ-5 there); Q3 row 52 calls the burden model superseded, which points to AS-4 standing |
| 207 | 5 | Where discards land: the return haul's destination, and what the Ice Pit puts into ice that moves and that the city cores | Filed: Q3 Q-3; Q2 RF-4 |
| 208 | 5 | Phase 5 row 27 carries one fact belonging to another location (another location: not used) | Q2 RF-5; Terminal check |
| 209 | 6 | §22's held 10% sector against the baseline's upkeep and robot care | Filed: Q2 Q-2 |
| 210 | 6 | Catalog pairs: the Hub's parts and the stand-alone rows; siligel handed out or self-served; the Big Hall and the Muster Room; three off-clock rests; the Relay Room, Link Point and Line's Landing; the Record Vault and the Core Rooms; three reception points; the Charging Rooms and the Warm Rooms (DEC-1654) | Filed: Q3 Q-4 |
| 211 | 7 | No per-pick accounting; the 70–80% expectation cannot be computed | Filed: Q1 Q-4, REQ-6 (here REQ-202) |
| 212 | 9 | The pull on arrivals; a founder's return; the reserve; the lifting practice; the made night's out-of-step keeper; the burial ground's route back | Filed: Q1 RF-4 to RF-9, Q-5 |
| 213 | 9 | The fetch against chosen stillness | Filed: Q2 Q-4 |
| 214 | 9 | Membership by wintering: no written exit for the robot held by a closure, the member away at the closure, or the member who leaves | Filed: Q2 Q-5, Q3 Q-5 (one question; see disagreement 211) |
| 215 | 11 | See the Gate 11 section | Filed: Q1 Q-7, Q-8; Q2 Q-6, Q-7; Q3 Q-6, Q-7 (consolidated as Q-203) |
| 216 | C | The 6–8 cm snow range's upper end carried without its "comparable, unadopted" standing (P4 row 103; P8 row 45; P10 row 243) | Filed: SA Q-1 (Q3 row 168); see disagreement 207 |
| 217 | F | The orbital threshold: a relay to orbital structures against a census labeled for the era before orbit | Filed: frame Q-4 (Q1 row 135) |
| 218 | I | The inherited station plant under `DR-24` to `DR-26` fits no class; Step 1 never classed the institutions | Filed: Q1 Q-10; Step 1 Q-13 |

## What Gate 11 cleared and what it flagged

*The weakest gate on the list, run by the same faculty that reads the pass; reported as such (`04` L258). Density: 148,497 ÷ 15 =
9,899.8 and ÷ 21 = 7,071.3 per km², hand-checked at Extent L627 by all three sub-units (sweeps L2190–2192, unchanged in run 2). The area
was built from the population at the band's densities, so the division returns its own input: its zero is a construction, not a finding.*

**Flagged (union, deduplicated):**
- **FAIL:** the Muster Room and the Link Point as "the one" room or place for 148,497 (erratum 222) (Q3 rows 139–140).
- **Station-scale separation:** a ring of instruments "at a stand-off", separations of tens to hundreds of meters, inside a 15–21 km²
  extent at urban density (Q1 row 115, RF-11, Q-8).
- **The sealed town on a store:** the seasonal pulse and winter store, from station crews stocked for nine months, asserted of 148,497
  on one road with one stopping place (Q1 row 116; Q2 flag 1; Q2 Q-6).
- **Crew-scale singulars:** "the same company", "the store's level a gauge anyone could read", "every face in the warm room", the company
  of a dark (Q2 flag 1, Q-7; Q3 row 142, Q-6); the self-served draw point (Q3 row 141); other P10 C(1) rows unchecked (Q3 RF-7).
- **No vehicle written** for a season's store and a city-wide lift (Q3 row 143, Q-7).
- **The deposit's tonnage,** 270,000–504,000 t of snow a year on the footprint (Q1 row 118, RF-10).
- **62,213 astronomy workers** against real crews of about 85–100 per facility (Q1 row 119), guarded by the broad reading (P7 row 4).
- **"Nobody stands about outside"** against its own canon quotation (Q1 row 117).
- **Upkeep at raw flat national rates** in the hardest conditions (Q2 flag 3); **the national road cut for humans** resting on an inference
  about the corridor's height (Q2 flag 4).

**Cleared:** no breath, food or oxygen for residents (canon); warmth as the scarce thing; altitude costing a resident nothing; outdoor
work in short bouts; the glove's trade; carried things waiting out condensation; a whole-city charging night as national canon; about 58 in
100 not in astronomy; the burial ground inside the city (rulings); no origin row a majority (15.09%); one carer per about 80 residents
(1,856); the free share as heads, not hours; the Warm Rooms as many rooms; the commute as exposure, never as a distance from the built
extent; withholding warmth as maiming and sanction pricing; privacy costing warmth; materials in cold; a human unable to pass the city's
stretch of Hwy 37 (as behavior); the Hub, Arrivals House, Key Desk and Watch Room at their scope; warm rest priced against monthly means of
−34.9 to −64.2 °C; the snow surface rate (disagreement 207). *Whose behavior:* every row flagged or cleared describes robots or equipment;
none a human (Q1, B's note).

## The standout (Gate 8)

**The human split:** *one property of the site, an altitude and cold lethal to a human body while the altitude costs a robot's body
nothing, stops every living human at the city's edge and holds inside that edge the dead of the only humans who ever lived there, the node
period's, to whom the city's robots owe a burial by their own standard* (SA §7, `05` L445–448, as Q3 quotes it). Its sharpest wording
in the pass: "contact without presence for the living, presence without contact for the dead" (P9 row 71).

**Why this one.** (1) It is the only candidate every sub-unit put forward: Q1's buried humans (Phase 2 rows 91, 103, 107), Q2's
alternative (P6 row 74, "a burial that only those not of their kind can tend"), Q3's and Step 5's strongest finding. (2) It fails the swap
on every partner in all three sub-units (Q1 row 88; Q2 Gate 4; Q3 row 99): a real station admits its own people and buries none it can
never admit. (3) It joins three independent roots (G2's lethality; G4's early humans, `DR-147` item 2; G8's robot-only composition) and
costs the pass no invention: form, rite and monument stay reserved (`DR-148`, `DR-149`). (4) Step 6 found it the least exposed finding
(`06` row 37). **Its limits, recorded:** its ground is canon given by ruling, so the pass's own contribution is the consequence, not the
fact (Q2 RF-6); its one exposed leg rests on an absence at the visitor scale (SA §7; SB §1); the burial ban's missing route back for living
humans is held under `DR-149` (Q1 RF-9, Q-5). **Runners-up, kept:** the spine's two-kind standing cost (warmth fails loudly and at once;
the record lapses silently and for good; Q1 row 97), which organizes every later phase; "sunless is not dark" (Q1 row 99). **Not chosen:**
membership by wintering (Q2's pick), because Q3's swap found it the weakest finding under the swap (disagreement 202).

## Disagreements between sub-units

| # | Point | Sub-units | Settled | How |
|--:|---|---|---|---|
| 201 | Gate 2 verdict on "upkeep is the commonest work" | Q2 PASS, quoting P4 row 128 "the commonest day" as general-first; Q1 PASS (58 in 100 not in astronomy cleared); Q3 FAIL | **FAIL** (erratum 215) | Arithmetic, on figures every sub-unit used: 62,213 ÷ 148,497 = 41.9%; 44,809 ÷ 148,497 = 30.2%. The count 58 in 100 holds; "commonest" does not. Q1's and Q2's clearances stand for what they cleared (the 58-in-100 count) |
| 202 | Gate 8 standout | Q1 between the buried humans and the two-kind standing cost; Q2 membership by wintering (P6 row 74 alternative); Q3 the human split | **The human split** | The one candidate all three name; membership by wintering is Q3's weakest under the swap (row 104) and survives a winter-over station almost unchanged |
| 203 | Gate 1 verdict | Q1 FLAG; Q2 PASS; Q3 FAIL (on the instrument) | **FAIL, on Step 7's instrument** | The narrowest rule; all three agree coverage is answered in every file; run 2 has since met most of the instrument requests (Gate 1 note above); whether the label should lift is Q-202 |
| 204 | Gate I verdict | Q1 FLAG; Q2, Q3 PASS | **FLAG** | Q1's grounds (the unclassable station plant; Step 1's missing classification) lie in Q1's files only and are not answered elsewhere; every count is under 3 : 1 on every reading |
| 205 | Gate 11 verdict | Q1, Q2 FLAG; Q3 FAIL | **FAIL** | Q3's "the one" rows are station singulars at city scale; Q1 and Q2 flag the same error class elsewhere. Narrowest |
| 206 | The datasheet's 26.8% / 44.6%: its cause | Q1 row 46: 37.5% of the old distinctive tier, 0.375 × 71.4; Q3 row 48: the pre-recount halves on 123,449, 33,054 ÷ 123,449 | **Both true; one arithmetic** | 123,449 × 0.714 × 0.375 = 33,053.5, so 26.78% either way: a share of the old 71.4% tier is base-free. The corrected statement (erratum 206) is the same on either reading |
| 207 | The 6–8 cm snow figure | Q1 cleared (18–24 mm over 0.300–0.310); Q2 "not reproduced from figures on this list" (Q-8); Q3 cleared (row 149), and flagged its standing (row 168) | **Reproducible; standing flagged** | Q2's list lacked Step 3's measured 24 mm mean; 24 ÷ 0.30 = 80 mm closes it (Q1, Q3). Q2 Q-8 is answered; the 8 cm end's "comparable, unadopted" standing stays (flag 216) |
| 208 | Warmed charging places and warm rest rooms (Q1 RF-3, Q-3) | Q1 candidate; Q2 one institution under three names; Q3 one on Phase 4's reading (DEC-1654) | **One institution** | All three agree; the naming is DEC-1654's |
| 209 | Whether any file states the Part III.4 substitutes | Q2 HF-2: no file says so in words | **Stated** | Q3 quotes `06` L85–87: "Substitutes 3 and 4 were run ...; substitute 1 is deferred and substitute 2 is not run". Q2 had no `06` on its list |
| 210 | The denial rule's reach | Q1 errata for three lines inside findings, guard lines to the developer (Q-9); Q2 no erratum for P7 L233–234, P6 row 75 (Q-9, Q-10); Q3 no for P9 L168 (Q-2) | **One line, one test** | Erratum where a line inside a finding names the station beside a composition row or the top tier's ground (203–205): that ties the operator to a nation. Developer question where a line restates `DR-19`, `DR-25` or `DR-28`, names no nation and explains no form (Q-201). Not contradictory: different line types |
| 211 | Membership's exit | Q2 Q-5 (member away at the closure); Q3 Q-5 (robot held; member who leaves) | **One question** | The same mechanism; Q3 Q-5's recommended answer (record the absence only) is the narrower and is carried |
| 212 | The made night as a warmth schedule under Gate 9 | Q1 row 105 fires (RF-8); Q3 row 133 holds as conditional | **Fires, on contested ground** | Both record the out-of-step keeper charging alone at a higher cost with no remedy written; the narrower reading keeps the fire |
| 213 | The fetch under Gate 9 | Q2 fires (the resident who chose to stay out); Q3 row 130 holds (the robot out at the hour of rest) | **Both true** | Different decided-against parties; Q2's fire stands for the chosen stay |
| 214 | Where the `Phase_7.md` lag is counted | Q1 Gates 0 and C; Q2 Gate C; Q3 Gate C | **Once, erratum 206, at Gates 0 and C** | Q2 HF-1 asked for a single count |
| 215 | Hwy 37's season: Gate 0 or Gate 3 | Q2 Gate 0 (Erratum 1); Q3 Gate 3 (E-13) | **Erratum 207, Gate 0, cross-referenced from Gate 3** | An open item resolved elsewhere is Gate 0's own target (Q2 split 1) |
| 216 | The shared axis wording of Phase 3 and Phase 10 | Q3 records it once under Gate C (Q-8); none elsewhere | **Gate C, once** (RF-205) | Q3 Q-8's recommendation adopted; cross-referenced from Gates 0, 3, 6 |

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 201 | **Step 8** | Errata 201–222 as facts in the Review Panel's brief |
| 202 | **Step 8** | The standout (the human split) and its absence leg, for the Lover faculty's question; the burial ground's route back (Q1 RF-9) |
| 203 | **Step 8** | Weakest under the swap, for the Passer-Through and the Neighbor: Phase 3 rows 120 and 127; P8 row 92, then P7 row 94; the closure shared / membership by wintering |
| 204 | **Step 8** | Gate 9's fires: membership's exit (Q-204's subject), the fetch against chosen stillness, the reserve, the lifting practice, the made night's out-of-step keeper |
| 205 | **Step 8** | Gate 11's flagged and cleared lists above, so a later external catch can be checked against what this gate looked at |
| 206 | **Step 8** | The keepers' 52.4% (Q3 RF-3) for the general-population positions; keys and the go/no-go call with no decided-against side written (Q3 RF-6) |
| 207 | **Step 9** | Record every erratum as PROPOSED, never applied mid-run; the after-run correction list: erratum 206's files, the datasheet differences above |
| 208 | **Step 9** | Do not insert `06` §3's Axis cell until P3 Q-7 is ruled (erratum 211) |
| 209 | **Step 9** | Recording law: run 1's instrument limits (case; the "station" forms; no tower control) and run 2's answer; the terms still missing (RF-203) |
| 210 | **Step 9** | Plain-language notes: ledger and method vocabulary in place claims ("booked", "unbooked", "the pull", "standing cost", "imposed"; Q3 RF-1; Q1 row 159); game vocabulary in place files (Q3 RF-2) |
| 211 | **Step 9** | P9 rows 9, 13, 14 state their counts with no basis beside them; add "raw §22 shares on flat national working values" (Q3 row 192) |
| 212 | **Step 9** | Gate 3 closes Phase 4's contradiction role here, with errata 201, 207–210, 213, 215, 217–219 open |
| 213 | **Terminal check** | Gate 6's against-siblings half |
| 214 | **Terminal check** | Gate 4's weakest findings (Phase 3 rows 120, 127; P8 row 92; P7 row 94; membership by wintering), and the findings Q3's partner (b) did not break |
| 215 | **Terminal check** | `06` RF-3 (eight of ten axes on one property); Phase 3's and Phase 10's shared axis wording (RF-205) |
| 216 | **Terminal check** | Phase 5 row 27's counterparty fact (Q2 RF-5); the Phase 7 datasheet's L30 comparative of orbital reach; contract RF-9; the measures Phase 5 dropped (its L381) |
| 217 | **Terminal check** | P9's originated rows 54, 58, 71 |

## Questions for the developer (Q)

| # | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-201 | **Gate C, one test for all three sub-units:** do lines that deny the real station as a ground without tying it to any nation (method and disposition guards: contract L247, L467; Step 1 L98; am. L405; Phase 2 L159; Phase 6 row 75; Phase 7 L233–234; Phase 9 L168; and run 2's new inheritance-guard hits, flag 201) fall under runbook L2944's denial rule? | No erratum for them; in the final text prefer citing `DR-19`, `DR-25` or `DR-28` alone, with no sentence about the station. Errata 203–205 stand regardless, because each ties the station to a composition row or the top tier's ground. Reword contract L247's persistence test to "what the city took up from the inherited plant and what began with the city" (Q1 Q-9). Supersedes Q1 Q-9, Q2 Q-9 and Q-10, Q3 Q-2 |
| Q-202 | **Gate 1:** a FAIL Q3 placed on Step 7's run-1 instrument, which run 2 has since answered for case, the "station" forms and the tower control: does it stand as the pass's Gate 1 verdict? | Keep FAIL in this record, labeled "on Step 7's instrument, not the pass", as the narrowest rule writes it; record run 2's answer beside it; ask for the remaining terms (REQ-201) before Step 9 records the gate |
| Q-203 | **Gates 11 and F, one scale question:** at 148,497 on about 15–21 km², should the pass's station-scale texture (the ring of separation, the sealed town on one store, "the same company", "every face in the warm room", the company of a dark, the singular rooms) be read at city scale? | Yes, after the run: "the store", "the warm room" and the company of a dark as city-wide categories held by those near each one, never one for the whole city; separation written "at a distance not yet sized for a city of 148,497"; the store held scale-conditional beside the continuous-line form, adopting neither. Consolidates Q1 Q-7, Q-8; Q2 Q-6, Q-7; Q3 Q-6, Q-7 |
| Q-204 | **Gate 9:** under membership by wintering, may a robot held by a closure leave at the reopening; is a member away at the closure still laid in for; does a member who leaves stay of the city? | Record only the absence beside P9 rows 43, 54 and P5 row 72: "the reopening is her way out; whether membership outlasts absence or leaving is not written"; answer after the run with the closure's length. Consolidates Q2 Q-5, Q3 Q-5 |
| Q-205 | **Gate 8:** is the human split the pass's single standout? | Yes, with the spine's two-kind standing cost carried as runner-up; supersedes Q2 Q-3 |

## Reserved findings (RF)

| # | Finding |
|---|---|
| RF-201 | The pass's strongest finding rests on canon given by ruling; what the pass adds is its consequence for the living and the dead (Q2 RF-6). A Panel that asks "what did the pass find, not inherit" should be met with the consequence, not the fact |
| RF-202 | Three sub-units, one error class: every Gate 11 flag and the Gate F band slip are the same station-to-city scale transfer, from comparables of a few dozen people (Step 3; G7 units) to a city of 148,497. Counted once, at Gate 11 |
| RF-203 | Run 2's vocabulary term list, as printed, still omits shadow, quadrant, third order, stake, the general answer, gameplay, written away from it and the chosen half (Q3 REQ-5's list); their zeros are unverified |
| RF-204 | Run 2's §1 hits in phase files beyond those any sub-unit read in context (flag 201) were seen here only as 220-character excerpts; none showed an assertion or denial explaining a form by the builder, but none was read at source |
| RF-205 | Phase 10's catalog axis is one of Phase 3's three held axis wordings; inside one location two phase axes may collapse into one (Q3 RF-8) |
| RF-206 | Gate 7 cannot be closed inside Step 7: the per-pick record, if it exists, lies in the unit, group and bundle files, which no Step 7 sub-unit had on its list |

## Requests (REQ)

| # | To | Request |
|---|---|---|
| REQ-201 | Orchestrator | Add the missing vocabulary terms (RF-203) to the sweep, with a known positive for each, before Step 9 records Gate 1 |
| REQ-202 | Orchestrator | The per-pick changed / ornamented / withheld / omitted accounting from the unit and group files, with the share that changed a finding and a number for bundle 3's "several" (Q1 REQ-6); if none exists, Gate 7 becomes FAIL with the fix "compile the per-pick table" |
| REQ-203 | Orchestrator | Read in context, at source, run 2's new §1 hits in Phases 2–10 and Steps 5–6 (RF-204), and file any that is not an inheritance guard under Q-201 |
| REQ-204 | Orchestrator | Still open from the sub-units: Step 3 L166's "whole pick list" against the coverage tracker (Q1 REQ-1); `DR-151` at its source (Q1 REQ-2); `01_Burden_Scoring_Model.md` L100–113 (Q1 REQ-5); Extent L631 and the spec's own area (Q2 REQ-1; Q3 REQ-1, REQ-2); `Step_-1.md`'s boundaries for Gate F (Q2 REQ-2; Q3 REQ-3); P3 L152's continuation (Q3 REQ-4); the frame's Phase 0 block (Q2 REQ-6); the Phase 5 spine block (Q2 REQ-7) |

*Note above the PROOF blocks: no positional line below carries a forbidden name, so no EXEMPT line is needed.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: ⛔ **against-siblings half is TERMINAL, not run in-run.**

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
QUOTE: **This is the weakest gate on the list and it should be reported as such.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q1.md
LRANGE: FULL
LINES: 709
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q1: the Step −1 contract, the frame, Step 1, the spine, the Step 2 amendment, Step 3, Phases 2 and 3
LMID: pick as changed, ornamented, withheld or omitted, or gives the share that changed a finding,** so the 70–80% expectation cannot be
LLAST: | 236 | Am. row 239's omission of the Phase 7 datasheet | a lag | — | `DR-147` L2101 covers the datasheets in general | The ruling covers them; the after-run list should name it | Both true |
QUOTE: The synthesis (Q4) chooses the standout between rows 96 (A, B) and 97 (C).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q2.md
LRANGE: FULL
LINES: 751
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q2: Phases 4 to 8
LMID: 
LLAST: | 12 | Gate 4 partner rationale | the partner most likely to expose a shared answer | the partner most likely to let a finding survive | the same as A | **one partner, stated by the source's rule** (most likely to survive the swap) | The same partner on every side; the source's wording governs (DD-2) |
QUOTE: Which single standout the synthesis writes is a developer question (Q-3).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07.1_Step7_Gates_Q3.md
LRANGE: FULL
LINES: 805
L1: # Kunlun — ULM Step 7 (QA: the gates), sub-unit Q3: Phase 4 again (Ordinary Life read last), Phases 9 and 10, Step 5 and Step 6
LMID: P10 L352 (row 166): Line's Landing: "Where the city's line upward begins"
LLAST: | 270 | P9 row 35's proposed wording (E-11) | corrected by the cold in the crossing customs, and led to the clock's hour | the same, "by a keeper" | — | A's wording | "By a keeper" names an agent the pass has not written |
QUOTE: **Verdict: FAIL** (erratum E-15: the Muster Room and the Link Point, one scale error counted together). Flags: Q-6, Q-7.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps_run2.md
LRANGE: FULL
LINES: 2193
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance
LLAST: ```
QUOTE: POSITIVE CONTROL (run 2): the same pattern over the city spec, a file known to carry the name: 2 lines (a nonzero count proves the scan can find a hit)