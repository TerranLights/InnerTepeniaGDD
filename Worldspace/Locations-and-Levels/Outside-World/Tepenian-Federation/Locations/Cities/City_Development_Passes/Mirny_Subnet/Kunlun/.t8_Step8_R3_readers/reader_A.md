# T8 Round 1 — Kunlun, Step 8 (the Review Panel), sub-unit R3 — reader A

*Scope: the whole panel over Phases 9 and 10, Step 5 and Step 6, with the spine for what the whole place is claimed to be. No file but
this one was changed. No research. No web. Every objection below is PROPOSED; nothing here is declared complete.*

## 0 · Reading log

- (started) Brief read in full. Output file created first, with Write.
- List file `.t8_required_08_Step8_R3.txt` read with Read: 11 entries; matches the brief's §0.3 description (paths, spans, order). No disagreement.
- `wc -l` run once on all 11 listed files (counts: 30 · 302 · 3226 · 834 · 20 · 438 · 762 · 557 · 916 · 1069 · 421).
- E1 `Datasheets/Step_8.md` whole, 30 lines, one Read. first: "# Kunlun — Datasheet · Step 8"; middle (15): "| D — Faculties (Moore & Gillette) |"; last (30): "that's Step 8's own content, and does not". Done.
- E2 `Review_Panel_Full_Text_Quick_Reference.md` whole, 302 lines, one Read. first: "# Review Panel — Full Text"; middle (151): "manifesting."* **Applied: never ask"; last (302): "prone to softening, since both" (two leading spaces). Done.
- E3 `00_RUNBOOK.md` 2978-3005, 28 lines, one Read. first (2978): "# Step 8 — The Review Panel"; middle (pos 14 = L2991): blank; last (3005): blank. Done.
- E4 `00f_Review_Panel.md` three spans, one Read each: 1-2 (2), 4-85 (82), 87-834 (748) = 832. first (L1): "> # ⚠ ULM COPY —"; middle (pos 416 = L418): "- **Mama's Boy** — chasing an idealized"; last (L834): "now.)*" (two leading spaces). Line 3 (the pin) is not admitted, so the pin could not be re-verified by this reader (REQ-1). Done.
- E5 `00.2_Position_Coverage_Ledger.md` whole, 20 lines, one Read. first: "# Kunlun — Position-Coverage Ledger (T3)"; middle (10): "| The Child | | r113, r103 (prov.)"; last (20): "**Status:** updated at each phase close". Done.
- E6 `07_QA_Gates.md` 106-138, 33 lines, one Read. first (106): "## Errata"; middle (pos 17 = L122): "| 9 | 3 | P3 L345 (row 152)"; last (138): "*Not an erratum: Gate 1's FAIL". Done.
- E7 `02_Spine.md` three spans, one Read each: 1-23 (23), 89 (1), 95-500 (406) = 430. first (L1): "# Kunlun — ULM Step 2: the spine"; middle (pos 215 = L285): "thing that can be cut without anything breaking" (two leading spaces); last (L500): blank. Done.
- E8 `04_Phase_09_Populations.md` 1-433, one Read (allow_large). first (L1): "# Kunlun — ULM Step 4, Phase 9: populations"; middle (pos 217 = L217): blank (corrected on a `sed -n` check: my first note had taken L218's table header for L217); last (L433): "sheet's missing line on the early deaths". Done.
- E9 `04_Phase_10_Catalog.md` 1-790. One Read of the whole span was refused by the tool (too large), so read in three consecutive chunks (1-300, 301-550, 551-790), per the dispatch's chunk rule. first (L1): "# Kunlun — ULM Step 4, Phase 10 (catalog)"; middle (pos 395 = L395): "| 204 | the ring's handwritten log" (corrected on a `sed -n` check: my first note had named row 205); last (L790): "| 516 | **After the run** |". Done. Its sign and symbol sections are read; no sign or symbol member is reproduced in this output.
- E10 `05_Reconciliation.md` whole, 1069 lines. One Read refused (too large); read in consecutive chunks 1-200, 201-450, 451-700, 701-900, 901-1069. first (L1): "# Kunlun — ULM Step 5, Stage A, the synthesis"; middle (pos 535 = L535): "| RF-10 | The axis's free half is narrowed"; last (L1069): "| 27 | Out-of-frame line lists |". Done. Its quotations of the read-last files are used only as this listed file states them.
- E11 `06_Differentiation.md` whole, 421 lines, read in two consecutive chunks (1-220, 221-421). first (L1): "# Kunlun — ULM Step 6, differentiate (WRITE-ONLY)"; middle (pos 211 = L211): a code-fence line of three backticks; last (L421): "| S-21 | Phase 5 divergence: the tie |". Done.
- Positional checks: `sed -n 'Np'` run on E3 L2991, L3005; E4 L418, L834; E7 L285, L500; E8 L217, L433; E9 L395, L790; E10 L535, L1069; E11 L211, L421; E6 L122; E1 L15; E2 L151, L302; E5 L10. All inside admitted ranges.
- Off-sub-unit read 1: `04_Phase_06_Meaning.md` L383–403 (21 lines), the span P10 L49 cites for its entry 23. It holds P6's HANDED FORWARD rows 137–142, not row 136.
- Off-sub-unit read 2: `04_Phase_06_Meaning.md` L379 (1 line), Phase 6 row 136, as the brief permits ("which you may open at that line"); the line was located from the layout of P9's T3 section (four lines between the last T3 row and the HANDED FORWARD heading). Text: "| 136 | The Lover faculty | **Blank** (the reading that claims least). Candidate: row 61, the unrequired watch, held, not counted, until the ledger's definition is read, as Phase 4 held it (Q-25) |".
- Sheet-validation openings: every source line the sheet cites lies in `00f` or the runbook, both on this list and already read at their admitted spans; no extra opening was needed. No rulings row was opened.
- All PROOF fields compared, read-only, against the sources before hand-back.

## Canon opened

| E | File | Admitted span | Lines | Result |
|--:|---|---|--:|---|
| 1 | `Kunlun/Datasheets/Step_8.md` | FULL | 30 | ✅ OPENED, read first; citation-only (DS rows) |
| 2 | `Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md` | FULL | 302 | ✅ OPENED, read first; validated (SV rows) |
| 3 | `00_RUNBOOK.md` | 2978–3005 | 28 | ✅ OPENED |
| 4 | `Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | 832 | ✅ OPENED; L3, the pin line, not admitted: pin not re-verified here (REQ-1) |
| 5 | `Kunlun/00.2_Position_Coverage_Ledger.md` | FULL | 20 | ✅ OPENED |
| 6 | `Kunlun/07_QA_Gates.md` (the errata) | 106–138 | 33 | ✅ OPENED; errata 1–23 read as facts |
| 7 | `Kunlun/02_Spine.md` | 1–23, 89, 95–500 | 430 | ✅ OPENED |
| 8 | `Kunlun/04_Phase_09_Populations.md` | 1–433 | 433 | ✅ OPENED (one Read) |
| 9 | `Kunlun/04_Phase_10_Catalog.md` | 1–790 | 790 | ✅ OPENED (three consecutive chunks; the tool refused one Read) |
| 10 | `Kunlun/05_Reconciliation.md` | FULL | 1069 | ✅ OPENED (five consecutive chunks) |
| 11 | `Kunlun/06_Differentiation.md` | FULL | 421 | ✅ OPENED (two consecutive chunks) |
| — | `Kunlun/04_Phase_06_Meaning.md` (outside the sub-unit) | L383–403; L379 | 22 | ✅ OPENED under brief §3 (a cited span ≤ 60 lines; row 136 at its line) |

**Errata that touch this sub-unit's files, read as corrected** (E6): 1 and 2 (`06` L185, L189, L282, L296, L318, L401: the §3 axis held in
three provisional wordings); 4 (P10 L756); 7 (P9 L220; P10 L459, L742: about 58 in 100 not in astronomy, upkeep about 3 in 10, never the
largest sector); 8 (P9 L393; P10 L471: the keepers a scoped trade of about 52 in 100 by headcount, those who dress to go in fewer); 9 (P10
L218, L549: one night or several, unsettled); 14 (P10 L383, L490, L665: no kitchen; a store and a handling trade); 15 (P9 L220; P10 L383:
siligel shipped in, provisional); 16 (P9 L222, L395: corrected by the cold in the crossing customs, led to the clock's hour); 17 (`06`
L113, L117); 18 (`05` L778, L829, L959: the focus TENTATIVE, not silent); 19 (P10 L300, L350: the Muster Room and the Link Point at the
scale of those near them; how many unwritten); 23 (P9 L168: the denial clause struck). The panel runs on these.

**Observations on the method file, not sheet lines:** (a) `00f` L30 calls the panel "**Step 7** of that procedure"; the runbook makes it
Step 8 (L2978). A stale line in the ULM copy; the runbook governs. (b) Runbook L2986 cites `00f` L746 as carrying six dispositions; the
count is stated at L742 ("There are now six"), and L746 sits inside the `unmet` bullet. A small offset only.

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands 2026-12-02; the live source governs)

| # | Sheet line used | Cited source, line | Result |
|--:|---|---|---|
| SV-1 | L4 (source "834 lines") | `00f`, `wc -l` | MATCHES (834) |
| SV-2 | L4 (Rule 3, `declined`, §8 carry runbook Step 8, L2980–L2999) | runbook L2980–2999 | MATCHES |
| SV-3 | L8–16 (placement; the panel does not check plausibility) | `00f` (file cited, no line); checked at L663–664, L785–804 | MATCHES in substance |
| SV-4 | L23–46 (Panel A, six positions) | `00f` (file cited); checked at L158–200 | MATCHES, condensed (drops the Lover's "alongside … or only beside", the Elder's "any way down that is not a fall", the Mentor's "taught or merely absorbed"); nothing contradicts |
| SV-5 | L53–61 (Panel B) | `00f` L210–218 | MATCHES |
| SV-6 | L67–70 (Panel C, two questions) | `00f` L234–237 | MATCHES |
| SV-7 | L96–115 (Panel D, four questions and eight shadows) | `00f` L310–349 | MATCHES in substance (quotations from the book dropped) |
| SV-8 | L142–144 (Panel E, the Hero) | `00f` L441–446 | MATCHES |
| SV-9 | L146–163 (§4d, verbatim) | `00f` L506–L521 | MATCHES word for word |
| SV-10 | L167–170 (four-corner check) | `00f` (file cited); checked at L561–568 | MATCHES in substance |
| SV-11 | L177–184 (casting table) | `00f` L578–585 | **DIFFERS:** the sheet's header reads "Cast as (example)"; the source's reads "Cast for a sub-location of a large settlement as". The rows match. The sheet drops the scope (Q-5) |
| SV-12 | L186–191 (the Neighbor; the Passer-Through) | `00f` L587–594 | MATCHES (the `00d` test-3 pointer dropped) |
| SV-13 | L195–200 (Rules 0 and 1) | `00f` L610–626 | MATCHES in substance |
| SV-14 | L204–217 (Rule 3; peer-free form) | runbook L2989–L2999; `00f` L744–753; `00f` L638; runbook L3001–L3004 | MATCHES at each cited line (L638 carries the district form, as the sheet says) |
| SV-15 | L231–236 (errata as facts; the `unmet` ground) | runbook L2983, L2999 | MATCHES |
| SV-16 | L254–270 (six dispositions) | runbook L2989–L2999; `00f` L747–L750 | MATCHES; `refereed` matches `00f` L499–502 |
| SV-17 | L272–289 (uncastable position; the two shadow techniques, verbatim) | `00f` L757–L764, L779–L783 | MATCHES word for word |
| SV-18 | L238–252 (output block) | `00f` (file cited); checked at L684–699 | MATCHES ("location" for "district" in the `unmet` line) |
| SV-19 | L297–300 (refusals common; low `unmet` legitimate) | `00f` (file cited); checked at L821–825 | MATCHES |

### Datasheet rows (E1 against the live sources)

| # | DS line | Live source | Result |
|--:|---|---|---|
| DS-1 | L3–5 (the pointer note) | — | The inserted pointer note splits a sentence (already docketed, `05` §6 row 100) |
| DS-2 | L8–16 (the panel index) | sheet; `00f` §2–§4c | MATCHES |
| DS-3 | L18–20 (six dispositions) | runbook L2985, L2997–2999; `00f` L744–753 | MATCHES in substance; it carries no peer-free wording for `declined`; nothing contradicts |
| DS-4 | L22 (placement "after Gates 0–9") | `00f` L663 | MATCHES its source; in this run Step 7's gates (errata, E6) precede Step 8 and the panel runs on their errata (runbook L2983) |
| DS-5 | L24–27 (the Child flag: 100% robot; human presence forbidden by protective policy) | brief §4 item 2; P9 rows 28, 50; `05` §1 row 9 (the node period before the founding) | MATCHES; resolved below at item 1 (Q-2) |
| DS-6 | L29–30 ("does not exist until every phase has closed") | P10 exists (E9) | dated; true when written |

## The panel

*Casting is by role from Kunlun's own lines; no person is named. Each objection is in the position's own voice. Kinds: addition ·
inconsistency · doubt. Dispositions run the peer-free test (runbook L2995) and, for a refusal, `00f`'s self-knowledge test (L744–753;
runbook L2999).*

### Panel A — the Flat Archetypes

**1 · The Child.** *Casting:* "a resident's kid" **cannot be cast**: no household and no child is written (P10 null 447), and maker and
made hold no weight as kinship (P9 rows 49, 90, from ch. 11). That is a result (`00f` L757–764). The **position** (no power; must live
inside what others built) is cast by role as **the robot newly made here** (P9 row 50; P10 row 297; provisional on frame AS-5), and as
**the drawn newcomer** (P9 row 51) if AS-5 is refused (Q-2).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 1 | *"Nobody tells me I can't stand still out there. Nobody stops me. The cold does it, and only I can feel how near I am; nobody else can see it. If I do it anyway, somebody has to come and fetch me, and at the hour everyone rests there's hardly anybody to come."* | doubt | sp. row 12 (L139); P9 rows 35 (as erratum 16 corrects it), 47, 60; P10 rows 251 (held), 328, 353 | **declined.** The want is a visible reserve or a rule (the out-and-back board, the lone-worker alarm: P10 row 251). Satisfying it would replace the private reserve, which belongs to this still, windless dome, with a station safety rule that could hold anywhere. No admitted or ruled line shows the place knowingly keeping the reserve private: sp. row 12 rests on frame L317 (Proposed), and the forms are held by the pass's own Phase 7 (P10 row 251). *Characterization:* the city has no concept of a shared outdoor limit; a robot learns her reserve from the cold, alone, and is fetched when she misreads it. *Conditional:* the forms are held for the developer (DEC-1516, DEC-1560, DEC-1600, DEC-1601); if one is ruled in, this refusal falls (Q-3) |
| 2 | *"Where do I play?"* | addition | P10 rows 107, 119 (warm rooms built and kept in free hours); P10 null 475 | **noted:** games and pastime content wait for the cultural synthesis (`DR-140`; brief §4 item 12). The rooms exist; what is done in them waits |

**The Lover (position).** *Casting:* two residents courting, robot to robot, by role (the nation's own founding sorted people by whom they
loved, general L86–90 as P9 row 70 carries it; courtship's local form is reserved, frame RF-8, P9 row 89).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 3 | *"Where do we go? Every warm room is somebody's commons. If we want a room to ourselves, we pay for its warmth alone, and it's rare and dear. Outside, we can't even stand still together."* | addition | P10 rows 103 (each warm room the commons of those near it), 258 (rest halls without inner doors, held), 306, 395 ("Privacy made by not listening; warmth paid alone, rare and dear"); sp. row 12 | **declined.** A courting room or private quarters could be true anywhere; what is this place's own is that privacy costs warmth, and in a full warm room it is made by not listening. No admitted or ruled line shows the place knowingly holding it (P10 row 395 is the pass's own candidate; the warmth rule behind it is national, general L484–491 via P9 row 60). *Characterization:* the city has no concept of a private room as a right; two who want to be alone buy the warmth for it, or stay in the full room and do not listen |
| 4 | *"And how do we court here at all? Nobody has written it."* | addition | P9 row 89 (frame RF-8) | **noted:** courtship's local form is reserved by the frame (RF-8); nothing is written toward it |
| 5 | *"Could I build a life with a human here? No: not inside the edge. If the one I love is human, our life is somewhere else, and I'm a visitor in it."* | addition | P9 rows 28, 30, 67, 70; P10 row 341 (held); brief §4 item 2 | **unmet.** Satisfying it ("humans welcome") would replace the lethal edge and its safety measure with something that could be true anywhere. **The line that shows the place knowingly holding it:** `DR-148` item 3 (`DEC-1201`), as P9 row 67 and `05` L459–461 carry it: the early deaths at this site are the experience behind the ban, which stays a safety measure. That ruling names the place's own experience as the ground of the ban it keeps; it is not national canon alone. The slot itself stays reserved (frame SP-2; P9 row 70): nothing is written toward a partner |

**3 · The Parent.** *Casting:* **cannot be cast**: no households (P10 null 447); maker and made hold no kinship, and the community that
begins a build is not a parent (P9 row 90). A result, recorded, not substituted. **Voiced as an outsider archetype** (`DR-145` item 6):
a parent from a place with households, reading Kunlun's lines from beyond the edge (no place named).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 6 | *"Your dependents aren't children. They're whoever runs low in the cold and can't come back alone. Where is she right now, and who has her? At the hour you all rest, when fewest are awake, you only say 'fetched'. And who fetches is held."* | doubt | P9 row 60 (P4 rows 107, 146); P10 rows 321 (held), 328, 378 | **noted:** who fetches waits for the DCI (`DR-137` item 11; government is a waiting topic); P9 HF row 100 already sends the fetch at the hour of rest to Gate 9's second run. It strengthens P9 row 60 and adds no wording |

**4 · The Ruler.** *Casting:* the stores keeper (P10 row 267: lays in the season's stores, "never reads or decides the store"): a
quartermaster with no authority, because every decision holder is held (P10 rows 321–326; `DR-137` item 11). Castable, stripped.

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 7 | *"Where does the warmth come from, and who settles up? I lay in the store, but no line says what it is, who sends it, or whether heat comes laid in or down a wire. The plant has no room; you call it a silence."* | addition | sp. rows 44, 56 (L325, L412); P10 rows 112, 139, 474; `05` §1 row 65, §2 row 1 | **noted:** the supply's form is filed (P5 Q-3); its address stays in the parent, provisional (sp. row 56). The store chain stands or moves with that answer (`05` Q-3) |
| 8 | *"In a lean winter you keep rest warm first and shed the record's work. Who decides that? You write 'decided by no one named'. A rule nobody is named to give is a rule nobody can be held to."* | inconsistency | P10 rows 380, 422; sp. CF-2 (L279–285); `05` §1 row 94 | **refereed**, against the Lover faculty (below) |
| 9 | *"And the line upward and the archive: the nation needs both and books neither. Who pays for them when the city's own interest moves?"* | doubt | P9 row 39; `05` §1 rows 5, 44; sp. CF-4 | **noted:** CF-4's remainder is open (Phase 7 Q-8, filed); the placement goes to Step 7 (`05` §3 row 14) |

**5 · The Elder.** *Casting:* in its decline sense, **cannot be cast**: robots have no senescence and die only in incidents (general
L103–107 via P9 rows 48, 56). In its memory sense, the founding generation is reserved (P9 row 53; `DR-16`), and the long-serving keeper
is "never the Elder position" (P10 row 319). Cast by role as **the stepped-back keeper** (P10 row 315: "Still comes to the warm room each
morning for the news"), a candidate on the place's own lines.

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 10 | *"I can still do the work. I chose to stop. So what am I now? I come to the warm room every morning for the news. Free on the books and placeless in the city, the same as the one who never found her trade."* | doubt | P10 rows 299, 315, 435; P9 rows 44, 62 | **declined.** A place for those who have stepped back is the very accommodation `00f` L641–645 names as homogenizing; satisfying it would replace a stop that no age forces with an eldercare form that could be true anywhere. No ruled line shows the city knowingly keeping no slot (Law 1 is national; P7 row 68, via P9 row 44, is the pass's own). *Characterization:* the city has no concept of retirement; a robot who never declines steps back by choice, alone, and the city gives her a warm room and the news |
| 11 | *"'The city's past cannot be lost by neglect.' Was that always true? What I carry is not in the cold. No death makes me hand it over, so it goes all at once, in an accident, or it never goes."* | inconsistency | sp. L458; P10 rows 319 ("Holds the unwritten layer no death forces her to hand over"), 435; `05` §1 row 20 | **accepted**, strengthening `05` §1 row 20 and P10 rows 319, 435: the cold keeps matter, not access, and the unwritten layer is the one part of the city's past that is lost neither by neglect nor by fading, only all at once (no senescence; death only in incidents, P9 row 56) |

**6 · The Mentor.** *Casting:* the mentor keeper and her learner (P10 row 289; P9 rows 49, 61).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 12 | *"I can teach the crossing, the glove and the instrument. I can't teach care. The one every robot turns to in the dark is formed far away, with intake only when travel is possible, and nobody has written whether she comes back. A vacancy that opens in the dark waits for the road."* | doubt | P9 rows 24, 42; P10 rows 292, 295, 432; `05` §2 row 6 | **noted:** her return rests on medical lines not on this list (P9 Q-7, REQ-4; P4 Q-10 filed) |
| 13 | *"And the ones who can't learn? Made for a need she doesn't take to, she stays warm and unplaced. I hand her nothing, and nobody else is written to."* | addition | P9 rows 50, 62; P10 row 300 | **accepted**, strengthening P9 rows 44 and 62; with item 10 it gives PF-2 |

### The Passer-Through

*Casting:* the robot passing on Hwy 37 without stopping (P10 row 329), and the light-month visitor who always leaves before the closure
(P10 row 332). **What she saw:** robots in coats, always walking, nobody standing about (row 349); a skyline made only by masts on a summit
too flat to see (rows 150, 360, 361); Road's End unloading hauls (row 140); the first workers clearing, lifting and tending, not observing
(P9 row 36); a city resting in full daylight under the midnight sun (row 363); no human face, no breath (P9 row 87). **What she did not
see:** the lapse (found afterward), the private reserve, the resident outside every sector (a hook that has to be asked), the burial ground
(held).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 14 | *"I came through at the hour the city rests: covers drawn, the outdoors emptied first, nobody on the paths under a sun that doesn't set. I took it for abandoned."* | doubt | P10 rows 345, 346, 363; erratum 9 | **noted:** whether the face goes dark at one hour depends on the one-or-several night question (P3 Q-18; P4 Q-2; erratum 9), which is the developer's. If several nights, someone is always on the paths; if one, the passer at that hour meets an empty summit (PF-3; Q-4) |

### The Neighbor From Across the Line

*Casting:* the launch neighbor's staff at the shared outpost bench at Mountain Pass Airport, by role (P9 row 64; P10 rows 184, 335, 487).
Relation only: what flows, in which direction.

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 15 | *"Equipment and reagents both ways, you say, and lending when one side's supply fails. Which side lends? Your lines don't say. And your chamber line at the outpost stopped whenever the grid had nothing left, and started again with nobody deciding."* | addition | P10 rows 237, 434, 487; sp. row 31 | **noted:** the lending's direction is unwritten; the outpost's lines are pre-war clauses; its partner is in conflict between canon lines (P10 Q-3) (RF-4) |
| 16 | *"For the whole deep dark your side of the bench is empty. The road carries nothing; we don't see you until the light."* | doubt | P10 rows 410, 485; `05` §1 row 56 | **declined.** A year-round tie would replace the closure, which makes membership a wintering here, with a road open in every season that could be true anywhere. The closure is the national road's canon season (Highways L174 via `05` §1 row 56), not a line showing the city knowingly keeping it shut. *Characterization:* the city has no neighbor in the dark; through the deep polar night its only outward ties are the wire to the subnet's hub and the line upward (P10 rows 165, 489) |

### The Lover faculty's question: *is this place alive, and could anyone love it?*

*Read from `00f` L324–327 (Panel D's Lover: connection, aliveness, sensuality, vision).* **Where the beauty is:** the keeper who shows
residents outside astronomy what the instruments saw (P10 row 302); light spilling from a full warm room onto a dark street, and a keeper
walking a resident out to see her own room's light (row 364); the city dreaming on schedule, each alone (row 348); the first sunrise, the
light back before the warmth (row 419); a series only this dome can continue, held by those who keep it (row 399); the retired instrument
kept running in free hours (row 152).

| # | Objection, in voice | Kind | Rests on | Disposition, with reason |
|--:|---|---|---|---|
| 17 | *"Yes, it is alive, and what it loves is the sky and the record. But every joy done alone is paid for in reserve. The one who stands still outside to look, the act this whole city exists for, pays the most for it, and nobody forbids her."* | addition | sp. CF-3 (L286–290); P10 rows 301, 306, 369, 395 | **accepted**, strengthening sp. CF-3 and P10 rows 301, 395 (PF-1) |
| 18 | *"Music, games, drink, a made thing meant to be looked at: all held."* | addition | P10 rows 262, 475 | **noted:** waiting topics (`DR-140`; brief §4 item 12) |

**The refereed conflict (item 8): the Ruler against the Lover faculty.** The Ruler: a lean winter's shedding needs a named author, or it
cannot be administered. The Lover faculty: the record is what this city loves; shedding it first is shedding the loved thing first. **Each
is right:** the Ruler that "decided by no one named" (P10 row 422) is an order with no holder; the Lover faculty that the record is the
city's one native product (P10 row 210) and a missed night is never given back (row 423). **Each overreaches:** the Ruler, in wanting the
holder written now (government waits for the DCI); the Lover faculty, in wanting the record kept through a lean winter, against the rule the
pass already reconciled: under scarcity given work yields to the imposed cost (`05` §1 row 94; sp. CF-2's third order). **Settlement:** in
a lean winter the city sheds first the thing it loves, by an order that exists and that nobody is named to give; the order is the city's,
the author is held (PF-4).

### Selective panels pulled in (verdicts only; no objection is manufactured)

| Panel · position | Question | Verdict | Lines |
|---|---|---|---|
| B · Maiden | Can a young person separate here? | **Silence:** no leaver is written ("unknown, not absent", P9 row 32); a robot made here could leave only in the open season | P9 row 32; P10 row 410 |
| B · Hero (arc) | What counts as proving yourself? | **Yes, trivially:** one dark wintered on one store (Rule 0) | P9 row 43; P10 row 412 |
| B · Queen | How does someone come to hold responsibility? | **Silence** beyond the keyholder who answers for her own set; who is excluded is unwritten | P10 rows 254, 275 |
| B · King (arc) | What does it ask its powerful to give up? | **Silence:** nobody here is written as powerful; every decision holder is held | P10 rows 321–326 |
| B · Crone | Is there a dignified way to stop here? | Counted once with item 10: yes, by choice, and unplaced | P10 row 315 |
| B · Mage | Is there anything here worth a life? | **Yes, trivially:** one series for a whole working life (Rule 0) | P10 rows 319, 399 |
| C · passive shadow | Where can someone hide? | **Guilty on a redirect:** no person can hide in the sealed company (every face in the warm room belongs to the city), but a missed night can: found afterward, never given back (RF-2) | P10 rows 367, 370, 423; sp. row 55 |
| C · aggressive shadow | What can be taken by someone willing to be seen? | **Conditional acquittal:** keys held by few and the Reserve are takeable, but no holder is written unchecked; guilty if a keyholder or store reader is named with nobody reading after her | P10 rows 112, 254, 325 |
| D · Weakling | Where does authority exist on paper with nobody exercising it? | **Guilty, already written:** the nation books half the keeping and names nobody inside to order it | P9 row 38; `05` §1 row 5; P10 row 422 |
| D · Detached Manipulator | Who withholds what people need to know? | **Not guilty, conditional:** the store gauge is readable by anyone passing; guilty if the store reader (held) ever reads a level the gauge does not show (RF-3) | P10 rows 199, 325 |
| D · Denying "Innocent" One, with E · Hero (counted once) | What does it refuse to know; what limitation does it refuse to acknowledge? | **Partially guilty, on effect:** the supply is unwritten on every admitted line, and under-reporting is the spine's own expected shadow; a lean winter is what calls it to account | sp. rows 44, 56; P10 rows 380, 422 |
| D · Masochist | Where does it absorb harm and call it virtue? | **Guilty, already written:** the out-of-step trades pay most for warmth and read it as their job | P9 row 40 |
| D · Impotent Lover | What has gone dead? | **Not guilty:** competent, not joyless (item 17) | — |
| E · Divine Child | Does it think it is owed? | **Silence:** it ranks first the work nobody above it asks for and expects nothing by right on admitted lines | sp. row 13 |

## The Passer-Through's result

**PASS.** The surface she sees is legible and specific: a breathless, always-walking robot town on a summit too flat to see, made visible
only by its masts, resting in full daylight. She does not see the shadow (lapse, the private reserve, placelessness, the held burial
ground); each needs time or a question. **One condition:** at the hour the city rests, if it rests all at once, she meets an empty summit
(item 14; PF-3). That is a risk of the second failure mode (no legible face) at one hour, not a failure, and it waits on the one-or-several
night ruling.

## Silences, acquittals and refereed conflicts

- **Uncastable positions, recorded as results:** the Child as "a resident's kid"; the Parent (voiced as an outsider archetype); the Elder in
  its decline sense. The Ruler is castable only stripped of authority.
- **Silences:** the Maiden, the Queen, the King arc, the Divine Child (table above). The Parent and the Ruler both meet the same hold
  (`DR-137` item 11) and count it once.
- **Acquittals:** the Detached Manipulator (conditional), the aggressive shadow (conditional), the Impotent Lover.
- **"Yes, trivially":** the Hero arc and the Mage.
- **Refereed:** item 8, the Ruler against the Lover faculty, settled as PF-4.
- **Persecutor stop-rule (`00f` L516–521):** not triggered. The shadows land on byproducts at the edges (a missed night, an unwritten
  supply, a trade that calls its cost its job); the surface stays true, as P9 row 86's proportion check found.

## The four-corner check

| Objection(s) | Corner | Direction |
|---|---|---|
| 1, 2 | Child | the limit no one states; play |
| 3, 4, 5 | Lover | privacy priced in warmth; courtship's form; a human partner |
| 6 | Parent (outsider) | the run-low dependent at the hour of rest |
| 7, 8, 9 | Ruler | supply; the lean winter's author; the unbooked line and archive |
| 10, 11 | Elder | stepping back; the unwritten layer |
| 12, 13 | Mentor | care formed away; the ones who cannot learn |
| 14 | Passer-Through | the face at the hour of rest |
| 15, 16 | Neighbor | lending's direction; the dark |
| 17, 18 | Lover faculty | joy paid in reserve; held forms |

**Collapses checked.** (a) Items 1, 3 and 17 share one root, the price of acting apart from the warm commons; the objects differ (a limit,
a room, a looking) and the corners share little (no power; the pair; aliveness). Counted once, as the convergence PF-1, never as three
findings. (b) Items 10 and 13 arrive at placelessness from opposite ends of a working life (the one who stepped out; the one who never
stepped in): convergence from opposed corners, the strongest signal `00f` §5 names (PF-2). (c) Items 6 and 7–8 meet one hold, counted once
as a waiting topic. **Verdict:** the panel did not collapse to one lens; nine positions gave at least six distinct directions.

## Panel-derived findings, PROPOSED

| # | Finding | Tag | Rests on |
|--:|---|---|---|
| PF-1 | **Solitude is paid alone, in warmth or reserve.** Standing still outside to look, a room to oneself, keeping one's own night: every act a resident does apart from the warm commons she pays for herself, while the commons' warmth is already paid. CF-3's "the place rewards stillness in everything except its residents" widens from stillness to apartness | strengthens sp. CF-3 (L286–290) and P10 rows 301, 306, 395 | items 1, 3, 17; provisional where sp. row 12 rests on frame Q-5 (`05` §1 row 68: the cold-file portion's tag may be lifted) |
| PF-2 | **Placelessness at both ends of a working life.** The robot made for a need she does not take to, and the keeper who steps back by choice (no age forces it), meet the same condition: free on the books, warm, and with no written slot | strengthens P9 rows 44, 62 | items 10, 13; P10 rows 299, 300, 315 |
| PF-3 | **The face depends on the hour, if the night is one.** A passer at the hour the city rests meets an empty summit under a sun that does not set; whether that hour exists for the whole city is the one-or-several question | panel-derived; conditional (P3 Q-18; P4 Q-2; erratum 9) | item 14; P10 rows 345, 363 |
| PF-4 | **In a lean winter the city sheds first the thing it loves, by an order nobody is named to give.** | strengthens sp. CF-2 (third order), P10 row 422 and `05` §1 row 94 | item 8, refereed |
| PF-5 | **The one human want the city refuses knowingly is a human life inside the edge.** At the pair's scale the human split reads: a resident who loves a human lives that love outside the city | strengthens `05` §7 (the human split) | item 5 (unmet) |

## The standout

Step 5 named the pass's strongest finding as **the human split**: one site property stops every living human at the edge and holds the
node period's dead inside it, with the named leg that no living human of any kind is present inside the edge at the height (`05` L445–448,
L484–485). **The panel does not change it.** The run's one `unmet` (item 5) lands on it from the Lover's corner, so the place's
self-knowledge, on this sub-unit's files, sits exactly on its strongest finding (RF-1). The panel's widest convergence, PF-1, is a
strengthening of CF-3, not a rival: part of its ground is provisional (frame Q-5), and the human split has no leg on a provisional
assumption (`05` L454).

### The Lover faculty, late

Late Lover-faculty verdict (R3): alive, and lovable for what it watches and keeps; its joys sit where they cost (looking is paid in reserve, solitude in warmth), and their forms wait for the cultural synthesis.

**Beside the earlier readings.** The ledger's Lover-faculty row (E5 L18) holds P4 r120, P6 r61, P7 r77, P8 r68 and P9 r38 as "cand., held",
with P10 blank; Phase 6 row 136 (P6 L379) wrote the cell **blank**, "the reading that claims least", holding row 61's unrequired watch
"until the ledger's definition is read". The ledger carries no definitions (its L3 points to the Pre-Trip's §K). The definition is on this
list at `00f` L324–327, and on it the panel finds the faculty present, centered on the same figure every phase kept as a candidate (the
unrequired watcher, now a lone-role candidate at P10 row 301). So the late verdict agrees in object with the earlier holds and differs only
in standing: present, not blank (Q-1).

## Counts by disposition

| accepted | noted | rejected | refereed | unmet | declined | total |
|--:|--:|--:|--:|--:|--:|--:|
| 3 (items 11, 13, 17) | 9 (items 2, 4, 6, 7, 9, 12, 14, 15, 18) | 0 | 1 (item 8) | 1 (item 5) | 4 (items 1, 3, 10, 16) | 18 |

**The one `unmet` and its ground:** item 5, a human partner's life inside the edge; ground `DR-148` item 3 (`DEC-1201`) as P9 row 67 and
`05` L459–461 carry it, with brief §4 item 2 (`DR-66`). **Read as self-knowledge, never as a measure of the place:** the four `declined`
refusals are absences the city has not noticed it holds (a shared outdoor limit, a private room as a right, a slot for the stepped-back, a
neighbor in the dark).

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| 1 | **R4** | Count R3's dispositions with R1's and R2's, and run the four-corner check across all three: PF-1's root (CF-3) and PF-2's (P9 rows 44, 62) may surface in R1 or R2 too, and then count once |
| 2 | **R4** | Set this unit's late Lover-faculty verdict beside R1's and R2's; P10's ledger cell is blank and P6 row 136 held it blank for want of a definition (Q-1) |
| 3 | **R4** | The standout: from R3, Step 5's human split stands; the run's one `unmet` (item 5) lands on it (RF-1) |
| 4 | **Step 9** | The ledger: record the casting results by position (the Child cast provisionally as the newly made robot, "a resident's kid" uncastable; the Lover position cast; the Parent uncastable, voiced as an outsider; the Ruler cast without authority; the Elder in its decline sense uncastable, cast as the stepped-back keeper), as bookkeeping, never written toward a blank |
| 5 | **Step 9** | Record item 1's conditional (the held visibility forms, P10 row 251) and item 14's (the one-or-several night) beside their open questions, so a ruling reopens them |
| 6 | **Terminal check** | Read the four `declined` refusals (no shared outdoor limit; privacy paid in warmth; no slot for the stepped-back; no neighbor in the dark) against the finished corpus, for whether they repeat as an author's default (`06` RF-3: "A single-property city may be the author's default; only the terminal check can test it") |

## Questions for the developer (Q)

*Every recommended answer is PROVISIONAL.*

| Q | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-1 | Phases 3, 4, 6, 9 and 10 held the Lover-faculty cell "until the ledger's definition is read" (P3 Q-23, P4 Q-19, P6 Q-25 at row 136; P9 row 96; P10's T3). The ledger carries no definitions; `00f` L324–327 gives the faculty (connection, aliveness, sensuality, vision; *is this place alive, and could anyone love it?*). Take `00f` L324–327 as the definition? | Yes: on it, the cell's candidate in every phase (the unrequired watcher) reads as the faculty present; Step 9 records the cell as present, PROVISIONAL, and the earlier holds close together |
| Q-2 | The datasheet flags the Child (DS L24–27). Phase 9 cast it as the newly made robot (P9 row 88); Phase 10 left it blank (its T3). Which stands? | Both, at two levels: "a resident's kid" is uncastable (a result); the position is cast as the newly made robot while frame AS-5 is open, and as the drawn newcomer if AS-5 is refused |
| Q-3 | The forms that would make a private reserve visible (the out-and-back board, the quiet notice, the outlying kit, the lone-worker alarm; P10 row 251) are held. Keep them unadopted? | Yes: adopting any would replace the private reserve with a station rule that could hold anywhere (item 1). If one is ever ruled in, item 1 becomes `accepted` and PF-1 narrows |
| Q-4 | The one-or-several night question (P3 Q-18; P4 Q-2) also decides whether a passer meets an empty summit at the hour of rest (item 14; PF-3). Weigh that when ruling? | Yes; no wording changes now |
| Q-5 | The shared sheet's casting table drops the source's scope ("Cast for a sub-location of a large settlement as", `00f` L578; sheet L178). Restore it after the run? | Yes, with a note that a whole Band-4 city is cast by the same roster (`00f` L809–813) |

## Reserved findings (RF)

| RF | Reserved finding | Standing |
|---|---|---|
| RF-1 | The one `unmet` falls on the pass's standout: the place's self-knowledge, on these files, sits on the human split, as `00f` L718–723 describes for a place with one consciously defended thing | recorded; not a measure |
| RF-2 | The passive shadow's redirect: no person can hide in the sealed company, but a missed night can | not adopted; at most strengthens sp. row 55 |
| RF-3 | The Detached Manipulator's conditional: the store gauge is the city's guard against withholding; a store reader who reads more than the gauge shows would make the city guilty | not adopted; a trajectory for the held store reader (P10 row 325) |
| RF-4 | The Neighbor's lending: if it is ever written as running one way, the outpost tie becomes a standing debt between the two sides | not adopted; pre-war clauses; P10 Q-3 |

## Requests (REQ)

| REQ | To | Request |
|---|---|---|
| REQ-1 | Orchestrator | `00f` L3 (the pin) is outside this list's admitted spans; confirm the pin was re-verified before dispatch, as the list's note says |
| REQ-2 | R4 / orchestrator | Phase 7 row 57 (the ground for holding the visibility forms, P10 row 251) and Phase 7 row 129 ("the long-serving keeper is not the Elder", P10 row 319) are off this list; route them to R4 to check items 1 and 10 |
| REQ-3 | Orchestrator | The ledger's L3 names `00.0_Pre-Trip_Inspection.md` §K as its companion; if the position definitions live there, put that section on R4's list beside `00f` L324–327 (Q-1) |

## PROOF blocks

*Note: no L1, LMID or LLAST line below carries a name the brief forbids, so no EXEMPT line is needed. Leading spaces on positional lines
are copied as they stand.*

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
QUOTE: Is there a dignified way to stop here?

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
QUOTE: "a newcomer corrected by the cold in the crossing customs, and led to the clock's hour"

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: 1-23,89,95-500
LINES: 430
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:   thing that can be cut without anything breaking (provisional: the supply's source and margin are unwritten, REQ-5). (A 32 · B CF-101)
LLAST: 
QUOTE: **The place rewards stillness in everything except its residents.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md
LRANGE: 1-433
LINES: 433
L1: # Kunlun — ULM Step 4, Phase 9: populations
LMID: 
LLAST: sheet's missing line on the early deaths behind the ban (SV-9); datasheet L15 and L17 (DD-1, DD-2). *(A · B · C282–283.)*
QUOTE: **So this city's whole relation to humankind is split by life itself: contact without presence for the living, presence without contact for the dead.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md
LRANGE: 1-790
LINES: 790
L1: # Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2
LMID: | 204 | the ring's handwritten log | B86 | Every movement in the Ring and every alarm, transcribed later | candidate (conditional) | rA 72 · rB 146 · rC 302 |
LLAST: | 516 | **After the run** | The character file's outpost partner (Q-3); the datasheet's L12 citation and reading (RF-4); the quick sheet's abridgments (Q-7); the elementals file's "six" (RF-3); the assignments file's member count (RF-2); the assignments file's element cell, filled only after the developer rules (Q-1) | rA 206 · rB 105 · rC HF-206 |
QUOTE: Privacy made by not listening; warmth paid alone, rare and dear

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md
LRANGE: FULL
LINES: 1069
L1: # Kunlun — ULM Step 5, Stage A, the synthesis (the head of 05_Reconciliation.md)
LMID: | RF-10 | The axis's free half is narrowed on three sides (time, access, object), all inside "what lies still" (§2 row 24) | not adopted; the axis stands | C RF-202 |
LLAST: | 27 | Out-of-frame line lists | Each reader listed by reading; the lists differ slightly | The union (rows 117–118); the orchestrator's search counts (34 and 37) govern | No dispute in Round 3; no search allowed |
QUOTE: that no living human of any kind (visitor, mourner, pilgrim or partner) is present inside the edge at the height, a leg that rests on an absence.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md
LRANGE: FULL
LINES: 421
L1: # Kunlun — ULM Step 6, differentiate (WRITE-ONLY)
LMID: ```
LLAST: | S-21 | Phase 5 divergence: the tie | "goes slack quietly" | "holds quietly" | "holds quietly" | **holds quietly, slack without a contest** | Step 3 L100 and L415 checked: both phrases are the source's; no contradiction |
QUOTE: A single-property city may be the author's default; only the terminal check can test it
