# Reader C — Kunlun ULM Step 1 (audit of what is inherited) — T8 Round 1

## 0 · Reading log

- (started) Brief read in full. List file read with Read: 9 entries (Read display shows a phantom 10th line, empty). Agrees with the brief.
- Entry 1 done: runbook 2523-2539, 17 lines. First 2523 "# Step 1 — Audit what is inherited"; middle (9th) 2531 blank (checked by sed); last 2539 blank (checked by sed).
- Entry 2 done: QA file 221-242, 22 lines. First 221 "**Gate 9 — Asymmetry.** For every"; middle (11th) 231 "> **The second pass works, and here"; last 242 blank (checked by sed).
- Entry 3 done: gate card, whole, 81 lines (wc -l; Read showed a phantom 82nd). First "# Gate 9 — Asymmetry"; middle 41 "> has an extremely high hit rate"; last 81 "> ☐ **Did I modify any file?**". Card's origin note cites source lines 219–240; the live gate is at 221–242 (navigation only; text matches; source wins).
- Entry 4 done: spec, whole, 261 lines (wc -l; Read showed a phantom 262nd). First "# Kunlun"; middle 131 "| Jun | −56.9 | −79"; last 261 "- **Vosora Lashár Tanslock's connection". Read as a whole; to be used only through the contract's dispositions (entry 5).
- Entry 5 done: Step −1 input contract, whole, 660 lines (wc -l), read in three Read calls (1–220, 221–440, 441–660). First "# Kunlun — ULM Step −1: the input contract"; middle 330 "| L100–L103 | ADMITTED | G2 | Mean"; last 660 "| Effective altitude (L91, L150) | carried". Its §5 dispositions govern every spec line used below.
- Entry 6 done: Step 0 frame, whole, 770 lines (wc -l), read in three Read calls (1–260, 261–520, 521–770). First "# Kunlun — ULM Step 0: the frame"; middle 385 (blank; to be checked by sed); last 770 "*The readers' PROOF blocks are not copied". Fixes: Settlement (Restricted proposed, not adopted), Band 4, Living, Second Interwar at the height (pre-war side; Act 2 inferred), WARM. Middle 385 confirmed blank by sed.
- Entry 7 done: rulings log, five spans, one Read each: 538–553 (16), 623–689 (67), 780, 807, 1612 → 86 lines. First 538 "## `DR-19` · ✅ **THE ±3 WINDOW GATES"; middle (43rd of set) = 649 "| **Research, equipment, techniques, results**"; last 1612 "| **Item 3, Kunlun's heritage rows**" (carries demonyms in its research note → EXEMPT on that PROOF). L780 names the launching community by a name the Register does not use (another location: not used).
- Entry 8 done: Register, two spans, one Read each: 36–37, 64 → 3 lines. First 36 "| City | Subnet | Solar UTC"; middle 37 "|---|---|"; last 64 "| Kunlun | Mirny | +5 | ✅" (carries another location's name and a coast's name → EXEMPT on that PROOF).
- Entry 9 done: datasheet Step 1 and 2, whole, 46 lines (wc -l; Read showed a phantom 47th). First "# Kunlun — Datasheet · Step 1, Step 2"; middle 23 "| Climate — precipitation regime | **PLATEAU**"; last 46 "run." (checked by sed). Declares DRAFT — Tier C (its L3): citation-only.
- All 9 entries read. Arithmetic below was done on figures copied by hand from the reads, checked once with a calculator on the typed numbers (no command was run on any file except `wc -l` and `sed -n 'Np'` inside admitted ranges).
- Before handback: every PROOF field compared read-only against its source (positional lines re-printed with `sed -n 'Np'` inside each admitted range; the two long LLAST lines compared against the Read output they were copied from). Consistent.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2523–2539 (17 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 221–242 (22 lines) | ✅ OPENED, one Read |
| 3 | `Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md` | FULL, 1–81 | ✅ OPENED (navigation only; the QA file wins) |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261 | ✅ OPENED; used only through entry 5's §5 dispositions |
| 5 | `…/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three contiguous Reads, no line skipped |
| 6 | `…/Mirny_Subnet/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, three contiguous Reads, no line skipped |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 538–553, 623–689, 780, 807, 1612 (86 lines) | ✅ OPENED, one Read per span |
| 8 | `Cities/Founding_Register.md` | 36–37, 64 (3 lines) | ✅ OPENED, one Read per span |
| 9 | `…/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 | ✅ OPENED (DRAFT — Tier C; citation-only) |

- **REFUSED:** nothing on the list.
- **The list and the brief agree:** 9 entries, with the spans the brief gives.
- **One thing the brief asks for that the list does not supply.** Brief §3 item 2 asks for each finding's tier "on the runbook's four-tier scale". The admitted runbook span (2523–2539) does not contain that scale. The tiers below use the scale exactly as the brief names it (hard canon · authorial vision, never an input · derived datasheet material · test-run material, closed), and nothing more is read into it (REQ-206).
- **Not opened:** every file a listed file points to (the highway, airport, energy-grid and relationship files; the census; the physiology file; the climate files; the character files; the Division-of-Industry files; the extent file; the seed-archive resolution file; the city's prior full extrapolation and culture files; the symbol files; `Test_Runs/`; the memory folder; the graph output).
- **Exposure inside an admitted span:** none. No symbol token sits inside the five rulings spans on this list.
- **Lines that name other locations** (rulings L541–553, L648, L650, L664, L780, L807; Register L64; the spec's flagged lines) were read as national canon or method only. Rulings L780 and L807 name the launching community differently from the Register; that name is not reproduced (another location: not used).
- **Orchestrator-verified results (brief §4)** whose source lines are not on this list (items 2, 3, 4's :1527–1528 and :1602, 6–15) are used only as the brief states them, with its pointer.
- **Graph tool:** not used. The hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6` (standing line 3).

---

## 1 · The inheritance inventory

Every row rests on a line entry 5 ADMITTED or FLAGGED (in the admitted part only), on the Register row, on a rulings span on this list,
or on a brief §4 result with its pointer. "Spec L…" is the spec's line; its disposition is the contract's (entry 5, §5). No row rests on
the datasheet alone, on an EXCLUDED line, or on a DEMOTED line beyond what the contract allows.

**Tiers used:** **H** = hard canon (a ratified root: the spec under `Cities/Specs/`, contract L69 and L472; the Register row marked ✅;
the developer's rulings log; a brief §4 orchestrator-verified result). **D** = derived datasheet material. No row is authorial vision
(contract row 72: none found in this spec) and none is test-run material (none is on the list).

| # | Finding | Source line(s) | Tier | Reason for the tier |
|--:|---|---|:--:|---|
| 201 | The working designation is "Kunlun"; "The name was kept." is a naming fact only; the official in-fiction name is reserved. | spec L1, L181; Register L64; rulings L684 (`DR-28` D2) | H | Ratified spec and Register row; the ruling makes a kept name a naming fact, never a source of identity. |
| 202 | Position: ~80°25'S, 77°07'E, on the dome summit of the ice sheet, ~4,093 m. The real station named on the line and its operator are a coordinate only. | spec L20, L25 (altitude clause), L89 (height clause); rulings L552 (`DR-19`), L631 (`DR-24`) | H | Physical fact in a ratified spec; the GPS law is the developer's ruling. |
| 203 | Parent: the Mirny subnet, within the Federation. | spec L22; Register L64 | H | Spec and Register agree. The subnet's nickname is not reproduced (geographic only). |
| 204 | "Access type: ON", a label whose meaning no admitted line gives. | spec L23 | H | Ratified label; its content is a recorded gap (contract REQ-11). |
| 205 | The city sits on Hwy 37 (the Mountain Cut Throughway), between two direct neighbors, one of them reached through the Mountain Pass Airport waypoint; it is ~1,200 km+ from its own subnet's nearest coastal city, which the highway does not reach. | spec L24 (admitted part) | H | A relation from the city's own line; the neighbors and the coastal city are not named (another location: not used; contract Q-1). |
| 206 | The altitude is at or beyond the ceiling of sustained human habitation. | spec L25 (admitted part), L89, L150 | H | Physical fact; it bears on visitors, not residents (contract L358). |
| 207 | Census I: 0 humans / 148,497 robots / 148,497 combined. Census I governs. | spec L26, L33 (admitted part) | H | Ratified census figure; `DR-4` (brief §2). |
| 208 | No Census II row exists for the city: a verified absence. | spec L34 | H | Ratified; recorded as an absence, never as a gap to fill. |
| 209 | Robot-only. Human presence is forbidden as a protective safety measure, not out of anti-human sentiment, because the altitude and cold together would kill a human, where "a robot is unaffected"; 0 humans "by settled protective policy, not by ambiguous attrition". | spec L91 (admitted part), L191; brief §4 item 1 (rulings L780) | H | Ratified spec plus the founding ruling on this list. |
| 210 | Robot-only, so the city cannot host humans; human space workers cannot rest there. | brief §4 item 2 (`DR-66`, rulings :1316, not on this list) | H | Orchestrator-verified; used as stated. |
| 211 | In the national redistributions the city takes robots only; its human share is redirected to other cities; this is arithmetic, not a migration. | brief §4 item 3 (`DR-67`, `DR-68`, `DR-90`; not on this list) | H | Orchestrator-verified. The spec's earlier figures (L33's parentheses) are not used (no earlier-state comparison in-run). |
| 212 | Founders: the launching community's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation. The city is robot-only, so "founding nation" means the robots' learned national origin. Status ✅. Source `DR-34`, `DR-35`. Not founders: none listed. | Register L64; rulings L780, L807; spec L179 (admitted part) | H | The Register is the only source of founders (`DR-19`); rulings L780 and L807 agree on the stock. L780's name for the launching community differs from the Register's and is not reproduced (contract Q-18). |
| 213 | The founders' basis: relation (launched from the one neighbor on the highway, via Highway 37) and geography (the coast the city faces is the Sinian Federation's nearest; "gap 1", undefined). | Register L64 | H | Register row. "Gap 1" stays a recorded gap (contract REQ-9). |
| 214 | The city's solar UTC is +5. | Register L64 | H | Register column. It sets the ±3 window at +2 to +8 (row 226; contract Q-9). |
| 215 | A founding nation is legitimate on geography and access only. A real station's operator is a coordinate only and is never a reason, at any tier, in any file; where the operator's nation is also geographically close, it may play a central role on that ground. | rulings L541–543, L552 (`DR-19`) | H | National rule, applied here because the top-tier origin nation and the real station's operator coincide (RF-207). |
| 216 | The Sinian Federation alone holds the top tier and clearly leads, because the city was set up in part through a joint agreement by the Sinian Federation (`DR-85` Option A). The CSA and Russia (core state) moved to the middle tier at the same weight as the other space-agency nations; Mongolia and Künnarantaiga joined the middle tier as the founding wave. | spec L25 (admitted part), L82 (amendment clause); brief §4 item 4 | H | Developer re-ruling, carried in the spec and verified by the orchestrator. |
| 217 | The city was exempt from the rule that reduced the Sinian Federation's share elsewhere, and from the Kazakhstan placement. | brief §4 item 4 (`DR-85` item 3; `DR-93`, :1602; not on this list) | H | Orchestrator-verified; used as stated. |
| 218 | Composition: three tiers. Primary: the Sinian Federation alone (founding wave). Significant: 14 rows (Quebec, Japan, the United Kingdom, Intermarium/Intermaria, the CSA, Russia (core state), Mongolia (founding wave), Künnarantaiga (founding wave), Korea, France, Meridia, Magna Lombardia, Germany, Austro-Bavaria). Notable: 9 rows (New Zealand, Argentina (without Patagonia), Sweden, Australia, Chile, Norway, Spain, South Africa, the Netherlands). 24 rows in all. | spec L36–40, L46, L93 (2026-11-02 parenthetical); rulings L1612 | H | Ratified census tiers; the tiers and the total are the information (`DR-12`; brief §4 item 8). |
| 219 | The heritage rows carry today's names, shares and counts unchanged: Italy is split equally between Meridia and Magna Lombardia (4,202 each); Germany is split 70% Germany (3,725) and 30% Austro-Bavaria (1,596), both in the middle tier; the city now has 24 rows. | rulings L1612 (`DR-94` item 3); spec L46, L65–68 | H | Developer ruling on this list. Checked by hand: 3,725 + 1,596 = 5,321, and 70% / 30% of 5,321 = 3,724.7 / 1,596.3. The 70/30 split is "a judgment rounded from that jobs figure" (L1612). |
| 220 | Per-nation figures (the rows' own counts and shares) may be stated flatly; no finding may rest on a gap between two rows of one tier. The counts sum to 148,497 (checked by hand); the Sinian Federation's 22,415 is 15.09% of 148,497. The shares are percentages of the city's own robot population, rounded. | spec L54–77 (ADMITTED-DEMOTED), L79 (admitted part); brief §4 item 8 | H | Census figures in a ratified spec, read under `DR-12`'s limit (randomized within tiers). |
| 221 | The rows were chosen by their origin nations' real-world space, astronomy and communications credentials, not by population or GDP weighting. This is how rows were chosen, never a trait of residents. | spec L25, L42, L82 (history, for the selection rule only), L173 (admitted part) | H | Ratified selection rule; contract RF-10 bars reading it as a trait (no one carried a professional lineage across the gap; rulings L646). |
| 222 | Settled after the treaty, on the inherited station infrastructure. | spec L169 (admitted part); rulings L631 (`DR-24`) | H | Ratified; the ruling allows the station and its start year only as a statement about infrastructure. |
| 223 | What the city could inherit from the station: its physical infrastructure (`DR-24`), its records, logs, journals, manifests and maps (`DR-25`), and its research (data, results, ongoing datasets), equipment and techniques (`DR-26`). Written as "inherited the station's research results, equipment and techniques", never as a continuous heritage. | rulings L631, L645, L661, L663; brief §4 item 5 | H | National rulings on this list; brief §4 item 5 names this city's archive and cataloging as a precedent. |
| 224 | What the city could not inherit: a tradition, which passes person to person and which no one carried across the gap. A tradition of the city's own is fine when it starts with the city ("kept since the city's founding"). | rulings L646, L662 | H | National ruling on this list. |
| 225 | The city is not an Installation, and the station's occupancy is never a prior population; inherited records, research and equipment stay admissible. Anything about the station at the city's own coordinates (its operators' management, incidents, resupply, bans) is site history and not an input; physical facts stay. | rulings L685–686 (`DR-28` D3–D4) | H | National ruling; matches contract L113 and the frame's Type line. |
| 226 | The ±3 solar-UTC window gates the Notable tier only. | rulings L551 (`DR-19`) | H | National rule; applied to this city through row 214 (contract Q-9). |
| 227 | The city holds one of the nation's two deep seed archives. Its reason is scientific cataloging, keeping records; "The seeds are one more catalog." | spec L3, L5 (admitted part), L9, L11–13 (admitted clause); brief §4 item 5 | H | A developer ruling marked in the spec (CGRM path 6). The reason is tagged possibly `[SELF-ORIGINATED]` (contract RF-11): usable as corroboration only. |
| 228 | Function: astronomy first, and a communications relay to orbital structures second, using the plateau's thin, stable atmosphere. | spec L173 (admitted part) | H | Ratified. Its orbital side bears on the frame's open threshold (frame Q-4). |
| 229 | The city's communications infrastructure can reach orbital structures (stated flatly; the "only" is held for the terminal check). | spec L258 (capability clause) | H | Ratified clause; the comparison is not carried (contract RF-9). |
| 230 | Economy: astronomy, ice-core science, and whatever self-sufficiency the altitude and isolation could support; the observatory program was the city's primary scientific output. "Full detail TBD." is the pass's own work. | spec L201 | H | Ratified. |
| 231 | The observatory uses the dome's exceptional atmospheric stability and has access to deep-space observation. What it has observed is reserved (a DLC deliverable). | spec L159 (admitted part), L213 (admitted part) | H | Ratified; the contents are reserved (contract RF-15). |
| 232 | The ice-core drill site: the dome holds some of the oldest ice on Earth; the cores are a scientific record of extraordinary depth. | spec L214 | H | Real-world physical fact in a ratified spec; inherited research (`DR-26`). |
| 233 | The city's scientists and engineers, jointly with the one neighbor on the highway, established and staffed a fabrication-synthesis chamber manufacturing outpost at Mountain Pass Airport. Chambers were built there and shipped to cities across the region; robots were never made at the outpost. | spec L203 (admitted part) | H | Developer-confirmed (2026-07-07); a shared thing (brief §4 item 9). |
| 234 | The outpost was too remote to support its own dedicated power and ran on residual overflow from the national tower's continent-wide regulated grid. | spec L205 (first sentence only) | H | Ratified, pre-war clause only; its admission is still a question (contract Q-6). |
| 235 | Arrivals: scientists, astronomers and communications specialists arrived, drawn by the site's function (a pull). | spec L179 (admitted part) | H | Ratified, but L179 calls other passages of the file "revisit items"; the arrival history is not used (rulings L522). |
| 236 | Climate: plateau polar desert; mean annual ≈ −54 °C; coldest months (July/August) average −64 °C, warmest (December/January) −35 °C; records −31.2 °C (January) and −77.0 °C (June), from a station ~7 km away, daily observations 1996–2026. | spec L99 (admitted part), L100–102 | H | Measured and attributed. The twelve monthly means (L126–137) average −53.96 °C (sum −647.5, by hand). |
| 237 | Winds average 3–5 m/s; the dome summit is a wind minimum; the hazard is cold and altitude, not wind; air movement is close to irrelevant. | spec L103, L114 (admitted part) | H | Ratified. L114's katabatic parenthetical conflicts with "above the katabatic regime" (contract RF-22, Q-11). |
| 238 | Precipitation ≈ 15–20 mm water equivalent. Snow is a deposit, not weather; ≈ 20 mm/yr falls; ≈ 18 mm/yr lands (≈ 90% retention); ≈ 2 mm/yr is lost. When visibility closes, something is actually falling. | spec L104 (admitted part), L108–111, L114 (admitted part) | H | Ratified; L110–111 are design-grade until Step 3 sets the coefficient's basis (contract RF-13: 17.1 mm on the table's own 19.0 mm). |
| 239 | Polar night ≈ April 18 → August 26 (≈ 131 days); midnight sun ≈ October 17 → February 26 (≈ 133 days); 0 h and 24 h at the solstices. | spec L117–120 | H | Computed from the city's latitude (L145). |
| 240 | The monthly table's Rec High, Mean and Rec Low columns are measured and Daylight is computed; Avg High / Avg Low (inverted), Precip and Precip Prob are derived, design-grade estimates. | spec L126–137 (FLAGGED), L139, L142, L145 | H | The source states its own limits (contract RF-12); the notes at L132 and L136 conflict (contract RF-23). |
| 241 | Exceptional atmospheric stability: still, cold, dry air; the air is essentially devoid of moisture. | spec L89 (physical clauses), L151 (admitted part), L153 (admitted part) | H | Ratified physical facts; the rankings on those lines are held for the terminal check. |
| 242 | The effective physiological altitude approaches 5,000 m. | spec L91, L150 | H | Carried as stated with the contract's caveat: the polar-pressure adjustment's basis is unstated (contract RF-14). |
| 243 | The top-tier origin nation's lore is deliberately underdeveloped (a stated limit). | spec L257 (admitted part) | H | Ratified limit; the "characterization deepens" clause is not used (composition names the stock; time and place produce the culture). |
| 244 | A named character has a personal connection to the city, of a nature the developer has not determined. | spec L261 | H | Reserved; no particular is written from it (contract RF-4). |
| 245 | "Additional locations: TBD": a recorded null for the pass to fill. | spec L216 | H | Ratified null. |
| 246 | The city's datasheet set (this step's sheet) is a citation-only draft. | datasheet L3 | D | Declares "DRAFT — Tier C"; nothing above rests on it alone (section 3 lists where it differs). |

