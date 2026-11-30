# Reader C — Kunlun ULM Step −1 input contract (T8 Round 1)

## 0 · Reading log

- (started) Brief read in full. Output file created. List file read: 6 entries.
- The graphify hook fired on every Read; disregarded under standing line 3 (DR-145 item 2).
- Entry 1 done (runbook 2429-2454, 26 lines): first 2429 "# Step −1 — The input contract"; middle 2441 "- **PROVIDED** — the method has no mechanism"; last 2454 is blank (checked by sed: empty).
- Entry 2 done (input contract, 823 lines by wc; Read showed a phantom 824): first 1 "# The Input Contract — What Must Be Supplied"; middle 412 "**The protocol when a pass turns up material"; last 823 "> 📎 **Derivation Mechanisms (line added 2026-10-29".
- Entry 3 done (spec, 261 lines by wc; Read showed a phantom 262): first 1 "# Kunlun"; middle 131 "| Jun | −56.9 | −79"; last 261 "- **Vosora Lashár Tanslock's connection to Kunlun**".
- Entry 4 done, one Read per span, 14 spans (203-252, 331-382, 386-417, 437-481, 486-533, 538-553, 623-689, 780, 789, 807, 1612, 1664-1671, 2067-2074, 2085-2090); 336 lines in the admitted set. First 203 "## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING"; middle is set position 168 = file line 470 "| | |" (spans 1-3 give 134 lines, so position 168 is the 34th line of the 437 span; confirmed by sed); last 2090 "| **Recorded as** | **Every city, every ULM run".
- Entry 5 done (Register 36-37 and 64, 3 lines; two Reads): first 36 "| City | Subnet | Solar UTC"; middle 37 "|---|---|---|"; last 64 "| Kunlun | Mirny | +5 | ✅ |".
- Entry 6 done (datasheet, 47 lines by wc; Read showed a phantom 48): first 1 "# Kunlun — Datasheet · Step −1"; middle 24 "> (L160–170) made the station operator's nation"; last 47 "declaration — none of this exists until".
- Positional lines re-checked read-only with sed for all six entries before hand-back.
- Exposure note, logged as it happened: rulings span 386-417 (lines 414-416) carries an incidental mention of a symbol element tied to this city's own datasheets. Not reproduced anywhere in this file (DR-8); recorded as RF 204.

---

## 1 · Canon opened

| Entry | File | Span | Result |
|---|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2429–2454 | ✅ OPENED |
| 2 | `Universal_Location_Methodology/05_The_Input_Contract.md` | FULL (1–823) | ✅ OPENED |
| 3 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL (1–261) | ✅ OPENED |
| 4 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 203-252, 331-382, 386-417, 437-481, 486-533, 538-553, 623-689, 780, 789, 807, 1612, 1664-1671, 2067-2074, 2085-2090 | ✅ OPENED, each span by its own Read |
| 5 | `Cities/Founding_Register.md` | 36-37, 64 | ✅ OPENED |
| 6 | `City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_-1.md` | FULL (1–47) | ✅ OPENED (citation-only draft; DEMOTED, see §6) |

**REFUSED:** nothing on the list. Nothing outside the list was opened: no file the spec points to (the highways authority file, the census, the robot-physiology file, the energy-grid file, the airports file, the character files, the prior full extrapolation, the precipitation comparison file), no symbol file, no memory file, no graphify output.

**Discrepancy in the brief, recorded rather than guessed past:** the brief (§0 item 3) says entry 4 has "fifteen admitted spans". The list file gives **fourteen** (counted above). I read the fourteen the list gives; the list governs.

**Seam convention for §5 below:** where one spec line holds both an admitted clause and a clause that may not be used, I mark the whole line **FLAGGED** and name the clause in the reason, instead of splitting it by character count. Counting characters would need a command on the file that the brief forbids (§0 item 3). Inside a section excluded whole (the three §C.8a sections), the blank lines are counted with the section.

---

## 2 · The §7 pre-flight checklist, answered for Kunlun

