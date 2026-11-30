# Reader A — Kunlun ULM Step −1 input contract (T8 Round 1)

## 0 · Reading log
- Brief read in full (139 lines). Output file created first, with Write.
- List file read (6 entries).
- Entry 1 DONE: 00_RUNBOOK.md 2429–2454, one Read, 26 lines. First 2429 "# Step −1 — The input contract..."; middle (13th) 2441 "- **PROVIDED** — the method has no mechanism..." (sed-checked); last 2454 blank (sed: 1 byte, newline only).
- Entry 2 DONE: 05_The_Input_Contract.md FULL, wc -l = 823, read in three Reads (1–280, 280–559, 560–823). First line 1 "# The Input Contract — What Must Be..."; middle (412th) "**The protocol when a pass turns up material bearing on a reserved question**..."; last 823 "> 📎 **Derivation Mechanisms (line added 2026-10-29..." (not blank).
- Entry 3 DONE: Kunlun.md FULL, wc -l = 261 (Read display ended at 261; no phantom line). First line 1 "# Kunlun"; middle (131st) "| Jun | −56.9 | −79 |..." (sed-checked); last 261 "- **Vosora Lashár Tanslock's connection to Kunlun** —..." (sed-checked). Read to its actual end (§6.1d).
- Entry 4: the list gives 14 spans (203-252, 331-382, 386-417, 437-481, 486-533, 538-553, 623-689, 780, 789, 807, 1612, 1664-1671, 2067-2074, 2085-2090), not fifteen as the brief's §0 item 3 says; counted 50+52+32+45+48+16+67+1+1+1+1+8+8+6 = 336 admitted lines. Middle is the 168th admitted line = span 4's 34th line = file line 470.
- Entry 4 DONE: 14 Reads, one per span. First 203 "## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING..."; middle 470 "| | |" (sed-checked); last 2090 "| **Recorded as** | **Every city, every ULM run..." (sed-checked, not blank).
- Entry 4 exposure note: span 386–417 carries, at L414–416, a pointer naming a symbol-system member for this city (flagged PROVISIONAL there). Read because it sits inside the admitted span; not reproduced, not cited, not used (`DR-8`). Recorded in §6 below.
- Entry 5 DONE: Founding_Register.md 36–37 and 64, two Reads (one per span), 3 lines. First 36 "| City | Subnet | Solar UTC |..."; middle (2nd) 37 "|---|---|..." (sed-checked); last 64 "| Kunlun | Mirny | +5 | ✅ |..." (Read; 388 bytes by sed, not blank).
- Entry 6 DONE: Datasheets/Step_-1.md FULL, wc -l = 47 (Read display showed a phantom 48th line; the real last line is 47). First 1 "# Kunlun — Datasheet · Step −1..."; middle (24th) "> (L160–170) made the station operator's nation the founders..." (sed-checked; carries a forbidden demonym further along, so marked EXEMPT in its PROOF block); last 47 "declaration — none of this exists until..." (sed-checked).
- Graphify hook fired on every Read; disregarded under standing line 3 (`DR-145` item 2).
- All 6 entries read. Writing sections 1–9.

## 1 · Canon opened

| # | Entry | Span | Result |
|---|---|---|---|
| 1 | `00_RUNBOOK.md` Step −1 | 2429–2454 | ✅ OPENED (one Read) |
| 2 | `05_The_Input_Contract.md` | FULL (1–823) | ✅ OPENED (three Reads, contiguous) |
| 3 | `Specs/Mirny subnet/Kunlun.md` | FULL (1–261) | ✅ OPENED, read to its actual end |
| 4 | `DEVELOPER_RULINGS_LOG.md` | 14 spans, 336 lines | ✅ OPENED (one Read per span) |
| 5 | `Founding_Register.md` | 36–37, 64 | ✅ OPENED (one Read per span) |
| 6 | `Kunlun/Datasheets/Step_-1.md` | FULL (1–47) | ✅ OPENED (citation-only Tier C draft) |

