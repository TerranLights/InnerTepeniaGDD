# T8 Round 1 — Kunlun ULM Step 8, sub-unit R1 — reader A

## 0 · Reading log
- (started) list file `.t8_required_08_Step8_R1.txt` read with Read: 11 lines, 11 entries; agrees with brief §0.3.
- Entry 1 `Datasheets/Step_8.md` FULL, read whole (wc -l 30). line 1 "# Kunlun — Datasheet · Step 8"; line 15 "| D — Faculties (Moore & Gillette)"; line 30 "that's Step 8's own content, and does not exist". OPENED.
- Entry 2 `Review_Panel_Full_Text_Quick_Reference.md` FULL (wc -l 302; Read showed a phantom 303; sed 303p empty). line 1 "# Review Panel — Full Text Quick Reference"; line 151 "**Applied: never ask whether a district has a shadow."; line 302 "  prone to softening, since both are written". OPENED.
- Entry 3 `00_RUNBOOK.md` 2978-3005 (28 lines), one Read. line 2978 "# Step 8 — The Review Panel"; line 2991 (blank, mid, checked with sed); line 3005 (blank). OPENED.
- Entry 4 `00f_Review_Panel.md` spans 1-2, 4-85, 87-834 (2+82+748 = 832 lines), three Reads. line 1 "> # ⚠ ULM COPY"; mid = set position 416 = file line 418 "- **Mama's Boy** — chasing an idealized"; line 834 "  now.)*". Pin line (L3) is outside the admitted set: pin not re-verifiable by this reader. OPENED.
- Entry 5 `00.2_Position_Coverage_Ledger.md` FULL (wc -l 20). line 1 "# Kunlun — Position-Coverage Ledger (T3)"; line 10 "| The Child | | r113, r103 (prov.)"; line 20 "**Status:** updated at each phase close". OPENED.
- Entry 6 `07_QA_Gates.md` 106-138 (33 lines), one Read. line 106 "## Errata"; line 122 "| 9 | 3 | P3 L345 (row 152)"; line 138 "*Not an erratum: Gate 1's FAIL". OPENED.
- Entry 7 `02_Spine.md` spans 1-23, 89, 95-500 (23+1+406 = 430 lines), three Reads. line 1 "# Kunlun — ULM Step 2: the spine"; mid = set position 215 = file line 285 "  thing that can be cut without anything breaking"; line 500 (blank). OPENED.
- Entry 8 `00_Frame.md` 1-578, one Read (allow_large; one call). line 1 "# Kunlun — ULM Step 0: the frame"; line 289 (first logged wrongly as "  but cold does…", which is line 290; corrected by sed to "- every **capability and hazard** finding"); line 578 "population field) against contract L46". OPENED.
- Entry 9 `04_Phase_02_Composition_and_Arrival.md` 1-333, read in two consecutive Reads (1-170, 171-333; one Read exceeded the size cap; no line skipped, none outside). line 1 "# Kunlun — ULM Step 4, Phase 2"; line 167 "| 59 | **Guard on rows 50 and 58.**"; line 333 "| 126 | **After the run** |". OPENED.
- Entry 10 `04_Phase_03_Surface_and_Texture.md` 1-397, two consecutive Reads (1-200, 201-397; size cap). line 1 "# Kunlun — ULM Step 4, Phase 3"; line 199 (blank; to confirm with sed); line 397 "| 181 | **After the run** | Reconcile against". OPENED.
- Entry 11 `04_Phase_04_Ordinary_Life.md` 1-414, two consecutive Reads (1-200, 201-414; size cap). line 1 "# Kunlun — ULM Step 4, Phase 4"; line 207 "| 89 | **Warmth is a place, and the warm rest room"; line 414 "| 209 | **After the run** | Datasheet Phase_4". OPENED.
- Positional check by `sed -n` on each listed file inside its admitted range: runbook 2991 and 3005 blank (confirmed); 00f 418 and 834 confirmed; spine 285 confirmed, 500 blank; **frame middle line corrected: 289 is "- every **capability and hazard** finding", not the line I first logged (that was 290)**; P2 167 and 333 confirmed; P3 199 blank (confirmed), 397 confirmed; P4 207 and 414 confirmed; QA 122 and 138 confirmed; ledger 10 and 20 confirmed; datasheet 15 and 30 confirmed.
- Off-list openings: none. Phase 6 row 136 (brief §3) was NOT opened: neither the brief nor the list gives its path, and no folder was listed or searched to find it (REQ-1). The ledger's Phase 6 cell is used instead.
- Process notes: the graph hook was disregarded under `DR-145` item 2, with `DR-6`. Commands run: `wc -l` and `sed -n 'Np'` only, inside admitted ranges (in two positional-check calls, the `sed -n` output for long table lines was piped through `cut` to shorten the display; recorded here as a departure from "no pipe"; nothing from it is used beyond the positional check, and every PROOF line was copied from the Read output, not from that display). No web search. The brief and the list agree on all 11 entries.

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_8.md` | FULL, 1–30 | ✅ OPENED first (DRAFT, Tier U; citation-only) |
| 2 | `Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md` | FULL, 1–302 | ✅ OPENED second; validated (SV-1 to SV-14) |
| 3 | `00_RUNBOOK.md` | 2978–3005 | ✅ OPENED, one Read |
| 4 | `Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | ✅ OPENED, one Read per span. The pin (L3) lies outside the admitted set, so this reader could not re-verify it; the orchestrator's re-verification is relied on (REQ-2) |
| 5 | `…/Kunlun/00.2_Position_Coverage_Ledger.md` | FULL, 1–20 | ✅ OPENED |
| 6 | `…/Kunlun/07_QA_Gates.md` | 106–138 | ✅ OPENED (errata 1–23, read as facts) |
| 7 | `…/Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED, one Read per span |
| 8 | `…/Kunlun/00_Frame.md` | 1–578 | ✅ OPENED |
| 9 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED (two contiguous Reads, size cap) |
| 10 | `…/Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED (two contiguous Reads) |
| 11 | `…/Kunlun/04_Phase_04_Ordinary_Life.md` | 1–414 | ✅ OPENED (two contiguous Reads) |

