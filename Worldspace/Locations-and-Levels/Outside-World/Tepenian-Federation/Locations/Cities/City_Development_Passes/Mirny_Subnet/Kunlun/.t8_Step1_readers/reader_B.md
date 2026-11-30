# Kunlun, ULM Step 1 (the audit of what is inherited), reader B

Status: PROPOSED. Nothing here is declared complete or ready. Every recommended answer is PROVISIONAL until the developer rules.

## 0 · Reading log
- Brief read in full (T8_brief_Step1.md, 131 lines).
- List file `.t8_required_01_Step1.txt` read: 9 entries; matches the brief's count and spans.
- Entry 1 done: `00_RUNBOOK.md` 2523-2539 (17 lines; file 3226 lines). first 2523 "# Step 1 — Audit what..." · middle 2531 (9th) is BLANK (checked by sed) · last 2539 is BLANK (checked by sed).
- Entry 2 done: `04_QA_Gates_and_Differentiation.md` 221-242 (22 lines; file 931). first 221 "**Gate 9 — Asymmetry.** For every..." · middle 231 (11th) "> **The second pass works, and here..." · last 242 is BLANK (checked by sed).
- Entry 3 done: `G10_Gate_9_Asymmetry.md` whole, 81 lines (wc -l 81; line 82 empty by sed, so the Read display's 82 is phantom). first 1 "# Gate 9 — Asymmetry" · middle 41 "> has an extremely high hit rate..." · last 81 "> ☐ **Did I modify any file?**...". Note: card line 4 cites its origin as lines 219–240; the live gate is at 221–242 (text identical). Card is navigation only.
- Note: the runbook's "four-tier scale" is NOT inside the admitted runbook span (2523-2539). I use the brief's own statement of the four tiers (§3 item 2) and record this (REQ-101).
- Entry 4 done: spec `Kunlun.md` whole, 261 lines (wc -l 261; the Read display's 262 is phantom). first 1 "# Kunlun" · middle 131 "| Jun | −56.9 | −79 |..." · last 261 "- **Vosora Lashár Tanslock's connection..." (a character's name, not a place). Read only through the contract's dispositions.
- Entry 5 done: contract whole, 660 lines (wc -l 660; display's 661 phantom), read in three contiguous Reads (1-315, 316-480, 481-660; the tool's size cap). first 1 "# Kunlun — ULM Step −1: the input contract" · middle 330 "| L100–L103 | ADMITTED | G2 | Mean −54 °C..." · last 660 "| Effective altitude (L91, L150) |...".
- Entry 6 done: frame whole, 770 lines (wc -l 770; display's 771 phantom), read in two contiguous Reads (1-458, 459-770). first 1 "# Kunlun — ULM Step 0: the frame" · middle 385 is BLANK (sed) · last 770 "*The readers' PROOF blocks are not copied here...".
- Entry 7 done: rulings log, five spans, one Read each: 538-553 (16), 623-689 (67), 780 (1), 807 (1), 1612 (1) = 86 lines. first 538 "## `DR-19` · ✅ **THE ±3 WINDOW..." · middle = 43rd admitted line = 649 "| **Research, equipment, techniques, results**..." (16 lines of span 1 + 27th of span 2 = 623+26) · last 1612 "| **Item 3, Kunlun's heritage rows** |..." (carries other place names and demonyms: EXEMPT, see the PROOF note).
- Entry 8 done: Founding Register, 36-37 (one Read) and 64 (one Read) = 3 lines. first 36 "| City | Subnet | Solar UTC |..." · middle (2nd) 37 "|---|---|---|..." · last 64 "| Kunlun | Mirny | +5 | ✅ |..." (carries the neighbor's name and a coast's name: EXEMPT).
- Entry 9 done: datasheet `Step_1_and_2.md` whole, 46 lines (wc -l 46; line 47 empty by sed). first 1 "# Kunlun — Datasheet · Step 1, Step 2 & Phase 1..." · middle 23 "| Climate — precipitation regime |..." · last 46 "run.".
- Hand checks run: per-nation counts sum (148,497); the twelve monthly means (sum −647.5, mean −53.96); the solar-UTC value (77°07'E ÷ 15 = 5.14, so +5); the datasheet's division-of-industry arithmetic (DD-114, DD-115).
- Graph tool: not used; the hook that fired on every Read was disregarded under `DR-145` item 2, with `DR-6` (standing line 3).

## Canon opened

| Entry | File | Admitted span | Result |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2523–2539 (17 lines) | ✅ OPENED, one Read |
| 2 | `Universal_Location_Methodology/04_QA_Gates_and_Differentiation.md` | 221–242 (22 lines) | ✅ OPENED, one Read |
| 3 | `Universal_Location_Methodology/Stepwise_Execution/02_Gates/G10_Gate_9_Asymmetry.md` | FULL, 1–81 | ✅ OPENED (navigation only; the QA file wins) |
| 4 | `Cities/Specs/Mirny subnet/Kunlun.md` | FULL, 1–261 | ✅ OPENED; used only through entry 5's dispositions |
| 5 | `…/Kunlun/00.1_Step_MINUS-1_Input_Contract.md` | FULL, 1–660 | ✅ OPENED, three contiguous Reads, no line skipped |
| 6 | `…/Kunlun/00_Frame.md` | FULL, 1–770 | ✅ OPENED, two contiguous Reads, no line skipped |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 538–553, 623–689, 780, 807, 1612 (86 lines) | ✅ OPENED, one Read per span |
| 8 | `Cities/Founding_Register.md` | 36–37, 64 (3 lines) | ✅ OPENED, one Read per span |
| 9 | `…/Kunlun/Datasheets/Step_1_and_2.md` | FULL, 1–46 | ✅ OPENED (citation-only draft, Tier C) |

- **REFUSED:** nothing on the list.
- **Brief against list:** they agree (9 entries, the same spans). Nothing to report under "the list governs".
- **Not opened** (named by listed files, not on the list): the highway, airport, energy-grid and city-relationship files; the census and extent files; the robot-physiology file and its cold companion; the READER climate file; the airstrip list; the three division-of-industry files the datasheet cites (`16`, `09`, `11`); `Phase_2.md`; the universe-repo `Locations/` folder; the character and construction-chain files; the city's prior full extrapolation and culture files; the symbol files; `Test_Runs/`; the memory folder; the graph output.
- **Rulings that brief §4 cites but my list does not admit** (:1316, :1326, :1340, :1575, :1527–1528, :1602, :1046, :1664–1671, :1895, :1922, :1994, :2003, :1913, :1940, :463–476, :1949, :510–525, :2014, :2067–2074, :2085–2090, :2081, :2034, :2054, :2063, :2044): not opened; used only as brief §4 states them. Brief §4 does not call them "on your list", so the frame's process note 1 does not recur. Brief §4 item 5's `DR-24` to `DR-26` (:623–665) and items 1 and 4's :780 and :1612 are inside my spans and were read.
- **Lines in admitted spans that name other locations** (rulings L541–547, L553, L625, L647–650, L664, L780, L1612; Register L64; spec lines the contract excludes or flags): read as national canon or method only. Nothing about another location is carried. L780 names the launching community by a name other than the Register's (contract row 70, Q-18); that name is not reproduced.
- **Symbol exposure:** none. The rulings span 386–417, which carried a symbol token at L415 in the two earlier units, is not on this list (frame REQ-7 is met for this unit).
- **Frame requests now met in part by this list:** frame REQ-1 (the Register's row is on the list, entry 8; L64 matches the contract's copy, contract L467 row 69) and frame REQ-2 in part (`DR-24` to `DR-28`, L780 and L1612 are now admitted; `DR-100`, `DR-144` and `DR-146` are still not).
- **The extract card's origin address is stale:** card L4 gives the source as 219–240; the gate now sits at 221–242. The text is identical line for line (card L36–56 against QA L221–241). The source governs.

## 1 · The inheritance inventory

**The four-tier scale used** (brief §3 item 2; the runbook's own lines for it are outside my admitted span, REQ-101): **hard canon** · **authorial vision** (never an input here) · **derived datasheet material** · **test-run material, closed**.
- **Authorial vision:** none found. No developer-vision note sits in the spec (contract row 72; `DR-10`).
- **Test-run material:** none in scope; `Test_Runs/` was not opened.
- **Derived datasheet material:** entry 9 and what it carries from files not on this list. No inventory row rests on it alone (row 152).
- The spec reaches this step only through the contract's dispositions (contract §5). No row rests on an EXCLUDED line, and DEMOTED lines are marked.

| # | Finding the place inherits | Source line(s) | Tier | Reason for the tier |
|--:|---|---|---|---|
| 101 | The designation "Kunlun", a working designation. "The name was kept." is a naming fact only; the official in-fiction name stays reserved | spec L1, L181; Register L64; rulings L684 (`DR-28` D2) | hard canon | Spec in a ratified root (contract L728); Register row ✅; the developer's own ruling bounds the name's meaning |
| 102 | Position ~80°25'S, 77°07'E, on the dome summit of the ice sheet, ~4,093 m | spec L20, L25 (altitude clause), L89 (physical clauses) | hard canon | Physical facts stay (rulings L685). The real station and its operator are a coordinate only (rulings L552, L631) |
| 103 | Solar UTC +5 | Register L64 | hard canon | Register ✅. Checked by hand: 77°07'E ÷ 15° = 5.14, so +5 |
| 104 | Parent: the Mirny subnet, within the Federation | spec L22; Register L64 | hard canon | Two canon sources agree; the subnet's nickname is geographic only and is not reproduced (`DR-13`) |
| 105 | Access type "ON", as a label | spec L23 | hard canon (label only) | Its meaning is in no admitted line (contract REQ-11) |
| 106 | On Hwy 37 (the Mountain Cut Throughway), between two direct neighbors, one reached through the Mountain Pass Airport waypoint; ~1,200 km+ from its own subnet's nearest coastal city, which the highway does not reach | spec L24 (FLAGGED: relation clauses) | hard canon (relation) | The spec's own line; it names the highway file as the authority, and that file is not on this list (contract REQ-6). Neighbors not named (contract Q-1) |
| 107 | Census I: 0 humans / 148,497 robots / 148,497 total; no Census II for this city | spec L26, L33 (FLAGGED: earlier figures not used), L34 | hard canon | Census I governs the band (`DR-4`); Band 4 declared, the decomposition deferred by ruling (frame line 3) |
| 108 | Census I carries the label "Pre-Orbital Era" | spec L33 | hard canon (a census-era name) | Bears on the frame's open orbital threshold (frame Q-4); names the census, not the pass |
| 109 | Robot-only; "founding nation" means the robots' learned national origin | Register L64; rulings L780, L807; spec L179; brief §4 item 1 | hard canon | Register ✅, `DR-34`, `DR-11` |
| 110 | Human presence is forbidden as a protective safety measure, not from anti-human sentiment: altitude and cold together would kill a human, while "a robot is unaffected"; 0 humans "by settled protective policy". Human space workers cannot rest there | spec L91 (admitted clauses), L191; brief §4 item 2 | hard canon | Two spec lines agree; brief §4 item 2 (`DR-66`) |
| 111 | Altitude at or beyond the ceiling of sustained human habitation; an effective altitude "approaching 5,000 m" | spec L25, L91, L150 | hard canon (4,093 m); the effective figure carried with a caveat | Its polar-pressure basis is in no admitted line (contract RF-14). It bears on visitors, not residents (contract L358) |
| 112 | Founders: the launching community's founding stock (Künnarantaiga and Mongolia), plus the Sinian Federation. Basis: relation (launched from the one neighbor on the highway, via Highway 37) and geography (the coast the city faces is the Sinian Federation's nearest; "gap 1") | Register L64; rulings L807; spec L179 (founders clause) | hard canon | Register ✅ (`DR-34`, `DR-35`). L780 gives the launching community another name and a dependency on its final ruling; L807 drops the dependency and keeps that name (contract row 70, Q-18). "gap 1" is undefined (contract REQ-9) |
| 113 | A founding nation is legitimate on geography and access; a real station's operator is never a reason, at any tier, in any file | rulings L552 (`DR-19`) | hard canon | A national rule, applied here |
| 114 | The Sinian Federation alone in Primary (15.09%), because the city was set up in part through a joint agreement by the Sinian Federation; the CSA and Russia (core state) in Significant; Mongolia and Künnarantaiga in Significant as the founding wave | spec L25 (re-ruling clause), L38–39, L54–62, L82 (amendment clause); brief §4 item 4 (`DR-85`) | hard canon | The developer's Option A; never grounded on the station (contract row 69) |
| 115 | The other rows were chosen by their origin nations' real-world space, astronomy and communications credentials | spec L25, L42, L82, L173 | hard canon (as a selection rule) | How rows were chosen, never a trait of residents (contract RF-10); composition is downstream of function (contract RF-3) |
| 116 | 24 rows. The heritage rows carry today's names, with shares and counts unchanged; Italy split equally (4,202 each); Germany split 70% / 30% (3,725 / 1,596), both in the middle tier; Intermarium/Intermaria unchanged | rulings L1612 (`DR-94` item 3); spec L46, L93 (2026-11-02 parenthetical) | hard canon | The developer's ruling. Checked by hand: 3,725 + 1,596 = 5,321; 3,725 ÷ 5,321 = 0.700; spec shares 2.51% + 1.07% = 3.58%, and 5,321 ÷ 148,497 = 3.58% |
| 117 | Per-nation figures (24 rows): readable; a row's own figure may be stated flatly; no finding may rest on a gap between two rows of one tier | spec L54–77 (ADMITTED-DEMOTED), L79 (percentages of the city's own robots, rounded); brief §4 item 8 | hard canon, demoted in use | `DR-12`, `DR-130`. Counts sum to 148,497 (checked by hand). The counts govern over the rounded shares (contract G8) |
| 118 | Exempt from the rule that reduced the Sinian Federation's share elsewhere, and from the Kazakhstan placement | brief §4 item 4 (`DR-85` item 3; `DR-93`) | hard canon (orchestrator-verified) | Source lines not on my list; used as brief §4 states them |
| 119 | In the national redistributions the city takes robots only; its human share is redirected; arithmetic, not a migration | brief §4 item 3 | hard canon (orchestrator-verified) | Source lines not on my list |
| 120 | Settled after the treaty, on the inherited station infrastructure | spec L169 (FLAGGED: the station's place in the order of stations and its age by 2564 not used); rulings L631 | hard canon | `DR-24` allows the infrastructure statement; `DR-28` D2–D3 bars the real-site history |
| 121 | What the city inherited from the station: its physical infrastructure ("provided it's maintained, or at least not-degraded"); its records, logs, journals, manifests and maps; its research, equipment, techniques and results, carried on as the city's own. Written as "inherited the station's research results, equipment and techniques" | rulings L626, L631, L645, L661, L663; brief §4 item 5 | hard canon | `DR-24` to `DR-26`, national rules applied here |
| 122 | What it could not inherit: a tradition (it passes person to person, and no one carried it across the gap); the station's operator as a reason for founders, identity, culture or ties | rulings L632, L646, L662 | hard canon | `DR-19`, `DR-25`, `DR-26` |
| 123 | A city's own tradition is fine when it starts with the city ("kept since the city's founding") | rulings L646 | hard canon | `DR-25`; the only route by which this city has traditions at all |
| 124 | The station's history at the city's own coordinates (joint management, incidents, resupply, bans) is not an input; physical facts stay; a station's occupancy is never a prior population; the city is not an Installation | rulings L685–686 (`DR-28` D3–D4) | hard canon | National rules applied here (contract L113) |
| 125 | Any tie resting on census tiers waits for the post-ULM census review; only station wording is struck; the tie itself is never deleted | rulings L687 (`DR-28` D6) | hard canon | Bears on any tie between the city and an origin nation that rests on tier position |
| 126 | "Inherited institution/capacity" is kept; only the words "tradition" and "heritage" are struck in that sense | rulings L689 (`DR-28` D8) | hard canon | The developer's own term "Kunlun's heritage rows" (L1612) shows the strike does not reach the composition rows (RF-104) |
| 127 | Function: astronomy first; a communications relay to orbital structures second, using the plateau's thin, stable air | spec L173 (FLAGGED: admitted clauses) | hard canon | The 19-nation count and the characterizations on the line are not used (contract L377) |
| 128 | Its communications infrastructure can reach orbital structures (stated flatly; the "only" is held for the terminal check) | spec L258 (capability clause) | hard canon | Contract RF-9 |
| 129 | The observatory: it uses the stable air and has deep-space access; the observing program is the main scientific output. What it has recorded is reserved | spec L159 (part), L201, L213 (part); L254 | hard canon (existence, function); reserved (contents) | A required DLC deliverable, the developer's (contract RF-15) |
| 130 | Ice-core science and the drill site; some of the oldest ice on Earth | spec L201, L214; rulings L661 | hard canon | A real-world physical fact plus inherited research (`DR-26`) |
| 131 | The economy includes "whatever the extreme altitude and isolation could support in terms of self-sufficiency"; "Full detail TBD." | spec L201 | hard canon | The TBD is the pass's own work (contract row 56) |
| 132 | The city holds one of the nation's two deep seed archives; its reason is scientific cataloging, "keeping records"; "The seeds are one more catalog." | spec L3, L5 (admitted clause), L9, L11–13 (that clause only); brief §4 item 5 | hard canon, reason tagged possibly `[SELF-ORIGINATED]` | A developer ruling (CGRM path 6); the reason is corroboration only (contract RF-11). Inherited as records, never as a continuous heritage |
| 133 | The city's scientists and engineers, jointly with the one neighbor on the highway, established and staffed a fabrication-synthesis chamber outpost at Mountain Pass Airport; chambers were built there and shipped to cities across the region; robots themselves were never made at the outpost | spec L203 (FLAGGED: label and name not used) | hard canon | Developer-confirmed 2026-07-07; a shared thing (brief §4 item 9) |
| 134 | The outpost was too remote for its own dedicated power and ran on residual overflow from the national tower's continent-wide regulated grid | spec L205 (first sentence only) | hard canon (pre-war clause) | The destruction clause is post-war and excluded (contract Q-6) |
| 135 | Climate: plateau polar desert; mean annual −54 °C; coldest months avg −64 °C, warmest avg −35 °C; records −31.2 °C (Jan) and −77.0 °C (Jun) from a station ~7 km away; winds 3–5 m/s; ~15–20 mm water equivalent a year | spec L99 (part), L100–103, L104 (part) | hard canon | Measured or station-attributed; rankings held for the terminal check |
| 136 | Snow is a deposit, not weather: ~20 mm/yr falls; ~18 mm/yr lands (~90% retention); ~2 mm/yr is lost | spec L108–109; L110–111 (FLAGGED) | hard canon; L110–111 design-grade | The retention basis is unstated; on the table's own 19.0 mm it would give 17.1 mm (contract RF-13) |
| 137 | The hazard is cold and altitude; air movement is close to irrelevant; when visibility closes, something is actually falling | spec L114 (FLAGGED) | hard canon | The katabatic wording conflicts inside the line (contract RF-22, Q-11) |
| 138 | Polar night ~Apr 18 to Aug 26 (~131 days); midnight sun ~Oct 17 to Feb 26 (~133 days); 0 h and 24 h at the solstices | spec L117–120 | hard canon | Computed from the city's latitude |
| 139 | The monthly record: Rec High, Mean and Rec Low measured; Daylight computed; Avg High / Avg Low derived and inverted; Precip and Precip Prob design-grade | spec L126–137 (FLAGGED), L139, L142, L145 | hard canon with self-stated limits | The source states its own limits (L145). The twelve means average −53.96 °C (by hand) |
| 140 | Exceptional atmospheric stability; still, cold, dry air; the air is essentially devoid of moisture | spec L89 (part), L151 (part), L153 (part) | hard canon | Physical facts; the evaluative and ranking clauses are not used |
| 141 | Arrivals: specialists drawn by the site's function (a pull) | spec L179 (FLAGGED) | hard canon | A line the spec itself marks as near its revisit items (contract row 63) |
| 142 | The city's engineers turned a paper design into a buildable schematic | spec L207 | hard-canon root, DEMOTED | Provenance unchecked; it cannot ground a finding (contract Q-4, REQ-7) |
| 143 | The top-tier origin nation's lore is deliberately underdeveloped | spec L257 (FLAGGED) | hard canon (a stated limit) | Origin may name the stock but never characterize the city (contract RF-24) |
| 144 | A named character has a personal connection to the city, of undetermined nature | spec L261 | hard canon, reserved | The developer has not set its nature (contract RF-4) |
| 145 | Reachability and DLC design (the observatory deliverable, the hook) | spec L27, L254, L258 | reserved | Game design is the developer's, not a place attribute (contract RF-20) |
| 146 | A recorded null: "Additional locations: TBD" | spec L216 | hard canon | A null the pass produces against (contract row 56) |
| 147 | Language: the national language is dominant everywhere; the supporting tier is every language group within 12 points of the largest | brief §4 item 6 | hard canon (orchestrator-verified) | Source lines not on my list; the Step 0 set is unverified (frame AS-1, RF-23) |
| 148 | An origin row covers humans and robots, each at its own percentage, and states the predominant culture, not purity | brief §4 item 7 | hard canon (orchestrator-verified) | Source lines not on my list |
| 149 | A robot's charge is electric charge from the supply; no rate or temperature is written | brief §4 item 12 | hard canon (orchestrator-verified) | `DR-140` item 4 |
| 150 | The frame: the Second Interwar Period, at the city's height as an overall average, on the pre-war side; histories and founding dates after the ULM | frame §2 lines 6 and 13; brief §4 item 10 | hard canon (the era and height rules); Act 2 inferred, provisional | Frame AS-8, Q-3 |
| 151 | Four lines imply a past human population (L91's founding clauses, L179's last sentence, L187, L215) | spec L91, L179, L187 (EXCLUDED), L215 (FLAGGED) | hard-canon text in conflict; not inherited as findings | A culture pass does not adjudicate canon (contract RF-6, Q-5); the pass writes the city robot-only |
| 152 | Division-of-industry figures (difficulty 2.70; tier shares and worker counts; required workforce; "robots do not eat") | DS L32–35 | derived datasheet material | From three files not on this list, and internally inconsistent (DD-114, DD-115). Not inherited here; nothing rests on them |

## 2 · The asymmetry check (Gate 9), on inherited material, before any new finding

The gate's question (QA L221–224): for every finding describing a threshold, gate, conversion, verdict, admission or status change, does the file write both directions; what happens to someone it decides against; is that outcome as durable; is there a route back. "Written?" cites the line that writes each direction, or says "no".

| # | Mechanism (inventory row) | Favorable side written? | Decided-against side written? | Decides against | As durable? | Route back? | Disposition |
|--:|---|---|---|---|---|---|---|
| 101 | **The human prohibition** (110, 111): an admission gate keyed to a physical threshold | yes: robots live there, "a robot is unaffected" (spec L91) | **only as a ban:** "forbidden" (L91, L191); human space workers cannot rest there (brief §4 item 2). What the ban costs anyone, who enforces it and how, and where a resident and a human can meet: **no line** | humans: visitors, workers, and any human bound to a resident | yes; as durable as the altitude and cold, "settled protective policy" (L91) | **none for a human:** the ground is physical. The only crossing runs the other way (RF-101) | **one-sided, completed here as a reserved finding** (RF-101). Enforcement waits for the DCI (contract RF-7; frame RF-9); the cost stays open (frame RF-11) |
| 102 | **The founding-nation conversion** (109, 148): a robot's origin is her learned culture; a row states the predominant one | yes (Register L64; rulings L780, L807) | yes: "the predominant one, not purity" (brief §4 item 7) names who the label does not fit | a robot whose learned culture is not the predominant one | n/a: a census label, not a status the robot holds | n/a: no status changes | **holds** |
| 103 | **The composition's selection rule** (115): rows chosen by origin nations' real-world credentials | yes: the tier reasons (L82); "still decides who else is represented" (L25) | yes, as a census rule: nations without such credentials do not appear (L173, "drawn specifically from") | origin nations without the credentials, as census rows | n/a: weighting, not an in-world rule (`DR-12`; contract RF-10) | n/a | **holds** as a census rule. In-world it is a pull, run at 104 |
| 104 | **The pull** (141): specialists drawn by the site's function | yes: they "arrived" (L179) | **no line:** nothing says what becomes of a resident the function does not hold, or who does not take to it | a resident whose work the city's function does not need | not written | not written; the only written way out is the highway (L24) | **one-sided, completed here as a reserved finding** (RF-102) |
| 105 | **The founders verdict** (112): L780's "Depends on [the launching community's] final ruling" against the Register's ✅ | yes: the Register's ✅ (L64) | yes: L807 "Its stock follows" the launching community's, so the founders move with that ruling either way | n/a | yes | yes: a re-ruling upstream carries through | **holds.** The name discrepancy stays with the developer (contract Q-18) |
| 106 | **Founding-nation legitimacy** (113) | yes: geography and access (L552) | yes: the station's operator is "never a reason, at any tier, in any file" (L552) | the operator as a ground | yes | n/a | **holds.** For this city: founder on geography (Register L64), lead on a joint agreement (`DR-85`), never on the station (RF-105) |
| 107 | **The Option A tier verdict** (114): a status change in the record | yes: the Sinian Federation alone in Primary, with the reason (L25, L82) | yes: the CSA and Russia (core state) "moved to the Significant tier at the same weight as the other space-agency nations" (L82) | two rows, moved down a tier | n/a in-world: tiers are weighting (`DR-12`) | n/a | **holds** |
| 108 | **The tier-label threshold** (117): L79's rule (Primary and Significant end at the largest ratio gaps among rows at 4.5% or more; no row at 4.5% or more is Notable) | yes, for the rows above 4.5% | **no:** six Significant rows (L63–68) sit below 4.5%. The rule as written would not place them; the drawn labels keep them in Significant; L1612 puts the two rows split from Germany "both in the middle tier" | six rows, by the rule's text | — | — | **one-sided, left open as a request** (carried: contract Q-8). The drawn tiers stand as relabeled (brief §4 item 8) |
| 109 | **The ±3 solar-UTC window** (103, 113): gates the Notable tier only | yes (L551) | **no line for this city:** the Register gives +5 (L64), so the window runs +2 to +8; the nine Notable rows were chosen by credentials (L82), and no admitted line says whether the window applies to them | Notable rows outside the window | — | an exemption, if ruled | **one-sided, left open as a request** (carried: contract Q-9). Brief §4 item 4 names two exemptions for this composition, neither of them the window |
| 110 | **The two composition exemptions** (118) | yes (brief §4 item 4) | n/a: an exemption decides against no one in this city | — | — | — | **holds** |
| 111 | **The redistributions** (119): robots in, the human share redirected | yes | yes: "its human share is redirected to other cities" (brief §4 item 3) | no person: "arithmetic, not a migration" | n/a | n/a | **holds** |
| 112 | **Inheriting the infrastructure** (120, 121): a conversion, with a precondition ("provided it's maintained, or at least not-degraded", L626) | yes for this city: settled on the inherited station infrastructure (spec L169) | **no line for this city:** what was degraded, and what the settlers could not take up, is not written | the settlers, if the infrastructure was degraded | — | — | **one-sided, left open as a request** (REQ-104). It is history, which comes after the ULM (`DR-16`) |
| 113 | **The tradition gate** (122, 123) | yes: records, research, equipment pass (L645, L661) | yes: a tradition cannot (L646) | a station tradition | yes | **yes:** "A city's own tradition is fine when it starts with the city" (L646) | **holds** |
| 114 | **Research and equipment** (121) | yes (L661) | yes: the operator as a reason stays barred (L662); writing form given (L663) | — | — | — | **holds** |
| 115 | **Site history and typing** (124) | yes: physical facts and inherited records stay (L685–686) | yes: site history, prior population and Installation typing are barred (L685–686) | — | — | — | **holds** |
| 116 | **Census-tier ties** (125): a status set to pending | yes: the station wording is struck | yes: "the tie itself is never deleted" (L687) | — | not permanent: it waits for the census review | yes, the review | **holds** |
| 117 | **"A robot is unaffected"** (110): a threshold (lethal for a human, not for a robot) | yes (spec L91) | **not in the spec.** The frame completes it from the physiology file: "Cold does bind it, as preparation, energy cost and a threshold hazard, never as a gate" (frame L317) | a resident left in the cold | — | — | **one-sided, left open as a request** (carried: frame Q-5, REQ-4). Not re-derived here |
| 118 | **The chamber outpost's product** (133): what may be made there | yes: chambers, shipped across the region (L203) | yes: "robots themselves were never made at the outpost itself" (L203) | — | — | — | **holds** |
| 119 | **The outpost's power** (134): "residual overflow" from the national grid | yes: it ran (L205, first sentence) | **no line:** what happened when there was no overflow, and who stood ahead of the outpost on that grid | the outpost, whenever the grid had nothing left over | not written | not written | **one-sided, completed here as a reserved finding** (RF-103) |
| 120 | **The orbital threshold** (108, 127, 128): Census I labeled "Pre-Orbital"; the relay reaches orbital structures | yes: the relay (L173, L258) | **no line** dates the orbital structures against the census era | — | — | — | **one-sided, left open as a request** (carried: frame Q-4, RF-22) |
| 121 | **Polar night and midnight sun** (138): status changes in the light | yes: start dates (L117–118) | yes: end dates (L117–118) | — | — | yes, each year | **holds** |
| 122 | **Falls to lands** (136): a physical conversion | yes: ~18 mm lands (L110) | yes: ~2 mm lost (L111) | — | — | — | **holds**, with the basis design-grade (contract RF-13) |
| 123 | **"no human population has survived"** (151): a status change (a population ended) | — | **one side only, and in conflict:** the spec writes an ending without a beginning the canon admits (Register L64; rulings L780) | — | — | — | **one-sided, left open as a request** (carried: contract Q-5). The pass writes the city robot-only |
| 124 | **The language supporting tier** (147): every group within 12 points of the largest | yes: groups inside the line (brief §4 item 6) | **no line on my list** says what a group outside the line means for its speakers here | a language group outside the 12 points | — | — | **one-sided, left open as a request** (carried: frame Q-6, REQ-5) |
| 125 | **The "tradition"/"heritage" strike** (126): a wording conversion | yes: "inherited institution/capacity" kept (L689) | yes: the two words struck (L689) | — | — | — | **holds** (its reach: RF-104) |

**Count:** 25 rows; 15 hold; 10 one-sided, of which 3 are completed here as reserved findings (101, 104, 119) and 7 left open as requests (108, 109, 112, 117, 120, 123, 124).

**Recording law, applied:** the gate fired on inherited material at the rate the runbook predicts (runbook L2537–2538): the three new one-sided rows (101, 104, 119) are each a favorable path written as how the place works, with no word on whom it decides against. The second run of Gate 9, on what this pass writes, belongs to Step 7 (QA L225–228) and is not run here.

## 3 · Where the datasheet (entry 9) differs from a live source

| # | Datasheet line | Live line | Which governs |
|--:|---|---|---|
| DD-101 | DS L4–5: it feeds Step 1 "when Kunlun's own pass actually runs"; DS L42–46: none of the audit "exists until Kunlun's own Steps 1–2 actually run" | Contract L5–6 and frame L3 (Step −1 and Step 0 ran 2026-11-29); this unit is Step 1 | Live; the datasheet is dated (true when written) |
| DD-102 | DS L3–4: the shared pointer text sits mid-sentence ("Step 1, Step 2, and Phase 1 📎 *Files cited…* … all draw on") | The pointer convention puts it at the end of a file (frame DD-2, the same defect in the Step 0 datasheet) | A formatting defect; no fact changes |
| DD-103 | DS L6: "Excluded sections — see `Step_-1.md`." | Contract §5 (L255–448) gives the line dispositions; the Step −1 datasheet's addresses are offset by +11 against the live spec (contract row 85) | Live: the contract's §5 |
| DD-104 | DS L16: Access type "not yet tested for meaning in contract" | Contract L283 and REQ-11 (L540): tested; admitted as a label, its meaning undefined | Live; the substance agrees, the wording is dated |
| DD-105 | DS L17: carries "the most extreme version" | Contract L329: that clause is not used | Live |
| DD-106 | DS L21: "Among the calmest recorded" | Spec L103 bounds the claim to the continent (a regional real-world description, contract L330); the datasheet's "recorded" widens the scope to everywhere | Live: the spec's wording |
| DD-107 | DS L23: "Lands ≈ 18 mm/yr (≈ 90% retention)" as a plain value | Contract L336 and RF-13: design-grade, basis unstated; 17.1 mm on the table's own 19.0 mm | Live |
| DD-108 | DS L24: the quote of spec L114 runs "… it sits above the katabatic regime rather than in it… Retention…", so the ellipsis drops the "(persistent katabatic drainage)" parenthetical | Contract L339 and RF-22: the line conflicts with itself, put to the developer (contract Q-11) | Live; the quote hides the conflict |
| DD-109 | DS L26: the monthly table at "L125–137", to be transcribed "verbatim when needed" | Spec L124 is the header, L125 the separator, L126–137 the rows; contract L348 FLAGGED all twelve rows (derived columns design-grade; two notes in conflict, contract RF-23) | Live: transcribe only with the contract's limits |
| DD-110 | DS L28: annual mean "−53.9" beside monthly means that match spec L126–137; "every full year 1991–2025" beside "21–21 years per month" | The twelve means sum to −647.5 and average −53.96, which rounds to −54.0 (by hand); spec L100 gives −54 °C | Live: the spec's figure (frame DD-14 found the same on the Step 0 datasheet). The READER file is not on this list |
| DD-111 | DS L29: a real-world airstrip quote that names the real station's operator | `DR-19` (rulings L552): the operator is a coordinate only; frame RF-25 holds the skiway as a Step 3 lead, inherited infrastructure only | Live; the operator is not reproduced here |
| DD-112 | DS L30: quotes two of spec L150–153 and says "a third heading, a superlative, is not carried" | Spec L150–153 are four bullets: L152 is held (contract L360) and L153's clause "the air is essentially devoid of moisture" is admitted (contract L361); the datasheet's count is off by one and it drops an admitted clause | Live |
| DD-113 | DS L31: the effective altitude "due to polar atmospheric compression", stated without a caveat | Contract RF-14 (L514): no admitted line gives the adjustment's basis | Live: carried with the caveat |
| DD-114 | DS L33 quotes "The free tier is 71.4% of distinctive" | DS L32's own figures: 64,805 ÷ 103,688 = 0.625, and 43.6% ÷ 69.8% = 0.625, so the free tier is 62.5% of distinctive. The rest of DS L32 checks by hand (44,809 + 38,883 + 64,805 = 148,497; 30.2 + 26.2 + 43.6 = 100.0; 38,883 + 64,805 = 103,688) | The datasheet's own recomputed counts; the quoted percentage looks stale. The source (`16` §22) is not on this list (REQ-102) |
| DD-115 | DS L34–35: required workforce 38,674 at "28.6%" beside 148,497 residents, "unchanged" in the caloric rebuild | 38,674 ÷ 148,497 = 0.260 (26.0%); 38,674 ÷ 135,226 = 0.286. The 28.6% is the ratio on the total after the first redistribution, before the second (`DR-90`) | Live total (spec L26); the rows were not recomputed when DS L32's were. Sources (`09` L89; `11` L334) not on this list (REQ-102) |
| DD-116 | DS L36: `Energy_Grid_Failure_Rationale.md` "Checked, zero hits for Kunlun by name" | Spec L205 cites that file (#11) for the outpost's power, a clause the contract admits (L403). A search by the city's name would miss an entry filed under the outpost or its airport | Not settled here; the file is not on this list (REQ-103) |
| DD-117 | DS L37: the extent row as a 2026-09-05 snapshot (123,449; 12 and 18 km²), and its own division "148,497 ÷ 10,000 = 13.5 km²; 148,497 ÷ 7,000 = 19.3 km²" | Frame line 4 and DD-6, DD-7 (extent L627: 148,497; 15 and 21 km²); by hand 14.85 and 21.21; 13.5 and 19.3 are 135,226 divided | Live (frame Q-10) |
| DD-118 | DS L38: names the real station's operator as builder and cites it at spec "L78" | Spec L78 is blank; the operator appears at L20 and L89 (an offset of +11). The same row's L167–169 and DS L39's L179–181 match the live spec | Live; the datasheet's addresses come from two states of the spec |
| DD-119 | DS L42–46: lists "the inheritance classification (`Determined`/`Inflected`/`Originated`/`Aggregated`)" among the work of Steps 1–2 | The admitted runbook span for Step 1 (L2523–2539) names only the asymmetry check; brief §3 asks for the four-tier epistemic scale | Not settled on this list: the rest of the runbook's Step 1 is outside my span. Not supplied here (card rule 3); Q-101 |

**Rows that match the live sources:** DS L18–20 (spec L100–102), DS L22 (spec L104, without the ranking), DS L25 (spec L117–118), DS L27 (spec L145), DS L39 (Register L64; spec L179–181), DS L40 (spec L38–40).
**Not checkable on this list:** DS L10 ("6 of 6" MUST-OPEN addresses), DS L14–15 (the universe-repo enumeration), DS L40's "cross-verified … exact match" with the census.

## 4 · Reserved findings, requests and questions for the developer

### Reserved findings (RF): found, not adopted here

- **RF-101 — The prohibition crosses one way.** **Found:** humans may not come in (spec L91, L191; brief §4 item 2), but the city's own people go out: its scientists and engineers co-staffed the chamber outpost at Mountain Pass Airport (spec L203), and the highway runs both ways (L24). So any meeting between a resident and a human happens outside the city, and only residents can make the journey. **Would decide:** where the city's relations with humans happen (the outpost, the road, the neighbor), and that the whole cost of contact falls on the residents' side. **Not adopted.** Who enforces the ban waits for the DCI (contract RF-7); what it costs the excluded stays open (frame RF-11). Q-103.
- **RF-102 — The pull has no written "decided against".** **Found:** arrivals were drawn by the site's function (L179), a pull. No admitted line says what becomes of a resident whom the function does not hold: a resident built or brought up there who does not take to the observing work, or one whose work ends. The only written way out is the highway (L24). That is an exit, not a route back. **Would decide:** whether the city has a place for residents outside its function. This is the gate's transferable pattern (QA L237–239): a membership with no author has no appeal process either. **Not adopted;** phase material. Q-106.
- **RF-103 — "Residual overflow" is a priority rule.** **Found:** the outpost ran on "residual overflow" from the national grid (L205, first sentence). "Residual" means it drew only what the grid had left over after its other demands. So the outpost stood last in line, and no line says what happened when nothing was left. **Would decide:** whether the outpost's output was steady or intermittent, and what stopping meant to the city's people who staffed it. **Not adopted.** The national tower is referred to by its role only. Q-104.
- **RF-104 — "Heritage" belongs to rows, never to residents.** **Found:** `DR-28` D8 strikes "heritage" in the inherited-institution sense (L689). The developer's own ruling calls the composition rows "Kunlun's heritage rows" (L1612), so the word stays for rows, meaning the origin nations' real-world credentials. But the spec applies it to people: "astronomy/comms-heritage population" (L11, not used), "space-heritage nations" from which specialists "arrived" (L179). With contract RF-10 (the selection criterion is not a trait), the admissible form is "heritage rows" for the census and "drawn by the function" for people. **Not adopted as a ruling;** a proposed writing rule. Q-105.
- **RF-105 — The Sinian Federation's place rests on two separate grounds.** **Found:** it is a founder on the Register's geography basis (L64: the coast the city faces is its nearest), and it leads the composition because the city was set up in part through a joint agreement by it (`DR-85`; spec L25, L82). Neither ground is the station (L552). **Would decide:** citation discipline. A finding about the founding cites geography; a finding about the lead cites the agreement; neither may cite the other's ground, and neither may cite the station. **Not adopted;** recorded so that the phases do not merge them.
- **Carried forward unchanged:** contract RF-1 to RF-24 and its reserved rows 32–48; frame RF-1 to RF-26.

### Requests (REQ)

- **REQ-101 — The runbook's four-tier epistemic scale.** **Missing:** the lines that define hard canon, authorial vision, derived datasheet material and test-run material; they are outside the admitted span 2523–2539. **Holds back:** the tier column's definitions. **Did instead:** used brief §3 item 2's statement of the four tiers. **Sensitivity:** moderate. Where a canon file carries its own design-grade figures (rows 136, 139, 111), the tier depends on the definition (Q-102).
- **REQ-102 — The division-of-industry source rows** (`16` §22, `09` L89, `11` L334 and L339). **Missing:** a primary read to settle the 71.4% and 28.6% figures (DD-114, DD-115). **Holds back:** Phase 1's economy figures, which this datasheet also feeds. **Did instead:** checked the datasheet's own arithmetic; used none of it. **Sensitivity:** moderate; the free tier is the share of a working life the city can spend as it chooses.
- **REQ-103 — The energy-grid file, entry #11** (cited at spec L205). **Missing:** the entry itself. **Holds back:** row 134's and RF-103's reading, and DS L36's zero-hit claim (DD-116). **Did instead:** used L205's first sentence as the contract admits it. **Sensitivity:** moderate; it is the only admitted power line anywhere near the city.
- **REQ-104 — The state of the inherited infrastructure at settlement.** **Missing:** whether the station's infrastructure was maintained or degraded when the settlers arrived (`DR-24`'s precondition, rulings L626). **Holds back:** nothing in-run; it is history, after the ULM (`DR-16`). **Did instead:** the favorable branch only (spec L169). **Sensitivity:** low in-run; it bears later on what the founders had to rebuild.
- **Carried open:** contract REQ-3 to REQ-7 (REQ-4, the whole pick list, belongs on Step 3's list), REQ-9 to REQ-16, REQ-18; frame REQ-3 to REQ-6 and REQ-8 to REQ-12. Frame REQ-1 is met by this list (entry 8), frame REQ-2 in part, and frame REQ-7 is met for this unit (span 386–417 is not on this list).

### Questions for the developer (Q)

**Every answer below is a recommendation and is PROVISIONAL until the developer rules.**

- **Q-101 — Does Step 1 also owe the inheritance classification (Determined / Inflected / Originated / Aggregated)?** DS L43 lists it with the work of Steps 1–2. The admitted runbook span names only the asymmetry check, and the brief asks for the four-tier epistemic scale. **Recommended answer (PROVISIONAL):** settle it from the runbook's full Step 1 text. If Step 1 owes it, run it as its own unit, starting from the frame's AS-9 and AS-10 (national physiology Determined; national baselines inherited and inflected). This audit does not supply a criterion its instruction does not state (card rule 3).
- **Q-102 — Which tier does a canon file's self-declared design-grade figure take?** Spec L145 labels three columns "design-grade estimates, not data"; L110–111 and the effective altitude have no stated basis. **Recommended answer (PROVISIONAL):** hard canon as text, design-grade in use. No finding rests on such a figure alone, and each use carries its caveat. Add one line to the runbook's tier scale saying so.
- **Q-103 — RF-101: does the prohibition cross only one way?** **Recommended answer (PROVISIONAL):** yes, as a physical consequence of an admitted ban, not as a law. Adopt it as a relation finding: contact between residents and humans happens outside the city, at the outpost or on the road, and only residents make the journey. Its legal form waits for the DCI.
- **Q-104 — RF-103: does "residual overflow" mean last in line?** **Recommended answer (PROVISIONAL):** read "residual" literally: the outpost drew what the grid did not otherwise need. Confirm against the energy-grid file's #11 (REQ-103) before any phase writes the outpost's rhythm.
- **Q-105 — RF-104: adopt the writing rule on "heritage"?** **Recommended answer (PROVISIONAL):** yes. "Heritage rows" is the developer's own term for the census and stays. People are "drawn by the function", never "of heritage". The spec's "heritage population" wording (L11, L173, L179) joins its revisit list.
- **Q-106 — RF-102: where does a resident the function does not hold go?** **Recommended answer (PROVISIONAL):** keep it reserved. The phases answer it from the city's own needs. Gate 9 runs again on whatever membership mechanism they write (QA L225).
- **Q-107 — Correct the datasheet?** DD-114 (71.4%), DD-115 (28.6%), DD-117 (13.5 and 19.3 km²), DD-112 (the heading count), DD-118 (L78). **Recommended answer (PROVISIONAL):** recompute DS L33–35 at their source files on the live 148,497, correct DS L37 to 15 and 21 km² (14.85 and 21.21 unrounded), fix DS L30's count and DS L38's address, and mark the datasheet as dated against the live pass.
- **Carried open:** contract Q-1 to Q-23 as unanswered, and frame Q-1 to Q-12. Of these, the asymmetry check leans on contract Q-5, Q-8, Q-9 and Q-18 and frame Q-4, Q-5 and Q-6 (rows 105, 108, 109, 117, 120, 123, 124).

## PROOF blocks

Note: the blocks for entries 7 and 8 come first because each positional last line carries names the brief forbids (rulings L1612: other places and demonyms; Register L64: the neighbor and a coast), and each is followed by an EXEMPT line. Where a positional line is blank, its field is left empty after the colon, because the line itself is empty (entry 1 LMID and LLAST; entry 2 LLAST; entry 6 LMID). The rulings LLAST also carries one British spelling inside a proper name; it is kept because the field is positional and verbatim.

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
QUOTE: The admissible form is that arrivals were drawn by the site's function (a pull, L179), never that they carry a national professional lineage.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: FULL
LINES: 770
L1: # Kunlun — ULM Step 0: the frame
LMID: 
LLAST: *The readers' PROOF blocks are not copied here; they stand in the readers' own files.*
QUOTE: Cold does bind it, as preparation, energy cost and a threshold hazard, never as a gate; write that a robot left in the cold can die, never how or below what temperature (L506–507).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_1_and_2.md
LRANGE: FULL
LINES: 46
L1: # Kunlun — Datasheet · Step 1, Step 2 & Phase 1 (Constraint & Capability) — MERGED
LMID: | Climate — precipitation regime | **PLATEAU** — *"snow is a deposit, not weather."* Falls ≈ 20 mm/yr · Lands ≈ 18 mm/yr (**≈ 90% retention**) · Lost to sublimation/wind transport ≈ 2 mm/yr | `Specs/Kunlun.md` L108–111 |
LLAST: run.
QUOTE: The free tier is 71.4% of distinctive because robots do not eat.
