# T8 Round 1, reader A — Kunlun ULM Step 5, Stage A, bundle 1 (the early files and Phase 2)

Run mode WARM; no graph tool (`DR-145` item 2: the hook that fired on every Read was disregarded on that ground). No web search, no
fetch, no grep. Only `wc -l` and `sed -n 'Np'` were run, on listed files, inside admitted ranges. No read-last file was opened.

## 0 · Reading log
- (started 2026-12-02) Brief read in full. List file read: 19 entries (agrees with the brief's count; the list governs either way).
- E1 Step_5.md FULL, 21 lines (wc 21; Read shows a phantom 22). first "# Kunlun — Datasheet · Step 5", mid 11 "contaminating every earlier phase.", last 21 "written." DONE.
- E2 Step_-1.md FULL, 47. first "# Kunlun — Datasheet · Step −1", mid 24 "> (L160–170) made the station" (carries a demonym: EXEMPT), last 47 "declaration — none of this exists". DONE.
- E3 Step_0.md FULL, 29. first "# Kunlun — Datasheet · Step 0 & Phase 0", mid 15 "| Coordinates / real-world basis" (carries the real station's operator nation: EXEMPT, conservatively), last 29 "asymmetry check, reserved decisions". DONE.
- E4 Step_1_and_2.md FULL, 46. first "# Kunlun — Datasheet · Step 1, Step 2", mid 23 "| Climate — precipitation regime", last 46 "run.". DONE.
- E5 Step_3.md FULL, 13. first "# Kunlun — Datasheet · Step 3", mid 7 "|---|---|---|", last 13 "names a real deficit to aim at". DONE.
- E6 Phase_2.md FULL, 30. first "# Kunlun — Datasheet · Phase 2", mid 15 "| Census I | 0 H / 148,497", last 30 "yet for Kunlun.". DONE.
- Working note: the 24 per-nation counts in Phase_2.md L12 sum (by my own arithmetic) to 148,497, not the 135,226 the line's parenthetical states. Step_1_and_2 L33 "71.4% of distinctive" vs its own L32 numbers (64,805 / 103,688 = 62.5%). L34 28.6% x 135,226 = 38,674 (the required workforce was computed on 135,226, not on the 148,497 its Residents column shows).
- E7 00_RUNBOOK.md 2760-2895, 136 lines. first "# Step 5 — Reconciliation", mid 2827 (68th) "> the ruling and is corrected.)*", last 2895 "citations only. **Sweep with word boundaries". DONE. (Other locations in method examples read as method only.)
- E8 02_Generators 610-633, 24. first "## 5.3 The both-are-true test", mid 621 (12th) "different objects and both stand.", last 633 "> (public/private, mainstream/counterculture". DONE.
- E9 05_Input_Contract 468-649 + 662-741, 182+80 = 262. first "## 6.1 The circularity rule", mid 598 (131st; blank, checked by sed), last 741 "   pre-contamination review has already". DONE.
- E10 04_QA_Gates 156-212, 57. first "**Gate 6 — Duplicate institutions.**", mid 184 (29th) "> ### ⚠⚠ Before recording ANY mismatch", last 212 "> disposition is the Review Panel's". DONE.
- E11 03_Phase_Spine 232-270, 39. first "## 0.4 ⚠ DRAFT ORDER", mid 251 (20th) "  They cannot run inside the phase", last 270 "\"pending Phase Y\" about a later phase". DONE.
- E12 DEVELOPER_RULINGS_LOG 1527-1528,1602,1612,2095-2121 = 2+1+1+27 = 31. first 1527 "| **Developer, verbatim** | **Headcount:**" (names other locations: EXEMPT), mid 16th = 2106 "## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS", last 2121 "| **Files** | ... 17:08. |". DONE.
- E13 02_Spine 1-23, 89, 95-500 = 23+1+406 = 430. first "# Kunlun — ULM Step 2: the spine", mid 215th = L285 "  thing that can be cut without anything breaking", last L500 blank (sed). DONE.
- Working notes (spine): written before `DR-147` (rows 13, 19, CF-4 on the national 0.0% / 69.8%; CF-7 flagged open); row 63 says Band 4; extent 15 / 21 km² (148,497 / 10,000 = 14.85) against the datasheets' "13.5 / 19.3" (which are 135,226 / 10,000 and / 7,000).
- E14 00.1 contract 1-21, 172-451, 497-576 = 21+280+80 = 381. first "# Kunlun — ULM Step −1: the input contract", mid 191st = L341 "| L116–L116 | EXCLUDED | — | A pointer to a multi-city", last L576 "- **Q-23 — Blank lines inside excluded sections". DONE.
- Working notes (contract): the spec line numbers in Step_-1 datasheet L17–25 do not match the contract's line map (§5, coverage 1–261). Phase_2 datasheet L13, L14, L19, L20 carry superseded or excluded spec text. Contract Q-5 ("robots only, from the founding") was answered against its recommendation by `DR-147` item 2.
- E15 00_Frame 1-20, 84-363, 380-556, 582-687 = 20+280+177+106 = 583. first "# Kunlun — ULM Step 0: the frame", mid 292nd = L355 "| G0-43 | `06` L55–56 | Add your worked examples", last L687 "  characterizes no place, and carries nothing about another location". DONE.
- Working notes (frame): its §8 (DD-n datasheet differences) lies outside my spans; visible references: Q-10 (DS L14 extent), DD-8 (density basis), DD-12 (DS L20 "harmless to a robot"), G0-45 (DS L3 "pass has NOT started"). Frame line 3: Band 4; "The Band 5 distributional analysis does not arise".
- E16 01_Inherited 1-20, 62-202, 240-406 = 20+141+167 = 328. first "# Kunlun — ULM Step 1: the audit of what is inherited", mid 164th = L242 "### Reserved findings (RF): found, not adopted here", last L406 "  (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18". DONE.
- Working notes (Step 1): its datasheet-differences table (rows 82–104) lies outside my spans; visible through its Q-12 and REQ-8/11: rows 86, 92, 95, 97, 98, 99, 100, 101, 102. Credited, not re-found.
- E17 02.2 amendment 1-21, 262-414, 435-479 = 21+153+45 = 219. first "# Kunlun — ULM Step 2 amendment (Stage B2)", mid 110th = L350 "| 176 | Workforce | 148,497", last L479 blank (sed). DONE.
- Working notes (amendment): row 220 says "the deferred Band-5 decomposition"; the frame declares Band 4. Rows 1–118 and 197–209 lie outside my spans.
- E18 03_Research 1-21, 66-326, 440-471 = 21+261+32 = 314. first "# Kunlun — ULM Step 3: Research", mid 157th = L201 "| 94 | Huts that close for winter", last L471 "B7 HF-1 to HF-5. (C)". DONE.
- Working notes (research): row 14 vs spine row 2; row 47 vs DS 18 mm / 90%; row 18 vs DS "approaching 5,000 m"; row 1 vs DS 3–5 m/s; rows 10, 93 vs DS skiway rows; row 272 (climate period 2005–2025, approved).
- E19 04_Phase_02 1-20, 142-333 = 20+192 = 212. first "# Kunlun — ULM Step 4, Phase 2: composition and arrival", mid 106th = L227 "| 83 | **The Acts** |", last L333 "| 126 | **After the run** | Datasheet corrections". DONE.
- Working notes (Phase 2): its datasheet-difference rows 31–40 lie outside my spans; visible through its row 126: rows 31–33, 38, 39, 40. Credited.
- All 19 entries read. PROOF fields compared read-only against the sources (sed on positional lines) before hand-back.

## Canon opened

| # | Entry | Span read | Status |
|--:|---|---|---|
| 1 | `Datasheets/Step_5.md` | FULL (21) | ✅ OPENED; 3 table rows (L16–18) |
| 2 | `Datasheets/Step_-1.md` | FULL (47) | ✅ OPENED; 5 excluded-section rows (L17–21), 14 table rows (L30–43) |
| 3 | `Datasheets/Step_0.md` | FULL (29) | ✅ OPENED; 16 table rows (L11–26) |
| 4 | `Datasheets/Step_1_and_2.md` | FULL (46) | ✅ OPENED; 27 table rows (L14–40) |
| 5 | `Datasheets/Step_3.md` | FULL (13) | ✅ OPENED; 3 table rows (L8–10) |
| 6 | `Datasheets/Phase_2.md` | FULL (30) | ✅ OPENED; 16 table rows (L11–26) |
| 7 | `00_RUNBOOK.md` | 2760–2895 (136) | ✅ OPENED |
| 8 | `02_Generators_Capability_and_Symbols.md` | 610–633 (24) | ✅ OPENED |
| 9 | `05_The_Input_Contract.md` | 468–649, 662–741 (262) | ✅ OPENED |
| 10 | `04_QA_Gates_and_Differentiation.md` | 156–212 (57) | ✅ OPENED |
| 11 | `03_The_Phase_Spine.md` | 232–270 (39) | ✅ OPENED |
| 12 | `DEVELOPER_RULINGS_LOG.md` | 1527–1528, 1602, 1612, 2095–2121 (31) | ✅ OPENED (`DR-85`, `DR-93`, `DR-94` item 3, `DR-147` to `DR-149`) |
| 13 | `02_Spine.md` | 1–23, 89, 95–500 (430) | ✅ OPENED |
| 14 | `00.1_Step_MINUS-1_Input_Contract.md` | 1–21, 172–451, 497–576 (381) | ✅ OPENED |
| 15 | `00_Frame.md` | 1–20, 84–363, 380–556, 582–687 (583) | ✅ OPENED |
| 16 | `01_Inherited.md` | 1–20, 62–202, 240–406 (328) | ✅ OPENED |
| 17 | `02.2_Step2_Amendment.md` | 1–21, 262–414, 435–479 (219) | ✅ OPENED |
| 18 | `03_Research.md` | 1–21, 66–326, 440–471 (314) | ✅ OPENED |
| 19 | `04_Phase_02_Composition_and_Arrival.md` | 1–20, 142–333 (212) | ✅ OPENED |

**Tier key used below** (runbook L2795–2800): **T1** hard canon (rulings, census arithmetic, a spec's explicit canon note, the
founding instrument, the Acts); **T3** derived datasheet; the pass's own files are Proposed. No vision material and no test-run
material is on this list; no row below rests on either. **The rulings spans confirm brief §4 items 4 and 5** at source: Option A
(L1528 item 5); Kunlun exempt from the share cut (L1528 item 3) and from the national placement at L1602 (another location: not used);
today's names for the heritage rows, 24 rows (L1612).

## Contradictions and reconciliations

*Test run = `02` §5.3 (L615–621) and the scales of `04` L196–200 (1 public/private; 2 mainstream/counterculture; 3 earlier/later
generation; 4 legal-procedural/narrative). "Am." = the Step 2 amendment; "Res." = Step 3 research; "Ph2" = Phase 2.*

| # | The two findings (file, line, row) | Test run | Resolution | Property, or canon, or why open |
|--:|---|---|---|---|
| 1 | Spine row 13 (L151: astronomy has no admitted parent need; national mandate 0.0%) and CF-4 (L291–299) **against** am. rows 132, 147, 158 (§22: half of astronomy and half of ice-core science mandated, 38,883) | Yes; scales 4 | **Canon outranks** | `DR-147` item 1 (T1, L2100): §22 governs. CF-4 narrows to its remaining object, the relay and the archive, which no admitted §22 line books (am. row 147). Spine row 13's third order is contradicted in part (am. row 182) |
| 2 | Spine row 19 (L157: free 69.8%, about 103,700) and silence row 48 (L329) **against** am. rows 137, 179 (free 43.6%, 64,805) | Yes | **Canon outranks** | `DR-147` item 1 (T1): "no phase writes ... its free share as 69.8%". The spine file stands unrewritten (am. L12); the synthesis should carry the amendment's figure wherever the spine's 69.8% is quoted |
| 3 | Spine row 19 / Ph2 row 99 (a resident outside the function has no written place) **against** §22's 60 + 15 + 15 + 10 = 100 sector allocation of every distinctive worker (am. row 137) | Yes; scale 4 | **Reconciled** | One property: the city counts its whole population as workforce. Two objects: labor shares in an accounting (procedural) and a resident's place in the city (narrative). §22 allocates time, not belonging; the tolerance stays a mechanism, its size unwritten (am. row 137) |
| 4 | Spine CF-7 (L306–309: L179's altitude as the founders' defining constraint against L91's "a robot is unaffected"; left open) **against** itself | Yes; scales 3 | **Reconciled, by canon** | `DR-147` item 2 (T1) and am. rows 148, 191: one property, the site's altitude joined to its cold; two objects, the early humans' bodies (bound; many died) and the robots' (the altitude does not touch them; the cold costs them) |
| 5 | Contract Q-5 / RF-6 (L506, L558: "robots only, from the founding"; the spec's human lines are revisit items) **against** `DR-147` item 2 (humans joined the robots in the early period; buried at what became Kunlun) | Yes; scale 3 | **Canon outranks, and reconciled** | `DR-147` item 2 (T1) overrides the recommendation; `DR-148` item 3 (`DEC-1197`, T1) places the node period before the founding, so the Register's robot founding and the early humans both stand: an earlier period and a later one |
| 6 | The early collaboration's two stocks (`DR-147` L2099–2100; Ph2 row 58) **against** the Register's founders (Künnarantaiga, Mongolia, the Sinian Federation; Step 1 row 15; Ph2 row 51) | Yes; scale 3 | **Reconciled, by canon** | `DR-148` item 3 (T1): the Register row stands unchanged; the node collaboration precedes the founding. Ph2 row 59's guard holds (no census row carries weight from the node period). Whether `DR-85`'s joint agreement and the node collaboration are one arrangement stays the phase's open Q-11 (not re-asked) |
| 7 | Spine row 20 (L177: "its oldest tie is a working tie"; begun already connected) **against** `DR-147` item 2(a) (the site's first use was a communications node before the city) | Yes; scale 3 | **Reconciled** | Two objects: the site's oldest use (the node, before the city) and the city's oldest tie (the launch along Hwy 37). Am. rows 132(4) and 138 already narrow it; the age order of purposes waits (`DR-16`) |
| 8 | Contract L142 / spec L91 ("a robot is unaffected"; altitude and cold never bind residents' bodies) **against** frame G0-5 and the cold file (cold costs charge, output and structural integrity; a robot left in the cold can die) | Yes; scale 4 | **Reconciled; canon outranks the contract's wording** | One property: the lethality of altitude-with-cold. Two objects: lethality to the body as the spec states it (unaffected) and the running costs of cold (real). Am. rows 119, 171 (national canon at the sheets' standing); contract L142's correction is listed after the run (`DR-147` consequence, L2101) |
| 9 | Spine row 2 (L129: "~131 days of unbroken dark"; L117) and frame RF-16 **against** Res. rows 11, 14, 77 (sunless is not dark: ~32 days of unbroken visible-light dark; the polar night mostly twilight, with a noon swell) | Yes; scale 1 by analogy (two objects) | **Reconciled** | One property: the sun stays below the horizon for ~131 days but not deep enough for astronomical dark. Two objects: the residents' rhythm (no sunrise or sunset: the spine's row 4 stands for the sunrise only, Res. row 11) and the instruments' sky (dark for about a month at midwinter). The spine's "unbroken dark" wording is not amended on my admitted spans: **to the synthesis** |
| 10 | Spine row 2's third order ("Using the stillness does not use it up", L129) and spine row 1 ("the sky does not misreport itself") **against** Res. rows 44, 46 (the city's exhaust, light and heat stay in the layer its instruments look through; orbital streaks) | Yes; scale 1 | **Reconciled** | Two objects: the dome's own sky (honest, and undiminished by observing) and the city's and the orbital population's additions to it (which wear it). Am. row 121 held this narrowing for Step 3; Step 3 supplies its physics. The third order holds for the work, not for the city's living |
| 11 | Spine row 1 and the named axis (L446: "The cold keeps what lies still for nothing") **against** Res. rows 4, 37, 38, 39 (cold slows but does not stop ageing; only dry, orthodox matter keeps frozen; a liquid or charge reserve must be kept warm; the free store is dug, not set down) | Yes; scale 3 (timescales) | **Reconciled** | One property: deep cold slows change. Objects: dry, still, frozen matter (kept, slowly ageing) against liquid, living or warm-kept holdings (not kept free). Am. rows 120, 164, 165 narrow it; the axis sentence stands (am. row 164; `DR-147` L2101 does not reopen it) |
| 12 | Spine row 11 / spec L110–111 (~18 mm lands, ~90% retention, design-grade) **against** Res. row 47 (net accumulation 22–24 mm w.e.; retention about 94–96%) | Yes; no single property found | **Flagged open** | The spec's own line is design-grade (contract RF-13; Step 1 Q-1: T1 as text, design-grade in use); the research figures are real-world comparables at mixed standing. Nothing rests on the size (spine row 11: "neither declared absent nor sized"). The check is already listed after the run (Res. row 272) |
| 13 | Spec L91 / L150 ("effective ... approaching 5,000 m"; Step 1 row 4) **against** Res. row 18 (pressure altitude about 4,390–4,540 m, computed) | Yes | **Flagged open** | The spec's basis is unstated (contract RF-14); the research figure is a computation on the raw standard atmosphere with no site factor. Nothing rests on it in the pass (am. row 192: not used). Already listed after the run (Res. row 272) |
| 14 | Ph2 row 82 (winds 3–5 m/s, from spec L103) **against** Res. row 1 (yearly means 1.5–4.2 m/s at 4 m; one winter 4.5 m/s) | Yes; two measures | **Reconciled in part** | Different measures (a stated average range against particular years at one height); both say calm. The spec line governs in-run; no finding rests on the number. Not on Step 3's after-the-run list (Q-1) |
| 15 | Spine row 5 and silence row 45 ("A human inside the city ... None is sited here", L326) **against** `DR-147` item 2(d) (the early humans are buried at what became Kunlun) | Yes | **Reconciled, by canon** | Two objects: the living (none, at the height, by protective policy) and the dead (a burial ground the city holds). Am. row 153 narrows row 45; Ph2 rows 90–91 |
| 16 | Contract G6 absent and spine silence row 46 ("A defining event at the height ... None is sited here") **against** the early deaths (`DR-147` item 2(c)) | Yes; scale 3 | **Reconciled** | Tense: the deaths belong to the node period before the founding, not to the height (am. row 153; `DR-136` item 6 as brief §4 item 10 gives it) |
| 17 | Spine row 21 (L178: every technique relearned from paper; "no one who had ever done the work") **against** handed row 38 via am. row 139 (founders' own-era skills are not barred) | Yes | **Reconciled** | `DR-25` (T1, as Step 1 row 28 carries it) bars a tradition crossing from the station, not skills from the founders' own era. Two objects: the station's own program (not handed down) and the founders' own skills (carried). Am. row 139 narrows; relearning from records alone stays split to Step 3.6 |
| 18 | Spine row 33 / Ph2 row 49 (no origin row is a majority; no stock can serve as the default culture) **against** `DR-85` (the developer: the top-tier nation "should clearly lead in Kunlun", L1527) and census L36's Primary definition ("Dominant national community; shapes the city's primary linguistic and cultural identity", via Ph2 row 47) | Yes; scale 4 | **Reconciled** | One property: a top tier set by ruling at 15.09%. Two objects: the census rank (leads, by ruling, a procedural fact) and the city's culture (no default stock, the narrative fact). Ph2 row 47 states it: "dominant" here is a ruled place at the top, not a dominant share. Canon stands both ways |
| 19 | Spine "astronomy first" (row 13) **against** Ph2 row 109 (astronomy about 41.9% of residents; most residents not in astronomy) | Yes; scale 1 | **Reconciled** | Two objects: the city's ranking of purposes and its headcount (a city's most famous work is not its biggest, `00b` as Ph2 row 109 cites it) |
| 20 | Frame AS-5 and Ph2 row 66 (a fabrication chamber in the city, provisional) **against** spec L203 ("no robots were made" at the outpost; Step 1 row 39) | Yes | **Reconciled** | Two objects: the shared outpost (made chambers, no robots) and the city (provisionally holds a chamber). No conflict; Ph2 row 66 stays PROVISIONAL on frame Q-9 (not re-asked) |
| 21 | Frame line 3 (Band 4; "The Band 5 distributional analysis does not arise, since the figure is below ~1M") **against** am. row 220 ("until the deferred Band-5 decomposition (`DR-4`)") and Ph2 row 105 ("the Band 5 distributional analysis wait[s]") | Yes | **Canon outranks** | Census I (148,497, T1 census arithmetic) and `DR-4` place the city in Band 4; the obligation deferred is the 3→4 decomposition. The "Band-5" wording is a slip in the amendment's caution (and in the brief's §2); no finding rests on it (REQ-3; to the synthesis) |
| 22 | Ph2 rows 67, 82 (the road closes in the deep dark, provisional) **against** spine row 30 and contract REQ-12 (what moves on Hwy 37 is not written) | Yes | **Reconciled** | Two stages of reading: Step 3 read canon outside this list as closing Hwy 37 in the deep polar night, its length asked (Res. row 92); the spine wrote before it. Ph2 keeps it provisional (REQ-7 there). Not a conflict of content |
| 23 | Ph2 row 75 (the Sinian Federation's founding share stands on geography but has no written route in) **against** the Register's basis (launched from the one neighbor via Hwy 37) | Yes | **Flagged open** | Only the launching stock is written as launched along the road; no admitted line gives the other founder a route. Already filed (Ph2 Q-17, REQ-2): not re-asked |
| 24 | Census I's "Pre-Orbital Era" label (spec L33) **against** the relay to orbital structures (L173, L258) | Yes | **Flagged open** | A dating question, filed as contract Q-2 and frame Q-4; not re-asked. One document at the height is the provisional answer |
| 25 | Contract §3 type "Settlement; no modifier" (row 31) **against** frame Q-1 (`Settlement + Restricted`, proposed) | Yes | **Flagged open** | Already filed (frame Q-1); not re-asked |
| 26 | Spine row 32 / CF-9 ("keeps what it is given") **against** Res. rows 47, 54 (discards leave by the supply line's return trip) and am. row 130 (the cold keeps discards as freely as holdings) | Yes | **Reconciled** | Two objects: holdings (kept) and leavings (kept too unless deliberately hauled out). Am. rows 130, 165(d) |

**Counts (by each row's first resolution):** 26 rows. **Reconciled 17** (3, 4, 6, 7, 8, 9, 10, 11, 14 in part, 15, 16, 17, 18, 19, 20,
22, 26; rows 4, 6, 8 and 15 rest on canon as well); **canon outranks 4** (1, 2, 5, 21; row 5 also reconciles by period); **flagged open
5** (12, 13, 23, 24, 25; 23, 24 and 25 are already filed and not re-asked). No row rests on excluded material only.

## Proposed-correction docket

*Proposed, never applied: the datasheets belong to the developer (runbook L2871–2875). "Credited" = a phase already recorded the
difference; the row is carried, not re-found. Several phases' own datasheet-difference tables lie outside my spans (contract §7 rows
75–86; frame §8; Step 1 rows 82–104; Ph2 rows 31–40): a row marked "new here" may already be among them (REQ-4).*

| # | Datasheet, line | The pass found (file, row) | Proposed change | Confidence |
|--:|---|---|---|---|
| 1 | `Step_-1.md` L4–9, L45–47 ("pass has NOT started"; "none of this exists until ... Step −1 actually runs") | Contract L5–12: Step −1 ran 2026-11-29 | Mark the sheet as dated; point to the contract | High (new here; the same defect credited for Step 0 as frame G0-45) |
| 2 | `Step_-1.md` L17–20, L23–26 (excluded sections at spec L216–224, L228–230, L234–236; founding sections at L156–158, L160–170, L168) | Contract §5 line map (coverage 1–261): the connection section L227–235, Current Status L239–241, Legacy L245–247; founding L167–169; founding population L171–179; L160–162 are gameplay notes | Re-map every spec line address to the current spec | High (new here) |
| 3 | `Step_-1.md` L21 (excludes the whole third Economy paragraph, "L194") | Contract L403 (spec L205): admits the first sentence (the outpost's power, pre-war), excludes only the destruction clause; Step 1 row 40 | Exclude only L205's later-era clause; admit the first sentence by role (pending contract Q-6, filed) | Medium |
| 4 | `Step_-1.md` L39 ("the USA and Russia moved to the middle tier") | Step 1 rows 20, 23; rulings L1612 (`DR-94` item 3): today's names, the CSA and Russia (core state) | Use today's names | Medium |
| 5 | `Step_-1.md` L39 and `Step_0.md` L11 ("astronomy-and-comms population drawn from nations with genuine ... heritage"; "comms-heritage population") | Step 1 RF-2, Q-2; Ph2 row 54: "heritage rows" for the census, "drawn by the function" for people | Reword to the census-row form | Low |
| 6 | `Step_-1.md` L36 and `Step_0.md` L17 (the subnet's nickname, in parentheses) | Contract row 4, frame line 7 (`DR-13`: geographic only, not reproduced); the nickname is a demonym (brief §2) | Drop the nickname; keep the subnet's name | Medium |
| 7 | `Step_-1.md` L41 (the DLC field) | Contract L287 (spec L27 DEMOTED: game design, not a place attribute; RF-20) | Mark the field as design, not a place attribute | Low |
| 8 | `Step_0.md` L3–4, L28–29 ("pass has NOT started") | Frame G0-45 | Mark as dated | High (**credited**: frame G0-45) |
| 9 | `Step_0.md` L14 and `Step_1_and_2.md` L37 ("148,497 ÷ 10,000 = 13.5 km²; ÷ 7,000 = 19.3 km²") | Frame declaration line 4: 14.85 → 15 km², 21.21 → 21 km²; extent L627 carries 15 and 21; by my hand, 13.5 and 19.3 are 135,226 ÷ 10,000 and ÷ 7,000 | 15 and 21 km² (14.85, 21.21 unrounded); relabel the snapshot as history | High (**credited**: frame Q-10; Step 1 row 101) |
| 10 | `Step_0.md` L20 ("harmless to a robot") | Frame G0-5, Q-5; am. rows 119, 171 | Reword: the altitude does not endanger a robot; cold costs charge, output and structural integrity; never a temperature | High (**credited**: frame DD-12) |
| 11 | `Step_0.md` L20–21 (the ban stated with no history) | `DR-147` item 2, `DR-148` item 3 (`DEC-1201`): the early deaths are the experience behind the ban; it stays a safety measure; Ph2 row 90 | Add one clause: the early deaths lie behind the ban, which stays a safety measure | Medium (new here; analogous to Ph2 rows 38–39 for the Phase 2 sheet) |
| 12 | `Step_0.md` L25 and `Step_1_and_2.md` L27–28 ("every full year 1991–2025 ... 21–21 years per month") | Res. row 272: READER L6, spec L145 and DS L27–28 to 2005–2025, approved (`DR-147` L2101 lists "the climate data period") | 2005–2025 in all three lines (21 years agrees with "21–21 years per month") | High (**credited**: Res. row 272 for DS L27–28; Step_0 L25 is the same text, new here) |
| 13 | `Step_0.md` L24 and `Step_1_and_2.md` L29 (the real-world list's "Skiway ... Ice") | Res. rows 10, 93: the real site had at most a prepared summer snow runway; frame RF-25; Step 1 row 56 | Annotate: real-world claim not borne out; season summer only; admissible later only as inherited infrastructure (`DR-24`) | Medium (new here) |
| 14 | `Step_0.md` L11 (quotes spec L33's earlier single-origin wording) | Contract L291 (that parenthetical not used: no earlier-state comparison in-run) | Drop the quoted earlier-state clause | Low |
| 15 | `Step_1_and_2.md` L3–5, L42–46 ("when Kunlun's own pass actually runs"; "none of this exists until ... Steps 1–2 actually run") | Step 1 Q-12 ("mark the datasheet as dated against the live pass") | Mark as dated | High (**credited**: Step 1 Q-12) |
| 16 | `Step_1_and_2.md` L33 ("The free tier is 71.4% of distinctive") | Its own L32: 64,805 ÷ 103,688 = 62.5%; am. §22 discrepancy (b): §22 L2283 uses "free tier" for the distinctive tier (71.4% = 100 − 28.6, before the robot term) | Quote with the source's own meaning stated, or drop | High (**credited**: Step 1 row 97; am. L376–377) |
| 17 | `Step_1_and_2.md` L34 (required workforce 38,674 at 28.6% beside residents 148,497) | 38,674 = 28.6% of 135,226 (my hand; Step 1 row 98) | Recompute on 148,497 at source | High (**credited**: Step 1 row 98) |
| 18 | `Step_1_and_2.md` L32–35 (on the flat working value) | Am. rows 177, 109 (Ph2): every §22 figure stands on flat national values, D = 2.70 moves no figure | State the basis on the sheet | Medium (**credited**: Step 1 row 99) |
| 19 | `Step_1_and_2.md` L30, L36, L38 | Step 1 rows 95 (heading count), 100 (zero-hit claim, REQ-8), 102 (the L78 address) | As Step 1 Q-12 proposes | Medium (**credited**) |
| 20 | `Step_1_and_2.md` L22–23 (~18 mm lands, ≈90% retention) | Res. row 47: net accumulation 22–24 mm w.e.; retention about 94–96% (mixed standing); spec L110–111 design-grade | Label design-grade; add the after-the-run check | Medium (**credited** for the spec: Res. row 272) |
| 21 | `Step_1_and_2.md` L31 (effective altitude "approaching 5,000 m") | Res. row 18: pressure altitude about 4,390–4,540 m (raw formula); contract RF-14 | Mark the basis unstated; add the after-the-run check | Medium (**credited** for the spec: Res. row 272) |
| 22 | `Step_1_and_2.md` L21 (winds 3–5 m/s) | Res. row 1: yearly means 1.5–4.2 m/s at 4 m (ONE SOURCE each figure) | Add the measured yearly range beside the spec's figure at the next climate edit | Low (new here; Q-1) |
| 23 | `Step_1_and_2.md` L17 ("the most extreme version") | Contract L329 (spec L99: "the most extreme version" not used) | Drop the ranking clause | Low (new here) |
| 24 | `Step_1_and_2.md` L39 (founding population, with no node period) | `DR-148` item 3 (`DEC-1197`): the node period came before the founding; the Register row stands | Add: an early communications-node period with humans preceded the founding; founders unchanged | Low (new here) |
| 25 | `Step_3.md` L3–4, L8, L12–13 ("`Kunlun_Research_Log.md` does not exist yet"; "Kunlun's own Step 2 hasn't run"; no research finding exists) | 03_Research L444 (the log exists, one file per location); rulings L2102 cites its Entry 2; Step 3 ran 2026-12-01 | Mark as dated; record that the log exists | High (**credited**: Res. row 272, "correct the dated Step 3 datasheet") |
| 26 | `Step_3.md` L9 (the four official picks only) | 03_Research L166: the whole pick list, official and candidate rows, every tier, researched (LAW 0-P; `DR-144`, `DR-146`) | Add the candidate list as researched; tiers set prominence, not depth | Medium (new here) |
| 27 | `Phase_2.md` L12 ("counts total 135,226, the census figure"; heritage names kept until the developer rules) | My sum of the 24 counts: 148,497; contract G8 (L251); Ph2 row 53; `DR-94` item 3 (L1612) has ruled the names | 148,497; drop the names note | High (**credited**: Ph2 rows 31–32) |
| 28 | `Phase_2.md` L13 (the 8 / 3 / 1 share rationale quoted as current) | Contract L306 (L50: the superseded share method), L315 (L82: history, readable for the selection rule only); `DR-85` Option A | Label as history superseded at the top by `DR-85` | Medium (new here, unless among Ph2 rows 34–37) |
| 29 | `Phase_2.md` L14, L19 ("19 ... nations"; "self-selected population rather than a demographic accident") | Contract L377 (count stale; characterizations not used); Ph2 row 45 (24 rows) | 24 rows; drop the characterizations | High (**credited**: Ph2 row 33 for the count; the characterizations new here, low) |
| 30 | `Phase_2.md` L20 (quotes spec L175, the pilgrimage-fit note, with a placeholder faith name) | Contract L379: L175 EXCLUDED (a prior conclusion, §6.1d; faith waits, `DR-140`) | Strike or mark EXCLUDED; not carried into any phase | Medium (new here) |
| 31 | `Phase_2.md` L21 (treaty route "N/A" because the founding population is all-robot) | `DR-147` item 2; Ph2 rows 58, 73 (the early humans' route is unwritten, Ph2 Q-5) | Reword against `DR-147` | Medium (**credited**: Ph2 row 38) |
| 32 | `Phase_2.md` L25 ("no human population and none is possible") | Ph2 row 57: at the height; the dead are present (row 91) | Scope to the height | Medium (**credited**: Ph2 row 39) |
| 33 | `Phase_2.md` L28–30 ("none of which exists yet for Kunlun") | `04_Phase_02` (2026-12-01) writes the taxonomy, attract/repel, native/transplanted, who-is-not-here and the axis | Mark as dated | Medium (new here) |
| 34 | `Step_5.md` L18 ("The deferred own-eras three-way set" as Step 5 work) | `03` L263 (three-way set closes at **Step 6**); frame line 9 and `04` L167 (own earlier states: deferred to **after the pass**) | Split: the three-way set to Step 6; the own-eras substitute after the pass | Medium (new here) |
| 35 | `Step_5.md` L8–17 (read-last set: the culture and robot-culture files only) | Contract row 15 (L192: a full-extrapolation file exists, withheld, read last as a check); spine row 75 (L492) | Add the withheld prior extrapolation to the read-last set (REQ-2) | Medium (new here) |

## Close-pass docket

| # | Deferred check (spine §0.4 row) | Where it falls | Worked here, or routed to |
|--:|---|---|---|
| 1 | Internal-contradiction sweep (`04` Gate 3; `03` L262) | Every file of this bundle; Phase 2 is the only phase here | **Routed to Step 7** (Gate 3 needs Phases 5–10). Fed from here: contradiction rows 9, 10, 21 (unamended spine wording; the "Band-5" slip) |
| 2 | Three-way differentiation set (`04` Part III; `03` L263) | Frame line 9 (substitutes named); Ph2 row 107 (the axis, written to Kunlun's own column only) | **Routed to Step 6.** Note for Step 6: substitute 1 (own earlier states) is deferred to after the pass and substitute 2 is terminal (`04` L167); `Step_5.md` L18 misplaces both (docket 34) |
| 3 | Zodiac Lens person-shaped results (Phase 10 §B2; `03` L264) | Not in this bundle (Phases 9–10 are not on my list) | **Routed to the synthesis**, to collect from the bundle that holds Phases 9–10; G1 stays unopened here (`DR-8`) |
| 4 | Strongest-finding check (`01` §5.2 rule 4; `03` L265) | Every file | **Worked here** for this bundle (below); **routed to the synthesis** to pick the pass's one |
| 5 | *Added (not on the known docket):* Borrowed Form (Ph2 rows 88–89: not run, because no later category had yet come up empty; three predicted gaps docketed) | Ph2 §4 | **Routed to Step 7** (or the synthesis): check whether Phases 3–10 came up empty at gaps (a), (b) or (c) before Borrowed Form is declared unneeded. Ph2's deferral is complete, not blocked (`03` L255) |
| 6 | *Added:* Gate 6's in-run half (duplicate institutions within the location, `04` L156–157) | The early communications node (`DR-147` item 2(a)) and the city's orbital relay (Res. row 177: the relay "may be the oldest continuous practice on the site") | **Routed to Step 7.** The node preceded the founding (`DEC-1197`), so on admitted lines these are two institutions in two periods; whether one continued into the other is Res. Q-43 (filed) |
| 7 | *Added:* own earlier states (substitute 1) | Frame line 9; `04` L167 | **Routed to after the pass** (not Step 5, not Step 6): a pass captures its place at its height (brief §4 item 10) |
| 8 | Spine row 75 / Ph2 row 123 (read the city's own culture material last, as a check) | Spine L492; Ph2 L330 | **Routed to Stage B**, with the two Ph2 checks: whether the "heritage population" wording recurs there; the pilgrimage framing, tagged `[SELF-ORIGINATED]` |
| 9 | Gate 9's second run (spine row 76; Ph2 row 124) | Spine L493; Ph2 L331 | **Routed to Step 7**: the pull, the launch (could a founder return), stillness outdoors, warmth allocation, the made night, the record's continuity |

## Translation discipline

Instances met while reading (no sweep run; grep is barred):
1. **Spine L456–457, "Stated plainly" under the named axis:** "The place's deficits are its function's working conditions. Its
   standing cost comes in two kinds" — quadrant terms (`deficits`, `standing cost`) inside the place's own plain statement, not
   bracketed. Proposed rewording for the synthesis: "what the place lacks is what its work needs; what it pays comes in two kinds".
2. **Spine row 19 (L157):** "a shadow with no author" — the method's term for `02` §3.2's concept, in a place claim. Cited beside it,
   but not bracketed.
3. **Spine row 12 (L139):** "`02` §3.2's stronger answer, and the likelier shadow" — cited, so a borderline case; the sentence before it
   is clean.
4. **Ph2 row 111 (L307):** "the shadow is never its operating system" — the method's vocabulary in the expression of the place.
5. **Ph2 row 112 (L308):** "Gameplay: the violation is usually the gameplay" — game-design vocabulary inside a place expression; not a
   generator term but a reserved-design intrusion (contract RF-20; game plot design is its own architecture, a standing law). RF-1.
6. Not instances (checked): the named axis sentence (spine L446); Ph2's axis "Drawn robots, buried humans" (L284); Ph2 row 83's form of
   words (L227); "heritage rows" (the developer's own term, L1612).

## Strongest findings of this bundle

**S-1 · The named axis: *the cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost*** (spine
row 64, CF-1; stands after the amendment, am. row 164).
- *Canon legs (T1):* the spec's still air, retained snow and old ice (L103, L108–114, L214, ratified root; L110–111 design-grade in
  use); Census I, 148,497 robots (census arithmetic); every resident recharges overnight and cold costs charge, output and structural
  integrity (national robot canon at the sheets' standing: frame AS-9; am. rows 119, 127, 171).
- *Derived legs:* READER monthly means (a dataset; ten of twelve below −40 °C, spine L119–120); the made night (spine row 10).
- *Real-world support, counted once with G2:* Res. rows 37–39 (cold slows, does not stop; the free store is dug) narrow "what lies
  still" to dry, still, frozen matter; the sentence itself is untouched.
- *Legs on an absence:* the supply's source is unwritten (contract REQ-18; spine row 44); the payer of warmth is unwritten (spine row
  43). The axis is worded so as to name neither.
- **The leg a later-read file could contradict:** the absence of any local warmth or power source (spine row 7; Res. rows 1–2 support
  it as real-world physics only). If the city's own culture material gives Kunlun a local supply, the "everything that must keep
  running, costs" half shifts from an imported cost to a local one. *This leg rests on an absence.*

**S-2 · "Drawn robots, buried humans"** (Ph2 row 107, PROVISIONAL, Ph2 Q-21).
- *Canon legs (T1):* `DR-147` item 2 and `DR-148` item 3 (the early humans, the node period, the burial); spec L91 and physiology L379
  (the lethal gate grounded in the site); the pull of specialists (spec L179's admitted part); robots do not age out (physiology
  L103–107, national canon). The axis words do not rest on the provisional chamber (frame AS-5).
- *Legs on an absence:* no posting or rotation is written (Ph2 row 65); no leaver is written (Ph2 row 97).
- **The leg a later-read file could contradict:** "not posted and does not rotate" (an absence). The culture material could write a
  posting, a term of service or a rotation for some trade; the spec's excluded L187 already showed a human exile-community narrative,
  now superseded by `DR-147` and not an input.

**S-3 · The function split down the middle: half of astronomy and half of ice-core science booked as national need; the relay and the
archive, the spine's admitted parent needs, booked nowhere** (am. rows 132, 147, 162, 184).
- *Canon legs:* `DR-147` item 1 (T1: §22 governs); §22's own figures at source (am. rows 176–180; the mandate itself is a developer
  ruling of 2026-09-02 marked provisional, am. row 178).
- *Derived:* the spine's split (row 13) and CF-4.
- *Legs on an absence:* no admitted §22 line names the relay or the archive; who orders or could withdraw the mandate is written
  nowhere (am. L369–371).
- **The leg a later-read file could contradict:** the relay's and archive's unbooked standing (an absence). The culture material could
  place either inside the astronomy sector or name an order behind it.

## HANDED FORWARD

| Target | Row |
|---|---|
| **Synthesis** | Pick the pass's strongest finding from S-1 to S-3 and the other bundles; check each named leg at Stage B |
| **Synthesis** | Carry the amendment's figures wherever the spine is quoted: free 43.6% (not 69.8%); mandated 26.2%; CF-4 narrowed; CF-7 closed (contradictions 1, 2, 4) |
| **Synthesis** | The spine's "~131 days of unbroken dark" (row 2, L129) and CF-2 wording, against Res. row 14: write "sunless" for the residents and "about a month of full dark" for the instruments (contradiction 9) |
| **Synthesis** | The "Band-5" wording in am. row 220 and Ph2 row 105 against the frame's Band 4 (contradiction 21; REQ-3) |
| **Synthesis** | Translation instances 1–4 (spine L456–457; spine row 19; Ph2 row 111) for a rewording pass; instance 5 is RF-1 |
| **Synthesis** | Merge this docket with the phases' own datasheet-difference tables outside my spans before counting (REQ-4) |
| **Synthesis** | Zodiac Lens person-shaped amendment from the bundle holding Phases 9–10 (close-pass 3) |
| **Step 6** | The three-way differentiation set, in-run substitutes 3 and 4 only (`04` L167); Ph2's axis written write-only to Kunlun's own column |
| **Step 7** | Gate 3 sweep with contradictions 9, 10, 21; Gate 6's in-run half on the early node and the relay (close-pass 6); Gate 9's second run (close-pass 9); Borrowed Form's predicted gaps (close-pass 5) |
| **Stage B** | Read the city's own culture and robot-culture material **and the withheld prior full extrapolation** (contract row 15) last, as a check against the axis, both shape readings (spine rows 51–55), Ph2's axis, and the legs named in S-1 to S-3; check the "heritage population" wording and the pilgrimage framing (`[SELF-ORIGINATED]`) |

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

*Every recommended answer is PROVISIONAL. Questions the phases already filed are not asked again (contract Q-2, Q-6, frame Q-1, Q-4,
Q-9, Ph2 Q-11, Q-17, Q-21, Q-22, Res. Q-43 among them).*

- **Q-1 — Add the wind figures to the after-the-run climate check?** Spec L103 gives an average of 3–5 m/s; Step 3 found yearly means
  of 1.5–4.2 m/s at 4 m (Res. row 1, ONE SOURCE each figure). Res. row 272's after-the-run list includes the accumulation, the
  effective altitude and the record low, but not the wind. **Recommended answer (PROVISIONAL):** yes; keep the spec's figure in-run
  (no finding rests on the number, and both say calm), and set the measured yearly range beside it at the next climate edit, with its
  standing.

- **RF-1 — A gameplay expression inside a place finding.** *Found:* Ph2 row 112 writes "Gameplay: the violation is usually the
  gameplay; a human companion who follows the player in would break canon, so a mixed party parts before the city". *Would decide:*
  how play treats the place, which the contract reserves as design (RF-20) and which the standing law treats as its own architecture.
  **Not adopted;** the fact under it (no living human may be present) stands on canon. The phase's Q-22 is filed; the synthesis
  should keep the expression out of the place's own claims.
- **RF-2 — The datasheets' spec addresses have drifted.** *Found:* `Step_-1.md`'s spec line numbers sit about eleven lines off the
  contract's current map (docket 2), and `Step_-1.md` L21 excludes a paragraph the contract partly admits (docket 3). *Would decide:*
  whether any datasheet's spec citation can be used as an address without re-checking. **Not adopted;** every datasheet citation in
  this pass was used only through the contract's own line map.
- **RF-3 — The burial ground lies under a ground that buries.** *Found:* the early humans are buried at what became Kunlun (`DR-147`
  item 2(d)); the surface keeps by burial, about 6–8 cm of snow a year, and marks go under within years (Res. row 47, VERIFIED and
  UNVERIFIED parts); what is set down is a ledger read by digging (spine row 1; Res. row 47). *Would decide:* what keeping a burial
  ground at the surface would cost, and so part of the post-mortem apparatus and any monument. **Not adopted:** its form is reserved
  until the DCI is fully complete (`DR-149`); no mechanism, rite, layout or monument is written here.

- **REQ-1 — To the orchestrator: the pointer note inside line 3 of every datasheet.** In all six datasheets on this list, line 3's
  sentence is cut by an inserted note ("📎 *Files cited by line number here may carry a pointer ...*"), e.g. `Step_5.md` L3–4 reads "...
  that is fully [note] / blocked, not merely undone." *Holds back:* nothing. *Sensitivity:* low; it garbles each sheet's status box.
- **REQ-2 — To the orchestrator, for Stage B's list:** include the withheld prior full extrapolation beside the culture and robot-culture
  files (contract row 15, L192; spine row 75); `Step_5.md` names only the two (docket 35). *Sensitivity:* moderate; it is the prior
  conclusion most likely to carry a competing axis.
- **REQ-3 — To the orchestrator: the brief's "Band-5" wording.** Brief §2 says "the Band-5 distributional analysis and sub-location
  decomposition are deferred by ruling"; Kunlun is Band 4 (frame line 3), where the deferred work is the 3→4 decomposition and the
  Band 5 analysis does not arise. The same slip sits in am. row 220. *Holds back:* nothing. Align the next brief.
- **REQ-4 — To the synthesis: the phases' own datasheet-difference tables** (contract §7 rows 75–86; frame §8 DD rows; Step 1 rows
  82–104; Ph2 rows 31–40) lie outside this bundle's spans. Rows here marked "new here" should be checked against them before the
  docket is counted, so that no difference is counted twice.

**Note on the PROOF blocks below.** Three blocks carry an EXEMPT line (standing line 5) and are placed first: entry 2 (its LMID carries
a demonym), entry 3 (its LMID names the real station's operator nation; marked conservatively) and entry 12 (its L1 names other
locations). The remaining blocks follow in list order, so that nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_-1.md
LRANGE: FULL
LINES: 47
L1: # Kunlun — Datasheet · Step −1 (Input Contract)
LMID: > (L160–170) made the station operator's nation the founders (L168: *"Chinese exiles founded the city"*) — a
LLAST: declaration — none of this exists until Kunlun's own Step −1 actually runs.
QUOTE: No Step −1 has run; no admissibility ruling exists.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_0.md
LRANGE: FULL
LINES: 29
L1: # Kunlun — Datasheet · Step 0 & Phase 0 (Frame) — MERGED
LMID: | Coordinates / real-world basis | Kunlun Station (China / CHINARE), Dome A (Dome Argus), East Antarctic Plateau, ~80°25′S, 77°07′E | `Specs/Kunlun.md` L20 |
LLAST: asymmetry check, reserved decisions — none of this exists until Kunlun's own Step 0 actually runs.
QUOTE: BAS Met READER AWS record `Dome_A`; every full year 1991–2025 (automatic weather station; shorter record, a record-period mean); 21–21 years per month.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 1527-1528,1602,1612,2095-2121
LINES: 31
L1: | **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
LMID: ## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: The standard is the robots' own, not one taken from a human culture.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_5.md
LRANGE: FULL
LINES: 21
L1: # Kunlun — Datasheet · Step 5 (Reconciliation)
LMID: contaminating every earlier phase. This is the Field Guide's own sequencing exclusion, applied without
LLAST: written.
QUOTE: | The deferred own-eras three-way set, the Zodiac Lens's person-shaped amendment, the strongest-finding check | All genuinely require prior phases' content and this step's own timing — not mechanical, not pre-stageable |

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: The free tier is 71.4% of distinctive because robots do not eat.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: Checked, **`Research_Logs/Kunlun_Research_Log.md` does not exist yet** — created at Step 3 when it actually runs, same convention corpus-wide.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Phase_2.md
LRANGE: FULL
LINES: 30
L1: # Kunlun — Datasheet · Phase 2 (Composition & Arrival)
LMID: | Census I | 0 H / 148,497 R / **148,497** | `Official_Population_Census.md` L529 |
LLAST: yet for Kunlun.
QUOTE: *(counts total 135,226, the census figure; the rows after the Option A names keep their space-program heritage names, USA, Russia, Canada, UK, Italy, Germany, South Korea and Argentina, until the developer rules which successor carries each)*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2760-2895
LINES: 136
L1: # Step 5 — Reconciliation *(and the CLOSE pass)*
LMID: > the ruling and is corrected.)*
LLAST: citations only. **Sweep with word boundaries on every alternative and inspect every hit.**
QUOTE: **End the strongest-finding paragraph by naming the one leg that a later-read file (this location's own culture material, read last) could contradict, before that file is opened; then check it when it is.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 610-633
LINES: 24
L1: ## 5.3 The both-are-true test
LMID: different objects and both stand.
LLAST: > (public/private, mainstream/counterculture, generational, legal-vs-narrative).
QUOTE: Do not ask which generator is right.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/05_The_Input_Contract.md
LRANGE: 468-649,662-741
LINES: 262
L1: ## 6.1 The circularity rule
LMID: 
LLAST:    pre-contamination review has already recorded exactly that demotion.*
QUOTE: An input must not be derived from this methodology's own output for the same location.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 156-212
LINES: 57
L1: **Gate 6 — Duplicate institutions.** ⭐ **IN-RUN: within the location ONLY.** *Does this pass name two
LMID: > ### ⚠⚠ Before recording ANY mismatch found at Step 7 as wrong or killed, run the both-are-true test (`02` §5.3)
LLAST: > disposition is the Review Panel's version of the identical instinct and should be read alongside this note.
QUOTE: This does not mean every mismatch reconciles.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/03_The_Phase_Spine.md
LRANGE: 232-270
LINES: 39
L1: ## 0.4 ⚠ DRAFT ORDER IS NOT CLOSE ORDER
LMID:   They cannot run inside the phase that owns them, because the material they check does not exist yet.
LLAST: "pending Phase Y" about a later phase, that is this bug — check this docket before believing it.**
QUOTE: A phase that defers a complete-file check is COMPLETE, not BLOCKED.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: 1-21,172-451,497-576
LINES: 381
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L116–L116 | EXCLUDED | — | A pointer to a multi-city comparison file (one-location law). Not on the list, not opened. |
LLAST: - **Q-23 — Blank lines inside excluded sections: INERT line by line, or folded into the EXCLUDED span?** **Recommended answer (PROVISIONAL):** INERT line by line, as §5 writes them. The brief keeps INERT for blank lines, rules and separators, and the line-level form is the one in which the L222–226 slip was visible. *Readers: B (R3); A and C folded some blanks.*
QUOTE: **Not adopted;** the pass writes the city at its height as robot-only.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-20,84-363,380-556,582-687
LINES: 583
L1: # Kunlun — ULM Step 0: the frame
LMID: | G0-43 | `06` L55–56 | Add your worked examples to the manifest in the same commit | The `06` manifest | **No section for this subject exists;** the obligation applies at Step 10 only if this pass writes a worked example into a rule file. | B 122 |
LLAST:   characterizes no place, and carries nothing about another location into the pass. *(Round 3 (c) from A.)*
QUOTE: (The row itself, by hand: 148,497 ÷ 10,000 = 14.85 → 15; 148,497 ÷ 7,000 = 21.21 → 21.)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/01_Inherited.md
LRANGE: 1-20,62-202,240-406
LINES: 328
L1: # Kunlun — ULM Step 1: the audit of what is inherited
LMID: ### Reserved findings (RF): found, not adopted here
LLAST:   (row 78), Q-8 (row 67), Q-9 (row 68) and Q-18 (row 61), and on frame Q-4 (not run), Q-5 (row 58) and Q-6 (row 81).
QUOTE: What the city could not inherit: a tradition, which passes person to person and which no one carried across the gap; and the station's operator as a reason for its founders, identity, culture or ties

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: 1-21,262-414,435-479
LINES: 219
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 176 | Workforce | 148,497 | 148,497 | Census I, raw (`DR-4`), the whole population counted as workforce; §22's three tiers sum to it by hand | A · B · C343 |
LLAST: 
QUOTE: Closed by ruling as two objects: the early humans (the altitude their defining constraint; many died) and the robots (altitude costs nothing; cold costs).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03_Research.md
LRANGE: 1-21,66-326,440-471
LINES: 314
L1: # Kunlun — ULM Step 3: Research, aimed at what Step 2 named (Stage 3B, Step 3 proper)
LMID: | 94 | Huts that close for winter | Kunlun cannot close (am. 34) | B3 F38 | A40 · B185 · C256 |
LLAST: B7 HF-1 to HF-5. (C)
QUOTE: The least-like single finding is B1 F9 (sunless is not dark), the one that contradicts the spine's own reading of its sky

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-20,142-333
LINES: 212
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 83 | **The Acts** | The default frame spans both Acts and is mostly Act 2 (L2261–2263). At the height, written as an overall average (brief §4 item 10), the city sits in Act 2: residents are of the Federation, origin is ancestry, not identity (L2259; frame AS-8, **provisional**; frame Q-3). The boundary is a consolidation with a decisive moment, the national tower's completion (~2688), never a line crossed and never the creation of unity (L2280–2291). The orbital exit at ~2688 is national context, never a differentiator (L2293–2299; frame AS-11). **Form of words** (demonym-free; L2313–2316): *a city of the Federation, founded by robots of the Sinian Federation's learned origin and of the founding stock launched from its highway neighbor (Künnarantaiga and Mongolia). Stock: those, with 24 heritage rows. People: of the Federation, in name and identity. Local culture: its own.* Never a city "of" any origin nation | runbook L2256–2316; frame AS-8, AS-11 | A-26, B-185, C-233 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: **The city's only human population is its dead,** in a place living humans may not reach; no site, layout, rite or monument written
