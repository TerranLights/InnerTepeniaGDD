# T8 Round 1 — Kunlun ULM Step 8 (the Review Panel), sub-unit R1 — reader C

*Frozen brief: `Kunlun_Run_Briefs/step_8/T8_brief_08_Step8_R1.md`. Items numbered from 201 in every series. Run mode WARM; no graph tool
(`DR-145` item 2; the hook was disregarded on that ground). No web research. PROPOSED; not declared complete. Every recommended answer is
PROVISIONAL. Errata from Step 7 (`07_QA_Gates.md` L106–138) are read as facts: where a pass line carries one, the panel reads the
corrected statement.*

## 0 · Reading log
- (started) Brief read in full. Output file created first, with Write. List file `.t8_required_08_Step8_R1.txt` read with Read: 11 entries; the brief's §0 item 3 and the list agree on every path and span.
- Entry 1, datasheet `Step_8.md`, whole, read FIRST. `wc -l` 30. First "# Kunlun — Datasheet · Step 8"; middle (15) "| D — Faculties (Moore & Gillette)"; last (30) "that's Step 8's own content, and does". (The shell display trims leading and trailing blank lines from `sed` output; positions were cross-checked against Read's numbering.)
- Entry 2, `Review_Panel_Full_Text_Quick_Reference.md`, whole, read second. `wc -l` 302. First "# Review Panel — Full Text Quick"; middle (151) "manifesting.\"* **Applied: never ask"; last (302) "prone to softening, since both".
- Entry 3, `00_RUNBOOK.md` 2978–3005 (28 lines), one Read. First "# Step 8 — The Review Panel"; middle (14th = L2991) blank (`sed -n '2991p'`); last (L3005) blank (`sed -n '3005p'`).
- Entry 4, `00f_Review_Panel.md`, spans 1–2, 4–85, 87–834 (2 + 82 + 748 = 832 lines), three Reads, one per span. `wc -l` 834. First (L1) "> # ⚠ ULM COPY — **the original"; middle (416th of the set = L418) "- **Mama's Boy** — chasing an idealized"; last (L834) "now.)*". **Pin:** its hash line (L3) is outside the admitted spans and the original is not on the list, so this reader could not re-verify it (NOT CHECKABLE; REQ-202).
- Entry 5, `00.2_Position_Coverage_Ledger.md`, whole. `wc -l` 20. First "# Kunlun — Position-Coverage Ledger (T3)"; middle (10) "| The Child | | r113, r103 (prov.)"; last (20) "**Status:** updated at each phase close".
- Entry 6, `07_QA_Gates.md` 106–138 (33 lines), one Read. First (L106) "## Errata"; middle (17th = L122) "| 9 | 3 | P3 L345 (row 152)"; last (L138) "*Not an erratum: Gate 1's FAIL".
- **Self-correction, logged (recording law):** one shell call checking L122 and L138 of `07_QA_Gates.md` piped `sed -n` output through `cut` to shorten the display. The dispatch forbids pipes. Only admitted lines were read; the pipe truncated the display only. Not repeated (REQ-203).
- Entry 7, `02_Spine.md`, spans 1–23, 89, 95–500 (23 + 1 + 406 = 430 lines), three Reads, one per span. First (L1) "# Kunlun — ULM Step 2: the spine"; middle (215th of the set = L285) "thing that can be cut without anything breaking"; last (L500) blank (`sed -n '500p'`). Erratum 21 read as applied at L169–170.
- Entry 8, `00_Frame.md` 1–578 (578 lines; file 770). The tool's size cap refused one Read, so two consecutive Reads, 1–290 and 291–578; no line skipped. First "# Kunlun — ULM Step 0: the frame"; middle (L289) "- every **capability and hazard** finding" (a first-pass log note named L290's text; corrected from `sed -n '289p'`); last (L578) "population field) against contract L46". The span holds no HANDED FORWARD heading; it ends at §8.
- Entry 9, `04_Phase_02_Composition_and_Arrival.md` 1–333 (333 lines; file 482). Two consecutive Reads, 1–170 and 171–333. First "# Kunlun — ULM Step 4, Phase 2: composition"; middle (L167) "| 59 | **Guard on rows 50 and 58.**"; last (L333) "| 126 | **After the run** | Datasheet corrections". Errata read as applied: 9 (L309), 10 (L307), 20 (L158).
- Entry 10, `04_Phase_03_Surface_and_Texture.md` 1–397 (397 lines; file 545). Two consecutive Reads, 1–200 and 201–397. First "# Kunlun — ULM Step 4, Phase 3: surface"; middle (L199) blank (`sed -n '199p'`); last (L397) "| 181 | **After the run** | Reconcile against". Errata read as applied: 9 (L212, L345, L388).
- Entry 11, `04_Phase_04_Ordinary_Life.md` 1–414 (414 lines; file 538). Two consecutive Reads, 1–200 and 201–414. First "# Kunlun — ULM Step 4, Phase 4: ordinary life"; middle (L207) "| 89 | **Warmth is a place, and the warm rest room"; last (L414) "| 209 | **After the run** | Datasheet Phase_4". Errata read as applied: 3 (L370), 5 (L106, L223, L294, L349, L413), 7 (L229, L274, L375, L413), 9 (L202, L256), 11 (L79–80, L277, L293), 12 (L294), 14 (L205, L231, L332).
- **Not opened, logged:** Phase 6 row 136 (the brief allows it "at that line"). Neither the brief nor any line on my list gives that file's path or the line, and I may not list or search folders. Not reached; the ledger's Lover-faculty row is used alone (REQ-201). No other pass file outside R1 was opened. Sheet validation needed no opening off the list: every source the sheet cites for the lines used is entry 3 or entry 4, both on the list.
- PROOF fields compared read-only against the sources (`sed -n` on each positional line) before handback.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_8.md` | FULL, 1–30 | ✅ OPENED first (citation-only, DRAFT Tier U) |
| 2 | `…/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md` | FULL, 1–302 | ✅ OPENED second; validated (rows SV-201–218) |
| 3 | `…/00_RUNBOOK.md` | 2978–3005 | ✅ OPENED |
| 4 | `…/Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | ✅ OPENED, one Read per span; pin NOT CHECKABLE by this reader |
| 5 | `…/Kunlun/00.2_Position_Coverage_Ledger.md` | FULL, 1–20 | ✅ OPENED |
| 6 | `…/Kunlun/07_QA_Gates.md` | 106–138 | ✅ OPENED (the 23 errata, used as facts) |
| 7 | `…/Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED, one Read per span |
| 8 | `…/Kunlun/00_Frame.md` | 1–578 | ✅ OPENED (two contiguous Reads, size cap) |
| 9 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED (two contiguous Reads) |
| 10 | `…/Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED (two contiguous Reads) |
| 11 | `…/Kunlun/04_Phase_04_Ordinary_Life.md` | 1–414 | ✅ OPENED (two contiguous Reads) |

