# Kunlun ULM Step −1 input contract — reader B (T8 Round 1), 2026-11-29

Status of this file: one reader's Round 1 draft. Every result below is Proposed and is for the merge, not canon.

## 0 · Reading log

- Brief read in full (139 lines). Output file created.
- List file read: 6 entries (`wc -l` = 6; the Read display showed a phantom 7th line, which is empty).
- Entry 1 OPENED: runbook 2429–2454, 26 lines, one Read. First 2429 "# Step −1 — The input contract"; middle ((26+1)//2 = 13th) is 2441 "- **PROVIDED** — the method has"; last 2454 is BLANK (checked with sed).
- Line counts by wc -l: entry 2 = 823; entry 3 = 261; entry 6 = 47.
- Entry 2 OPENED: 05_The_Input_Contract.md, FULL, 823 lines (two Reads: 1–420, 421–823). First line 1 "# The Input Contract — What Must"; middle 412 "**The protocol when a pass turns up"; last 823 "> 📎 **Derivation Mechanisms (line added". Sections used: §1 four categories (L114–132), §2.1–2.5 (L136–395), §3 reserved (L399–417), §4 produced (L421–435), §5 requested (L439–451), §6 provenance (L455–741), §7 checklist (L745–804).
- Entry 3 OPENED: Kunlun.md, FULL, 261 lines (one Read). First 1 "# Kunlun"; middle ((261+1)//2 = 131) L131 "| Jun | −56.9 | −79 |"; last 261 "- **Vosora Lashár Tanslock's connection" (checked with sed). Noted on first read: the spec cites the city's own prior extrapolation file at L222, L223, L259, L260 (circular); Character & Culture L185–195; Status L21, Connection section L227–235, Current Status L239–241, Legacy L245–247 (not inputs, §C.8a); a religion paragraph (faith waits, DR-140); a "background lore" paragraph at L207.
- Entry 4 span count: the list gives 14 spans (203-252 · 331-382 · 386-417 · 437-481 · 486-533 · 538-553 · 623-689 · 780 · 789 · 807 · 1612 · 1664-1671 · 2067-2074 · 2085-2090); the brief says "fifteen". Recorded as a discrepancy (REQ 108); the list governs what is read. Admitted set = 50+52+32+45+48+16+67+1+1+1+1+8+8+6 = 336 lines; middle = 168th = 34th line of span 4 = L470; last = L2090.
- Entry 4 OPENED, one Read per span, 14 Reads: 203–252 (DR-4) · 331–382 (DR-7) · 386–417 (DR-8) · 437–481 (DR-10 to DR-13) · 486–533 (DR-14 to DR-17) · 538–553 (DR-19) · 623–689 (DR-24 to DR-28) · 780 (DR-34 row) · 789 (core-state note) · 807 (follow-on row) · 1612 (DR-94 item 3) · 1664–1671 (DR-100) · 2067–2074 (DR-144) · 2085–2090 (DR-146). First L203 "## `DR-4` · ⛔⛔ **CENSUS I IS"; middle L470 "| | |" (checked with sed); last L2090 "| **Recorded as** | **Every city, every ULM run" (checked with sed). Span 3 (L414–415) carries a symbol member name and another location; span 2, span 5, span 6, span 7, L780 and L789 carry other locations: read as national canon or method only, none reproduced.
- Entry 5 OPENED, one Read per span: 36–37 (header and separator), 64 (Kunlun's row). 3 lines. First L36 "| City | Subnet | Solar UTC |"; middle (2nd) L37 "|---|---|---|" (checked with sed); last L64 "| Kunlun | Mirny | +5 | ✅ |". L64 names a coastal feature (a location): positional only, EXEMPT below.
- Entry 6 OPENED: Datasheets/Step_-1.md, FULL, 47 lines (one Read). First 1 "# Kunlun — Datasheet · Step −1"; middle (24th) L24 "> (L160–170) made the station operator's" (carries a demonym: positional only, EXEMPT below); last L47 "declaration — none of this exists" (checked with sed).
- All six entries read. PROOF fields compared read-only against sed output for every positional line before hand-back.

## 1 · Canon opened

| # | Entry | Span | Result |
|---|---|---|---|
| 1 | `00_RUNBOOK.md` | 2429–2454 | ✅ OPENED |
| 2 | `05_The_Input_Contract.md` | FULL (1–823) | ✅ OPENED |
| 3 | `Specs/Mirny subnet/Kunlun.md` | FULL (1–261) | ✅ OPENED |
| 4 | `DEVELOPER_RULINGS_LOG.md` | the 14 listed spans (336 lines) | ✅ OPENED (the brief says fifteen spans; the list has fourteen: REQ 108) |
| 5 | `Founding_Register.md` | 36–37, 64 | ✅ OPENED |
| 6 | `Datasheets/Step_-1.md` | FULL (1–47) | ✅ OPENED (citation-only draft; never replaces a primary read) |

REFUSED, never opened, though cited by the listed files: `Kunlun_Full_Extrapolation.md` (spec L222, L223, L259, L260: this city's own prior culture-pass output, circular, contract §6.1 L470–476); `Locations/Infrastructure/Highways.md`, `Airports.md`, `Energy_Grid_Failure_Rationale.md`, `City_Relationship_Database.md`, `Official_Population_Census.md` (not on the list; brief §2 "No reading outside the list"; see REQ 101); `Robot_Biology_and_Culture/...` (spec L91, not on the list); the character file named at spec L207 and the character file named at L261 (not on the list); `Reference/Real-World/Climate Data/Precipitation_Falls_vs_Lands.md` (spec L116: a cross-city comparison, ONE LOCATION law); `City_Symbol_Assignments.md` and the symbol system files (`DR-8`, L397); `Sinian_Federation_Split_Scratch_2026-11-01/` (spec L46, not on the list); memory and feedback files cited by spec L173 (not on the list). No graph tool used (`DR-145` item 2). No web research.

## 2 · The §7 pre-flight checklist, answered for Kunlun

```
## Input Contract Check

**Tier 0 (blocking):**
- Existence & designation:        present — "Kunlun", spec L1; "The name was kept." spec L181
- Position in the world:          present — ~80°25'S, 77°07'E, Dome A (Dome Argus), spec L20; 4,093 m, spec L25, L89
- Population magnitude (→ band):  present — Census I 0 humans / 148,497 robots, spec L26, L33 → Band 4
                                   (between the ~50,000 and ~1M thresholds, rulings L234–235; Census I governs, `DR-4` L211–212;
                                   the Band 4 sub-location decomposition is DEFERRED by ruling, L234 and L237, and the pass must say so, L250–251)
- Parent:                         present — the Mirny subnet, spec L22 (its nickname is geographic only, `DR-13` L479–480); within Tepenia

**Tier 0b (strongly recommended, not blocking):**
- Temporal frame:                 INFERRED (from: the pass works at full Census I, `DR-16` L522; Census I is the size each city must be built
                                   to hold, `DR-4` L211–212; a pass captures a place at its height, orchestrator item 10). Straddles a
                                   threshold: spec L33 labels Census I "Pre-Orbital Era", spec L34 records no Census II row, yet the
                                   city's admitted function is a relay "to stay in contact with orbital structures" (spec L173) and the
                                   joint outpost ran on the national tower's grid (spec L205). Which side: see Q 102 (recommended: one
                                   document at the height, which includes the orbital-relay function).
- Epistemic horizon:              People here would know the sky above the site (spec L151, L213), the seed archive they keep (spec L3–L9),
                                   the highway and the airport outpost (spec L24, L203), and, if the height is orbital-era, the orbital
                                   structures they relay to (spec L173). Not yet happened at the height: the war that ended the outpost's
                                   power (spec L205, post-height, not used), and everything in the excluded post-war sections (L21, L227–247).

**Tier 1 (need ≥3):**  G2 physical (present) · G3 function (present) · G8 composition (present) · G4 founding (PARTIAL) ·
                        G5 network (PARTIAL) · G6 events (THIN) · G7 inspiration (deferred to Step 3) · G1 symbols (deferred, `DR-8`)
                        → count: 3 present + 2 partial = 5 usable. Independence caveat: G8 was chosen for G3 (spec L42, L173), so the
                        two are not independent (RF 101); G2, G3 and G4 remain three independent generators.
**Tier 2 (enriching):** absences — the infrastructure and relationship files the spec cites (not on this list; REQ 101); the parent's
                        currency and calendar (no admitted line); law (waits for the DCI, orchestrator item 12); sibling passes
                        (not read, ONE LOCATION law; terminal check only); inspiration picks (Step 3, `DR-144` L2072, `DR-146` L2090);
                        a map or adjacency list (no admitted line). Present: the parent's dominant language (`DR-100` L1669, item 1).
                        Prior pass on this location: exists (spec L222, L259 cite it) and is read LAST as a check, never an input.

**Tier 3 (optional particulars — none required; each one improves the result):**
- Known residents / arrivals / leavers:   arrivals: "scientists, astronomers, and communications specialists ... arrived" (spec L179) —
                                           PULL (drawn by the site's function). A person with an undetermined connection (spec L261) —
                                           RESERVED (Q 105). Two named placeholders (L222–223) — EXCLUDED (circular, and people's names
                                           are reserved). A neighbor's resident named at L258 — another location's lines, not used.
                                           No leaver; no one who stayed when others left. Evidence tier: arrivals are a class, typical.
- Known objects, vehicles, food, art:     the deep seed archive (spec L3–L9); ice cores (L214); fabrication-synthesis chambers built at
                                           the airport outpost (L203, never robots themselves); a buildable schematic engineered here
                                           (L207, FLAGGED, Q 104). No vehicle, food or art in admitted lines.
- Known buildings, routes, landmarks:     the observatory (L213); the ice core drill site (L214); the inherited station infrastructure
                                           (L169, `DR-24` L631); "altitude medical infrastructure" for humans (L215 — conflicts with the
                                           robot-only canon, RF 103); Hwy 37 and the Mountain Pass Airport waypoint (L24, L203).
- Known customs, laws, trades, slang:     LAW: human presence is forbidden as a safety measure (spec L91, L191) — a rule as a fossil of a
                                           problem (contract L269); enforcement and legal form wait for the DCI (orchestrator item 12).
                                           TRADES: astronomy, ice core science (L201); communications relay (L173); engineering (L203, L207).
                                           SLANG: none; the demonym at L259 is excluded (circular; brief forbids demonyms).
- Known deaths, memorials, incidents:     "no human population has survived at Kunlun" (L91) implies human deaths at the site, but the
                                           robot-only founding (Register L64) leaves whose deaths unclear — RF 103, Q 101. No memorial.
- Known grievances or alliances:          the joint outpost with the neighbor Ariun Nuur at the Mountain Pass Airport (L203) — an alliance,
                                           relation only (`DR-131` item 3 per orchestrator item 9).
- Concept art / images / maps:            none admitted.
- **Any known "first," "only," or "last":**  in-world: the comms reach to orbital structures, stated at L258 as an "only" — admitted as a
                                           capability stated flatly; its "only" is a comparison held for the terminal check (RF 105).
                                           "One of two deep seed archives" (L5) — the archive is admitted; the pairing is another
                                           location's line, not used. REAL-SITE "last" (L89, L169: the last major station before the war)
                                           is not an input (contract L337–338, `DR-28` D2–D3 L684–685).
- **Any known notable absence:**             no humans (L26, L91); no Census II (L34); almost no wind (L103); snow is a deposit, not weather
                                           (L108); no dedicated power at the outpost (L205).
- For each: looked up in canon? only in the admitted spec lines; the cited infrastructure and character files are not on this list
  (REQ 101, Q 104, Q 105). Evidence tier: all are typical-class facts except the person at L261 (notable-therefore-atypical).
  Changed a finding or ornamented one: not assessable at Step −1; recorded per item at use.

**Type-specific:**      Settlement (a city). NOT Installation: no city is typed Installation because a station stood at its coordinates
                        (`DR-28` D4, L686). Modifiers: none — not Ruined (the post-war Status is not an input, §C.8a), not Seasonal, not
                        Contested. No additional §2.5 inputs required.

**Ratification check (§6.3) — run on every input that already passed §6.1, second, never instead:**
- Files whose header or filename declares them suggestion / proposal / draft / opportunities / candidate / tracker / TENTATIVE / flagged:
  entry 6 (datasheet L3: "DRAFT — Tier C") — headers actually opened. Entries 1, 2, 4, 5: method and rulings; entry 5's Kunlun row
  carries Status ✅ (L64). Entry 3 sits in a ratified root (`Cities/Specs/`, contract L728) but carries line-level status words:
  "placeholder" (L193, L222, L223), "proposed" (L222, L223, L259), "TBD" (L201, L216, L235, L254, L255), "revisit items" (L179),
  "Unmarked background lore" (L207).
- EXCLUDED, never opened (rule 3a — Background-Lore vignettes / Course of Events): none is on the read list (confirmed against the
  list file). Spec L207 calls itself "background lore" but is a spec line, not a rule-3a file (Q 104).
- DEMOTED (other unratified material: readable as prompt, cannot ground a finding): entry 6, the datasheet (draft, citation-only, brief §0
  item 3); the per-nation share rows L54–77 (ADMITTED-DEMOTED by `DR-12` L474 — a different ground, recorded here for completeness).
- Findings resting ONLY on unratified material → REQUESTED, not PRODUCED: none at this step; nothing here rests only on entry 6.

**Reserved decisions in force for this pass:**  see §3, RESERVED rows R101–R114.

**Scope & configuration:**
- Written:            ALONE (default).
- Configuration:      EXCEPTIONAL — in what way: (a) a robot-only population with human presence forbidden (spec L26, L91); (b) the
                      composition was selected by a criterion (real-world space, astronomy and communications heritage of origin
                      nations, spec L42, L82) rather than population weighting; (c) a site at ~4,093 m with a mean of about −54 °C
                      (L25, L100). Findings that will depend on the exceptional property: anything about physiology, medical
                      infrastructure, the prohibition, founding arrival, who chose to come (pull), and every composition-based claim.
- Sibling set:        NONE in-run by law (one location on its own terms) — substitutes used: the place's own figures stated flatly,
                      real-world comparables (`DR-15` L506), and the generator-conflict method (orchestrator item 13).

**Provenance check:**
- Any input derived from this location's own prior output?              yes — spec L222, L223, L259, L260 cite this city's prior
                                                                          extrapolation; EXCLUDED. Possibly also L3–L13 (§6 below).
- Any input that is a prior culture-pass CONCLUSION about this place?  yes — spec L175, L185–195 (Character & Culture), and the
                                                                          characterizing clauses at L11–L13, L25, L207; removed or flagged.
- Canon read in the Step 0.4 triage order, culture files last?           yes — no culture file read; the spec's culture section was met
                                                                          in a whole-file read and is dispositioned EXCLUDED line by line.

**Sources that state their own limits:**  spec L145 (Avg High / Avg Low "derived and, as labeled, inverted"; Temp Range, Avg Precip,
Precip Probability "DERIVED, NOT MEASURED ... design-grade estimates, not data"); spec L79 (shares rounded; percentages of this city's
own robot population); `DR-12` L472 (no finding on a within-tier difference); `DR-100` L1669 item 5 (shares are national-origin shares,
not speaker counts; nation-to-language mapping is recalled, not verified); datasheet L4–L9 (bibliographic only, no range).
Confirmation: honored throughout this file; no within-tier claim is made.

**Verdict:** proceed — with five usable Tier 1 generators, two of them partial; G6 thin; G7 to Step 3; G1 deferred. Requests REQ 101–108
and questions Q 101–106 below.
```

## 3 · The four categories

### PROVIDED (by tier)

| # | Tier | Input | Value for Kunlun | Source line |
|---|---|---|---|---|
| P101 | 2.1 Tier 0 | Existence and designation | Kunlun; the name was kept | spec L1, L181 |
| P102 | 2.1 Tier 0 | Position | ~80°25'S, 77°07'E, Dome A; 4,093 m; East Antarctic Plateau | spec L20, L25, L89 |
| P103 | 2.1 Tier 0 | Population magnitude | 148,497 robots, 0 humans, Census I → Band 4; decomposition deferred | spec L26, L33; rulings L211–212, L234–237 |
| P104 | 2.1 Tier 0 | Parent | the Mirny subnet; Tepenia | spec L22 |
| P105 | 2.1b Tier 0b | Temporal frame | INFERRED: at its height, sized at Census I; straddles the orbital threshold (Q 102) | rulings L211–212, L522; spec L33–34, L173, L205 |
| P106 | 2.2 Tier 1 | Physical and environmental facts | altitude 4,093 m (effective approaching 5,000 m); mean about −54 °C; record −77.0 °C; winds 3–5 m/s; precipitation ~15–20 mm, ~90% retained; polar night ~Apr 18–Aug 26; midnight sun ~Oct 17–Feb 26; monthly table | spec L89, L91, L100–104, L108–111, L117–120, L124–145, L150–153 |
| P107 | 2.2 Tier 1 | Function / purpose | first an astronomy site, second a communications relay to orbital structures; ice core science; the deep seed archive kept for scientific cataloging; parent's need: the archive and the orbital comms reach | spec L3, L9, L173, L201, L213–214, L258 (capability clause only) |
| P108 | 2.2 Tier 1 | Founding condition | WHO: the neighbor's founding stock (Künnarantaiga and Mongolia) plus the Sinian Federation, robots' learned origin; WHY founders: relation (launched from Ariun Nuur via Hwy 37) and geography (the coast it faces); WHEN: after the treaty, date unknowable now; WITH WHAT: the inherited station infrastructure, records, research and equipment; WITHOUT WHAT: no admitted line | Register L64; rulings L807, L780 (superseded by L807), L522–523; spec L169, L179; rulings L631, L645, L661 |
| P109 | 2.2 Tier 1 | Network position | Hwy 37 (Mountain Cut Throughway); neighbors Ariun Nuur via the Mountain Pass Airport waypoint, and one more neighbor in the other direction (another location: not used); ~1,200 km+ from the subnet's nearest coastal city; access type ON; endpoint, not transit; volume: no admitted line | spec L23, L24, L27, L163 |
| P110 | 2.2 Tier 1 | Population composition | Primary: Sinian Federation alone (founding wave); Significant: 14 rows incl. the founding wave (Mongolia, Künnarantaiga); Notable: 9 rows; 24 rows; robot-only | spec L33, L36–40, L46, L54–79; rulings L1612; orchestrator item 4 |
| P111 | 2.2 Tier 1 | Defining events | THIN: the founding launch from the neighbor; the joint airport outpost; no dated event (histories after the ULM) | Register L64; spec L203; rulings L522 |
| P112 | 2.2 Tier 1 | Symbol assignment | deferred, not opened | rulings L397 |
| P113 | 2.2 Tier 1 | Real-world inspiration designation | not on this step's list; the whole list is researched at Step 3 | rulings L2072, L2090 |
| P114 | 2.3 Tier 2 | Existing scattered canon | the spec only; cited infrastructure files not admitted here | no admitted line (REQ 101) |
| P115 | 2.3 Tier 2 | Parent's determined properties | language: Hawaiian (later the national language) dominant; supporting tier = groups within 12 points of the largest (computed at Step 0); currency, calendar: no admitted line; law: waits for the DCI | rulings L1669; orchestrator items 6, 12 |
| P116 | 2.3 Tier 2 | Sibling set | none in-run (terminal check only) | brief §2; orchestrator item 13 |
| P117 | 2.3 Tier 2 | Inspiration picks | Step 3; every row researched | rulings L2072, L2090 |
| P118 | 2.3 Tier 2 | Prior passes on this location | exist (cited at spec L222, L259); read last as a check only | contract L629–631 |
| P119 | 2.3 Tier 2 | Physical/spatial layout | no admitted line | — |
| P120 | 2.4 Tier 3 | Particulars | as in the §7 checklist above | spec L3–L9, L91, L169, L179, L203, L207, L213–215, L258, L261 |
| P121 | 2.5 | Type-specific | Settlement; no Installation typing | rulings L686 |

### RESERVED

| # | Reserved matter | Why reserved | Source line |
|---|---|---|---|
| R101 | Proper names of people (placeholders at L222–223, L260) | standing rule: role placeholders only | contract L405 |
| R102 | The official in-fiction name | not open in admitted lines; the name was kept | contract L406; spec L181 |
| R103 | Faith, holidays and the pilgrimage material (L175, L193, L195) | after the cultural synthesis | orchestrator item 12 (`DR-140` items 2–3) |
| R104 | Dishes, music, dress, games, slang, drinking scene | wait for the cultural synthesis | orchestrator item 12 |
| R105 | Government, justice, law, incl. how the human prohibition is enforced | wait for the DCI | orchestrator item 12 |
| R106 | Founding dates and histories | after the ULM | rulings L514–523 |
| R107 | Symbol pair (G1) | deferred to Phase 10 | rulings L397–399 |
| R108 | Spreads and sub-locations (Band 4 decomposition) | deferred until all 38 cities finish ULM, CST and RWBEM | rulings L234–237 |
| R109 | Whether the cold record is held or contested in lore (L152, L255) | left "TBD" for the national lore — the developer's | spec L152, L255 |
| R110 | DLC design: the observatory-archive deliverable, reachability, hooks, gameplay notes (L155–163, L254, L258) | game design is the developer's; not a place attribute | spec L254, L258; contract L409 |
| R111 | The nature of the person's connection at L261 | "exact nature not yet determined" by the developer | spec L261 |
| R112 | The robot-only vs human-founding contradiction (L91, L179, L215) | two canon statements disagree; a culture pass must not adjudicate | contract L408; RF 103 |
| R113 | Developer-vision notes | not an input at any step | rulings L439–446 |
| R114 | End-of-life practice for a robot-only city | the standing canon-level example; write around it | contract L407 |

### PRODUCED (always Proposed:)

| # | Output | Source line |
|---|---|---|
| D101 | The four-quadrant capability profile, its shape and deficit addresses | contract L426 |
| D102 | All eleven phases' content, at Census I, with Band 4 declared and its distributional analysis deferred | contract L427; rulings L248–251 |
| D103 | Named institutions, practices, places and things (never people's names) | contract L428–429 |
| D104 | New institutions where the analysis produces one | contract L430–431 |
| D105 | In-run differentiation by real-world comparables and the generator-conflict method only | orchestrator item 13; rulings L506 |
| D106 | QA and Review Panel blocks | contract L433 |
| D107 | Input requests (REQ 101–108) | contract L434, L441–451 |
| D108 | Recorded nulls: G6 thin; no layout; no vehicle, food or art particulars; no defined access-type meaning | contract L435 |

### REQUESTED

| # | Request | Source line |
|---|---|---|
| REQ 101–108 | See §8, REQ 101–108 (each with the four parts: what, which phase, what was done, sensitivity) | contract L441–448 |

## 4 · The generator table

| G | Source address and lines | Status | Why |
|---|---|---|---|
| G1 Symbol pair | `City_Symbol_Assignments.md` — NOT OPENED | deferred | `DR-8` L397: not opened, not cited, not corroboration; reconciled at Phase 10 (L399) |
| G2 Physical | spec L20, L25 (altitude clause), L89 (physical clauses), L91 (physiology clauses), L100–103, L104 (amount), L108–111, L114 (physical clauses), L117–120, L126–145, L150–153 (physical clauses) | present | full measured climate set with stated limits (L145); site qualities (calm, dry, stable air; old deep ice) are physical facts and stay (`DR-28` D3, L685) |
| G3 Function | spec L3, L9 (archive, cataloging), L173 (astronomy first, comms relay second), L201 (astronomy, ice core science), L203 (joint chamber outpost), L213–214, L258 (orbital comms capability clause) | present | what the place is for is stated; what the parent needs from it (archive, orbital comms) is stated at L5 and L258 in part. Caveat: the archive's reason may be self-originated (§6 row 2); research is inherited, never "continuous heritage" (`DR-26` L663) |
| G4 Founding | Register L64; rulings L807 (and L780, superseded); spec L169, L179; rulings L631, L645, L661 | PARTIAL | who (Register) and why-these-founders (relation and geography) present; with what (inherited infrastructure, records, research, equipment) present; when is unknowable now (L523); without what absent; the founding narrative at L179 conflicts with the robots' immunity to altitude (RF 103) |
| G5 Network | spec L22, L23, L24, L27, L163, L203, L205 (relation clause) | PARTIAL | direction and neighbors present; carrying what volume absent (contract L198); access type ON undefined in admitted lines (REQ 101, REQ 104) |
| G6 Defining event | Register L64 (launch from the neighbor); spec L203 (the joint outpost) | THIN | no dated event is admissible: histories and dates come after the ULM (L512–523); the war's ending of the outpost's power (L205) is post-height; the treaty draft's articles may be used only tagged `[treaty draft]` (orchestrator item 13), none on this list |
| G7 Inspiration | `Cities/Inspirational-Influences.md` and `candidates/Kunlun.md` — not on this list | deferred | designation is supplied, research is Step 3's own work (contract L99); the whole list, every row (`DR-144` L2072, `DR-146` L2090); a full generator for every city (orchestrator item 11) |
| G8 Composition | spec L33–34, L36–40, L42, L46, L54–79, L82 (Option A clause); rulings L1612; orchestrator items 1, 3, 4, 7, 8 | present | tiers and totals are the information; within-tier differences are not (`DR-12` L472); not independent of G3, because the rows were chosen for the function (RF 101) |

## 5 · The spec's line dispositions (`Specs/Mirny subnet/Kunlun.md`, 261 lines)

Disposition key: ADMITTED (usable as stated) · EXCLUDED (not an input, by the rule named) · FLAGGED (admitted only in the part named; the
rest of the line is not used, for the reason named) · DEMOTED (readable; cannot ground the finding type named) · INERT (blank, rule,
separator, or an empty blockquote line).

| Lines | Disposition | Generator(s) | Reason, with the ruling or rule |
|---|---|---|---|
| L1–L1 | ADMITTED | Tier 0 | designation |
| L2–L2 | INERT | — | blank |
| L3–L3 | ADMITTED | G3 | the seed archive heading, a developer ruling; tag possibly self-originated (contract §6.1b L596; §6 row 2) |
| L4–L4 | INERT | — | empty blockquote line |
| L5–L6 | FLAGGED | G3 | Kunlun's own archive admitted; the clauses naming two other locations' collections not used (orchestrator item 9, `DR-131` item 3) |
| L7–L7 | FLAGGED | G2 | "highest and coldest site" admitted as physical fact; "the better vault ... of the two" is a comparison with another location, not used (brief §2, ONE LOCATION) |
| L8–L8 | INERT | — | empty blockquote line |
| L9–L9 | ADMITTED | G3 | the archive's reason: scientific cataloging (orchestrator item 5); tag as for L3 |
| L10–L10 | INERT | — | empty blockquote line |
| L11–L13 | FLAGGED | G3, G8 | "the seeds are one more catalog" admitted with the tag; "consistent with everything else about this city" and "entire civic purpose" are characterizations, not attributes (contract §6.1 L490–496); "19-nation" is stale against 24 rows (rulings L1612; §7 row 9) |
| L14–L14 | INERT | — | empty blockquote line |
| L15–L17 | EXCLUDED | — | another location's motive and a contrast with it (brief §2; orchestrator item 9) |
| L18–L19 | INERT | — | blank |
| L20–L20 | ADMITTED | G2 | coordinates and site; the real station and its operator are a coordinate only (`DR-19` L552, `DR-24` L631) |
| L21–L21 | EXCLUDED | — | post-war `Status:` field (brief §2, §C.8a) |
| L22–L22 | ADMITTED | parent, G5 | the Mirny subnet; its nickname is geographic only (`DR-13` L479–480) |
| L23–L23 | ADMITTED | G5 | access type ON (meaning not defined in admitted lines: REQ 104) |
| L24–L24 | FLAGGED | G5 | Hwy 37, the Mountain Pass Airport waypoint, the neighbor Ariun Nuur, and ~1,200 km+ to the subnet's nearest coastal city admitted as relation; the route's further segments, the second neighbor and the coastal city's name not used (orchestrator item 9; brief §2 allows "the one neighbor"; Q 103); the correction history is file housekeeping |
| L25–L25 | FLAGGED | G2, G3, G8 | 4,093 m and the composition re-ruling (`DR-85`, Option A) admitted; "highest-elevation city in Tepenia" and "the only ... city whose composition reflects ..." are rankings, not used in-run (ONE LOCATION law, terminal check); the closing clause comparing with another location not used |
| L26–L26 | ADMITTED | Tier 0, G8 | Census I figure (`DR-4` L211–212) |
| L27–L27 | FLAGGED | G5 | "endpoint destination rather than a transit location" admitted as network position; the gameplay reachability question is the developer's (R110) |
| L28–L30 | INERT | — | blank, rule, blank |
| L31–L31 | ADMITTED | G8 | heading |
| L32–L32 | INERT | — | blank |
| L33–L34 | ADMITTED | Tier 0, G8 | Census I; Census II a verified absence; the parenthetical history is context only (`DR-16` L522) |
| L35–L35 | INERT | — | blank |
| L36–L36 | ADMITTED | G8 | tier table header |
| L37–L37 | INERT | — | table separator |
| L38–L40 | ADMITTED | G8 | tiers are the information (`DR-12` L472) |
| L41–L41 | INERT | — | blank |
| L42–L42 | ADMITTED | G8 | source note; the heritage criterion is how rows were chosen, never a trait of residents (RF 102) |
| L43–L43 | INERT | — | blank |
| L44–L44 | ADMITTED | G8 | heading |
| L45–L45 | INERT | — | blank |
| L46–L46 | ADMITTED | G8 | current table's provenance: Option A, today's names (`DR-94` item 3, rulings L1612) |
| L47–L47 | INERT | — | blank |
| L48–L48 | EXCLUDED | — | marks the earlier table's note as history; superseded |
| L49–L49 | INERT | — | blank |
| L50–L50 | EXCLUDED | — | superseded 2026-07-06 method (labeled history by L48; the weights "no longer produce the figures", L79) |
| L51–L51 | INERT | — | blank |
| L52–L52 | ADMITTED | G8 | per-nation table header |
| L53–L53 | INERT | — | table separator |
| L54–L77 | DEMOTED | G8 | per-nation rows: ADMITTED-DEMOTED, readable, cannot ground a within-tier finding (`DR-12` L474); tier membership stands |
| L78–L78 | INERT | — | blank |
| L79–L79 | ADMITTED | G8 | the tier-label rule; drawn tiers stand as relabeled (orchestrator item 8) |
| L80–L80 | INERT | — | blank |
| L81–L82 | FLAGGED | G8 | the Option A amendment and the exact total admitted; the 2026-07-06 tiering rationale is history of a superseded arrangement; its per-nation credential reasons are the selection criterion only, never a characterization (`DR-7` L354 by analogy, `DR-19` L552; RF 102) |
| L83–L86 | INERT | — | blank, blank, rule, blank |
| L87–L87 | ADMITTED | G2 | heading |
| L88–L88 | INERT | — | blank |
| L89–L89 | FLAGGED | G2 | elevation and the site's physical qualities (calm, dry, stable air; old, deep ice; edge of habitability) admitted; the real station's establishment year and builder are infrastructure facts only (`DR-24` L631); "the last major ... station established before the first global war" is the real site's history, not an input (contract L337–338; `DR-28` D2–D3 L684–685); the station's reasons for choosing the site are site history (`DR-28` D3) |
| L90–L90 | INERT | — | blank |
| L91–L91 | FLAGGED | G2, G8 | the physiology at 4,093 m and the 2026-07-05 resolution (no human population, human presence forbidden as a safety measure, 0 humans / 148,497 robots) admitted; "the human founding population would have faced ..." conflicts with the robots' learned-origin founding (Register L64) — finding site, not adopted (RF 103) |
| L92–L92 | INERT | — | blank |
| L93–L93 | FLAGGED | G8 | the 2026-11-02 update clause (Option A, 24 rows) admitted; the superseded "three space-superpower nations" sentence not used |
| L94–L94 | INERT | — | blank |
| L95–L95 | ADMITTED | G2 | heading |
| L96–L96 | INERT | — | blank |
| L97–L97 | FLAGGED | G2 | "Dome A / Kunlun climate data is limited" admitted as a limit; the instruction to cross-reference other locations' data not used (ONE LOCATION) |
| L98–L98 | INERT | — | blank |
| L99–L99 | FLAGGED | G2 | "polar desert" admitted; comparisons with other locations and "the highest and potentially coldest ... in Tepenia" not used in-run |
| L100–L103 | ADMITTED | G2 | measured mean, range, record extremes, winds (stated flatly; the continent-wide wind comparison is a real-world comparable, `DR-15` L506) |
| L104–L104 | FLAGGED | G2 | ~15–20 mm admitted; "the driest location in Tepenia" is a ranking, not used in-run |
| L105–L105 | INERT | — | blank |
| L106–L106 | ADMITTED | G2 | heading |
| L107–L107 | INERT | — | blank |
| L108–L111 | ADMITTED | G2 | precipitation regime: falls ~20 mm, lands ~18 mm, ~90% retention |
| L112–L112 | INERT | — | blank |
| L113–L113 | ADMITTED | G2 | heading (cold, not wind) |
| L114–L114 | FLAGGED | G2 | cold and altitude as the hazard, air movement near irrelevant, no clear-sky whiteout admitted; "one of the few where that is true" is a ranking, not used; the parenthetical "(persistent katabatic drainage)" contradicts "above the katabatic regime rather than in it" (RF 110) |
| L115–L115 | INERT | — | blank |
| L116–L116 | EXCLUDED | — | pointer to a 37-city comparison file (ONE LOCATION law; not on the list) |
| L117–L120 | ADMITTED | G2 | polar night, midnight sun, solstice daylight |
| L121–L121 | INERT | — | blank |
| L122–L122 | ADMITTED | G2 | heading |
| L123–L123 | INERT | — | blank |
| L124–L124 | ADMITTED | G2 | table header |
| L125–L125 | INERT | — | table separator |
| L126–L137 | ADMITTED | G2 | monthly rows; columns carry their own limits (L145): Mean measured; Avg High / Avg Low inverted and derived; precipitation columns design-grade |
| L138–L138 | INERT | — | blank |
| L139–L139 | ADMITTED | G2 | record-extremes provenance |
| L140–L141 | INERT | — | blank |
| L142–L142 | ADMITTED | G2 | NCEI supplement provenance |
| L143–L144 | INERT | — | blank |
| L145–L145 | ADMITTED | G2 | column provenance and stated limits (contract §6 "Scoped", L465) |
| L146–L147 | INERT | — | blank |
| L148–L148 | ADMITTED | G2 | heading |
| L149–L149 | INERT | — | blank |
| L150–L150 | ADMITTED | G2 | human physiology at the altitude (grounds the prohibition) |
| L151–L151 | FLAGGED | G2 | exceptional stability, still, cold, dry air admitted; "one of the most extraordinary visual experiences in Tepenia" is a ranking and an interpretation, not used |
| L152–L152 | FLAGGED | G2 | the satellite-suggested ~−93 °C admitted as a real-world figure to verify at Step 3; the contest with another location's record not used; the lore question is reserved (R109) |
| L153–L153 | FLAGGED | G2 | "the air is essentially devoid of moisture" admitted; the comparison with other locations not used |
| L154–L154 | INERT | — | blank |
| L155–L158 | EXCLUDED | — | gameplay notes: how a human player is debuffed is the game layer, not a place attribute (contract §6.1 admissible column is attributes, L490–499); L158's "if any remains" is superseded by L91's resolution; physical content is admitted at L91, L150 |
| L159–L159 | FLAGGED | G3 | the observatory's deep-space access admitted; "one of the few locations in Tepenia" is a comparison, not used; "what has been seen ... since the exile era" is an open question (R110) |
| L160–L162 | EXCLUDED | — | Hardcore Mode mechanics: game layer, as L155–158; L162 also ranks against another location |
| L163–L163 | FLAGGED | G5 | total supply isolation, crossing >1,200 km from any coastal city, admitted as network fact; its game-mode framing not used |
| L164–L166 | INERT | — | blank, rule, blank |
| L167–L167 | ADMITTED | G4 | heading |
| L168–L168 | INERT | — | blank |
| L169–L169 | FLAGGED | G4 | settled after the treaty, on the inherited station infrastructure, admitted (`DR-24` L631); "the last major ... station ... before the first global war" and the station's age in 2564 are the real site's history, not an input (contract L337–338; `DR-28` D2, L684) |
| L170–L170 | INERT | — | blank |
| L171–L171 | ADMITTED | G4 | heading |
| L172–L172 | INERT | — | blank |
| L173–L173 | FLAGGED | G3, G8 | function admitted: first an astronomy site, second a communications relay using the thin, stable atmosphere to reach orbital structures; the count "19 ... nations" is stale against 24 rows (§7 row 9); "self-selected", "not a demographic accident" are characterizations, not used; the citation of a memory file is not followed |
| L174–L174 | INERT | — | blank |
| L175–L175 | EXCLUDED | — | rests on the Character & Culture section (a prior conclusion, contract §6.1d L624–627) and on faith (orchestrator item 12); "over centuries" is history (`DR-16` L512–523) |
| L176–L178 | INERT | — | blank, rule, blank |
| L179–L179 | FLAGGED | G4, G8 | founders admitted as on the Register (L64; rulings L807); arrivals of scientists, astronomers and communications specialists admitted (pull); "the founding community ... discovered almost immediately that the altitude was going to be the defining constraint" conflicts with robots being unaffected (L91) — finding site, not adopted (RF 103); the line's own note that other passages are "revisit items" is recorded (§6 row 4) |
| L180–L180 | INERT | — | blank |
| L181–L181 | ADMITTED | Tier 0 | keeping a station's name is a naming fact only (`DR-28` D2, L684) |
| L182–L184 | INERT | — | blank, rule, blank |
| L185–L185 | EXCLUDED | — | heading of a conclusions section (contract §6.1d L624–627) |
| L186–L186 | INERT | — | blank |
| L187–L187 | EXCLUDED | — | culture conclusion ("Kunlun's culture is the culture of ...") (contract §6.1 L490–496) |
| L188–L188 | INERT | — | blank |
| L189–L189 | EXCLUDED | — | culture conclusion ("its real character ... a specific kind of intensity") |
| L190–L190 | INERT | — | blank |
| L191–L191 | ADMITTED | G8 | a fact, not a conclusion: no human population; human presence forbidden for safety (duplicates L91) |
| L192–L192 | INERT | — | blank |
| L193–L193 | EXCLUDED | — | reputation ("nationally known for") is an interpretation; its facts are admitted at L25, L89, L213; the religion clause waits (orchestrator item 12) |
| L194–L194 | INERT | — | blank |
| L195–L195 | EXCLUDED | — | faith (orchestrator item 12, `DR-140`); comparison with other locations; the "kept the city from being entirely abandoned" clause is post-war framing |
| L196–L198 | INERT | — | blank, rule, blank |
| L199–L199 | ADMITTED | G3 | heading |
| L200–L200 | INERT | — | blank |
| L201–L201 | ADMITTED | G3 | astronomy, ice core science, self-sufficiency; "Full detail TBD" recorded as a null |
| L202–L202 | INERT | — | blank |
| L203–L203 | ADMITTED | G3, G5 | the joint chamber outpost at the Mountain Pass Airport with Ariun Nuur: a shared thing Kunlun is named in (orchestrator item 9); robots never made there |
| L204–L204 | INERT | — | blank |
| L205–L205 | FLAGGED | G3, G5 | the outpost had no dedicated power and ran on residual overflow from the national tower's grid (relation, admitted; the tower referred to by role only, `DR-143` item 4); its ending by the war is post-height, not used; the cited energy file is not on the list |
| L206–L206 | INERT | — | blank |
| L207–L207 | FLAGGED | Tier 3 | "Kunlun's own engineering capacity" turned a paper design into a buildable schematic: admitted only as a bare Tier 3 particular pending Q 104; the design's origin and build site are other locations' lines, not used; "consistent with Kunlun's own established science-first character" and "the city as a whole is not ... invested" are characterizations, not used; the character file is not on the list |
| L208–L210 | INERT | — | blank, rule, blank |
| L211–L211 | ADMITTED | G3 | heading |
| L212–L212 | INERT | — | blank |
| L213–L213 | FLAGGED | G3 | the observatory using Dome A's stability admitted; "potentially the best ground-based observatory in Tepenia" is a ranking, not used; what it observed is open (R110) |
| L214–L214 | ADMITTED | G2, G3 | the ice core drill site; "some of the oldest ice on Earth" is a real-world physical fact |
| L215–L215 | FLAGGED | Tier 3 | "systems developed to keep a human population alive" conflicts with the robot-only canon (L91, L191) — canon drift, a finding site (contract L360–362); not adopted (RF 103, Q 101); "likely more sophisticated than anywhere else" is a ranking |
| L216–L216 | ADMITTED | — | a recorded null ("Additional locations: TBD") |
| L217–L219 | INERT | — | blank, rule, blank |
| L220–L220 | EXCLUDED | — | heading of a section built from the city's own prior extrapolation |
| L221–L221 | INERT | — | blank |
| L222–L223 | EXCLUDED | — | circular: cites this city's own prior extrapolation (contract §6.1 L470–476); people's names are reserved (contract L405) |
| L224–L226 | INERT | — | blank, rule, blank |
| L227–L227 | EXCLUDED | — | `## Connection to ...` section heading (brief §2, §C.8a) |
| L228–L228 | INERT | — | blank |
| L229–L229 | EXCLUDED | — | same section (§C.8a) |
| L230–L230 | INERT | — | blank |
| L231–L231 | EXCLUDED | — | same section (§C.8a); the highway relation is admitted from L24 instead |
| L232–L232 | INERT | — | blank |
| L233–L233 | EXCLUDED | — | same section (§C.8a) |
| L234–L234 | INERT | — | blank |
| L235–L235 | EXCLUDED | — | same section (§C.8a); about another location's possible community |
| L236–L238 | INERT | — | blank, rule, blank |
| L239–L239 | EXCLUDED | — | `## Current Status` heading (§C.8a) |
| L240–L240 | INERT | — | blank |
| L241–L241 | EXCLUDED | — | post-war status (§C.8a) |
| L242–L244 | INERT | — | blank, rule, blank |
| L245–L245 | EXCLUDED | — | `## Legacy` heading (§C.8a) |
| L246–L246 | INERT | — | blank |
| L247–L247 | EXCLUDED | — | legacy (§C.8a) |
| L248–L250 | INERT | — | blank, rule, blank |
| L251–L251 | ADMITTED | — | heading |
| L252–L252 | INERT | — | blank |
| L253–L253 | EXCLUDED | — | post-war habitation question (§C.8a); answered for the height by L26, L91 |
| L254–L254 | FLAGGED | Tier 3 | the observatory's archive admitted as a particular (a record kept here); its content and the DLC deliverable are the developer's (R110); the post-war debris option and the tower's name not used (`DR-143` item 4) |
| L255–L255 | FLAGGED | G2 | the satellite figure admitted as for L152; the record contest with another location not used; lore reserved (R109) |
| L256–L256 | EXCLUDED | — | about another location's possible community (orchestrator item 9; the Connection section's topic, §C.8a) |
| L257–L257 | ADMITTED | G8 | the founding federation is deliberately underdeveloped: a stated limit on what the stock can tell the pass (composition names the stock; time and place produce the culture) |
| L258–L258 | FLAGGED | G3, G5 | admitted: Kunlun's comms infrastructure can reach orbital structures (stated flatly; the "only" goes to the terminal check, RF 105); the route in via Ariun Nuur on Hwy 37 (relation); the DLC hook, the other location's resident and findings, and the optional threads are game design (R110) and other locations' lines, not used |
| L259–L260 | EXCLUDED | — | circular (the city's own prior extrapolation); L259 is a demonym (brief §2); L260 names are reserved (contract L405) |
| L261–L261 | FLAGGED | Tier 3 | a person has some personal connection to Kunlun, nature undetermined: recorded as a reserved particular (R111, Q 105); the character file is not on the list |

COVERAGE: Kunlun.md 1-261, no gaps, no overlaps

## 6 · Provenance check (contract §6.1 and §6.3)

| # | Admitted source / line | Issue | Disposition |
|---|---|---|---|
| 1 | spec L222, L223, L259, L260 | derived from this city's own prior culture-pass output (`Kunlun_Full_Extrapolation.md`) — circular (contract L470–476) | EXCLUDED; that file is read LAST, as a check, never as input (contract L629–631) |
| 2 | spec L3–L13 (seed archive; reason "scientific cataloging") | developer ruling (CGRM, 2026-09-02), but L11 justifies the reason as "consistent with everything else about this city", which points to an earlier character read; shared canon also cites it as a precedent (orchestrator item 5, `DR-52` item 1) — the §6.1b migration shape | ADMITTED, tagged POSSIBLY [SELF-ORIGINATED] (contract L596–597): every finding resting on the archive's *reason* is corroboration, not independent derivation; the archive's existence is not affected (Q 106) |
| 3 | spec L42, L82, L173 (composition chosen for function) | G8 is downstream of G3 by construction — not circular to a culture pass, but not an independent generator | ADMITTED; recorded as RF 101 |
| 4 | spec L179 ("other passages in this file were written around the earlier founding and are revisit items") | the file declares some of its own passages stale without naming them | the lines conflicting with the Register (L91 founding clause, L175, L187, L215) are FLAGGED or EXCLUDED above; ratification of the rest stands by root (contract L728) |
| 5 | spec L175, L185–L195 | prior culture conclusions inside a ratified-root file (contract §6.1d L624–627) | EXCLUDED line by line |
| 6 | spec L207 | self-labeled "Unmarked background lore"; not a rule-3a file; status unclear | FLAGGED, bare particular only; Q 104 |
| 7 | spec L193, L222, L223 ("placeholder"), L222, L223, L259 ("proposed") | unratified status words inside a ratified root | EXCLUDED on other grounds (faith; circularity; names) |
| 8 | entry 6, the datasheet | "DRAFT — Tier C" (L3), citation-only | DEMOTED: never replaces a primary read; differences in §7 |
| 9 | rulings L780 (`DR-34` row) | "Depends on [the launching community's] final ruling"; names the launching community under a designation that differs from the spec and the Register | superseded by L807 and Register L64 (✅); L780 not used for the founders' names |
| 10 | Register L64 basis "geography (the coast it faces is the Sinian Federation's nearest; gap 1)" | founders stand on geography and access, never on the station (`DR-19` L552) | ADMITTED; the real station's operator is a coordinate only, and the founding federation's lead is the developer's ruled joint agreement (orchestrator item 4), not the station |

## 7 · Where the datasheet (entry 6) differs from a live source

| # | Datasheet line | Live line | Governs |
|---|---|---|---|
| 1 | L18: `## Connection to ...` at "L216–224" | spec L227–235 | live |
| 2 | L19: `## Current Status` at "L228–230" | spec L239–241 | live |
| 3 | L20: `## Legacy` at "L234–236" | spec L245–247 | live |
| 4 | L21: Economy "3rd paragraph (L194) — the first two paragraphs are admissible" | spec: the 3rd paragraph is L205; the section has a 4th paragraph, L207 (background-lore engineering line), which the datasheet does not mention | live (L205 FLAGGED; L207 FLAGGED, Q 104) |
| 5 | L23–L25: Founding Population Resolution "(L160–170)", founders line "L168", quoting its pre-correction wording | spec L171–181; the founders line is L179, corrected to the Register's ruling | live |
| 6 | L25–L26: `## Founding` "(L156–158)" | spec L167–169 | live |
| 7 | L4: "Kunlun's own ULM pass has NOT started. No Step −1 has run" | brief L1: Kunlun's Step −1 is running 2026-11-29 | live (the datasheet's status is stale) |
| 8 | L11–L21: the exclusion box lists only later-era sections | the live spec also carries circular lines (L222, L223, L259, L260), conclusions (L175, L185–195), faith (L193, L195), game-layer notes (L155–163) and another location's motive (L15–17) | live (dispositioned in §5) |
| 9 | L39 restates spec L25 (matches) — but the spec it reflects gives a count of 19 nations at L173 and "19-nation" at L11 | spec L54–77 has 24 rows; rulings L1612: "Kunlun now has 24 rows" | live: the 24-row table and `DR-94` govern; the "19" wording in the spec is stale (RF 109) |

Live-against-live, recorded here for the merge: rulings L780 vs L807 and Register L64 on the founders (row 9 of §6; L807 and L64 govern).
Not checkable at this step: datasheet L42's "cross-verified against `Official_Population_Census.md` — exact match" (the census is not on
this list).

## 8 · Reserved findings, requests and questions

### Reserved findings (RF) — numbered findings, not adopted here (contract L414–417)

- **RF 101 — G8 is not independent of G3.** The composition was re-derived around the function (spec L42, L173), so a composition finding
  that "agrees with" the function is construction, not corroboration. It would decide how much weight G8 carries in the capability
  profile. Not adopted here; recorded so the profile counts G2, G3 and G4 as its three independent generators.
- **RF 102 — the selection criterion is not a trait.** Rows were chosen by their origin nations' real-world space, astronomy and
  communications heritage (spec L42, L82). Robots learn culture by immersion after coming online (`DR-11` L450–458), no tradition crosses
  a gap (`DR-25` L645–646), and an origin's character is never inferred from material or operators (`DR-7` L354). It would decide whether
  any finding may say residents are astronomers "by heritage". Not adopted: the admissible form is that arrivals were drawn by the site's
  function (pull, spec L179), never that they carry a national professional lineage.
- **RF 103 — robot-only canon against human-founding lines.** Spec L91 ("the human founding population would have faced continuous
  physiological stress"; "no human population has survived"), L179 (the founding community discovered the altitude was the defining
  constraint) and L215 (systems to keep a human population alive) sit against the Register's robot founding (L64), the robots' immunity
  to the altitude (L91: "a robot is unaffected"), 0 humans at Census I (L26) and orchestrator items 1–3. Both-are-true test (contract
  L360–362): one property producing both would be an early human presence that ended before or at the founding — but that is history
  (`DR-16`) and the developer's call. Not adopted. Q 101.
- **RF 104 — the seed archive's reason may be self-originated.** See §6 row 2. It would decide whether the archive's "record" motive can
  ground a finding on its own. Not adopted as independent evidence. Q 106.
- **RF 105 — an in-world "only".** Spec L258: Kunlun can reach orbital structures by its comms infrastructure, stated as the only city
  that can. Contract L332–335 treats an in-world "only" as differentiation handed over; the one-location law moves the comparison to the
  terminal check. Adopted in-run only as a flat capability; the "only" is not adopted.
- **RF 106 — the temporal threshold.** Census I is labeled pre-orbital (L33) and no Census II exists (L34), yet the function relays to
  orbital structures (L173) and the outpost drew on the national tower's grid (L205). It would decide which side of the orbital threshold
  the pass is written on (contract L182–186: two eras are two documents). Not adopted. Q 102.
- **RF 107 — the cold record.** L152 and L255 leave the record question to lore; the satellite figure (~−93 °C) is a real-world input for
  Step 3 to verify. The contest is with another location and is not used. Reserved (R109).
- **RF 108 — the pilgrimage and the faith.** L175, L193 and L195 make the site a holy place and suggest the devotees kept it inhabited.
  It would decide the city's religious standing; it waits for the stage after the cultural synthesis (orchestrator item 12). Not adopted.
- **RF 109 — stale count.** "19 nations" (spec L11, L173) against 24 rows (L54–77; rulings L1612). It would decide nothing structural
  (24 rows is a rename and split, not new nations), but it should not be quoted. Not adopted.
- **RF 110 — internal climate inconsistency.** Spec L114 says the site sits above the katabatic regime "rather than in it" and then
  parenthesizes "(persistent katabatic drainage)". It would decide the wind finding; L103 (winds 3–5 m/s, a wind minimum) supports
  "above". Not adopted until Step 3 research checks it.
- **RF 111 — climate columns are partly derived.** L145: Avg High / Avg Low are inverted and derived; precipitation columns are
  design-grade estimates. It would decide any finding built on daily range or precipitation probability. Recorded as a limit.

### Requests (REQ) — four parts each (contract L441–448)

- **REQ 101 — the infrastructure and relationship files.** Missing: `Highways.md`, `Airports.md`, `Energy_Grid_Failure_Rationale.md`,
  `City_Relationship_Database.md`, cited by spec L24, L203, L205. Phase blocked: Phase 5 (network) and G5 run thinner. Done instead:
  network admitted from Kunlun's own lines only. Sensitivity: traffic volume and the outpost's scale would change G5 from PARTIAL to
  present (orchestrator item 11 says these files may ground findings; they belong on the list of the step that uses G5).
- **REQ 102 — the whole inspiration-picks list.** Missing at this step: the official picks and every candidate row. Phase blocked: Step 3
  and every phase G7 feeds (runs-thinner until done). Done instead: G7 deferred. Sensitivity: high; the picks are a full generator
  (orchestrator item 11; `DR-146` L2090).
- **REQ 103 — arrival mode for a robot-only founding.** Missing: how a founding wave of robots reached and began the city (launched from
  the neighbor via Hwy 37, Register L64, but by what means and with what), and "without what" (contract L197). Phase blocked: Phase 2 and
  Phase 4 run thinner. Done instead: G4 PARTIAL. Sensitivity: decides whether founding hardship was the cold and distance (robots) or the
  altitude (humans), RF 103.
- **REQ 104 — the meaning of "Access type: ON".** Missing: a definition (spec L23). Phase blocked: Phase 5 runs-thinner. Done instead:
  admitted as a label only. Sensitivity: low to moderate.
- **REQ 105 — the parent's currency and calendar.** Missing: no admitted line. Phase blocked: Phase 7 runs-thinner. Done instead: none
  assumed. Sensitivity: low at Step −1.
- **REQ 106 — volume on Hwy 37 and at the airport waypoint.** Missing (contract L198). Phase blocked: Phase 5 runs-thinner. Done instead:
  direction only. Sensitivity: decides how isolated daily life is.
- **REQ 107 — the human-prohibition's legal form.** Missing: who forbids and how (spec L91). Phase blocked: none now (law waits for the
  DCI). Done instead: the prohibition admitted as a fact. Sensitivity: affects visitors, the neighbor relation and the outpost.
- **REQ 108 — to the orchestrator: the span count.** The brief says entry 4 has fifteen spans; the list has fourteen. Phase blocked: none.
  Done instead: read the fourteen listed spans exactly. Sensitivity: if a fifteenth span was meant (for example a ruling the orchestrator
  summarized in §4), this reader did not read it.

### Questions for the developer (Q), each with a recommended answer

- **Q 101 — Were there ever humans at the founding?** Spec L91, L179 and L215 imply a human founding population; the Register (L64) and
  `DR-34` make the founders robots. Recommended answer: robots only from the founding; the three human-founding phrasings are among the
  "revisit items" L179 already names, and the pass writes around them.
- **Q 102 — Which side of the orbital threshold is Kunlun written on?** Recommended answer: one document at the city's height (orchestrator
  item 10), sized at Census I (`DR-4`), which includes the orbital comms relay; the pre-orbital label on Census I is a census-era name, not
  a frame for this pass.
- **Q 103 — One neighbor or two?** The brief allows "the one neighbor on that highway"; spec L24 gives two direct neighbors. Recommended
  answer: name Ariun Nuur (the founding relation, Register L64, and the airport outpost, L203) and refer to the other only as "a neighbor
  in the other direction" without its name, unless the developer wants both named as relations.
- **Q 104 — Is spec L207 ("Unmarked background lore") an input?** Recommended answer: yes, at reduced strength — it is a spec line in a
  ratified root, not a rule-3a Background-Lore file; admit only the bare fact that engineering work of that kind was done here, and drop
  its character clause.
- **Q 105 — The person's connection at L261.** Recommended answer: leave it reserved; the pass writes no particular from it until the
  developer sets its nature.
- **Q 106 — Tag the seed archive's reason as self-originated?** Recommended answer: yes, as a precaution — use the archive freely, and treat
  any finding that rests on its "record" motive as corroboration.

## 9 · PROOF blocks

Order note: the blocks for entries 5 and 6 come first because each needs an EXEMPT line below it, and nothing may follow the final QUOTE
line; entries 1 to 4 follow in list order.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Founding_Register.md
LRANGE: 36-37,64
LINES: 3
L1: | City | Subnet | Solar UTC | Status | Founders | Basis | Source | Not founders |
LMID: |---|---|---|---|---|---|---|---|
LLAST: | Kunlun | Mirny | +5 | ✅ | **Ariun Nuur's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`) | Relation (launched from Ariun Nuur via Highway 37) and geography (the Prydz Bay coast it faces is the Sinian Federation's nearest; gap 1) | `DR-34`, `DR-35` | — |
QUOTE: **Ariun Nuur's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* means the robots' learned national origin (`DR-11`)
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_-1.md
LRANGE: FULL
LINES: 47
L1: # Kunlun — Datasheet · Step −1 (Input Contract)
LMID: > (L160–170) made the station operator's nation the founders (L168: *"Chinese exiles founded the city"*) — a
LLAST: declaration — none of this exists until Kunlun's own Step −1 actually runs.
QUOTE: States a later-era condition; excluded per the standing default-scope rule
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2429-2454
LINES: 26
L1: # Step −1 — The input contract, before the frame
LMID: - **PROVIDED** — the method has no mechanism to generate it. **Missing ⇒ stub, assume provisionally, or block.**
LLAST: 
QUOTE: **Track provenance direction, or the circularity becomes invisible.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/05_The_Input_Contract.md
LRANGE: FULL
LINES: 823
L1: # The Input Contract — What Must Be Supplied, and What the Methodology Produces
LMID: **The protocol when a pass turns up material bearing on a reserved question** — and it will, repeatedly:
LLAST: > 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** A **copy** of this file is in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/05_The_Input_Contract.md` (copied 2026-10-29 and not kept in step since, so it can lag behind this file; see that repo's `SYNC_RECORD.md`). **This repo's file stays the working copy;** the method belongs in that repo, while results and tracking stay in this one. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**
QUOTE: **If a Tier 0 input is missing: stop and request it.** Do not proceed on a guess.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Specs/Mirny subnet/Kunlun.md
LRANGE: FULL
LINES: 261
L1: # Kunlun
LMID: | Jun | −56.9 | −79 | −63.4 | −56 | −77 | 1.5 | ~3% | 0 | Full polar night; solstice |
LLAST: - **Vosora Lashár Tanslock's connection to Kunlun** — flagged 2026-07-06; the developer has established that Vosora has some personal connection to Kunlun, exact nature not yet determined. See Vosora's own character file for the cross-reference; worth developing once Kunlun's own lore (and/or Vosora's questline) is further along.
QUOTE: Kunlun is 0 humans / 148,497 robots today by settled protective policy, not by ambiguous attrition.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 203-252,331-382,386-417,437-481,486-533,538-553,623-689,780,789,807,1612,1664-1671,2067-2074,2085-2090
LINES: 336
L1: ## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE. SPREADS AND SUB-LOCATIONS ARE DEFERRED.**
LMID: | | |
LLAST: | **Recorded as** | **Every city, every ULM run (restating LAW 0-P, `DR-144`, `DR-145` item 1, with the developer's emphasis):** (1) **every** row of the location's pick list is researched: the official picks and every candidate row, **including rows with no tier set, rows in an unreviewed batch, and rows whose subject also appears on another location's list** (researched on this location's own terms; the other location's name is never carried into an input). Tier labels, review status and "never adopted" never shrink the list. The only rows not researched are those the developer has ruled out by name (today: the subnet-wide solo road-travel music row, its own study after the CST, rulings of 2026-11-19 and 2026-11-20). (2) **A ULM run may take as many sessions as the web-search allotment requires.** When the budget runs short, the run stops at a unit boundary, records where it stopped, and continues in a fresh session; **it never thins, skips, merges or shortens a unit, a round or a list to fit a session.** (3) **Length is not a cost to manage:** getting it right governs (LAW 0, LAW 0-R). |
QUOTE: A real station's operator is a GPS coordinate only and is **never** a reason, at any tier, in any file
