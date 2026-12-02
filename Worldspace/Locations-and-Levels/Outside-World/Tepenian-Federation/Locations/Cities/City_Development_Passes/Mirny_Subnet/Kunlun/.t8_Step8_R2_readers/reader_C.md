# T8 Round 1 — reader C — Kunlun ULM Step 8, sub-unit R2 (Phases 5 to 8)

## 0 · Reading log
- Output file created first, with Write. Brief read in full. List file read with Read: 11 entries, matching the brief's §0 item 3.
- Entry 1 `Datasheets/Step_8.md` FULL, `wc -l` 30. First "# Kunlun — Datasheet · Step 8"; middle (L15) "| D — Faculties (Moore & Gillette)"; last (L30) "that's Step 8's own content". Read first, before primary sources.
- Entry 2 `Review_Panel_Full_Text_Quick_Reference.md` FULL, `wc -l` 302. First "# Review Panel — Full Text"; middle (L151) "manifesting.\"* **Applied: never ask"; last (L302) "prone to softening, since both". Read second, before primary sources.
- Entry 3 `00_RUNBOOK.md` 2978–3005 (28 lines), one Read. First "# Step 8 — The Review Panel"; middle (L2991, position 14) blank, confirmed by `sed -n '2991p'` (empty); last (L3005) blank, confirmed by `sed -n '3005p'` (empty; that one ran in the same shell call as the `wc -l` on entry 4, two commands, no pipe).
- Entry 4 `00f_Review_Panel.md` spans 1–2, 4–85, 87–834 (2 + 82 + 748 = 832 lines), `wc -l` 834, three Reads. First "> # ⚠ ULM COPY"; middle position 416 = L418 "- **Mama's Boy** — chasing", confirmed by `sed -n '418p'`; last L834 "  now.)*". The pin itself sits on L3, which is not admitted: I could not re-verify the hash; the brief records it as re-verified by the orchestrator (REQ-204).
- Entry 5 `00.2_Position_Coverage_Ledger.md` FULL, `wc -l` 20. First "# Kunlun — Position-Coverage Ledger (T3)"; middle (L10) "| The Child | | r113"; last (L20) "**Status:** updated at each phase close", confirmed by `sed -n '20p'`.
- Entry 6 `07_QA_Gates.md` 106–138 (33 lines), one Read. First "## Errata"; middle (L122) "| 9 | 3 | P3 L345"; last (L138) "*Not an erratum: Gate 1's FAIL".
- Entry 7 `02_Spine.md` spans 1–23, 89, 95–500 (23 + 1 + 406 = 430 lines), `wc -l` 762, three Reads. First "# Kunlun — ULM Step 2: the spine"; middle position 215 = L285 "  thing that can be cut without anything breaking"; last L500 blank, confirmed by `sed -n '500p'` (empty).
- Entry 8 `04_Phase_05_Relation_and_Geometry.md` 1–381 (381 lines), `wc -l` 535, one Read (allow_large). First "# Kunlun — ULM Step 4, Phase 5"; middle L191 blank (between the 2.3 heading and its table), confirmed by `sed -n '191p'` (empty); last L381 "- **The terminal differentiation check:**". Notes taken: rows 14, 16, 41–51, 53–78 (edge), 79–100 (dependency), 101–102 (axis), 118–120, T3 rows 122–130 (Child, Lover, Parent, Ruler, Elder, Mentor, Lover faculty all blank).
- Entry 9 `04_Phase_06_Meaning.md` 1–403 (403 lines), `wc -l` 572; one Read refused as too large, so read in two consecutive chunks (1–200, 201–403), logged here. First "# Kunlun — ULM Step 4, Phase 6: meaning"; middle L202 "*Two source trees, kept apart (DS L23–24)"; last L403 "  Q-6); Rituals L44–45 and README L142–143", confirmed by `sed -n '403p'`. Row 136 (the Lover faculty, blank; candidate row 61) sits at L379, inside the span. Notes: rows 33–42 (stake, debts, contracts), 43–69 (belief landscape), 70–81 (the dead), 82–89 (failure), 90–94 (observance null), 99–100 axis, 111–113, T3 128–136.
- Entry 10 `04_Phase_07_Order.md` 1–455 (455 lines), `wc -l` 594; read in two consecutive chunks (1–230, 231–455), logged here. First "# Kunlun — ULM Step 4, Phase 7: order"; middle L228 "| # | Finding | Grounds | Standing | Src |" (the 7a table head); last L455 "| 140 | After the run | Datasheet corrections". Notes: rows 1–20 (7a), 21–59 (7b), 60–72 (7c), 73–83 (7d), 84–90 (sanctions), 94–95 axis, 107, T3 125–133.
- Entry 11 `04_Phase_08_Making.md` 1–425 (425 lines), `wc -l` 560; read in two consecutive chunks (1–215, 216–425), logged here. First "# Kunlun — ULM Step 4, Phase 8: making"; middle L213 "| 35 | **What the conditions demand of the record"; last L425 "  (the sheet's separate-inputs clause, Q-2).", confirmed by `sed -n '425p'`. Notes: rows 1–15 (layers), 16–27 cuisine, 28–32 music, 33–53 craft, 54–63 dress, 64–71 play, 72–79 speech, 80–91 `00b`/`00d`, 92–93 axis, T3 120–128.
- All 11 entries read. No pass file outside the sub-unit was opened (none was needed: Phase 6 row 136 sits inside entry 9's span). Sheet validation needed no extra opening: every line the sheet cites for the lines I use lies in entry 3 or entry 4, inside their admitted spans.
- PROOF fields compared read-only against the Read output and the `sed -n` checks above before hand-back.

**Conventions.** "P5" to "P8" are this pass's Phase 5 to 8 files (entries 8–11); "spine" entry 7; "`07`" entry 6 (Step 7's errata); "DS" entry 1; "sheet" entry 2; "`00f`" entry 4; "ledger" entry 5. Other files are named as the pass files cite them, never opened. The national tower is referred to by its role only. No other location is named beyond the relations Kunlun's own lines give (the Mirny subnet, Hwy 37, the launch neighbor and the northeast neighbor by role, Mountain Pass Airport, the subnet's hub by role).

---

## Canon opened