**Not opened:** Phase 6 row 136 (no path; REQ-1); Step 5 (not on the list, so its standout is not read: see "The standout"); the city's culture, robot-culture, personality, megasheet and vision files; other cities' files; the differentiation table; the symbol files; `Test_Runs/`; the memory folder; the graph output. Lines in listed files that name other locations (the method file's archived districts, the pass files' origin rows) were read as method or national canon only; nothing about another location is carried here.

**Errata applied as facts** (QA L106–138; the runbook's Step 8, L2983), as they touch R1's files: 5 (Hwy 37's dark-season closure is canon; length and closer unwritten), 6 (`DR-147`: §22's figures govern; the spine's 0.0% / 69.8% are superseded; frame G0-10 answered), 7 (about 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every day shares; upkeep is never the largest sector), 9 (the night falls "at the hour, or hours, its agreement sets"), 10 (the free share is not free time), 11 (one road, Hwy 37, reaching the city from both ends; the founding launch came through the one neighbor), 12 (the dark's closed company holds through a closure of unwritten length), 14 (no kitchen; siligel shipped, provisional, taken with no meal), 20–21 (the denial clauses struck; the lead stands on the joint agreement alone). The panel below reads every affected line in its corrected form.

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands on 2026-12-02; only the lines used)

Every source the sheet cites for the lines used is on this list (entries 3 and 4), so no file was opened off the list.

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| SV-1 | L4: the source is 834 lines | `00f`, `wc -l` | **MATCHES** (834) |
| SV-2 | L18–46: Panel A, six positions (notices, blind to, asks) | `00f` L149–200 (sheet names the file, no lines) | **MATCHES** (condensed) |
| SV-3 | L63–70: Panel C's two standing questions | `00f` L232–237 | **MATCHES** |
| SV-4 | L96–115: Panel D's four questions and eight shadow questions | `00f` L308–349 | **MATCHES** (condensed) |
| SV-5 | L135–144: Panel E's review questions | `00f` L392–446 | **MATCHES** (condensed) |
| SV-6 | L146–163: §4d's three disciplines, "verbatim, `00f` L506–L521" | `00f` L506–521 | **MATCHES** verbatim |
| SV-7 | L172–184: the casting table, headed "Cast as (example)" | `00f` L578: "Cast for a sub-location of a large settlement as" | **DIFFERS** (the sheet drops the scope qualifier; the examples are written for a sub-location, which matters here because R1 casts a whole city with no sub-locations) (Q-5) |
| SV-8 | L204–217: Rule 3, peer-free form; "whether … `unmet` or `declined` … `00f` L744–753"; "`00f` L638 itself still carries the district form" | runbook L2989–2999, L3001–3004; `00f` L638, L744–753 | **MATCHES** at every cited line |
| SV-9 | L231–236: Step 8's rules since 2026-11-04 (errata as facts; an `unmet` names a ground line; national canon alone is `declined`) | runbook L2983, L2999 | **MATCHES** |
| SV-10 | L238–252: the output block, "the location would not provide this" | `00f` L684–699 ("the district would not provide this", L691) | **DIFFERS** in one word (generalized from district to location); substance unchanged |
| SV-11 | L254–270: the six dispositions; "`00f` L747–L750 keeps the sibling wording" | `00f` L674–677, L744–755 | **MATCHES** |
| SV-12 | L272–289: two passages, "verbatim, `00f` L757–L764 and L779–L783" | `00f` L757–764, L779–783 | **MATCHES** verbatim |
| SV-13 | L291–302: §9 known limits | `00f` L806–827 | **MATCHES** (condensed); the sheet omits "if neither ever appears the panel is being run wrong" (`00f` L821–822), a condensation |
| SV-14 | L1: "(Step 8 / Gate 10)" | runbook L2978 (Step 8); `00f` L30 ("this panel is **Step 7** of that procedure") | The sheet **MATCHES** the runbook; **the method file's own L30 is stale against the runbook** (it names Step 7). The runbook governs (Q-4) |

### Where the datasheet (entry 1) differs from a live source (the live source governs; nothing corrected)

