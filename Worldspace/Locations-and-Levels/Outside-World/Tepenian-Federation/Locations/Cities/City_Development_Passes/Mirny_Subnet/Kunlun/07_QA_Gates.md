# Kunlun — ULM Step 7 (QA: the gates), the synthesis (Q4): one gate record for the whole pass

| Field | Value |
|---|---|
| Unit | Step 7, the synthesis (Q4): one verdict per gate for the whole pass, from sub-units Q1, Q2 and Q3 |
| Date | 2026-12-02 |
| Run mode | WARM (no graph tool, `DR-145` item 2) |
| Readers | Three independent readers, A, B and C, on one frozen brief (`Kunlun_Run_Briefs/step_7/T8_brief_07_Step7_Q4.md`) |
| Round 2 | UNANIMOUS on the first run |
| Round 3 | six CONSISTENT |
| Merge | By the merge rule (`PRE-TRIP_INSPECTION_RECIPE_TRIAL.md` L670–692): contradiction → the narrowest current view, split named; no contradiction → union, credited |
| Status | **PROPOSED; not declared complete.** Every recommended answer is PROVISIONAL. No pass file was edited. |

*Kunlun is described on its own terms. No other location is named, ranked or used as a baseline; the only relations written are the ones
Kunlun's own lines give (Hwy 37 and the one neighbor on it, unnamed). The national tower is referred to by its role only.*