**MANIFEST: 11 of 11.** REFUSED: nothing. Lines in listed files that name another location (the method file's archived district
examples; the spine's and phases' relation lines; physiology and census citations carried in the pass files) were read as method or
national canon only; nothing about another location is carried here.

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands on 2026-12-02; only the lines used)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| SV-201 | L4: source "(834 lines)" | `00f`, `wc -l` | **MATCHES** (834) |
| SV-202 | L4: Rule 3, `declined` and §8 carry the runbook's Step 8 rules, L2980–L2999 | runbook L2980–2999 | **MATCHES** |
| SV-203 | L18–46: Panel A, the six positions and their questions | `00f` (path at L4; no lines given) L149–200, opened as entry 4 | **MATCHES** (condensed; all six questions verbatim). The Lover's notice list drops "whether you could build a life alongside someone or only beside them" (`00f` L168): a condensation |
| SV-204 | L63–70: the two standing shadow questions | `00f` L232–237 | **MATCHES** |
| SV-205 | L96–105: the four faculty questions | `00f` L310–327 | **DIFFERS in one phrase:** sheet L104–105 "in a place built from structure outward"; `00f` L327 "in a district written from structure outward". Substance the same; the live source governs |
| SV-206 | L107–115: the eight shadow questions | `00f` L333–349 | **MATCHES** (condensed) |
| SV-207 | L135–144: Panel E review questions | `00f` L394–446 | **MATCHES** (condensed) |
| SV-208 | L146–163: §4d, "verbatim, `00f` L506–L521" | `00f` L506–521 | **MATCHES** verbatim |
| SV-209 | L165–170: §5, the four-corner check | `00f` L555–568 | **MATCHES** (condensed; the source's Parent/Mentor/Elder example becomes "three positions") |
| SV-210 | L172–191: §6, casting table and the two standpoints | `00f` L572–594 | **DIFFERS in the table header:** `00f` L578 "Cast for a sub-location of a large settlement as"; sheet L177 "Cast as (example)". Rows and standpoints match |
| SV-211 | L193–203: Rules 0–2 | `00f` L610–630 | **MATCHES** (condensed) |
| SV-212 | L204–217: Rule 3, peer-free form; cites runbook L2989–L2999, L3001–L3004; `00f` L744–753, L638 | each, opened | **MATCHES** at each cited line (`00f` L638 still carries "more like the other twelve", as the sheet says) |
| SV-213 | L219–229: §8 steps | `00f` L661–682 | **MATCHES** (condensed). Sheet step 6 points to "the six dispositions"; `00f` L674–677 lists four there; the six come from `00f` L742–755 and runbook L2985. Recorded, not corrected |
| SV-214 | L231–236: Step 8's rules since 2026-11-04; cites runbook L2983, L2999 | runbook L2983, L2999 | **MATCHES** |
| SV-215 | L254–270: six dispositions; cites `00f` L747–L750 | `00f` L744–755 | **MATCHES** (L749 keeps "more like its siblings", as the sheet records) |
| SV-216 | L272–289: "verbatim, `00f` L757–L764 and L779–L783" | `00f` L757–764, L779–783 | **MATCHES** verbatim |
| SV-217 | L291–302: §9 known limits | `00f` L806–827 | **MATCHES** (condensed) |
| SV-218 | L8–16: placement; the panel does not check plausibility | `00f` L663–664, L785–804 | **MATCHES** (condensed) |

### Where the datasheet (entry 1) differs from a live source (the live source governs; nothing corrected)

| # | DS line | Live source | Result |
|--:|---|---|---|
| DD-201 | L3–4: the shared pointer text sits mid-sentence ("the six 📎 *Files cited…*" … "dispositions") | `00f` and runbook carry no such break | A formatting defect; no fact changed |
| DD-202 | L18–20: the six dispositions | `00f` L744–753; runbook L2985, L2999 | **MATCHES** in substance; **omits** the runbook's ground rule (an `unmet` names an admitted or ruled line; the pass's coinage cannot be it; national canon only is `declined`, L2999) |
| DD-203 | L22: placement after Gates 0–9 | `00f` L663–664; runbook L2983 | **MATCHES**; **omits** that Step 7's errata enter as facts (L2983) |
| DD-204 | L8–16: the panel index | `00f` §2–§4c | **MATCHES** |
| DD-205 | L24–27: the Child flag (robot-only; human presence forbidden by protective policy, not civic rule) | frame L159–160, L273 (physiology L379); brief §4 items 1–2 | **MATCHES** for the founding population and the height; silent on the early humans before the founding (P2 row 58), which does not touch the founding population |

