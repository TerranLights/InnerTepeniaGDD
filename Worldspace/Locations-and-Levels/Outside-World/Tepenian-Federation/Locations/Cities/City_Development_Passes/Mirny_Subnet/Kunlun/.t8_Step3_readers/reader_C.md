# Kunlun — ULM Step 3, Stage 3B (Step 3 proper) — T8 Round 1, reader C

*Reader C's own numbering: rows 201 on, Q-201 on, RF-201 on, REQ-201 on. Every finding keeps its bundle's standing; nothing is raised.
Every recommended answer is PROVISIONAL. Nothing here is declared complete. "B3 F12" = bundle 3's finding 12; "sp." = the spine's rows;
"am." = the Step 2 amendment's rows. No web search or fetch was run.*

## 0 · Reading log

- Brief read in full (T8_brief_03_Step3.md). Output file created first, with Write. List file read with Read: 14 entries; the brief's
  account of the list agrees with the list in every entry and span.
- Entry 1 (Datasheets/Step_3.md, FULL; wc 13 lines): read whole. First "# Kunlun — Datasheet · Step 3"; middle line 7 "|---|---|---|";
  last line 13 "names a real deficit to aim at". It says no research log exists and that Step 2's deficits do not exist yet; both are
  dated against the live sources (see Canon opened).
- Entry 2 (runbook 2569-2661, 93 lines): one Read. First "# Step 3 — Research"; middle line 2615 "the one least like the others.";
  last line 2661 blank (checked with sed).
- Entry 3 (generators 357-570, 214 lines): one Read. First "# 3. The capability frame"; middle line 463 "| **One absence** |"; last
  line 570 blank (checked with sed).
- Entry 4 (02_Spine.md, FULL; wc 762): three chunked Reads (1-260, 261-520, 521-762). First "# Kunlun — ULM Step 2: the spine";
  middle line 381 "     conditions their work needs." (five leading spaces, checked); last line 762 "| SP-24 | **The EXEMPT mark".
- Entry 5 (02.2_Step2_Amendment.md, FULL; wc 641): three chunked Reads (1-220, 221-430, 431-641). First "# Kunlun — ULM Step 2
  amendment (Stage B2)"; middle line 321 "| 166 | **Row 55's third term**"; last line 641 "| *Slips corrected* |".
- Entry 6 (Research_Logs/README.md, FULL; wc 135): one Read. First "# Research Logs — one per location"; middle line 68 blank (checked
  with sed); last line 135 "> prevent.*".
- Entry 7 (rulings 2095-2121, 27 lines): one Read. First "## `DR-147` · ✅ **KUNLUN'S STEP −1"; middle line 2108 "| | |"; last line
  2121 "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED".
- Entry 8 (Bundle 1, 41-54 then 269-542; 14 + 274 = 288 lines): one Read per span. First line 41 "## Questions researched"; middle =
  144th admitted = line 398 "| DE-4 | A separation distance"; last line 542 "*A REQ 1 is carried as Q-3."
- Entry 9 (Bundle 2, 44-54 then 317-659; 11 + 343 = 354): one Read per span. First line 44 "## Questions researched"; middle = 177th
  admitted = line 482, blank (checked); last line 659 "  the list), and each is on the documents wanted list." (two leading spaces).
- Entry 10 (Bundle 3, 54-73 then 320-618; 20 + 299 = 319): one Read per span. First line 54 "## Questions researched"; middle = 160th
  admitted = line 459 "## Dead ends"; last line 618 "| 8 | Reliability L44".
- Entry 11 (Bundle 4, 57-74 then 315-588; 18 + 274 = 292): one Read per span. First line 57 "## Questions researched"; middle = 146th
  admitted = line 442 "- **Scope, not contrast (entry 2 L2654):**"; last line 588 "| REQ-6 | To the orchestrator, procedural".
- Entry 12 (Bundle 5, 49-66 then 312-638; 18 + 327 = 345): one Read per span. First line 49 "## Questions researched"; middle = 173rd
  admitted = line 466 "- **Scale:** every case is a site"; last line 638 "  unbooked keeping can be named or left open."
- Entry 13 (Bundle 6, 37-50 then 269-493; 14 + 225 = 239): one Read per span. First line 37 "## Questions researched"; middle = 120th
  admitted = line 374 "| D11 |"; last line 493 "| REQ-4 | To the orchestrator, procedural: the graph-tool hook".
- Entry 14 (Bundle 7, 46-60 then 339-666; 15 + 328 = 343): one Read per span. First line 46 "## Questions researched"; middle = 172nd
  admitted = line 495 "| Heat kept away from a cold store"; last line 666 "| 9 | L44–46 (open items".