| E | File | Admitted span | Lines | Status |
|--:|---|---|--:|---|
| 1 | `Datasheets/Step_8.md` | FULL | 30 | ✅ OPENED first; citation-only; differences DD-201 to DD-206 |
| 2 | `Review_Panel_Full_Text_Quick_Reference.md` | FULL | 302 | ✅ OPENED before the primary sources; validated SV-201 to SV-218 |
| 3 | `00_RUNBOOK.md` | 2978–3005 | 28 | ✅ OPENED (Step 8, live lines) |
| 4 | `Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | 832 | ✅ OPENED; pin on L3 not admitted (REQ-204) |
| 5 | `00.2_Position_Coverage_Ledger.md` | FULL | 20 | ✅ OPENED |
| 6 | `07_QA_Gates.md` | 106–138 | 33 | ✅ OPENED (errata as facts) |
| 7 | `02_Spine.md` | 1–23, 89, 95–500 | 430 | ✅ OPENED |
| 8 | `04_Phase_05_Relation_and_Geometry.md` | 1–381 | 381 | ✅ OPENED |
| 9 | `04_Phase_06_Meaning.md` | 1–403 | 403 | ✅ OPENED |
| 10 | `04_Phase_07_Order.md` | 1–455 | 455 | ✅ OPENED |
| 11 | `04_Phase_08_Making.md` | 1–425 | 425 | ✅ OPENED |

The brief and the list agree on all 11 entries and their spans.

**Step 7's errata, applied as facts where they touch R2's files** (`07` L114–136): erratum 5 (P5 rows 16, 112: the closure's season is canon, its length and closer unwritten); 6 (§22's live figures, which P5 row 42 and P7 row 1 already carry); 7 (never write upkeep as the largest sector; its reach to P7 row 9 is Step 7's Q-8); 9 (P5 row 72 "at the hour the clock sets for her"; P8 rows 30, 81 take the one-night-or-several caveat); 11 (one road reached from both ends, from P5 rows 14, 105); 12 (P8 row 70: through the closure, whose length is unwritten, inside a polar night of about 131 days); 13 (P5 rows 42, 118: the factor of 2.70 not settled); 14 (no kitchen; a store and a handling trade); 15 (siligel by shipment keeps its provisional tag); 16 (a newcomer corrected by the cold in the crossing customs, and led to the clock's hour). The panel below reads every one of those lines in its corrected form.

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands 2026-12-02; lines I use; the live source governs)

| # | Sheet line(s) | Cited source and line | Result |
|---|---|---|---|
| SV-201 | L4: the source is 834 lines | `00f`, `wc -l` | **MATCHES** (834) |
| SV-202 | L8: placement after Gates 0–9 | `00f` L663 | **MATCHES** (the source is district-shaped; REQ-203) |
| SV-203 | L13–16: the panel does not check plausibility | `00f` L785–804 | **MATCHES** in substance |
| SV-204 | L23–46: Panel A, six positions | `00f` L158–200 (the sheet names the file, no lines) | **MATCHES in substance; DIFFERS by omission:** the condensation drops five clauses, three of which this run uses: the Lover's "whether you could build a life alongside someone or only beside them" (L168), the Elder's "whether there is any way down that is not a fall" (L190), the Mentor's "whether expertise is taught or merely absorbed" (L197); also the Parent's "what it costs to raise someone here" (L175) and the Ruler's "the edge case nobody wrote" (L182). The live source governs; used from `00f` |
| SV-205 | L63–70: the two shadow questions | `00f` L232–237 | **MATCHES** |
| SV-206 | L96–115: Panel D, the four and the eight questions | `00f` L308–349 | **MATCHES** in substance (condensed) |
| SV-207 | L130–144: Panel E mechanics and questions | `00f` L375–446 | **MATCHES** in substance |
| SV-208 | L146–163: §4d, "verbatim, `00f` L506–L521" | `00f` L506–521 | **MATCHES** word for word |
| SV-209 | L165–170: the four-corner check | `00f` L555–568 | **MATCHES** in substance |
| SV-210 | L172–184: the casting table | `00f` L572–585 | **DIFFERS:** the sheet heads the column "Cast as (example)"; the source heads it "Cast for a sub-location of a large settlement as" (L578). The dropped scope matters here: this run casts for a whole city at Band 4, so the table's costumes are examples for a smaller unit, not defaults |
| SV-211 | L186–191: the two standing standpoints | `00f` L587–594 | **MATCHES** in substance (drops the pointer to `00d` test 3) |
| SV-212 | L195–203: Rules 0–2 | `00f` L610–630 | **MATCHES** in substance |
| SV-213 | L204–217: Rule 3, peer-free form | runbook L2989–2999, L3001–3004; `00f` L638, L744–753 | **MATCHES:** the peer-free sentence is word for word runbook L2995; `00f` L638 still carries the district form, as the sheet says |
| SV-214 | L219–229: how to run it | `00f` L661–682 | **MATCHES** in substance |
| SV-215 | L231–236: the runbook's rules since 2026-11-04 | runbook L2983, L2999 | **MATCHES** |
| SV-216 | L238–252: the output block | `00f` L684–699 | **DIFFERS in one word:** sheet L244 "the location would not provide this"; source L691 "the district would not provide this". Recorded, not corrected |
| SV-217 | L254–270: the six dispositions | `00f` L744–755, L674–677; runbook L2985, L2999 | **MATCHES;** `declined` restated in the peer-free form, as the sheet itself records |
| SV-218 | L272–289: two passages, "verbatim, `00f` L757–L764 and L779–L783" | `00f` L757–764, L779–783 | **MATCHES** word for word |

No sheet line I use cites `DEVELOPER_RULINGS_LOG.md`; no multi-city row arose.

### Datasheet differences (`Datasheets/Step_8.md` against the live sources)

| # | DS line | Live source | Result |
|---|---|---|---|
| DD-201 | L3 | — | **DIFFERS (format):** the repo pointer (marked with a paperclip sign) is spliced into the middle of the sentence "the six … dispositions", splitting it across the note; the sentence's sense survives (REQ-203) |
| DD-202 | L8–16: the panel index | sheet L18–144; `00f` L149–449 | **MATCHES** |
| DD-203 | L18–20: the six dispositions | runbook L2985, L2999; `00f` L744–753 | **MATCHES** in substance; L19's `declined` gives no test wording, so the peer-free form and the self-knowledge test come from the runbook (L2995, L2999) |
| DD-204 | L22: placement after Gates 0–9 | `00f` L663; runbook L2983 | **MATCHES** the source; the source is district-shaped: in this run Step 7's errata already enter the panel's brief (REQ-203) |
| DD-205 | L24–27: the Child flag (founding population 100% robot; human presence forbidden by protective policy) | P5 row 53 (physiology L379); P7 row 52 (`DR-148` item 3); brief §4 items 1–2 | **MATCHES** in substance; "100% robot" holds of the founding population: the early humans belong to the node period before the founding (P6 sweep row 1, rows 35, 70), and their dead lie inside the city. Answered at the Child's casting below |
| DD-206 | L29–30: the objections are Step 8's own content | this file | **MATCHES** |

---

## The panel

**Casting, in one line:** Child = a robot made here, in her first season (provisional, frame AS-5); Lover = two residents, and a resident whose partner is human; Parent = **cannot be cast**; Ruler = whoever reads the store and sizes the laying-in, a function with no written holder; Elder = a long-lived relay fault-mender; Mentor = a keeper beside whom the work is learned; Passer-Through = a robot driving Hwy 37 through the city's stretch in the light months; Neighbor = the launch neighbor's staff at the shared outpost at Mountain Pass Airport. No person is named.

### A1 · The Child
**Casting.** A robot made here, newly online, inside the city's clock (P5 row 69; the pass's own T3 casting at P6 row 128, P7 row 125, P8 row 120; provisional on a chamber in the city, frame AS-5). She has no power and no say over what she was made for: a local community began her for a local need; her body leans to it, her mind was left free by law (P7 row 61; P8 row 52). **A human child cannot be cast at all, and that is a result** (`00f` L757–764): no human may be present (P5 row 53; brief §4 item 2), there are no households and the childcare term is zero (P7 row 60). The datasheet's flag (DS L24–27) is answered by changing the costume, not the position.

| # | Objection, in her voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 201 | "Who told me the rules? You write that nobody explains them, because the cold enforces each one. Then you write that I learned the crossing and the glove before the instrument, beside a keeper. Which was it? The first time I stood still outside, was anyone there?" | inconsistency | P7 rows 60, 65–66, 72; P8 rows 12, 50, 76 | **refereed** with 213 (settlement below) |
| 202 | "Where do I play? Outside I can only run, in short bouts; inside, the warm room is everyone's, and anything bigger costs warmth for every head. I'd want a game for the dark." | addition | P8 rows 65–66, 70–71 | **noted:** games wait for the cultural synthesis (`DR-140` item 2); P8 rows 65–66 go to it as its constraints |

*What am I not allowed to do here?* answers itself, a negative result kept (Rule 0): almost nothing is forbidden her. The one prohibition binds humans (P7 row 52); no local prohibition with a local author is sited (P7 row 55); everything else she cannot do, the cold will not let her (P7 rows 56, 65).

### A2 · The Lover (position)
**Casting.** Two residents who want a life together; and a resident whose partner is human (whether any resident has one is reserved, frame SP-2 via P6 row 76; the bond's possibility is written at P7 row 80 and P8 row 14).

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 203 | "Where do we go? Every rest is in the shared warm rooms. Warmth shared is warmth spent once, so to be warm and alone we burn our own siligel. Outside we can't even stand still together. We can build a life beside each other here, among everyone; alongside each other only at our own expense." | addition | P7 rows 80–81; P8 rows 19, 65–66; `00f` L168 | **declined.** Peer-free: yes, free private warmth would replace "privacy costs warmth" (P7 row 80), a fact of this cold, with privacy that could be had anywhere. Self-knowledge: no admitted line shows the city holding shared warmth knowingly; the ground is national physiology (exothermic intake, via P8 row 18) and the pass's own wording. *Characterization: the city has no concept of free privacy; a pair is together in company, and alone at a price both pay in their own warmth.* |
| 204 | "My partner is human. She can never come here: not to stay, not to visit, not even to pass along the road beside it. Wherever we build our life, it is not here." | addition | P5 rows 53, 65–67; P6 rows 76, 87; P7 row 52; P8 row 77 | **unmet.** Peer-free: yes, admitting her would replace the lethal edge, the core of Phase 5's axis (P5 row 101), with a door any place has. **The line that shows the place knowingly holding it:** `DR-148` item 3 (rulings L2111, as P7 row 52 and P6 rows 45, 87 cite it): the ban on human presence at this city stays a safety measure, with the city's own early deaths behind it, never a memorial or a punishment; with brief §4 item 2 (`DR-66`: Kunlun cannot host humans). Ruled lines about this place, not the pass's coinage (Q-205) |
| 205 | "And how does anyone court here?" | addition | P7 row 80 (courtship customs vary by city; local form reserved, physiology L393, frame RF-8) | **noted:** sent on to the cultural synthesis |

### A3 · The Parent
**Cannot be cast: a result, not substituted.** No robot here has a dependent in the parental sense; maker and made is not kinship, and the community that begins a build is not a parent (P7 row 127; P8 row 122; physiology L418). **Outsider archetype** (`DR-145` item 6), a parent somewhere else who hears of the city: *"Where are the children? There are none, and I could not bring one. And the one who can't give it full capacity: who has her?"* The city's answer is already written: the overdue are fetched, whoever is inside is carried, and the cost of not learning is placelessness or rescue, never expulsion (P6 row 36; P7 rows 68, 88); its one unwritten gap, the hour of rest when nobody passes, is P7 row 50. **No new objection** (Rule 1).

### A4 · The Ruler
**Casting.** By function: whoever reads the store and sizes the laying-in (P7 row 23 names the decision; its holder is unwritten by ruling, `DR-137` items 11–12). The quartermaster's costume, with no seat.

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 206 | "Where does the warmth come from? I'm told two things at once: a national service, delivered and interruptible, and a store laid in by road before the closure. I can't size a laying-in against a supply nobody names." | doubt | spine row 44; P5 rows 79, 96, 106; P6 row 38; P7 rows 13, 23 | **noted:** real, and the developer's to settle (P5 Q-3; spine REQ-5); not the panel's |
| 207 | "Who pays for the line upward and the seed archive? The nation names both as needs and books neither. Book them, so that someone answers when they stop." | addition | P5 rows 42, 44, 98; P6 row 37; P7 rows 8, 25, 45 | **declined.** Peer-free: yes, booking them would replace a keeping done by disposition, which nobody can stop by decision and which ends only by lapse (P7 row 45; spine CF-4), with an ordered service that could be true anywhere. Self-knowledge: no admitted line shows the city knowing they are unbooked (am. rows 147, 184 are the pass's; §22's headroom is an out-of-world reason, P7 row 14). *Characterization: the city keeps its most outward service with no account for it, and whoever notices a lapse first lives at the far end.* |
| 208 | "Your words outrun your books. You write upkeep as the commonest craft and 'the commonest work is upkeep', while §22 gives astronomy 41.9% and the baseline 30.2%. You write 'the city's kitchen'. You write siligel 'shipped in' with its tag gone." | inconsistency | P8 row 2(c) (from P4 row 106), row 42 (first clause), row 20, rows 27, 80, 93; P7 rows 1, 4; `07` L120, L127–128 (errata 7, 14, 15) | **accepted,** as an erratum-reach item for Step 9 (PF-204; Q-201). Step 7 corrected these same wordings in other phases; the panel runs on the corrected statements. P8 row 42's broad reading of astronomy as instrument care stands; only its opening clause is in reach. Strengthens Step 7's open Q-8 (erratum 7's reach to P7 row 9) |
| 209 | "And who holds the store in the dark, by what right, and who comes after?" | addition | P7 rows 23, 40, 128 | **noted:** government waits for the DCI (`DR-137` item 11) |

### A5 · The Elder
**Casting.** A long-lived keeper of an out-of-step trade, a relay fault-mender (P7 row 75), by role; not the founding generation, which is reserved (frame RF-4, via P7 row 129). Age cannot be cast as decline here: robots have no senescence (P7 row 64); decline here is damage.

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 210 | "Was the city ever quiet together? You write that it 'falls quiet together at an hour the sky does not mark', that it goes 'quiet together at the agreed hour', 'quiet at an hour', and that sound gathers 'before the made night'. I was awake through most of those nights, at the relay. One night or several was never settled, and two of your own rows say so." | inconsistency | P6 rows 42, 115; P7 row 59; P8 row 105; against P6 row 36, P7 row 22; `07` L122 (erratum 9) | **accepted,** as an erratum-reach item for Step 9 (PF-205; Q-202): erratum 9's corrected statement, "the hour, or hours, its agreement sets (one night or several, unsettled)", reaches these four rows as it reaches P8 rows 30 and 81 |
| 211 | "And what am I now? You write that charging cold does permanent damage, and that my trade charges alone at a higher price, or cold and slow. After enough dark seasons of that, what is left of my hands? You write the one who cannot learn. You never write the one who no longer can." | addition | P7 rows 64, 68, 75, 85; `00f` L190 | **declined.** Peer-free: yes, a written way down (a retired keeper's place, the eldercare institution of `00f` L642–643) would replace "placelessness or rescue, never expulsion; carried warm" (P7 row 68) with what could be true anywhere. Self-knowledge: no admitted line; nobody has noticed there is something to defend. *Characterization: the city has no way down that is not a fall; a worn keeper is carried warm and unplaced, beside those who never learned.* The wear itself is held as RF-201 |
| 212 | "And when one of us dies here?" | addition | P6 rows 71, 77–78; P8 row 53 | **noted:** reserved by ruling (`DR-149`) |

### A6 · The Mentor
**Casting.** A keeper beside whom the work is learned (P7 row 60; P8 row 50; physiology L418, a canon institution; the form a candidate).

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 213 | "I showed her the safe half first: the crossing and the glove before the instrument. Don't write that nobody explains." | inconsistency | P7 rows 60, 65, 72; P8 row 50 | **refereed** with 201 |
| 214 | "Nobody has ever made me hand over, because nobody here dies of age. What I know is the least written-down thing in a city whose every product is a record. The log that would show how I keep the series is a candidate nobody adopted." | doubt | spine row 14; P7 rows 63–64, 71; P8 rows 33–36 | **accepted:** strengthens P7 row 64 (PF-203) |

On robot care, learned 5,000 km away (P7 rows 16, 62), the Mentor has nothing to add to what the pass already holds (P4 Q-10 carried): silent (Rule 1).

### The Passer-Through
**Casting.** A robot driving Hwy 37 in the light months, between the launch neighbor and the dual-junction, through the city's stretch ("→ Kunlun →", via P5 row 66), in one day, never returning (P5 rows 57, 61). In the dark season this position cannot be cast at all, since the road is shut (P5 row 16): outsider is a season (P5 row 54).

**What she sees** (her result is below): walkers in coats with no breath clouds and nobody standing still outdoors; gloves changed at the instruments; things outdoors sunk level into the snow; signal hardware facing up and away; haulers on the road; a city with no evening under the light months' sun; the road empty of humans both ways; and behind her, the corridor's one lit, warm stop at the airfield (P5 rows 52, 120, L261; P8 rows 63, 105).

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 215 | "Where do I stop? There's nothing for me at the city. The only stop on the whole road was back at the airfield." | addition | P5 rows 15, 18, 61; Phase 2 row 72 via P5 row 113 | **declined.** Peer-free: yes, a stop at the city would replace the corridor's one stopping place, a waypoint the city co-founded (P5 rows 15, 18, 102), with a roadside node. Self-knowledge: the ground is the highway file's national canon on nodes; no line shows the city defending it. *Characterization: the road passes through the city and does not stop there; to stop, go back to the airfield.* |
| 216 | *Outsider archetype (`DR-145` item 6), a human traveler on Hwy 37:* "I can't pass at all. The road runs through the city and no human may be there, so I leave the road short of it, and on the northeast side the only junction is a bare crossing. Where is the way around?" | doubt | P5 rows 66–67, 119(b), 120; P5 Q-2 | **noted:** whether a bypass exists is the developer's (P5 Q-2); the cut stays an inference |

### The Neighbor From Across the Line
**Casting.** The launch neighbor's staff at the shared outpost at Mountain Pass Airport (P5 rows 23, 36; P7 row 42; P8 rows 39, 127), speaking of relation only: what flows, which way.

| # | Objection, in voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 217 | "The chambers went out from a bench we both staffed, on our power share at the end of the line. You call them your one non-thematic export. Half of that is ours." | inconsistency | P5 rows 2, 21, 23, 36; P7 row 12; P8 row 39 | **rejected:** the pass already writes the chambers as joint, made at a shared place on the road, and "inside the city's own edge no non-thematic export is sited" (P7 row 12; P8 row 39), with their standing as the city's export open (P7 Q-9). Biased by design (Rule 2); the tie is written both ways |
| 218 | *The northeast neighbor, at the faith tie's far end (P5 row 24):* "Our devotees travel to you over a long devotional life. What do they find?" | addition | P5 rows 24, 38, 60; P6 row 59 | **noted:** sent to the faith stage (`DR-140` item 2) |
| 219 | *The subnet's hub (P5 row 25):* "Your signal reaches the country through our vaults. If your people think it is their own, that's a belief nobody wrote." | doubt | P5 rows 25, 51 (C), 89, 119(e) | **noted:** strengthens P5 row 51 (C) and row 119(e), which stay candidates; the belief is unwritten (P5 Q-7) |

### The Lover faculty's question: *is this place alive, and could anyone love it?*
**Alive: yes.** Phases 5 to 8 write a city that carries whoever is inside through the dark and counts her at the next laying-in (P5 row 72; P6 row 36); fetches its overdue rather than waiting (P6 row 36; P7 row 30); ends a dispute "in a warm room, never at a door", where "a player can be held, never thrown out" (P7 row 90); rests, takes sustenance and spends its downtime together in the warm rooms, and dreams (P8 rows 19, 65, 68); and holds one act of beauty, the sky watched with one's own eyes on one's own reserve (P6 row 61; P7 row 77; P8 row 68). **Could anyone love it?** Its written love is company in warmth and the sky by eye; its pleasures' forms (dishes, music, games, drink) are held by ruling, so the faculty reads structure, not content.

| # | Objection, in the faculty's voice | Kind | Lines | Disposition |
|--:|---|---|---|---|
| 220 | "You count nothing. Every phase holds the unrequired watch as a candidate until the ledger's definition is read, and the ledger carries no definition. Meanwhile the city's warmest written act, being carried through the dark and never sent away, was never put forward at all." | addition | ledger L3–6, L18; P6 row 136 (L379); P7 rows 88, 90, 133; P8 row 128 | **noted:** the hold is the developer's to release (Q-203); the carry is put forward as a held candidate (RF-202), not counted |

### Selective panels pulled in
| # | Panel and position | Charge, in voice | Lines | Verdict and disposition |
|--:|---|---|---|---|
| 221 | C, passive shadow | "Where can someone hide? Outside every sector: carried warm, fetched when overdue, never placed, never noticed, because nobody's job is to notice." | spine row 19; P7 rows 34, 46, 68–70 | **Guilty,** by no one's design. **accepted:** strengthens spine row 19 and P7 row 70 (PF-206) |
| 222 | C, aggressive shadow (with D's Detached Manipulator on the same object) | "Who holds power nobody checks? In the dark, whoever reads the store and keeps the clock: the nation can only speak." | P7 rows 22–23, 40; P5 row 97 | **Conditional acquittal.** Not guilty on admitted lines: no holder is written, by ruling. **Guilty the moment** a holder is named for the dark season while the road is shut and outside authority arrives as signal only. The Detached Manipulator is not guilty: nothing is withheld, what is missing is a record; guilty if a named reader keeps the level to herself. One object, counted once. **noted** (RF-203; waits for the DCI) |
| 223 | D, the King faculty | "Does this place bless anyone? No standard of worth is written, no test, no rank. The one way a keeper is seen is a gap with her shift on it, found later." | P6 row 39; P7 row 71; spine row 54; P8 row 34 | **declined.** Peer-free: yes, a recognition practice would replace a series flawed only by absences with honors that could be true anywhere. Self-knowledge: none; P6 row 39's candidates are held (P6 Q-14). *Characterization: here a keeper is noticed only for what is missing; continuity, the city's whole work, is invisible while it holds* (PF-209) |
| 224 | D, the Masochist | "Where does this place absorb harm and call it virtue? The still watcher's cost reads as her choice; the out-of-step trades pay most for warmth and read it as the job; the keepers work in the coldest rooms and the coat reads as the job." | spine CF-3; P7 rows 43, 107(e); P8 row 90(c) | **Partially guilty, on effect, not intent. accepted:** strengthens spine CF-3, P7 row 107(e), P8 row 90(c) (PF-201) |
| 225 | D, the Denying "Innocent" One | "What does this place refuse to know that it already knows? That it lives on a supply it never names: its warmth, named least for this city and mattering most." | P5 rows 79, 97, 100; P6 row 38 | **Partially guilty, on effect;** guilty outright if the supplier is ever written and the city's lines still do not name it. **accepted:** strengthens P5 row 97 and P6 row 38, as candidates (PF-208) |
| 226 | D, the Addicted Lover (redirected) | "Lost in pleasure? No: lost in continuity. The keeper who will not stop keeps the record through the lean dark on her own reserve, and nobody forbids it." | P6 rows 84–86; P7 row 78(a); P8 row 64 | **Literal charge fails** (pleasures are held; leisure is owed, P8 row 64); **the redirect lands.** **accepted:** strengthens P6 row 85 and P7 row 78(a), candidate and unruled (the overwork link is flagged nationally, not ruled, P6 row 84) (PF-207) |

**Results with no objection (Rule 0).** Panel B: **the Maiden**, yes, by season: the road is an exit in the light months only (P7 row 68(b); P5 row 56). **The Hero**, yes, trivially: the first dark is the test, set by the closure, not by anyone (P7 row 67). **The King arc**, silent: nobody here experiences herself as holding power; decisions fall at places, not seats (P7 row 39). **The Crone**, silent: robots do not stop with age (P7 row 64); the Elder's 211 holds the ground. **The Mage**, yes: the series is worth a life, given by spending one's own reserve (P6 row 86(c)); 226 is its shadow on the same object. Panel D: **the Warrior**, the city acts (the fetch, the carry) and cannot stop its unbooked keeping by decision, only by lapse (P7 row 45): already the pass's. **The Impotent Lover**, not guilty: the place is competent and not joyless; guilty if the cultural synthesis returns the warm rooms as rest only. Panel E: **the Hero (pre-Warrior)**, conditional acquittal on the first half of maturity: the city knows its limit, "the promise breaks in a known direction" (P6 row 83), and a lean dark with the road shut is what calls it to account (P5 row 96); the second half, naming the help it gets, is 225's charge, counted there once. **The Divine Child**, not guilty: the city gives what nobody records it owes (P6 row 37) rather than expecting to receive.

---

## The Passer-Through's result

**PASS** (a robot, in the light months). She sees a legible face: a city of walkers in coats with no breath, nobody standing still, instruments and signal hardware facing up, haulers, no human anywhere, and the airfield behind her as the road's one stop (P5 rows 52, 120; P8 rows 63, 105). She does not see the shadow as surface: the one shadow-adjacent sight, "one robot standing still under the noon glow while the rest walk" (P7 row 83), reads to her as a person stopping; the cost it carries is private and invisible (P7 rows 43, 81), so the shadow stays below the surface. Two results beside the pass: in the dark season the position cannot be cast (the road is shut); and for a human it cannot be cast at all (216): the city is the one stretch of its own road she cannot cross (P5 row 66, inference; Q-2).

## Silences, acquittals and refereed conflicts

**The refereed conflict: the Child (201) against the Mentor (213).** The Child is right that nobody explains *why*: each crossing rule is enforced by the cold itself (P7 row 65), and an arrival learns the crossing from the cold and is led to the clock (P7 row 66; erratum 16's corrected wording, `07` L129). The Mentor is right that a robot made here is shown the safe half first, the crossing and the glove before the instrument, beside a keeper (P7 rows 60, 72; P8 row 50). The Child overreaches: "nobody" is false for the made-here robot formed at the work. The Mentor overreaches: an arrival in the light months is on no written keeper's bench, so "learned beside a keeper" is the made-here robot's path, not everyone's. **Settlement (PF-202): the crossing customs are shown to the made-here robot and suffered by the arrival; only the clock is taught to both.**

**Silences.** The Parent (cannot be cast; its outsider voice adds nothing the pass lacks). The Mentor on robot care. The King arc and the Crone. The Ruler on the road's closure (unwritten; REQ already carried by P7 REQ-1). The Neighbor on the outpost's power (P5 row 83 already writes it: politics without a contest).

**Acquittals.** The Impotent Lover, the Divine Child (not guilty). The aggressive shadow and the Detached Manipulator (222), the Hero of Panel E (conditional, each with the condition that would make it guilty stated).

**Uncastable positions, recorded as results:** the human Child (A1), the Parent (A3), the human Passer-Through (216), and the Passer-Through in the dark season. Each confirms a pass finding from outside: the lethal edge (P5 row 53), no kinship of maker and made (P7 row 127), the city's cut in the road (P5 row 66), outsider as a season (P5 row 54).

## The four-corner check

- **Directions.** Transmission (Child, Mentor); the pair (Lover); the books (Ruler); memory and wear (Elder); the road (Passer-Through); relation (Neighbor); the shadow bench. The objections come from different directions.
- **The strongest signal: convergence from opposed corners.** The Lover (203: privacy), the Elder (211: wear from cold charging) and the Masochist (224: costs read as choice) share nothing as positions and land on one property: **everything private here is paid in one's own warmth, and seen by no one** (PF-201). That is the panel's one strong signal.
- **Shared method, different objects.** 208 (Ruler) and 210 (Elder) are both erratum-reach items, on different objects (counts and words; the shared night). Recorded as two, honestly flagged as one method.
- **Shared object, counted once.** 222 with the Detached Manipulator (the store's level in the dark); 225 with Panel E's Hero (the unnamed help). Each counted once.
- **The persecutor stop-rule** (`00f` L516–521) was not needed: of eight shadow-bench verdicts, four are acquittals or conditional acquittals, and the pass's own proportion findings stand (P5 row 119; P6 row 112; P7 row 107; P8 row 91). The Neighbor and the shadows were checked for softening: 217 bites and loses on the lines; 221 lands.

## Panel-derived findings, PROPOSED

| # | Finding | Tag |
|--:|---|---|
| PF-201 | **Every private cost here is paid in one's own warmth, and seen by no one:** a pair's privacy (P7 row 80), a keeper's wear (P7 rows 75, 85, conditional), a watcher's stillness (spine row 12; P7 row 43), the out-of-step trades' rest (P7 row 107(e)). (1) Warmth is the city's one scarce thing; (2) anything done apart from the shared warmth is paid from a reserve no one else can read (P7 row 81); (3) so the city's private life, its wear and its devotion are all one ledger, kept by each resident alone | panel-derived (convergence of 203, 211, 224); strengthens spine row 12 and CF-3, P7 rows 43, 80–81 |
| PF-202 | **The crossing customs are shown to the made-here robot and suffered by the arrival; only the clock is taught to both** | panel-derived (the refereed settlement); refines P7 rows 60, 65–66, 72 and P8 rows 12, 50, 76; consistent with erratum 16 |
| PF-203 | **The city whose every product is a record keeps no record of how it keeps them.** No death forces a handover, so the method lives in its oldest keepers and is least written down by them; the log that would show it is a candidate nobody adopted | strengthens P7 row 64, with spine row 14 and P8 rows 33, 36 |
| PF-204 | **Erratum reach in Phase 8:** row 2(c) and row 42's opening clause (erratum 7), row 20 (erratum 14), rows 27, 80, 93 (erratum 15) | strengthens `07` errata 7, 14, 15 and Step 7's Q-8; for Step 9 (Q-201) |
| PF-205 | **Erratum reach of the shared night:** P6 rows 42, 115; P7 row 59; P8 row 105 | strengthens `07` erratum 9; for Step 9 (Q-202) |
| PF-206 | **A resident can be carried warm through every dark doing nothing, and no line notices, because noticing is nobody's job** | strengthens spine row 19 and P7 rows 34, 46, 70 |
| PF-207 | **The one thing here worth a life is the series, and its shadow is the keeper who will not stop:** the Mage arc and the Addicted Lover on one object, the same condition at two settings (`00f` L377–383) | strengthens P6 row 85 and P7 row 78(a); candidate, the overwork link unruled |
| PF-208 | **The city's own lines never name what keeps it alive, though nothing hides it:** partially guilty on effect | strengthens P5 row 97 and P6 row 38 (candidates) |
| PF-209 | **A keeper here is noticed only for what is missing** (223's characterization) | panel-derived; beside P6 row 39 and Q-14 there |
| PF-210 | **The declined refusals, each to be written as characterization** (Rule 3): no free privacy (203); no account for the line upward (207); no way down that is not a fall (211); a road that passes through and does not stop (215); seen only by absence (223). **The unmet refusal:** a human partner can never come (204) | panel-derived characterizations |

## The standout

**Step 5's named strongest finding is not on R2's list: NOT CHECKABLE here** (REQ-201). Set instead against the spine's named axis (row 64, L446: *the cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost*): **the panel does not change it.** Its strongest result, PF-201, sits on the axis's second half and says where that cost lands: privately, in each resident's own warmth, out of anyone else's sight. Proposed to R4 as strengthening, not replacing; R4 sets it beside Step 5's line.

### The Lover faculty, late
Earlier readings: the ledger's Lover-faculty row (L18) holds the unrequired watch as "cand., held" at P4 r120, P6 r61, P7 r77, P8 r68 and P9 r38, with P5 and P10 blank; Phase 6 row 136 (L379) is blank, with row 61 held "until the ledger's definition is read" (P6 Q-25). The ledger itself carries no definition (L3–6), so that hold cannot be released from it (Q-203). This reading agrees on the watch, adds the carry and the warm-room settlement as a second held ground (RF-202), and counts neither.

Late Lover-faculty verdict (R2): alive, and lovable for its company in warmth and for the sky watched by eye; its pleasures' forms wait by ruling, and neither ground has been counted.

## Counts by disposition

| accepted | noted | rejected | refereed | unmet | declined | total |
|--:|--:|--:|--:|--:|--:|--:|
| 7 (208, 210, 214, 221, 224, 225, 226) | 10 (202, 205, 206, 209, 212, 216, 218, 219, 220, 222) | 1 (217) | 2 (201, 213: one conflict) | 1 (204) | 5 (203, 207, 211, 215, 223) | 26 |

**The one `unmet`'s ground:** `DR-148` item 3 (rulings L2111, via P7 row 52 and P6 rows 45, 87), with brief §4 item 2 (`DR-66`). Reported with its ground, never as a measure of the place. Refusals (six) cluster where the city is worst equipped: the pair, the worn, the unbooked, the passer, the unblessed.

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 227 | **R4** | The refereed settlement (PF-202) and the convergence (PF-201), to be set beside R1's and R3's runs; check whether the same convergence appears there before writing it as the panel's standout |
| 228 | **R4** | The standout check against Step 5's line (REQ-201); the late Lover-faculty verdict and RF-202 beside R1's and R3's verdicts |
| 229 | **R4** | Counts by disposition, with the `unmet` ground (204; Q-205); the uncastable positions as results (A1, A3, 216, the dark season) |
| 230 | **Step 9** | Erratum-reach items: PF-204 (P8 rows 2(c), 20, 27, 42, 80, 93; Q-201) and PF-205 (P6 rows 42, 115; P7 row 59; P8 row 105; Q-202), beside Step 7's Q-8 |
| 231 | **Step 9** | After the run: the sheet's corrections (REQ-202) and the datasheet's (REQ-203) |
| 232 | **Terminal check** | None from R2: no objection compared Kunlun with another place; every outsider-archetype voice named no other city |

**Questions for the developer (Q), each PROVISIONAL**
- **Q-201.** Does erratum 7, 14 and 15's correction reach P8 rows 2(c), 20, 27, 42 (opening clause), 80 and 93? *Recommended:* yes; apply the corrected wordings at Step 9, together with P7 row 9 (Step 7's Q-8).
- **Q-202.** Does erratum 9's correction reach P6 rows 42 and 115, P7 row 59 and P8 row 105? *Recommended:* yes; add the "one night or several, unsettled" caveat at Step 9, as P6 row 36 and P7 row 22 already do.
- **Q-203.** The Lover-faculty hold waits on "the ledger's definition", which the ledger does not carry (L3–6). *Recommended:* the developer states what counts as covering the Lover faculty; until then count nothing and keep the unrequired watch and the carry as held candidates.
- **Q-204.** For a robot-only city, is the Child cast as a robot made here (provisional on frame AS-5), with the human child recorded as uncastable? *Recommended:* yes.
- **Q-205.** Is `DR-148` item 3, a ruling about this city's own ban and its own early dead (with `DR-66`), enough to make 204 `unmet`, or does the ban's national physiology ground make it `declined`? *Recommended:* `unmet`, on the city-specific ruling.

**Reserved findings (RF)**
- **RF-201.** Cold-charging wear may gather in the out-of-step trades: (1) they charge alone, dearer, or cold and slow (P7 row 75); (2) charging cold does permanent damage (P7 row 85); (3) so the city's longest-serving relay keepers may carry the most wear, and the trade behind the line the nation needs most visibly wears its keepers. *Conditional* on the warmth-schedule reading (P3 row 144, contested) and on one night (P4 Q-2); no temperature written.
- **RF-202.** A second held ground for the Lover faculty: the carry through the dark and the warm-room settlement (P5 row 72; P6 row 36; P7 rows 88, 90). Not counted (Q-203).
- **RF-203.** The aggressive shadow's condition (222): guilty once a holder of the store's level is named for the dark season. Waits for the DCI.

**Requests (REQ)**
- **REQ-201.** Step 5's named strongest finding is not on R2's list; R4 to set PF-201 against it.
- **REQ-202.** After the run, the sheet: §6's column head drops the source's scope, "for a sub-location of a large settlement" (`00f` L578; SV-210); Panel A's condensation omits clauses this run used (`00f` L168, L190, L197; SV-204); L244 says "location" where the source says "district" (L691; SV-216).
- **REQ-203.** After the run, the datasheet and the method: DS L3's repo pointer spliced mid-sentence (DD-201); `00f` L30 still calls the panel "Step 7" (runbook L2978: Step 8); "after Gates 0–9" (DS L22; sheet L8; `00f` L663) is district-shaped against the ULM's order (runbook L2983).
- **REQ-204.** `00f`'s pin (L3) lies outside R2's admitted span; its re-verification rests on the orchestrator.

---

*PROOF blocks follow. None of their positional lines carries a name the brief forbids, so no EXEMPT line is needed and nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md
LRANGE: FULL
LINES: 30
L1: # Kunlun — Datasheet · Step 8 (The Review Panel)
LMID: | D — Faculties (Moore & Gillette) | King, Warrior, Magician, Lover + 8 shadow poles | Selective — the Lover faculty's question is the one no other gate asks |
LLAST: that's Step 8's own content, and does not exist until every phase has closed.
QUOTE: **Placement:** after Gates 0–9, before the standout is finalized.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md
LRANGE: FULL
LINES: 302
L1: # Review Panel — Full Text Quick Reference (Step 8 / Gate 10)
LMID: manifesting."* **Applied: never ask whether a district has a shadow. Ask how this district's shadow manifests.**
LLAST:   prone to softening, since both are written to be unwelcome; check periodically that they still bite.
QUOTE: 1. Cast the six Flat Archetypes, then read the finished file once per standing question (not six full re-reads).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2978-3005
LINES: 28
L1: # Step 8 — The Review Panel
LMID: 
LLAST: 
QUOTE: **Step 7's errata enter the Review Panel's brief as facts, each with its source line, and the panel runs on the corrected statements.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md
LRANGE: 1-2,4-85,87-834
LINES: 832
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: - **Mama's Boy** — chasing an idealized thing through endless substitutes, *"never satisfied with a mortal
LLAST:   now.)*
QUOTE: **So plausibility is `00c` Gate 11's job, it runs separately, and a clean panel is not evidence for it.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.2_Position_Coverage_Ledger.md
LRANGE: FULL
LINES: 20
L1: # Kunlun — Position-Coverage Ledger (T3)
LMID: | The Child | | r113, r103 (prov.) | r132 (prov.) | | r56 | r61, r69 | r52, r73 | r50, r45–46 | |
LLAST: **Status:** updated at each phase close from the phase file's own `## T3 position coverage` section (Phase 2: not assessed, its merge has no T3 section; Phases 3 to 9: 2026-12-01; Phase 10: 2026-12-02). Blank cells are true gaps.
QUOTE: Blank cells are true gaps.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07_QA_Gates.md
LRANGE: 106-138
LINES: 33
L1: ## Errata
LMID: | 9 | 3 | P3 L345 (row 152), L388 (row 172), L212 (row 77's heading only); P2 L309 (row 113); P4 L202 (row 84), L256 (row 119); P5 L267 (row 72); P10 L218 (row 78), L549 (row 348) | the shared night written as one settled night, while P3 row 144, P4 rows 83 and 170 and am. row 129 hold it unsettled | Each line carries row 144's standing: "the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled: P3 row 144; P4 Q-2; am. row 129)"; P4 row 119 "the city dreams at the hour its clock sets (one night or several, unsettled)", "all at once" struck; P5 row 72 "at the hour the clock sets for her"; P10 rows 78, 348 add "(conditional: one night or several; DEC-1514)" as row 345 does. P8 rows 30, 81 take the same caveat (a wording note, Q2) | Q1/e1, Q2/e5, Q3/E-7 | A 9 · B 110 · C 201 |
LLAST: *Not an erratum: Gate 1's FAIL lies on Step 7's own sweep, not on a pass file; its fix is a request (REQ-1), not an erratum (Q3/Gate 1).*
QUOTE: **These enter the Review Panel's brief as facts.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: **64 ·** ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md
LRANGE: 1-381
LINES: 381
L1: # Kunlun — ULM Step 4, Phase 5: relation and geometry
LMID: 
LLAST: - **The terminal differentiation check:** the measures dropped here: "only two 100%-robot cities", "two loneliest", "highest station", "hardest route ... by a wide margin", "one of the only facilities" (RF-8, RF-9). *(A 79.)*
QUOTE: So the city cuts the national road in two for every human body.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md
LRANGE: 1-403
LINES: 403
L1: # Kunlun — ULM Step 4, Phase 6: meaning
LMID: *Two source trees, kept apart (DS L23–24): the robot-religion roster (`Factions/Robot_Religions/`) and the faith-research folder. They
LLAST:   Q-6); Rituals L44–45 and README L142–143 (Q-16); `DR-140`'s heading wording (Q-1). *(A, B, C)*
QUOTE: Candidate: row 61, the unrequired watch, held, not counted, until the ledger's definition is read, as Phase 4 held it (Q-25)

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md
LRANGE: 1-455
LINES: 455
L1: # Kunlun — ULM Step 4, Phase 7: order
LMID: | # | Finding | Grounds | Standing | Src |
LLAST: | 140 | After the run | Datasheet corrections (DD-2, DD-3, DD-5, DD-6, DD-13); `16` L2318's stale halves; the README L70–71 lag (SV-3); the roster sheet's L16 era and the `Megacorps` README's L1, L3, L5 (SV-15); the roster sheet's L97 against span lists (SV-24); `08` L1's pointer in the roster index (SV-19) | B288 · C311 |
QUOTE: **Nobody explains them because the cold enforces each one**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md
LRANGE: 1-425
LINES: 425
L1: # Kunlun — ULM Step 4, Phase 8: making
LMID: | 35 | **What the conditions demand of the record as a thing.** It is kept cold, since the keepers' own warmth is the holdings' one warming hazard (am. row 145); it is taken out only across a crossing that waits out condensation (Step 3 row 43); it is handled in dry warm rooms where static destroys electronics and ice gives no earth (Step 3 row 49; Phase 3 row 97), so handling and earthing are an indoor discipline | am. row 145; Step 3 rows 43, 49; Phase 3 row 97 | Proposed; comparable | A-28; C-230 |
LLAST:   (the sheet's separate-inputs clause, Q-2).
QUOTE: **Done:** the crossing and the glove learned before the instrument (Phase 7 row 72).