```
## Input Contract Check — Kunlun

**Tier 0 (blocking):**
- Existence & designation:        present — spec L1 ("# Kunlun"); L181 ("The name was kept."); Register L64 (row "Kunlun")
- Position in the world:          present — spec L20 (~80°25'S, 77°07'E, Dome A); L25 and L89 (~4,093 m, the dome's summit)
- Population magnitude (→ band):  present — spec L26 and L33: Census I = 0 humans / 148,497 robots / 148,497 combined.
                                  Band 4: above the 3→4 edge (~50,000) and below the 4→5 edge (~1M), rulings L234–L235.
                                  Census I governs (DR-4, rulings L211–L212). The 3→4 "must decompose into sub-locations"
                                  obligation is DEFERRED by ruling (rulings L234, L237) and the pass must say so (L250–L251).
- Parent:                         present — Mirny subnet (spec L22; Register L64, Subnet column), inside Tepenia.
                                  The subnet's nickname is geographic only (DR-13, rulings L479–L480).

**Tier 0b (strongly recommended, not blocking):**
- Temporal frame:                 INFERRED (from: Census I as the design maximum, DR-4 L216–L218; a pass captures the place
                                  at its height, averaged across several peaks, brief §4 item 10; spec L33 labels Census I
                                  "Pre-Orbital Era", while L173 gives a relay to orbital structures and L205 an outpost fed
                                  from the national tower's grid, completed ~2688). Pre-war side only: the post-war Status
                                  field and sections are excluded (§C.8a, brief §2). See Q 203.
- Epistemic horizon:              The residents know: the post-treaty founding on inherited station infrastructure (L169;
                                  DR-24 L631); the station's records, research, equipment and techniques they took up
                                  (DR-25 L645, DR-26 L661); the road and its neighbors (L24); the launching community
                                  (Register L64). Not yet happened: the Long Night War and the loss of the national
                                  tower's grid (L205, its destruction clause, excluded as later-era). No Census II exists (L34).

**Tier 1 (need ≥3):**  G2 present · G3 present · G4 PARTIAL · G5 PARTIAL · G8 present · G7 present by ruling (lines
                       not on this list) · G6 THIN · G1 deferred (DR-8)   → count: 5 usable now (G2, G3, G4, G5, G8),
                       6 with G7 at Step 3. See §4.
**Tier 2 (enriching):** absences — a spatial layout or adjacency list (no admitted line); the parent's currency, law and
                       calendar (no admitted line); a sibling set (not used in-run by the ONE LOCATION law); adjacent
                       completed passes (not used, same law). Present: the spec as scattered canon; the language rule
                       (DR-100 L1669); the picks by ruling (brief §4 item 11). A prior full extrapolation exists (spec
                       L222, L259 cite it): not an input, read last as a check (05 L629–L631).

**Tier 3 (optional particulars — none required; each one improves the result):**
- Known residents / arrivals / leavers:   a person with a personal connection to the city, nature undetermined (L261; RESERVED,
                                          RF 205); specialists who arrived after the founding (L179: pull, by that line's own
                                          words; the line is a revisit item); two placeholder figures (L222, L224) EXCLUDED
- Known objects, vehicles, food, art:     the deep seed archive (L5, L9); fabrication-synthesis chambers built at the airport
                                          outpost (L203); ice cores (L214); a construction schematic engineered here (L207).
                                          No vehicle, food or art admitted.
- Known buildings, routes, landmarks:     the observatory (L213); the ice-core drill site (L214); the altitude medical
                                          infrastructure (L215, FLAGGED, Q 204); Hwy 37 and the airport waypoint (L24, L203)
- Known customs, laws, trades, slang:     human presence forbidden as a safety measure (L91, L191; its legal machinery waits
                                          for the DCI); trades: astronomy, communications relay, ice-core science, engineering
                                          (L173, L201, L203, L207). No slang (waits for the CST).
- Known deaths, memorials, incidents:     none admitted. L91 "no human population has survived" is ambiguous (RF 206).
- Known grievances or alliances:          the joint outpost with Ariun Nuur's scientists and engineers (L203); the relation
                                          label at L203 and the thread at L258(a) (RF 207)
- Concept art / images / maps:            none on the list
- **Any known "first," "only," or "last":**  in-world: the city's communications reach orbital structures, stated at L258 as
                                          held by no other city (admitted as a capability; its comparative half goes to the
                                          terminal check). L25's "only city whose composition reflects a professional
                                          lineage" is likewise comparative. NOT an input: the real station's "last major
                                          station before the first global war" (L89, L169; 05 L337–L338, DR-28)
- **Any known notable absence:**             no humans (L26, L91); no Census II (L34); no dedicated power at the outpost
                                          (L205); almost no wind (L103, L114); almost no precipitation (L104, L109–L111)
- For each: looked up in canon? — only inside the spec; the character and infrastructure files behind L203, L207, L261 are
  not on this list (REQ 205). Evidence tier — the two people particulars are notable-therefore-atypical by definition
  (05 L346–L351). Changed a finding or ornamented one? — not yet assessable: Step −1 produces no findings.

**Type-specific:**      Settlement (a city). Not an Installation because a station stood here (DR-28 D4, rulings L686).
                        No modifier in frame: Ruined would rest on the excluded post-war Status (L21).

**Ratification check (§6.3) — run on every input that already passed §6.1, second, never instead:**
- Files whose header or filename declares them suggestion / proposal / draft / candidate / tracker / TENTATIVE /
  flagged: the datasheet (entry 6, L3 "DRAFT — Tier C"). Headers of all six entries were opened. Inside the spec:
  "proposed" items at L222, L224, L259, L260 (already out under §6.1); "placeholder name" at L193 (in an excluded section).
- EXCLUDED, never opened (rule 3a — Background-Lore vignettes / Course of Events): none is on the read list. Spec L207
  says "Unmarked background lore"; it is in-spec text pointing at a character file, not the rule-3a class (Q 207).
- DEMOTED (other unratified material): the datasheet, entry 6 (citation-only; the live source governs, §7).
- Findings resting ONLY on unratified material → REQUESTED, not PRODUCED: none at this step.

**Reserved decisions in force for this pass:**  G1 symbols (DR-8 L397); people's proper names (05 L405); disposal of the
  dead (05 L407); faith and holidays; dishes, music, dress, games, slang, drinking; government, justice and law (brief §4
  item 12); histories and founding dates (DR-16 L522–L523); spreads and sub-locations (DR-4 L234–L237); the observatory's
  archive content (L254); the cold-record standing (L152, L255); the person connection (L261); a robot's charge rate or
  temperature (brief §4 item 12). Full rows in §3.

**Scope & configuration:**
- Written:            ALONE (default)
- Configuration:      EXCEPTIONAL — in what way: (1) robot-only, 0 humans, by settled protective policy (L26, L91;
                      DR-34 via brief §4 item 1; DR-66 via item 2); (2) composition chosen by space, astronomy and
                      communications heritage rather than population weighting (L25, L173), with the Sinian Federation
                      alone at the top by DR-85 Option A (L25, L82; brief §4 item 4); (3) the dome's summit:
                      ~4,093 m, mean −54 °C, calm air (L25, L100, L103). Findings that will depend on it: every
                      composition-derived finding; every finding that turns on altitude or cold, which binds equipment
                      and supply rather than residents' bodies (L91: "a robot is unaffected").
- Sibling set:        NONE in-run (ONE LOCATION law, brief §2) — substitutes: the city's own figures stated flatly,
                      real-world comparables from Step 3, the generator-conflict method (brief §4 item 13).

**Provenance check:**
- Any input derived from this location's own prior output?              yes — spec L222, L224, L259, L260 cite a prior
                                                                         full extrapolation; EXCLUDED. L207 cites the
                                                                         city's "established" character; tagged (§6).
- **Any input that is a prior culture-pass CONCLUSION about this place?  yes — L175, L185–L195; EXCLUDED.**
- Canon read in the Step 0.4 triage order, culture files last?           yes — no culture file was opened at this step.

**Sources that state their own limits:**  spec L145 (Avg High/Low derived and inverted; Temp Range, Avg Precip and Precip
  Probability "design-grade estimates, not data"); L139 (records computed from daily observations, converted, outliers
  rejected); L79 (shares rounded; percentages of this city's own robots); DR-12 L472–L474 (per-nation figures are
  weighting; no within-tier finding); DR-100 L1669 item 5 (shares are national-origin shares, the nation-to-language
  mapping is recalled, not verified); datasheet L4–L9 (cannot pre-stage a range). Each limit is respected in §5.

**Verdict:** proceed — with the questions in §8 open; none of them blocks a Tier 0 input.
```

---

## 3 · The four categories