- All 14 entries read. Every positional line re-checked read-only with `sed -n 'Np'` inside its admitted range before the PROOF blocks
  were written. No grep, awk or other command was run on any file. The graph hook fired on Read calls; disregarded under `DR-145` item 2.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_3.md` | FULL, 1–13 | ✅ OPENED (read first) |
| 2 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2569–2661 | ✅ OPENED |
| 3 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 357–570 | ✅ OPENED |
| 4 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED |
| 5 | `…/Kunlun/02.2_Step2_Amendment.md` | FULL, 1–641 | ✅ OPENED |
| 6 | `Cities/Research_Logs/README.md` | FULL, 1–135 | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 | ✅ OPENED |
| 8–14 | `…/Kunlun/03.1_Step3_Bundle_1.md` to `_7.md` | each at its two admitted spans (questions; findings to the end) | ✅ OPENED, all seven |

**Where the datasheet (entry 1) differs from a live source (the live source governs):** (a) L8 says `Kunlun_Research_Log.md` does not
exist; bundle 1 RF-9 and bundle 5 Q-9 record that it now exists (the bundles cite it as their own list's entry) and the rulings span
cites it (L2102). (b) L3–4 and L12–13 say Step 2's deficits do not exist yet; the spine's §4 (rows 56–62) and the amendment's address
re-read (am. row 167) now name them. (c) L9 lists the four official picks only; the amendment profiles the whole researched list (LAW 0-P).
The datasheet is dated, as bundle 5 Q-9 says; its correction belongs to the after-the-run list (row 401 below). **Not opened:** the
spec, the contract, frame and Step 1, the group files, the unit files, the research log itself, the cold file, the candidate list, the
Founding Register, the symbol files, the city's culture, robot-culture, personality, megasheet and vision files, `Test_Runs/`, the
memory folder, the graph output. Lines in entries 4, 5 and 7 that name another location were read as national canon or method only.

**Generators used** (the contract's rows, as spine L85–91 cites them): **G2** (contract L245), **G3** (L246) and **G4** (L247, PARTIAL) as
the three anchors; **G5** (L248, PARTIAL) and **G8** (L251, counted once, downstream of G3) in support; **G7** (L250) through the
amendment's whole-list profile (`DR-138` item 2; `DR-144`; `DR-146`); **G6** (L249) absent, "none is sited here"; **G1** (L244) deferred,
not opened (`DR-8`). This piece adds no generator: it reads Stage 3A's research (entries 8–14) against these rows.

## 1 · 3.1 Research the deficit

*Each deficit is the spine's (§4 addresses and its conflicts), as the amendment amends it. "Has it" = the real culture or practice the
bundles found holding the missing thing; the contrast is what it writes about Kunlun. Standings are each bundle's own.*

| # | Deficit (spine / amendment rows) | Real practice that has it (bundle row, standing) | The contrast it writes |
|--:|---|---|---|
| 201 | **Supply: no warmth or power of its own** (sp. 7, 15, 56; am. 25) | A windier plateau site carried by wind, 20 h of storage in a model (B3 F30, ONE); a coastal station on wind, sun, batteries and hydrogen (B3 F31, ONE); a high town heated over 90% by local sun (B3 F35, ONE) | The site's wind is low (B3 F23, VERIFIED low), below every turbine's cold rating (B3 F27, VERIFIED) and was ruled out by those who built power there (B3 F26, ONE); the dark has no sun (B3 F33). So every unit of dark-season warmth and charge is stored or imported (B3 chain 1): sp. 56's "in the parent" gains a researched ground and stays PROVISIONAL |
| 202 | **The same, from outside** (sp. 65's request: a real culture that heats a still, cold, high place from outside) | A plateau city heated by gas liquefied far away, priced within reach by a subsidy (B3 F36, ONE); huts supplied by helicopter (B3 F38, ONE); a 1,076 km pipeline up a plateau (B3 F39, ONE); a far-north annual delivery (B3 F40, ONE); sealift (B3 F41, VERIFIED practice) | Every case is supplied in an open season and most can close or have sun; Kunlun cannot close (am. 34) and its coldest months are sunless. Only the mechanism carries: supply from outside, by one carrier, at a multiple of the price (B3 F6, ONE each) |
| 203 | **The store's form and span** (sp. 44; am. 55, 97) | Plateau stations stocked in summer for nine months (B3 F1, VERIFIED); a few multi-week hauls a season (B3 F2, VERIFIED); a platform's yearly fuel store that ran out on a date (B3 F9, ONE; F10, ONE) | The store's span is set by the road's closure (B3 chain 4), and a stored supply fails by exhaustion, late and foreseeably (B3 chain 2). A liquid store is not kept by the cold (B3 F11, VERIFIED), and a charge reserve must itself be kept warm (B3 chain 5, canon-grounded through the cold file): am. 55's "the cold keeps it" narrows to material stores |
| 204 | **Warmth** (sp. 8) | Warmth as the power plant's by-product (B3 F14, VERIFIED cogeneration; B5 F55, VERIFIED) | Warmth and charge are one supply and fail together, at once (B3 chain 3); the instruments are a warmth load too (B7 F2, VERIFIED): sp. 8's demand is not only the residents' rest |
| 205 | **The day's edges** (sp. 4, 57: nowhere at all, latitude) | The polar night's own divisions: a daily noon twilight swell (B1 F11, VERIFIED at midwinter, shoulders calculated); a monthly moon, up about a third of each month (B1 F14, VERIFIED); aurora about half the time (B1 F17, presence VERIFIED) | No sunrise, but the sky still divides most of the dark: the address holds for the sunrise only (B1 Q-7); the made night (sp. 10) has a sky-given swell to lean on in the shoulder weeks, not at midwinter (B1 chain 4) |
| 206 | **The dark as an instrument** (sp. 2; CF-2) | Visible-light dark is ~32 unbroken days (B1 F9, VERIFIED); near-infrared ~74–88 days (B1 F10, ONE with calculation); terahertz needs dryness, not dark (B1 F4, VERIFIED winter optimum); thermal infrared all year (B1 F5, ONE) | "Sunless is not dark": ~131 sunless days stand; the observing year has a peak, not a plateau, in the coldest, clearest weeks (B1 chain 4). CF-2 holds for observing by light only (B1 chain 5) |
| 207 | **No moisture** (sp. 6) | The air is the driest measured in amount (B4 F7, VERIFIED qualitative; B1 F2, VERIFIED for terahertz) and near saturation over ice in effect (B4 F8 mechanism VERIFIED; B7 F14, ONE: the narrower kept, row 334) | Dry in amount, saturated in effect: outdoors the problem is frost, not drying (B4 chain 5); the dry place is the warmed interior (B4 F10, ONE with computation) |
| 208 | **Human presence** (sp. 5, 58: nowhere at all, physics) | Places closed for the excluded people's own safety: a volcanic exclusion zone hardened after deaths (B6 F39, VERIFIED); an asbestos town closed for good (B6 F40, VERIFIED); a breathing body meets about 4,390–4,540 m here (B4 F3, VERIFIED inputs, computed) | Those closures answer hazards that may end and need permits and patrols; Kunlun's rests on the site's altitude and cold together (spec L91 through am. 124) and needs no patrol of residents (B6 divergences). Human bodies only; nothing is written for a robot's body |
| 209 | **The practice not handed down** (sp. 21, 59; am. 139) | Relearning from records works where the result can be tested: an engine built from insufficient drawings that works (B5 F4, VERIFIED); a galley rebuilt from texts and learned at sea (B5 F12, VERIFIED); telescope makers from print then a teacher (B5 F6, ONE). It fails or splits where only people can check: a revived language (B5 F7, ONE); performance from treatises (B5 F10, ONE); a capability rebuilt with difficulty after its people left (B5 F2, VERIFIED) | The test decides which reading holds (B5 F15, UNVERIFIED inference; count 3): the seam at the founding is sharp where the work has no test and soft where the sky referees (B5 cause 1). The address "nowhere at all" holds for the handed-down form; the capacity half goes to row 315 on |
| 210 | **No road to its own subnet's coast** (sp. 29, 60) | A roadless capital, contested because others must travel to it (B5 F51, VERIFIED); a roadless territory held by scheduled carriers and presence (B5 F52, ONE); an island polity with no connecting roads (B5 F53, ONE) | Where no one must travel to the member the tie holds quietly: Kunlun cannot be visited by humans and is not its subnet's seat on any admitted line, so am. 47's "slack without a contest" stands, its condition written (B5 Q-8) |
| 211 | **No university setting** (sp. 25, 61; am. 10) | Formation at the work through low-risk productive tasks (B5 F35, ONE); an observatory's own training group (B5 F37, ONE); a rebuilding redone every twenty years as the handover itself (B5 F34, VERIFIED skill transfer); a yearly handover passing the unwritten layer (B5 F36, ONE) | Formation exists without a school; Kunlun's keepers live for centuries, so nothing in their lifespans forces a handover, and the first one could come late and all at once (B5 cause 8). Sp. 61 stays diffuse, provisional (am. 167) |
| 212 | **A keeping nobody orders** (CF-4, narrowed to the relay and the archive, am. 147) | Keepings carried by a rite since 1443 (B5 F41, VERIFIED), by trade from 1693 (B5 F42, VERIFIED), by a wager since 1917 (B5 F43, ONE), by recognized tenure (B5 F45, VERIFIED), by one keeper's persistence (B5 F49, VERIFIED core); lapses by a stopped instrument (B5 F46, ONE), a service nobody kept (B5 F47, VERIFIED), an overloaded lone keeper (B5 F48, ONE) | None of these supports is on Kunlun's lines (B5 cause 9; Q-6): the relay and archive are kept by disposition with nothing written to carry them when disposition fails |
| 213 | **The relay's watch through the shared night** (sp. 18, RF-13; am. 52) | Remote control from one center (B2 F1, ONE; F4, VERIFIED); a radar line run unstaffed (B2 F2, ONE); lights-out with a hand on call (B2 F6, VERIFIED); follow the sun (B2 F16, VERIFIED); windows set by orbit with a thin channel always on (B2 F19, F21, VERIFIED) | Contact can be kept with nobody awake at the antenna (B2 RF-1); spec L258 closes a handover to another city on the orbit side (B2 chain 1), so the relay breaks the shared night only where a fault needs hands before morning (B2 chain 2) |
| 214 | **The relay's onward link** (am. 46) | A satellite hop to someone else's network (B2 F22, ONE); a doubled cable (B2 F25, ONE); fiber off a quiet site (B2 F32, VERIFIED); a crosslinked polar constellation (B2 F31, VERIFIED); the bulk record carried by hand (B2 F29, VERIFIED) | Kunlun's lines give one road; the bulk record could leave by road with a thin channel through the air (B2 chain 5); no carrier is written (B2 Q-6) |
| 215 | **The city cannot live near its instruments without spending their conditions** (am. 30, 50, 79) | Separation by tens to hundreds of meters at the site (B1 F25, VERIFIED); a 20 km dark sector (B1 F27, VERIFIED); transmitters 1,700 m off a protected sector, shielded and aimed low (B2 F41, VERIFIED); a quiet zone (B2 F45, VERIFIED); fiber instead of radio (B2 F32, VERIFIED) | The dome is flat (B1 F33, VERIFIED) and has no prevailing wind (B1 F19, ONE), under a ~14 m lid (row 333): protection only by distance in every direction, by height above the lid, or at the source; a ring, not a sector (B1 chain 7) |
| 216 | **Equipment made for lower ground** (am. 34; sp. 9) | Derating tables for thin air (B4 F5, mechanism VERIFIED); temperature grades for electronics (B7 F1, ONE); specialty greases (B7 F7, ONE); spares bought in (B7 F12, VERIFIED) | Some machines at the real site are left to stop in winter (B7 F10, VERIFIED); Kunlun's resident keepers can mend in the dark, paying in outdoor stillness (B7 F11, ONE; chain 3) |
| 217 | **The archive's renewal** (am. 44, 38) | Base, active and custody forms (B7 F30, VERIFIED temperatures; F31, VERIFIED); a withdraw-regrow-redeposit loop (B7 F37, VERIFIED withdrawals); a powered growing room (B7 F43, ONE) | The cold keeps only dry, orthodox seed and ice (B7 F38, VERIFIED); every active function costs warmth or a growing room (B7 chain 6): am. 44 narrows to "cannot regrow without a powered growing room" |
| 218 | **Static in dry air** (am. 48) | Dry polar air builds static that destroys electronics (B4 F11, VERIFIED; B7 F20, VERIFIED) | The wind-driven half is small in this calm (B4 F12) and the ice cannot earth it (B4 F13, ONE): static is a handling matter of the warm rooms (B4 chain 6) |

## 2 · 3.2 Substitute institutions

*Real workarounds for a missing formal capacity, each a form only; none adopted.*

| # | Missing capacity | Workaround (bundle rows, standing) |
|--:|---|---|
| 219 | A continuous supply | A store laid in once in the open season, sized to the cut (B3 F1, VERIFIED; F9, ONE; F41, VERIFIED practice) |
| 220 | A single point of failure | A separate reserve plant and store, not a bigger tank (B3 F7, VERIFIED) |
| 221 | A rule for a lean season | Warmth and power kept first, other uses shed, emergency fuel held back (B3 F8, ONE each) |
| 222 | Removal by weather | Discards leave by the supply line's return trip; what is not sent out stays in the ice (B3 F20, F21, VERIFIED) |
| 223 | A night watch at the antenna | Remote watch, lights-out with a paged hand, interval upkeep with a stocked store (B2 F1, F2, F6, F12, F14) |
| 224 | A thick continuous link | A thin always-on channel for the urgent, bulk waiting for a window or carried by hand (B2 F21, VERIFIED form; F29, VERIFIED) |
| 225 | A night shift for contact | Handover across longitudes, "follow the sun" (B2 F16, VERIFIED); closed for Kunlun's orbit side by spec L258 (B2 chain 1) |
| 226 | Terrain to hide transmitters and lights | Distance, aiming, shielding, schedules and logs, reduced power, fiber, a quiet zone, monitors (B2 F32, F41, F42, F45, F46; B1 F25, F27) |
| 227 | A school or a teacher | Formation at the work (B5 F35); a scheduled re-doing that is the handover (B5 F34); a handover carried by a recent returnee (B5 F36) |
| 228 | Elders to judge a relearned practice | The test as referee (B5 F15, UNVERIFIED); rival readings settled by a ruling or compromise form (B5 F7; cause 5) |
| 229 | Practitioners who left | The plant read by taking it apart (B5 F17, VERIFIED) |
| 230 | A reader who knows the record | A record that carries its own key, simplest layer first; a living relay of knowers (B5 F24, F25, VERIFIED; F27, ONE; F28, VERIFIED frame) |
| 231 | An order behind a keeping | A carrier other than the science: a rite, a trade, a wager, recognized tenure; a decree as the ordered contrast (B5 F41–F45) |
| 232 | A lapse signal | Redundancy added after a lapse (B5 F46, ONE); a booking won only after a failure noticed far away (B5 F47, VERIFIED; cause 10) |
| 233 | A road to the member | Scheduled carriers and offices present in each community (B5 F52, ONE) |
| 234 | Archive staff who test | Custody: the depositor owns, tests and alone withdraws (B3 F19, VERIFIED core; B7 F31, VERIFIED); a safety copy kept elsewhere (B7 F45, VERIFIED) |
| 235 | Refrigeration | A store in natural cold with no machinery: a snow cave near −52 °C (B7 F48, ONE; B4 F21, ONE); ice cellars in frozen ground (B5 F57, ONE) |
| 236 | Distance between a store and its keepers' heat | Heat-making equipment moved to a separate building (B7 F51, ONE) |
| 237 | Frost-free optics | A named daily clearing task, heated housings and blowers, at a cost to the image (B7 F8, VERIFIED; F13, ONE) |
| 238 | A legal form for a safety closure | Entry only by permission beside a round-the-clock watch (B6 F39, VERIFIED): a Phase 7 form after the DCI, never a reason or a model |

## 3 · 3.3 Prioritization (by difference, not tier)

**The whole pick list was researched** (LAW 0-P, `DR-144`): the amendment profiles every row of the official and candidate lists through six
groups, the top of the whole-list chain (`DR-151`, as the brief names it), and Stage 3A's seven bundles researched the rows the spine
(rows 65–68) and the amendment (rows 226–231) handed to Step 3. **Tiers set how prominently a pick figures in the place, never how deeply
it is researched** (`DR-145`; entry 2 L2615). What weighs most here, by how far it moves the spine from what it already holds:

| # | Bundle rows | Why it weighs, by difference |
|--:|---|---|
| 239 | B1 F9, F11, F14, F17 | It replaces a single condition (the dark) with a structured sky: the least like anything the spine assumed (rows 2, 4, 10, CF-2) |
| 240 | B3 F23–F28, F33; chains 1, 4 | It turns the spine's largest silence (row 44) from an inference into researched physics: no local dark-season wind or sun; supply in seasonal pulses |
| 241 | B4 F8; B7 F14; B4 F14–F16 | It contradicts a whole-list strength in part (am. 19: the dry air as an archive strength): the outdoor air saturates, and dryness is made |
| 242 | B1 F21–F31; B2 F41–F46 | It gives am. 50's "keeping the dark and quiet" its physics: a lid, no wind, a flat dome, reflecting snow; the discipline becomes everyone's |
| 243 | B7 F2, F8, F10; B4 F20; B7 F26 | It adds the instruments as a warmth load and splits the cold into surface (seasonal) and buried (steady): CF-1 gains objects |
| 244 | B5 F15, F17; causes 1, 3, 9 | It feeds Step 3.6 and shows CF-4's relay and archive carry none of the real supports of an unordered keeping |
| 245 | B6 F11, F14, F20 | It shrinks the official picks' independent weight: one funder reaches picks 1, 3 and pick 2's program legs |
| 246 | B2 chain 1; B1 chain 1 | It reads the site's "position for radio" as upward (orbits by pass), not across the plateau |
| 247 | Weighs least | Ornament rows (B1 11, B2 8, B3 several, B4 8, B5 6, B6 26 not CHANGES, B7 8): kept as each bundle marks them, carrying nothing |

## 4 · 3.4 The source is not a specification

### Divergences (where Kunlun need not follow a source)

| # | Divergence | Bundle rows |
|--:|---|---|
| 248 | **Technology:** every real answer is 20th–21st century fuel, batteries and engines; only the forms carry (store, reserve, by-product warmth, warmth-first, removal on the supply line); a robot's charge stays electric charge from the supply (`DR-140` item 4) | B3 divergences |
| 249 | **Scale:** crews of 2 to a few thousand never settle a city of 148,497; mechanisms only (am. 220; `DR-4`) | all seven |
| 250 | **Human bodies:** pressure altitude, sleep by day, meals, gloves, frostbite, acclimation for staff are human; nothing is written for a robot's body (spine L20) | B4 F3, F4; B6 F1; B7 F22 |
| 251 | **Pristine figures:** seeing, clear fraction and radio quiet were measured with no settlement; they are what the dome offers before the city spends any of it | B1 divergences |
| 252 | **Era:** today's geomagnetic pole wanders (B1 F39); today's satellites, operators, bands and rates are not the height's orbital population | B1, B2 |
| 253 | **Geostationary links** that work at lower polar latitudes do not carry to the dome | B2 F24, F48 |
| 254 | **Hwy 37's season:** canon closes it "through the deep polar night"; real fleets are rated to about −50 °C; the length is asked, not inferred | B3 F4; Q-202 |
| 255 | **The airport:** canon's host list governs; the real site had at most a prepared summer snow runway | B3 F44–F46 |
| 256 | **Closing for winter:** the huts close; Kunlun cannot (am. 34) | B3 F38 |
| 257 | **Sunny high towns** have sun in their heating season; Kunlun's coldest months have none; **windier sites** get wind; this one does not | B3 F30, F31, F35, F37 |
| 258 | **Archive set points** (−18 °C, 5–10 °C) answer built freezers; Kunlun's ambient below the surface is the store | B7 F30, F31 |
| 259 | **Unattended winters** at the real site: Kunlun's keepers are resident and can mend in the dark | B7 F11; B2 divergences |
| 260 | **Safety closures** answer hazards that may end; Kunlun's ban needs no patrol, keeps its robot population and excludes only humans | B6 divergences |
| 261 | **Rites, wagers, faith and awards** carry only their mechanism (a carrier other than the science); content waits (`DR-140`) | B5 divergences |
| 262 | **Timescale:** "fifteen generations" may be a handful of Kunlun's keepers; the carrier transfers, the timescale does not | B5 divergences |
| 263 | **Habitation at a distance from the instrument:** Kunlun inverts it (am. 107); the summit is the town | B1 chain 7; am. 30 |
| 264 | **Real-world law** (a treaty annex, a quiet-zone statute, a court ruling) is not Tepenian law; law waits for the DCI | B2, B3, B6 F43 |

### Independent convergence across the bundles (`DR-141` item 3; entry 2 L2620)

*Connection checked only from what the bundles record; a shared root counts once; where bundles counted differently, the count that
claims least is written and the split named. None of these is a G7 count unless the bundle says so.*

| # | Practice, and the same reason | Count written (claims least) | Split, connection |
|--:|---|--:|---|
| 265 | Plateau sites chosen for dry, still, cold, dark air | **1** (on G2's root) | one shared site-testing literature (B1 (a)) |
| 266 | Near-pole ground stations take polar orbiters every pass | **physics, not a count** | B1 (b); B2 "polar passes"; B6 F47 |
| 267 | Exhaust, heat, light and radio kept off instruments | **1** for the bundles' own legs | B1 (c), B2 (transmitters) once until diffusion is checked; am. 105's 6 stands as written, not added to (row 348) |
| 268 | A remote node unattended or run from a center, local hands at intervals | **3 firm** | B2; agencies counted once |
| 269 | A thin always-on link plus bulk carried physically | **1** | B2; the shared root rests on an unopened snippet (B2 Q-9) |
| 270 | An onward line built by or for a remote site | **2 firm** (3 if unconnected) | B2 |
| 271 | A relay's form displaced by its era's carrier | **2** | B2 F13, F15 |
| 272 | A summer bulk haul to plateau stations with a dark-season store | **1** (3 provisional) | B3; diffusion of traverse practice unchecked (B3 Q-12) |
| 273 | A seasonal bulk window with a store sized to the cut | **3** | B3; B2 F14's repeaters stocked for winter is a further possible leg, not added (unchecked) |
| 274 | A high, cold place heated with energy from outside along one line | **3** | B3 (huts, pipeline, plateau stations once) |
| 275 | Heat from the power plant's waste heat | **1** | B3 (one diffused engineering practice); B5 F55's "two unconnected programs" is a standing, not a count (row 350) |
| 276 | Discards returned to the coast | **1** | B3 (one protocol root) |
| 277 | Static from dry air at unconnected bases | **2** | B4 (a) |
| 278 | Designing to firn bearing and settlement | **1** | B4 (b), connection unchecked |
| 279 | Natural cold as free storage | **1, with G2** | B4 (c); B7 counts 2 on G2's root; am. 102 counts it once with G2: never an independent generator |
| 280 | Pointing drift on firn | **physics, not a count** | B4 (d) |
| 281 | Testable relearning from records | **3** | B5 F15 (the least any reader claimed) |
| 282 | Records alone lose what was never written | **3** | B5 F16 |
| 283 | A record without its key is nearly unreadable | **2** | B5 (plates; satellite records) |
| 284 | Volunteers keep retired dishes; watchers outside the paid work | **1** (dish pair) · **3** (wider set) | B5 Q-3: two leg sets, both written |
| 285 | Practice carried from another purpose to an instrument | **1** | B5 (training partners unchecked) |
| 286 | Records kept by a non-scientific carrier | **not pooled** (the river-breakup wager **2**) | B5: reasons differ |
| 287 | The observatory night shift | **1, as a forcing by the sky** | B6 F9, Q-1; am. 103 |
| 288 | Places closed for the excluded people's own safety | **2** (volcanic zone, asbestos town), form evidence only, not G7 | B6; the reactor buildings reserved (RF-8 there) |
| 289 | Frost kept off optics by heat at a cost to the image | **1** (2 at most) | B7: reader B's "2" on a wider leg set; the claims-least 1 written |
| 290 | Cold slows decay but does not stop it | **2** | B7 (seed physiology; film) |
| 291 | A copy kept elsewhere against loss of one site | **2** | B7 |
| 292 | Instruments stopped or failing in winter cold | **2** (one per site) | B7 |
| 293 | Root (a), the national science foundation: picks 1, 3 and pick 2's program legs | **once** for practices the funder decides | B6 F10–F12, F14 (row 109: once, B6 Q-4) |

## 5 · 3.5 The two failure modes

### Transcription risks (a costumed version of somewhere real)

| # | Risk | Why it is refused | Bundle rows |
|--:|---|---|---|
| 294 | Day-sleeping observers, monastery dormitories, midnight lunches | A human body's sleep; residents charge; the dark season is continuous | B6 F1, F2 |
| 295 | Human supply communities (food, sealift towns, plateau towns) | The food half does not carry; robots eat on no admitted line (am. 211) | B3 divergences |
| 296 | A shrine's rite, a lake's ritual, betting contests, award emblems | Faith, games and occasions wait (`DR-140`); only the carrier mechanism | B5 divergences |
| 297 | Quiet-zone statutes, treaty annex, court rulings | Law waits for the DCI | B2, B3, B6 |
| 298 | Today's constellations, operators, schedules, window lengths | The height's orbital population is unwritten | B1, B2 |
| 299 | The real station's operator, program, staffing and history | `DR-19`, `DR-24`: logged not used by every bundle | all seven |
| 300 | Robots working where humans cannot (reactor buildings) | Invites the robot-as-machine image the cautions refuse; held | B6 F42 |
| 301 | Crew sizes, tonnages, kW, liters as Kunlun's figures | Comparables only, never transferred | B3, B7 |

### Vivid details cut (the bundles' cuts, kept cut, and this reader's own)

| # | Cut | Reason | Where |
|--:|---|---|---|
| 302 | Magnetic conjugate point; bent mast; camera shell; orbital rings as a named proposal; moonlight work from blogs; aurora as spectacle; record temperatures; a 1979–80 solar run's history | interesting only; none follows from a Kunlun line | B1 |
| 303 | Moon-landing broadcast; polar bears; bare-handed bolts; cable sabotage; pay in coffee; helicopter laundry; summit tourism | the same | B2 |
| 304 | Superlatives; "first in history" landings; a reactor's nickname; a hut cat; jet fuel in home tanks (kept only as "substitution under shortfall") | the same | B3 |
| 305 | "Coldest place on Earth"; buried stations; a statue on the snow; snack food that never stales | the same | B4 |
| 306 | The capacitor lead; the impurity's mystery; the shrine's timber; the golden disc; "atomic priesthood" | the same | B5 |
| 307 | Two eggs at midnight; the sleeping sign as a prop; the donor's phone call; snake legends; a 110% funding sum | the same | B6 |
| 308 | The war behind a vault withdrawal; "doomsday" framing; human embryos; tin pest; regrown ancient plants; centuries-claims for film | the same; tin pest is contested and weak at this cold | B7 |
| 309 | **Cut here:** the −98 °C satellite surface figure written for the summit | it is a skin temperature in small basins, not the summit's air; held (contract REQ-15) | B4 F40 |
| 310 | **Cut here:** −82.5 °C as the site's record | UNVERIFIED across bundles (row 328); the spec governs | B1, B3, B4, B7 |
| 311 | **Cut here:** ice fog over the city as an image | conditional on water vapor no admitted line releases | B1 F32 |
| 312 | **Cut here:** "a global common" governance for any archive | governance is law; only the physical form of the snow cave carries | B7 F48 |
| 313 | **Cut here:** the 0.14% or 0.10% indoor humidity as a figure | inference only, two bases (row 344) | B4 F10; B7 F24 |
| 314 | **Cut here:** "fault waits for summer" as Kunlun's | the real site's unattended winters; held only as a candidate "waits for a volunteer" | B7 chain 3 |

## 6 · 3.6 The Unrecognized Instrument (entry 3 §4.2; bundle 5)

*Run after the profile, never before. Candidates only, none adopted. Found second, each sharpens the deficit: the city holds the answer and
does not see it.*

| # | What the city may already hold | The capacity it would carry | Bundle rows | Condition |
|--:|---|---|---|---|
| 315 | The relay keepers' radio skill | radio observing, and a reading of the seam as a change of instrument | B5 F18–F21; cause 6 | held until what the city observes by is written (am. Q-11; B5 Q-4) |
| 316 | The upkeep trade's work on the inherited plant | reading the station's lost practice from its equipment | B5 F17; cause 3; RF-4 there | taking an instrument apart spends the inheritance (sp. 22) |
| 317 | The daily cataloging, with the founders' own era's skills | a surviving reading practice, the carrier records alone lack | B5 F8, F9; cause 4; am. 139 | sp. 21 narrowed by handed row 38 |
| 318 | The sky that "does not misreport itself" (sp. 1) | a referee for relearned observing practice | B5 F15; B1 F16 (clear 83%) | sharpens: the relay and the catalog have no such referee (B5 Q-4) |
| 319 | The resident outside the function, and the free share | a reserve of practice when the paid watch thins | B5 F20, F39, F45; cause 12 | sp. 19's tolerance stands; the place stays reserved (Step 1 Q-9) |
| 320 | Heat from any machines the city runs | a local share of warmth | B5 F55, F56; B3 F14 | unwritten machines; the heat would sit near the instruments (am. 50, 69) |
| 321 | The cold that keeps the archive | a material reserve kept for nothing | B5 F57, F29; B7 F26 | a charge reserve is not kept by the cold (B3 chain 5) |
| 322 | The supply store itself | a visible gauge for the distributed warmth cost (am. 63) | B3 chain 2 | a falling store can be read by anyone who looks |
| 323 | The relay's thin always-on channel and its alarm | a lapse signal, which the catalog lacks (sp. 17) | B2 chain 2 | the relay announces its own failure; the catalog does not |
| 324 | The buried ground | a stratigraphic record of what the city did, kept without meaning to | B4 chain 1, F32 (UNVERIFIED inference); B1 chain 8 | spine RF-7 narrowed to burial |
| 325 | The records already held | answers to questions never asked when they were kept | B5 F50; B7 chain 10 | am. 4 (worth arrives later) |

## 7 · Cross-bundle reconciliation

*Every point where two bundles disagree, settled at the reading that claims least, or left open with both sides.*

| # | Point | Bundles, rows and sources | Settled as |
|--:|---|---|---|
| 326 | Air pressure | B1 F49: 586 hPa (2011; Hu 2014), ONE · B3 F25 and B7 F6: 574 hPa (2005), ONE · B4 F1: 574–586 hPa, VERIFIED as a range | The range VERIFIED; each single figure ONE SOURCE; both years named |
| 327 | The custody vault's keeper does not test (the depositor does) | B3 F19: ONE SOURCE (germination tests) · B7 F31: inside a VERIFIED core (an independent review plus the vault's pages) | **ONE SOURCE** for the testing clause until it is read at both sources; the custody core VERIFIED in both |
| 328 | Record low −82.5 °C (July 2005) | B1 RF-10: ONE (C read it) · B3 F48: UNVERIFIED (not found by B) · B4 F39: ONE (one agency) · B7 F29: ONE, attribution unclear | **UNVERIFIED**, the narrowest, until a fetch shows it tied to the station; spine's −77.0 °C governs in-run |
| 329 | 10 m firn about −58 °C | B3 F47: VERIFIED · B4 F20: ONE (one root) · B7 F26: ONE (one root, three documents) | **ONE SOURCE** |
| 330 | Near-surface snow density | B3 F49 and B7 F27: under 0.2 g/cm³, ONE (one root) · B4 F35: 300–310 kg/m³ VERIFIED, under 0.2 the outlier | B4's working value, the older figure named as the outlier; both kept |
| 331 | Accumulation | B3 F49: 1–3 cm w.e. a year, ONE · B7 F27: 1–2 cm, 1.25–1.5, ~3.4 (one root), ONE · B4 F33: 22–24 mm VERIFIED | Compatible (22–24 mm lies inside 1–3 cm); the design grade's 18 mm sits below the long means; open as B4 Q-3 |
| 332 | Annual mean | B1 F50: −50.4 °C (2005–2020), ONE · B3 F47: −51.7 °C at 2 m (2005–06), ONE · B4 F38: −50.2 / −55.9 °C halves, data ONE · READER −53.9 °C | No contradiction declared: different heights, periods and a record not shown homogeneous; the spec's ~−54 °C governs |
| 333 | Inversion lid and ~14 m boundary layer | B1 F21, F22: VERIFIED · B4 F22: VERIFIED · B3 F32: ONE ("one collaboration, two instruments") | **ONE SOURCE** until whether the sources share a collaboration is checked |
| 334 | Near-ice-saturation of the outdoor air | B4 F8: mechanism VERIFIED, site statement ONE · B7 F14: ONE | **ONE SOURCE** |
| 335 | Geostationary elevation | B1 F43: VERIFIED (geometry with calculation) · B2 F48: horizon limit VERIFIED; B2 F50: ~0.9° UNVERIFIED (unsourced radii) | The ~81.3° limit VERIFIED; the ~0.9° figure UNVERIFIED |
| 336 | Dipole pole distance ~4.8° | B1 F36: VERIFIED (NOAA, plus published −84.9°) · B2 F54: ONE plus computation | **ONE SOURCE plus computation**; B1's published second figure named as what would settle it |
| 337 | "Deep in the polar cap" | B2 F54 and B2 HF-2 use it · B1 F38: in corrected coordinates near the cusp latitude; the wording not written | B1's narrower reading: dipole latitude about −85° only; the wording not used (B1 Q-2) |
| 338 | Polar orbiters every pass **at the site** | B1 F41: VERIFIED for near-pole stations · B2 F51: VERIFIED at those latitudes, UNVERIFIED at the site · B6 F47: VERIFIED mechanism at 78°N | At the site itself an inference from latitude: **UNVERIFIED** |
| 339 | Radio horizon from a mast | B1 F47: UNVERIFIED (calculation), 23 / 41 km · B2 F53: formula VERIFIED, 22.6 / 41 km by hand | Formula VERIFIED; figures by hand; they agree |
| 340 | Distances to the three nearest posts | B1 F48: 439, 555, 519 km (calc) · the research log: 445, 556, 523 km (B1 RF-6; B2 F53 cites the log) | Both given; the reason is open; no finding turns on it |
| 341 | Wind at 2005–06 and 2011 | B3 F23: 2.4 m/s over 2005–06 · B4 F12, F41: mostly under 3 m/s (2005–06) · B1 F18: medians 2.0 / 2.4 m/s at 9 / 14.5 m (2011) | Compatible; "2.4 m/s" stands on two different bases; both kept with heights and years |
| 342 | Winter wind | B1 F20: gusts unmeasured, a source-death · B3 F24: one winter measured at a mast, 4.5 m/s (ONE) · B4 F41: the gap VERIFIED | "Low in the measured months; winter measured once" (B3 chain 12) |
| 343 | A wind turbine at the real site | B3 F26: a 10 kW design, ~1 kW expected, no measured result (ONE) · B4 RF-12: a turbine "did not work at all" (Shang 2020) | **Left open, both given**; nothing rests on either (spine RF-8 stands on B3 F23, F27) |
| 344 | Warmed outside air's RH | B4 F10: ~0.10% at 20 °C from −53.9 °C (ONE, computed) · B7 F24: ~0.14% at 15 °C from −54 °C (UNVERIFIED inference) | Different target temperatures; both inference-grade; **UNVERIFIED** for any use (Q-229) |
| 345 | Over-drying seed | B4 F16: the optimum moves wetter in the cold (ONE) · B7 F39: harm disputed (UNVERIFIED) | The optimum ONE SOURCE; harm from over-drying UNVERIFIED |
| 346 | Frost-clearing convergence | B7 table: 1 (A, C), 2 at most · reader B's 2 | **1** |
| 347 | Seasonal window legs | B3: 3 · B2 F14 (repeaters stocked for winter) outside B3's legs | 3; B2 F14 not added (unchecked) |
| 348 | Emissions kept off instruments | B1 (c) once · B2 once · am. 105: 6 (G2's) with a diffusion caution · B6 F38: local codes plus a spreading model (ONE, summary) | Bundles' legs once, not added to am. 105; am. 105's 6 stands as written; the caution stays unresolved |
| 349 | Waste-heat count | B3: once (diffused practice) · B5 F55: VERIFIED, "two unconnected programs" | B5's is a standing on a fact; the count stays **1** |
| 350 | Group 3's funder | am.: "open, not joined" · B6 F20: very probably root (a), the join UNVERIFIED | **Open, not joined**, pending the unit file (REQ-202) |
| 351 | The real site's runway | spine RF-5: "ice skiway" (stations file L31) · B3 F44: a prepared summer snow runway, no permanent airstrip shown (ONE; permanent UNVERIFIED) | The narrower: a summer snow runway at most; canon's airport host list governs |

## 8 · Proposed amendments to the spine and to the Step 2 amendment

*Proposals beside the named rows; nothing is rewritten.*

| # | Row | Proposal (moves · narrows · adds · stands) | Bundle rows |
|--:|---|---|---|
| 352 | Spine row 1; L114 | NARROWS: what lies still is kept by burial in order (~6–8 cm of snow a year), the surface reworked at centimeter-to-decimeter scale; depth chooses the cold | B4 F28, F32, F36; B7 F26 |
| 353 | Spine row 2 | NARROWS: ~131 sunless days, ~32 days of unbroken visible-light dark; the air is an instrument by band; its third order (use does not use it up) held, since the city spends the lid | B1 F9, F10, F21–F31; B1 Q-6 |
| 354 | Spine row 4; row 57 | NARROWS: no sunrise or sunset; a daily noon glow through most of the polar night, a monthly moon, aurora; row 57's address stands for the sunrise only | B1 F11, F14, F17; B1 Q-7 |
| 355 | Spine row 6 | NARROWS: dry in absolute water, near saturation over ice in effect; frost on exposed surfaces | B4 F7, F8; B7 F14; B4 Q-8 |
| 356 | Spine row 7; RF-8 | NARROWS to the dark months (the light months have sun); RF-8 moves from inference to research: wind too little and too cold to carry a load | B3 F23–F28, F33; B3 Q-6 |
| 357 | Spine row 8 | ADDS: warmth and charge one supply, failing together; the instruments a warmth load; invisibility stands, its ground the supply's form | B3 F14, chain 3; B7 F2 |
| 358 | Spine row 9 | ADDS: electronics grades, temperature swing, ice in gears, thin-air derating, spares; some machines left to stop | B4 F5; B7 F1, F5, F9, F10, F12 |
| 359 | Spine row 10 | ADDS: two outside clocks beside the made night: the sky's noon swell and lunar month, and the orbits' passes | B1 chain 4; B2 F19, chain 3 |
| 360 | Spine row 11; REQ-6; SP-1 | ADDS a size: ~22–24 mm w.e. measured, retention ~94–96%, density ~300–310 kg/m³, ~6–8 cm of snow a year; REQ-6 met in part | B4 F33–F36; B4 Q-3, Q-4 |
| 361 | Spine row 17 | NARROWS: a relay lapse is noticed at the next expected window; space weather adds a cause outside the keepers' control | B2 chain 4; B1 chain 12 |
| 362 | Spine row 18; RF-13; REQ-9 | Stays conditional; the forms side by side; spec L258 closes a city handover on the orbit side | B2 forms table, chain 1; B2 Q-1, Q-4 |
| 363 | Spine row 28; spec L173 | ADDS: upward contact by pass; no line of sight across the plateau; geostationary at the horizon | B1 F41–F48; B2 F48–F53 |
| 364 | Spine row 30 (provisional) | ADDS: arrivals in seasonal pulses; the road's closure sets the store's span; stays provisional | B3 chain 4 |
| 365 | Spine row 44 | NARROWS: seasonal bulk, a store sized to the closure, a separate reserve, a road both ways; the supplier stays unwritten | B3 F1, F2, F7, F20 |
| 366 | Spine row 49; REQ-11 | ADDS: the layout is a physics question (a flat top, a lid, no wind) | B1 chain 7, F33 |
| 367 | Spine row 56 | Stands: in the parent, PROVISIONAL, now on research; candidates beside it (rows 320, 321) | B3 chain 1; B5 Q-2 |
| 368 | Spine rows 59, 61 | Stand; the capacity half fed (rows 315–319); row 61 diffuse | B5 F15; am. 167 |
| 369 | Spine row 60 | Stands; the quiet form, its condition written | B5 F51–F53; B5 Q-8 |
| 370 | Spine CF-1 | ADDS objects: the instruments (a warmth load) and the buried store (steady cold) | B7 F2, F26 |
| 371 | Spine CF-2 | NARROWS to observing by light, with a peak in the coldest, clearest weeks; ADDS a supply face (the store's low point at the dark's end) and the instruments' dark load | B1 F4, F5, F9, F16; B3 chains 1, 10 |
| 372 | Spine CF-4 (narrowed, am. 147) | ADDS: none of the real supports of an unordered keeping is on Kunlun's lines | B5 cause 9; B5 Q-6 |
| 373 | Spine RF-4; Q-16 | SUPPORTED at source: 2005–2025 | B4 F37 |
| 374 | Spine RF-5 | NARROWS: a prepared summer snow runway at most | B3 F44 |
| 375 | Spine RF-7 | NARROWS to burial; ADDS a chemical trace held days to a week | B4 F32; B1 F24 |
| 376 | Spine §1.1 means and L120 | NARROWS: "about −54 °C" is a period mean over a record not shown homogeneous; winds 3–5 m/s beside the yearly spread; the record low a check | B4 F38; B1 F18; row 328 |
| 377 | Am. row 3 | NARROWS: "no season" holds below the surface; free keeping is not timeless keeping | B4 F17, F20; B7 F26, F34 |
| 378 | Am. row 19; row 125 | CONTRADICTED as worded: dryness is made in a drying room and sealed, dried only to an optimum | B4 F14–F16; B7 F38; B4 Q-9 |
| 379 | Am. row 38 | NARROWS: what keeps at rest when frozen is dry, orthodox seed and ice; an active bank is kept warm | B7 F30, F38 |
| 380 | Am. row 44 | NARROWS: cannot regrow without a powered growing room | B7 F43; B7 Q-8 |
| 381 | Am. row 48 | NARROWS: static is a handling matter of the warm rooms | B4 F12, F13 |
| 382 | Am. row 50 | ADDS physical reasons (lid, flat dome, reflecting snow, Walker's law); the cost is everyone's | B1 F21–F31; B2 F41–F46 |
| 383 | Am. row 55 | NARROWS: a liquid or charge reserve is not kept by the cold | B3 F11, chain 5 |
| 384 | Am. rows 34, 16, 20 | NARROW: a failed part waits in the dark months; acute help in the dark comes overland or not at all; the one gate is narrower in the dark | B3 F46, chain 9 |
| 385 | Am. row 67 | NARROWS: some machines are left to stop | B7 F10 |
| 386 | Am. row 69 | ADDS: each crossing costs time and wear, not only warmth | B7 F17–F19 |
| 387 | Am. row 103 | Stands at 1, as a forcing by the sky, diffused inside institutions | B6 F9; B6 Q-1 |
| 388 | Am. row 109 | ADDS beside its settled split: root-(a) legs once (one review reached them together) | B6 F14; B6 Q-4 |
| 389 | Am. row 104 | Stands at 3; 4 a candidate | B6 F31; B6 Q-8 |
| 390 | Am. row 118; RF-2 | NARROWS to the pick list; one pick a mixed case | B6 F39–F41; B6 Q-9 |
| 391 | Am. L221–225 (roots) | ADDS: root (a) reaches pick 2's program legs; root (b) includes the lab; root (c) touches (b) at the agency only; group 3's funder open | B6 F11, F20, F23, F25, F26 |
| 392 | Am. row 165(c) | NARROWS: the past can be lost to age and viability, and ice changes at its surface | B4 F17; B7 F34, F47 |
| 393 | Am. row 166 | ADDS candidates: drift (moving ground), booking after failure | B4 chain 8; B5 cause 10 |
| 394 | Am. row 167 | Stands: six addresses, kinds unchanged | all bundles |

## 9 · 3.7 The research log

The search strings (verbatim), sources accepted and refused, dead ends with where each died, open threads and documents wanted are in the
seven bundle files' own logs (Stage 3A; their search-log and provenance tables were not admitted here). The research log
(`Cities/Research_Logs/Kunlun_Research_Log.md`) carries pointer entries naming those files, per the convention (entry 6 L84–104); this
piece ran no search and adds no string. It holds conclusions, which the log does not (entry 6 L112).

## 10 · HANDED FORWARD

*Every bundle's handed-forward row, merged by target. Rows handed to "Step 3B" are taken up in this file and named at the end.*

| # | Target | Row handed forward | Bundle rows |
|--:|---|---|---|
| 395 | **Phase 2** | The inverted year by band: visible-light dark about a month at midwinter, the near-infrared shoulder, terahertz by dryness, the noon swell, the lunar month, aurora; a stocking season and a drawing season; the road's closure and the supply's low point at the dark's end; the orbits' clock beside the made night; the rota through the polar night as a form only | B1 HF-7; B2 HF-4; B3 HF-2; B6 H9 |
| 396 | **Phase 3** | Built form, candidates only, no layout: instruments above the lid at a stand-off; a ring of separation; light kept indoors; the upward link as infrastructure; the relay's distance, aiming and shielding; warmth from the plant; a separate reserve; stores kept warm; removal outbound; the instruments' own inflow; buried stores; sealed dryness; earthing and bonding on ice; foundations, re-pointing, leveling; heated enclosures; an acclimation space; a spares store; winter-capable instruments | B1 HF-8; B2 HF-5; B3 HF-3; B4 (Phase 3); B7 HF-6 |
| 397 | **Phase 4** | Daily life: who keeps the passes; tending trips to antennas; the backlog between windows; exhaustion as the failure; warmth and charge lost together; keeping the reserve warm; the dry warm rooms and static; frost on what is left out; snow to clear where the city stands; formation at the work; a scheduled re-doing; recognized tenure; the log at every instrument; frost clearing as a named trade; winter repair as an outdoor stop; the retrieval wait | B2 HF-6; B3 HF-4; B4 (Phase 4); B5 H10; B6 H9; B7 HF-7 |
| 398 | **Phase 5** | Relations: up to polar orbits by pass, none across the plateau; space-weather outages felt at the far end; the onward carrier and partner nodes (none named); a seasonal road, air for urgency; discards out; copies kept elsewhere and return to the depositor; the journey as the warmest stage | B1 HF-9; B2 HF-7; B3 HF-5; B7 HF-8 |
| 399 | **Phase 6** | Keeping: custody without testing; the cold keeps for free but not forever; the ground as a stratigraphy; records that carry their key; several seams; a record read once holds the unasked; a holding's history as part of its worth | B3 HF-6; B4 (Phase 6); B5 H11; B6 H10; B7 HF-9 |
| 400 | **Phase 7** | Rules, as forms only, law waiting for the DCI: a dark-and-quiet ring; transmission schedules and logs; who reads the store and allocates the reserve; the archive's outflow; who settles rival readings; who signs a log; closure forms grounded in safety (never reasons, models, memorials or punishments); who may open, test, withdraw or regrow | B1 HF-10; B2 HF-8; B3 HF-7; B5 H12; B6 H11; B7 HF-10 |
| 401 | **After the run** | READER L6, spec L145 and DS L27–28 to 2005–2025 (approved, `DR-147` L2101); check spec L91's effective altitude against ~4,390–4,540 m; check the design-grade accumulation against 22–24 mm; check the record low; the real site's temperatures side by side; correct the research log's (entry 7 of bundle 1's list) cap reading; the Step 3 datasheet dated | B4 (After the run); B1 Q-1, RF-9; B3 Q-3, Q-4; B5 Q-9 |
| 402 | **After the run** | The root and identity checks that need the unit files: group identities behind inferred legs; hidden third legs of root (a) in am. rows 96, 103, 105, 109; group 3's funder; group 5 #72 | B6 H2, H3, H5; REQ-202 |

**Taken up in this file (the bundles' Step 3B rows):** B1 HF-1 to HF-6 (rows 205–206, 215, 213–214, 326–343); B2 HF-1 to HF-3 (rows
213–215, 223–226); B3 HF-1 (rows 201–204, 240, 326–351); B4's six Step 3B rows (rows 207, 352–360, 377–381); B5 H1–H9 (rows 209–212,
315–325); B6 H1–H8 (rows 287–293, 387–391); B7 HF-1 to HF-5 (rows 216–217, 370, 377–380). **Step 5 and Step 7:** no bundle hands a row to
either.

## 11 · Questions for the developer, consolidated (every recommended answer PROVISIONAL)

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|---|---|---|---|
| Q-201 | Which geomagnetic figure stands, and may degrees be written for a city centuries later? | B1 Q-1, Q-2 | The corrected figure (near the cusp latitude) beside the dipole one, as present-day site physics; in the city's description no degrees and no "deep in the polar cap" |
| Q-202 | Hwy 37's closed season and any repair season | B3 Q-1 | Canon's words only until ruled; if a shorter closure than real physics is chosen because a longer one would make Hwy 37 less fun to use, the realism-versus-fun law decides it and the pass says so |
| Q-203 | Kunlun's airport against the real site's summer runway | B3 Q-2 | The host list governs; the airport's season unwritten |
| Q-204 | What did the early node's "positioning for radio" rest on? | B1 Q-4; B2 Q-8 | Upward reach (polar orbits every pass, dry clear air, a quiet band), not reach across the plateau; the developer's own reason governs if different |
| Q-205 | In what orbits do spec L173's orbital structures sit; may contact come in windows with a thin channel? | B1 Q-5; B2 Q-2, Q-3 | Unwritten in-run; describe contact in passes; flag it if the structures are meant to be geostationary (about 0.9° at best, UNVERIFIED) |
| Q-206 | May the relay's form stay unadopted, and does L258 rule out every handover? | B2 Q-1, Q-4 | Yes; L258 rules out a city handover; a node that is not a city is the developer's call |
| Q-207 | Does the relay transmit, or only receive? | B2 Q-5 | Hold; the interference half turns on it |
| Q-208 | The relay's onward carrier | B2 Q-6 | All candidates carried; none written |
| Q-209 | May scheduled, logged transmissions, or a recurring re-doing, inform Kunlun before the DCI and the synthesis? | B2 Q-7; B5 Q-5 | As Phase 7 or Phase 4 candidate mechanisms only; no rite, schedule or law |
| Q-210 | Reword spine row 2, row 4 and CF-2 by band and sky rhythm? | B1 Q-6, Q-7 | Yes, beside the spine (rows 353, 354, 371) |
| Q-211 | Spine L120's winds and the year-to-year spread | B1 Q-8; B3 RF-4 | Keep the spine's figure; write the spread beside it |
| Q-212 | Record that the three nearest posts form no chain | B1 Q-9 | Yes; write no relay chain for the early node |
| Q-213 | The record low (−77.0 °C against −82.5 °C) | B1 Q-10; B3 Q-4; B4 Q-5; B7 Q-6 | The spec governs; −82.5 °C UNVERIFIED (row 328); check after the run |
| Q-214 | The real site's temperatures and the colder later years against the spec | B3 Q-3; B4 Q-2 | The spec governs in-run; side by side; a caution after the run |
| Q-215 | How much of the supply's form may a phase write; spine row 7 narrowed; a charge reserve kept warm? | B3 Q-5, Q-6, Q-9; B5 Q-2 | The form only (a store laid in, a separate reserve, warmth as a by-product, removal outbound); never a fuel, supplier or quantity; candidates beside row 56 |
| Q-216 | Do the instruments draw on the residents' supply; is warmth made at the city by combustion? | B3 Q-7, Q-8 | Hold both instrument forms; write no combustion at the city |
| Q-217 | The archive's form, and who tests | B3 Q-10; B7 Q-1, Q-3 | Unwritten; the real forms side by side; "one more catalog" fits a base collection better than a sealed black box |
| Q-218 | Is the real operator's own haul usable as site-access physics? | B3 Q-11 | As season and distance physics only; held until ruled |
| Q-219 | How are convergences counted with an unchecked or snippet-only shared root, or a funder, or a forcing? | B2 Q-9, Q-10; B3 Q-12; B5 Q-3; B6 Q-1, Q-2 | Once until checked; a funder joins legs only for practices it decides; a sky forcing grounds a mechanism, not a count |
| Q-220 | The READER period; the accumulation's design grade; the snow density | B4 Q-1, Q-3, Q-4 | 2005–2025; keep 18 mm in-run with measurement beside it; ~300–310 kg/m³ |
| Q-221 | The satellite cold figure | B4 Q-6 | Held; a skin temperature in small basins, never the summit's air |
| Q-222 | The early humans' altitude | B4 Q-7 | Check spec L91 after the run; no number in-run (`DR-16`) |
| Q-223 | Spine row 6's and am. row 19's wording | B4 Q-8, Q-9 | Rows 355 and 378 |
| Q-224 | May the buried cold (~−58 °C at 10 m) be used, and a store below the surface written? | B4 Q-10; B7 Q-2 | As site physics, yes; no store, place or depth until a layout exists |
| Q-225 | The test-decides synthesis and the Unrecognized Instrument candidates | B5 Q-1, Q-4 | A proposed reading, UNVERIFIED, count 3; all candidates forward, none adopted |
| Q-226 | CF-4's sharpening; a carrier done for its own sake | B5 Q-6, Q-7 | Yes, on the relay and archive only; the carrier unwritten |
| Q-227 | A roadless member tie without a contest | B5 Q-8 | Holds for Kunlun, its condition written |
| Q-228 | Root (a): pick 2, row 109, group 3's funder, root (b)'s scope, group 5 #83, row 104 | B6 Q-3 to Q-8 | Pick 2's program legs only; row 109 once beside its settled split; group 3 open; root (b) includes the lab; #83 counts 2 provisional; row 104 stays 3 |
| Q-229 | Row 118's wording; real safety closures in Phase 7; the interior humidity; equipment effects and a robot's body; a living strand; a growing room | B6 Q-9, Q-10; B7 Q-4, Q-5, Q-7, Q-8 | Row 390's wording; closures as comparables only; no humidity, strand or room written; equipment effects for equipment only |
| Q-230 | Plate counts and "one labeling body" | B6 Q-11 | "Untouched" UNVERIFIED; designations once per body |
| Q-231 | To the orchestrator: fetch-tool copies, EXEMPT marks, URLs with place names, inferred identities | B1 Q-3, Q-11; B2 Q-11, Q-12; B3 Q-13; B4 Q-11; B6 Q-12 | Copies: ask, rows marked; EXEMPT only for a location of this universe or a demonym; URLs kept as written; identities marked "inferred" |

### Reserved findings, consolidated (found, not adopted)

| RF | Finding | Merges |
|---|---|---|
| RF-201 | Contact can be kept with nobody awake at the antenna; the sole node nationally against a network's continuity | B2 RF-1, RF-2 |
| RF-202 | HF a poor onward carrier; the dome's relief nil; the dipole figure on a sourced pole | B2 RF-3, RF-4, RF-5; B1 RF-4 |
| RF-203 | The thin-link convergence's shared root; the two-tier priority rule; an onward line built for a relay first | B2 RF-6, RF-7, RF-8 |
| RF-204 | Relays tied to an equipment generation | B2 RF-9 |
| RF-205 | The snowpack holds exhaust chemistry; the surface keeps form by burial; the city may make its own drift | B1 RF-3; B4 RF-5, RF-6 |
| RF-206 | The real site's runway and the airport file's L54–56 | B3 RF-1, RF-2, RF-12 |
| RF-207 | Temperature, pressure and record-low discrepancies | B1 RF-8, RF-10; B3 RF-3; B4 RF-1, RF-11; B7 RF-9 |
| RF-208 | Wind too little and too cold to carry a load; winter wind measured once | B3 RF-4, RF-7, RF-11; B4 RF-12 |
| RF-209 | Altitude derates combustion; a heat store across the dark unlikely; the line runs both ways | B3 RF-8, RF-9, RF-10 |
| RF-210 | Fuel and figure discrepancies inside one bundle | B3 RF-13 to RF-16 |
| RF-211 | Relearning too correct; rival reconstructions without a test; the plant as record | B5 RF-1, RF-4, RF-5 |
| RF-212 | The free share as a reserve of practice; a reopened mothballed telescope | B5 RF-6, RF-7 |
| RF-213 | Machines where human presence is lethal (held) | B6 RF-8 |
| RF-214 | Exclusions grounded in safety outside the picks; contested where graded | B6 RF-3, RF-4 |
| RF-215 | A buried store has no season; a passive archive outlasts the instruments | B7 RF-3, RF-11; B4 RF-7 |
| RF-216 | Anti-frost heat degrades the record; brittle ice held to relax | B7 RF-1, RF-7 |
| RF-217 | A cryogenic or living strand puts both halves of the axis inside the archive | B7 RF-2 |
| RF-218 | The research log's post distances and the datasheet dated | B1 RF-6, RF-9 |
| RF-219 | Drift as a failure form | B4 RF-4 |
| RF-220 | Over-drying in warmed air; colder not proportionally better | B7 RF-6, RF-12 |

### Requests, consolidated

| REQ | Request | Merges | Sensitivity |
|---|---|---|---|
| REQ-201 | The documents wanted, through the developer only | B1 REQ-1; B2 REQ-3; B3 REQ-3; B4 REQ-2; B5 REQ-1; B6 REQ-3; B7 REQ-4 | low to moderate |
| REQ-202 | The unit files' names behind inferred identities, and their research lines | B6 REQ-1, REQ-2 | moderate |
| REQ-203 | A physical layout | B1 REQ-2; B7 REQ-6 | high |
| REQ-204 | The relay's bands, power and what the orbital structures are | B1 REQ-5; B2 REQ-1 | high |
| REQ-205 | Kunlun's supply form and reserve | B3 REQ-2 | high |
| REQ-206 | Kunlun's own archive lines and their discards | B5 REQ-3; B7 REQ-1 | high |
| REQ-207 | Whether the city releases water vapor; interior humidity | B1 REQ-4; B7 REQ-2 | moderate |
| REQ-208 | The highway file's closure basis; the airport file's context | B3 REQ-4, REQ-5 | moderate |
| REQ-209 | Spec L100–114 and contract REQ-15's wording on a later list | B4 REQ-1, REQ-5 | moderate |
| REQ-210 | The developer's communications-network logs and the ~14 dB source | B1 REQ-3; B2 REQ-2 | low |
| REQ-211 | The site's RH series and AWS dataset | B3 REQ-1; B4 REQ-4 | low to moderate |
| REQ-212 | To the orchestrator: fetch-tool copies, arXiv HTML, the graph hook (disregarded under `DR-145` item 2), the clothing lines | B2 REQ-4, REQ-5, REQ-6; B3 REQ-7; B4 REQ-3, REQ-6; B5 REQ-2; B6 REQ-4; B7 REQ-3, REQ-5 | low |

## PROOF blocks

*No positional line below carries a name the brief forbids, so no EXEMPT line is needed.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_3.md
LRANGE: FULL
LINES: 13
L1: # Kunlun — Datasheet · Step 3 (Research)
LMID: |---|---|---|
LLAST: names a real deficit to aim at, and Step 3 itself runs.
QUOTE: This file is a status check, not a findings summary.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2569-2661
LINES: 93
L1: # Step 3 — Research, aimed at what Step 2 named
LMID: the one least like the others. **Look at each pick at least far enough to know what it would have given.** ⛔ **LAW 0-P (`DR-144`, 2026-11-19): the pick list is the WHOLE list, the official picks and every row of the location's candidate list, whatever its tier; tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched (`DR-145`): every ULM run researches every pick fully. Full statement in its own section at the end of this file.**
LLAST: 
QUOTE: **Divergence stated is stronger than resemblance implied.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 357-570
LINES: 214
L1: # 3. The capability frame — four quadrants
LMID: | **One absence** | One quadrant empty | *What does it mean to lack this entirely?* |
LLAST: 
QUOTE: **Ask not only where a deficit lives but what stands between.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.2_Step2_Amendment.md
LRANGE: FULL
LINES: 641
L1: # Kunlun — ULM Step 2 amendment (Stage B2): the whole-list G7 profile, the spine re-read, the handed rows, the labor figure and the early humans
LMID: | 166 | **Row 55's third term** | Proposals: a decided closure beside collapse and lapse (all three G2 units; G4 #86); narrowing as a quieter lapse and overload as a ceiling (G5 #42, #52; G5 Q-7); a named trade paying an imposed cost as a third kind of cost, on another axis (G5 K13 RF-8). Under §22 a decided closure has an object, the booked halves. **Held as one merged candidate set** (a decided closure of the booked work; narrowing before lapse), adopted only with a Kunlun line | A131 · B226 · C317 |
LLAST: | *Slips corrected* | — | "G4 MV-14" | "G1 r81" as a contribution leg | MV-14 is G2's (unit K04) (row 131); G1 #81 is a spine-move row and is not cited as a contribution (row 45) | at source (G2 L239; G1's own table) |
QUOTE: **Six addresses, kinds unchanged (nowhere at all 3, in the parent 2, diffuse 1); no address moves.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/README.md
LRANGE: FULL
LINES: 135
L1: # Research Logs — one per location
LMID: 
LLAST: > prevent.*
QUOTE: This file holds *what was looked at*.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: The standard is the robots' own, not one taken from a human culture.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_1.md
LRANGE: 41-54,269-542
LINES: 288
L1: ## Questions researched
LMID: | DE-4 | A separation distance for building heat and seeing, or a plateau station's heat-island measurement (A S26, B S131, C s211, C s219; C f36) | SOURCES | A · B · C |
LLAST: *A REQ 1 is carried as Q-3. A REQ 4 and C REQ-204 are process reports, recorded by the orchestrator, and not copied.*
QUOTE: **Sunless is not dark.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_2.md
LRANGE: 44-54,317-659
LINES: 354
L1: ## Questions researched
LMID: 
LLAST:   the list), and each is on the documents wanted list. *Sensitivity:* low. *(C REQ-203; B's canon note.)*
QUOTE: Geostationary satellites are below the horizon above about 81° latitude (0° elevation at about 81.3°); about 75° is the practical communications limit; links degrade at high latitude; at the Pole only inclined satellites rise.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_3.md
LRANGE: 54-73,320-618
LINES: 319
L1: ## Questions researched
LMID: ## Dead ends
LLAST: | 8 | Reliability L44 (Half B first-pass only; a city's DETERMINED section supersedes it) | none cited | NOT CHECKABLE as a rule; its description MATCHES `16` L2256's live heading | A · B · C |
QUOTE: **No repair season** is written on the admitted lines, and none was found in research.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_4.md
LRANGE: 57-74,315-588
LINES: 292
L1: ## Questions researched
LMID: - **Scope, not contrast (entry 2 L2654):** the 2016–2025 cold (finding 38), the Dome A area's sastrugi (finding 28) and the supersaturation
LLAST: | REQ-6 | To the orchestrator, procedural: verbatim search strings carrying real-world site names shared with locations of this universe are kept verbatim and marked (search log note) | procedural | B REQ-104 |
QUOTE: **Kept seed still ages in the cold; cold slows it, it does not stop it.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_5.md
LRANGE: 49-66,312-638
LINES: 345
L1: ## Questions researched
LMID: - **Scale:** every case is a site, a family, a team or a volunteer body of up to a few thousand; none settles a city of 148,497 (am. row 220).
LLAST:   unbooked keeping can be named or left open. Sensitivity: high. *(B REQ-103)*
QUOTE: **Synthesis: the test decides which reading holds.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_6.md
LRANGE: 37-50,269-493
LINES: 239
L1: ## Questions researched
LMID: | D11 | Montserrat's emergency order text (S77) | SOURCES | A |
LLAST: | REQ-4 | To the orchestrator, procedural: the graph-tool hook fired on Read calls and was disregarded under `DR-145` item 2, with `DR-6` | — | low | A REQ-3 · B REQ-104 |
QUOTE: Diffusion is neither confirmed nor ruled out as the general explanation.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/03.1_Step3_Bundle_7.md
LRANGE: 46-60,339-666
LINES: 343
L1: ## Questions researched
LMID: | Heat kept away from a cold store / an instrument's anti-frost heat | the vault's service building (P15); the anti-frost trade-off (P39, P44) | different objects (a store, an instrument) | **not pooled** | C |
LLAST: | 9 | L44–46 (open items: siligel, rates, plating repair, coolant; cold death settled in part) | cold file L129–140 / L131–140; the sheet's own end section | MATCHES for the four open items; the cold-death clause NOT CHECKABLE (the sheet's end section is outside L1–50) | A39 · B105 · C SV209 |
QUOTE: **Instruments need heat to work.**