---

## The panel

*Casting is by role, from Kunlun's own lines; no person is named. Every resident is a robot, clothed for the cold and never gated by her
body (P4 L191–193). Objections are written in the position's own voice first, then decided.*

### Panel A — the Flat Archetypes

**The Child.**
- **Casting.** *Literal casting (a resident's kid, too young to work): cannot be cast.* No human may be present (frame L157–160;
  physiology L379 as the frame carries it), the human-keyed childcare and schooling term is zero (P4 L278, §22 L2282 as carried), and
  a robot comes online with personality, build and language set at fabrication (frame L540–542, AS-10). **That is a result, not a gap**
  (`00f` L757–764). *The position's stance (no power, newest, living inside what others built) is cast by role from the pass's own tag:*
  **the robot made here, in her first days online** (P4 L278 row 132, which the pass labels "the Child"; P3 L265 row 113), **PROVISIONAL
  on frame AS-5** (frame L519–521). *Outsider archetype (`DR-145` item 6):* **a human child elsewhere in the country** who knows this is
  the one city she may never enter.
- **201 · Objection (the made-here robot), in voice:** *"Nobody forbids me anything here. That's what frightens me. The outside never
  says no. It just takes my charge, and the only one who knows how close I am to the end of it is me, and I've never been close
  before. What am I not allowed to do? Stand still out there. What happens if I do it anyway? Nobody stops me. I just stop."*
  **Kind:** doubt. **Rests on:** P4 L210 (row 92: the limit is private), L278 (row 132: her first outdoors is a crossing to learn),
  L262 (row 125: learning beside someone, candidate), L302 (row 146); spine L139 (row 12). **Disposition: accepted**, as strengthening
  P4 rows 125 and 132 (PF-202): the pass writes the private reserve as everyone's limit and never says how a robot who has never run
  low learns where hers is. Consistent with erratum 16's corrected wording, "corrected by the cold in the crossing customs" (QA L130).
- **202 · Objection (outsider: the human child), in voice:** *"What am I not allowed to do there? Go at all. And if I went anyway, the
  ground would kill me before anyone could turn me back. Why is there a whole city I can never see?"* **Kind:** addition (a place for
  her). **Rests on:** P2 L248 (row 90), L165 (row 57); frame L273. **Peer-free test:** satisfying it (any human access) would replace
  the absolute human gate grounded in this site (P2 L287–293, the axis) with something true anywhere. **Refuse. Disposition: unmet.**
  **Ground:** brief §4 item 2 (`DR-66`, rulings L1316, a ruling about this city): "Robot-only Kunlun cannot host humans"; with P2 L248's
  ruled reading that the early deaths are the experience behind the ban, and that it stays a safety measure (`DR-148` item 3,
  `DEC-1201`, as P2 cites them; not opened by me). *Characterization:* the city holds the gate knowingly, as protection, over the
  buried dead of the only humans who tried (P2 L249, row 91). (Q-202 asks whether this ground suffices.)

**The Lover (position).**
- **Casting:** **two residents, a pair of robots** (castable: robot kinship runs on shared experience, frame L540–542; courtship
  customs differ city to city, frame L419–420, RF-8). The ledger's Lover row is blank in every phase (ledger L11); no R1 file writes a
  robot pair.