- **REFUSED:** nothing on the list. Every file the spec, the rulings spans or the datasheet points to (the highway file, the census file, the robot-physiology file, the climate data files, the infrastructure files, the character files, the division-of-industry file, the city's own full-extrapolation file, the symbol files) was **not opened**: none is on the list.
- **Two points of the brief that do not match what I found (said here rather than guessed past):**
  1. The brief's §0 item 3 says entry 4 is "fifteen admitted spans"; the list file gives **fourteen**. I read the fourteen the list gives (the list governs the read).
  2. The brief's §2 carve-out lets me name "the one neighbor on that highway". Kunlun's own L24 names **two** direct highway neighbors (one in each direction, one of them through the airport waypoint), and its founding line (L179) and Register row (L64) name the one it was launched from. Because the carve-out's "one" does not tell me which, **I name neither** and write "(another location: not used)". The airport (Mountain Pass Airport), the highway (Hwy 37) and the subnet (Mirny) are named as relations.
- **Graphify:** not used; the hook was disregarded under `DR-145` item 2.

## 2 · The §7 pre-flight checklist (Input Contract Check)

**Tier 0 (blocking):**
- **Existence & designation:** present. "Kunlun" (spec L1). The name is a naming fact only: "The name was kept." (L181; `DR-28` D2, rulings L684: keeping a station's name is a naming fact only). Whether it is the official in-fiction name is RESERVED (contract §3, L406); the pass uses it as its working designation.
- **Position in the world:** present. ~80°25'S, 77°07'E, on the dome summit of the ice sheet (Dome A), ~4,093 m (spec L20, L25, L89). The real station named on L20 is a GPS coordinate only (`DR-19`, rulings L552).
- **Population magnitude (→ band):** present. Census I: 0 humans / 148,497 robots / 148,497 combined (spec L26, L33). Census I governs (`DR-4`, rulings L211–212, L216–218). **Band 4** (between the ~50,000 and ~1M thresholds, rulings L234–235). The 3→4 "must decompose into sub-locations" obligation is **DEFERRED by ruling, not missed** (rulings L234, L237, L248–251); the pass says so.
- **Parent:** present. The Mirny Arcanet subnet (spec L22; Register L64 "Mirny"), within the Federation. The subnet's nickname is geographic only and does no characterizing work (`DR-13`, rulings L477–480).

**Tier 0b (strongly recommended, not blocking):**
- **Temporal frame:** INFERRED. From: (a) the pass captures a place at its height, with no earlier-state comparison in-run (brief §4 item 10, `DR-136` item 6); (b) the spec's post-war `Status:` field and its post-war sections are not inputs (brief §2; `00_RUNBOOK.md` §C.8a), so the frame sits before the war; (c) the spec's founding is "Post-[treaty]" (L169), so the frame sits after the treaty; (d) the chamber outpost at the airport ran on residual overflow from the national tower's continent-wide grid (L205), so the city's height includes the years after the national tower's completion (~2688, brief §2). Frame: **the city at its height, after the treaty and (for the outpost) after the national tower's completion, before the war.** Founding dates are not knowable at this stage (`DR-16`, rulings L514–516, L523).
- **Straddles an event:** the spec straddles the war (pre-war fields vs. the excluded post-war `Status:`/Current Status/Legacy sections and L205's destruction clause). **This pass is on the pre-war side only.**
- **Epistemic horizon:** people here would know the sky over the dome (the observatory, L201, L213), the orbital structures they keep in contact with (L173), the station records, research and equipment they inherited (L169; `DR-24`–`DR-26`, rulings L631, L645, L661), the ice-core record (L214), and the seed archive they keep as a record (L9). Not yet happened: the war, the end of the national tower's grid supply to the outpost (L205's second sentence), and everything in the excluded post-war sections. Census I is the governing figure because it is the most the city must hold, not because it fixes the frame (rulings L216–218).

**Tier 1 (need ≥3):** G2 present · G3 present · G4 present · G5 PARTIAL · G8 present · G6 absent · G1 deferred (`DR-8`) · G7 deferred to Step 3 (designation not on this list). **Count: 4 present + 1 partial (n = 5 usable).** See §4 for the dependence between G3 and G8 (the composition was chosen by function), which leaves at least four independent generators (G2, G3, G4, G5).

**Tier 2 (enriching) — absences:**
- Parent's determined properties: language is national (brief §4 item 6, `DR-100` rulings L1669); climate is the city's own (spec L95–153). **Currency, calendar: no admitted line. Law: waits for the DCI** (brief §4 item 12).
- Sibling set: **NONE in-run**, by the one-location law; substitutes are the city's own figures, real-world comparables (`DR-15`, rulings L506) and the generator-conflict method (brief §4 item 13).
- Inspirational-influence picks: exist by ruling (`DR-144`, rulings L2072; `DR-146`, L2090) but **not on this list**; they are Step 3's.
- Prior passes on this location: a full-extrapolation file exists (spec L222, L223, L259, L260 cite it); it is a prior culture-pass conclusion → **withheld, read last as a check** (contract §6.1, L629–631). The 19-file datasheet set exists (rulings L414–416); only Step −1's is on this list.
- Adjacent locations' completed passes: **not used** (one-location law).
- Physical/spatial layout (a map or adjacency list): **no admitted line.**
- Existing scattered canon: present in the spec (formalize-before-inventing has material).

**Tier 3 (optional particulars — none required):**
- **Known residents / arrivals / leavers:** none admissible. Two named placeholders (L222–223, L260) come from this city's own prior culture pass and their names are reserved → EXCLUDED. One named character has an undetermined personal connection to the city (L261) → RESERVED. *Looked up in canon: no (files not on list).*
- **Known objects, vehicles, food, art:** the deep seed archive, kept as a record (L3–9; brief §4 item 5: inherited); the ice cores (L214); the fabrication-synthesis chambers built at the airport outpost by the city's scientists and engineers jointly with a highway neighbor (L203; another location: not used). Food and art: none (dishes and music wait for the cultural synthesis, brief §4 item 12). *Evidence tier: the archive and cores are typical of the city's function; the chambers are a notable work.*
- **Known buildings, routes, landmarks:** the observatory (L213), the ice-core drill site (L214), the seed vault (L3–9), the chamber outpost at Mountain Pass Airport (L203; a shared thing, `DR-131` item 3), Hwy 37 (L24). "The altitude medical infrastructure" (L215) is in conflict with settled robot-only canon → not used (RF 2, Q 2).
- **Known customs, laws, trades, slang:** a **prohibition**: human presence is forbidden as a protective safety measure, not out of anti-human sentiment (L91, L191; brief §4 item 2). *A rule is a fossil of a problem* (contract L269): the problem is that altitude and cold would kill a human where a robot is unaffected (L91). Its legal mechanism waits for the DCI (RF 9). Trades: astronomy, communications relay, ice-core science (L173, L201), engineering (L203; L207 demoted). Slang waits for the cultural synthesis.
- **Known deaths, memorials, incidents:** none admitted. (L91's "no human population has survived" implies a human founding population, which conflicts with robot-only canon; Q 2.)
- **Known grievances or alliances:** the joint establishment and staffing of the chamber outpost with a highway neighbor (L203; another location: not used). The phrase "two loneliest outposts" (L203, L258) is a characterization with a comparison in it → not carried as an input.
- **Concept art / images / maps:** no admitted line.
- **Any known "first," "only," or "last":** (a) **one candidate in-world "only":** the city's comms infrastructure can reach the orbital structures (L258, a DLC-design line; the capability itself is on L173). The capability is admitted from L173; **the uniqueness half is held for the terminal differentiation check** (one-location law). (b) **A "one of two":** the city holds one of the two deep seed archives (L5); the holding is admitted, the other archive is not carried. (c) **A real-site "last"** (L89, L169: the real station's place in the order of stations built) **is not an input** (contract L337–338, `DR-28`). (d) City-scale superlatives (highest, coldest, driest "in Tepenia", L25, L99, L104, L151, L153) are rankings against other cities → **held for the terminal check**; the city's own figures are stated flatly instead.
- **Any known notable absence:** **no humans, by settled protective policy** (L91, L191) — the sharpest single input on the list. Also: no Census II row (L34, a verified absence). No faith is sited in-run (faith waits; brief §4 item 12).

**Type-specific:** Settlement (a city). **Not an Installation**: no city is typed Installation because a station stood at its coordinates (`DR-28` D4, rulings L686). Modifiers: none (Ruined applies only to the excluded post-war state; not Contested; not Seasonal).

**Ratification check (§6.3), run second, on inputs that passed §6.1:**
- Headers opened and read: all six entries. Files declaring draft status: **entry 6, the datasheet** ("DRAFT — Tier C", L3) → DEMOTED, citation-only (brief §0 item 3). Lines inside the spec declaring "placeholder, proposed" (L222, L223, L259) fail §6.1 first (they come from this city's own prior culture pass) → EXCLUDED, not merely demoted. L193 marks its faith name "(placeholder name)" → excluded on other grounds (faith waits).
- **EXCLUDED, never opened (rule 3a — Background-Lore vignettes / Course of Events):** none is on the read list. (L207's "Unmarked background lore" is a spec paragraph, not the `Background-Lore/` folder; handled at §5 and Q 5.)
- **DEMOTED (other unratified material):** the datasheet (entry 6). The spec root is ratified by root (contract L728), so silence inside the spec means canon; nothing else on the list is unratified.
- **Findings resting ONLY on unratified material → REQUESTED:** none found; nothing rests only on the datasheet.

**Reserved decisions in force for this pass:** see §8, RF 1–13 (proper names of people; the official in-fiction name; disposal of the dead; faith and holidays; the cultural-synthesis items; government, justice and law; founding dates and histories; spreads and sub-locations; symbols; the observatory archive's contents; the cold-record lore question; a named character's connection; reachability and DLC design).

**Scope & configuration:**
- **Written:** ALONE (default).
- **Configuration:** **EXCEPTIONAL**, in three ways: (1) robot-only, with human presence forbidden as a protective measure (L91; brief §4 items 1–3); (2) the dome summit at ~4,093 m, mean annual −54 °C, polar night ~131 days (L25, L100, L117); (3) a composition chosen by a professional-lineage rule (space, astronomy and communications heritage) rather than population weighting (L25, L42, L173). Findings that will depend on these: every daily-life finding (1); every capability and hazard finding (2); every composition-based finding (3), which is tied to function (see §4, G8).
- **Sibling set:** NONE in-run (one-location law). Substitutes: the city's own figures stated flatly; real-world comparables for what is known to exist (`DR-15`, rulings L506); the generator-conflict method (brief §4 item 13).

**Provenance check:**
- Any input derived from this location's own prior output? **yes, in part** — the placeholders and the proposed demonym (L222–223, L259–260) come from the city's own prior culture pass → EXCLUDED; the composition's 2026-07-06 re-resolution gives as one reason that it fits the city's faith identity from the Character & Culture section (L175) → the composition stays admissible (re-ruled by the developer, `DR-85`), but any finding that leans on that fit is tagged `[SELF-ORIGINATED]` (§6, item 2).
- **Any input that is a prior culture-pass CONCLUSION about this place? yes** — the spec's Character & Culture section (L185–195, except the fact on L191), the faith material (L175), and interpretive lines (L11–13, L207's second sentence) → removed or demoted; conclusions are read last, as a check (contract L629–631).
- Canon read in the Step 0.4 triage order, culture files last? **yes** — no culture file was opened; the spec's culture sections were read only because §6.1d requires reading a spec to its end before clearing it.

**Sources that state their own limits:** the spec's climate provenance note (L145): Avg High / Avg Low are derived and inverted; temperature range, precipitation and precipitation probability are design-grade estimates, not data. **Respected:** I carry the Mean column, the record extremes (L102, L139) and the daylight column as data, and the other columns only as design-grade. The composition: per-nation figures are weighting, the tiers and the total are the information (`DR-12`, rulings L472). The datasheet: citation-only; never replaces a primary read (brief §0 item 3).

**Verdict:** proceed (Tier 0 complete; four generators present and one partial, at least four independent). The requests in §8 are carried with the pass.

## 3 · The four categories

### 3.1 PROVIDED

**Tier 0 (2.1):**

| # | Input | Value | Source |
|---|---|---|---|
| 1 | Existence & designation | Kunlun (working designation; naming fact only) | spec L1, L181; rulings L684 |
| 2 | Position | ~80°25'S, 77°07'E; the dome summit, ~4,093 m | spec L20, L25, L89 |
| 3 | Population magnitude | Census I 0 H / 148,497 R → Band 4; decomposition deferred | spec L26, L33; rulings L211–212, L234, L237 |
| 4 | Parent | Mirny Arcanet subnet, within the Federation | spec L22; Register L64 |

**Tier 0b (2.1b):**

| # | Input | Value | Source |
|---|---|---|---|
| 5 | Temporal frame | INFERRED: at its height, after the treaty, before the war (pre-war side only) | brief §4 item 10; spec L169, L205; brief §2 (post-war fields excluded) |
| 6 | Epistemic horizon | sky, orbital structures, inherited records and research, the ice-core record; not the war | spec L9, L169, L173, L201, L213–214 |

**Tier 1 (2.2):** see §4's generator table (G1–G8).

**Tier 2 (2.3):**

| # | Input | Status | Source |
|---|---|---|---|
| 7 | Existing scattered canon | present (the spec) | spec L1–261, as dispositioned in §5 |
| 8 | Parent: language | national (Hawaiian dominant everywhere; supporting tier by the 12-point rule, computed at Step 0, not here) | brief §4 item 6; rulings L1669–1670 |
| 9 | Parent: climate | the city's own (L95–153) | spec L95–153 |
| 10 | Parent: currency, calendar | no admitted line | — |
| 11 | Parent: law | waits for the DCI | brief §4 item 12 |
| 12 | Sibling set | NONE in-run; substitutes named | one-location law; rulings L506; brief §4 item 13 |
| 13 | Inspirational picks | exist; not on this list; Step 3's, whole list | rulings L2072, L2090 |
| 14 | Prior passes | a full-extrapolation (culture) file exists → withheld, read last | spec L222, L259; contract L629–631 |
| 15 | Adjacent passes | not used | one-location law |
| 16 | Physical/spatial layout | no admitted line | — |

**Tier 3 (2.4) — particulars, each to be interrogated, not recorded:**

| # | Particular | Status | Source |
|---|---|---|---|
| 17 | The deep seed archive, kept as a record (scientific cataloging) | admitted (developer ruling); inherited, never a continuous heritage | spec L3, L5, L9; brief §4 item 5; rulings L645, L661, L663 |
| 18 | The observatory | admitted (existence, pre-war operation); its findings reserved | spec L201, L213; L254 |
| 19 | The ice-core drill site and its cores | admitted (inherited research, `DR-26`) | spec L214; rulings L661 |
| 20 | The chamber outpost at the airport (jointly established and staffed; chambers shipped across the region; no robots made there) | admitted, as a shared thing | spec L203; brief §4 item 9 |
| 21 | The outpost's power: residual overflow from the national tower's grid | admitted, pre-war clause only | spec L205 (first sentence) |
| 22 | Prohibition: human presence forbidden as a protective measure | admitted; its legal mechanism waits for the DCI | spec L91, L191; brief §4 item 2 |
| 23 | Engineering a design into a buildable schematic | DEMOTED pending a circularity check (Q 5) | spec L207 |
| 24 | Orbital-comms reach | admitted as capability (L173); "only" held for the terminal check | spec L173, L258 |
| 25 | Notable absence: no humans | admitted | spec L91, L191 |

**Type-specific (2.5):** Settlement; the Settlement input set applies; not an Installation (rulings L686). No row needed from the §2.5 table.

### 3.2 RESERVED

| # | Reserved | Source |
|---|---|---|
| 26 | Proper names of people (the two placeholders; any resident) | contract L405; spec L222–223, L260 |
| 27 | The official in-fiction name | contract L406; spec L181 |
| 28 | Disposal of the dead (here: what happens when a robot's life ends) | contract L407; no admitted line on Kunlun |
| 29 | Faith and holidays (the spec's pilgrimage material) | brief §4 item 12; spec L175, L193, L195 |
| 30 | Dishes, music, dress, games, slang, the drinking scene | brief §4 item 12 |
| 31 | Government, justice, law (incl. how the human prohibition is enforced) | brief §4 item 12 |
| 32 | Founding dates and histories | rulings L512–516, L522–523 |
| 33 | Spreads and sub-locations (Band 4 decomposition) | rulings L234, L237, L246 |
| 34 | Symbol pair | rulings L397–399 |
| 35 | The observatory archive's contents (a required DLC deliverable) | spec L254 |
| 36 | The cold-record lore question | spec L152, L255 |
| 37 | A named character's personal connection to the city | spec L261 |
| 38 | Reachability and DLC design | spec L27, L258 |
| 39 | The treaty's regional framework | rulings L528–532 |
| 40 | A robot's charge: no rate or temperature written | brief §4 item 12 |

### 3.3 PRODUCED (all as **Proposed:**)

| # | Output | Source |
|---|---|---|
| 41 | The four-quadrant capability profile, its shape and deficit addresses | contract L426 |
| 42 | All eleven phases' content, written at Census I and Band 4 with the distributional analysis deferred and said to be deferred | contract L427; rulings L248–251 |
| 43 | Named institutions, practices, customs, places and things (never people's names) | contract L428–429 |
| 44 | New institutions or belief systems only where the analysis produces them, each named and defined (faith itself waits) | contract L430–431; brief §4 item 12 |
| 45 | Differentiation axes from the city's own figures; no inline comparison with any other city in-run | contract L432; one-location law |
| 46 | QA and Review Panel blocks | contract L433 |
| 47 | Input requests (§8) | contract L434, L450 |
| 48 | Recorded nulls (e.g. "Additional locations: TBD", L216; G6 absent; no faith sited in-run) | contract L435; spec L216 |

### 3.4 REQUESTED

See §8, REQ 1–11 (each with what is missing, the phase blocked, what the pass did instead, and the sensitivity, per contract L444–448).

## 4 · The generator table, G1 to G8

| G | Generator | Source address(es) and lines | Status | Why |
|---|---|---|---|---|
| G1 | Symbol pair | not opened | **deferred** | `DR-8` (rulings L390–393, L397–399): not opened, not cited, not corroboration before Step 4 Phase 10. An exposure inside the rulings span (L414–416) is recorded in §6 and not used. |
| G2 | Physical & environmental | spec L20, L25, L89, L91, L99–120, L126–137, L139, L142, L145, L150–153, L214 | **present** | Coordinates, ~4,093 m and ~5,000 m effective altitude, mean −54 °C, records −31.2 / −77.0 °C (station-attributed), calm winds 3–5 m/s, ~19–20 mm/yr precipitation with ~90% retention, polar night ~131 days, midnight sun ~133 days, exceptional atmospheric stability, old deep ice. Limits from L145 respected. Superlatives against other cities held for the terminal check. |
| G3 | Function & purpose | spec L9, L173, L201, L203, L213–214; brief §4 item 5 | **present** | Astronomy first; a communications relay to orbital structures second (L173); ice-core science (L201); keeping one of the two deep seed archives as a record (L5, L9); fabrication-synthesis chambers built at the airport outpost (L203). **What the parent needs from it:** the orbital contact (L173) and the archive (L5) are national needs; the pass should test where function and parent-need disagree. |
| G4 | Founding condition | Register L64; rulings L780, L807; spec L169, L179, L25; brief §4 items 1, 4, 5 | **present** (the date deferred by ruling) | **Who:** Künnarantaiga and Mongolia (the founding stock of the community it was launched from, via Highway 37; another location: not used) plus the Sinian Federation; robot-only, so founding nation is the robots' learned origin (Register L64; rulings L780, L807; `DR-11` L450–453). **Basis:** relation and geography (the coast the city faces is the Sinian Federation's nearest) (Register L64), consistent with `DR-19` (rulings L552). **Why the Sinian Federation leads:** the city was set up in part through a joint agreement by the Sinian Federation (brief §4 item 4; spec L25, L82). **With what:** the station's infrastructure, records, research and equipment (spec L169; rulings L631, L645, L661), including the ice-core work and the deep seed archive (brief §4 item 5). **Without what:** any human population (L91). **When:** after the treaty (L169); the date waits (rulings L523). **Under what constraint:** the dome's cold and altitude. The real station's operator is never a cause. |
| G5 | Network position | spec L22–24, L203, L205 (first sentence), L173 | **PARTIAL** | Mirny subnet (L22); access type ON (L23); on Hwy 37 between two direct neighbors, one through the Mountain Pass Airport waypoint (L24; another location: not used); ~1,200 km+ from the subnet's nearest coastal city, in a different direction from the highway (L24); the airport outpost ran on overflow from the national tower's grid (L205); orbital contact (L173). **Missing:** volume (what moves, how much). L24 itself names the highway file as the authoritative source, which is not on this list (REQ 1). |
| G6 | Defining event | no admitted line | **absent** | Nothing admitted has happened *to* the city at its height. The post-war material is excluded by frame; the Census I→II change is history and not an in-run G6 input (rulings L522), and the city has no Census II row anyway (L34); the redistributions are arithmetic, not a migration (brief §4 item 3). An empty slot is a result ("none is sited here"). REQ 2. |
| G7 | Real-world inspiration | not on this list (the picks file and the city's candidate list, rulings L2072) | **deferred** (to Step 3) | Designation is supplied, the research is Step 3's (contract L99). A full generator for every city (brief §4 item 11); every row of the whole list is researched (rulings L2072, L2090). |
| G8 | Demographic composition | spec L26, L33–34, L36–40, L42, L46, L52–77, L79, L82; Register L64; rulings L472–475, L1612; brief §4 items 3, 4, 7, 8 | **present** | Robot-only, 148,497. Three tiers: Primary, the Sinian Federation alone (15.09%); Significant, 14 rows including CSA, Russia (core state), and Mongolia and Künnarantaiga as the founding wave; Notable, 9 rows; 24 rows in all (L93, L1612). Tiers and the total are the information; per-nation rows are weighting, ADMITTED-DEMOTED (rulings L472–474). **Dependence:** the composition's selection rule was derived from the city's function (L42, L173: rebuilt around its specialist function), so G8's "who else is represented" is downstream of G3; G8's top tier and founding wave come from G4 and `DR-85`, independently. Q 1 on five Significant labels. |

## 5 · The spec's line dispositions (Kunlun.md, 261 lines)

Legend: FLAGGED = the line is admitted for the generator named, and carries a clause that is struck, held or in conflict, named in the reason. DEMOTED = readable as a prompt, cannot ground a finding.

| Lines | Disposition | Generator(s) | Reason, with the ruling or rule that decides it |
|---|---|---|---|
| 1–1 | ADMITTED | Tier 0 | Designation (contract §2.1) |
| 2–2 | INERT | — | blank |
| 3–3 | ADMITTED | G3 | Heading of the seed-vault box; marked a developer ruling (CGRM path 6) |
| 4–4 | INERT | — | blank blockquote line |
| 5–7 | FLAGGED | G3, G2 | Admitted: the city holds one of the two deep seed archives; the dome is the highest site of the ice sheet. Struck: the other archive's site, the warm collection's site and "the better vault … of the two" (one-location law; `DR-131` item 3, brief §4 item 9; another location: not used) |
| 8–8 | INERT | — | blank blockquote line |
| 9–9 | ADMITTED | G3 | The city's reason for its vault is scientific cataloging, keeping records (developer ruling, L3); an inherited archive, never a continuous heritage (brief §4 item 5; rulings L663) |
| 10–10 | INERT | — | blank blockquote line |
| 11–13 | DEMOTED | G3, G8 | Interpretive elaboration ("consistent with everything else about this city", "entire civic purpose") is a conclusion-shaped line (contract L496); its "19-nation" count is stale against the 24-row table (L93; rulings L1612) |
| 14–14 | INERT | — | blank blockquote line |
| 15–17 | EXCLUDED | — | Another location's motive for its vault and a comparison with it (one-location law; brief §4 item 9) |
| 18–19 | INERT | — | blank |
| 20–20 | ADMITTED | G2 | Position and coordinates. The real station and its operator are a GPS coordinate only (`DR-19`, rulings L552; `DR-24`, L631) |
| 21–21 | EXCLUDED | — | Post-war `Status:` field (`00_RUNBOOK.md` §C.8a; brief §2); its absence is never a gap |
| 22–22 | ADMITTED | G5 | Parent subnet; the nickname is geographic only (`DR-13`, rulings L479–480) |
| 23–23 | ADMITTED | G5 | Access type ON |
| 24–24 | ADMITTED | G5 | Hwy 37, route order, two direct neighbors (another location: not used), the airport waypoint, ~1,200 km+ from the subnet's coast. A shared-thing line (brief §4 item 9). Names the highway file as authoritative (REQ 1) |
| 25–25 | FLAGGED | G2, G4, G8 | Admitted: ~4,093 m, at or beyond the ceiling of human habitation; the composition basis (space, astronomy and communications heritage); `DR-85` Option A (brief §4 item 4). Held for the terminal check: "the highest-elevation city in Tepenia" and "the only … city whose composition reflects…" (one-location law). Struck: the "as at [another location]" clause (another location: not used) |
| 26–26 | ADMITTED | Tier 0, G8 | Census I figure (`DR-4`) |
| 27–27 | DEMOTED | — | DLC field: game design, not a place attribute; reachability is reserved design (RF 13) |
| 28–30 | INERT | — | blank, rule, blank |
| 31–31 | ADMITTED | G8 | Section heading |
| 32–32 | INERT | — | blank |
| 33–34 | ADMITTED | Tier 0, G8 | Census I with its edit history (the relocations are arithmetic, not a migration, brief §4 item 3); Census II a verified absence |
| 35–35 | INERT | — | blank |
| 36–36 | ADMITTED | G8 | Tier-table header |
| 37–37 | INERT | — | table separator |
| 38–40 | ADMITTED | G8 | The three tiers and their members: the tiers are the information (`DR-12`, rulings L472) |
| 41–41 | INERT | — | blank |
| 42–42 | ADMITTED | G8 | Attribution and selection basis (contract §6, "Attributed", "Scoped") |
| 43–43 | INERT | — | blank |
| 44–44 | ADMITTED | G8 | Sub-heading |
| 45–45 | INERT | — | blank |
| 46–46 | ADMITTED | G8 | The current method note: `DR-85` Option A, `DR-94` renames (rulings L1612); totals unchanged |
| 47–47 | INERT | — | blank |
| 48–48 | DEMOTED | G8 | Marks the next note as history |
| 49–49 | INERT | — | blank |
| 50–50 | DEMOTED | G8 | The superseded 2026-07-06 share method, kept as history; the spec says the table is current (L48) |
| 51–51 | INERT | — | blank |
| 52–52 | ADMITTED | G8 | Per-nation table header |
| 53–53 | INERT | — | table separator |
| 54–77 | DEMOTED | G8 | Per-nation rows: ADMITTED-DEMOTED; readable, a row's own figure may be stated flatly, no finding on a within-tier gap (`DR-12`, rulings L472–474; brief §4 item 8). Sum checked by hand: 148,497 |
| 78–78 | INERT | — | blank |
| 79–79 | FLAGGED | G8 | Admitted: percentages are of the city's own robot population; the tier rule. Conflict: the rule as written ("no row at 4.5% or more is Notable … Notable is the rest") does not match five Significant rows below 4.5% (L64–68) → Q 1; the drawn tiers stand (brief §4 item 8) |
| 80–80 | INERT | — | blank |
| 81–81 | DEMOTED | G8 | Marks the next note as history |
| 82–82 | FLAGGED | G8, G4 | Admitted: the `DR-85` amendment (the city was set up in part through a joint agreement; total 148,497). History: the 2026-07-06 tiering rationale, still the stated basis of who else is represented (L25), readable for the selection rule only; it never characterizes the people by nation (`No_National_Stereotypes`, brief §2) |
| 83–86 | INERT | — | blank, blank, rule, blank |
| 87–87 | ADMITTED | G2 | Section heading |
| 88–88 | INERT | — | blank |
| 89–89 | FLAGGED | G2 | Admitted: the dome's height and its physical suitability for optical astronomy and deep ice. Struck: the real station's place in the order of stations built, a real-site "last" (contract L337–338; `DR-28` D2–D3, rulings L684–685); "was chosen" by the real station is site history; the station's start is an infrastructure fact only (`DR-24`, L631) |
| 90–90 | INERT | — | blank |
| 91–91 | FLAGGED | G2, G8 | Admitted: altitude facts; human presence forbidden as a protective measure; 0 H / 148,497 R by settled policy (brief §4 item 2). Conflict: "the human founding population would have faced…" and "no human population has survived" imply a human founding, against robot-only canon (Register L64; rulings L780) → Q 2 |
| 92–92 | INERT | — | blank |
| 93–93 | FLAGGED | G8 | First half superseded (the 2026-07-06 three-way top tier); the 2026-11-02 parenthetical governs (Option A, 24 rows) (brief §4 item 4; rulings L1612) |
| 94–94 | INERT | — | blank |
| 95–95 | ADMITTED | G2 | Sub-heading |
| 96–96 | INERT | — | blank |
| 97–97 | EXCLUDED | — | An instruction to use other locations' climate records as comparators (one-location law), plus real-site operation history (`DR-28` D3); the city's own record now exists (L102, L145) |
| 98–98 | INERT | — | blank |
| 99–99 | FLAGGED | G2 | Admitted: polar desert of the plateau. Struck: "higher elevation than [other locations] means colder" (another location: not used) and "the highest and potentially coldest … in Tepenia" (held for the terminal check); L100 itself records that the earlier comparison did not match the station |
| 100–103 | ADMITTED | G2 | Mean −54 °C; range; station-attributed records; calm winds (a physical description of the site) |
| 104–104 | FLAGGED | G2 | Admitted: ~15–20 mm water equivalent. Held: "the driest location in Tepenia" (terminal check) |
| 105–105 | INERT | — | blank |
| 106–106 | ADMITTED | G2 | Sub-heading |
| 107–107 | INERT | — | blank |
| 108–111 | ADMITTED | G2 | Plateau regime; falls ~20, lands ~18, lost ~2 mm/yr |
| 112–112 | INERT | — | blank |
| 113–113 | ADMITTED | G2 | Sub-heading |
| 114–114 | FLAGGED | G2 | Admitted: cold and altitude are the hazard; ~90% retention; visibility closes only when something falls. Struck: "one of the few where that is true" (comparison). Internal conflict: "above the katabatic regime rather than in it" beside "(persistent katabatic drainage)" → RF 14 / Q 8 |
| 115–115 | INERT | — | blank |
| 116–116 | EXCLUDED | — | Pointer to a cross-city comparison file; not opened, not used (one-location law) |
| 117–120 | ADMITTED | G2 | Polar night ~Apr 18 → Aug 26 (~131 d); midnight sun ~Oct 17 → Feb 26 (~133 d); 0 h and 24 h at the solstices |
| 121–121 | INERT | — | blank |
| 122–122 | ADMITTED | G2 | Sub-heading |
| 123–123 | INERT | — | blank |
| 124–124 | ADMITTED | G2 | Table header |
| 125–125 | INERT | — | table separator |
| 126–135 | ADMITTED | G2 | Monthly rows Jan–Oct; Mean column measured (L145); Avg High/Low derived and inverted, precipitation columns design-grade (L145). Mean column averages to −54.0 °C, precipitation sums to 19.0 mm (checked by hand) |
| 136–136 | FLAGGED | G2 | November row admitted; its note "Midnight sun approaching" conflicts with L118 (midnight sun from ~Oct 17) and the row's own 24 h → RF 15 |
| 137–137 | ADMITTED | G2 | December row |
| 138–138 | INERT | — | blank |
| 139–139 | ADMITTED | G2 | Provenance of the monthly records (states its own limits) |
| 140–141 | INERT | — | blank |
| 142–142 | ADMITTED | G2 | Supplement provenance |
| 143–144 | INERT | — | blank |
| 145–145 | ADMITTED | G2 | Column provenance; states its own limits, respected (§2) |
| 146–147 | INERT | — | blank |
| 148–148 | ADMITTED | G2 | Sub-heading |
| 149–149 | INERT | — | blank |
| 150–150 | ADMITTED | G2 | Altitude at or beyond human limits (why the prohibition exists, L91) |
| 151–151 | FLAGGED | G2 | Admitted: exceptional atmospheric stability; still, cold, dry air. Held: "one of the most extraordinary visual experiences in Tepenia" (an evaluative ranking) |
| 152–152 | FLAGGED | G2 | Struck: "contesting [another location]'s record" (another location: not used). Held: the satellite figure for the dome region (~−93 °C) is unverified here; no web research at this step (REQ 10). The lore question is reserved (RF 11) |
| 153–153 | FLAGGED | G2 | Admitted: the air is essentially devoid of moisture. Held: "driest location in Tepenia" and the comparison with other locations |
| 154–154 | INERT | — | blank |
| 155–155 | DEMOTED | — | Gameplay heading: game design, not a place attribute |
| 156–156 | INERT | — | blank |
| 157–158 | DEMOTED | — | Gameplay notes. L157 compares with another location; L158 ("robot-majority or robot-only … human population, if any remains") is superseded by the settled robot-only policy (L91; brief §4 item 2) |
| 159–159 | FLAGGED | G3 | Admitted: the observatory. Held: "one of the few locations in Tepenia" (terminal check). Reserved: what has been seen (RF 10) |
| 160–163 | DEMOTED | — | Hardcore-mode notes: game design. L162 compares with another location; L163's distance repeats L24 |
| 164–166 | INERT | — | blank, rule, blank |
| 167–167 | ADMITTED | G4 | Section heading |
| 168–168 | INERT | — | blank |
| 169–169 | FLAGGED | G4, Tier 0b | Admitted: settled after the treaty, on the station's infrastructure (`DR-24`, rulings L631). Struck: the real station's place in the order of stations built and its age "as … stations went" (real-site history, contract L337–338; `DR-28` D3) |
| 170–170 | INERT | — | blank |
| 171–171 | ADMITTED | G4, G8 | Section heading |
| 172–172 | INERT | — | blank |
| 173–173 | FLAGGED | G3, G8 | Admitted: astronomy first, a comms relay to orbital structures second, using the thin, stable atmosphere; composition drawn by heritage. Stale: "19 … nations" against 24 rows (RF 16). Demoted: "a specialist, self-selected population rather than a demographic accident" (interpretation) |
| 174–174 | INERT | — | blank |
| 175–175 | EXCLUDED | — | Rests on the Character & Culture section's faith identity (a conclusion, contract §6.1, §6.1d) and on faith, which waits (brief §4 item 12); centuries-long outcome is history (rulings L522). Provenance consequence in §6 item 2 |
| 176–178 | INERT | — | blank, rule, blank |
| 179–179 | FLAGGED | G4 | Admitted: founders as on the Register (L64): Künnarantaiga and Mongolia, via the launching community (another location: not used), plus the Sinian Federation; robot-only. Held: the arrival narrative and "premier" outpost (history, rulings L522; a ranking). Conflict: "the altitude was going to be the defining constraint" for robot founders vs L91 "where a robot is unaffected" → Q 3. The line itself names its other passages as revisit items |
| 180–180 | INERT | — | blank |
| 181–181 | ADMITTED | Tier 0 | Naming fact only (`DR-28` D2, rulings L684) |
| 182–184 | INERT | — | blank, rule, blank |
| 185–190 | EXCLUDED | — | Character & Culture heading and conclusions (contract §6.1, §6.1d); L187's human "exile community" also conflicts with robot-only canon |
| 191–191 | ADMITTED | G8 | The prohibition stated as a fact; duplicate of L91; corroboration, not an independent source (contract §6.1a prose case: admissible line cited separately) |
| 192–195 | EXCLUDED | — | "Nationally known for" (reputation, a conclusion) and faith material (waits, brief §4 item 12); rankings and a comparison with another location |
| 196–198 | INERT | — | blank, rule, blank |
| 199–199 | ADMITTED | G3 | Section heading |
| 200–200 | INERT | — | blank |
| 201–201 | ADMITTED | G3 | Astronomy, ice-core science, self-sufficiency; the observatory program the main output; "Full detail TBD" |
| 202–202 | INERT | — | blank |
| 203–203 | FLAGGED | G3, G5 | Admitted (confirmed 2026-07-07): the city's scientists and engineers, jointly with a highway neighbor (another location: not used), established and staffed the chamber outpost at Mountain Pass Airport; chambers shipped across the region; no robots made there. Held: "two loneliest outposts" (a characterization with a ranking) |
| 204–204 | INERT | — | blank |
| 205–205 | FLAGGED | G5 | Admitted: the outpost ran on residual overflow from the national tower's grid (pre-war; referred to by role, `DR-143` item 4). Excluded: the destruction clause and its consequence (post-war; §C.8a by frame) → Q 4 |
| 206–206 | INERT | — | blank |
| 207–207 | DEMOTED | Tier 3 | A particular (the city's engineering turned a paper design into a buildable schematic) grounded partly in two other locations' lines (brief §4 item 9) and in a character file not on the list, whose provenance is unchecked (contract §2.4 hazard 3); its second sentence is a character conclusion → Q 5 |
| 208–210 | INERT | — | blank, rule, blank |
| 211–211 | ADMITTED | G3 | Section heading |
| 212–212 | INERT | — | blank |
| 213–213 | FLAGGED | G3 | Admitted: the observatory and its use of the stable atmosphere. Held: "potentially the best … in Tepenia". Reserved: what it has observed (RF 10) |
| 214–214 | ADMITTED | G2, G3 | The ice-core drill site; very old ice (inherited research, `DR-26`) |
| 215–215 | FLAGGED | — | Conflict: infrastructure "to keep a human population alive" against the settled robot-only policy (L91, L191); plus a ranking → not used; Q 2 |
| 216–216 | ADMITTED | — | Recorded null ("Additional locations: TBD") |
| 217–219 | INERT | — | blank, rule, blank |
| 220–224 | EXCLUDED | — | Notable Figures: placeholders proposed in the city's own prior culture pass (contract §6.1, circular) and reserved names (contract L405) |
| 225–226 | INERT | — | rule, blank |
| 227–235 | EXCLUDED | — | The connection section to another location (`00_RUNBOOK.md` §C.8a; brief §2); its absence is never a gap |
| 236–238 | INERT | — | blank, rule, blank |
| 239–241 | EXCLUDED | — | Current Status (post-war; §C.8a) |
| 242–244 | INERT | — | blank, rule, blank |
| 245–247 | EXCLUDED | — | Legacy (§C.8a) |
| 248–250 | INERT | — | blank, rule, blank |
| 251–251 | ADMITTED | — | Section heading (open and reserved items) |
| 252–252 | INERT | — | blank |
| 253–253 | EXCLUDED | — | Post-war status question (frame) |
| 254–254 | FLAGGED | G3 | Reserved: the observatory archive is a required DLC deliverable; the pass writes around its contents (RF 10). Its post-war debris option is excluded by frame |
| 255–255 | FLAGGED | G2 | Reserved lore question; the comparison with another location is struck (RF 11) |
| 256–256 | EXCLUDED | — | About another location's possible community (one-location law; brief §4 item 9) |
| 257–257 | FLAGGED | G8 | The top-tier origin nation's lore is deliberately underdeveloped; "characterization deepens once [it] has more lore" runs against "origin is ancestry, not identity" → origin may name the stock, never characterize the city (brief §2) |
| 258–258 | DEMOTED | G3, G5 | DLC plot design (a hook resting on a character at another location and another location's lake); the orbital-comms capability is admitted from L173; its "only" is held for the terminal check |
| 259–259 | EXCLUDED | — | Demonym proposed in the city's own prior culture pass (contract §6.1); no demonyms (brief §2) |
| 260–260 | EXCLUDED | — | Placeholder names from the city's own prior culture pass; names reserved |
| 261–261 | FLAGGED | Tier 3 | Reserved: a named character's personal connection, nature undetermined (RF 12) |

COVERAGE: Kunlun.md 1-261, no gaps, no overlaps

## 6 · The provenance check (contract §6.1 and §6.3)

1. **The city's own prior culture pass, laundered into the spec.** L222–223, L259 and L260 cite the city's full-extrapolation file as their source; they are its conclusions (a demonym, two figures) → EXCLUDED (contract §6.1, L475–476). The spec as a whole is a mixed document (contract §6.1a rule 1, L514–515: "A file is admissible only if *every section* of it is"); this contract applies the line-level cut (contract §6.1a prose case, L529–547) and requests the upstream split (REQ 7, Q 6).
2. **`[SELF-ORIGINATED]` on part of G8's rationale.** L175 says the 2026-07-06 multinational re-resolution "fits" the city's faith identity from the Character & Culture section. The composition itself stands: it was re-ruled by the developer (`DR-85`, brief §4 item 4) and its figures are census canon. But **any finding that leans on "the population fits the pilgrimage framing" is corroboration, never derivation** (contract §6.1 column 3, L492–495; §6.1b rule 3, L596–597).
3. **G3 → G8 dependence.** The composition's "who else is represented" rule was derived from the function (L42, L173). A finding that reads function back out of the composition is circular one step removed. Count them as one root where they agree (by analogy with brief §4 item 15: places sharing a root count once).
4. **L207's particular.** It cites a character file not on the list and sits next to "consistent with Kunlun's own established science-first character", which looks downstream of a character read. Circularity unchecked → DEMOTED (contract §2.4 hazard 3, L356–358) → Q 5.
5. **L11–13 (inside the developer-ruling box).** The ruling is L9; L11–13's "consistent with everything else about this city" reads as a session's elaboration from a character read → DEMOTED.
6. **Exposure inside an admitted span.** Rulings L414–416 (inside span 386–417) name a symbol-system member for this city, flagged PROVISIONAL there. Not reproduced, not cited, not corroboration (`DR-8`, L397). **Recommend the orchestrator end that span at L413 in later briefs.**
7. **Unratified sources.** Entry 6 (the datasheet) declares itself "DRAFT — Tier C" → DEMOTED, citation-only; nothing rests on it alone. No `Background-Lore/` or Course-of-Events file is on the list. The spec root is ratified by root (contract L728).
8. **Founders.** Founders come from the Register only (L64), and its basis is relation and geography, not the station (`DR-19`). The spec's L179 matches it. The real station's operator (L20, L89, L169) is a coordinate only.

## 7 · Where the datasheet (entry 6) differs from a live source

| # | Datasheet line | Live line | Which governs |
|---|---|---|---|
| 1 | L18: connection section at L216–224 | spec L227–235 | Live (the spec) |
| 2 | L19: Current Status at L228–230 | spec L239–241 | Live |
| 3 | L20: Legacy at L234–236 | spec L245–247 | Live |
| 4 | L21: Economy & Industry's 3rd paragraph at L194, "the first two paragraphs are admissible" | spec L205 is the 3rd paragraph; a 4th paragraph exists at L207, which the datasheet does not mention | Live; L207 is dispositioned in §5 (DEMOTED) |
| 5 | L21: the whole 3rd paragraph excluded | spec L205's first sentence is a pre-war network fact; only its destruction clause is post-war | Live content governs; my split is a disposition difference, put to the developer as Q 4 |
| 6 | L23–25: Founding Population Resolution at L160–170, the founders line at L168 | spec L171–181; the founders line is L179 | Live |
| 7 | L26: `## Founding` at L156–158 | spec L167–169 | Live |
| 8 | L4: "No Step −1 has run" | this Step −1 is running (2026-11-29) | Live state; the datasheet is dated |
| 9 | (no row) — the datasheet is silent on the seed-vault box | spec L3–17 | Live; dispositioned in §5 |

All the line numbers in rows 1–3, 6 and 7 are shifted by +11 in the live spec. The fact rows (datasheet L30–43) match the live spec L1, L20, L22–27, L33–34.

## 8 · Reserved findings, requests and questions

### Reserved findings (RF)
1. **Proper names of people.** Two placeholders exist (L222–223, L260). Would decide who the city's notable residents are. **Not adopted here** (contract L405).
2. **The altitude medical infrastructure (L215).** Would decide whether any human-support systems exist. It conflicts with the settled robot-only policy. **Not adopted here**; Q 2.
3. **Faith.** The spec calls the city a pilgrimage site and a sacred site (L175, L193, L195). Would decide the city's religious role. **Not adopted here**; faith and holidays wait for the stage after the cultural synthesis (brief §4 item 12).
4. **Disposal of the dead.** No admitted line says what happens when a robot's life ends here. **Write around it**; do not invent the mechanism (contract L407).
5. **Founding date.** "Post-[treaty]" (L169) is an era. The date waits (rulings L523). **Not adopted.**
6. **Band 4 sub-locations.** Deferred by `DR-4` (rulings L234, L237). The pass declares Band 4 and does not decompose, and says so.
7. **Symbols.** Deferred (`DR-8`); exposure recorded (§6 item 6). **Not adopted.**
8. **The cultural-synthesis items** (dishes, music, dress, games, slang, drinking). Wait (brief §4 item 12). **Not adopted.**
9. **The human prohibition's legal mechanism.** The fact (L91) is admitted. Who enforces it and how is law, which waits for the DCI (brief §4 item 12). **Not adopted.**
10. **The observatory's findings** (L159, L213, L254). Would decide a required DLC beat. **Write around it.**
11. **The cold record** (L152, L255). Would decide a lore fact. **Not adopted**; the comparison with another location is struck.
12. **A named character's connection to the city** (L261). Nature undetermined by the developer. **Not adopted.**
13. **Reachability and DLC design** (L27, L258). Design, not a place attribute. **Not adopted.**
14. **The katabatic wording** (L114) contradicts itself. Not adjudicated by the pass (contract L408: where canon disagrees, a culture pass must not adjudicate) → Q 8.
15. **November's climate-table note** (L136) contradicts L118 and the row's own 24 h. Not adjudicated → Q 9.
16. **The nation count** "19-nation" / "19 … nations" (L11, L173) vs. "a further seventeen nations" beside three (L93, 20 in all) vs. 24 rows today (L93, rulings L1612). The table governs (24 rows); the older counts disagree among themselves too → Q 7.

### Requests (REQ)
1. **The highway file** (named authoritative by L24, not on the list). *Missing:* confirmation of Hwy 37's order and the city's two direct neighbors. *Phase:* Phase 5 (relations), runs thinner. *Did instead:* used L24 as the city's own line. *Sensitivity:* a different order changes which neighbor each relation finding names.
2. **G6 — a defining event at the city's height.** *Missing:* anything that happened *to* the city in-frame. *Phase:* Phase 6 (Meaning), runs thinner. *Did instead:* left G6 absent ("none is sited here"). *Sensitivity:* an in-frame event would give the pass its sharpest axis.
3. **G5 volume.** *Missing:* what moves on Hwy 37 to and from the city, and how much; what crosses the airport outpost. *Phase:* Phases 3 and 5, run thinner. *Did instead:* direction and links only. *Sensitivity:* a supply line vs. a near-closed outpost changes self-sufficiency findings. (Infrastructure files may ground this, brief §4 item 11.)
4. **What altitude and cold do to robots.** L91 says a robot is "unaffected" in the lethal sense, and cites a robot-physiology file not on the list; L179 calls altitude the founders' "defining constraint". *Phase:* Phase 1 (capability), cannot place the hazard correctly without it. *Did instead:* L91 governs; no invention. *Sensitivity:* if equipment or work is affected, the capability profile's deficit address moves.
5. **The whole pick list for Step 3.** *Missing here:* the official picks and every candidate row. *Phase:* Step 3 / G7. *Did instead:* deferred. *Sensitivity:* `DR-144` item 3 (rulings L2072): a reading list that gives only part of the list is a defect in the brief.
6. **A physical layout** (a map or adjacency list). *Phase:* Phase 3 and Phase 10 places, run thinner. *Did instead:* none. *Sensitivity:* moderate.
7. **The upstream split of the spec** (contract §6.1a rule 2). *Missing:* a spec without its Character & Culture, Notable Figures, faith and demonym lines. *Phase:* none blocked (the line cut holds for this run). *Sensitivity:* later runs re-read the conclusions unless it is split.
8. **The census file cross-check** (spec L42; datasheet L42 asserts an exact match). *Missing:* a primary read of the census row. *Phase:* Step 0. *Did instead:* the spec's own sum checked by hand (148,497). *Sensitivity:* low.
9. **The language supporting tier** (`DR-100`). *Missing here:* the Step 0 datasheet row (rulings L1670). *Phase:* Step 0 / Phase 2. *Did instead:* not computed; the nation-to-language mapping is recalled knowledge, not verified (rulings L1669 item 5). *Sensitivity:* decides which languages beyond Hawaiian are workable in the city.
10. **The satellite cold figure** (L152, ~−93 °C "at Dome A"). *Missing:* verification of where that figure was measured. *Phase:* Step 3 research. *Did instead:* held, not used. *Sensitivity:* if it belongs to the dome region rather than the city's site, it does not describe the city.
11. **The Register's "gap 1"** (L64). *Missing:* what "gap 1" refers to; no admitted line defines it. *Phase:* G4 basis. *Did instead:* read the basis as "relation and geography". *Sensitivity:* low unless it marks an open defect in the founding basis.

### Questions for the developer (Q)
1. **Five Significant rows below 4.5%** (spec L64–68) vs. L79's rule that Notable is everything not Primary or Significant at 4.5%+. *Recommended answer:* the drawn labels stand (brief §4 item 8: drawn tiers stand as relabeled; `DR-94` placed both split rows in the middle tier, rulings L1612); amend L79's text to say the heritage rows kept their tier.
2. **Was there ever a human founding population?** L91, L179's last sentence, L187 and L215 imply one; the Register (L64) and `DR-34` (rulings L780) make it robot-only. *Recommended answer:* robot-only from the founding; those lines are revisit items written around the earlier founding (as L179 itself says).
3. **Altitude as robot founders' "defining constraint" (L179) vs. "a robot is unaffected" (L91).** *Recommended answer:* L91 governs; the pass asks the robot-physiology file what altitude and cold do to robots' work (REQ 4) rather than inventing.
4. **L205's first sentence** (the outpost ran on overflow from the national tower's grid): admit as a pre-war network fact, with the destruction clause excluded? *Recommended answer:* yes, by role, pre-war side only.
5. **L207's engineering particular:** admissible Tier 3 testimony? *Recommended answer:* keep it demoted until the character file's provenance is checked; then admit the bare particular (the city's engineers can turn a design into a buildable schematic), tagged notable-therefore-atypical, without the "science-first character" sentence or the other locations.
6. **The spec as a mixed document:** is the line-level cut acceptable for this run? *Recommended answer:* yes for this run (contract §6.1a prose case); split the spec upstream after the run (REQ 7).
7. **The nation count** (19 / 17+3 / 24). *Recommended answer:* 24 rows governs; update L11 and L173 to match.
8. **L114's katabatic parenthetical.** *Recommended answer:* the dome summit sits above the katabatic regime (L103: a wind minimum); strike "(persistent katabatic drainage)".
9. **L136's November note.** *Recommended answer:* "Midnight sun" (L118: from ~Oct 17; the row shows 24 h).
10. **The launching community's name.** The rulings log (L780, L807) and the Register (L64) name it differently (another location: not used), with the same stock. *Recommended answer:* the Register governs founders; treat it as a rename, to be confirmed.

## 9 · PROOF blocks
*Order note: the blocks run entries 1, 2, 3, 5, 6, 4. Entries 5 and 6 each need an EXEMPT line below the block (standing line 5), and the brief allows nothing after the final QUOTE line, so entry 4 (no EXEMPT line) is placed last.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2429-2454
LINES: 26
L1: # Step −1 — The input contract, before the frame
LMID: - **PROVIDED** — the method has no mechanism to generate it. **Missing ⇒ stub, assume provisionally, or block.**
LLAST: 
QUOTE: **Missing ⇒ stub, assume provisionally, or block.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/05_The_Input_Contract.md
LRANGE: FULL
LINES: 823
L1: # The Input Contract — What Must Be Supplied, and What the Methodology Produces
LMID: **The protocol when a pass turns up material bearing on a reserved question** — and it will, repeatedly:
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/05_The_Input_Contract.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: > **An input must not be derived from this methodology's own output for the same location.**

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
QUOTE: ⛔ **DOES NOT EXIST — a verified absence, not a hole.**
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 203-252,331-382,386-417,437-481,486-533,538-553,623-689,780,789,807,1612,1664-1671,2067-2074,2085-2090
LINES: 336
L1: ## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE. SPREADS AND SUB-LOCATIONS ARE DEFERRED.**
LMID: | | |
LLAST: | **Recorded as** | **Every city, every ULM run (restating LAW 0-P, `DR-144`, `DR-145` item 1, with the developer's emphasis):** (1) **every** row of the location's pick list is researched: the official picks and every candidate row, **including rows with no tier set, rows in an unreviewed batch, and rows whose subject also appears on another location's list** (researched on this location's own terms; the other location's name is never carried into an input). Tier labels, review status and "never adopted" never shrink the list. The only rows not researched are those the developer has ruled out by name (today: the subnet-wide solo road-travel music row, its own study after the CST, rulings of 2026-11-19 and 2026-11-20). (2) **A ULM run may take as many sessions as the web-search allotment requires.** When the budget runs short, the run stops at a unit boundary, records where it stopped, and continues in a fresh session; **it never thins, skips, merges or shortens a unit, a round or a list to fit a session.** (3) **Length is not a cost to manage:** getting it right governs (LAW 0, LAW 0-R). |
QUOTE: A real station's operator is a GPS coordinate only and is **never** a reason, at any tier, in any file