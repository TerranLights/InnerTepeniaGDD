# T8 Round 1 — reader B — Kunlun, ULM Step 7 (QA: the gates), the synthesis (Q4)

## 0 · Reading log
- (started 2026-12-02) brief read in full. List file read: 7 entries; matches the brief's count. Entry 1 sits at `Kunlun/Datasheets/Step_7.md` (the brief names it `Step_7.md`; the list governs).
- Entry 1 `Datasheets/Step_7.md` FULL, 39 lines (wc -l 39; L39 checked with sed). First "# Kunlun — Datasheet · Step 7 (QA, 17 gates)"; middle line 20 "| 11 | Plausibility | Would a person..."; last line 39 "Tier C figures, which several gates will check against." DONE.
- Entry 2 `00_RUNBOOK.md` 2936–2977, 42 lines. First "# Step 7 — QA"; middle (21st) = L2956 "> 2. **Verify by spot-check..."; last L2977 BLANK (checked with sed -n). DONE.
- Note: one shell command was refused by the permission layer (a combined check using `cat -A` and a pipe, which this brief also does not permit); redone with plain `sed -n 'Np'` only. No content from it was used.
- Entry 3 `04_QA_Gates_and_Differentiation.md` 96–422, 327 lines, one Read. First L96 "# Part I — The carried gates"; middle (164th) = L259 "> faculty that produced the error. **Record what it flagged..." (checked with sed); last L422 BLANK (checked with sed). DONE.
- Entry 4 `07.1_Step7_Gates_Q1.md` FULL, 709 lines (two Reads, 1–360, 361–709). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q1: ..."; middle L355 "pick as changed, ornamented, withheld or omitted, ..." (sed); last L709 "| 236 | Am. row 239's omission of the Phase 7 datasheet | ..." (sed). DONE.
  Notes: Q1 verdicts 0 FAIL, 1 FLAG, 2 PASS, 3 FAIL, 4 PASS, 5 FLAG, 6 NOT RUN, 7 FLAG, 8 PASS, 9 FLAG, 10 NOT RUN, 11 FLAG, C FAIL, F FLAG, I FLAG, P N/A, G PASS. Errata 1–6. Q-1..Q-10, RF-1..RF-11, REQ-1..REQ-7. Handed to Q4: rows 147–154, 158.