*Citation convention.* The three sub-unit files are Q1, Q2, Q3; their items are cited with a slash: `Q1/e6` (Q1's erratum 6), `Q3/E-5`,
`Q2/RF-4`, `Q1/Q-9`, `Q3/REQ-5`, `Q2/HF-2`, `Q3/row 52`. Pass files: P2–P10 (Phases 2–10), spine (`02_Spine.md`), am. (the Step 2
amendment), contract (the Step −1 input contract), frame (`00_Frame.md`), `05` (Step 5; SA, SB its Stages A and B), `06` (Step 6). Run 2
of the sweeps (`.t8_Step7_sweeps_run2.md`) is cited as "sweep L<n>". **This file's own series**, each numbered once in order of first
appearance: errata 1–23; flags F-1 to F-24; disagreements between sub-units D-1 to D-25; handed-forward rows H-1 to H-21; questions Q-1
to Q-9; reserved findings RF-1 to RF-13; requests REQ-1 to REQ-12; single-reader finds FB-1 to FB-33; splits between readers SP-1 to SP-18.
**Source column ("Src"):** each item's number in the readers' own ranges, reader A 1–100, reader B 101–200, reader C 201–300.

## Canon opened

| # | Entry | Admitted span | Lines | Status |
|--:|---|---|--:|---|
| 1 | `Kunlun/Datasheets/Step_7.md` | FULL | 39 | ✅ OPENED by A, B and C, first (citation-only datasheet; the live source governs where it differs) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2936–2977 | 42 | ✅ OPENED by A, B and C (Step 7's live lines; L2944, the denial rule) |
| 3 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 96–422 | 327 | ✅ OPENED by A, B and C (Parts I and II; every gate) |
| 4 | `Kunlun/07.1_Step7_Gates_Q1.md` | FULL | 709 | ✅ OPENED by A, B and C |
| 5 | `Kunlun/07.1_Step7_Gates_Q2.md` | FULL | 751 | ✅ OPENED by A, B and C |
| 6 | `Kunlun/07.1_Step7_Gates_Q3.md` | FULL | 805 | ✅ OPENED by A, B and C |
| 7 | `Kunlun/.t8_Step7_sweeps_run2.md` | FULL | 2193 | ✅ OPENED by A, B and C; raw output read whole; lines naming other places read as raw output only, nothing carried |

- **List and brief:** the list file and the brief agree on seven entries, their order and spans. Entry 1 sits at `Kunlun/Datasheets/Step_7.md`
  (the brief names it `Step_7.md`; the list governs; same file).
- **Settlement reads off the list (brief §3: a pass file a sub-unit cites, at most 60 lines, logged):** reader A, `05_Reconciliation.md`
  L368–372 (cited by Q3/row 52 as L370) and `04_Phase_04_Ordinary_Life.md` L227–231 (cited by Q3/E-5 as L229); reader B,
  `04_Phase_09_Populations.md` L168 (cited by Q3/Q-2) and `04_Phase_03_Surface_and_Texture.md` L344 (cited by Q1 Gate 2); reader C, none.
  One Read each. **REFUSED:** nothing.
- **Merge writer:** read the brief, the three reader outputs, the three Round 3 replies and the merge rule (L653–692). Opened no list
  entry and no pass file: every contradiction below was settled on the readers' own records and their Round 3 replies.
- **Process (recorded, not copied):** readers A and C piped `sed -n` output through `cat -A` or `cut` for display, to check line ends on
  positional lines (A's reading log omits it); reader B's attempt was refused by the permission layer and redone with plain `sed -n`. No
  file content was searched, no reader ran a command on its own output file, and no content in this record rests on it.
- **Datasheet differences (not gate FAILs; the live source governs; for the after-run list, handed to Step 9 below):** `Step_7.md` L3 (a pointer cuts a sentence);
  L13 ("Pick the partner most likely to fail it", against `04` L144's "most likely to survive the swap"); L15 (Gate 6's substitutes
  unqualified, against `04` L167's restriction to substitutes 3 and 4); L19 (a stale Review Panel pointer to a file name no file has); L31
  (dated "snapshot" wording) and L31–32 (the older datasheets' 13.5 / 19.3 km² area, Q3/row 46); L33–35 (the `Step_-1` datasheet's
  addresses sit 11 lines off the live spec, Q1/row 45). `Datasheets/Phase_7.md` L17 (dated "not covered"), L22 and L25 (erratum 6), L28
  (the held 10% sector, `DR-148` item 3), L35 and L44–46 (undated negatives), L37–39 (the burden model, superseded at `05` L370, as reader A read it at source). All
  three sub-units record these (Q1/rows 38–53; Q2/DD-1 to DD-15; Q3/rows 40–53). The datasheet agrees with `04` L292–297 and runbook L2938
  on the gate set: twelve carried, five new, seventeen (B).

## Gate verdicts, whole pass

*Rule (brief §3): the narrowest sub-unit verdict; one FAIL anywhere is a FAIL; a FLAG anywhere with no FAIL is a FLAG; PASS only where every
sub-unit that ran it passed; a gate one sub-unit did not run is credited to the one that did. All three readers return the same verdict on
every gate.*

| Gate | Whole pass | Q1 | Q2 | Q3 | Why (one line) | Src |
|---|---|---|---|---|---|---|
| 0 Completion claim | **FAIL** | FAIL | FAIL | FAIL | No file claims completion; open lists and self-checks lag what was resolved (`DR-147` to `DR-149`, Hwy 37's season, `06`'s own list, P4 row 185, P10 L756): errata 1–6 | A, B, C |
| 1 Coverage | **FAIL** (on Step 7's instrument) | FLAG | PASS | FAIL | Every phase and step answered; run 1's sweeps failed known positives (case; "the station" forms; no tower control); run 2 mends those three and still misses four known positives (RF-1; REQ-1). The FAIL lies on Step 7's run-1 instrument, not on a pass file (Q-1; Q-2) | A, B, C |
| 2 General population | **FAIL** | PASS | PASS | FAIL | "Upkeep is the commonest work" at about 3 in 10 against astronomy's 41.9% on the pass's own count; the keepers called a scoped minority at 52.4%: errata 7–8 | A, B, C |
| 3 Internal contradiction | **FAIL** | FAIL | FAIL | FAIL | Ordinary Life read last (Q2, Q3): eleven wording and standing conflicts, errata 5, 9–18; none overturns a finding (RF-2) | A, B, C |
| 4 Swap test | **PASS** | PASS | PASS | PASS | Real-world and generic partners only; the weakest under the swap recorded in every sub-unit (RF-3) | A, B, C |
| 5 Cross-location consistency | **FLAG** | FLAG | FLAG | FLAG | Flows cohere with the industry datasheet; where discards land is unwritten; the import side is unwritten; one counterparty fact carried | A, B, C |
| 6 Duplicate institutions (within) | **FLAG** | NOT RUN (candidate handed on) | FLAG | FLAG | The held 10% sector against the baseline's upkeep; eight catalog pairs. Substitutes 3 and 4 run, 1 deferred, 2 not run (`06` L85–87). The against-siblings half is TERMINAL | A, B, C |
| 7 Research accounting | **FLAG** | FLAG | NOT RUN | NOT RUN | Credited to Q1, the only sub-unit that ran it: no per-pick changed / ornamented / withheld / omitted record on any admitted line; Step 3 L183's "several" is not a count (RF-4; Q-3; REQ-2) | A, B, C |
| 8 Standout recorded | **PASS** | PASS | PASS | PASS | The human split, put forward in its own words by every sub-unit; it rests on canon given by ruling (RF-5; Q-4) | A, B, C |
| 9 Asymmetry (second run) | **FLAG** | FLAG | FLAG | FLAG | Fires on membership, admission and reserve mechanisms this pass wrote, in every sub-unit; each recorded, nothing invented (RF-6; Q-5) | A, B, C |
| 10 Review Panel | **NOT RUN** | NOT RUN | NOT RUN | NOT RUN | Step 8 | A, B, C |
| 11 Plausibility | **FAIL** | FLAG | FLAG | FAIL | One scale error seen by all three: station-scale forms asserted of 148,497; two "the one … everyone" lines fail (erratum 19); every other flag is the same error class (RF-7; Q-6) | A, B, C |
| C Canon, federated | **FAIL** | FAIL | FAIL | FAIL | The `DR-147` applied-list lag (erratum 6); three station-builder lines inside findings (errata 20–22) and a fourth settled here (erratum 23); Step 6's axis cell (erratum 1) (Q-7) | A, B, C |
| F Frame integrity | **FLAG** | FLAG | FLAG | FLAG | Type, status and temporal frame hold; the band's slip to station-scale texture is Gate 11's, counted once there; the orbital threshold open (the frame's Q-4) | A, B, C |
| I Inheritance classification | **FLAG** | FLAG | PASS | PASS | Every count far under 3 : 1 (Phase 9's own tags 3 : 27); the inherited station plant fits no agreed class (Q1/Q-10); Step 1 never classed its institutions | A, B, C |
| P Parent reconciliation | **N/A** | N/A | N/A | N/A | Runs on a parent's pass; Kunlun has no written children; its decomposition is deferred (`DR-4`) | A, B, C |
| G Generator honesty | **PASS** | PASS | PASS | PASS | G2, G3, G4 independent; profiles before comparison; CF-1 to CF-9 mined; nulls kept; deficits researched after the profile | A, B, C |

**Gate 6, the in-run substitutes, stated as `04` L167 requires (Q2/HF-2):** substitutes 3 (real-world comparables) and 4 (the
generator-conflict method) were run, in every phase's peer-free test and in the spine's CF-1 to CF-9; substitute 1 is deferred; substitute
2 is not run. Step 6 says so in its own words at `06` L85–87, as Q3 quotes it; Q2's files (Phases 4–8) do not, and Q2 had no `06` on its
list (settled below as a disagreement between sub-units).

**Gate 1, run 2 against run 1 (entry 7, cited by line, not pasted again):**
- **§1, station-builder terms:** run 1 printed 277 lines; run 2, with "the station" forms, prints 654 (sweep L661). The known denials run 1
  missed are now hit: Step 1 L98 (sweep L48) and spine L169–170 (sweep L374–375). Q1/RF-1 and Q2/RF-1 are closed for this term list (RF-8).
- **§1, new hits in pass files read in context by no sub-unit:** spine L164, L177; P2 L187 (row 70), P2 L252 (row 94, "the real station's
  people bridged nothing"); P3 L294, L297; P4 L80, L240; P5 L77, L179, L513; P6 L248, L281, L329; P7 L319, L434, L530; P8 L160; P9 L207,
  L225, L240, L520; P10 L356; `06` L121 (sweep L372, L376, L658 among them). As displayed (220 characters), most name the station only as
  inherited plant, records or methods (`DR-24` to `DR-26`) or as no prior population (`DR-28`); P2 L252 is denial-shaped (RF-9; REQ-3).
- **§2, vocabulary:** run 1 658 hits; run 2, case-insensitive with more terms, 1,486 (sweep L2151). Now hit: spine L135–139 (sweep
  L1693–1697); "the pull" at P9 L169 and "booked" at P9 L185 (sweep L2009–2010); "deficit address" at `06` L163 (sweep L2147). The pass's
  own ledger words now surface across Phases 2–10 (RF-10). **Still missed, known positives:** P4 L184 ("Written away from it"), P4 L378
  and P9 L395 ("the gameplay"), P9 L268 ("a player robot"): none is among section 2's Phase 4 or Phase 9 hits (sweep L1895–1917,
  L2008–2024). Run 2 prints no term list (its §2 header gives only "file:line:term"); no hit carries these terms (RF-1).
- **§3 and §4:** unchanged from run 1. All 16 American English hits and all 25 other-location lines sit in Step 3 bundles, the readiness
  check and the log (sweep L2155–2181); none in a phase or step file, and none read in context at Step 7 (RF-11; REQ-4).
- **§5, the tower name:** "TOTAL 0 lines in the pass files", now with a positive control of 2 lines on the city spec (sweep L2185–2186):
  the zero stands. Q1/REQ-3, Q2/REQ-4 and Q3/REQ-6 are met; Q3/REQ-5 in part.
- **§6, density:** as run 1 (sweep L2189–2192); see the Gate 11 section.

## Errata

*Every FAIL from the three sub-units, deduplicated: one row per error, 22 from the sub-units plus one settled in this synthesis. Each with
its source lines and its corrected statement, PROPOSED, credited. **These enter the Review Panel's brief as facts.** None is applied
mid-run (`DR-147`'s consequence row, rulings L2101, as the sub-units read it). Every figure carries its basis beside it.*

| # | Gate | Source line(s) | Now | Corrected statement, PROPOSED | Credit | Src |
|--:|---|---|---|---|---|---|
| 1 | 0, C | `06` L185, L189 (row 69, the §3 Axis cell) | "the city is its own weather", one of Phase 3's three held wordings (P3 L151–152, P3 Q-7, DEC-1317) | "held: three provisional wordings (P3 L151–152; P3 Q-7); the choice is the developer's"; record that one of the three is Phase 10's own axis (RF-12); not inserted at Step 9 until ruled (Q3/Q-1) | Q3/E-1 | A 1 · B 104 · C 211 |
| 2 | 0 | `06` L401 (S-1), L318 (Q-6), L296 (HF 101), L282 (row 92) | still "pending" though the same file's L344 records REQ-4 answered | S-1: "Phase 3's row supplied: the axis is held in three provisional wordings; the choice is the developer's"; Q-6 answered except the choice; HF 101 "check" only; row 92 "held in three wordings, not departed from" | Q3/E-2 | A 2 · B 105 · C 212 |
| 3 | 0 | P4 L370 (row 185) | "never writes the made night as settled to one night", false of P4 rows 84 and 119 | "rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 9 is applied" | Q3/E-3 | A 3 · B 106 · C 213 |
| 4 | 0 | P10 L756 | "No contradiction with Phases 1 to 9 was found." | "No contradiction was found by this phase's own check; Step 7 found the wording defects listed in its errata." | Q3/E-4 | A 4 · B 107 · C 214 |
| 5 | 0, 3 | P4 L106 (row 23), L223 (row 100), L294 (row 143), L349 (row 176), L413 (row 208) | Hwy 37's dark-season closure kept "provisional" after Phase 5 rows 16, 112 and Step 5 (SA §1 row 56) made it canon | "The closure's season, through the deep polar night, is canon (Highways L174, via Phase 5 rows 16, 112; Step 5 SA §1 row 56); its length and who closes it are unwritten; the store's form stays provisional." Counted once at both gates | Q2/e1, Q3/E-13 | A 5 · B 103 · C 207 |
| 6 | 0, C | `Datasheets/Phase_7.md` L22, L25; spine L151, L157, L296–299, L306–309, L316, L329, L362–364, L383, L393, L396, L465, L487; contract L97, L224; frame L322 (G0-10); `Step_1_and_2` datasheet L32–33; spec L91, L179, L215 and the census lines (as Phase 2 rows 33, 126 and Q1/rows 120–124 record them) | `DR-147` items 1–2 applied in the pass but not in these lines: L22 "Mandate 26.8% / Free 44.6%" and Half B 28.6 / 0.0 / 71.4; L25 the two-thirds figure 44,072 (35.7%); the spine's national 0.0% / 69.8% and open CF-4; the early humans left open | **L22:** §22's live table governs (`DR-147` item 1, rulings L2100): baseline 30.2% (44,809), mandated 26.2% (38,883), free 43.6% (64,805), on 148,497 (*basis:* §22's raw sector shares at flat national working values; 38,883 = 0.375 × 103,688); Half B's live 30.2 / 0.0 / 69.8 given, the old 28.6 / 0.0 / 71.4 kept only as a superseded quotation. **L25:** the two-thirds figure 51,844 each, 34.9% of 148,497 (*basis:* §22's raw shares at flat national working values; 103,688 × 0.75 × 2/3). The old 26.8% is 0.375 × 71.4 on the pre-robot-term tier, base-free; 44,072 is the datasheet's own figure on the pre-recount 123,449. **Elsewhere:** beside each stale spine line a pointer to the amendment row that supersedes it (am. rows 132, 137, 147, 148, 155–158), subject to Q1/Q-1; contract L97 and frame G0-10 marked answered by `DR-147` item 2; the after-run list names the Phase 7 datasheet and the other files (`DR-147`, rulings L2101). Counted once | Q1/e6, Q2/e6, Q3/E-16 | A 6 · B 101 + 102 · C 206 |
| 7 | 2, 3 | P4 L229 (row 106), L274 (row 128), L375 (row 190), L413 (row 208); P9 L220 (row 33); P10 L459 (row 263), L742 (row 498) | "Upkeep is the commonest work."; "the commonest day"; the ordinary resident drawn from upkeep, never from the observatory; against P4 row 77's own counts: astronomy 62,213 (41.9%), baseline 44,809 (30.2%) (*basis:* raw §22 shares at flat national working values; 62,213 = 0.60 × 103,688) | "About 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; P10 row 263 "the upkeep hand (about 3 in 10 residents)"; never write upkeep as the largest sector (Q3 SA Q-2). Phase 3 L344, which states both figures and calls upkeep "the commonest working texture", is the reading this correction adopts and is not an erratum (RF-13). Its reach to P7 row 9 is open (Q-8; REQ-5) | Q3/E-5 | A 7 · B 108 · C 215 |
| 8 | 2 | P10 L471 (row 275); P9 L393 (row 85) | the keepers written as a scoped minority who dress to go in to work | "a scoped trade: its two sectors hold about 52 in 100 residents by headcount, 77,766 of 148,497 (*basis:* raw §22 shares at flat national working values; 62,213 + 15,553 = 0.60 and 0.15 × 103,688), read broadly (instrument care, data, records); those who dress to go in to the cold rooms are fewer, with no share written"; P9 row 85 states the 52.4% and its broad reading | Q3/E-6 | A 8 · B 109 · C 216 |
| 9 | 3 | P3 L345 (row 152), L388 (row 172), L212 (row 77's heading only); P2 L309 (row 113); P4 L202 (row 84), L256 (row 119); P5 L267 (row 72); P10 L218 (row 78), L549 (row 348) | the shared night written as one settled night, while P3 row 144, P4 rows 83 and 170 and am. row 129 hold it unsettled | Each line carries row 144's standing: "the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled: P3 row 144; P4 Q-2; am. row 129)"; P4 row 119 "the city dreams at the hour its clock sets (one night or several, unsettled)", "all at once" struck; P5 row 72 "at the hour the clock sets for her"; P10 rows 78, 348 add "(conditional: one night or several; DEC-1514)" as row 345 does. P8 rows 30, 81 take the same caveat (a wording note, Q2) | Q1/e1, Q2/e5, Q3/E-7 | A 9 · B 110 · C 201 |
| 10 | 3 | Step 3 L315 (row 170); P2 L307 (row 111(a)) | §22's free share read as a resident's free time, against am. L287 (row 137) | Step 3 row 170 "the resident outside every sector (no §22 line; am. row 137); her unallocated time is unwritten"; P2 row 111(a) "spends her own time elsewhere" | Q1/e2 | A 10 · B 111 · C 202 |
| 11 | 3 | P4 L293 (row 142), L277 (row 131), L79–80 (the Generators line) | "one road, one gate"; every route in through the one neighbor | "one road, Hwy 37, reaching the city from both ends; the founding launch came through the one neighbor" (Phase 5 rows 14, 105; SA §1 row 63; P10 rows 140, 485; spine row 28); adoption follows Phase 5 Q-11 | Q2/e2, Q3/E-10 | A 11 · B 112 · C 208 |
| 12 | 3 | P4 L294 (row 143); P8 L273 (row 70) | the dark's closed company holds "for about 131 days" | "through the closure, whose length is unwritten (Phase 5 row 16; Phase 7 row 40), inside a polar night of about 131 days" (*basis:* the site's polar-night span as the pass carries it) | Q2/e3 | A 12 · B 113 · C 209 |
| 13 | 3 | P5 L216 (row 42), L339 (row 118) | the city's difficulty factor of 2.70 stated as settled; P4 row 160 says it is not settled | "…the city's own difficulty factor of 2.70 on Phase 4 row 160's reading, which am. row 177 disputes; not settled (Phase 4 Q-7)", as P6 row 58, P7 row 3 and P8 row 86 write it | Q2/e4 | A 13 · B 114 · C 210 |
| 14 | 3 | P10 L665 (null 446), L383 (row 192), L490 (row 294); P4 L205 (row 87), L231 (row 108), L332 (row 168) | "robots do not eat" against "eating is warming"; "the city's kitchen" against null 446; the food layer's line quoted unscoped | null 446's reason "no human population; siligel is shipped (provisional) and taken with no meal"; P4 rows 87, 168 scope the quotation as the human food layer's line; P10 row 294 "the city has no kitchen; its sustenance is a store and a handling trade" | Q3/E-8 | A 14 · B 115 · C 217 |
| 15 | 3 | P9 L220 (row 33); P10 L383 (row 192) | siligel "shipped in", the provisional tag dropped | add "(provisional, frame AS-4)", as P4 row 88 and the detector at P4 L413 have it | Q3/E-9 | A 15 · B 116 · C 218 |
| 16 | 3 | P9 L222 (row 35, its Done clause), L395 (row 87) | "a newcomer corrected by the cold, not by anyone", unscoped beside the taught clock | "a newcomer corrected by the cold in the crossing customs, and led to the clock's hour" | Q3/E-11 | A 16 · B 117 · C 219 |
| 17 | 3 | `06` L113 (row 39), L117 (row 43) | "Kunlun has none" reads as no open season, against the pass's own light-month road season | "the real cases are occupied only in an open season, or have winter sun or wind; Kunlun is occupied through every season, with no winter sun and little wind, and cannot be vacated" | Q3/E-12 | A 17 · B 118 · C 220 |
| 18 | 3 | `05` L778 (Stage B row 60), L829 (row 100), L959 (Q-4) | the pass called silent on the observatory's focus | "carried at Phase 4 row 129 (L275) from §22 L2294–2301: half the keepers' work booked as watching near-Earth space, focus TENTATIVE (L2301)"; `05`'s own Q-4 reworded to "keep the focus at TENTATIVE standing until §22's focus is settled?" | Q3/E-14 | A 18 · B 119 · C 221 |
| 19 | 11 | P10 L300 (row 114, the Muster Room); P10 L350 (row 164, the Link Point) | "The one warm room everyone goes to if warmth fails"; "The one place a resident sends and receives outward messages", for 148,497 at about 9,900 per km² (*basis:* 148,497 ÷ 15 km², the band's raw densities returned), against row 103's own rule never to write one room at the city's scale | "a warm room beside the Reserve where those near it go if warmth fails; how many is unwritten"; "a place where residents send and receive outward messages through the relay; how many is unwritten". One scale error, counted once | Q3/E-15 | A 19 · B 120 · C 222 |
| 20 | C | P2 L158 (row 50) | a denial of the station set beside the row's two grounds, ending on the operator as a coordinate only (`DR-19`) | "The row stands on two grounds: geography for the founding (Register L64) and the joint agreement for the lead (`DR-85`; Step 1 RF-1)." The denial removed | Q1/e3 | A 20 · B 121 · C 203 |
| 21 | C | spine L169–170 (G4, "Who") | the positive ground, then "never because of the station" (pointer on L170) | the positive ground (the joint agreement, `DR-85`) stands alone; the clause and its pointer struck (runbook L2944: a denial is the same violation as an assertion) | Q1/e4 | A 21 · B 122 · C 204 |
| 22 | C | Step 1 L96 (row 18) | "applied here because the top-tier origin nation and the real station's operator coincide (RF-1)", an assertion | "applied here as a guard (RF-1)" (Step 1's own RF-1), with no sentence saying why it applies here, so no line identifies the operator by nation; `DR-19`'s text kept as a national rule | Q1/e5 | A 22 · B 123 · C 205 |
| 23 | C | P9 L168 (row 2), opened at source by reader B; the same text at sweep L626 | founders on relation and geography (Step 1 rows 15–16), then "never the real station's operator": a denial clause set beside the founding and top-tier stocks, the shape of erratum 20 | strike "never the real station's operator"; keep "Founders come from the Founding Register only (`DR-19`)", on relation and geography. **Settled in Q4:** no sub-unit wrote it as a FAIL (Q3/Q-2 recommended no violation and preferred citing `DR-19` alone, the same final text); it takes the shape of the denial-beside-the-founding-ground errata, and the developer's answer to the denial-rule question governs it (Q-7) | settled in Q4 (from Q3/Q-2) | B 124 · A Q-1 · C Q-201 |

*Not an erratum: Gate 1's FAIL lies on Step 7's own sweep, not on a pass file; its fix is a request (REQ-1), not an erratum (Q3/Gate 1).*

## Flags

*Every FLAG, with the developer question it needs; a question already filed is cited, not asked again.*

| # | Gate | Flag | Developer question (filed, or new here) | Src |
|--:|---|---|---|---|
| F-1 | 1 | Run 1's limits (station-builder terms missed "the station" denials; vocabulary case-sensitive; tower scan with no control) are met by run 2 for those three; run 2 still misses four known positives (RF-1) | filed: Q1/REQ-3, REQ-4; Q2/REQ-3, REQ-4; Q3/REQ-5 (met in part), REQ-6 (met); new: Q-1, Q-2 | A F1 · B F-101 · C — |
| F-2 | 1, 3 | Ledger and method words in place claims ("booked", "unbooked", "the pull", "imposed", "standing cost"), now counted case-insensitively across Phases 2–10 (RF-10); game words in place files (P4 L184, L378; P9 L268, L395) | new: Q-9 (Q3/RF-1, RF-2; Q1/row 159) | A F1 · B HF 108 · C 202 |
| F-3 | 3 | P4 row 83 "below freezing" against `DR-140` item 4 (no rate or temperature written) | filed: B2 Q-6 (SA §1 row 77); recommended "charging a cold cell does permanent damage" (Q3/row 97) | A note · B F-109 · C 203 |
| F-4 | 3 | Firn about −58 °C at 10 m against a core store at about −50 °C (P10 rows 136, 175, 214; `06` row 38) (*basis:* both figures as the pass carries them); a contradiction with the axis's free half if the store is held warmer than its surroundings | filed: `05` L142, L179 (Q3/row 98) | A note · B F-109 · C 204 |
| F-5 | 3 | P8 rows 30, 81: the made night's hour written without the one-or-several caveat (a wording lean) | folded into erratum 9's after-run wording (Q2/HF-1) | A 9 · B F-109 · C 205 |
| F-6 | 4 | Two phase axes survive the swap whole or nearly (P8 row 92; P7 row 94): a swap-test record; Gate 4's PASS is unchanged | filed: Q2/Q-1 | B F-111 |
| F-7 | 5 | Where discards land: the return haul's destination; what the Ice Pit puts into ice that moves about 10 cm a year and that the city cores | filed: Q3/Q-3 (Q2/RF-4; Q1 Gate 5) | A F2 · B F-102 · C 207 |
| F-8 | 5 | The import side unwritten: what comes in, from where, how much | filed: Q1 Gate 5; contract/REQ-12 | A F3 |
| F-9 | 5 | Phase 5 row 27 carries one fact belonging to another location (another location: not used) | filed: Q2/RF-5; Terminal check | A F3 · B F-102 · C 208 |
| F-10 | 5 | The zero-human baseline's coolant and siligel production in the city (`Datasheets/Phase_7.md` L37–39) against frame AS-4 (siligel shipped) | filed: Q1/Q-2; settled at source: `05` L370 reads "Mark the burden model superseded; no figure citable"; AS-4 stands (siligel by shipment, provisional); an after-run correction only (REQ-6) | A D3 · B F-102 · C 206 |
| F-11 | 6 | §22's held 10% sector against the baseline's upkeep and robot care | filed: Q2/Q-2 | A F4 · B F-103 · C 209 |
| F-12 | 6 | Eight catalog pairs: the Hub's parts and the stand-alone rows; siligel handed out or self-served; the Big Hall and the Muster Room; three off-clock rests; the Relay Room, Link Point and Line's Landing; the Record Vault and the Core Rooms; three reception points; the Charging Rooms and the Warm Rooms (DEC-1654) | filed: Q3/Q-4 (covers Q1/Q-3) | A F5 · B F-103 · C 210 |
| F-13 | 7 | No per-pick accounting on any admitted line; Step 3 L183's "several" is not a count; the 70–80% expectation cannot be computed | filed: Q1/Q-4, Q1/REQ-6; new: Q-3; REQ-2 | A F6 · B F-104 · C 211 |
| F-14 | 9 | Fires: the pull's placeless resident (Q1/RF-4); a founder's return (Q1/RF-5); the separate reserve (Q1/RF-6); the lifting practice (Q1/RF-7); the made night's out-of-step keeper (Q1/RF-8); the burial ground's route back (Q1/RF-9) | filed: Q1/Q-5 (the burial ground), Q1/Q-6 (FLAG or PASS for a recorded fire) | A F7 · B F-105 · C 212 |
| F-15 | 9 | The fetch against a resident who chose to stay out | filed: Q2/Q-4 | A F7 · B F-105 · C 213 |
| F-16 | 9 | Membership by wintering, with no way out, lapse or re-entry written: the robot held by a closure; the member away at the closure; the member who leaves | consolidated: Q-5 (Q2/Q-5 and Q3/Q-5, one mechanism) | A F7 · B F-105 · C 214 |
| F-17 | 9 | Keys held by few and the go/no-go call, with no decided-against side written | filed: Q3/RF-6; government waits for the DCI (`DR-137` item 11) | A H6 · B F-105 · C HF 206 |
| F-18 | 11 | Station-scale texture asserted of 148,497 (the Gate 11 section's flagged list) | consolidated: Q-6 (Q1/Q-7, Q-8; Q2/Q-6, Q-7; Q3/Q-6, Q-7); REQ-7 | A F8 · B F-106 · C 215 |
| F-19 | 11 | "Nobody stands about outside" (Q1/row 117); the deposit's tonnage (Q1/RF-10); 62,213 astronomy workers read as who is seen where (Q1/row 119); upkeep at raw flat rates in the hardest conditions (Q2 flag 3); the national road cut for humans, an inference (Q2 flag 4) | none new; carried to Step 8 | A F9 · B F-106 · C 215 |
| F-20 | C | The 6–8 cm snow range: the arithmetic clears (Gate 11 section); its 8 cm end is carried without "comparable, unadopted" (P4 row 103; P8 row 45; P10 row 243) | filed: SA Q-1 (Q3/row 168); Q2/Q-8 answered | A F10 · B F-110 · C 216 |
| F-21 | C | Phase 10's catalog axis is one of Phase 3's three held axis wordings (RF-12); counted once, at Gate C | filed: Q3/Q-1, Q3/Q-8; REQ-8 | A H13 · B F-110 · C 216 |
| F-22 | C | Station-builder guard lines in method and disposition columns (contract L247, L467; Step 1 L98; am. L405; P2 L159), recitals of `DR-25`/`DR-28` inside phase rows (P7 L233–234; P6 row 75), and run 2's newly surfaced lines (RF-9) | new: Q-7 (consolidates Q1/Q-9, Q2/Q-9, Q2/Q-10, Q3/Q-2; Q3/HF 190); REQ-3 | A F12 · B D-109 · C 201 |
| F-23 | F | The orbital threshold (a relay to orbital structures against a census labeled for the era before orbit); the Act; `Step_-1.md`'s excluded-section boundaries not checkable | filed: frame Q-3, Q-4 (Q1/row 135); Q2/REQ-3, Q3/REQ-3; REQ-9 | A F11 · B F-107 · C 217 |
| F-24 | I | The inherited station plant under `DR-24` to `DR-26` fits no agreed class; Step 1 never classed its institutions | filed: Q1/Q-10; Step 1 Q-13; Q3/Q-9 | A F12 · B F-108 · C 218 |

## What Gate 11 cleared and what it flagged

*The weakest gate, run with the same faculty that reads the pass, and reported as such (`04` L258–260). Both lists are kept whole so a later
external catch can be checked against what the gate looked at.*

**The density sub-check, hand-checked by all three sub-units and matched by sweep L2189–2192:** 148,497 ÷ 15 km² = 9,899.8 and ÷ 21 km² =
7,071.3 per km² (Extent L627) (*basis:* the band's raw densities returned; the area was built from the population at those densities, so
the division returns its own input). **Its zero is a construction, not a finding** (Q1, Q2, Q3). The scale question carries the gate.

**Flagged (union, deduplicated):**

| # | Flagged | Basis beside the figure | Source | Src |
|--:|---|---|---|---|
| 1 | **FAIL:** the Muster Room and the Link Point as "the one" room and "the one place" for 148,497 (erratum 19) | 148,497 at about 9,900 per km² (148,497 ÷ 15 km², the band's raw densities returned) | Q3/rows 139–140 | A, B, C |
| 2 | A ring of instruments at a stand-off, separations of tens to hundreds of meters, under a lid of about 14 m, inside an extent at urban density | radius about 2.19–2.59 km on a stated single-disc assumption (half of 2√(15/π) to 2√(21/π)) | Q1/row 115, Q1/RF-11, Q1/Q-8 | A, B, C |
| 3 | The sealed town on a store: the seasonal pulse and winter store asserted of 148,497 on one road with one stopping place | rests on real crews of 2 to about 7,000, stocked for nine months (comparables as Q1 cites them) | Q1/row 116; Q2 flag 1; Q2/Q-6 | A, B, C |
| 4 | Crew-scale singulars: "the same company", one store gauge anyone could read, "every face in the warm room", nothing marking her absence until morning | station singulars read as a crew (no figure) | Q2 flag 1, Q2/Q-7 | A, B, C (last item B) |
| 5 | The company of a dark at city scale | no figure | Q3/row 142, Q3/Q-6 | A, B, C |
| 6 | A self-served draw point at city scale | no figure | Q3/row 141 | B, C |
| 7 | No vehicle written for a season's store and a city-wide lift | no figure | Q3/row 143, Q3/Q-7 | A, B, C |
| 8 | Other catalog rows 102–185 not run row by row | no figure | Q3/RF-7 | B, C |
| 9 | Phase 3 row 92 "nobody stands about outside", against canon's own standing robot | no figure | Q1/row 117 | A, B, C |
| 10 | The deposit, 270,000–504,000 t of snow a year on the footprint, with the share kept clear unwritten | raw water-equivalent rates over the band-built area (0.018 m × 15 km²; 0.024 m × 21 km²); the 18 mm grade's retention basis unstated | Q1/row 118, Q1/RF-10 | A, B, C |
| 11 | 62,213 astronomy workers, against real crews of about 85–100 per facility; guarded by the broad reading (P7 row 4) | 0.60 × 103,688, raw §22 share at flat national working values; crews as Q1 cites them | Q1/row 119 | A, B, C |
| 12 | Upkeep at raw flat national rates in the hardest conditions | raw flat national rates, no factor of Kunlun's own | Q2 flag 3 | A, B, C |
| 13 | The national road cut for humans, resting on an inference about the corridor's height | an inference (no figure) | Q2 flag 4 (P5 Q-2) | A, B, C |
| 14 | The town's extent itself: Extent L631 against the spec's own stated area | not checkable on any sub-unit's list | REQ-7 | A, B, C |

**The shared ground of every flag:** the comparables are crews of a few dozen to about 7,000, and the pass asserts some of their forms of a
city of 148,497 (am. row 220's caution, not applied to these rows). The Gate F band slip is the same transfer, counted once here (RF-7).

**Cleared (union):**

| # | Cleared | Basis beside the figure | Src |
|--:|---|---|---|
| 1 | No breath clouds, and no breath, food or oxygen for residents | canon | A, B, C |
| 2 | Warmth as the scarce thing | — | A, B, C |
| 3 | Altitude costing a resident nothing | — | A, B, C |
| 4 | Outdoor work in short bouts; the glove's trade | — | A, B, C |
| 5 | Carried things waiting out condensation (equipment) | — | A, B, C |
| 6 | A whole-city charging night | national canon | A, B, C |
| 7 | About 58 in 100 residents not in astronomy | 100 − 41.9 (62,213 ÷ 148,497; raw §22 share at flat national working values) | A, B, C |
| 8 | The burial ground inside the city | rulings L2100, L2112 | A, B, C |
| 9 | No origin row a majority | 15.09%, the largest row's own stated share | A, B, C |
| 10 | Haul pulses in the light months | conditional | A, B |
| 11 | The made night as a warmth schedule | — | A |
| 12 | One carer per about 80 residents | 1,856.2 = 148,497 × 12.5 ÷ 1,000, the raw flat national rate, no factor of Kunlun's own; 148,497 ÷ 1,856 = 80.0 | A, B, C |
| 13 | The free share as heads, not hours | — | A, B, C |
| 14 | The Warm Rooms as many rooms | — | A, B, C |
| 15 | The commute as exposure, never as a distance from the built extent | — | A, B, C |
| 16 | Workforce equal to population for robots | — | A, B |
| 17 | A watcher paying from her own reserve; "the line of hands" as one haul's scene | — | B |
| 18 | Withholding warmth priced as maiming; sanction pricing; privacy costing warmth | — | A, B, C |
| 19 | Materials in cold | — | A, B, C |
| 20 | The Watchers' placement; chambers at the airport outpost | — | A, B |
| 21 | A human unable to pass the city's stretch of Hwy 37 (as behavior) | — | A, C |
| 22 | Membership by wintering as behavior | conditional on the store | A, B |
| 23 | The Hub, the Arrivals House, the Key Desk and the Watch Room at their scope | — | A, C |
| 24 | Warm rest priced against monthly means of −34.9 to −64.2 °C | the site's monthly means as the pass carries them | C |
| 25 | The town about 4.4–5.2 km across | 2√(15/π) to 2√(21/π) = 4.37–5.17 km, on a stated single-disc assumption | A, B |
| 26 | The snow surface rate, 6–8 cm a year, as arithmetic | 18 ÷ 0.31 = 58 mm to 24 ÷ 0.30 = 80 mm: raw water equivalent over measured surface density, no compaction; 24 mm is Step 3's measured mean, a comparable, unadopted (SA Q-1) | A, B, C |

*Whose behavior:* every flagged and cleared row is written for robots or equipment; none for a living human (Q1).

## The standout (Gate 8)

**The human split: one property of the site, an altitude and cold lethal to a human body that cost a robot's body nothing, produces both
halves of the city's relation to humankind. It stops every living human at the city's edge, and it holds inside that edge the dead of the
only humans who ever lived there, the node period's, to whom the city's robots owe a burial by their own standard** (Step 5 §7, `05`
L445–448, as Q3 quotes it). Its sharpest wording in the pass is P9 row 71: "contact without presence for the living, presence without
contact for the dead". Its rows: Phase 2 rows 91, 103, 107; Phase 6 rows 74, 79.

**Why this one:**
1. It joins three independent roots: the site's lethality (G2, spec L91), the early humans (`DR-147` item 2) and the robot-only composition
   (G8) (Q1/row 96).
2. It fails every swap partner in every sub-unit: a real station admits and rotates humans, and buries none it can never admit (Q1/row 88;
   Q2 Gate 4, for P6 row 74; Q3/row 99).
3. It costs the pass no invention: form, rite and monument stay reserved (`DR-148`, `DR-149`).
4. Step 5 chose it independently as the pass's strongest finding, and Step 6 finds it the least exposed (`06` row 37) (Q3 Gate 8).
5. Each sub-unit put it forward in its own words: Q1/row 96 (the city's only human population is its dead), Q2's alternative (P6 row 74, a
   burial that only those not of their kind can tend), Q3's pick. These read one pass, and Step 5 shares the phases' root, so the
   agreement counts once (`DR-141` item 3): it shows the finding is easy to see, not that it is proved several times.

**Recorded with it:**
- **It rests on canon given by ruling** (`DR-147` items 2(b)–(d); `DR-148` items 2–3; `DR-149`), so the pass's own contribution is the
  consequence for the living and the dead, not the fact (Q2/RF-6; RF-5). A Panel that asks what the pass found rather than inherited should
  be met with the consequence.
- **Its one exposed leg** is an absence at the visitor scale: no living human of any kind inside the edge at the height (`05` L484–485),
  supported at the resident scale and silent at the visitor scale (SB §1).
- **The burial ban's missing route back** for living humans is held under `DR-149` (Q1/RF-9, Q1/Q-5).
- **Runners-up:** the spine's two-kind standing cost (warmth fails loudly and at once; the record lapses silently and for good; Q1/row 97),
  which organizes every later phase but is true in form at any cold station (Q1/row 86); and "sunless is not dark" (Q1/row 99).
- **Not chosen:** membership by wintering (Q2's pick, P5 row 72), which Q3's swap finds the weakest finding under the swap (Q3/row 104) and
  Q2 itself finds surviving in part. It stays a candidate the Panel should test (Q-4).

## Disagreements between sub-units

| # | Point | Q1 | Q2 | Q3 | Settled | How | Src |
|--:|---|---|---|---|---|---|---|
| D-1 | Gate 1 verdict | FLAG | PASS | FAIL (on the instrument) | **FAIL, on Step 7's instrument** | The narrowest rule; `04` L111–118 makes the instrument the gate's important half. Checked against entry 7: run 2 closes three gaps and leaves one (RF-1). No pass erratum (Q-1) | A D12 · B D-101 · C 203 |
| D-2 | Gate 2, "Upkeep is the commonest work." | PASS (texture, Phase 3 row 151) | PASS (P4 rows 77, 128 read as the general answer first) | FAIL (E-5) | **FAIL** on the headcount lines (erratum 7) | Read at source by A, P4 L229: the sentence ties "commonest" to the baseline's 3 in 10, against astronomy's 41.9% on the same pass's count (62,213 ÷ 148,497 = 41.9%; 44,809 ÷ 148,497 = 30.2%; raw §22 shares). Read at source by B, Phase 3 L344 states both figures and calls upkeep the commonest working texture: Q1's PASS on it stands (RF-13). Q2's clearance stands for the general-answer-first reading | A D1 · B D-102 · C 201 |
| D-3 | Wording for P4 row 119 | — | "the city dreams at the hour its clock sets (one night or several, unsettled)" | each resident dreams alone, at the hour her clock sets | **Q2's** (erratum 9) | It states the unsettled standing outright and claims less; "her clock" leans toward several nights, which is the open question | A D6 |
| D-4 | Wording for the route (P4 rows 131, 142) | — | names the second way in, via Phase 5 row 14 | one road from both ends; the launch through the one neighbor; the second way in pending (Stage B Q-5) | **Q3's** (erratum 11) | It claims least and names no road the brief's relation list does not give; Q2's fuller form remains Phase 5's own, pending Phase 5 Q-11 | A D7 · B D-113 |
| D-5 | Gate of the closure-season erratum | — | Gate 0 (e1) | Gate 3 (E-13) | **One erratum (5), at Gates 0 and 3** | Same lines, same fix, counted once; an open item resolved elsewhere is Gate 0's own target (Q2 split 1), cross-referenced from Gate 3 | A D5 · B D-112 · C 215 |
| D-6 | Where the `Phase_7.md` lag is counted | Gates 0 and C | Gate C | Gate C | **Once, erratum 6, at Gates 0 and C** | Q2/HF-1 asked for a single count | C 214 |
| D-7 | Cause of the Phase 7 datasheet's 26.8% / 44.6% | 0.375 × 71.4 on the distinctive tier before the robot term | — | the pre-recount halves on 123,449 | **Both true; one arithmetic** | 123,449 × 0.714 × 0.375 = 33,053.5 ≈ 26,443 + 6,611 = 33,054; ÷ 123,449 = 26.78%. A share of the old 71.4% tier is base-free; the old free share is 0.714 × 0.625 = 44.6%. Only the count 44,072 sits on 123,449, as the datasheet's own figure | A D13 · B D-110 · C 206 |
| D-8 | `DR-147` applied-list check outside Q1 (Q1/REQ-7) | asked | applied in every Q2 file | applied in P4, P9, SA | **Met** | Lags only in the datasheet and the spine (erratum 6) | B D-117 |
| D-9 | Gate 4's weakest finding | P3 rows 120, 127 | P8 row 92, then P7 row 94 | the closure shared (row 104) | **All recorded** (RF-3) | Different findings, not different facts | B D-116 |
| D-10 | Gate 5, the zero-human baseline's coolant and siligel production against frame AS-4 | a canon tension (Q1/Q-2) | — | the datasheet's burden model superseded, not used (Q3/row 52) | **Superseded; AS-4 stands** | Read at source by A, `05` L370: "Mark the burden model superseded; no figure citable". Siligel by shipment, provisional; Q1/REQ-5 becomes an after-run correction only (REQ-6) | A D3 · B D-111 · C 206 (flag) |
| D-11 | Gate 6, whether the pass states its Part III.4 substitutes | — | no file says so (HF-2) | `06` L85–87 says so | **Stated, at `06` L85–87** | Different files; both true. Q2's files (Phases 4–8) do not; Step 6 does; this record states it (Gate verdicts note) | A D8 · B D-104 · C 209 |
| D-12 | Warmed charging places and warm rest rooms (Q1/RF-3, Q1/Q-3) | possibly one institution twice | one institution under three names, used consistently | one institution on Phase 4's reading (row 123, DEC-1654) | **One institution** | All three agree on the object; the defect, if any, is P10 rows 102–103 keeping two catalog rows (inside Q3/Q-4) | A D9 · B D-103 · C 208 |
| D-13 | Gate 8, the standout | row 96 (the buried humans) or row 97 (the two-kind standing cost) | P5 row 72 (membership by wintering); alternative P6 row 74 | the human split (SA §7) | **The human split** | Content, not count: Q1's row 96 and Q2's alternative are forms of it; Step 5 and Step 6 support it; Q2's pick partly survives Q2's own swap and is Q3's weakest (Q-4) | A D2 · B D-105 · C 202 |
| D-14 | Gate 9, the made night as a warmth schedule | fires (Q1/RF-8) | — | holds as conditional (row 133) | **Fires** | Both find the out-of-step keeper charging alone at a higher cost with no remedy or route back written; a missing route back is the gate's fire (`04` L223–224); the narrower reading keeps the fire | B D-106 · C 212 |
| D-15 | Gate 9, the fetch | — | fires (the resident who chose to stay out) | holds (the robot out at the hour of rest; row 130) | **Both true** | Different decided-against residents; Q2's fire stands for the chosen stay | B D-118 · C 213 |
| D-16 | Membership's way out | — | Q2/Q-5 (the member away at the closure) | Q3/Q-5 (the robot held; the member who leaves) | **One question (Q-5)** | The same mechanism; Q3/Q-5's recommended answer (record the absence only) is the narrower and is carried | C 211 |
| D-17 | Gate 11 verdict | FLAG | FLAG | FAIL | **FAIL** | The narrowest rule; all three describe one scale error, and Q3's two "the one … everyone" lines are its plainest instances | A D16 · C 205 |
| D-18 | Gate 11, 6–8 cm of snow a year | cleared (18–24 mm over 0.300–0.310) | flagged: 4.8–6.7 cm from figures on its list (Q2/Q-8) | cleared (row 149); standing flagged (row 168) | **Arithmetic cleared; standing FLAG kept** (F-20) | The 8 cm end needs about 24 mm water equivalent, which Q1 and Q3 cite as Step 3's measured mean (24 ÷ 0.30 = 80 mm; 18 ÷ 0.31 = 58 mm; raw water equivalent over measured surface density), a comparable, unadopted (SA Q-1). Q2's list lacked that figure; Q2/Q-8 is answered | A D4 · B D-107 · C 207 |
| D-19 | Gate 11, 62,213 astronomy workers | flagged | cleared (read broadly, P7 row 4) | basis unstated in P9 (Q3/RF-3) | **Flagged for Step 8** | The narrower view; it also carries erratum 8. *Basis:* 0.60 × 103,688, raw §22 share at flat national working values | B D-108 |
| D-20 | Station-builder lines in denial form | errata inside findings (e3–e5); guard lines to the developer (Q1/Q-9) | P7 L233–234, P6 row 75: developer questions (Q2/Q-9, Q-10) | P9 L168: no violation recommended (Q3/Q-2) | **Errata 20–22 stand; P9 L168 written as erratum 23, settled in Q4; the rest one question (Q-7)** | Not contradictory: different line types. Where a line inside a finding names or denies the station beside a composition row or the top tier's ground, it is an erratum; lines that restate `DR-19`, `DR-25` or `DR-28`, name no nation and explain no form go to the developer. Q3/HF 190 asks for one decision across the sub-units | A D15 · B D-109 · C 210 |
| D-21 | The shared axis wording of Phase 3 and Phase 10 | — | — | recorded once under Gate C (Q3/Q-8) | **Gate C, once** (RF-12; F-21) | Q3/Q-8's recommendation adopted; cross-referenced from Gates 0, 3 and 6 | C 216 |
| D-22 | Gate I verdict and counts | FLAG; 3 : 5, 6 : 6, 4 : 10 | PASS; 5 : 10, 6 : 10, 3 : 12 | PASS; 3 : 27 (Phase 9's own tags) | **FLAG**; every count recorded | The narrowest rule. Only Phase 9's 3 : 27 rests on the pass's own tags, which narrows Q1's "classification missing" to P4 and P10; every count is far under 3 : 1; the Aggregated placements stay open (Q1/row 230) | A D11 · B D-114 · C 204 |
| D-23 | Gate I, the inherited station plant | unclassable; recommend Inflected (Q1/Q-10) | not classed | hand samples class the archive, observatory, drill site and relay room as determined | **Left with the developer (Q1/Q-10)** | No admitted line settles the class; the ratio passes on every count | A D10 |
| D-24 | "unbooked" and "the pull" in place claims | — | cleared: the pass's own defined accounting word | ledger vocabulary in place claims (Q3/RF-1) | **Both; no FAIL** | The word is defined; its use inside resident-facing expressions is a Step 9 translation matter (Q-9) | A D14 |
| D-25 | `Step_7.md` L13, Gate 4's partner rule | two readings | inverted (DD-2) | inverted (row 42) | **DIFFERS; reword to `04` L144** | All three agree on the rewording: "most likely to survive the swap" (after-run list, H-11) | B D-115 |

## HANDED FORWARD

| # | Target | Row | Src |
|--:|---|---|---|
| H-1 | **Step 8** | Errata 1–23 as facts in the Review Panel's brief, with their sources; erratum 23 labeled "settled in Q4" and subject to Q-7 | A H1 · B 101 · C 201 |
| H-2 | **Step 8** | The standout (the human split) and its exposed leg, an absence at the visitor scale, for the Lover faculty's question and the Passer-Through; the runners-up (the two-kind standing cost; "sunless is not dark"); membership by wintering as a candidate to test; the burial ground's route back (Q1/RF-9) | A H2 · B 102 · C 202 |
| H-3 | **Step 8** | Weakest under the swap (RF-3), for the swap-minded positions, the Passer-Through and the Neighbor: P3 rows 120 and 127; P8 row 92, then P7 row 94; the closure shared and membership by wintering (P9 rows 43, 54; P10 row 412); the spine axis's first half | A H3 · B 103 · C 203 |
| H-4 | **Step 8** | Gate 9's fires (F-14 to F-17), membership by wintering in both directions first: the held robot who becomes a member against her plan; the resident who chose to stay out and is fetched | A H4 · B 104 · C 204 |
| H-5 | **Step 8** | Gate 11's flagged and cleared lists, whole, so a later external catch can be checked against what the gate looked at | A H5 · B 105 · C 205 |
| H-6 | **Step 8** | The keepers' 52.4% by headcount (77,766 ÷ 148,497; raw §22 shares at flat national working values) (Q3/RF-3), for the general-population positions; keys and the go/no-go call with no decided-against side (Q3/RF-6) | A H6 · B 105 · C 206 |
| H-7 | **Step 8** | The standout's ground is canon given by ruling (RF-5): a Panel question on what the pass found should be met with the consequence | C RF-201 |
| H-8 | **Step 9** | Record every erratum as PROPOSED, never applied mid-run | A H7 · B 106 · C 207 |
| H-9 | **Step 9** | Do not insert `06` §3's Axis cell until P3 Q-7 is ruled (erratum 1) | A H7 · B 109 · C 208 |
| H-10 | **Step 9** | Recording law: run 1's instrument limits (case; "the station" forms; no tower control), run 2's answer, and run 2's remaining miss (RF-1); Gate 1's FAIL recorded on the instrument (Q-1) | A H8 · B 107 · C 209 |
| H-11 | **Step 9** | After-run corrections: `Step_7.md` L3, L13 (to "most likely to survive the swap"), L15 (substitutes 3 and 4), L19 (the Review Panel sheet's real name), L31–32, L33–35; `Phase_7.md` L17, L22, L25 (erratum 6), L28, L35, L37–39 (superseded, D-10), L44–46; the `Step_1_and_2` datasheet; the spec and census lines in erratum 6; name `Datasheets/Phase_7.md` on `DR-147`'s after-run list | A H9 · B 106 · C 207 |
| H-12 | **Step 9** | Translation pass: method and ledger words in place prose (P3 L211, L213 "standing cost", Q1/row 159; "imposed"; run 2's wider "the pull" and "booked" hits, RF-10); game words in place files (Q3/RF-1, RF-2); subject to Q-9 | A H10 · B 108 · C 210 |
| H-13 | **Step 9** | Read in context the 16 American English hits and the 25 other-location lines (REQ-4), and run 2's new station-builder hits in pass files (REQ-3) | A H11 · B 108 |
| H-14 | **Step 9** | P9 rows 9, 13, 14 state their counts with no basis beside them; add "raw §22 shares on flat national working values" (Q3/row 192) | C 211 |
| H-15 | **Step 9** | Gate 3 closes Phase 4's contradiction role here, with errata 3, 5, 7, 9, 11, 12, 14 open (RF-2) | B 107 · C 212 |
| H-16 | **Step 9** | Q1/row 148, handed to Q4 and not settled here: Phase 3 row 44's −61.4 °C against READER L15 (REQ-10) | B REQ-105 |
| H-17 | **Terminal check** | Gate 6's against-siblings half | A H12 · B 110 · C 213 |
| H-18 | **Terminal check** | Gate 4's partners among cities, the weakest findings first (H-3; RF-3); the findings Q3's partner (b) did not break | A H12, H13 · B 110 · C 214 |
| H-19 | **Terminal check** | `06` RF-3 (eight of ten axes on one property); Phase 10's axis sharing one of Phase 3's wordings (RF-12) | A H12, H13 · B 110, 111 · C 215 |
| H-20 | **Terminal check** | P9's originated rows 54, 58, 71 | A H13 · B 111 · C 217 |
| H-21 | **Terminal check** | Phase 5 row 27's counterparty fact (Q2/RF-5); the Phase 7 datasheet's L30 comparative of orbital reach; contract RF-9; the measures Phase 5 dropped (its L381) | A H14 · B 111 · C 216 |

## Questions for the developer (Q)

*Every Round 3 disposition difference marked (c) is a question below, marked "(c)". Every recommended answer is PROVISIONAL.*

| # | Question | Recommended answer (PROVISIONAL) | Src |
|---|---|---|---|
| Q-1 | **Gate 1, convention:** a gate whose FAIL lies only on Step 7's own instrument (run 1's sweep), since answered by run 2 for case, the "station" forms and the tower control. Does it stand as the pass's Gate 1 FAIL? | Yes, as FAIL "on Step 7's instrument, not the pass", under the narrowest rule; it adds no erratum to the pass; record run 2's answer beside it; cleared at the next proved run; Step 9 logs run 1's limits and run 2's fix under the recording law | A Q-4 · B Q-102 · C Q-202 |
| Q-2 | **Gate 1, a third sweep (c):** run 2 still misses "Written away from it", "the gameplay" and "a player robot" (RF-1). Add the rest of Step 5 SA §8's terms in a run 3 before the Panel's brief is frozen, or leave them to Step 9's translation pass? | Run 3 before the Panel's brief is frozen, with each new term checked against its known positive first; a zero counts only after that (REQ-1) | A Q-2 · B (c) · C REQ-201 |
| Q-3 | **Gate 7:** if the unit, group and bundle files carry no per-pick changed / ornamented / withheld / omitted record, is Gate 7 a FAIL? | Yes, with the fix "compile the 93-row per-pick table" (Q1/row 150's proposal); FLAG until those files are read (REQ-2) | B Q-105 · A RF-6 · C REQ-202 |
| Q-4 | **Gate 8:** confirm the human split as the pass's single standout (Q2/Q-3 asked between P5 row 72 and P6 row 74; Q1/row 154 between rows 96 and 97) | Confirm, as Step 5 §7 writes it, with P9 row 71's wording; the two-kind standing cost and "sunless is not dark" as runners-up; membership by wintering carried as a candidate the Panel should test, since it is the weakest under the swap. Supersedes Q2/Q-3 | A Q-5 · B Q-103 · C Q-205 |
| Q-5 | **Gate 9, membership by wintering:** may a robot held by a closure leave at the reopening; is a member away at the closure still laid in for; does a member who leaves stay of the city? | Record only the absence beside P9 rows 43, 54 and P5 row 72: "the reopening is her way out; whether membership outlasts absence or leaving is not written"; answer after the run with the closure's length. Consolidates Q2/Q-5 and Q3/Q-5 | C Q-204 |
| Q-6 | **Gates 11 and F, one scale question:** at 148,497 on about 15–21 km², should the pass's station-scale texture (the ring of separation, the sealed town on one store, "the same company", "every face in the warm room", the company of a dark, the singular rooms) be read at city scale? | Yes, after the run: "the store", "the warm room" and the company of a dark as city-wide categories held by those near each one, never one for the whole city; separation written "at a distance not yet sized for a city of 148,497"; the store held scale-conditional beside the continuous-line form, adopting neither. Consolidates Q1/Q-7, Q-8; Q2/Q-6, Q-7; Q3/Q-6, Q-7 | C Q-203 |
| Q-7 | **Gate C, one denial-rule ruling for the whole pass (c):** does runbook L2944's denial rule reach (a) guard lines in method or disposition columns (contract L247, L467; Step 1 L98; am. L405; P2 L159); (b) recitals of `DR-25`/`DR-28` compliance inside phase rows (P7 L233–234; P6 row 75); (c) P9 L168, written here as erratum 23, settled in Q4; (d) the lines run 2 newly surfaced, P2 L187 and P2 L252 first (RF-9)? | Where a positive ground or a nation's row stands beside the denial, keep only the positive ground (errata 20–23; erratum 22 is an assertion). A method or disposition line, or a recital, that names no nation and explains no form stands, cited to the ruling's number alone in its final form. Reword contract L247's persistence test to "what the city took up from the inherited plant and what began with the city" (Q1/Q-9). Read P2 L187 and L252 in context first (REQ-3) before ruling on them. Consolidates Q1/Q-9, Q2/Q-9, Q2/Q-10, Q3/Q-2 | A Q-1 · B Q-101 · C Q-201 |
| Q-8 | **Erratum 7's reach:** P7 row 9 ("first upkeep, warm rest and crossings, not the eyepiece", as Q2 quotes it in its Gate 2) has the same shape. Is "first" a headcount claim? | Treat it as erratum 7's class unless "first" means the texture every day shares; read its line after the run (REQ-5) and, if a headcount claim, apply erratum 7's wording | B Q-104 |
| Q-9 | **Gates 1 and 3, ledger words in place prose (c):** "booked", "unbooked" and "the pull" are the pass's own defined ledger words, and run 2 now finds them inside place claims in Phases 2, 3, 4, 5, 7, 9 and 10. Keep them in place prose? | Keep them in accounting and method rows; in resident-facing expressions (Seen, Heard, Done, Spoken) write the plain thing ("the half the country books", "the work no one books", "what draws arrivals"); at Step 9 | A Q-3 · C (c) |

## Reserved findings (RF)

| # | Finding | Src |
|---|---|---|
| RF-1 | **Run 2's remaining gaps.** Run 2's vocabulary sweep still misses four known positives, by line: P4 L184 ("Written away from it"), P4 L378 and P9 L395 ("the gameplay"), P9 L268 ("a player robot"). Run 2 prints no term list (its §2 header gives only "file:line:term"); no hit carries these terms, nor the rest of Q3/REQ-5's list (shadow, quadrant, third order, stake, the general answer, the chosen half). Its silence on those terms is not evidence (Q-2; REQ-1) | A RF-2 · C RF-203 |
| RF-2 | Every Gate 3 erratum in Phases 2–10 is a wording or standing defect; none overturns a finding. Phase 4 closes its contradiction role at this gate with errata 3, 5, 7, 9, 11, 12, 14 open (Q2 Gate 3; Q3 Gate 3) | A RF-4 · B HF 107 · C HF 212 |
| RF-3 | Weakest under the swap, whole pass: the closure shared and membership by wintering (Q3/row 104); P8's axis, then P7's (Q2); Phase 3 rows 120 and 127 (Q1). Every one stands on a cold station's shared shape; Kunlun's part is the robot body, the scale or an absence | B RF-104 · A H3 · C HF 203 |
| RF-4 | Gate 7 cannot be closed inside Step 7: the per-pick record, if it exists, lies in the unit, group and bundle files, which no Step 7 sub-unit had on its list; if none carries it, the verdict becomes FAIL with the fix "compile the 93-row table" (Q1 Gate 7) | A RF-6 · C RF-206 |
| RF-5 | The pass's strongest finding rests on canon given by ruling; what the pass adds is its consequence for the living and the dead (Q2/RF-6). A Panel that asks "what did the pass find, not inherit" should be met with the consequence, not the fact | C RF-201 · A, B (in text) |
| RF-6 | Gate 9 fired on material this pass wrote in every sub-unit, and every fire is a membership, admission or reserve mechanism written from the favorable side: the shape `04` L237–241 predicts. Nothing was invented to close one | A RF-5 |
| RF-7 | Three sub-units, one error class: every Gate 11 flag and the Gate F band slip are the same station-to-city scale transfer, from comparables of a few dozen to about 7,000 people (Step 3; the G7 units) to a city of 148,497. Counted once, at Gate 11 | C RF-202 · A (Gate 11 note) |
| RF-8 | Run 2 proves three of Step 7's instruments: the tower-name zero (positive control, 2 lines in the spec; sweep L2185–2186), the "station" denials (spine L169–170 and Step 1 L98 now hit) and case (spine L135–139 now hit). Q1/REQ-3, REQ-4; Q2/REQ-3, REQ-4; Q3/REQ-6 are met; Q3/REQ-5 in part | A RF-1 · B RF-103 |
| RF-9 | Run 2's station-builder scan (654 lines, sweep L661, against run 1's 277) surfaces in-pass hits no sub-unit read in context (listed under the Gate 1 note). Seen here only as 220-character excerpts: most name the station only as inherited plant, records or methods (`DR-24` to `DR-26`) or as no prior population (`DR-28`); none showed an assertion explaining a form by the builder; P2 L252 ("the real station's people bridged nothing") is denial-shaped and falls under Q-7. None was read at source (REQ-3) | A RF-3 · B RF-101 · C RF-204 |
| RF-10 | Run 2's vocabulary sweep returns 1,486 hits (sweep L2151) against 658, case-insensitive with more terms. New place-file hits: "booked" across Phases 3–10 (the pass's own §22 accounting word); "the pull" at P2 L77, L196, L257, L278, L284, L305, L331, L380; P4 L304; P5 L245, L296; P7 L292; P9 L169, L192, L193, L259; "imposed" at P3 L211. For the translation pass with Q3/RF-1 (Q-9) | B RF-102 |
| RF-11 | Run 2's American English hits (16) and other-location hits (25 lines in 7 files) all lie in Step 3 bundles, the readiness check and the log; none in a phase or step file (sweep L2155–2181) | B RF-105 · A (run-2 note) |
| RF-12 | Phase 10's catalog axis is one of Phase 3's three held axis wordings; inside one location two phase axes may collapse into one (Q3/RF-8). Counted once, at Gate C | C RF-205 · A H13 · B F-110 |
| RF-13 | Phase 3 L344 states astronomy's 41.9% and the baseline's 30.2% side by side and keeps upkeep as the commonest working texture: the reading erratum 7 adopts, and the pass's own model for correcting P4, P9 and P10 (*basis:* raw §22 shares at flat national working values) | B RF-106 |

## Requests (REQ)

| # | To | Request | Src |
|---|---|---|---|
| REQ-1 | Orchestrator | A third sweep (run 3) of the vocabulary with Step 5 SA §8's remaining terms (RF-1), each new term checked against a known positive first, before the Panel's brief is frozen or before Step 9 records Gate 1 (Q-2) | A REQ-2 · C REQ-201 |
| REQ-2 | Orchestrator | The per-pick Gate 7 record from the unit, group and bundle files: changed / ornamented / withheld / omitted, reconciled with `DR-147`'s 93 pick rows, with the share that changed a finding and a number for Step 3 L183's "several" (Q1/REQ-6); if none exists, Gate 7 becomes FAIL (Q-3) | A REQ-1 · B REQ-102 · C REQ-202 |
| REQ-3 | Orchestrator | Read run 2's new in-pass station-builder hits (RF-9) in context against runbook L2944, P2 L187 and L252 first; file any that is not an inheritance guard under Q-7 | A REQ-3 · B REQ-101 · C REQ-203 |
| REQ-4 | Orchestrator | Read in context the 16 American English hits (Step 3 bundles 2, 3, 4, 5, 7) and the 25 other-location lines (the readiness check, bundles 1–4 and 7, the log); filenames and URLs aside, correct prose spellings after the run | A REQ-4 |
| REQ-5 | Orchestrator | Phase 7 row 9's line, for Q-8 | B REQ-106 |
| REQ-6 | After the run | `01_Burden_Scoring_Model.md` L100–113 at source, beside `05` L370, to record the burden model's superseded standing on the datasheet (Q1/REQ-5); an after-run correction only, since `05` L370 settles AS-4 (D-10) | B REQ-107 · C REQ-204 · A D3 |
| REQ-7 | Orchestrator | Extent L631 and the spec's own stated area, for Gate 11 (Q2/REQ-1; Q3/REQ-1, REQ-2) | B REQ-104 · A REQ-5 · C REQ-204 |
| REQ-8 | Orchestrator | P3 L152 past its cited line, to confirm Phase 3 chose no axis wording (Q3/REQ-4) | B REQ-109 · A REQ-5 · C REQ-204 |
| REQ-9 | Orchestrator | `Step_-1.md`'s excluded-section boundaries and `00_Frame.md`'s Phase 0 block, for Gate F (Q2/REQ-2, REQ-6; Q3/REQ-3) | B REQ-103 · A REQ-5 · C REQ-204 |
| REQ-10 | Orchestrator | READER L15, for Phase 3 row 44's −61.4 °C (Q1/row 85; the row Q1 handed to Q4 as row 148) | B REQ-105 |
| REQ-11 | Orchestrator | `DR-151` at its rulings line (Q1/REQ-2); Step 3 L166's "whole pick list" against the coverage tracker (Q1/REQ-1) | B REQ-108 · A REQ-5 · C REQ-204 |
| REQ-12 | Orchestrator | The Phase 5 spine block (Q2/REQ-7) | A REQ-5 · C REQ-204 |

## Found by / confirmed by

*Every single-reader find written under union (merge rule 2): a fact, row or ruling only one reader found or used. "Confirmed by" gives the
other readers' Round 3 standing: (a) the other reader is right; "located" where a reader found the same text in its own sources.*

| # | Find | Written at | Found by | Confirmed by |
|--:|---|---|---|---|
| FB-1 | `05` L370, read at source: the burden model superseded, no figure citable; AS-4 stands | F-10; D-10; REQ-6 | A (D3) | B (a), located in substance at Q3 L89; C (a) |
| FB-2 | P4 L229, read at source: "commonest" tied to the baseline's 3 in 10 | erratum 7; D-2 | A (D1) | B located at Q3 L262; C located at Q3 L262 |
| FB-3 | The four known positives run 2 misses, named by line | RF-1 | A (RF-2) | B (a), checked against sweep L1895–1917, L2008–2024; C (a) |
| FB-4 | The import side unwritten, as a Gate 5 flag | F-8 | A (F3) | C (a) |
| FB-5 | Read the 16 American English hits and 25 other-location lines in context | REQ-4; H-13 | A (REQ-4) | C (a) |
| FB-6 | A third sweep before the Panel's brief | Q-2; REQ-1 | A (Q-2) | B (c); C in substance (REQ-201) |
| FB-7 | Ledger words in place prose as a developer question | Q-9 | A (Q-3) | C (c) |
| FB-8 | No Gate 3 erratum overturns a finding | RF-2 | A (RF-4) | B, C in part (Phase 4 closing its role with errata open) |
| FB-9 | Gate 9's fires all take the favorable-side shape `04` L237–241 predicts | RF-6 | A (RF-5) | none recorded against it |
| FB-10 | "unbooked" and "the pull" as a defined word, no FAIL | D-24 | A (D14) | none recorded against it |
| FB-11 | Phase 9's own tags narrow Q1's "classification missing" to P4 and P10 | D-22 | A (D11) | none recorded against it |
| FB-12 | The made night as a warmth schedule, cleared at Gate 11 | Gate 11 cleared row 11 | A | none recorded against it |
| FB-13 | P9 L168 as an erratum, read at source | erratum 23 | B (124) | C (a); A (c); text located at sweep L626 by A and C |
| FB-14 | Phase 3 L344, read at source: upkeep as the commonest working texture beside both figures | RF-13; D-2 | B (RF-106) | A and C located the same wording at Q1 L257–258 |
| FB-15 | P7 row 9's "first upkeep" may carry erratum 7's headcount error | Q-8; REQ-5 | B (Q-104) | A (a); C (a), located at Q2 L182 |
| FB-16 | Q1/row 148, the −61.4 °C check against READER L15 | H-16; REQ-10 | B (REQ-105) | A (a); C (a) |
| FB-17 | Two phase axes survive the swap (Q2/Q-1) | F-6 | B (F-111) | A (a); C (a) |
| FB-18 | The `DR-147` applied-list check outside Q1 met | D-8 | B (D-117) | A (a); C (a) |
| FB-19 | Run 2's place-file hits for "booked", "the pull", "imposed", by line | RF-10 | B (RF-102) | none recorded against it |
| FB-20 | 62,213 astronomy workers as a split among sub-units | D-19 | B (D-108) | none recorded against it |
| FB-21 | `Step_7.md` L13 read three ways by the sub-units | D-25 | B (D-115) | none recorded against it |
| FB-22 | Gate 4's weakest differs by sub-unit, all recorded | D-9; RF-3 | B (D-116, RF-104) | A and C list the same findings in their handed rows |
| FB-23 | Gate 11 cleared: a watcher paying from her own reserve; "the line of hands" as one haul's scene; flagged: nothing marking her absence until morning | Gate 11 tables | B | none recorded against it |
| FB-24 | Erratum 6's pointers to am. rows 132, 137, 147, 148, 155–158 and Phase 2 rows 33, 126 | erratum 6 | B (101) | A, C carry the same errata (no difference recorded) |
| FB-25 | The datasheet agrees with `04` L292–297 and runbook L2938 on the gate set (seventeen) | Canon opened | B | none recorded against it |
| FB-26 | "Sunless is not dark" as a runner-up (Q1/row 99) | The standout; Q-4 | C | B (a) |
| FB-27 | One scale question, merged from six | Q-6 | C (Q-203) | A (a) |
| FB-28 | One membership question, merged from two | Q-5; D-16 | C (Q-204, D 211) | A (a) |
| FB-29 | P9 rows 9, 13, 14 counts with no basis | H-14 | C (HF 211) | none recorded against it |
| FB-30 | Warm rest priced against monthly means of −34.9 to −64.2 °C, cleared | Gate 11 cleared row 24 | C | none recorded against it |
| FB-31 | Phase 3's and Phase 10's shared axis counted once, at Gate C | D-21 | C (216) | A, B carry the axis finding (H13; F-110) |
| FB-32 | The `Phase_7.md` lag counted once at Gates 0 and C, per Q2/HF-1 | D-6 | C (214) | A, B carry one count in substance |
| FB-33 | The standout's ruling-given ground as a reserved finding | RF-5; H-7 | C (RF-201) | A and B state it in their standout sections |

## Splits settled

*Points where the three readers' current (post-Round-3) views differed. Contradictions take the narrowest reading that fits the union's
findings; a reader's withdrawal is evidence for the narrower reading, never a tie-break; a vote count is not the rule.*

| # | Point | A | B | C | Written | Reason |
|--:|---|---|---|---|---|---|
| SP-1 | The `DR-147` lag: one erratum or two | one (6) | two (101 pass files; 102 datasheet) | one (206) | **One erratum (6)**, A's wording | Deduplicated as the brief asks; content identical; A's is the fullest union (Half B's live shares given, the old ones kept as a quotation). B: no substance either way, (a) to A |
| SP-2 | P9 L168: erratum or question | question (Q-1) | erratum 124 | question (Q-201); (a) to B in Round 3 | **Erratum 23, labeled "settled in Q4"**, and a part of Q-7 | (c) in A's and B's Round 3. All three propose the same final text; it takes the shape of errata 20–22; no sub-unit wrote it as a FAIL, so the label says so and the developer's answer to Q-7 governs it |
| SP-3 | P4 row 119's wording | Q2's | Q3's | Q3's | **Q2's**: "the city dreams at the hour its clock sets (one night or several, unsettled)" | Claims less; "her clock" leans toward several nights, the open question. B and C: (a) to A |
| SP-4 | The route erratum's added note on a way in from the northeast | left out | added, held pending | left out | **Left out** (Q3's form) | Claims least; the second way in remains Phase 5's own, pending Phase 5 Q-11 and Stage B Q-5. B: (a) |
| SP-5 | Erratum 5: the closure's length | unwritten | provisional | provisional | **Unwritten**; the store's form provisional | Claims less ("provisional" implies a written value); fits erratum 12 and Phase 5 row 16, which hold the length unwritten |
| SP-6 | Erratum 9's general wording | "the hour, or hours, its agreement sets" | same as A | "its clock sets" | **A's**, with Q2's "its clock" in row 119 only | No difference in claim; A's is the fullest union; "all at once" struck in row 119, as B and C write it (union) |
| SP-7 | Erratum 7's prohibition | never "the largest sector" | never "the largest work" | never "the largest sector" | **"largest sector"** (Q3 SA Q-2) | The wording the sub-unit gives; no difference in claim |
| SP-8 | The burden model against frame AS-4 | superseded, read at source; AS-4 stands | answered in part; request kept | a flag | **Superseded; AS-4 stands; the request kept as an after-run correction only** (REQ-6) | A read `05` L370 at source; B and C: (a) to A |
| SP-9 | Run 2's remaining term gaps | four known positives missed, by line | "met by run 2" (withdrawn in Round 3) | "absent from the term list as printed" | **"No hit carries these terms"**, plus the four lines (RF-1) | Run 2 prints no term list (§2 header gives only "file:line:term"); B's withdrawal narrows the reading; A: (b) on C's wording; C: (a) to A |
| SP-10 | 44,072's derivation | the datasheet's own figure | 66,107 × 2/3 | the datasheet's own figure | **The datasheet's own figure on 123,449**; B's product dropped | 66,107 × 2/3 = 44,071.3, not the file's 44,072; B stated no basis (A and C, Round 3) |
| SP-11 | Figures without a basis beside them | carers with the formula but not "raw" | carers with the rate but not "raw"; deposit without basis | 51,844 and 77,766 without basis; carers "1,856" alone | **Every figure with its basis beside it** | Round 3's sixth section: a figure whose basis is not stated is a finding (the merge rule, L690) |
| SP-12 | P2 L252 | read in context first | stands as a `DR-25`/`DR-28` statement | stands as an inheritance guard | **Read in context first (REQ-3), inside Q-7** | (c) in A's Round 3; reading before ruling claims least |
| SP-13 | Ledger words in place prose | a developer question | a Step 9 matter | a Step 9 note | **Q-9**, with Step 9 handling as the recommended path | (c) in C's Round 3 |
| SP-14 | A third sweep, or Step 9's translation pass | run 3 before the Panel's brief | — | before Step 9 records Gate 1 | **Q-2**, with REQ-1 kept | (c) in B's Round 3 |
| SP-15 | The standout's runners-up | the two-kind standing cost; membership not chosen | membership and the two-kind cost as candidates for Step 8 | the two-kind cost and "sunless is not dark"; membership not chosen | **Union:** the two-kind cost and "sunless is not dark" as runners-up; membership not chosen, carried to the Panel to test | Not contradictory; B: (a) to C on "sunless is not dark" |
| SP-16 | The closure-season erratum's gates | 0 and 3 | 0 and 3 | 0, cross-referenced from 3 | **0, 3** (D-5) | No substance; B: (a) either |
| SP-17 | Gate 1 and run 2 | FAIL on the instrument; one gap left | the gaps "met by run 2" (withdrawn) | FAIL on the instrument; most met | **FAIL on the instrument; three gaps closed, one left** (RF-1, RF-8) | B's withdrawal is evidence for the narrower reading |
| SP-18 | The burial ground's route back in the handed rows | — | — | handed to Step 8 (Q1/RF-9) | **Carried** (H-2) | Union; no reader contradicts it |