| # | DS line | Live source | Result |
|--:|---|---|---|
| DD-1 | L3–4: the shared pointer note sits inside the sentence "Full operative text … is pasted in full at" | the pointer convention puts it at a file's end | A formatting defect only; no fact changed |
| DD-2 | L8–16: the panel index | sheet L18–144; `00f` §2–§4c | **MATCHES** |
| DD-3 | L18–20: six dispositions; `unmet` "location knowingly protects this", `declined` "never count as self-knowledge" | `00f` L744–755; runbook L2985, L2999 | **MATCHES** in substance; the DS omits L2999's ground-line rule for `unmet`, which this run applies |
| DD-4 | L22: placement after Gates 0–9, before the standout | `00f` L663–664 | **MATCHES** |
| DD-5 | L24–27: the Child needs special handling; "founding population is 100% robot"; human presence forbidden "by protective policy, not civic rule" | frame L273 (typicality 1), AS-3 (L511–515); P2 rows 57–58 (L165–166) | **MATCHES** for the founders and the height; the node-period humans came **before** the founding and are not founders (P2 row 58; `DR-148` item 3), so "100% robot" holds of the founding population as the Register names it. "Not civic rule": the ban's legal form waits for the DCI (frame AS-3) |
| DD-6 | L29–30: the objections do not exist until every phase has closed | ledger L20 (Phase 10 closed 2026-12-02) | **MATCHES** the live state |

---

## The panel

*Casting is by role from the place's own lines; no person is named. Every objection is in the position's own voice, then decided. Line
numbers are this file's admitted lines: "spine", "frame", "P2", "P3", "P4" are entries 7–11; "QA" is entry 6.*

### Panel A — the six Flat Archetypes

**The Child.** **Literal casting fails, and that is a result:** "a resident's kid, too young to work" cannot be cast. No human child is
present (frame L273; P2 row 57, L165); a robot comes online with personality, build and language set at fabrication (frame AS-10,
L540–543); maker and made does not hold as parenthood, and the human-keyed childcare term is zero (P4 row 196, L396; P4 row 132, L278).
**Cast instead, PROVISIONALLY (frame AS-5, L519–521):** a robot newly made here, in her first weeks, who came online in warmth after a
real waiting period and has not yet learned the crossing (P3 row 113, L265; P4 row 132, L278). If AS-5 falls, the Child cannot be cast at
all (Q-1).

| # | Objection, in her voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 1 | "What am I not allowed to do here? Nothing. Nobody forbids me to stand still outside, or to go out alone. The cold doesn't say no; it just takes, and nobody can see how close I am to the end of what I've got, me included, because I don't know my number yet. What happens if I do it anyway? You say someone fetches the overdue. At the hour everyone's resting, nobody's passing." | doubt | spine row 12 (L139); P4 rows 91–92 (L209–210), 107 (L230), 146 (L302); P3 row 113 (L265) | **refereed** with item 10 (the Mentor): see the settlement below |
| 2 | "Is there anywhere to play? Outside costs me to stand in, and inside is where everyone rests." | addition | P4 rows 117–118 (L254–255); P3 row 115 (L277) | **noted:** games wait for the cultural synthesis (`DR-140` item 2; P4 L248–250). Recorded as what she would want there; the structural fact she touches (free time gathers where warmth is, P4 row 118) is already written |

*What the Child absorbs without being taught:* the city's clock, because she comes online inside it (P2 row 68, L185). *Not guilty* of
any omission there.

**The Lover (position).** Cast as two resident robots who want a life together. National canon gives robot pairs (sex as the highest form
of trust; kinship by shared experience, frame AS-10, L540–543); no Kunlun line writes a pair, and the ledger's Lover row is blank in
every phase (ledger L11).

| # | Objection, in their voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 3 | "Every line about a partner here is about a human who can't come. Nobody wrote whether two of us get a room. The warm room is a commons; we rest where everyone rests, at the city's hour. Outside, standing still together is a cost we each pay alone. Where do we go?" | addition | P4 rows 89–90 (L207–208), 116 (L244), 118 (L255); P3 rows 115 (L277), 145–146 (L331–332); spine row 12 (L139) | **declined.** Peer-free test: a private warm room for every pair could be true anywhere, and it would replace something specific to this place: warmth as one supply, spent once for many (P4 row 90; P3 row 145). No admitted line shows the place knowingly holding the commons (P3 row 115 and P4 row 89 are the pass's own candidates; physiology L484–491 is national), so it is not `unmet`. **Written as characterization (PF-1):** the city has no concept of private warmth; two who want to be alone together are alone only where the city rests together, or they pay for the room in warmth. Conditional: fails if warmth is nearly free at the margin (P3 row 146's own failure condition) |
| 4 | "And if one of us loved a human, there is no room in the whole city we could share with her. Not one." | addition | P2 rows 90, 92 (L248, L250); P4 row 116 (L244); frame RF-11 (L426–432) | **unmet.** Satisfying it would replace the absolute, site-grounded human gate (P2 row 107, L284–296) with a mixed city's ordinary life. **Ground line, a ruling, not the pass's coinage:** `DR-148` item 3 / `DEC-1201` as P2 L248 carries it: "The early deaths are the experience behind the ban; it stays a safety measure, never a memorial or a punishment; its legal form waits for the DCI". The place holds the ban knowingly, with its own dead under it (physiology L379, "by settled protective policy", frame G0-10, L322). The bond is lived outside the city (Step 1 RF-3 via P4 row 116) |