- **203 · Objection, in voice:** *"You've written where I rest, where I charge, and that I charge beside everyone at the clock's hour.
  You've written the bond I can't bring here, a human. You've written nothing about the one I could have here. Where do the two of us
  go? The warm room is everyone's. Outside charges us for standing still together. Where would we actually go?"* **Kind:** addition.
  **Rests on:** P4 L207 (row 89, the warm room as the commons, candidate), L208 (row 90: "A resident who keeps warm alone pays from
  her own stock"), L244 (row 116); P3 L373 (row 164, blank); frame L419–420. **Disposition: accepted** as a panel-derived finding
  (PF-201): **privacy here is paid in warmth.** No venue is written; the finding is what the place's own physics already implies.
- **204 · Objection (the want behind it), in voice:** *"Then give us a warm room of our own that doesn't come out of our own
  stock."* **Kind:** addition. **Peer-free test:** a provided private warm room would replace "warmth shared is warmth spent once"
  (specific to a place whose scarce thing is warmth) with housing that could be true anywhere. **Refuse. Disposition: declined.**
  The commons and "warmth spent once" are the pass's own coinage (P3 L234, P4 L207–208), and the cost under them is national canon
  (physiology L484–491 as carried); no admitted or ruled line shows the place knowingly holding it. *Characterization:* the city has
  no concept of private warmth at the city's expense, and here is what that does to a pair: to be alone together is to burn your
  own siligel.

**The Parent.**
- **Casting: cannot be cast.** No dependents by stage of life: no children (human-keyed childcare term zero, P4 L278); a robot is made
  formed (frame L540–542); "maker and made does not hold as parenthood" (P4 L396, row 196, physiology L418 as cited). **A result.**
  *Outsider archetype:* not voiced. The only outsider standpoint with a dependent in it is a human bonded to a resident, which is the
  Lover's reserved slot (P4 L244, row 116; frame RF-11); voicing it again would duplicate (`00f` Rule 1, L622–626).
- **No comment.** *"Where are the children right now, and who has them?"*: none is sited here, never "none is possible here".

**The Ruler.**
- **Casting:** **the quartermaster of the dark-season store**, by role: the pass writes the need ("who reads the store, allocates
  warmth, charge and the reserve, and decides what is shed", P4 L410, row 205) and leaves its holder to Phase 7.
- **206 · Objection, in voice:** *"Who administers the warmth? You've written that the made night may be a warmth schedule, that the
  store falls through a sealed dark, that warmth comes from one supply nobody names, and that a quarter of the workforce is booked as
  national need under a ruling marked provisional, with nobody written who orders it or could withdraw it. Where does it come from,
  who settles up, and what happens when they stop?"* **Kind:** addition. **Rests on:** spine L325 (row 44), L328 (row 47), L412
  (row 56, address in the parent, provisional); P4 L201 (row 83), L223 (row 100, erratum 5: the closure's season is canon, its length
  unwritten), L325 (row 161), L348 (row 175). **Disposition: noted.** Government and law wait for the DCI (brief §4 item 12); the
  supply's source is already requested (spine REQ-5; P4 REQ-1). Sent on to the waiting stage.

**The Elder.**
- **Casting:** **a long-lived robot of the founding generation** (`00f` L584's own casting), resident at the height **only on frame
  RF-4, reserved** (frame L401–406; P2 L228, row 84; P4 L280, row 134). Castable as a stance; her day and history wait (`DR-16`).
- **207 · Objection, in voice:** *"You say the city's authority on its own methods rests on documents, not on elders. In the same
  sentence you say its own practices may all lie inside living memory. Which methods? The station's, yes: nobody carried those, and
  they rest on paper. But the made night, the crossing, the way a newcomer is led to the clock's hour began with this city. If I was
  there, they rest on me. Was that actually always true?"* **Kind:** inconsistency. **Rests on:** spine L178 (row 21 (3)); P2 L225
  (row 81: a tradition of the city's own is fine when it starts with the city); P2 L228 (row 84). **Disposition: accepted** as a
  wording narrowing for Step 9 (Q-204): spine row 21 (3)'s "its own methods" holds for the **inherited** station methods; for
  practices begun with the city, authority may rest on living founders, **conditional on frame RF-4** (PF-205; RF-201).

**The Mentor.**
- **Casting:** **an old hand who teaches the crossing** (P4 L262, row 125: mentor/mentee bonds are a canon robot institution,
  physiology L418; form a candidate).
- **208 · Objection, in voice:** *"How does someone learn this? You've written one teacher: a keeper, showing a newcomer the
  crossing, the glove's trade and the instruments. That's the headline again. Fifty-eight in a hundred residents aren't in
  astronomy. Who teaches the frost-clearer, the re-leveler, the one who keeps running parts running? Nobody walks beside them in your
  lines."* **Kind:** doubt. **Rests on:** P4 L262 (row 125), L184 (row 77), L229 (row 106, erratum 7: "About 58 in 100 residents are
  not in astronomy"; never upkeep as the largest sector), L375 (row 190, `00b`). **Disposition: accepted**, strengthening P4 row 125
  under the general-population discipline (PF-203).
- **209 · Objection, in voice:** *"And what becomes of the ones who can't? The robot made for a need she didn't take to, the one
  outside every sector. You say nothing stops her and nothing places her. Give her a place."* **Kind:** addition. **Rests on:** P4
  L242 (row 114), L279 (row 133), L304 (row 148), L376 (row 191 (e)); spine L157 (row 19); P2 L257 (row 99). **Peer-free test:** a
  written place for her (a welfare route, a placing body) would replace "free is chosen work, sector-allocated, and placed nowhere"
  (specific to this place's accounting and its pull) with an institution true anywhere. **Refuse. Disposition: declined.** Spine
  row 19 itself records that "on admitted lines the matter is unspeakable" (L157): nobody here has noticed, so nobody would defend
  the refusal. *Characterization:* the city has no concept of a place outside the work, and here is what that does to a life: she is
  free on the books and placed nowhere (PF-206).

### The Passer-Through
- **Casting:** **a robot traveling Hwy 37 who crosses in a single day and never returns**, in the light months (the road's closure
  through the deep polar night is canon, its length unwritten: erratum 5, QA L118). No human can be cast (P2 L251, row 93).
- **210 · Objection, in voice:** *"Your lines say there's one way in, through the one neighbor on the highway. I came in from the
  other end of the road."* **Kind:** inconsistency. **Rests on:** erratum 11 (QA L124: "one road, Hwy 37, reaching the city from
  both ends; the founding launch came through the one neighbor"; adoption follows Phase 5 Q-11), which corrects P4 L79–80, L277,
  L293 only; the same wording recurs uncorrected at **P2 L204 (row 75), P2 L308 (row 112), P3 L183 (row 71), P3 L256 (row 104)**, and
  at its source, spine L231 (row 32); spine L227 (row 28) itself places the city "between two direct neighbors". **Disposition:
  accepted**, as an extension of erratum 11's reach for Step 9 (PF-207), conditional on Phase 5 Q-11.
- *What she sees* (P3 L255–266, rows 103–114; P4 L277, row 131): see the Passer-Through's result below.

### The Neighbor From Across the Line
- **Casting:** **a resident of the one neighbor on the highway**, the community that launched the founding wave along Hwy 37 and
  staffed the airport outpost with the city's engineers (spine L177, row 20; P2 L179, row 62; P2 L221, row 77). Relation only:
  what flows, in which direction. Biased by design (`00f` L590–591).
- **211 · Objection, in voice:** *"We launched you. Your founding stock came by way of us. Whatever you call your own culture, we
  sent it up that road."* **Kind:** doubt. **Rests on:** P2 L221 (row 77, narrowed: only the launching stock reached the city by way
  of the neighbor's early community; relation only), L222 (row 78: the founding stock is 3 of 24 rows; "no stock can stand in for
  the city's culture"), spine L244 (row 33). **Disposition: rejected.** The stock flowed one way, from the neighbor; the culture did
  not: composition names the stock, and time and place produce the culture (P2 L226, row 82; spine L244). A biased claim rejected is
  data about how the relation is experienced (`00f` Rule 2).
- **212 · Objection, in voice:** *"Then say what goes back down the road. Your records and your contact go up. Your chambers once
  went out across the region. What comes to us now?"* **Kind:** addition. **Rests on:** spine L231 (row 32: the city sends out what
  it makes; what it receives is unwritten), L177 (row 20, a working tie); P4 L293 (row 142, with erratum 11). **Disposition: noted.**
  Network volume and direction are already requested (contract REQ-12, as P3 L87 carries it) and are Phase 5's (relations).
- *Ledger note (not an objection):* P4's T3 row for the Neighbor (P4 L401, row 201) reads "fellow residents" in the warm room. That
  is not the position `00f` defines ("a resident of the place this one is set against", L590–591); the highway neighbor is (Q-203).

### The Lover faculty's question: *is this place alive, and could anyone love it?*
- **Casting:** the faculty is a diagnostic axis, not a person (`00f` L281–284). Asked of the whole of R1's files.
- **213 · Objection, in voice:** *"Where is the joy? You've written every pleasure as a bill: warmth spent, reserve spent, the sky
  paid for from her own charge. The one free thing is the dream. Would anyone here say they loved living here?"* **Kind:** doubt (the
  Impotent Lover's check, "competent and joyless", `00f` L348–349). **Rests on:** P4 L256 (row 119: the dream; erratum 9, "the city
  dreams at the hour its clock sets (one night or several, unsettled)", "all at once" struck), L257 (row 120: the unrequired watch,
  "The place's most beautiful thing is the one leisure that costs most to take"), L254 (row 117), L259 (row 122); spine L289 (CF-3).
  **Disposition: noted.** Dishes, music, games, slang, drinking wait for the cultural synthesis; faith and holidays after it (brief
  §4 item 12; P4 L248–250). What R1's files hold is recorded as strengthening (PF-208), not as a verdict of joylessness.

### Selective panels pulled in

| # | Panel and position | Casting | In voice, and the reading | Kind | Lines | Disposition |
|--:|---|---|---|---|---|---|
| 214 | **D · the King faculty** (*does this place bless anyone?*) | the axis | *"Who here is thanked? The keepers' work has prestige. The warmth under everyone has no payer written and no name."* No blessing mechanism appears in R1's files; the payer of warmth is unwritten (spine L324, row 43), and "the named trades are visible; the warmth cost under them is not" (P4 L229, row 106) | addition | spine L324; P4 L229, L410 | **noted**, to R4: R2 and R3's files (Phases 5–10) may hold it; recognition's forms are Phase 6 and 7 matter |
| 218 | **Refereed: the Lover faculty against the Child** | the axis; the made-here robot | *Lover faculty:* "Let her stand and look; the sky is the one beautiful thing here" (P4 L257, row 120). *Child:* "Standing still out there is what frightens me" (P4 L210, row 92; L302, row 146) | inconsistency | P4 L209 (row 91: a prepared robot may stand still, physiology L42–43; here at a price), L257, L302 | **refereed** (below; PF-204) |

*The Panel B, C and E results that raised no objection are in the acquittals and silences section.*

---

## The Passer-Through's result

**PASS.** In a single day in the light months she sees a legible face: a flat town on a rise too slight to see (P3 L256, row 104); a
skyline made by the city, instruments apart (P3 L257, row 105, candidate); robots in coats, always walking, nobody standing about,
and **no breath in a cold street** (P3 L260, row 108; P4 L209, row 91); a smooth, young surface over an old town (P3 L259, row 107);
the first workers clearing, lifting and tending, not observing (P3 L261, row 109). **She does not see the shadow:** she sees that
nobody stands still, not the private reserve that makes standing still a cost (spine L139, row 12), and not who pays for the warmth.
The shadow stays below the surface, discoverable by asking, as `00d` requires. *One caveat, from objection 210:* she may arrive from
the road's other end, which four uncorrected lines say she cannot.

---

## Silences, acquittals and refereed conflicts

**Refereed (218): the Lover faculty against the Child.** *The Lover faculty is right* that the unrequired watch is the place's own
beauty, and that the pass writes it as the one leisure that costs most (P4 L257). *It overreaches* in asking the watch to be free:
the cost is physics (spine row 12; cold file as carried at P4 L209). *The Child is right* that stopping outdoors is the frightening
act, and that at the city's hour of rest the outdoors is emptiest and "the hour of least rescue for the one" (P4 L302, row 146,
inference, held). *It overreaches* in treating stillness as forbidden: nobody forbids it, and canon lets a prepared robot stand still
(physiology L42–43, as P4 L209 carries it). **Settlement (PF-204):** the watch is the place's beauty and its hazard at once; it is
taken in short bouts and paid from her own reserve, and its risk is highest at the city's hour of rest, when nobody passes. Any
pairing or check-in form is Phase 7's (P4 L230, row 107); none is written here.

| Panel and position | Verdict |
|---|---|
| **E · the Hero (pre-Warrior)**: *what limitation does this place refuse to acknowledge, and what will call it to account?* | **Not guilty, conditionally.** The obvious charge (it cannot warm itself and will not say so; spine L412, row 56: under-reporting is the expected shadow) fails on R1's lines: the store is a gauge "anyone could read" (P4 L223, row 100) and the winter becomes visible (P3 L328, row 142). **Guilty if** a later line writes the store's level as read by its keeper alone, or writes the supply as the city's own without a source (the conditional acquittal, `00f` L779–783) |
| **D shadow · the Detached Manipulator**: *who withholds what people need to know?* | **Not guilty.** Each resident's reserve is private by physics, not withheld by anyone (spine L139, row 12; P4 L210, row 92). **Guilty if** a record of residents' charge, or of the store, is kept and not shared |
| **C · the aggressive shadow**: *who holds power that nobody is checking?* | **Not determinable on R1's lines; conditional.** Whoever keeps the clock sets when the charging places are warm (P3 L332, row 146; P4 L201, row 83, candidate), and the holder is unwritten (spine L137, row 10; Phase 7). **Guilty if** Phase 7 writes one clock-keeper with no check (RF-202). Government waits for the DCI |
| **C · the passive shadow**: *where can someone hide here?* | **Guilty, on the redirect:** not by idling outdoors (which costs) but in the free tier, which is chosen work on the books and allocates a resident outside every sector to nowhere (P4 L376, row 191 (e); L326, row 162). Strengthens the pass's own shadow candidate; no new finding |
| **B · the Hero arc**: *what counts as proving yourself here, and who decides?* | **Yes, trivially:** the first dark, lived on what was laid in (P2 L184–185, rows 67–68; P4 L243, row 115). Nobody decides; the season does |
| **B · the Crone arc**: *is there a dignified way to stop here?* | **Silence, and it characterizes.** No R1 line gives any way to stop; in this place's vocabulary stopping is the dangerous act (P4 L209, row 91), robots do not age out (P2 L197–198, row 74), and death is reserved until the DCI (P4 L314, row 158; `DR-149`). Noted to the death stage |
| **B · the Mage arc**: *is there anything here worth a life?* | **Yes:** an unbroken record, because "last night's sky cannot be observed again" (spine L395; P4 L239, row 111). The same row carries its cost (the keeper who will not stop; flagged, unruled) |
| **B · the Maiden arc** | **Silence** on R1's lines; the trainee who leaves to train (P4 L311, row 155) is the nearest passage, and whether she returns is unwritten |

**Silences recorded:** the Parent (uncastable, no comment); the Maiden and the Crone (above). **Acquittals recorded:** the Hero
(conditional), the Detached Manipulator (conditional). **Uncastable positions, as results:** the literal Child and the Parent.

---

## The four-corner check

The objections came from different directions: the Child on learning one's own limit (the body, first days); the Lover on privacy
as a warmth cost (the pair); the Ruler on who administers warmth (the institution); the Elder on whose memory carries the city's own
practices (time); the Mentor on who teaches the majority (transmission); the Passer-Through on the road's two ends (the map); the
Neighbor on what flows along the road (relation); the Lover faculty on joy (vitality). **No two raise one complaint.** One
convergence is recorded and counted once: the Child's stance (a robot made for a need she does not take to, P4 row 114) and the
Mentor's "what becomes of the ones who can't" (209) land on the same placeless resident, from opposed corners (the newest and the
transmitter), which confirms spine row 19 and P4 row 148 from outside. The shadows did not turn the place into pathology (`00f`
L516–521): two acquittals, one conditional verdict, and one guilty redirect that the pass already owns.

---

## Panel-derived findings, PROPOSED

| # | Finding | Provenance | Grounds |
|--:|---|---|---|
| PF-201 | **Privacy is paid in warmth.** The warm room is the commons, and warmth shared is warmth spent once; so two residents who want to be alone together leave the commons and keep warm from their own siligel. The city's private life is a cost borne by the pair. *Candidate* (it rests on the warm-commons candidate) | panel-derived (Lover position, 203) | P4 L207–208 (rows 89–90); P3 L234 (row 89), L277 (row 115) |
| PF-202 | **A made-here robot's first lesson is her own reserve,** taught by the cold in the crossing customs unless someone walks beside her (PROVISIONAL on frame AS-5) | strengthens P4 rows 125 and 132 (Child, 201) | P4 L210, L262, L278; erratum 16 (QA L130) |
| PF-203 | **Formation beside someone is first the crossing's and the upkeep trades',** the instruments' a scoped case; the mentor is not drawn from the headline by default | strengthens P4 row 125 under `00b` (Mentor, 208) | P4 L184, L229 (erratum 7), L262, L375 |
| PF-204 | **The unrequired watch is the place's beauty and its hazard at once;** its risk peaks at the city's hour of rest, when nobody passes. Form of any watch-over is Phase 7's | panel-derived, refereed (218) | P4 L209, L257, L302 |
| PF-205 | **Two kinds of authority over method:** documents for the inherited station methods; for practices begun with the city, possibly living founders. Conditional on frame RF-4 | strengthens and narrows spine row 21 (Elder, 207) | spine L178; P2 L225, L228 |
| PF-206 | *Declined, written as characterization:* **the city has no concept of a place outside the work;** a resident who falls outside it is free on the books and placed nowhere | strengthens spine row 19 and P4 rows 133, 148, 191 (e) (Mentor, 209) | spine L157; P4 L279, L304, L376 |
| PF-207 | **Erratum 11's reach:** the "one way in, through the one neighbor" wording recurs at P2 L204, P2 L308, P3 L183, P3 L256 and spine L231, beyond the P4 lines the erratum lists; conditional on Phase 5 Q-11 | panel-derived (Passer-Through, 210), for Step 9 | QA L124; spine L227, L231 |
| PF-208 | **On R1's files the place is alive in two forms only:** the dream, free, every night; and the sky watched at one's own cost. Its other joys wait by ruling, not by absence | strengthens P4 rows 119–120 (Lover faculty, 213) | P4 L256–257, L248–250 |

---

## The standout

Step 5's named standout is not on this list, so this reader cannot say whether the panel changes it; R4 compares. **What R1's panel
does to the spine's named axis** ("The cold keeps what lies still for nothing; the keepers, and everything that must keep running,
cost", spine L446): **it strengthens it, unchanged.** PF-201 (privacy paid in warmth) and PF-204 (the watch's beauty and hazard) are
the axis and CF-3 seen from inside a life: stillness is rewarded in everything except the residents, and what residents want for
themselves (privacy, a look at the sky) is drawn from their own warmth. No objection argued for a different strongest finding.

### The Lover faculty, late

Late Lover-faculty verdict (R1): alive, conditionally — the frame, spine and Phases 2–4 give the place two live forms (the free nightly dream and the sky watched at one's own cost); a resident could love it as a devotion paid from her own reserve, but no R1 line yet writes anyone who does, and its joys wait by ruling.

*Beside the earlier readings:* the ledger's Lover-faculty row (L18) is blank at P2 and P3 and holds candidates only from P4 on (P4
r120, the unrequired watch, held; P6 r61; P7 r77; P8 r68; P9 r38; all held). This verdict agrees with P4 r120 and does not promote it.
Phase 6 row 136 was not opened (REQ-201).

---

## Counts by disposition

| Disposition | Count | Items |
|---|--:|---|
| accepted | 5 | 201, 203, 207, 208, 210 |
| noted | 4 | 206, 212, 213, 214 |
| rejected | 1 | 211 |
| refereed | 1 | 218 |
| unmet | 1 | 202 |
| declined | 2 | 204, 209 |
| **Total objections** | **14** | |

**The one `unmet` and its ground:** 202, the human gate, on brief §4 item 2 (`DR-66`, rulings L1316, a ruling about this city), with
P2 L248's ruled reading of the early deaths behind the ban (`DR-148` item 3; `DEC-1201`). Reported as a count with its ground, never
as a measure of the place. Both refusals of the Lover's and the Mentor's wants are `declined`: they rest on the pass's own coinage and
national canon, and nobody here would defend them because nobody has noticed.

---

## HANDED FORWARD

| # | Target | Row handed forward |
|--:|---|---|
| 201 | **R4** | Merge PF-201 to PF-208 against R2 and R3; check whether R2/R3's files (Phases 5–10) supply the blessing mechanism the King faculty found absent in R1 (214), a robot pair (203), or an Elder's day |
| 202 | **R4** | The Neighbor's T3 coverage at P4 (row 201, "fellow residents") does not fit `00f` L590–591; the highway neighbor is the castable Neighbor (Q-203) |
| 203 | **R4** | The late Lover-faculty comparison with Phase 6 row 136, which R1 could not open (REQ-201) |
| 204 | **Step 9** | Erratum 11's reach to P2 L204, L308; P3 L183, L256; spine L231 (PF-207), if Phase 5 Q-11 adopts the two-ends reading |
| 205 | **Step 9** | Spine row 21 (3)'s "its own methods" narrowed to the inherited methods (207; Q-204) |
| 206 | **Terminal check** | Whether PF-201's shape (privacy as a warmth cost) recurs elsewhere is a comparison, run only at the terminal check; nothing compared in-run |

---

## Questions for the developer (Q), reserved findings (RF), requests (REQ)

- **Q-201 · Casting the Child at Kunlun.** The datasheet flags it (DS L24–27). *Recommended, PROVISIONAL:* record the literal Child as
  uncastable (a result), and cast the position's stance as the robot made here in her first days, as P3/P4 already tag it,
  provisional on frame AS-5; voice a human child only as an outsider archetype.
- **Q-202 · Is the human gate `unmet` or `declined`?** `DR-66` is a ruling about this city, and `DR-148` item 3 ties the ban to its
  own early dead. *Recommended, PROVISIONAL:* `unmet`, on those two ruled lines; `declined` only if the ban is read as national canon
  alone.
- **Q-203 · Which Neighbor does the ledger count?** *Recommended, PROVISIONAL:* the highway neighbor (`00f` L590–591); P4's "fellow
  residents" reading is a casting slip, to be corrected in the ledger's P4 cell only if the developer agrees.
- **Q-204 · Spine row 21 (3), "its authority on its own methods rests on documents".** *Recommended, PROVISIONAL:* read it as the
  inherited station methods only; practices begun with the city may rest on living founders, conditional on frame RF-4.
- **RF-201 · Living authority over the city's own practices** (PF-205). Would decide: whether the founding generation, if resident,
  is the authority on the made night and the crossing. Not adopted; histories wait (`DR-16`).
- **RF-202 · The clock-keeper's power.** Would decide: whether whoever keeps the clock, and so sets when warmth is spent, is checked.
  Not adopted; Phase 7 and the DCI.
- **REQ-201 · Phase 6 row 136.** The brief allows opening it "at that line" but gives no path or line, and listing is barred. Supply
  both to R4 for the late Lover-faculty comparison.
- **REQ-202 · The `00f` pin.** Its hash line (L3) is outside this list's spans; re-verify it at the orchestrator and record the result
  for R4.
- **REQ-203 · Process departure, for the orchestrator's record:** one shell call piped `sed -n` through `cut` (reading log). Admitted
  lines only; no effect on any field.

---

*Note on the PROOF blocks below:* entry 9's middle line carries an origin-nation name, so its block is placed first, with the EXEMPT
line after it; the other blocks follow in list order, so that nothing follows the final QUOTE line.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-333
LINES: 333
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 59 | **Guard on rows 50 and 58.** The early collaboration touches no census row: Australia's Notable row and the Sinian Federation's Primary row are rows of robots at the height, placed by heritage and by `DR-85`; no listed line ties either row to the node period, and the Register names founders alone. A row in either stock's country carries no weight from the node period (am. row 190; Q-10). Whether `DR-85`'s joint agreement and `DR-147`'s collaboration are one arrangement is asked, not assumed (Q-11) | rulings L1527, L2100; am. row 190 | C-guard, A-Q6, C-Q201 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: Barred by settled protective policy: altitude and cold together would kill a human; kept out "the way people keep each other out of a minefield", not as a closed club keeps people out (physiology L379; DS L25; am. row 124).
EXEMPT: positional line carries a name the brief forbids; not reproduced elsewhere.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md
LRANGE: FULL
LINES: 30
L1: # Kunlun — Datasheet · Step 8 (The Review Panel)
LMID: | D — Faculties (Moore & Gillette) | King, Warrior, Magician, Lover + 8 shadow poles | Selective — the Lover faculty's question is the one no other gate asks |
LLAST: that's Step 8's own content, and does not exist until every phase has closed.
QUOTE: Flagged, not resolved.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md
LRANGE: FULL
LINES: 302
L1: # Review Panel — Full Text Quick Reference (Step 8 / Gate 10)
LMID: manifesting."* **Applied: never ask whether a district has a shadow. Ask how this district's shadow manifests.**
LLAST:   prone to softening, since both are written to be unwelcome; check periodically that they still bite.
QUOTE: A location that makes one of the six impossible has a real, usually unnoticed hole.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2978-3005
LINES: 28
L1: # Step 8 — The Review Panel
LMID: 
LLAST: 
QUOTE: **If yes, it is `unmet`, and the refusal is written as characterization rather than as a gap to close.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md
LRANGE: 1-2,4-85,87-834
LINES: 832
L1: > # ⚠ ULM COPY — **the original is authoritative and is UNCHANGED.**
LMID: - **Mama's Boy** — chasing an idealized thing through endless substitutes, *"never satisfied with a mortal
LLAST:   now.)*
QUOTE: **Record it as a result rather than substituting a different neighbor.**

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
QUOTE: **The place rewards stillness in everything except its residents.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-578
LINES: 578
L1: # Kunlun — ULM Step 0: the frame
LMID: - every **capability and hazard** finding: altitude does not bind a robot's body (no respiratory system, physiology L9),
LLAST: population field) against contract L46, L283, L286; DS L22 (repository scope) against Repo_Scope L5–18, L23.
QUOTE: The real station's operator is a coordinate only (`DR-19`, rulings L552).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md
LRANGE: 1-397
LINES: 397
L1: # Kunlun — ULM Step 4, Phase 3: surface and texture
LMID: 
LLAST: | 181 | **After the run** | Reconcile against the withheld megasheet file, unless that is done at Step 5 (Q-3). Settle DS L16's −68 °C and DS L18–21's standings, and DS L23's data period (to 2005–2025). The concept-art folder stays empty unless the developer adds images (Q-2) | rows 5, 41, 44–48, 50 | A, B214, C364 |
QUOTE: **Warmth marks rest, and cold marks duty.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md
LRANGE: 1-414
LINES: 414
L1: # Kunlun — ULM Step 4, Phase 4: ordinary life
LMID: | 89 | **Warmth is a place, and the warm rest room is the commons** (candidate). Outside, every monthly mean is below −34 °C; warmth exists only where it is built and paid for, from one supply (spine rows 7–8; Step 3 row 5; Phase 3 row 89). So the shared spaces of ordinary life are the warm ones, where residents rest and charge side by side; the outdoors is a corridor between warm rooms. **Entered:** warm, lit, dry, static at the door handle (Step 3 row 49) | Phase 3 rows 89, 115; Step 3 rows 5, 49, 268 | candidate | A68 · B168, B187 · C288 |
LLAST: | 209 | **After the run** | Datasheet Phase_4 corrections (rows 64–65, 67, 72–73; Q-8); the robot sheet's long-life-tier and ancestry source (row 52; Q-4); README L70–71's wording against rel. sheet L40 (row 55); §22 L2318 and L2283 (row 75); am. row 177 against 09 L50 (row 160; Q-7) | rows 52, 55, 64–65, 67, 72–73, 75, 160 | A165 · B245 |
QUOTE: (1) The hour of safest rest for the many is (2) the hour of least rescue for the one, (3) and nothing in the rhythm marks her absence until morning.