| # | Category · tier | Item | Kunlun | Source |
|---|---|---|---|---|
| 1 | PROVIDED · 2.1 Tier 0 | Existence and designation | present | spec L1, L181; Register L64 |
| 2 | PROVIDED · 2.1 Tier 0 | Position in the world | present: ~80°25'S, 77°07'E; Dome A summit, ~4,093 m | spec L20, L25, L89 |
| 3 | PROVIDED · 2.1 Tier 0 | Population magnitude | present: 148,497 robots, 0 humans (Census I) → Band 4 | spec L26, L33; DR-4 L211–L212, L234–L235 |
| 4 | PROVIDED · 2.1 Tier 0 | Parent | present: Mirny subnet | spec L22; Register L64 |
| 5 | PROVIDED · 2.1b | Temporal frame | INFERRED (height before the war, averaged); Q 203 | spec L33, L173, L205; DR-4 L216–L218; brief §4 item 10 |
| 6 | PROVIDED · 2.1b | Epistemic horizon | inferred, see §2 | spec L169, L24, L205; DR-24 L631; DR-25 L645; DR-26 L661 |
| 7 | PROVIDED · 2.2 Tier 1 | Generators | 5 usable now, G7 at Step 3, G6 thin, G1 deferred | §4 below |
| 8 | PROVIDED · 2.3 Tier 2 | Scattered canon about the place | present: the spec (a ratified root) | 05 L728 |
| 9 | PROVIDED · 2.3 Tier 2 | Parent's determined properties | language rule present; currency, law, calendar: no admitted line | DR-100 L1669; brief §4 item 6 |
| 10 | PROVIDED · 2.3 Tier 2 | Sibling set | not used in-run | brief §2 (ONE LOCATION law) |
| 11 | PROVIDED · 2.3 Tier 2 | Inspirational-influence picks | present by ruling; no admitted line at this step; every row researched | brief §4 item 11; DR-144 L2072; DR-146 L2090 |
| 12 | PROVIDED · 2.3 Tier 2 | Prior passes | a prior full extrapolation exists: read last as a check, never an input; the datasheet set is Tier C | spec L222, L259; 05 L629–L631; datasheet L3 |
| 13 | PROVIDED · 2.3 Tier 2 | Adjacent completed passes | not used in-run | brief §2 |
| 14 | PROVIDED · 2.3 Tier 2 | Physical/spatial layout | absent; REQ 203 | no admitted line |
| 15 | PROVIDED · 2.4 Tier 3 | Residents, arrivals | one person connection (RESERVED); arriving specialists (pull, revisit item) | spec L261, L179 |
| 16 | PROVIDED · 2.4 Tier 3 | Objects | seed archive; chambers; ice cores; an engineered construction schematic | spec L5, L9, L203, L214, L207 |
| 17 | PROVIDED · 2.4 Tier 3 | Buildings, landmarks | observatory; ice-core drill site; altitude medical infrastructure (FLAGGED) | spec L213, L214, L215 |
| 18 | PROVIDED · 2.4 Tier 3 | Routes | Hwy 37; the airport waypoint and its outpost | spec L24, L203 |
| 19 | PROVIDED · 2.4 Tier 3 | Customs, laws | human presence forbidden for safety | spec L91, L191 |
| 20 | PROVIDED · 2.4 Tier 3 | Trades | astronomy; communications relay; ice-core science; engineering | spec L173, L201, L203, L207 |
| 21 | PROVIDED · 2.4 Tier 3 | First / only / last | in-world: orbital-reach communications (comparative half deferred); real-site "last" NOT an input | spec L258, L25; L89, L169; 05 L337–L338 |
| 22 | PROVIDED · 2.4 Tier 3 | Notable absences | no humans; no Census II; no dedicated outpost power; near-zero wind and precipitation | spec L26, L91, L34, L205, L103, L104 |
| 23 | PROVIDED · 2.4 Tier 3 | Alliances | the joint outpost with the neighbor's scientists and engineers | spec L203 |
| 24 | PROVIDED · 2.4 Tier 3 | Deaths, memorials; food; vehicles; art; slang; images | none admitted | no admitted line |
| 25 | PROVIDED · 2.5 | Type-specific | Settlement; no extra inputs; not an Installation | 05 L383–L395; DR-28 L686 |
| 26 | RESERVED | Symbol assignment (G1) | deferred to Phase 10; not opened | DR-8 L397–L399 |
| 27 | RESERVED | Proper names of people | placeholders at L222, L224, L260 excluded | 05 L405 |
| 28 | RESERVED | Official in-fiction name | settled by canon ("The name was kept."); not reopened | spec L181; 05 L406 |
| 29 | RESERVED | Disposal of the dead | write around it | 05 L407 |
| 30 | RESERVED | Faith and holidays (the spec's pilgrimage material) | waits for the stage after the cultural synthesis; RF 203 | brief §4 item 12; spec L175, L193, L195 |
| 31 | RESERVED | Dishes, music, dress, games, slang, drinking | wait for the cultural synthesis | brief §4 item 12; DR-14 L493 |
| 32 | RESERVED | Government, justice, law (incl. the human-exclusion rule's machinery) | wait for the DCI | brief §4 item 12 |
| 33 | RESERVED | Histories and founding dates | after the ULM | DR-16 L522–L523 |
| 34 | RESERVED | Spreads and sub-locations at Band 4 | deferred; say so in the pass | DR-4 L234, L237, L250–L251 |
| 35 | RESERVED | What the observatory has recorded (a DLC deliverable) | RF 201 | spec L254, L159, L213 |
| 36 | RESERVED | Whether the city holds the cold record | RF 202 | spec L152, L255 |
| 37 | RESERVED | The person connection's nature | RF 205 | spec L261 |
| 38 | RESERVED | A robot's charge rate or temperature | never written | brief §4 item 12 |
| 39 | PRODUCED | Capability profile, all eleven phases, named institutions, practices, places and things, input requests, recorded nulls | always "Proposed:" | 05 L423–L435 |
| 40 | PRODUCED | The economy's detail ("Full detail TBD") and further locations ("TBD") | the pass's own work, as Proposed | spec L201, L216 |
| 41 | REQUESTED | Six requests | REQ 201–206 in §8 | 05 L441–L451 |

---

## 4 · The generator table

| G | Generator | Source address(es) and lines | Status | Why |
|---|---|---|---|---|
| G1 | Assigned symbolic substrate | none opened | **deferred** | DR-8 (rulings L397): not opened, not cited, not corroboration before Phase 10. An incidental exposure inside the rulings span is recorded as RF 204 and not used. |
| G2 | Physical & environmental | spec L20, L25, L89 (physical clauses), L91 (physical clauses), L99–L104, L108–L111, L114, L117–L120, L126–L137 (measured columns), L139, L142, L145, L150–L153 (physical clauses), L214 | **present** | Coordinates, summit altitude ~4,093 m with an effective ~5,000 m, mean −54 °C, records −31.2 / −77.0 °C, calm winds 3–5 m/s, ~18 mm/yr retained, polar night ~131 days, midnight sun ~133 days, very old ice. The spec states the limits of its own derived columns (L145). |
| G3 | Function & purpose | spec L173 (astronomy first, communications relay second), L3 + L5 + L9 (a deep seed archive kept for scientific cataloging, developer ruling), L201, L203, L213, L214, L258 (orbital-reach communications) | **present** | Canon states what the place is for, in the city's own lines. What the parent needs from it is partly stated (the seed archive, chambers shipped across the region, L203); otherwise no admitted line. |
| G4 | Founding condition | Register L64; spec L179 (founders clause), L169, L181; DR-24 L631, DR-25 L645, DR-26 L661, DR-7 L341–L346; brief §4 items 1, 4, 5 | **PARTIAL** | Who: the launching community's stock (Künnarantaiga and Mongolia) plus the Sinian Federation, robots' learned origin (Register L64; DR-11 L458). Basis: relation (launched from Ariun Nuur by Hwy 37) and geography (Register L64). With what: inherited station infrastructure, records, research, equipment and techniques. Persistence test, one line each: station infrastructure — would remain if its operator left, yes (DR-24); ice cores and drill site — yes; climate records — yes; the observatory's structure — yes; its living program — no, so the program is the city's own, begun with the city. When: deferred by DR-16 (L523). Under what constraint: the spec's account (L179's last sentence) is a revisit item and conflicts with L91 (Q 204). |
| G5 | Network position | spec L22, L23, L24, L203, L205 (pre-war power clause); Register L64 (Highway 37) | **PARTIAL** | What connects and in which direction is stated: Mirny subnet; Hwy 37 with direct neighbors on both sides and the airport waypoint toward Ariun Nuur; ~1,200 km+ from the subnet's nearest coastal city, which the road does not reach. Volume is absent; the cited authority file is not on this list (REQ 201). "Access type: ON" is undefined here (REQ 202). |
| G6 | Defining events | spec L169 (post-treaty founding on the station), L203 (the joint chamber outpost) | **THIN** | Histories come after the ULM (DR-16 L522); the Census I → II change is not an in-run event (L522); the war and its aftermath are outside the frame (L205 destruction clause, §C.8a sections). Only the founding and the joint outpost remain in frame. |
| G7 | Real-world inspiration | no line on this step's list; designation by ruling | **present by ruling (lines not on this list; research at Step 3)** | The picks are a full generator for every city and every row is researched (brief §4 item 11; DR-144 L2072; DR-146 L2090). The real station named at L20 is a coordinate, not an inspiration pick (DR-19 L552). |
| G8 | Demographic composition | spec L26, L33, L34, L36–L40, L42, L46, L52–L77 (rows, DEMOTED per DR-12), L79, L82 (amendment clause); DR-11 L458; DR-12 L472–L474; DR-94 L1612; brief §4 items 1, 3, 4, 7, 8 | **present** | 24 rows, three tiers: one Primary (Sinian Federation, 15.09%), fourteen Significant, nine Notable; counts sum to 148,497 (checked by hand). Tiers and the total are the information; within-tier differences carry no meaning (DR-12). Tier labels do not all follow the L79 rule (Q 202); the ±3 window question is Q 209. |

---

## 5 · The spec's line dispositions (`Specs/Mirny subnet/Kunlun.md`, 261 lines)

| Lines | Disposition | Generator(s) | Reason, with the ruling or rule |
|---|---|---|---|
| L1 | ADMITTED | Tier 0 | Designation (05 L144). |
| L2 | INERT | — | Blank. |
| L3 | ADMITTED | G3 | Heading of a developer ruling on the seed archive (its own tag: "developer ruling"). |
| L4 | INERT | — | Blank quote line. |
| L5–L7 | FLAGGED | G3, G2 | Admitted: the city holds one of the nation's two deep seed archives; the dome is the highest and coldest site. Not used: the names of the other archive holders and the "better vault … of the two" ranking (another location; ONE LOCATION law, brief §2). |
| L8 | INERT | — | Blank quote line. |
| L9 | ADMITTED | G3 | The archive's reason, scientific cataloging, is a developer ruling; consistent with brief §4 item 5 (DR-52 item 1). |
| L10 | INERT | — | Blank quote line. |
| L11–L13 | FLAGGED | G8, G3 | The "19-nation" count is stale (24 rows, DR-94 L1612); the heritage-tiering basis is superseded at the top by DR-85 (L25, L82); "whose entire civic purpose is observing and recording" is an interpretation, a conclusion under 05 L490–L496, not used. |
| L14 | INERT | — | Blank quote line. |
| L15–L17 | EXCLUDED | — | Another location's motive and a same-act/opposite-motive comparison (ONE LOCATION law; brief §4 item 9). |
| L18–L19 | INERT | — | Blank. |
| L20 | ADMITTED | G2 | Coordinates and site. The real station and its operator are a coordinate only, never a cause (DR-19 L552; DR-7 L352). |
| L21 | EXCLUDED | — | Post-war `Status:` field (§C.8a; brief §2). |
| L22 | ADMITTED | Tier 0 parent, G5 | Subnet; its nickname is geographic only (DR-13 L479–L480). |
| L23 | ADMITTED | G5 | A label only; meaning not given in admitted lines (REQ 202). |
| L24 | ADMITTED | G5 | Hwy 37, its route, the direct neighbors and the ~1,200 km+ distance from the subnet coast, as relations from the city's own line (brief §4 item 9). The editing-history clause does no work. The cited authority file is not on this list (REQ 201). |
| L25 | FLAGGED | G2, G8, G3 | Admitted: summit at ~4,093 m; at or beyond the ceiling of sustained human habitation; the heritage basis of the composition; the DR-85 Option A re-ruling (brief §4 item 4). Not used: "the highest-elevation city", "the only … city whose composition reflects…", and the "as at" comparison with another city (rankings; ONE LOCATION law). |
| L26 | ADMITTED | Tier 0, G8 | Census I figure (DR-4 L211–L212). |
| L27 | DEMOTED | — | A game-design status note, not an attribute of the place; its reachability question is answered at L258. Readable as a prompt only. |
| L28–L30 | INERT | — | Blank, rule, blank. |
| L31 | ADMITTED | G8 | Section heading. |
| L32 | INERT | — | Blank. |
| L33 | FLAGGED | G8 | Admitted: Census I 0 / 148,497 / 148,497 and its "Pre-Orbital Era" label. Not used: the earlier figures and the earlier single-origin wording in its parentheses (no earlier-state comparison in-run, brief §4 item 10). |
| L34 | ADMITTED | G8 | Census II absent: a verified absence. |
| L35 | INERT | — | Blank. |
| L36 | ADMITTED | G8 | Tier table header. |
| L37 | INERT | — | Table separator. |
| L38–L40 | ADMITTED | G8 | Tier membership is information (DR-12 L472). |
| L41 | INERT | — | Blank. |
| L42 | ADMITTED | G8 | Attribution to the census (a ratified root, 05 L729) and the heritage basis. |
| L43 | INERT | — | Blank. |
| L44 | ADMITTED | G8 | Section heading. |
| L45 | INERT | — | Blank. |
| L46 | ADMITTED | G8 | Rebalance and renaming record (DR-85, DR-94 L1612); attributed and scoped. |
| L47 | INERT | — | Blank. |
| L48 | DEMOTED | — | Marks the L50 note as history. |
| L49 | INERT | — | Blank. |
| L50 | DEMOTED | G8 | The earlier table's method, kept as history; its randomized within-tier values agree with DR-12 L465–L472, which governs. |
| L51 | INERT | — | Blank. |
| L52 | ADMITTED | G8 | Per-nation table header. |
| L53 | INERT | — | Table separator. |
| L54–L77 | DEMOTED | G8 | Per-nation rows are ADMITTED-DEMOTED: readable; each row's own figure may be stated flatly; no finding rests on a within-tier difference (DR-12 L472–L474; brief §4 item 8). |
| L78 | INERT | — | Blank. |
| L79 | FLAGGED | G8 | Admitted: shares are of this city's own robots, rounded. Flagged: six Significant rows (L63–L68) sit below the 4.5% line its own rule draws (Q 202); "identical between censuses" while no Census II exists (L34; Q 208). |
| L80 | INERT | — | Blank. |
| L81 | DEMOTED | — | Marks the L82 rationale as history. |
| L82 | FLAGGED | G8 | Admitted: the DR-85 amendment clause (Sinian Federation alone in Primary; USA and Russia moved; Mongolia and Künnarantaiga as founding wave; count exact). Not used: the 2026-07-06 rationale and its share weights (history; superseded per L79) and the real-world facility list (reasons for rows, not facts of the city). |
| L83–L86 | INERT | — | Blank, blank, rule, blank. |
| L87 | ADMITTED | G2 | Section heading. |
| L88 | INERT | — | Blank. |
| L89 | FLAGGED | G2 | Admitted: the dome's summit, calm, dry and stable air, old and deep ice. Not used: the real station's founding, its operator, its year and its "last major station before the first global war" status (the real site's history, DR-28 D2–D3 L684–L685; 05 L337–L338). |
| L90 | INERT | — | Blank. |
| L91 | FLAGGED | G2, G8 | Admitted: altitude figures, the effective ~5,000 m, the robot-unaffected fact, the human-exclusion policy, 0 / 148,497 "by settled protective policy". Flagged: "the human founding population would have faced…" and "no human population has survived" imply a past human population, against a robot-only city (brief §4 item 1; RF 206, Q 204). The cited physiology file is not on this list. |
| L92 | INERT | — | Blank. |
| L93 | FLAGGED | G8 | The 2026-07-06 statement (three nations in Primary, seventeen more) is superseded; its own "Updated 2026-11-02" parenthetical governs (DR-85; 24 rows, DR-94). The earlier single-origin wording is not used. |
| L94 | INERT | — | Blank. |
| L95 | ADMITTED | G2 | Section heading. |
| L96 | INERT | — | Blank. |
| L97 | EXCLUDED | — | A research note telling the reader to use other stations' and cities' records (another location; ONE LOCATION law); superseded by L145's measured column. |
| L98 | INERT | — | Blank. |
| L99 | FLAGGED | G2 | Admitted: plateau polar desert. Not used: "the most extreme version", the comparison with two other cities, "the highest and potentially coldest … in Tepenia". |
| L100–L103 | ADMITTED | G2 | Mean, range, records, winds. L103's "among the calmest" on the continent is a real-world physical description, not a comparison with a city. |
| L104 | FLAGGED | G2 | Admitted: ~15–20 mm. Not used: "the driest location in Tepenia". |
| L105 | INERT | — | Blank. |
| L106 | ADMITTED | G2 | Heading. |
| L107 | INERT | — | Blank. |
| L108–L111 | ADMITTED | G2 | Precipitation regime: ~20 mm falls, ~18 mm lands, ~2 mm lost. |
| L112 | INERT | — | Blank. |
| L113 | ADMITTED | G2 | Heading. |
| L114 | FLAGGED | G2 | Admitted: cold and altitude are the hazard; ~90% retention; no clear-sky whiteout. Not used: "one of the few where that is true" (comparison). Flagged: "(persistent katabatic drainage)" contradicts "above the katabatic regime" in the same sentence (Q 205). |
| L115 | INERT | — | Blank. |
| L116 | EXCLUDED | — | Pointer to a multi-city comparison file (ONE LOCATION law); not on the list. |
| L117–L120 | ADMITTED | G2 | Polar night and midnight sun spans (day counts checked by hand: 131 and 133). |
| L121 | INERT | — | Blank. |
| L122 | ADMITTED | G2 | Heading. |
| L123 | INERT | — | Blank. |
| L124 | ADMITTED | G2 | Table header. |
| L125 | INERT | — | Table separator. |
| L126–L137 | FLAGGED | G2 | Admitted: Rec High, Mean, Rec Low (measured) and Daylight (computed). Design-grade only, by the spec's own L145: Avg High and Avg Low (derived, inverted), Precip and Precip Prob (derived). Flagged notes: L132 calls July coldest while August's mean is colder; L136 says "midnight sun approaching" in November, after L118's Oct 17 start (Q 208). |
| L138 | INERT | — | Blank. |
| L139 | ADMITTED | G2 | Provenance of the records; states its own limits. |
| L140–L141 | INERT | — | Blank. |
| L142 | ADMITTED | G2 | Provenance note. |
| L143–L144 | INERT | — | Blank. |
| L145 | ADMITTED | G2 | Column provenance; states its own limits, respected above. |
| L146–L147 | INERT | — | Blank. |
| L148 | ADMITTED | G2 | Heading. |
| L149 | INERT | — | Blank. |
| L150 | ADMITTED | G2 | Altitude physiology for humans; a physical fact (it bears on visitors, not residents). |
| L151–L153 | FLAGGED | G2 | Admitted: exceptional stability, calm, dry, cold air; satellite readings near −93 °C; essentially no moisture. Not used: "one of the most extraordinary visual experiences in Tepenia", the cold-record contest with another city and "driest location … even less than" two others (comparisons). The record question is RESERVED (RF 202). |
| L154 | INERT | — | Blank. |
| L155 | DEMOTED | — | Heading of game-design notes: how play treats the place, not what the place is. |
| L156 | INERT | — | Blank. |
| L157 | DEMOTED | — | Game debuff design with a comparison to another city. |
| L158 | EXCLUDED | — | "By the time of the game" is the later-era frame, and its uncertain human remnant is superseded by settled L26 and L91. |
| L159–L163 | DEMOTED | — | Game-design notes and "Hardcore Mode" superlatives. Their admissible facts already stand on admitted lines (observatory L213; >1,200 km crossing L24). The open question in L159 is RESERVED (RF 201). |
| L164–L166 | INERT | — | Blank, rule, blank. |
| L167 | ADMITTED | G4 | Section heading. |
| L168 | INERT | — | Blank. |
| L169 | FLAGGED | G4, G6 | Admitted: settled post-treaty on the inherited station infrastructure, established by 2564 (DR-24 L631: infrastructure may outlast its founders). Not used: the real station's "last major … before the first global war" status and its opening year as anything but a statement about the infrastructure (DR-28 D2 L684). |
| L170 | INERT | — | Blank. |
| L171 | ADMITTED | G8 | Section heading. |
| L172 | INERT | — | Blank. |
| L173 | FLAGGED | G3, G8 | Admitted: astronomy first, communications relay to orbital structures second; composition drawn by space, astronomy and communications heritage. Flagged: "19 … nations" stale (24 rows, DR-94); tiering by depth of heritage superseded at the top by DR-85; the orbital relay bears on the frame (Q 203). |
| L174 | INERT | — | Blank. |
| L175 | EXCLUDED | — | A culture conclusion ("established identity" as a pilgrimage site) resting on the excluded L185–L195 section (05 L490–L496); faith waits (brief §4 item 12). Recorded as RF 203. |
| L176–L178 | INERT | — | Blank, rule, blank. |
| L179 | FLAGGED | G4, G8 | Admitted: the founders clause, which matches Register L64 (Register governs founders, DR-19 L552), and "founding nation means the robots' learned national origin" (DR-11). Not used: the arrival history (histories after the ULM, DR-16) and "discovered almost immediately that the altitude was going to be the defining constraint", which conflicts with L91 (Q 204). Its own closing note says other passages were written around the earlier founding and are revisit items. |
| L180 | INERT | — | Blank. |
| L181 | ADMITTED | Tier 0 | A naming fact only; no characterizing work (DR-28 D2 L684). |
| L182–L184 | INERT | — | Blank, rule, blank. |
| L185 | EXCLUDED | — | Heading of a culture section; suspect by default and conclusion-bearing on content check (05 L624–L627). |
| L186 | INERT | — | Blank. |
| L187 | EXCLUDED | — | Culture conclusion; also a human-exile founding narrative (RF 206). |
| L188 | INERT | — | Blank. |
| L189 | EXCLUDED | — | Culture conclusion ("cultural character", "temperament"). |
| L190 | INERT | — | Blank. |
| L191 | ADMITTED | G8 | Content check passes: an attribute (no human population; protective safety measure), duplicating L91; cited separately from its section (05 L529–L542). |
| L192 | INERT | — | Blank. |
| L193 | EXCLUDED | — | Reputation (a conclusion), a sacred-site ranking and a placeholder religion name; faith waits (brief §4 item 12). |
| L194 | INERT | — | Blank. |
| L195 | EXCLUDED | — | Religious significance: faith waits; comparisons with another location; culture conclusion. RF 203. |
| L196–L198 | INERT | — | Blank, rule, blank. |
| L199 | ADMITTED | G3 | Section heading. |
| L200 | INERT | — | Blank. |
| L201 | ADMITTED | G3 | Astronomy and ice-core science; the observatory as the main scientific output; "Full detail TBD" is the pass's own work (PRODUCED). |
| L202 | INERT | — | Blank. |
| L203 | ADMITTED | G3, G5, G6 | Developer-confirmed: the city's and Ariun Nuur's scientists and engineers jointly set up and staffed a chamber-manufacturing outpost at Mountain Pass Airport; chambers shipped across the region; robots never made there. A relation, legal in-run (brief §4 item 9). The relation's label is not used as a ranking. |
| L204 | INERT | — | Blank. |
| L205 | FLAGGED | G5 | Admitted: the outpost was too remote for dedicated power and ran on overflow from the national tower's grid (pre-war). Not used: the tower's destruction in the war and everything after it (later-era; §C.8a by extension). The tower is named on this line; referred to here by role only (DR-143 item 4). The cited grid file is not on this list. |
| L206 | INERT | — | Blank. |
| L207 | FLAGGED | Tier 3 | Admitted as testimony (05 L227–L236): the city's engineering capacity turned another location's paper design into a buildable schematic for a named doll character. Not used: "Consistent with Kunlun's own established science-first character" (a culture conclusion, and a sign the particular may have been written from one; tagged in §6). Other locations' names not carried. Look-up REQ 205; class Q 207. |
| L208–L210 | INERT | — | Blank, rule, blank. |
| L211 | ADMITTED | G3 | Section heading. |
| L212 | INERT | — | Blank. |
| L213 | FLAGGED | G3 | Admitted: the observatory exists and uses the dome's stability. Not used: "potentially the best … in Tepenia" (ranking). RESERVED: what it has observed (RF 201). |
| L214 | ADMITTED | G3, G2 | Ice-core drill site; some of the oldest ice on Earth (inheritable research and equipment, DR-26 L661). |
| L215 | FLAGGED | Tier 3 | Systems "to keep a human population alive" conflict with a robot-only city with humans forbidden (L26, L91, L191); "more sophisticated than anywhere else" is a ranking. A revisit item under L179's own note (Q 204). |
| L216 | ADMITTED | — | "Additional locations: TBD": the pass produces them (PRODUCED). |
| L217–L219 | INERT | — | Blank, rule, blank. |
| L220 | EXCLUDED | — | Heading of a section built from a prior culture pass. |
| L221 | INERT | — | Blank. |
| L222 | EXCLUDED | — | A placeholder figure "proposed" in a prior full extrapolation of this city (05 L475–L476, §6.1b); people's names are RESERVED (05 L405); unratified (§6.3). |
| L223 | INERT | — | Blank. |
| L224 | EXCLUDED | — | Same grounds as L222; also a religious observance (faith waits). |
| L225–L226 | INERT | — | Blank, rule. |
| L227–L235 | EXCLUDED | — | The section on the connection to the highway's far endpoint, whole (§C.8a; brief §2; its absence is never a gap). |
| L236–L238 | INERT | — | Blank, rule, blank. |
| L239–L241 | EXCLUDED | — | `## Current Status`, whole (§C.8a). |
| L242–L244 | INERT | — | Blank, rule, blank. |
| L245–L247 | EXCLUDED | — | `## Legacy`, whole (§C.8a). |
| L248–L250 | INERT | — | Blank, rule, blank. |
| L251 | ADMITTED | — | Heading; the open questions feed §8. |
| L252 | INERT | — | Blank. |
| L253 | EXCLUDED | — | "Is anyone alive" is a post-war question; the pre-war population is settled (L26). |
| L254 | FLAGGED | — | RESERVED: what the observatory has recorded is a required DLC deliverable, the developer's (RF 201). Its post-war span ("five centuries", debris from the national tower's collapse) is outside the frame; the tower is named on the line and referred to here by role. |
| L255 | FLAGGED | G2 | Admitted: satellite readings suggest −93 °C is possible at the dome. RESERVED: whether the record was taken in-world (RF 202). Not used: the contest with another city. |
| L256 | EXCLUDED | — | A question about a community in another city, tied to the excluded §C.8a section (brief §4 item 9: another city's lines). |
| L257 | FLAGGED | — | RESERVED national-lore development (the developer's). Not used: "characterization deepens once [a founding nation] has more lore", which would let a nation's identity characterize the city (composition names the stock; time and place produce the culture). RF 208. |
| L258 | FLAGGED | G3, G5 | Admitted: the city's communications can reach orbital structures, stated as held by no other city (in-world "only"; the comparative half is the terminal check's); the approach is by Ariun Nuur on Hwy 37. Not used: the DLC hook, the named characters, the secondary quest threads (game plot design is its own architecture; RF 207) and the named lake and its ecosystem (another location). |
| L259 | EXCLUDED | — | A demonym proposed by a prior full extrapolation (§6.1b; unratified; no demonyms, brief §2). Not reproduced. |
| L260 | EXCLUDED | — | Same grounds as L222. |
| L261 | FLAGGED | Tier 3 | RESERVED: the developer has established a personal connection, nature undetermined (RF 205). Look-up REQ 205. |

COVERAGE: Kunlun.md 1-261, no gaps, no overlaps

---

## 6 · The provenance check (05 §6.1, §6.3)

| # | Source | Test | Disposition |
|---|---|---|---|
| 1 | Spec L222, L224, L259, L260 | Derived from a prior full extrapolation of this same city (circular, 05 L475–L476; migrated, §6.1b) and "proposed" (unratified, §6.3) | EXCLUDED (fails §6.1 first) |
| 2 | Spec L175, L185–L195 | Prior culture-pass conclusions (05 L490–L496); L191 alone passes the content check | EXCLUDED, except L191 ADMITTED |
| 3 | Spec L207 | Testimony whose own line rests on the city's "established" character: possibly written from an earlier culture read (05 L356–L358) | ADMITTED as testimony only; every finding resting on it is tagged `[SELF-ORIGINATED?]` and counts as corroboration until the look-up (REQ 205) shows its provenance |
| 4 | Spec L3–L13 (the seed-archive ruling) | A developer ruling (L3's own tag); its support (L11–L13) reads the city's "entire civic purpose", an interpretation | L3, L9 ADMITTED; the interpretive clause not used |
| 5 | Datasheet (entry 6) | Self-declared "DRAFT — Tier C" (L3); a citation-only draft of this pass's own Step −1, never a primary read (brief §0) | DEMOTED; where it differs from the live source, the live source governs (§7) |
| 6 | Rulings L414–L416 | An incidental reference to this city's datasheet symbol citations (DR-8 L401 allows a datasheet to transcribe, flagged PROVISIONAL) | Not used; not reproduced; RF 204 |
| 7 | Spec L20, L89, L169 (the real station and its operator) | GPS law: a coordinate only (DR-19 L552; DR-7 L352–L354) | The operator names do no work. The Sinian Federation's lead rests on DR-85 (an in-world joint agreement; brief §4 item 4) and on the Register's relation-and-geography basis (L64), never on the station |
| 8 | Rulings L780, L807 vs Register L64 and spec L179 | Two live sources name the launching community differently, and L780 says the city's founders "depend on" that community's final ruling, while the Register marks the row ✅ | Register governs founders (DR-19; brief §2). Q 201 |
| 9 | Spec composition rows (L54–L77) | Per-nation figures randomized within tiers (DR-12) | ADMITTED-DEMOTED |
| 10 | Developer-vision notes | DR-10 (L437–L446) | None found in this spec |
| 11 | Unratified sources overall | §6.3 rule 6: `Cities/Specs/` is a ratified root (05 L728); the Register row declares ✅; the rulings log is the developer's own record | Only the datasheet and the "proposed" spec items are unratified, dispositioned above |

---

## 7 · Where the datasheet (entry 6) differs from a live source

| # | Datasheet line | Live line | Which governs |
|---|---|---|---|
| 1 | DS L18: the connection section at "L216–224" | Spec L227–L235 | Live |
| 2 | DS L19: `## Current Status` at "L228–230" | Spec L239–L241 | Live |
| 3 | DS L20: `## Legacy` at "L234–236" | Spec L245–L247 | Live |
| 4 | DS L21: Economy's "3rd paragraph (L194)" excluded; "the first two paragraphs are admissible" | Spec L199–L207: four paragraphs (L201, L203, L205, L207). The post-war paragraph is L205 and is only partly excluded (its pre-war power clause stands); the fourth, L207, is not addressed by the datasheet at all | Live; L207 dispositioned in §5 |
| 5 | DS L23–L25: `## Founding Population Resolution` at "L160–170", founders line "L168", quoting a station-operator founders wording | Spec L171–L181; the founders line is L179 and now carries the Register's founders; the quoted wording is no longer in the spec | Live (and the Register, for founders) |
| 6 | DS L25–L26: `## Founding` at "L156–158" | Spec L167–L169 | Live |
| 7 | DS L31: spec length "261 lines total" | `wc -l` on the spec: 261. Agrees; recorded because every section address in rows 1–6 is offset by 11 lines while the length agrees and the `Status:` address (DS L17, L35: L21) still matches, so the datasheet's addresses date from a different state of the file than its length | Live |

---

## 8 · Reserved findings, requests and questions

### Reserved findings (RF)

- **RF 201 — What the observatory has recorded.** *Found:* the spec makes it a required DLC deliverable and lists possibilities (L254), with the open question also at L159 and L213. *Would decide:* the observatory archive's content and the DLC beat. *Not adopted here.* The pass writes the observatory's existence and function (G3) and leaves its record open.
- **RF 202 — The cold record.** *Found:* satellite readings near −93 °C at the dome (L152, L255); whether one was taken in-world is "TBD for … lore". *Would decide:* an in-world record claim, which is also a comparison with another city (terminal check, brief §2). *Not adopted here.*
- **RF 203 — Faith material.** *Found:* a pilgrimage reading, a placeholder religion name, a sacred-site ranking and a formalized observance (L175, L193, L195, L224). *Would decide:* the city's place in a faith. Faith waits for the stage after the cultural synthesis (brief §4 item 12). *Not adopted here*; carried as a loaded instrument for that stage.
- **RF 204 — Symbol exposure.** *Found:* rulings L414–L416 (inside an admitted span) name a symbol element in connection with this city's own datasheets. *Would decide:* part of G1. *Not adopted, not reproduced, not used as corroboration* (DR-8 L397). Scope of the exposure: one element token on L415; no pairing or rationale. Phase 10 reconciles G1 on its own reading.
- **RF 205 — A person's connection to the city.** *Found:* the developer has established that a named character has a personal connection to the city, nature undetermined (L261). *Would decide:* a Tier 3 particular. *Not adopted*; the developer's.
- **RF 206 — Whether humans ever lived here.** *Found:* L91 "no human population has survived", L91's "human founding population would have faced", L187's exile narrative (excluded) and L215's human medical systems, against a robot-only city whose founders are robots by learned origin (L179; Register L64; brief §4 item 1). *Would decide:* the city's early history. Histories come after the ULM (DR-16 L522). *Not adopted*; the pass writes the city at its height as robot-only (L26, L91 policy). See Q 204.
- **RF 207 — The content of the bond with the neighbor.** *Found:* a relation label at L203 and a quest thread at L258(a) (courier, supply custom or named people). *Would decide:* the relationship's texture and game content. Game plot design is its own architecture (global law); the relation's admitted fact is the joint outpost (L203). *Not adopted here.*
- **RF 208 — National-lore dependency.** *Found:* L257 says the city's characterization deepens once a founding nation has more lore. *Would decide:* whether a nation's development reshapes this city. That is the developer's, and the pass must not let a nation's identity characterize the city (the culture law: composition names the stock; time and place produce the culture). *Not adopted here.*

### Requests (REQ)

- **REQ 201 — Network volume.** *Missing:* what moves on Hwy 37 to and from the city, and how much; the spec names the highways file as its authority (L24), not on this list. *Blocked:* G5 and the capability phases run thinner. *Did instead:* G5 marked PARTIAL. *Sensitivity:* a city of 148,497 robots supplied by road versus one cut off ("total supply isolation" appears only in demoted game text, L163) changes its deficits.
- **REQ 202 — "Access type: ON".** *Missing:* what the label means (L23). *Blocked:* G5 runs thinner. *Did instead:* admitted as a label only. *Sensitivity:* if it records network status, it bears directly on the relay function (L173).
- **REQ 203 — Spatial layout.** *Missing:* a map or adjacency list of the city. *Blocked:* the catalog and the physical phases run thinner. *Did instead:* nothing. *Sensitivity:* where the observatory, the drill site and the seed archive sit relative to each other.
- **REQ 204 — The city's own power source before the war.** *Missing:* L205 covers the airport outpost only; a robot's charge is electric charge from the supply (brief §4 item 12). *Blocked:* the capability profile runs thinner. *Did instead:* nothing stated. *Sensitivity:* high; a robot-only city at −54 °C stands on its supply.
- **REQ 205 — Canon look-ups for two particulars.** *Missing:* the canon entries behind L207 (the construction-chain file) and L261 (the character's file), not on this list; "a name you cannot look up is not yet a usable particular" (05 L245–L246). *Blocked:* Tier 3 interrogation. *Did instead:* held as handles; L207 tagged in §6. *Sensitivity:* L207's provenance decides whether it is evidence or self-confirmation.
- **REQ 206 — The language set.** *Missing:* the city's DR-100 supporting tier, which sits in the Step 0 datasheet (L1670), not on this list. *Caution for whoever computes it:* nations sharing a language are summed (L1669 item 3), so the largest language group need not be the top-tier nation's; the mapping is recalled, not verified (item 5). *Did instead:* nothing. *Sensitivity:* which languages business and social talk can assume.

### Questions for the developer (Q), each with a recommended answer

- **Q 201 — The launching community's name and the founders' dependency.** Rulings L780 and L807 give the launching community under a different name than spec L179 and Register L64 ("Ariun Nuur"), and L780 says the city's founders "depend on" that community's final ruling, while Register L64 is marked ✅. *Recommended:* confirm the two names denote one location (a rename) and treat L780's dependency as discharged by the Register's ✅; the Register governs founders (DR-19).
- **Q 202 — Tier labels against L79's own rule.** L79 says Notable is every row below the Primary/Significant cut drawn among rows at 4.5% or more, yet six rows under 4.5% are labeled Significant (L63–L68). *Recommended:* the labels stand (DR-94 item 3, L1612, puts the split rows in the middle tier; drawn tiers stand as relabeled, brief §4 item 8); add a clause to L79 that this city's heritage rows keep their heritage tier. No finding may rest on the anomaly (DR-130 item 7).
- **Q 203 — The temporal frame.** Census I is labeled "Pre-Orbital Era" (L33), while the secondary function relays to orbital structures (L173) and the airport outpost ran on the national tower's grid (L205; the tower completed ~2688). *Recommended:* declare the frame as inferred: the city at its height before the war, written as an overall average across the Second Interwar (brief §4 item 10), with the orbital relay in frame; Census I sets the size as a design maximum, not a date (DR-4 L216–L218).
- **Q 204 — Robots unaffected versus "altitude the defining constraint".** L91 says a robot is unaffected by the altitude and cold; L179 says the founding community found the altitude the defining constraint of everything; L215 keeps human-survival systems. *Recommended:* L91 governs; put L179's last sentence and L215 on the spec's revisit list, as L179's own note already anticipates; the pass treats altitude and cold as constraints on equipment, supply and visitors, never on residents' bodies.
- **Q 205 — The katabatic parenthetical.** L114 says the city sits above the katabatic regime "rather than in it (**persistent katabatic drainage**)". *Recommended:* strike the parenthetical as template residue; L103's calm-wind figures govern.
- **Q 206 — The highway carve-out.** The brief admits "the one neighbor on that highway", but the city's own L24 names two direct neighbors. *Recommended:* allow both to be named as relations from the city's own lines (DR-131 item 3, brief §4 item 9), never as comparisons. This file named only Ariun Nuur.
- **Q 207 — L207's class.** L207 calls itself "Unmarked background lore". *Recommended:* it is not the rule-3a class (05 L710–L713): it sits in a ratified spec and points at a character file, not at `Background-Lore/`. Keep it as Tier 3 testimony, tagged as possibly self-originated until REQ 205's look-up.
- **Q 208 — Small inconsistencies inside the spec.** L132 calls July coldest, but August's mean is colder (−64.2 against −63.7); L136 says "midnight sun approaching" in November, after L118's Oct 17 start; L79 says shares are "identical between censuses", yet no Census II exists (L34). *Recommended:* correct the notes column and L79's wording at the next spec edit; the measured columns and L118 govern.
- **Q 209 — The ±3 window and this city's Notable rows.** DR-19 (L551) says the ±3 solar-UTC window gates the Notable tier. The Register gives this city +5 (L64). Going only by general knowledge of where those countries sit (not checked by web research), most of the nine Notable rows (L69–L77), chosen by heritage (L82), lie outside +2 to +8. *Recommended:* confirm that the city's heritage-based composition is exempt from the window, as it is from two other composition rules (brief §4 item 4). No finding rests on this until the developer answers.

---

*Note on the PROOF blocks below: they follow list order except entry 4, placed last. The EXEMPT notes for entries 5 and 6 sit on the line below each block (standing line 5), and that keeps them from following the final QUOTE line (brief §3 item 9). Entry 1's LLAST is the range's blank last line (checked by sed).*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2429-2454
LINES: 26
L1: # Step −1 — The input contract, before the frame
LMID: - **PROVIDED** — the method has no mechanism to generate it. **Missing ⇒ stub, assume provisionally, or block.**
LLAST: 
QUOTE: Not the same behavior as PROVIDED, and confusing the two is the error.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/05_The_Input_Contract.md
LRANGE: FULL
LINES: 823
L1: # The Input Contract — What Must Be Supplied, and What the Methodology Produces
LMID: **The protocol when a pass turns up material bearing on a reserved question** — and it will, repeatedly:
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/05_The_Input_Contract.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **If a Tier 0 input is missing: stop and request it.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Kunlun is 0 humans / 148,497 robots today by settled protective policy, not by ambiguous attrition.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Founding_Register.md
LRANGE: 36-37,64
LINES: 3
L1: | City | Subnet | Solar UTC | Status | Founders | Basis | Source | Not founders |
LMID: |---|---|---|---|---|---|---|---|
LLAST: | Kunlun | Mirny | +5 | ✅ | **Ariun Nuur's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`) | Relation (launched from Ariun Nuur via Highway 37) and geography (the Prydz Bay coast it faces is the Sinian Federation's nearest; gap 1) | `DR-34`, `DR-35` | — |
QUOTE: a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`)
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_-1.md
LRANGE: FULL
LINES: 47
L1: # Kunlun — Datasheet · Step −1 (Input Contract)
LMID: > (L160–170) made the station operator's nation the founders (L168: *"Chinese exiles founded the city"*) — a
LLAST: declaration — none of this exists until Kunlun's own Step −1 actually runs.
QUOTE: No Step −1 has run; no admissibility ruling exists.
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 203-252,331-382,386-417,437-481,486-533,538-553,623-689,780,789,807,1612,1664-1671,2067-2074,2085-2090
LINES: 336
L1: ## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE. SPREADS AND SUB-LOCATIONS ARE DEFERRED.**
LMID: | | |
LLAST: | **Recorded as** | **Every city, every ULM run (restating LAW 0-P, `DR-144`, `DR-145` item 1, with the developer's emphasis):** (1) **every** row of the location's pick list is researched: the official picks and every candidate row, **including rows with no tier set, rows in an unreviewed batch, and rows whose subject also appears on another location's list** (researched on this location's own terms; the other location's name is never carried into an input). Tier labels, review status and "never adopted" never shrink the list. The only rows not researched are those the developer has ruled out by name (today: the subnet-wide solo road-travel music row, its own study after the CST, rulings of 2026-11-19 and 2026-11-20). (2) **A ULM run may take as many sessions as the web-search allotment requires.** When the budget runs short, the run stops at a unit boundary, records where it stopped, and continues in a fresh session; **it never thins, skips, merges or shortens a unit, a round or a list to fit a session.** (3) **Length is not a cost to manage:** getting it right governs (LAW 0, LAW 0-R). |
QUOTE: A real station's operator is a GPS coordinate only and is **never** a reason, at any tier, in any file