**The Parent.** **Cannot be cast:** no dependent who cannot yet fend for herself is written; no rotation, so no worker on a term with a
dependent (P2 row 65, L182); maker and made is not parenthood (P4 row 196, L396). Recorded as a result. **Voiced as an outsider archetype
(`DR-145` item 6):** a parent elsewhere in the Federation whose household's robot went to work at the dome. Data about this place only.

| # | Objection, in her voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 5 | "Who has her when she runs low out there at the hour everyone's charging? You've written that the overdue are fetched, and in the same breath that the hour of safest rest is the hour nobody's passing. Who goes?" | doubt | P4 rows 107 (L230), 146–147 (L302–303); P3 row 146 (L332) | **noted:** who fetches, and any pairing or check-in form, is Phase 7's and the law waits for the DCI (P4 row 205, L410). The objection converges with the pass's own held inference (P4 row 146) from outside the city; it strengthens that row without changing its standing |

**The Ruler.** Cast as the quartermaster of the store and the reserve: a role the pass names only as a question ("who reads the store,
allocates warmth, charge and the reserve", P4 row 205, L410).

| # | Objection, in his voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 6 | "A hundred and forty-eight thousand bodies must charge warm every rest, through a dark the road is shut for, and no line says where the warmth comes from, who pays for it, or who says the store is too low. You've written the gauge falling and not the hand on it. And half the astronomy is booked as national need on a provisional ruling about a tentative focus. Who withdraws it, and what happens to those keepers if they do?" | addition | spine rows 44 (L325), 47 (L328), 56 (L412); P3 rows 136, 140–142 (L312, L326–328); P4 rows 100 (L223), 161 (L325), 175 (L348); QA erratum 5 (L118) | **noted:** the supply's source is research and the parent's scale (spine row 56; P4 REQ-1); who allocates and who orders the mandate are Phase 7 forms; government waits for the DCI (`DR-137` item 11). The gap is the pass's own, already named (spine L325: "The cost quadrant has a hole where its payer should be.") |
| 7 | "Your spine still hands forward 'the city that ranks first the work nobody above it asks for'. Section 22 asks for half of it." | inconsistency | spine L466 (row 13's handed line); spine row 13 (L151); P4 row 182 (L367: narrowed); QA erratum 6 (L119: pointers beside spine L151, L157 … L465, L487, **not L466**) | **accepted** as a wording finding (PF-7): L466 restates row 13's superseded divergence and carries no erratum pointer. Corrected reading for the panel: *the city ranks first work only half of which anything above it asks for* (§22 via P4 row 161, L325). To R4 and Step 9 (Q-3) |

**The Elder.** **The decline half cannot be cast:** robots have no senescence and die only in incidents, so nobody here ages out and the
arrival layer does not thin by age (P2 row 74, L192–202; frame RF-4, L401–406). *What the place does with people it can no longer use:*
the question has no age-shaped object here. **The memory half is cast on a reserved finding:** a robot of the founding generation, if
still resident (frame RF-4; P4 row 134, L280).

| # | Objection, in her voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 8 | "You write that this city's authority on its own methods rests on documents, not on elders. I was there when those documents were made to work. If I'm still here, the seam you say only the record can show is one I can point to." | inconsistency | spine row 21 (L178: "its authority on its own methods rests on documents, not on elders") against spine row 14 (3) (L152) and frame RF-4 (L401–406) | **noted:** both stand on different objects (the inherited record lies outside living memory; the relearning may lie inside it), and the Elder's standpoint rests on reserved RF-4; histories wait (`DR-16`). Reserved (RF-1) |
| 9 | "And under the place we came to lie the humans who joined us in the very first days and died here. You hold them. You write 'reserved'." | addition | P2 rows 58 (L166), 91 (L249); P3 rows 70 (L182), 129 (L298) | **noted:** death and the early humans' apparatus wait for the DCI (`DR-149`); what she would want there (a way to keep them) is sent on to that stage |

**The Mentor.** Cast as a keeper who forms newcomers and made-here robots beside her at the work ("Mentor/mentee bonds are a genuine,
culturally real robot institution", physiology L418 via P4 row 125, L262; the form a candidate).

| # | Objection, in her voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 10 | "I can teach her the crossing: keep moving, turn back early, choose the glove for the job. I can't teach her the number. Her turn-back point is her own reserve and nobody can see it, mine included. You wrote it as 'unspoken'. Unspoken is my whole trade." | doubt | P4 rows 92 (L210), 125 (L262); spine row 12 (L139) | **refereed** with item 1 (settlement below) |
| 11 | "And the one made for the relay who doesn't take to it, or anyone who can't learn the work: what becomes of her? Free on your books, placed nowhere." | addition | P4 rows 114 (L242), 133 (L279), 148 (L304), 191 (e) (L376); spine row 19 (L157); P2 row 111 (a) as erratum 10 corrects it (L123) | **declined.** Peer-free test: a placement scheme could be true anywhere and would replace something specific (a free tier that is wholly sector-allocated, so a resident outside it is free on the books and placeless in the city). No admitted line shows anyone here holding that refusal: on admitted lines "the matter is unspeakable" (spine L157). **Characterization (PF-5):** the city has no concept of a resident outside the work, and what it does to a life is quiet: nothing stops her and nothing places her. Phase 7's question (who places her) stays open |

**Refereed: the Child (1) against the Mentor (10).** The Child is right that nothing is forbidden and that she learns her limit by her
own body; she overreaches in hearing "nothing forbidden" as "nothing taught" (P4 row 125 writes formation at the work). The Mentor is
right that the crossing's habits pass from keeper to newcomer; she overreaches in thinking teaching can close the gap, because the reserve
is private by physics (cold file via P4 row 92) and by the spine's own shadow (CF-3, L286–290). **Settlement (PF-2):** *the crossing is
taught; the limit is learned alone.* What passes from keeper to newcomer is the habit (move, turn back early, choose the glove), never the
number. Candidate, on P4 row 125's candidate standing.

### The Passer-Through

Cast as a robot traveler on Hwy 37 in the light months, in at one end of the road and out the other in a single day (the road reaches the
city from both ends, erratum 11, L124; closed through the deep polar night, erratum 5, L118). No human can be cast (P2 row 72, L189).

| # | Objection, in her voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 12 | "I came in at noon under a sun that never set, and an hour later the whole place went quiet as if someone had turned it off. Nobody asked me anything. I needed a warm charge before the road; your warm places are infrastructure, not hospitality. Was I let in?" | addition | P3 rows 103–110 (L255–262); P4 rows 84 (L202), 89 (L207), 131 (L277); P2 row 72 (L189) | **noted:** visitors and what a passing robot may use are Phase 5's (P2 row 118, L325); to R4 |

*What she saw* is under "The Passer-Through's result".

### The Neighbor From Across the Line

**Cast** as an engineer of the one neighbor on the highway, the place the founding launch came from, who co-staffed the airport outpost
(spine row 20, L177; P2 row 62, L179). Relation only: what flows, in which direction.

**A second casting fails, and that is a result:** a Neighbor **from the subnet's coast** cannot be voiced. No road reaches it, and no
contact, trade or grievance is written to speak from (spine row 29, L228; CF-8, L310–312). This confirms spine row 29 from outside
(PF-6). "Record it as a result rather than substituting a different neighbor" (`00f` L763).

| # | Objection, in his voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 13 | "We were your way in. You send contact up, records out, chambers out along the road. What comes back our way, and what do you take from us? Your lines say only that we launched you." | addition | spine rows 32 (L231), 44 (L325); P2 rows 62 (L179), 75 (L204–207) | **noted:** what moves on Hwy 37, and how much, is unwritten (contract REQ-12); Phase 5's |
| 14 | "Our stock launched you. Whatever you call your culture, it came up our road." | doubt | P2 rows 51 (L159), 52 (L160), 77 (L221), 78 (L222) | **rejected.** The Neighbor is biased by design (Rule 2), and the claim fails on the city's own lines: the launching stock is 3 of 24 origin rows; only it reached the city by way of that neighbor's early community; no row is a majority, so the culture has to be the city's own (P2 rows 77–78; spine row 33, L244). The relation stands (the launch); the claim to the culture does not |

### The Lover faculty's question: *is this place alive, and could anyone love it?*

| # | Objection, in the faculty's voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|
| 15 | "Everything beautiful here costs warmth. You wrote the sky as a debt paid from her own reserve, and the dream as the one free escape. The only pleasure that costs nothing happens asleep. Where is the pleasure a robot takes awake, for nothing?" | addition | P4 rows 119 (L256), 120 (L257), 122 (L259); P3 rows 110 (L262), 155 (L348) | **noted:** waking pleasures (robot coffee, glitch-coolant, games, music, the drinking scene) wait for the cultural synthesis (`DR-140` item 2; P4 row 122). The structural fact stands as the pass writes it: the place's most beautiful thing is the one leisure that costs most to take (P4 L257) |

### Selective panels pulled in

| # | Position | Objection, in voice | Kind | Rests on | Disposition |
|--:|---|---|---|---|---|
| 16 | **The King faculty** (*does this place bless anyone?*) | "Who is seen here? The upkeep's named trades are visible and the warmth under them isn't; recognized tenure and the log are only comparables. Nobody here is honored for anything, on your lines." | addition | P4 rows 106 (L229, as erratum 7 corrects its first sentence), 125–126 (L262–263); P4 L97 (Step 3 Q-28) | **noted:** what the city values and honors is Phase 6's; recognized forms stay candidates (Step 3 Q-28). No blessing mechanism is written in R1's files |
| 17 | **The Hero (Panel E)** (*what limitation does this place refuse to acknowledge, and what will call it to account?*) | "It cannot warm itself. Its self-sufficiency is bounded, its supplier unwritten, and 'under-reporting is the expected shadow'. What calls it to account is a date anyone could read: late August, the coldest month, the leanest store, the end of the dark." | doubt | spine rows 15 (L153), 56 (L412); P3 rows 130 (L306), 132 (L308), 142 (L328); P4 row 100 (L223) | **accepted** as strengthening (PF-4): the panel names the supply as the limitation and the late-dark store as its accounting date. The maturity test's second half (getting the help needed) lands on the closed road: help in the dark comes overland on a closed road or not at all (P4 row 153, L309) |
| 18 | **The Addicted Lover (Panel D)**, the charge most suited to the place's reputation | "Your keepers are lost in a record that can't be recovered. A night not observed is gone, so every stop feels like a loss." | doubt | P4 row 111 (L239); spine row 17 (L155) | **noted:** verdict *partially guilty, on the keepers only*, at the pass's own standing (candidate; the overwork connection is flagged, not ruled, physiology L344–348 via P4 row 111). Waits on that ruling (P4 Q-11). Not the city's operating system |
| 19 | **The aggressive shadow (Panel C)** (*who holds power nobody is checking?*) | "Whoever keeps the clock sets when the charging places are warm. That is power over every body in the city, and no line says who holds it or who checks it." | addition | P3 row 146 (L332); P4 rows 83 (L201), 205 (L410); spine row 47 (L328) | **noted:** Phase 7's form; law waits for the DCI. **Conditional:** guilty if a later phase writes one unchecked hand on the clock; not guilty while the clock is "an agreement" (spine row 10) |

---

## The Passer-Through's result

**PASS.** In one day in the light months she sees a face, not the shadow. **Seen at canon standing:** robots only, coated, all walking,
nobody standing about (P3 row 108, L260; P4 row 91, L209); a cold street that does not steam (no breath, physiology L9 via P3 L260); a
flat plane that is the town (P3 row 104, L256; comparable, verified); the city going quiet at the clock's hour in full sun (P4 row 84,
L202, read with erratum 9). **Seen at candidate standing:** a skyline made by the city's instruments at a stand-off (P3 row 105, L257).
**Not seen:** that stillness is paid privately, that the keepers' prestige rooms are the coldest, that a resident outside every sector is
placed nowhere, that the comfort spends the sky. The shadow stays under the surface. **One caution:** without the candidate skyline, the
function is not legible in the light months ("nothing in the day would tell her she was in an observatory city", P4 row 80, L187); the
face would still be legible, but as a cold, breathless, walking town, not as an observatory.

---

## Silences, acquittals and refereed conflicts

**Uncastable positions (results, not substituted):** the Child in its literal form (item 1's preamble); the Parent (item 5's preamble);
the Elder's decline half (items 8–9 preamble); the Neighbor from the subnet's coast (PF-6). *Each confirms a pass finding from outside:*
no human children (P4 row 132); no dependents or rotation (P2 row 65); no senescence (P2 row 74); membership without a road (spine row 29).

**Acquittals (Rule 0):**
- **The Tyrant** (*what does this place attack because it is new?*): **not guilty.** The newcomer keeping the wrong hour is neither
  forbidden nor punished (P2 row 68, L185; P4 row 115, L243). *Would become guilty if* a later phase writes the off-hour newcomer as
  sanctioned.
- **The Masochist** (*where does this place absorb harm and call it virtue?*): **not guilty, on the word "virtue".** The keepers' cold and
  the still watcher's cost read as "the job" and as "her own choice" (P3 row 153, L346; spine row 12), unnoticed rather than praised.
  *Would become guilty if* a later phase writes endurance of the cold as a mark of worth.
- **The Denying "Innocent" One** (*what does it refuse to know?*): **not guilty on the store.** The spine predicted under-reporting of
  the dependency (spine row 56), but the store's level is "a gauge anyone could read" (P4 row 100, L223; P3 row 142). *Would become guilty
  if* whoever reads the store keeps its level from residents (Phase 7).
- **The Detached Manipulator** (*who withholds what people need?*): **not guilty.** The one thing withheld, a robot's nearness to her
  limit, is withheld by physics, not by anyone (P4 row 92). Conditional as above.

**Life Arcs (Panel B), recorded:**
- **The Maiden:** *yes, trivially, in the light months* (the road is open and the pull writes no refusal, P2 row 64, L181); *no, in the
  dark* (the road is shut, erratum 5). The easy yes and the seasonal no characterize together.
- **The Hero arc** (*what counts as proving yourself, and who decides?*): **silence.** No test, qualification or recognition is written;
  the only test the place sets is the private reserve, and nobody sees the result. A silence that agrees with the King faculty (item 16).
- **The Crone** (*a dignified way to stop?*): **silence**, converging with item 11 (no written place outside the work). Counted once.
- **The Mage** (*anything worth a life?*): **yes, readily:** the unbroken record (spine rows 17, 55), shading into item 18's shadow.
- **The passive shadow** (*where can someone hide?*): **guilty on a redirected charge:** not by hiding but by the books; a resident
  outside every sector is free on paper and placed nowhere (P4 row 191 (e)). Same object as item 11; counted once.
- **The Weakling** (*authority on paper, nobody exercising it*): **silence of a stronger kind:** no authority is written even on paper
  for anything the city keeps (spine row 47, L328). Waits for the DCI; folded into item 19.

**Refereed conflicts:** Child (1) against Mentor (10), settled as PF-2 above. No other conflict between positions arose.

---

## The four-corner check

**Directions:** transmission (Child, Mentor: a genuine conflict, refereed, not a collapse); privacy and bonds (Lover); survivability of the
incapacitated (Parent, outsider); supply and authority (Ruler, Hero, aggressive shadow); memory (Elder); relation (Neighbor, Passer-
Through); aliveness and blessing (Lover faculty, King faculty).

**One objection wearing three hats, counted once:** the placeless resident (Mentor 11, the Crone's silence, the passive shadow). Recorded
honestly as one objection.

**Convergence from opposed corners, the strongest signal:** warmth's price recurs in five positions on five different objects: privacy
(Lover 3), rescue at the hour of rest (Parent 5), the supply's source (Ruler 6), waking pleasure (Lover faculty 15), and the place's
limitation (Hero 17). **The Lover (oriented to one person, blind to the collective) and the Ruler (oriented to the whole, blind to private
life) share nothing and land on the same property.** That is evidence the warmth axis is real, not a collapse of the panel to one lens:
each objection names a different object, and none could be answered by answering another. **The shadow positions still bite** (one
partial guilty, one redirected guilty, one conditional) and do not turn the place into pathology (stop-rule not triggered, `00f`
L516–521).

---

## Panel-derived findings, PROPOSED

| # | Finding | Tag | Standing |
|--:|---|---|---|
| PF-1 | **A room of one's own is warmth spent on few.** The city has no concept of private warmth: a pair is alone together only where the city rests together, or it pays for the room in warmth (item 3) | panel-derived (declined, as characterization) | candidate; inference from P4 row 90 and P3 rows 145–146; fails if warmth is nearly free at the margin |
| PF-2 | **The crossing is taught; the limit is learned alone** (items 1, 10) | panel-derived (refereed settlement) | candidate, on P4 row 125's standing |
| PF-3 | **The human gate is the one refusal the place holds knowingly,** with its own dead under it (item 4) | strengthens P2 row 90 (L248) and P2 row 107's axis (L284) | canon ground (`DR-148` item 3, `DEC-1201`) |
| PF-4 | **The limitation and its accounting date:** the city cannot warm itself, and the late-dark store, in the coldest month, is when that is called to account (item 17) | strengthens spine row 56 and P3 rows 130, 132, 142 | provisional (the store's form, REQ-3 of P3) |
| PF-5 | **Free on the books, placed nowhere** (item 11) | strengthens P4 rows 133, 148, 191 (e) and spine row 19 | Proposed |
| PF-6 | **The subnet tie has no standpoint to speak from** (the uncastable Neighbor) | strengthens spine row 29 and CF-8 | canon (no road, L24 via spine) |
| PF-7 | **Spine L466 overstates row 13's divergence:** only half of the work the city ranks first goes unasked (item 7) | panel-derived (inconsistency) | wording; for Step 9 (Q-3) |

---

## The standout

**Step 5 is not on this list, so its named standout was not read and cannot be compared directly.** Against what R1's files claim the
whole place is (the spine's named axis, row 64, L446: *the cold keeps what lies still for nothing; the keepers, and everything that must
keep running, cost*), **the panel does not move the axis; it strengthens its cost side.** The opposed-corner convergence on warmth (four-
corner check) is the panel's strongest single result. **Its one `unmet` lands on Phase 2's differentiation axis** (*drawn robots, buried
humans*, P2 row 107): the panel recommends that R4 weigh the human gate, held knowingly over a buried history, as the standout's human
edge beside the cost axis, without replacing it.

### The Lover faculty, late

**Earlier readings:** Phase 2 not assessed (ledger L20); Phase 3 blank, split between the sky (B, row 110) and the still watcher who pays
(C, row 92) (P3 row 171, L380); Phase 4 row 120, the sky for its own sake, a candidate held (P4 row 202, L402); the ledger's Lover-faculty
row gives every later cell as "cand., held" (P6 r61, P7 r77, P8 r68, P9 r38; Phases 5 and 10 blank) (ledger L18). Phase 6 row 136 was
not opened (REQ-1).

Late Lover-faculty verdict (R1): alive in its warm rooms and its nightly dream, austere awake; its beauty is written (the sky, the still breathless town) but every waking pleasure is written as a price in warmth, and the one love the files show is the keepers' for the record, so a watcher or a keeper could love it, while an ordinary resident's reason to love it waits for the cultural synthesis.

**Beside the earlier readings:** it agrees with Phase 4's held candidate (the beauty that costs most) and adds what none of them says: the
free pleasure is asleep, and the waking love on the page is close to the Addicted Lover's (item 18).

---

## Counts by disposition

| accepted | noted | rejected | refereed | unmet | declined | total |
|--:|--:|--:|--:|--:|--:|--:|
| 2 (7, 17) | 11 (2, 5, 6, 8, 9, 12, 13, 15, 16, 18, 19) | 1 (14) | 2 (1, 10) | 1 (4) | 2 (3, 11) | 19 |

**The `unmet`'s ground:** item 4, `DR-148` item 3 / `DEC-1201` as P2 L248 carries it (the early deaths are the experience behind the ban;
it stays a safety measure). Reported with its ground, never as a measure of the place. **Refusals together:** 3 (one `unmet`, two
`declined`), clustering on the Lover position and the Mentor's "what becomes of those who can't", where the place's warmth economy and its
sector-allocated free tier are sharpest. Eleven `noted` reflect R1's files: most wants fall on waiting topics or on Phase 5 and Phase 7
forms.

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-1 | **R4** | Merge items 1–19 with B's and C's; the Child's provisional casting and the three uncastable results (Child literal, Parent, Elder's decline half, the subnet-coast Neighbor) | items 1–19; Q-1 |
| HF-2 | **R4** | Items 12–13 (a passing robot's charge; what flows back along Hwy 37) against R2's or R3's Phase 5 material, if their sub-units hold it | items 12, 13 |
| HF-3 | **R4** | The standout: weigh PF-3 (the knowingly held human gate) beside the cost axis; set the late verdict beside Phase 6 row 136 once its path is given | PF-3; REQ-1 |
| HF-4 | **Step 9** | Spine L466: add the pointer erratum 6 gives the other stale spine lines, or reword it as PF-7 does | item 7; Q-3 |
| HF-5 | **Step 9** | PF-1, PF-2 and PF-4 as candidate findings with their stated conditions; PF-5 and PF-6 as strengthenings of their rows | PF-1–PF-6 |
| HF-6 | **Step 9** | Method maintenance, after the run: `00f` L30 "Step 7" against the runbook's Step 8; the sheet's casting-table header (SV-7) | SV-7, SV-14; Q-4, Q-5 |
| HF-7 | **Terminal check** | Whether casting the Child as a newly made robot, and finding the Parent and the Elder's decline half uncastable, recur across robot-only places: a comparison, so terminal | items 1, 5, 8 |

---

## Questions for the developer (PROVISIONAL)

- **Q-1.** For Kunlun, is the Child cast as a robot newly made here (provisional on frame AS-5), with "a resident's kid" recorded as
  uncastable? *Recommended:* yes, PROVISIONAL; if AS-5 falls, the Child is uncastable, and that is the result.
- **Q-2.** Is `DR-148` item 3 / `DEC-1201` a valid ground for `unmet` (a ruling tying the ban to this site's own dead), rather than
  "national canon only"? *Recommended:* yes; the ruling is about this place's own history, not a national rule applied to it.
- **Q-3.** Should spine L466 carry the same pointer erratum 6 places beside row 13's other lines? *Recommended:* yes, at Step 9.
- **Q-4.** Should the ULM copy of `00f` (L30) be corrected from "Step 7" to "Step 8"? *Recommended:* yes, after the run, in the same
  commit as any re-pin; the runbook governs meanwhile.
- **Q-5.** Should the panel sheet's casting-table header restore `00f` L578's qualifier ("for a sub-location of a large settlement")?
  *Recommended:* yes, at the sheet's next revision.

**Reserved findings.**
- **RF-1.** The founding generation as a living authority on the relearned methods (item 8): reserved on frame RF-4; histories wait
  (`DR-16`).
- **RF-2.** PF-1 (privacy as a warmth cost) stays reserved until the supply's form is known (P3's REQ-3), because it fails if warmth is
  nearly free at the margin.

**Requests.**
- **REQ-1.** Give the path of the Phase 6 file whose row 136 the brief admits; it was not opened, and no folder was searched to find it.
- **REQ-2.** State the `00f` pin's re-verification result in R4's brief; the pin line (L3) is outside this reader's admitted set.

---

## PROOF blocks

*Note: entry 9's block (Phase 2) is placed first because its middle line carries names of other locations (origin nations) and must be
followed by an EXEMPT line; the other blocks follow in list order, so nothing follows the final QUOTE line.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md
LRANGE: 1-333
LINES: 333
L1: # Kunlun — ULM Step 4, Phase 2: composition and arrival
LMID: | 59 | **Guard on rows 50 and 58.** The early collaboration touches no census row: Australia's Notable row and the Sinian Federation's Primary row are rows of robots at the height, placed by heritage and by `DR-85`; no listed line ties either row to the node period, and the Register names founders alone. A row in either stock's country carries no weight from the node period (am. row 190; Q-10). Whether `DR-85`'s joint agreement and `DR-147`'s collaboration are one arrangement is asked, not assumed (Q-11) | rulings L1527, L2100; am. row 190 | C-guard, A-Q6, C-Q201 |
LLAST: | 126 | **After the run** | Datasheet corrections: DS L12's total and its heritage-name note (rows 31–32); DS L14's "19 nations" with census L452, L529, L562's "19-nation" and 123,449 (row 33; frame Q-7); DS L21's N/A against `DR-147` (row 38); DS L25's scope (row 39); runbook L2120–2121 against the later rulings, if the developer so rules (row 40) | rows 31–40 | A-78, B-213, C-263 |
QUOTE: The early deaths are the experience behind the ban; it stays a safety measure, never a memorial or a punishment; its legal form waits for the DCI (`DR-148` item 3, `DEC-1201`)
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
QUOTE: **Rule 1 — a position with nothing to say must say nothing.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2978-3005
LINES: 28
L1: # Step 8 — The Review Panel
LMID: 
LLAST: 
QUOTE: A refusal grounded only in national canon is `declined`.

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
QUOTE: **The cost quadrant has a hole where its payer should be.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md
LRANGE: 1-578
LINES: 578
L1: # Kunlun — ULM Step 0: the frame
LMID: - every **capability and hazard** finding: altitude does not bind a robot's body (no respiratory system, physiology L9),
LLAST: population field) against contract L46, L283, L286; DS L22 (repository scope) against Repo_Scope L5–18, L23.
QUOTE: The prohibition is "a genuine safety measure" (physiology L379): the altitude and cold together would kill a human, and robots are unaffected by that combination.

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
QUOTE: So every outdoor bout has an unspoken turn-back point, set by her own reserve, and **the only limit on time outside is that reserve, and it is private** (spine row 12)