- Entry 5 `07.1_Step7_Gates_Q2.md` FULL, 751 lines (two Reads, 1–380, 381–751). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q2: Phases 4 to 8"; middle L376 BLANK (sed printed nothing); last L751 "| 12 | Gate 4 partner rationale | ..." (sed). DONE.
  Notes: Q2 verdicts 0 FAIL, 1 PASS, 2 PASS, 3 FAIL, 4 PASS, 5 FLAG, 6 FLAG, 7 NOT RUN, 8 PASS, 9 FLAG, 10 NOT RUN, 11 FLAG, C FAIL, F FLAG, I PASS, P N/A, G PASS. Errata 1–6 (its erratum 6 = Q1's erratum 6 datasheet lag, count once). Q-1..Q-10, RF-1..RF-7, REQ-1..REQ-7, HF-1..HF-10.
- Entry 6 `07.1_Step7_Gates_Q3.md` FULL, 805 lines (two Reads, 1–400, 401–805). First "# Kunlun — ULM Step 7 (QA: the gates), sub-unit Q3: Phase 4 again ..."; middle L403 "P10 L352 (row 166): Line's Landing: ..." (sed); last L805 "| 270 | P9 row 35's proposed wording (E-11) | ..." (sed). DONE.
  Notes: Q3 verdicts 0 FAIL, 1 FAIL (instrument), 2 FAIL, 3 FAIL, 4 PASS, 5 FLAG, 6 FLAG, 7 NOT RUN, 8 PASS, 9 FLAG, 10 NOT RUN, 11 FAIL, C FAIL, F FLAG, I PASS, P N/A, G PASS. Errata E-1..E-16 (E-16 = the same datasheet lag). Q-1..Q-9, RF-1..RF-8, REQ-1..REQ-6.
- Entry 7 `.t8_Step7_sweeps_run2.md` FULL, wc -l 2193. Reading in chunks: 1–200, 201–400, 401–600, 601–820, 821–1270 done. Notes so far: §1 station-builder run 2 TOTAL 654 lines (L661), against 277 in run 1; new pass-file hits include spine L164, L165, L169, L170, L177 (the "station" forms), P2 L158–159, L187, L224, L226, L240, L252; P3 L144, L294, L297; P4 L80, L240, L495; P5 L62, L72–73, L77, L79, L167, L179, L344, L513; P6 L248, L266, L281, L329, L457; P7 L233–234, L319, L434, L530; P8 L160, L163; P9 L168, L207, L225, L240, L520; P10 L356, L761; 05 and 06 lines. §2 vocabulary sweep begins L663 (case-insensitive, more terms: booked, imposed, the pull, grudging tolerance).
  Chunks 1271–1730 and 1731–2193 done. §2 TOTAL 1486 hits (L2151), against 658 in run 1; spine L135–137 now hit (L1693–1695), P9 L169 "the pull" and L185 "booked" (L2009–2010), `06` L163 "deficit address" (L2147). §3 American English 16, all in Step 3 bundles (L2171). §4 other-location: unchanged, no phase file (L2175–2181). §5 tower: "TOTAL 0 lines in the pass files"; positive control 2 lines in the spec (L2185–2186). §6 density as in run 1 (L2190–2192). First "# Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)"; middle (1097th) "02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance" (sed); last L2193 "```" (sed). DONE.
- Off-list reads to settle disagreements between sub-units (brief §3; each a pass line a sub-unit cites; at most 60 lines): `04_Phase_09_Populations.md` L168 (cited by Q3 Q-2; one line, Read offset 168 limit 1); `04_Phase_03_Surface_and_Texture.md` L344 (cited by Q1 Gate 2 as Phase 3 row 151; one line, Read offset 344 limit 1). Nothing else opened.
- MANIFEST: 7 of 7 entries read.

*Notes for the reader of this file.* Kunlun is described on its own terms; no other location is named. Relations are written only as
Kunlun's own lines give them (the Mirny subnet; Hwy 37; the one neighbor on it; the shared airport outpost), and a second way in is
written by role. The national tower is referred to by its role only. Sub-unit files are cited as Q1, Q2, Q3 with their own row,
erratum and question numbers (Q1 "e3" = Q1 erratum 3; Q3 "E-5" = Q3 erratum E-5); run 2 of the sweeps is cited as "S2 L<n>". Every
verdict is PROPOSED and every recommended answer PROVISIONAL; nothing here is declared complete; no pass file is edited.

## Canon opened

| # | Entry | Admitted span | Lines | Status |
|--:|---|---|--:|---|
| 101 | `Kunlun/Datasheets/Step_7.md` | FULL | 39 | ✅ OPENED, first (citation-only datasheet). The brief names it `Step_7.md`; the list puts it in `Datasheets/`; the list governs |
| 102 | `00_RUNBOOK.md` | 2936–2977 | 42 | ✅ OPENED (Step 7's live lines) |
| 103 | `04_QA_Gates_and_Differentiation.md` | 96–422 | 327 | ✅ OPENED (Parts I and II; every gate) |
| 104 | `Kunlun/07.1_Step7_Gates_Q1.md` | FULL | 709 | ✅ OPENED |
| 105 | `Kunlun/07.1_Step7_Gates_Q2.md` | FULL | 751 | ✅ OPENED |
| 106 | `Kunlun/07.1_Step7_Gates_Q3.md` | FULL | 805 | ✅ OPENED |
| 107 | `Kunlun/.t8_Step7_sweeps_run2.md` | FULL | 2193 | ✅ OPENED, raw output read whole |

Off the list, to settle two disagreements between sub-units (brief §3; one line each, both cited by a sub-unit): Phase 9 L168 (Q3 Q-2)
and Phase 3 L344 (Q1 Gate 2, as Phase 3 row 151). **Refused:** nothing. The datasheet (entry 1) agrees with `04` L292–297 and runbook
L2938 on the gate set (twelve carried, five new: seventeen); its pointer to `QA_Gates_Full_Text_Quick_Reference.md` (L4) is not on this
list, and the three sub-units validated that sheet against `04` (Q1 rows 17–37; Q2 SV-1 to SV-20; Q3 rows 17–39: no DIFFERS).

## Gate verdicts, whole pass

Rule (brief §3): the narrowest sub-unit verdict; one FAIL anywhere is a FAIL; a gate one sub-unit did not run is credited to the one that did.

| Gate | Whole pass | Q1 | Q2 | Q3 | Why, in one line |
|---|---|---|---|---|---|
| 0 Completion claim | **FAIL** | FAIL | FAIL | FAIL | No file claims completion; open lists lag what was resolved (`DR-147`, the closure's season, Step 6's own REQ-4) and two self-claims are false (errata 101, 103–107) |
| 1 Coverage | **FAIL** | FLAG | PASS | FAIL | Every phase and step is answered; run 1's instruments failed known positives (case, terms, no tower control). The FAIL lies on Step 7's run 1, not on a pass file; run 2 answers it (RF-101 to RF-103; Q-102) |
| 2 General population | **FAIL** | PASS | PASS | FAIL | "Upkeep is the commonest work" against the pass's own counts (astronomy 41.9%, baseline 30.2%); the keepers called "a minority" at 52.4% (errata 108, 109; D-102) |
| 3 Internal contradiction | **FAIL** | FAIL | FAIL | FAIL | Ordinary Life read last (Q2, Q3) closes Phase 4's contradiction role with errata 108, 110–119 open |
| 4 Swap test | **PASS** | PASS | PASS | PASS | Real-world and generic partners only; the weakest under the swap recorded in each sub-unit (RF-104) |
| 5 Cross-location consistency | **FLAG** | FLAG | FLAG | FLAG | Flows cohere with the industry datasheet; where discards land is unwritten; one counterparty fact carried (F-102) |
| 6 Duplicate institutions | **FLAG** | NOT RUN (candidate handed on) | FLAG | FLAG | Within-location only: the held 10% sector against the baseline's upkeep; catalog pairs. Substitutes 3 and 4 run, 1 deferred, 2 not run (`06` L85–87, per Q3). Against-siblings half TERMINAL |
| 7 Research accounting | **FLAG** | FLAG | NOT RUN | NOT RUN | Credited to Q1: no per-pick changed / ornamented / withheld / omitted record on any admitted line (F-104; Q-105) |
| 8 Standout | **PASS** | PASS | PASS | PASS | The human split (Step 5 §7), on three sub-units' convergent candidates (see The standout) |
| 9 Asymmetry (second run) | **FLAG** | FLAG | FLAG | FLAG | The second run fires on mechanisms this pass wrote, in every sub-unit; each fire held as a reserved finding (F-105) |
| 10 Review Panel | **NOT RUN** | NOT RUN | NOT RUN | NOT RUN | Step 8 |
| 11 Plausibility | **FAIL** | FLAG | FLAG | FAIL | The Muster Room and the Link Point written as one room for 148,497 (erratum 120); station-scale texture flagged across all three (F-106) |
| C Canon, federated | **FAIL** | FAIL | FAIL | FAIL | Station-builder denials and an assertion inside findings (errata 121–124); the `DR-147` lag (101, 102); Step 6's axis cell (104) |
| F Frame integrity | **FLAG** | FLAG | FLAG | FLAG | Type, status and temporal frame hold; band texture at station scale (counted once, at Gate 11); the orbital threshold open (frame Q-4) |
| I Inheritance | **FLAG** | FLAG | PASS | PASS | The inherited station plant fits no class (Q1 Q-10); every count is under 3 : 1, Phase 9's own tags 3 : 27 (D-114) |
| P Parent reconciliation | **N/A** | N/A | N/A | N/A | Runs on a parent's pass; Kunlun has no written children; its decomposition is deferred (`DR-4`) |
| G Generator honesty | **PASS** | PASS | PASS | PASS | G2, G3, G4 independent; profiled before comparison; CF-1 to CF-9 mined; nulls kept; deficits researched after the profile |

## Errata

*Deduplicated from Q1 e1–e6, Q2 e1–e6 and Q3 E-1 to E-16; each with its source line and corrected statement, PROPOSED, credited. These
enter the Review Panel's brief as facts. None is applied mid-run (`DR-147` consequence row, rulings L2101, as the sub-units read it).*

**Gates 0 and C: lags and false self-reports**
- **101 (Gates 0, C).** The `DR-147` lag in the pass's own files: spine L151, L157, L296–299, L316, L329, L362–364, L383, L393, L396, L465,
  L487 (the national 0.0% / 69.8% and open CF-4); spine L306–309, contract L97 and L224, frame L322 (the early humans left open); the
  `Step_1_and_2` datasheet L32–33; the spec and census lines recorded at Phase 2 rows 33, 126. **Corrected:** beside each stale spine line a
  pointer to the amendment row that supersedes it (am. rows 132, 137, 147, 148, 155–158), subject to Q1 Q-1; contract L97 and frame G0-10
  marked answered by `DR-147` item 2; the rest on the after-run list. *(Q1 e6, rows 54–57, 120–124; Q3 row 161, spine rows 13, 16, 19.)*
- **102 (Gate C).** `Datasheets/Phase_7.md` L22 and L25: "Mandate 26.8% / Free 44.6%"; Half B 28.6 / 0.0 / 71.4; the two-thirds figure
  44,072 (35.7%). **Corrected, after the run:** §22 governs (`DR-147` item 1, rulings L2100): baseline 30.2% (44,809), mandated 26.2% (38,883),
  free 43.6% (64,805), on 148,497; Half B's live 30.2 / 0.0 / 69.8 given as the superseded model; the two-thirds figure 51,844 each, 34.9%
  (*basis:* §22's raw sector shares at flat national working values). Name this datasheet on the after-run list (D-110, D-111).
  *(Q1 e6, rows 46–47; Q2 e6, DD-9; Q3 E-16, row 48.)*
- **103 (Gates 0, 3).** P4 L106 (row 23), L223 (row 100), L294 (row 143), L349 (row 176), L413 (row 208) keep Hwy 37's closure season
  "provisional" after Phase 5 row 16 and Step 5 (SA §1 row 56) made it canon. **Corrected:** "Hwy 37's seasonal closure through the deep
  polar night is canon (Highways L174, via Phase 5 rows 16, 112); its length, who closes it, and the store's form are provisional."
  *(Q2 e1; Q3 E-13; D-112.)*
- **104 (Gates 0, C).** `06` L185 and L189 (row 69): the §3 Axis cell writes "the city is its own weather", one of Phase 3's three held
  wordings (P3 L151–152, P3 Q-7, DEC-1317). **Corrected:** "held: three provisional wordings (P3 L151–152; P3 Q-7)" until ruled; not
  inserted at Step 9 until then. *(Q3 E-1.)*
- **105 (Gate 0).** `06` L401 (S-1), L318 (Q-6), L296 (HF 101), L282 (row 92) still "pending" though L344 records REQ-4 answered.
  **Corrected:** as Q3 E-2 words each line (Phase 3's row supplied; the axis held in three wordings; the choice the developer's). *(Q3 E-2.)*
- **106 (Gate 0).** P4 L370 (row 185): "this phase never writes the made night as settled to one night", false of P4 rows 84, 119.
  **Corrected:** "rows 83 and 170 hold it unsettled; rows 84 and 119 carry the condition once erratum 110 is applied". *(Q3 E-3.)*
- **107 (Gate 0).** P10 L756: "No contradiction with Phases 1 to 9 was found." **Corrected:** "No contradiction was found by this phase's
  own check; Step 7 found the wording defects listed in its errata." *(Q3 E-4.)*

**Gate 2: the general population**
- **108 (Gates 2, 3).** P4 L229 (row 106) "Upkeep is the commonest work."; P4 L274 (row 128) "the commonest day"; P4 L375 (row 190) and P9
  L220 (row 33) the ordinary resident drawn from upkeep, "never" (P4: "not") from the observatory; P4 L413 (row 208); P10 L459 (row 263);
  P10 L742 (row 498). Against P4 row 77's own counts: astronomy 62,213 (41.9%), baseline 44,809 (30.2%). **Corrected:** "about 58 in 100
  residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; P10 row 263 "the upkeep
  hand (about 3 in 10 residents)"; never "upkeep is the largest work". Phase 3 L344, which writes upkeep as the commonest working
  *texture* beside both figures, is the reading this correction adopts and is not an erratum (D-102). *(Q3 E-5; Q-104 on its reach.)*
- **109 (Gate 2).** P10 L471 (row 275): "A scoped minority who dresses to go *in* to work". The keepers' two sectors are 77,766 of 148,497
  (52.4%; raw §22 shares on flat national working values). **Corrected:** "a scoped trade, about 52 in 100 residents by headcount, read
  broadly (instrument care, data, records); those who dress to go in to the cold rooms are fewer, with no share written"; P9 L393 (row 85)
  states the 52.4% and its broad reading. *(Q3 E-6.)*

**Gate 3: contradictions, Ordinary Life read last**
- **110.** The made night written as one settled night while P4 rows 83 and 170, Phase 3 row 144 and am. row 129 hold "one night or several"
  unsettled: P3 L345 (row 152), P2 L309 (row 113), P3 L388 (row 172), P3 L212 (row 77's heading only), P4 L202 (row 84), P4 L256 (row 119),
  P5 L267 (row 72), P10 L218 (row 78), P10 L549 (row 348). **Corrected:** "the city goes quiet at the hour, or hours, its agreement sets
  (one night or several: unsettled, P4 Q-2)"; row 119 "each resident dreams alone while she charges, at the hour her clock sets", "all at
  once" struck; P5 row 72 "at the hour the clock sets for her"; P10 rows 78, 348 add "(conditional; DEC-1514)". *(Q1 e1; Q2 e5; Q3 E-7.)*
- **111.** Step 3 L315 (row 170) and P2 L307 (row 111(a)) read §22's free share as a resident's free time, against am. L287 (row 137).
  **Corrected:** Step 3 row 170 "the resident outside every sector (no §22 line; am. row 137)"; P2 row 111(a) "spends her own time
  elsewhere". *(Q1 e2.)*
- **112.** P4 L293 (row 142), L277 (row 131), L79–80: "one road, one gate"; every route in "through the one neighbor". Phase 5 row 14 and
  SA §1 row 63 find Hwy 37 reaching the city from both ends. **Corrected:** "one road, Hwy 37, reaching the city from both ends; the
  founding launch came through the one neighbor; a way in from the northeast (Phase 5 row 14) held pending Phase 5 Q-11 and Stage B Q-5."
  *(Q2 e2; Q3 E-10; D-113.)*
- **113.** P4 L294 (row 143) and P8 L273 (row 70) seal the dark's company "for about 131 days", while Phase 5 row 16 and Phase 7 row 40
  hold the closure's length unwritten. **Corrected:** "through the closure, whose length is unwritten, inside a polar night of about 131
  days". *(Q2 e3.)*
- **114.** P5 L216 (row 42) and L339 (row 118) state the city's difficulty factor of 2.70 as settled; P4 row 160 says "Not settled".
  **Corrected:** "on Phase 4 row 160's reading, which am. row 177 disputes; not settled (Phase 4 Q-7)". *(Q2 e4.)*
- **115.** P10 L665 (null 446) "robots do not eat" against P10 L383 (row 192) "eating is warming" and P4 L231 (row 108); P10 L490 (row 294)
  "the city's kitchen"; P4 L205 (row 87) and L332 (row 168) quote the food layer's line unscoped. **Corrected:** as Q3 E-8 words it (no
  meal; siligel shipped, provisional, taken with no meal; the human food layer's line scoped; "the city has no kitchen"). *(Q3 E-8.)*
- **116.** P9 L220 (row 33) and P10 L383 (row 192): siligel "shipped in" without P4 row 88's provisional tag. **Corrected:** add
  "(provisional, frame AS-4)". *(Q3 E-9.)*
- **117.** P9 L222 (row 35) and L395 (row 87): "a newcomer corrected by the cold, not by anyone", unscoped beside the taught clock.
  **Corrected:** "corrected by the cold in the crossing customs, and led to the clock's hour". *(Q3 E-11.)*
- **118.** `06` L113 (row 39), L117 (row 43): "Kunlun has none" reads as no open season, against the pass's own light-month road season.
  **Corrected:** "Kunlun is occupied through every season, with no winter sun and little wind, and cannot be vacated". *(Q3 E-12.)*
- **119.** `05` L778 (Stage B row 60), L829 (row 100), L959 (Q-4) call the pass silent on the observatory's focus, which P4 L275 (row 129)
  carries from §22 (TENTATIVE). **Corrected:** "carried at Phase 4 row 129, focus TENTATIVE (§22 L2301)". *(Q3 E-14.)*

**Gate 11: scale**
- **120.** P10 L300 (row 114) the Muster Room, "The one warm room everyone goes to if warmth fails"; P10 L350 (row 164) the Link Point,
  "The one place a resident sends and receives outward messages", for 148,497 at about 9,900 per km², against row 103's own "never one room
  at the city's scale". **Corrected:** "a warm room beside the Reserve where those near it go if warmth fails; how many is unwritten"; "a
  place where residents send and receive outward messages through the relay; how many is unwritten". *(Q3 E-15.)*

**Gate C: the station-builder rule (runbook L2944: a denial is the same violation as an assertion)**
- **121.** P2 L158 (row 50): "The row stands on two grounds, neither the station: ... Never because of the real station: its operator is a
  coordinate only (`DR-19`)". **Corrected:** "The row stands on two grounds: geography for the founding (Register L64) and the joint
  agreement for the lead (`DR-85`; Step 1 RF-1)." *(Q1 e3.)*
- **122.** Spine L169 (G4, "Who"): the lead on the joint agreement, then "never because of the station" (pointer on L170). **Corrected:** the
  positive ground alone. *(Q1 e4.)*
- **123.** Step 1 L96 (row 18): "applied here because the top-tier origin nation and the real station's operator coincide (RF-1)" — an
  assertion. **Corrected:** "applied here as a guard (RF-1)", with no sentence saying why. *(Q1 e5.)*
- **124 (settled in this synthesis, D-109).** P9 L168 (row 2), opened at source: founders "on relation and geography (Step 1 rows 15–16),
  never the real station's operator", a denial clause set beside the founding and top-tier stocks: the shape of erratum 121. **Corrected:**
  strike "never the real station's operator"; keep "Founders come from the Founding Register only (`DR-19`) ... on relation and geography".
  This is the final form Q3's own recommendation gives ("prefer citing `DR-19` alone"); only its label differs. Subject to Q-101.

*Datasheet differences (not gate FAILs; the live source governs; for the after-run list):* `Step_7.md` L3 (pointer cut into a sentence),
L13 (Gate 4's partner rule reads inverted; reword to `04` L144, D-115), L15 (substitutes unqualified; `04` L167 admits 3 and 4 only), L19
(stale Review Panel pointer), L31–32 (the older datasheets' 13.5 / 19.3 km², Q3 row 46), L33–35 (the `Step_-1` datasheet's addresses sit
+11 off the live spec, Q1 row 45); `Phase_7.md` L17 (dated), L28 (the 10% sector held, `DR-148` item 3), L35 and L44–46 (undated negatives),
L37–39 (the burden model, superseded per `05` L370). *(Q1 rows 38–53; Q2 DD-1 to DD-15; Q3 rows 40–53.)*

## Flags

| # | Gate | Flag | Developer question (cited where filed) |
|--:|---|---|---|
| F-101 | 1 | Run 1's limits: station-builder terms missed "the station" denials; vocabulary case-sensitive; tower block had no control | Filed as Q1 REQ-3/4, Q2 REQ-3/4, Q3 REQ-5/6; **met by run 2** (RF-101 to RF-103); placement of the FAIL: Q-102 |
| F-102 | 5 | Where discards land: the return haul's destination; what the Ice Pit puts into ice that moves ~10 cm a year and is cored | Q3 Q-3 (Q2 RF-4; Q1 Gate 5) |
| | 5 | P5 row 27 carries one fact of another location (another location: not used) | Q2 RF-5; terminal check |
| | 5 | `Phase_7.md` L37–38 (coolant and siligel made in the city) against frame AS-4 (siligel shipped) | Q1 Q-2; answered in part: `05` L370 (§6 row 82) holds that model superseded (Q3 row 52; D-111); REQ-107 confirms at source |
| F-103 | 6 | §22's held 10% sector against the baseline's upkeep and robot maintenance | Q2 Q-2 |
| | 6 | Catalog pairs: the Hub's parts; siligel handed out or self-served; Big Hall and Muster Room; three off-clock rests; Relay Room, Link Point, Line's Landing; Record Vault and Core Rooms; three reception points; Charging Rooms and Warm Rooms | Q3 Q-4 (covers Q1 Q-3; D-103) |
| F-104 | 7 | No per-pick accounting on any admitted line; Step 3 L183's "several" is not a count | Q1 Q-4 (where it lives); Q-105 (the verdict if absent); REQ-102 |
| F-105 | 9 | Fires: the pull's unheld resident (Q1 RF-4); a founder's return (RF-5); the separate reserve (RF-6); the lifting practice (RF-7); the made night's out-of-step keeper (RF-8, D-106); the burial ground's route back (RF-9) | Q1 Q-5 (burial ground), Q1 Q-6 (FLAG or PASS for a recorded fire) |
| | 9 | The fetch against a resident who chose to stay out (D-118) | Q2 Q-4 |
| | 9 | Membership by wintering: the member away at the closure; the robot held against her plan; the member who leaves | Q2 Q-5 and Q3 Q-5, one mechanism; answer once |
| | 9 | Keys held by few and the go/no-go call, no decided-against side written | Q3 RF-6 (government waits, `DR-137` item 11) |
| F-106 | 11 | The winter store at city scale; the separation ring at ~9,900 per km²; "the same company", one store gauge, "every face in the warm room" | Q1 Q-7, Q-8; Q2 Q-6, Q-7 |
| | 11 | The company of a dark at city scale; no vehicle written for a season's store and the lift | Q3 Q-6, Q-7 |
| | 11 | Phase 3 row 92 "nobody stands about outside"; the deposit's tonnage; 62,213 astronomy workers (D-108); upkeep at flat national rates; the human cut of the national road | Q1 rows 117–119 (RF-10); Q2 flags 3–4 (P5 Q-2) |
| F-107 | F | Band texture at station scale (counted once, at Gate 11); the orbital threshold; `Step_-1` boundaries not checkable | frame Q-4 (via Q1 row 135); REQ-103 |
| F-108 | I | The inherited station plant under `DR-24` to `DR-26` fits no class; the pass's own classification missing before Phase 9 | Q1 Q-10; Step 1 Q-13; Q3 Q-9 |
| F-109 | 3 | P4 row 83 "below freezing" against "no rate or temperature is written"; firn ~−58 °C against a core store ~−50 °C; P8 rows 30, 81 "the made night's hour" without the caveat | B2 Q-6 (filed; recommended "charging a cold cell does permanent damage"); Q3 row 98; Q2 wording note |
| F-110 | C | The 6–8 cm snow range's 8 cm end carried without its "comparable, unadopted" standing; Phase 10's axis shares one of Phase 3's wordings | SA Q-1 (via Q3 row 168; D-107); Q3 Q-1, Q-8 |
| F-111 | 4 | Two axis wordings survive the swap whole or nearly (P8 row 92; P7 row 94) | Q2 Q-1 |

## What Gate 11 cleared and what it flagged

*The weakest gate, run by the same faculty that reads the pass; both lists kept so a later external catch can be checked against them.*
**Density, hand-checked by every sub-unit and matched by S2 L2190–2192:** 148,497 ÷ 15 km² = 9,899.8 and ÷ 21 km² = 7,071.3 per km². The
area was built from the population at the band's densities, so the division returns its own input: its zero is a construction, not a
finding (Q1, Q2, Q3). The scale question carries the gate.

**Flagged → FAIL:** the Muster Room and the Link Point as "the one" room and "the one place" for 148,497 (erratum 120).
**Flagged:** the station-scale ring of separation under a ~14 m lid (radius ~2.19–2.59 km on a stated disc assumption; Q1 row 115); the
sealed town on a store, rested on crews of 2 to ~7,000 (Q1 row 116; Q2 flag 1); station singulars read as a crew ("the same company", one
store gauge, "every face in the warm room", "nothing marks her absence until morning"; Q2 flag 1); Phase 3 row 92's "nobody stands about
outside" against canon's standing robot (Q1 row 117); the deposit, 270,000–504,000 t a year with the share kept clear unwritten (Q1 row
118); 62,213 astronomy workers against real crews of ~85–100 (Q1 row 119); upkeep at raw flat national rates in the hardest conditions (Q2
flag 3); the national road cut for humans, an inference (Q2 flag 4); the company of a dark at city scale (Q3 row 142); no vehicle for a
season's store and a city-wide lift (Q3 row 143); other catalog rows 102–185 not run row by row (Q3 RF-7); a self-served draw point at city
scale (Q3 row 141).
**Cleared:** no breath clouds and no breath, food or oxygen for residents; warmth as the scarce thing; altitude costing a robot nothing;
outdoor work in short bouts; the glove's trade; carried things waiting out condensation; a whole-city charging night as national canon;
about 58 in 100 not in astronomy; the burial ground in the city; no origin row a majority (15.09%); haul pulses in the light months
(conditional); one carer per ~80 residents (1,856.2 at 12.5 per 1,000); the free share as heads, not hours; the Warm Rooms as many rooms;
the commute as exposure, never as distance; a watcher paying from her own reserve; workforce equal to population; "the line of hands" as one
haul's scene; withholding warmth priced as maiming; materials in cold; the Watchers' placement; chambers at the outpost; membership by
wintering as behavior (conditional on the store); the town ~4.4–5.2 km across on a stated circle; the snow surface rate as arithmetic,
18 ÷ 0.31 = 58 mm to 24 ÷ 0.30 = 80 mm (D-107). *Whose behavior:* every flagged and cleared row is written for robots or equipment; none
for a living human (Q1). *(Q1 rows 115–119 and cleared list; Q2 Gate 11; Q3 rows 139–156.)*

## The standout (Gate 8)

**The human split: one property of the site produces both halves of the city's relation to humankind.** An altitude and cold lethal to a
human body, which cost a robot's body nothing, stop every living human at the city's edge and hold inside that edge the dead of the only
humans who ever lived there, the node period's, to whom the robots owe a burial by their own standard (`05` L445–448 via Q3 Gate 8). Its
sharpest wording is P9 row 71: contact without presence for the living, presence without contact for the dead (Q3).

**Why this one.** (1) It fails every swap partner every sub-unit tried (Q1 row 88; Q2's Gate 4 row for P6 row 74; Q3 row 99): no real
station holds the dead of a people it can never admit. (2) It stands on tier-1 legs (`DR-147` items 2(b)–(d); `DR-148` items 2–3;
`DR-149`) and costs the pass no invention: form, rite and monument stay reserved. (3) It is the least exposed finding under Step 6 (`06`
row 37, per Q3), and Step 5 checked both its legs (SB §1). (4) Each sub-unit put it forward in its own words: Q1 row 96 ("the city's only
human population is its dead"), Q2's alternative (P6 row 74, "a burial that only those not of their kind can tend"), Q3's pick. Those three
read one pass, so the agreement counts once (`DR-141` item 3); it shows the finding is easy to see, not that it is proved three times.
**Its exposed leg:** an absence at the visitor scale (no living human of any kind inside the edge at the height; `05` L484–485), and the
pass's own contribution is the consequence, not the canon (Q2 RF-6). **Not taken:** Q2's pick, membership by wintering (P5 row 72), which
Q3's Gate 4 finds surviving the swap almost unchanged (row 104) and Q2 itself finds surviving in part; Q1's spine two-kind standing cost
(rows 54–55), strong but true in form at any cold station (Q1 row 86). Both stay candidates for Step 8 (D-105).

## Disagreements between sub-units

| # | Point | Q1 | Q2 | Q3 | Settled | How |
|--:|---|---|---|---|---|---|
| D-101 | Gate 1 verdict | FLAG | PASS | FAIL (instrument) | **FAIL**, on Step 7's run 1 | Brief §3's rule; `04` L111–118 makes the instrument the gate's important half. Run 2 now finds the known misses: Step 1 L98 (S2 L48), spine L169–170 (S2 L374–375), spine L135–137 (S2 L1693–1695), P9 L169, L185 (S2 L2009–2010), `06` L163 (S2 L2147); the tower scan has a control (S2 L2186). No pass erratum (Q-102) |
| D-102 | Gate 2: "commonest" upkeep | PASS (Phase 3 row 151) | PASS (P4 row 128; P7 row 9) | FAIL (E-5) | **FAIL** on the headcount lines | 62,213 > 44,809 by every sub-unit's own hand check. Phase 3 L344, opened: it states both figures and calls upkeep "the commonest working texture", the texture reading E-5 itself proposes; Q1's PASS on it stands. P7 row 9 ("first upkeep") is not checkable here (Q-104) |
| D-103 | Warmed charging places vs warm rest rooms | possibly one named twice (RF-3) | one institution, three names, used consistently | one institution (DEC-1654) | **One institution**, inside Q3 Q-4 | All three agree on the object; only the naming is open |
| D-104 | Did the pass state its Part III.4 substitutes? | — | "no file says so" (HF-2) | `06` L85–87 says so | **Stated, at `06` L85–87** | Different files; both true |
| D-105 | Standout | buried humans / two-kind standing cost | membership by wintering (alt. P6 row 74) | the human split | **The human split** | Content: it fails every swap; Q2's pick survives it (Q3 row 104) |
| D-106 | Gate 9: the made night as a warmth schedule | fires (RF-8) | — | holds as conditional (row 133) | **Fires** | Both find the route back unwritten; a missing route back is the gate's fire (`04` L223–224) |
| D-107 | Gate 11: 6–8 cm of snow | cleared (24 mm, Step 3's mean) | not reproduced on its list (Q-8) | cleared; Gate C flag on standing | **Cleared as arithmetic; flagged on standing** | 18 ÷ 0.31 = 58 mm; 24 ÷ 0.30 = 80 mm. Q2's list lacked Step 3's 24 mm. The 8 cm end rests on a comparable, unadopted (SA Q-1) |
| D-108 | Gate 11: 62,213 astronomy workers | flagged | cleared (read broadly, P7 row 4) | basis unstated in P9 (RF-3) | **Flagged for Step 8** | The narrower view; it also carries erratum 109 |
| D-109 | Denial lines outside Q1 | errata inside findings (e3–e5); guard lines to the developer (Q-9) | developer questions (Q-9, Q-10) | no violation (Q-2) | **One rule (Q-101):** a denial inside a finding, beside a positive ground or a nation's row, is an erratum; method and disposition guard lines and `DR-25`/`DR-28` lines about the program or history go to the developer | P9 L168, opened, has erratum 121's shape (erratum 124); P7 L233–234 and P6 row 75 name no builder and sit beside no nation |
| D-110 | Cause of the datasheet's 26.8% / 44.6% | 37.5% of a 71.4% tier | — | the old halves on 123,449 | **The same arithmetic** | 0.375 × 0.714 = 0.26775 on any base; 33,054 ÷ 123,449 = 26.78%; only 44,072 is shown on 123,449 (66,107 × 2/3) |
| D-111 | Half B in erratum 102 / the burden model | superseded only / a tension (Q-2) | live 30.2 / 0.0 / 69.8 | superseded (`05` L370) | **Both written; Q1 Q-2 answered in part** | No contradiction of fact; REQ-107 confirms the burden lines at source |
| D-112 | Gate of the closure-season erratum | — | Gate 0 | Gate 3 | **One erratum (103), both gates** | Counted once |
| D-113 | The second way in | — | names it, via Phase 5 row 14 | pending (Stage B Q-5) | **Held pending** | Claims least; both agree on Hwy 37 from both ends |
| D-114 | Gate I verdict and counts | FLAG; 3:5, 6:6, 4:10 | PASS; 5:10, 6:10, 3:12 | PASS; 3:27 (P9's own tags) | **FLAG** (rule); counts all recorded | Only Phase 9's 3 : 27 rests on the pass's own tags; every count is under 3 : 1. The Aggregated placements stay open (Q1 row 230) |
| D-115 | `Step_7.md` L13 | "two readings" | inverted (DD-2) | inverted (row 42) | **DIFFERS; reword to `04` L144** | All three agree on the rewording |
| D-116 | Gate 4's weakest | P3 rows 120, 127 | P8 row 92, P7 row 94 | the closure shared (row 104) | **All recorded** (RF-104) | Different findings, not different facts |
| D-117 | `DR-147` applied-list check outside Q1 (Q1 REQ-7) | asked | applied in every Q2 file | applied in P4, P9, SA | **Met** | Lags only in the datasheet and the spine (errata 101, 102) |
| D-118 | Gate 9: the fetch | — | fires (chosen stay) | holds (stranding) | **Both** | Different decided-against residents |

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| 101 | **Step 8** | Errata 101–124 as facts in the Review Panel's brief |
| 102 | **Step 8** | The standout and its exposed leg (the visitor-scale absence), for the Lover faculty's question; the runners-up (membership by wintering; the two-kind standing cost) |
| 103 | **Step 8** | The weakest under the swap (RF-104), for the swap-minded positions, the Passer-Through and the Neighbor |
| 104 | **Step 8** | Gate 9's fires (F-105), membership by wintering in both directions first |
| 105 | **Step 8** | Gate 11's flagged and cleared lists, whole, and the keepers' 52.4% for the general-population positions |
| 106 | **Step 9** | Record every erratum as PROPOSED, never applied mid-run; the datasheet differences on the after-run list; name `Datasheets/Phase_7.md` on `DR-147`'s after-run list |
| 107 | **Step 9** | Recording law: run 1's instrument failure and run 2's fix, with the known cases each proves (D-101); Gate 3 closing Phase 4's contradiction role with its errata open |
| 108 | **Step 9** | Run 2's new hits not yet read in context (REQ-101); ledger and game vocabulary in place files (RF-102; Q3 RF-1, RF-2); Phase 3 L211, L213 (Q1 row 159) |
| 109 | **Step 9** | Do not insert `06` §3's Axis cell until P3 Q-7 is ruled (erratum 104) |
| 110 | **Terminal check** | Gate 6's against-siblings half; the weakest under the swap, Phase 3 row 127 and the closure shared first; `06` RF-3 (eight of ten axes on one property) |
| 111 | **Terminal check** | Phase 10's axis sharing Phase 3's wording (Q3 RF-8); P5 row 27's counterparty fact; `Phase_7.md` L30's comparative of orbital reach; P9's originated rows 54, 58, 71 |

## Questions for the developer (Q)

| # | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-101 | One station-builder rule for the whole pass (consolidates Q1 Q-9, Q2 Q-9 and Q-10, Q3 Q-2; Q3 HF 190 asks for one decision): which denial-form lines are errata? | Inside a finding, where a positive ground or a nation's row stands beside the denial, keep only the positive ground (errata 121, 122, 124; 123 is an assertion). A method or disposition line restating `DR-19` without naming a nation stands, cited to the ruling alone in its final form. Lines reciting `DR-25`/`DR-28` about the program, history or makers (P7 L233–234; P6 row 75; P2 L252) are not builder denials and stand. Reword the contract's persistence test with no operator in it (Q1 Q-9) |
| Q-102 | Gate 1: does a FAIL that lies on Step 7's own run-1 sweep, since answered by run 2, count as the pass's Gate 1 FAIL? | Yes, as the record of the gate; the pass carries no Gate 1 erratum; Step 9 logs run 1's limits and run 2's fix under the recording law |
| Q-103 | Gate 8 (Q2 Q-3 asked between P5 row 72 and P6 row 74; Q1 row 154 between rows 96 and 97): is the standout the human split? | Yes: the human split as Step 5 §7 writes it, with P9 row 71's wording; membership by wintering and the two-kind standing cost stay runners-up |
| Q-104 | Erratum 108's reach: P7 row 9 ("A Kunlun working life is first upkeep, warm rest and crossings, not the eyepiece", quoted in Q2's Gate 2) has the same shape. Is "first" a headcount claim? | Treat it as erratum 108's class unless "first" means the texture every day shares; read its line after the run (REQ-106) and, if a headcount claim, apply erratum 108's wording |
| Q-105 | Gate 7: if the unit and group files carry no per-pick changed / ornamented / withheld / omitted record, is Gate 7 a FAIL? | Yes, with the fix "compile the per-pick table" (Q1 row 150's proposal); FLAG until those files are read (REQ-102) |

## Reserved findings (RF)

| # | Finding |
|---|---|
| RF-101 | Run 2's station-builder scan returns 654 lines (S2 L661) against run 1's 277 and is now proved on the known denials (Step 1 L98; spine L169–170). Its new hits in pass files were read in context by no sub-unit: spine L164, L177; P2 L187, L252; P3 L294, L297; P4 L80, L240; P5 L77, L179, L513; P6 L248, L281, L329; P7 L319, L434, L530; P8 L160; P9 L207, L225, L240, L520; P10 L356; `06` L121. As displayed (220 characters), most name the station only as inherited plant, records or methods (`DR-24` to `DR-26`) or as no prior population (`DR-28`); P2 L252 ("the real station's people bridged nothing") is denial-shaped and falls under Q-101 |
| RF-102 | Run 2's vocabulary sweep returns 1,486 hits (S2 L2151) against 658, case-insensitive with more terms. New place-file hits: "booked" across Phases 3–10 (the pass's own §22 accounting word), "the pull" (P2 L77, L196, L257, L278, L284, L305, L331, L380; P4 L304; P5 L245, L296; P7 L292; P9 L169, L192, L193, L259), "imposed" (P3 L211). For the translation pass with Q3 RF-1 |
| RF-103 | The tower-name scan's zero now stands: 0 lines in the pass files, 2 in the spec as a positive control (S2 L2185–2186) |
| RF-104 | Weakest under the swap, whole pass: the closure shared and membership by wintering (Q3 row 104); P8's axis, then P7's (Q2); Phase 3 rows 120 and 127 (Q1). Every one stands on a cold station's shared shape; Kunlun's part is the robot body, the scale or an absence |
| RF-105 | Run 2's American English hits (16) and other-location hits all lie in Step 3 bundles, the readiness check and the log; none in a phase or step file (S2 L2155–2181) |
| RF-106 | Phase 3 L344 states astronomy's 41.9% and the baseline's 30.2% side by side and keeps upkeep as the commonest working *texture*: the reading erratum 108 adopts, and the pass's own model for correcting P4, P9 and P10 |

## Requests (REQ)

| # | Request |
|---|---|
| REQ-101 | Read run 2's new in-pass station-builder hits (RF-101) in context against Q-101 |
| REQ-102 | The unit and group files' per-pick accounting, reconciled with `DR-147`'s 93 pick rows; a number for Step 3 L183's "several" (Q1 REQ-6) |
| REQ-103 | `Step_-1.md`'s excluded-section boundaries and `00_Frame.md`'s Phase 0 block, for Gate F (Q2 REQ-2, REQ-6; Q3 REQ-3) |
| REQ-104 | Extent L631 and the spec's own stated area, for Gate 11 (Q2 REQ-1; Q3 REQ-1, REQ-2) |
| REQ-105 | READER L15, for Phase 3 row 44's −61.4 °C (Q1 row 85) |
| REQ-106 | Phase 7 row 9's line, for Q-104 |
| REQ-107 | `01_Burden_Scoring_Model.md` L100–113 at source, to close Q1 Q-2 beside `05` L370 (Q1 REQ-5) |
| REQ-108 | `DR-151` at its rulings line (Q1 REQ-2); Step 3 L166's "whole pick list" against the coverage tracker (Q1 REQ-1) |
| REQ-109 | P3 L152 past its cited line, to confirm Phase 3 chose no axis wording (Q3 REQ-4) |

*Note above the PROOF blocks: no PROOF line below carries a name the brief forbids, so no EXEMPT line is needed.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_7.md
LRANGE: FULL
LINES: 39
L1: # Kunlun — Datasheet · Step 7 (QA, 17 gates)
LMID: | 11 | Plausibility | Would a person actually do this, at this cost, for this reason? Mechanical sub-check: population ÷ area | §Gate 11 |
LLAST: Tier C figures, which several gates will check against.
QUOTE: **against-siblings half is TERMINAL, not run in-run.**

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
QUOTE: **Verdict: FAIL** (erratum E-15: the Muster Room and the Link Point, one scale error counted together).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step7_sweeps_run2.md
LRANGE: FULL
LINES: 2193
L1: # Kunlun — Step 7 mechanical sweeps (orchestrator, raw output; a hit is not a defect)
LMID: 02.1_G7_Unit_Kunlun_K08.md:434:grudging tolerance
LLAST: ```
QUOTE: POSITIVE CONTROL (run 2): the same pattern over the city spec, a file known to carry the name: 2 lines (a nonzero count proves the scan can find a hit)