**Not inventory rows, by disposition:** the engineering particular at spec L207 (DEMOTED, contract Q-4); the per-nation history notes at
L48, L50, L81 (DEMOTED); the gameplay notes, faith lines, culture conclusions, placeholder names, demonym and post-war sections (EXCLUDED).

**One wording note on row 221 (Q-205).** `DR-28` D8 (rulings L689) strikes the words "tradition" and "heritage" where they describe what a
city inherited from its station. The spec (L25, L42, L173) and rulings L1612 ("Kunlun's heritage rows") use "heritage" for the selection
rule, which is a different thing: the real-world credentials of the origin nations. No conflict, provided "heritage" never slides from the
rows' selection rule into a trait or a continuity of the city's people.

---

## 2 · The asymmetry check (Gate 9), run on inherited material

Run on the inventory above, before any new finding exists. A row is written for every inherited finding that describes a threshold, gate,
conversion, verdict, admission or status change. "Both directions written" means: does an admitted line say what happens to the side the
mechanism decides against? The gate's own question (QA L222–224): what happens to someone it decides against, is that outcome as durable,
and is there any route back?

| # | Mechanism (inventory row) | Favorable side written? | Against side written? | Decides against | As durable? | Route back? | Disposition |
|--:|---|---|---|---|---|---|---|
| 201 | **The human prohibition**, a gate on presence (rows 209–210) | Yes: robots live there, unaffected by the lethal combination (spec L91, L191) | Partly: humans are forbidden as a protective measure, and human space workers cannot rest there (brief §4 item 2). Not written: who is turned away, where on the road, what a human bound to a resident loses, whether any equipped short visit exists | Every human: visitors, workers, anyone bound to a resident | Yes. The ground is physical (the altitude and cold would kill a human), so the exclusion lasts as long as the physics does. The one line that might have offered a way in, "the altitude medical infrastructure" (L215), is FLAGGED and not used | None written. On the physical ground none is possible for residence | **One-sided, completed here as a reserved finding** (RF-201); the enforcement and visitor rules are left open as a request (REQ-201) and a question (Q-201) |
| 202 | **"A robot is unaffected"**, a verdict on residents (row 209) | Yes (spec L91) | Not in the spec. The frame (entry 6, G0-5, L317; RF-15, L448–451) completes it from the physiology file: altitude never binds a robot's body, but cold binds it as preparation, energy cost and a threshold hazard, and a robot left in the cold can die | A resident caught in the cold past the threshold | Yes: death is not reversible | Preparation (dress, warmth bought with siligel) is the route before the threshold; none after it | **One-sided, completed here as a reserved finding** (RF-202), from the frame; carried pending frame Q-5 |
| 203 | **Founding legitimacy**, an admission of nations as founders (rows 212, 215) | Yes: the stock and the Sinian Federation, on relation and geography (Register L64) | Yes: the real station's operator is never a reason, at any tier, in any file (rulings L552) | The station as a ground for founding | Yes | Yes: a nation that ran the station may still found on geography and access (rulings L541–543) | **Holds** (both directions written). Guard recorded as RF-207 |
| 204 | **The founders' dependency**, a conditional status (row 212) | Yes: the stock as the Register gives it, marked ✅ (Register L64) | No: rulings L780 makes the founders depend on the launching community's final ruling; L807 restates the stock without the clause. No line says what changes if that ruling had gone another way | — (a dependency, not a person) | — | The Register's ✅ reads as discharge | **One-sided, left open** (carried: contract Q-18; no new item) |
| 205 | **Inheritance from the station**, a conversion of station material into the city's own (rows 222–224) | Yes: infrastructure, records, research, equipment, techniques, results (rulings L631, L645, L661) | Yes: a tradition cannot cross, and the operator is never a reason (L646, L662) | A tradition from before the gap | Yes | Yes: a tradition of the city's own is fine when it starts with the city (L646); a discipline can be rediscovered by other people (L650, a general principle stated through another location's line, read as method only) | **Holds**. Consequence recorded as RF-208 |
| 206 | **Type verdict**: not an Installation; no prior population (row 225) | Yes: Settlement (contract L113) | Yes: what stays admissible from the station is named (rulings L686) | The station's occupants as a population | Yes | Not needed: inherited records, research and equipment remain usable | **Holds** |
| 207 | **The composition's selection rule**, an admission of origin rows (row 221) | Yes: rows chosen by space, astronomy and communications credentials (spec L42, L82) | Yes: "rather than population or GDP" weighting (spec L25, L42) | Origin nations without those credentials | Census construction, not an in-world event | Not applicable in-world: the rows are weighting, not people admitted or refused (`DR-12`; contract RF-10) | **Holds** (as method; no in-world gate exists to run it on) |
| 208 | **`DR-85` Option A**, a status change of rows (row 216) | Yes: the Sinian Federation alone at the top | Yes: the CSA and Russia (core state) moved to the middle tier "at the same weight as the other space-agency nations" (spec L82) | Two rows, moved down a tier | A project re-ruling, not an in-world event (no earlier-state comparison in-run, brief §4 item 10) | Not needed in-world | **Holds** |
| 209 | **The tier-boundary rule**, a threshold (spec L79) | Yes: Primary and Significant end at the largest ratio gaps among rows at 4.5% or more; no row at 4.5% or more is Notable | No: the text says Notable is "the rest", yet six Significant rows (L63–68) sit below 4.5%; the text does not say what keeps them in the middle tier | Rows below 4.5% that the drawing keeps in Significant | Labels drawn as relabeled stand (brief §4 item 8; rulings L1612 puts the split rows in the middle tier) | — | **One-sided, left open** (carried: contract Q-8; no new item). No finding rests on it |
| 210 | **The ±3 window**, a gate on the Notable tier (rows 214, 226) | Yes: the window gates Notable only (rulings L551) | No: the city's solar UTC is +5 (Register L64), so the window runs +2 to +8; the Notable rows were chosen by credentials (spec L82), and no admitted line says whether they are exempt | Notable rows that would fall outside the window | Unknown | Unknown | **One-sided, left open** (carried: contract Q-9). No web research at this step, so the rows' positions are not checked here |
| 211 | **The national redistributions**, a conversion of shares (row 211) | Yes: the city takes robots | Yes: its human share is redirected to other cities (brief §4 item 3) | The human share | Yes | Not needed: arithmetic, not a migration; no person moves | **Holds** |
| 212 | **The pull of arrivals**, an admission by function (row 235) | Yes: specialists drawn by the site's function arrived (spec L179) | No: no admitted line names anyone who came and did not stay, or who left; the contract found no leaver in canon (contract L77) | A robot drawn there who does not fit the function, or who leaves | Unknown | Physically, Hwy 37 leads out (spec L24); nothing says leaving is open or what it costs | **One-sided, left open as a request** (REQ-204), with the shape recorded as RF-205 |
| 213 | **The seed archive**, a conversion of living seed into a record (row 227) | Yes: the city keeps one of two deep archives, for scientific cataloging; "The seeds are one more catalog." | No: no admitted line says whether anything ever leaves the archive, who may draw on it, or who decides what enters | A request to draw seed out, or a seed not cataloged | Unknown | Not written | **One-sided, left open as a request** (REQ-202, Q-202), with the shape recorded as RF-203. The reason is possibly self-originated (contract RF-11) |
| 214 | **The outpost's power**, a priority gate (row 234) | Yes: the outpost ran on residual overflow from the national grid | No: "residual" means the outpost drew only what was left; L205's pre-war clause gives no rule for a time with nothing left | The outpost's chamber output, whenever the grid had no surplus | Each shortfall temporary; the standing position (last in line) durable | Only by the grid recovering its surplus; nothing written | **One-sided, completed here as a reserved finding** (RF-204); carried with contract Q-6 and Q-203 |
| 215 | **The outpost's boundary**: chambers made, robots not (row 233) | Yes: chambers built and shipped to cities across the region | Yes: robots were never made at the outpost itself (spec L203) | Robot-making at the outpost | Yes | Not needed | **Holds** |
| 216 | **Subnet membership without a road to the subnet's coast**, an admission into a network (rows 203–205) | Yes: the city is in the Mirny subnet (spec L22), access type ON (L23) | No: the highway "does not reach the Mirny subnet coast" (L24), and no admitted line says what membership gives the city without that road, or what "ON" means | The city's own tie to its subnet's coast | Unknown | Not written | **One-sided, left open as a request** (REQ-203), with the shape recorded as RF-206 |
| 217 | **"No human population has survived"**, a status change (spec L91's conflict clause) | — | No: nothing says who they were or what became of them; the clause conflicts with the robot-only founding (Register L64; rulings L780) | — | — | — | **One-sided, left open** (carried: contract RF-6, Q-5; no new item). Not used: the pass writes the city as robot-only from its founding |
| 218 | **Thresholds on EXCLUDED lines** (the pilgrimage "trial" at spec L195; the gameplay debuffs at L157, L160–162) | — | — | — | — | — | **Not run here**: nothing may rest on an excluded line. The faith stage should run Gate 9 on its own material (REQ-205) |

**Count:** 18 rows; 17 run, 1 not run (row 218). **Holds: 7** (203, 205, 206, 207, 208, 211, 215). **One-sided: 10** (201, 202, 204, 209,
210, 212, 213, 214, 216, 217): completed here as a reserved finding, 3 (201, 202, 214); left open, 7 (204, 209, 210, 212, 213, 216, 217),
of which 4 carry an existing contract item and 3 raise new requests (212, 213, 216).

---

## 3 · Where the datasheet (entry 9) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| 201 | DS L4–5 and L42–46: the sheet feeds Steps 1–2 "when Kunlun's own pass actually runs"; the Gate 9 audit and the rest "none of this exists until Kunlun's own Steps 1–2 actually run" | Contract L5–6 and frame L3: Step −1 and Step 0 ran on 2026-11-29; this unit is Step 1 | Live; the sheet is dated (true when written). |
| 202 | DS L3: the shared pointer text sits in mid-sentence ("Step 1, Step 2, and Phase 1 📎 *Files cited…* … all draw on …") | The pointer convention puts it at a file's very end (frame DD-2, L562, on the Step 0 sheet) | A formatting defect; no fact changes. |
| 203 | DS L6: excluded sections, "see `Step_-1.md`" | Contract rows 75–85 (L480–490): that sheet's section addresses are offset by +11 against the live spec; the contract's §5 (L266–448) dispositions every line | Live: the contract. |
| 204 | DS L16: "`ON` — not yet tested for meaning in contract" | Contract L283 and REQ-11 (L540): tested; admitted as a label only, its meaning undefined | Live; the sheet is dated. |
| 205 | DS L16–31 cite the spec as `Specs/Kunlun.md` | The live path is `Specs/Mirny subnet/Kunlun.md` (list entry 4); the cited line numbers match | Live path; the line numbers agree. |
| 206 | DS L17: carries "the most extreme version" | Contract L329 (spec L99 FLAGGED): only "plateau polar desert" is admitted | Live disposition. |
| 207 | DS L21: "Among the calmest recorded" | Spec L103 ranks the calm against the whole continent, not against a record; the datasheet's wording is a paraphrase, not a quotation, of a ranking that is not carried in any case; the 3–5 m/s figure matches | Live wording; only the figure is used. |
| 208 | DS L23: Lands ≈ 18 mm/yr (≈ 90% retention), carried as a plain figure | Contract L336 (L110–111 FLAGGED, design-grade; RF-13: 17.1 mm on the table's own 19.0 mm) | Live disposition. |
| 209 | DS L24: quotes spec L114 with an ellipsis that drops the "(persistent katabatic drainage)" parenthetical | Spec L114 carries it; the contract flags the line's internal conflict (L339; RF-22, Q-11) | Live: the quotation hides the conflict the contract records. |
| 210 | DS L26: the monthly table at "L125–137", "transcribe verbatim when needed" | Spec L124 is the header, L125 the separator, L126–137 the rows (contract L346–348); all twelve rows are FLAGGED (derived columns design-grade; notes at L132 and L136 conflict) | Live: the rows are L126–137, and they are not to be transcribed as if all columns were data. |
| 211 | DS L27: quotes spec L145 up to the Avg High / Avg Low clause | Spec L145 continues: Temp Range, Avg Precip and Precip Probability are "DERIVED, NOT MEASURED" design-grade estimates | Live; the datasheet's partial quotation is not labeled as excerpted. |
| 212 | DS L28: the station record's annual mean "−53.9" | Spec L100 ≈ −54 °C; the datasheet's own twelve monthly means (which match spec L126–137's Mean column, checked month by month) sum to −647.5 and average −53.96 | The spec, through the contract (as frame DD-14). The READER file is not on this list. |
| 213 | DS L29: a real-world airstrip row that names the station's operator nation as a column value | `DR-19` (rulings L552): a station's operator is a coordinate only; `DR-24` (L631) allows naming it only as a statement about infrastructure | Live rule; only the skiway as inherited infrastructure could be used, after Step 3 verifies it (frame RF-25). The operator is not reproduced here. |
| 214 | DS L30: two bullets quoted from L150–153, "a third heading, a superlative, is not carried" | Spec L150–153 holds four bullets: L152 (held, contract L360) and L153 (FLAGGED; "the air is essentially devoid of moisture" admitted, contract L361) | Live: the sheet accounts for one of the two remaining bullets. |
| 215 | DS L31: the effective altitude "approaching 5,000 m … due to polar atmospheric compression", stated "directly", under the heading "Human physiological limit" | Contract RF-14 (L514): the adjustment's basis is unstated; L150 bears on visitors, not residents (contract L358) | Live: carried with the caveat. |
| 216 | DS L32–33: worker counts 44,809 + 38,883 + 64,805 = 148,497 and distinctive tier 103,688 (both check by hand), with a quoted note "The free tier is 71.4% of distinctive" | The datasheet's own figures give 64,805 ÷ 103,688 = 62.5% (43.6 ÷ 69.8 = 62.5%) | Internal inconsistency in the sheet; the source file is not on this list. Nothing at Step 1 rests on it (Q-204). |
| 217 | DS L34–35: "Required workforce 38,674 · Workforce 148,497 · **28.6%**"; OLD and NEW 28.6% | 38,674 ÷ 148,497 = 26.0%; 38,674 ÷ 135,226 = 28.6%, where 135,226 is the total before the second redistribution (frame DD-7, L567) | Internal inconsistency: the percentage matches the earlier total, not the live one. Source files not on this list (Q-204). |
| 218 | DS L36: the energy-grid file has "zero hits for Kunlun by name", "Re-verified this turn" (undated) | Spec L205 cites that file (entry #11) for the outpost's power | Not checkable here; consistent if that entry names the airport rather than the city. The undated "this turn" cannot be placed. |
| 219 | DS L37: the extent row as a 2026-09-05 snapshot (123,449; 12 km²; 18 km²) and its own arithmetic "148,497 ÷ 10,000 = 13.5 km²; 148,497 ÷ 7,000 = 19.3 km²" | Frame L174–180 and DD-6/DD-7 (L566–567): the live row is 148,497, 15 km², 21 km²; 148,497 ÷ 10,000 = 14.85 and ÷ 7,000 = 21.21; the sheet's figures are 135,226's | Live: the frame. |
| 220 | DS L38: the operator "as builder" cited to "L78" | Spec L78 is blank; the operator appears at spec L20 and L89 | Live line numbers; the operator is used only as an infrastructure statement (`DR-24`), and not reproduced here. |
| 221 | DS L39: founders as on the Register, citing `DR-34`, `DR-35` | Register L64 agrees; but rulings L780 names the launching community differently and adds a dependency clause, and L807 keeps L780's name (contract Q-18) | Register governs; the datasheet does not record the split. |
| 222 | DS L40: tiers "cross-verified … — exact match" | Spec L38–40 agree (checked row by row); the census check is the frame's (G0-4, L316) | Agrees. |

*Not checkable on this list:* DS L10 (MUST-OPEN coverage "6 of 6"), DS L14–15 (the universe repository's `Locations/` folder), the
Division-of-Industry source rows behind DS L32–35, and the census cross-check at DS L40 (done by the frame, not here).

---

## 4 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-201 — The human prohibition has no route back, by physics.** *Found:* the gate turns away every human (spec L91, L191; brief §4
  item 2), on a ground as durable as the altitude and cold; the one possible way in (L215's human medical systems) is not used.
  *Would decide:* whether the pass writes the barrier as a physical fact with a human cost (to visitors, to workers who cannot rest there,
  to anyone bound to a resident) or as a bare rule. The cost and its bearers are the frame's open RF-11; enforcement waits for the DCI
  (contract RF-7). **Not adopted.**
- **RF-202 — The robot verdict's other side.** *Found:* the spec's "a robot is unaffected" (L91) is completed by the frame (G0-5, L317;
  RF-15, L448–451): cold binds a resident as preparation, energy cost and a threshold hazard, never as a gate, and a robot left in the cold
  can die. Write that a robot left in the cold can die, never how or below what temperature (frame L451). **Not adopted** as a correction
  to the spec until the frame's Q-5 is answered.
- **RF-203 — The seed archive is written as intake only.** *Found:* "The seeds are one more catalog" (L11–13) describes a record that
  grows; no admitted line lets anything out or names who decides. *Would decide:* whether the archive is a store that can be drawn on, or a
  record whose purpose is that it is never drawn on, and whose decision either is. **Not adopted;** REQ-202, Q-202. Its reason stays
  corroboration only (contract RF-11).
- **RF-204 — The outpost stood last in line for power.** *Found:* "residual overflow" (L205) means the outpost drew only what the grid had
  left; its chamber output was the first thing to stop whenever there was no surplus, and L205's pre-war clause writes no remedy. *Would
  decide:* how steady the region's chamber supply from the outpost was. **Not adopted;** contract Q-6, Q-203. No outage is invented.
- **RF-205 — The pull of arrivals has no leaver side.** *Found:* specialists arrived because the function drew them (L179); nothing says
  what became of anyone who did not fit it, or who left by the one road out. *Would decide:* whether a robot-only city defined by its
  function has a way out for those it does not suit, and what leaving costs. **Not adopted;** REQ-204.
- **RF-206 — Subnet membership without the subnet's road.** *Found:* the city is a member of the Mirny subnet (L22) and its access type is
  "ON" (L23), but its highway does not reach the subnet's coast (L24). *Would decide:* what membership gives the city in practice, and on
  which side (its subnet, or its highway) its working ties lie. **Not adopted;** REQ-203 (with contract REQ-11, REQ-12).
- **RF-207 — The top-tier origin nation and the real station's operator coincide.** *Found:* the Sinian Federation leads on a joint
  agreement (spec L25, L82; brief §4 item 4) and the Register's geography (L64); the real station at the city's coordinates was also run
  by an operator of that origin (spec L20, L89; not reproduced). *Would decide:* nothing new; it is a guard. Any sentence on why the Sinian
  Federation leads must cite the agreement and the geography, never the station (rulings L541–543, L552). **Not adopted as a finding.**
- **RF-208 — The observing program is the city's own, begun with the city.** *Found:* the city inherited the station's data, equipment and
  techniques (rulings L661), but no practice passes across the gap (L646); the contract's persistence test (contract L247) found that the
  living observing program would not remain if the operator left. So any observing custom is "kept since the city's founding" (L646),
  never a continuation. *Would decide:* how the pass dates and frames its observing practice. **Not adopted;** phase material.

### Requests (REQ)

- **REQ-201 — The prohibition's against side.** *Missing:* the source of brief §4 item 2 (`DR-66`, rulings L1316) and any line on visitors,
  short equipped visits, or where human workers rest instead. *Holds back:* the relations phases and the Gate 9 second pass on anything the
  pass writes about the prohibition. *Did instead:* wrote the barrier from its physical ground only (RF-201). *Sensitivity:* moderate; it
  decides whether the city has a human edge (a visitors' limit, a meeting place outside it) or none. Add L1316 to the list of the step that
  writes relations; enforcement waits for the DCI.
- **REQ-202 — The seed archive's outflow.** *Missing:* the national seed-archive resolution the spec cites (L6, a Division-of-Industry file
  not on this list), read for this city's archive only. *Holds back:* any finding on the archive as an institution. *Did instead:* recorded
  intake only (RF-203). *Sensitivity:* moderate; an archive that can be drawn on and one that cannot are different institutions.
- **REQ-203 — What subnet membership carries without the road.** Carries contract REQ-11 (the meaning of "ON") and REQ-12 (network
  volume), and adds the question of the subnet's coast. *Holds back:* the relations and network phases. *Did instead:* membership as a
  label, the highway as the working relation. *Sensitivity:* moderate.
- **REQ-204 — Leavers.** *Missing:* any canon line on a robot who left the city, or arrived and did not stay (contract L77 found none on
  its list). *Holds back:* the Gate 9 second pass on any membership the pass writes. *Did instead:* recorded the gap (RF-205).
  *Sensitivity:* low to moderate.
- **REQ-205 — To the faith stage: run Gate 9 on the spec's pilgrimage material.** The excluded L195 describes a journey whose arrivals are
  "those most committed" and says nothing of those who do not arrive: a threshold written from the favorable side. Not run here, because
  nothing may rest on an excluded line. *Holds back:* nothing at this step.
- **REQ-206 — To the orchestrator: the four-tier scale is not in the admitted span.** Brief §3 asks for tiers "on the runbook's four-tier
  scale"; runbook 2523–2539 does not contain it. *Did instead:* used the scale exactly as the brief names it. *Sensitivity:* low; add the
  defining span to the next list, or state the brief as the source.

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**

- **Q-201 — Is the human prohibition absolute, with no short or equipped visit?** **Recommended answer (PROVISIONAL):** yes for residence
  and rest, on the physical ground (spec L91; brief §4 item 2); whether any brief, equipped visit is allowed is law and waits for the DCI.
  The pass writes the barrier as a physical fact, and writes its human cost only once the frame's RF-11 is answered.
- **Q-202 — Is the seed archive a record that is never drawn on, or a store that can be?** **Recommended answer (PROVISIONAL):** at this
  step, write neither. Treat it as a record whose outflow is unwritten (RF-203), keep its reason as corroboration only (contract RF-11),
  and settle it from the seed-archive resolution (REQ-202) before any phase builds on the archive as an institution.
- **Q-203 — The outpost's power when the grid had no surplus.** **Recommended answer (PROVISIONAL):** if contract Q-6 admits L205's first
  sentence, write that the outpost's output depended on the grid's surplus and stood last in line for it (RF-204), and invent no outage,
  date or frequency.
- **Q-204 — The datasheet's Division-of-Industry percentages.** DS L33's "71.4% of distinctive" does not match its own counts (62.5%), and
  DS L34–35's 28.6% matches the earlier 135,226 total, not 148,497 (26.0%). **Recommended answer (PROVISIONAL):** recompute both on
  148,497 at the next datasheet refresh, from the source files; nothing at Step 1 rests on them.
- **Q-205 — "Heritage" in the composition's wording.** `DR-28` D8 strikes "heritage" for what a city inherited from its station; the spec
  and rulings L1612 use "heritage rows" for the selection rule. **Recommended answer (PROVISIONAL):** keep "heritage rows" as the developer's
  own name for the selection rule (L1612), and never let it describe the residents or a continuity from the station (contract RF-10).

---

## PROOF blocks

*Note: the PROOF blocks for entries 7 and 8 are placed first, because each carries an EXEMPT line (standing line 5); nothing follows the
final QUOTE line. The rulings LLAST is copied verbatim, as the positional field requires, so it keeps the source's own spellings; that is
the only place in this file where a non-American spelling appears.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 538-553,623-689,780,807,1612
LINES: 86
L1: ## `DR-19` · ✅ **THE ±3 WINDOW GATES NOTABLE ONLY; A FOUNDING NATION STANDS ON GEOGRAPHY, NEVER ON THE STATION**
LMID: | **Research, equipment, techniques, results** (`DR-26`) | Also inheritable — see `DR-26` |
LLAST: | **Item 3, Kunlun's heritage rows** | Renamed, shares and counts unchanged: USA is CSA; Russia is Russia (core state); Canada is Quebec; UK is the United Kingdom; South Korea is Korea; Argentina is Argentina (without Patagonia); Italy is split equally between Meridia (the space agency is in Rome) and Magna Lombardia (industry in Turin and Milan), 4,202 robots each; **Germany is split 70% Germany (3,725) and 30% Austro-Bavaria (1,596)**, both in the middle tier. Intermarium/Intermaria unchanged. Kunlun now has 24 rows. **Research behind Austro-Bavaria (the developer asked whether it is realistically consistent):** it is. The atlas gives Germany "without Bavaria" and Austro-Bavaria "Austria plus Bavaria". Kunlun's rows are chosen by space, astronomy and communications heritage. Bavaria holds the German Space Operations Center and the Columbus Control Centre at Oberpfaffenhofen (the operations center of Europe's ISS module, in service since the module's attachment in February 2008; the DLR site there has about 2,000 staff), the headquarters of the European Southern Observatory at Garching (an astronomy credential), and Airbus's Ottobrunn/Taufkirchen satellite works. Bavaria has about 38,000 of roughly 130,000 German aerospace jobs, near 30% (the developer's own arithmetic from two sources, aerospace-wide and not space-only; no clean space-only state split exists). Germany without Bavaria keeps the DLR headquarters and the European Astronaut Centre in Cologne, the German Space Agency in Bonn, the module builders in Bremen, and Baden-Württemberg's engine test site. Austria adds the Space Research Institute in Graz (the only Austrian builder of flight instruments at scale; MMS, Rosetta and Solar Orbiter roles), Austromir 1991 and membership of the European Space Agency since 1987. **The 70/30 split is a judgment rounded from that jobs figure.** Sources: DLR site pages (Oberpfaffenhofen, Cologne), ESA/DLR on the Columbus Control Centre, ESO's Garching address, FFG and IWF Graz pages, the BDLI and Börsen-Zeitung figures. |
QUOTE: A city's own tradition is fine when it starts with the city ("kept since the city's founding")
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Founding_Register.md
LRANGE: 36-37,64
LINES: 3
L1: | City | Subnet | Solar UTC | Status | Founders | Basis | Source | Not founders |
LMID: |---|---|---|---|---|---|---|---|
LLAST: | Kunlun | Mirny | +5 | ✅ | **Ariun Nuur's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`) | Relation (launched from Ariun Nuur via Highway 37) and geography (the Prydz Bay coast it faces is the Sinian Federation's nearest; gap 1) | `DR-34`, `DR-35` | — |
QUOTE: a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`)
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2523-2539
LINES: 17
L1: # Step 1 — Audit what is inherited
LMID: 
LLAST: 
QUOTE: **Run the asymmetry check on existing findings before writing new ones.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md
LRANGE: 221-242
LINES: 22
L1: **Gate 9 — Asymmetry.** For every finding describing a **threshold, gate, conversion, verdict, admission or
LMID: > **The second pass works, and here is the shape it produced on a real test case, because the shape is
LLAST: 
QUOTE: **A "no route back" nobody has perceived as a problem is a textbook shadow.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md
LRANGE: FULL
LINES: 81
L1: # Gate 9 — Asymmetry
LMID: > has an extremely high hit rate against inherited material and has barely been tested against material written
LLAST: > ☐ **Did I modify any file?** → **`graphify update .`** *(`CLAUDE.md`.)*
QUOTE: ***If this file and the source ever disagree, THE SOURCE WINS.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Kunlun is 0 humans / 148,497 robots today by settled protective policy, not by ambiguous attrition.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.1_Step_MINUS-1_Input_Contract.md
LRANGE: FULL
LINES: 660
L1: # Kunlun — ULM Step −1: the input contract
LMID: | L100–L103 | ADMITTED | G2 | Mean −54 °C; the temperature range; the station-attributed record extremes; calm winds of 3–5 m/s. L103's continent-wide calm is a real-world physical description (`DR-15`, L506), not a comparison with a city. |
LLAST: | Effective altitude (L91, L150) | carried, basis unstated | carried, basis unstated | carried; R3: basis unstated | **carried with a stated caveat** | A post-Round-3 finding (C). RF-14. |
QUOTE: Who enforces the prohibition, and how, is law, which waits for the DCI (RF-7).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: Altitude does not bind a robot's body.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: **DRAFT — Tier C.**