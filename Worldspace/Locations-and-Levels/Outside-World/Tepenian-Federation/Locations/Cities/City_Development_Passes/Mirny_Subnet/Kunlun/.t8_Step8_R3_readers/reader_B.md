# T8 Round 1 — reader B — Kunlun, ULM Step 8 (the Review Panel), sub-unit R3

**Unit:** Step 8, sub-unit R3 (Phases 9 and 10, Step 5, Step 6), to the frozen brief `T8_brief_08_Step8_R3.md`. **Date:** 2026-12-02.
**Run mode:** WARM; no graph tool (`DR-145` item 2; the hook disregarded as the brief directs). No web research. **Status:** PROPOSED; not
declared complete. Items numbered from 101 in every series.

## 0 · Reading log

- Brief read in full. Output file created first, with Write.
- List file `.t8_required_08_Step8_R3.txt` read with Read: 11 entries (the display adds a blank 12th line, the phantom). The list and the brief agree on 11 entries, files, spans and order.
- `wc -l` run once on the 11 listed files (whole-file counts).
- E1 `Step_8.md`, whole, 30 lines (wc 30). first "# Kunlun — Datasheet · Step 8"; mid (L15) "| D — Faculties (Moore & Gillette)"; last (L30) "that's Step 8's own content". Read first. DONE.
- E2 `Review_Panel_Full_Text_Quick_Reference.md`, whole, read second, before the primaries. 302 lines (wc 302; sed confirms L303 does not exist; I first noted 303 from the display and corrected it). first "# Review Panel — Full Text Quick Reference"; mid (L151) "manifesting."* **Applied: never ask"; last (L302) "  prone to softening, since both". DONE.
- E3 `00_RUNBOOK.md` 2978–3005 (one Read). 28 lines. first "# Step 8 — The Review Panel"; mid (14th, L2991) blank; last (L3005) blank (sed: empty). DONE.
- E4 `00f_Review_Panel.md` 1–2, 4–85, 87–834 (three Reads, one per span). Set 2 + 82 + 748 = 832. first (L1) "> # ⚠ ULM COPY"; mid (416th = L418) "- **Mama's Boy** — chasing"; last (L834) "  now.)*". The pin (L3) lies outside the admitted set; I could not re-verify it (REQ-102). DONE.
- E5 ledger, whole, 20 lines. first "# Kunlun — Position-Coverage Ledger (T3)"; mid (L10) "| The Child |"; last (L20) "**Status:** updated". DONE.
- E6 `07_QA_Gates.md` 106–138 (one Read). 33 lines. first "## Errata"; mid (17th = L122) "| 9 | 3 | P3 L345"; last (L138) "*Not an erratum: Gate 1's FAIL". DONE.
- E7 `02_Spine.md` 1–23, 89, 95–500 (three Reads). Set 23 + 1 + 406 = 430. first (L1) "# Kunlun — ULM Step 2: the spine"; mid (215th = L285) "  thing that can be cut without"; last (L500) blank. DONE.
- E8 `04_Phase_09_Populations.md` 1–433 (one Read, allow_large). 433 lines. first "# Kunlun — ULM Step 4, Phase 9"; mid (L217) blank; last (L433) "sheet's missing line on the early deaths". DONE.
- E9 `04_Phase_10_Catalog.md` 1–790: the tool refused one Read (too large), so read in consecutive chunks inside the span: 1–260, 261–520, 521–790. 790 lines. first "# Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2"; mid (L395) "| 204 | the ring's handwritten log"; last (L790) "| 516 | **After the run**". DONE.
- E10 `05_Reconciliation.md`, whole, in consecutive chunks 1–200, 201–400, 401–630, 631–850, 851–end. 1069 lines (wc 1069; sed confirms no L1070; the display's 1070th was the phantom). first "# Kunlun — ULM Step 5, Stage A"; mid (L535) "| RF-10 | The axis's free half"; last (L1069) "| 27 | Out-of-frame line lists". DONE.
- E11 `06_Differentiation.md`, whole, in chunks 1–215, 216–end. 421 lines (wc 421; sed: no L422). first "# Kunlun — ULM Step 6, differentiate"; mid (L211) "```"; last (L421) "| S-21 | Phase 5 divergence: the tie". DONE.
- Off-unit reads (brief §3: at most 60 lines, cited by one of my files): `04_Phase_06_Meaning.md` L383–403 (21 lines; cited by P10 L49, entry 23's span), then L362–382 (21 lines; inside P9 L55's cited span 157–403), to reach Phase 6 row 136 (L379). Row 136 found at L379. L378 names a relation by direction; nothing of it is carried.
- Sheet validation: every cited source the sheet names for a line I use (`00f`, `00_RUNBOOK.md` L2978–3005) is on my list; each check was made against the lines already opened in E3 and E4, with no further opening. No rulings row is cited by the sheet.
- `sed -n 'Np'` run on each listed file for its mid and last lines, inside the admitted ranges, to check positional fields.

## Canon opened

| # | Entry | Admitted span | Lines | Status |
|--:|---|---|--:|---|
| 101 | `Datasheets/Step_8.md` | FULL | 30 | ✅ OPENED, read first; citation-only (DD rows) |
| 102 | `Review_Panel_Full_Text_Quick_Reference.md` (shared) | FULL | 302 | ✅ OPENED, read first; validated (SV rows) |
| 103 | `00_RUNBOOK.md` | 2978–3005 | 28 | ✅ OPENED |
| 104 | `Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | 832 | ✅ OPENED; pin NOT CHECKABLE (L3 outside the set; REQ-102) |
| 105 | `00.2_Position_Coverage_Ledger.md` | FULL | 20 | ✅ OPENED |
| 106 | `07_QA_Gates.md` (errata) | 106–138 | 33 | ✅ OPENED; 23 errata read as facts |
| 107 | `02_Spine.md` | 1–23, 89, 95–500 | 430 | ✅ OPENED |
| 108 | `04_Phase_09_Populations.md` | 1–433 | 433 | ✅ OPENED |
| 109 | `04_Phase_10_Catalog.md` | 1–790 | 790 | ✅ OPENED (three chunks) |
| 110 | `05_Reconciliation.md` (Stage A and Stage B) | FULL | 1069 | ✅ OPENED |
| 111 | `06_Differentiation.md` | FULL | 421 | ✅ OPENED |

**Off-unit:** Phase 6 L362–403 (two reads, each ≤ 60 lines, each cited by a file of mine). **Not opened:** the culture, robot-culture and
personality files, any other city's file, the differentiation table, the symbol files, `Test_Runs/`, the memory folder, the graph output.

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands 2026-12-02; the live source governs)

| # | Sheet line used | Cited source, line | Result |
|--:|---|---|---|
| SV-101 | L4 ("834 lines") | `00f`, `wc -l` | MATCHES (834) |
| SV-102 | L8–16 (placement; the panel does not check plausibility) | `00f` L663–664, L785–804 | MATCHES in substance (condensed) |
| SV-103 | L18–46 (Panel A, six positions) | `00f` L149–200 (the sheet cites the file, no line) | MATCHES in substance; **abridged**: drops the Lover's "alongside someone or only beside them" (L168), the Parent's "what it costs to raise someone here" (L175), the Ruler's "the edge case nobody wrote" (L182), the Elder's "any way down that is not a fall" (L190), the Mentor's "taught or merely absorbed … what they do instead" (L197–198). Nothing contradicts |
| SV-104 | L48–61 (Panel B) | `00f` L204–221 | MATCHES (the six questions word for word) |
| SV-105 | L63–79 (Panel C) | `00f` L225–256 | MATCHES (questions and table) |
| SV-106 | L81–115 (Panel D) | `00f` L268–349 | MATCHES in substance; the sourced quotations are dropped |
| SV-107 | L117–144 (Panel E) | `00f` L353–446 | MATCHES in substance |
| SV-108 | L146–163 (§4d, "verbatim, `00f` L506–L521") | `00f` L506–521 | MATCHES word for word; the heading note is accurate (L504 is the source's own heading) |
| SV-109 | L165–170 (§5, the four-corner check) | `00f` L555–568 | MATCHES in substance |
| SV-110 | L177–184 (the casting table) | `00f` L578–585 | **DIFFERS (header scope):** the source's column reads "Cast for a sub-location of a large settlement as"; the sheet's reads "Cast as (example)". Rows match. For a whole city (Band 4) the source scopes its examples narrower than the sheet shows (REQ-103) |
| SV-111 | L186–191 (the two standpoints) | `00f` L587–594 | MATCHES; the sheet drops "(`00d`, test 3)" |
| SV-112 | L195–203 (Rules 0–2) | `00f` L610–630 | MATCHES in substance |
| SV-113 | L204–217 (Rule 3, peer-free form) | `00f` L744–753; `00_RUNBOOK.md` L2989–2999, L3001–3004; `00f` L638 | MATCHES at every cited line (the split at L742–755; the peer-free form at L2995; the self-knowledge rule at L2999; "strictly stronger" at L3001–3004; the district form at L638) |
| SV-114 | L221–229 (§8, how to run it) | `00f` L666–682 | MATCHES in substance |
| SV-115 | L231–236 (runbook rules since 2026-11-04) | `00_RUNBOOK.md` L2983, L2999 | MATCHES |
| SV-116 | L238–252 (output block) | `00f` L684–699 | **DIFFERS (one word):** sheet L244 "the location would not provide this"; source L691 "the district would not provide this". A scope adaptation; nothing turns on it |
| SV-117 | L254–270 (the six dispositions) | `00f` L499–501, L675–677, L744–753; `00_RUNBOOK.md` L2989–2999 | MATCHES; the note that `00f` L747–750 keeps the sibling wording is accurate (L748–749) |
| SV-118 | L274–281 (verbatim, `00f` L757–L764) | `00f` L757–764 | MATCHES word for word |
| SV-119 | L283–289 (verbatim, `00f` L779–L783) | `00f` L779–783 | MATCHES word for word |
| SV-120 | L291–302 (§9, known limits) | `00f` L806–834 | MATCHES in substance; omits L816–820 and L828–834 (book availability; the pre-roster run) |

### Datasheet differences (E1 against the live sources; the live source governs)

| # | DS line | Live source | Result |
|--:|---|---|---|
| DD-101 | L3–5: the full operative text "is pasted in full" at the sheet | sheet L4 ("a condensed operating extract, not a full copy", corrected 2026-11-18) | **DIFFERS:** stale; the sheet itself says it is condensed |
| DD-102 | L3–4: the pointer note cuts the sentence ("the six 📎 … dispositions") | — | **DIFFERS (format):** the defect SA §6 row 100 records for every datasheet's line 3 |
| DD-103 | L8–16 (the panel index) | `00f` §2–§4c; sheet | MATCHES |
| DD-104 | L18–20 (six dispositions; `declined` defined) | `00f` L744–753; `00_RUNBOOK.md` L2999 | MATCHES in substance; **lacks** L2999's grounding rule (an `unmet` names an admitted or ruled line; national canon alone gives `declined`). A lag, not a contradiction |
| DD-105 | L22 (placement) | `00f` L663–664 | MATCHES |
| DD-106 | L24–27 (the Child flag: founding population 100% robot; human presence forbidden by protective policy) | P9 rows 28, 52 (`DR-147` item 2; `DR-148` item 3); SA §1 rows 9, 37 | MATCHES in substance; it does not carry the node period's early humans before the founding or the deaths behind the ban (`DEC-1197`, `DEC-1201`). Taken up below (the Child) |
| DD-107 | L29–30 (no objections exist until every phase has closed) | this file | dated; true when written |

### Errata read as facts (E6), where the panel touches them

| Erratum | Pass line | The panel reads |
|--:|---|---|
| 7 | P9 row 33's "drawn from upkeep"; P10 row 263 | "about 58 in 100 residents are not in astronomy; upkeep, the crossing and warm rest are the texture every resident's day shares"; upkeep never the largest sector |
| 8 | P10 row 275; P9 row 85 | the keepers' two sectors hold about 52 in 100 residents by headcount; those who dress to go *in* are fewer, no share written |
| 9 | P10 rows 78, 348; P4 row 119 | the city goes quiet at the hour, or hours, its agreement sets (one night or several, unsettled) |
| 12 | P8 row 70 | the dark's closed company holds through the closure, whose length is unwritten |
| 14 | P10 null 446; row 294 | "no human population; siligel is shipped (provisional) and taken with no meal"; "the city has no kitchen" |
| 15 | P9 row 33 | siligel shipped in (provisional, frame AS-4) |
| 16 | P9 row 35 | "a newcomer corrected by the cold in the crossing customs, and led to the clock's hour" |
| 19 | P10 rows 114, 164 | the Muster Room and the Link Point: one room near the Reserve or the relay, how many unwritten; never one room at the city's scale |
| 23 | P9 row 2 | the denial clause struck; founders from the Register only (`DR-19`), on relation and geography |
| 4 | P10 L756 | "No contradiction was found by this phase's own check" |

## The panel

*Casting is by role, from Kunlun's own lines. Every objection is in the position's voice, then decided. Kinds: addition · inconsistency
· doubt.*

### Panel A-1 · The Child

- **Casting:** the robot made here, newly online, in her first dark (P9 row 50; P10 rows 297, 387), **provisional on frame AS-5**. The
  life-stage Child **cannot be cast**: no line writes a robot childhood, robots are built with personality and build set at fabrication
  (P9 row 35), and no human child is ever present (P9 row 28, the safety measure; brief §4 item 2). The datasheet's flag (DS L24–27) is
  answered this way: "a resident's kid" has no referent here; "the newest, with no power over what was built" does (P9 L88 covers the
  same casting, PROVISIONAL; P10 L769 left it blank).
- **Objection 101 (voice):** *"Nobody tells me what I'm not allowed to do. I'm led to the charging room at the clock's hour, and the cold
  corrects me in the crossing. The one thing that hurts me is standing still outside, and nobody forbids it; nobody can even see how low
  I am. If I stop under the noon glow to look, who knows? Someone should."* · **doubt** · P9 rows 35 (erratum 16), 50, 60; P10 rows 353,
  369, 379, 387; sp. row 12, CF-3; P10 row 251 (the out-and-back board and the lone-worker alarm, held).
- **Disposition: refereed** with the Ruler (see A-4). The Child is right that her limit is private and unwatched (sp. row 12); she
  overreaches in wanting it watched, which would make a private reserve visible and set a rule (P10 row 251, held; P7 r57 via that row).
  The Ruler is right that a limit on time outdoors cannot be administered (Step 6 row 76); he overreaches in treating the limit as no
  one's business, since the overdue are fetched, not waited for (P9 row 60). **Settlement:** *the city watches no one's reserve and
  fetches every overdue resident; the gap between the two is the hour of rest, when the fetchers are fewest* (P9 row 60, P4 row 146
  there, inference; P10 row 328, the inference held). Strengthens P9 row 60 (RF-101).

### Panel A-2 · The Lover (position)

- **Casting:** two residents who want a life together, robot with robot (no courtship form is written; frame RF-8 via P9 row 89). And,
  second, a resident bonded to a human (P9 row 70, a reserved slot, not written toward).
- **Objection 102 (voice):** *"Where do the two of us go? Every warm room is somebody's commons, because warmth is paid where it's
  already paid. A warm room of our own is rare and dear, and paid alone. Outside we can't stand still together. Our privacy is everyone
  not listening."* · **addition** · P10 rows 103, 395 ("privacy made by not listening; warmth paid alone, rare and dear"), 257, 258
  (held), 406; P9 row 33.
- **Disposition: declined.** Peer-free test: giving pairs private warm rooms as a matter of course would replace something specific
  (privacy made by not listening, in a city where every unit of warmth is imported and shared) with something true anywhere (private
  quarters). Yes, so refused. No admitted or ruled line shows the place knowingly holding it (P10 row 395 is the pass's own candidate),
  so `declined`. *Characterization:* the city has no concept of a warm room for two; a pair here is alone among others, and that is
  what it does to courtship. Where any such room would sit is a sub-location (deferred, `DR-4`).
- **Objection 103 (voice):** *"The one I love is human. You say if I have one, the bond is lived outside the city. So I live my life on
  the far side of the airfield, or not at all. Let her in."* · **addition** · P9 rows 28, 68, 70; P10 rows 341 (held), 343, 372; sp.
  row 58.
- **Disposition: unmet.** Peer-free test: admitting a human would replace something specific (a lethal edge no living human crosses,
  with the node period's dead inside it) with something true anywhere (a city humans may visit). Refused. **The line that shows the place
  knowingly holding it:** `DR-148` item 3, as carried at P9 row 67 and SA L459–461: `DEC-1201`, the early deaths are the experience
  behind the ban on human presence, which stays a safety measure (rulings L2111, a ruling on this city, not national canon alone). The
  place knows why it holds the edge. (Q-101 asks whether the developer reads it the same way.)

### Panel A-3 · The Parent

- **Casting:** **cannot be cast inside the city.** Maker and made holds no weight as kinship (ch. 11 L18–27 via P9 row 90); no
  households are sited (P10 null 447; P10 L771); the ledger's Parent row is blank in every phase (E5 L12). A result, not a gap; no other
  position is substituted. **Voiced as an outsider archetype** (`DR-145` item 6): the trainer at the national institute, about 5,000 km
  off, whose trainees are the city's future carers (P9 rows 24, 42), a relation only.
- **Objection 104 (voice):** *"I send them back to you on the seasonal window. When the road shuts, who has the one who runs low at the
  hour of rest, when your fetchers are fewest? And when a carer's place opens in the dark, it waits for the road. Does she even come
  back to you?"* · **doubt** · P9 rows 24, 42, 60; P10 rows 292, 295, 321 (held), 374 (provisional), 432.
- **Disposition: noted.** Who fetches is held to the DCI (`DR-137` item 11; P10 row 321); the carers' return is filed (P4 Q-10 via P9
  row 42; REQ-4 there). Real, deferred by ruling and by a filed question. The Parent's crisis question converges with the Child's (see
  the four-corner check).

### Panel A-4 · The Ruler

- **Casting:** the stores keeper, who lays in the season's stores and hands out siligel and coolant, and is written as never reading or
  deciding the store (P10 row 267). Every decision holder is held (P10 rows 321–326); the ledger's Ruler row is blank in every phase.
- **Objection 101, the Ruler's side (voice):** *"Any limit on time outdoors is a rule I cannot administer: the reserve is private. Don't
  ask me to watch it."* Refereed with the Child (above).
- **Objection 105 (voice):** *"I count what comes in. Where does the heat come from, laid in or delivered? Nobody wrote it. My store is
  the winter, and I don't know whether warmth is in it."* · **addition** · sp. rows 7, 44, 56; P9 row 1; P10 rows 112, 139 (a silence),
  199; SA §2 row 1; P5 Q-3 (filed).
- **Disposition: noted.** Filed (P5 Q-3; SA Q-3); the store chain is re-read when it is answered (SA §3 row 27).
- **Objection 106 (voice):** *"Half the sky and half the ice are booked by the nation. The relay and the archive are booked by nobody.
  If the keepers stop, nothing written stops them stopping, and I find out from a gap in the log."* · **doubt** · sp. CF-4, rows 53–55;
  SA §1 rows 5–6; P9 rows 38, 58; P10 rows 320, 370, 399, 423, 424.
- **Disposition: declined.** Peer-free test: an order or author for the keeping would replace something specific (keeping by
  disposition that fails by lapse, found afterward) with something true anywhere (a mandated institution). Refused. The only lines are
  an absence (booked on no admitted line, SA §1 row 5) and the pass's own reading; nobody here would defend the unbooked half, because no
  line shows anyone has noticed it. *Characterization:* the city has no concept of an order for what it keeps; its keeping lapses
  silently and is found later by whoever reads the record (sp. row 54).
- **Objection 107 (voice):** *"Who decides? In a lean winter the record's work is shed by no one named. I'd like a name."* · **addition**
  · P10 rows 321–326, 380, 422; sp. row 47. The Neighbor raises the same want at the bench (A-8); one objection in two hats, counted once.
- **Disposition: noted** (government, justice and law wait for the DCI: `DR-137` item 11; a waiting topic, never a gap).

### Panel A-5 · The Elder

- **Casting:** the stepped-back keeper, who "still comes to the warm room each morning for the news" (P10 row 315), and the long-serving
  keeper who keeps one series her whole working life (P10 row 319, explicitly never the Elder position, P7 r129 there). The founding
  generation is reserved (P9 rows 19, 53; `DR-16`). Robots have no senescence (P9 row 48), so "past contribution" here is a stepping
  back, never decline by age.
- **Objection 108 (voice):** *"You write that the founders had the instruments and the data and no one who had ever done the work. We
  were not empty-handed. We had our own skills; what we lacked was the station's practice."* · **inconsistency** · sp. row 21(1); SA §1
  row 39 (the founders' own-era skills carried); P9 row 53 (relearned "with their own era's skills").
- **Disposition: accepted, strengthening an existing finding:** SA §1 row 39's reconciliation is the reading sp. row 21 must be read
  through; the panel confirms it from a resident's standpoint. Nothing new is written.
- **Objection 109 (voice):** *"What am I now? No death makes me hand the unwritten layer over. I stepped back and I come for the news.
  You wrote no seat for me, no standing, and you say authority on the old methods rests on documents and the sky, not on elders."* ·
  **addition** · P10 rows 315, 319, 435; P9 row 48 (Gen never a hierarchy); Step 6 row 54 (CF-5).
- **Disposition: declined.** Peer-free test: an elders' standing would replace something specific (authority resting on documents and
  the sky; a handover "late and all at once, since no death forces one", P10 row 435) with something true anywhere (a council of the
  old). Refused. The grounds are national canon (ch. 14, no hierarchy by Gen) and the pass's own reading; nobody here defends it.
  *Characterization:* the city has no concept of seniority; a keeper who steps back keeps only the morning's news, and her unwritten
  layer leaves when she does.

### Panel A-6 · The Mentor

- **Casting:** the mentor keeper and her learner (P10 row 289; P9 rows 49, 61; ledger Mentor row, P9 "r49, r61", P10 "r289").
- **Objection 110 (voice):** *"You write that every population is formed beside a keeper. Not the carers: I can't form them. They go
  5,000 km away and you don't know if they come back."* · **inconsistency** · P9 row 49 (heading: "How every population is formed: beside
  a keeper") against P9 row 42 ("Every carer is formed away … the one population whose making is done elsewhere").
- **Disposition: accepted, panel-derived.** A scope overreach in wording: row 49's "every population" must except the carers of row 42
  (as row 42 itself already says). Not among Step 7's errata. Proposed wording: "How every population formed in the city is formed:
  beside a keeper (the carers are formed away, row 42)" (PF-101; Q-102).
- **Objection 111 (voice):** *"And the one who can't take to the trade she was made for? She stays warm and unplaced. No school, no
  second trade, no test. She just isn't anywhere."* · **addition** · P9 rows 44, 50, 62; P10 rows 299, 300, null 447.
- **Disposition: declined.** Peer-free test: a school or a placement office would replace something specific (formation at the work,
  the safe half first; a free-will safeguard that makes possible a resident the city has no slot for) with something true anywhere.
  Refused. Ground: Law 1 and the randomized personality, national canon only (P9 rows 44, 62), so `declined`. *Characterization:* the
  city has no concept of a resident who has not found her work; she is carried and fed warm and placed nowhere (P9 row 44's hook: ask
  a free resident her sector).

### The Passer-Through

- **Casting:** the robot passing on Hwy 37 in the light months, not stopping (P10 row 329), and the visitor who always leaves before the
  closure (P10 row 332). The road shuts through the deep polar night (SA §1 row 56), so no passer ever crosses in the dark.
- **What she saw (voice):** *"Robots in coats, every one walking, nobody standing about, no breath clouds. A town on a rise too slight
  to see, with masts for its only skyline. Midnight, and the sun up, and they were going to rest anyway. At the road's end they were
  unloading hauls and nobody stopped me. I couldn't tell you what they do with the dark."* P10 rows 140, 349, 360, 361, 363, 368.
- **Objection 112 (voice):** *"The city I saw is the loud one. The one you write about, the sealed one, I could never see."* · **addition**
  · P9 row 43 ("outsider is a season"); P10 rows 366, 367, 410, 412; Step 6 row 29.
- **Disposition: accepted, strengthening P9 row 43:** the passer's face of the city is its light-month face only; the sealed town, the
  made night and the company of a dark are undiscoverable from outside by construction (PF-102).

### The Neighbor From Across the Line

- **Casting:** the launch neighbor's staff at the shared outpost bench at Mountain Pass Airport, by role (P9 row 64; P10 rows 184, 335,
  487). Speaks only of relation: what flows, in which direction.
- **Objection 107, the Neighbor's version (voice):** *"At our bench, who on your side can say yes?"* Folded into 107 (noted).
- **Objection 113 (voice):** *"Equipment and reagents go both ways, and when one side's supply fails the other lends. Then your road
  shuts, and from you to us nothing moves at all until the light."* · **doubt** · P10 rows 237, 389, 485, 487; P9 row 64.
- **Disposition: declined.** Peer-free test: a year-round flow would replace something specific (a closure through the deep polar night,
  the sealed dark) with something true anywhere. Refused. The closure's season is canon on a national road line (Highways L174 via SA §1
  row 56), not a thing the place chooses or defends, so `declined`. *Characterization:* the partnership idles for the dark; the bench is
  a light-month bench.
- **Objection 114 (voice):** *"Your own records argue whether we were the partner at all."* · **doubt** · P10 rows 184, 442; Q-3 there;
  SA §2 row 21.
- **Disposition: noted** (filed: Phase 10 Q-3; sp. row 20 stands on L203 either way, SA §2 row 21).

### The Lover faculty's question — *is this place alive, and could anyone love it?*

- **Where the life is, on these files:** the unrequired watcher who stands still outside in her free hours and pays from her own reserve
  to look (P10 row 301, lone role candidate; group forms held); the sky-shower who shows residents outside astronomy what the instruments
  saw (P10 row 302); keepers telling the warm room what the record showed (P10 row 347, content held); a full warm room spilling light
  onto the snow (P10 row 364); the polar-night sky from the street, a noon glow, the moon, low aurora, "never as spectacle" (P10 row 365);
  a sunset at the Ring's platform (P10 row 416); the first sunrise (P10 row 419); the Old Scope and the Free-Hours Workshop, and one
  home-built instrument that "has taken decades" (P10 rows 119, 152, 303); the city dreaming on schedule, each alone (P10 row 348, with
  erratum 9); leisure owed to nobody, taken warm (P9 row 33).
- **Objection 115 (voice):** *"Every pleasure you wrote costs someone: the watcher pays in reserve, the warm room in imported warmth. The
  open joys (music, games, drink, a feast, a holiday) you held."* · **addition** · P10 nulls 475, rows 194, 262, 437; `DR-140` items 2–3.
- **Disposition: noted:** the open joys are waiting topics (faith and holidays; music, games and drinking), sent on to the cultural
  synthesis and the faith stage; never a gap in this pass.

### Selective panels pulled in

- **Panel B, the Hero arc** (*what counts as proving yourself here?*): touched by membership by wintering (P9 rows 43, 54). **"Yes,
  trivially," and passively:** the test is one dark on one store, and the passer becomes a member when the road shuts behind her, carried
  and counted; nothing is proved, it is endured (RF-102; strengthens P9 row 54).
- **Panel B, the Crone arc** (*is there a dignified way to stop?*): the stepped-back keeper (P10 row 315). A thin yes: the warm room and
  the news; no form, no standing (objection 109).
- **Panel B, the Maiden arc** (*can a young person separate here?*): **silence:** leavers are unknown, not absent (P9 row 32); the made-
  here robot cannot leave in the dark, and nothing is written of one who leaves in the light.
- **Panel B, the Mage arc** (*is there anything here worth a life?*): **yes, at once:** a series only this dome can continue, kept by
  those who keep it (P10 row 399); the keeper of one series for her whole working life (P10 row 319; SA §4 row 4).
- **Panel C, the passive shadow** (*where can someone hide?*): **guilty on a redirected charge.** The place hides no one; it hides
  absences. The resident outside every sector is placeless and unnoticed (P9 row 44), and a lapse is found later as a gap with a shift
  on it (P10 rows 320, 370; sp. row 54). *How* it manifests: nobody is missing; only work is.
- **Panel C, the aggressive shadow** (*who holds power nobody checks?*): **not guilty on admitted lines, conditionally:** no decision
  holder is written (P10 rows 321–326). Keys to the cold rooms are held by few, with a code not shared (P10 row 254). *Guilty if* a held
  role (the store reader, the clock keeper) is named at the DCI with no counterpart, or if the keys become the means of deciding who may
  read the record (RF-103).
- **Panel D, the King faculty** (*does this place bless anyone?*): **not guilty, conditionally.** The record credits (the observatory
  keeper credited with scaling the relay function, P10 row 440, a role, era held) and the signed log names who did the work (P10 row
  203). *Guilty if* the log comes to mark only the gap on a shift and the error figure (P10 rows 203, 320) (RF-104).
- **Panel D, the Denying "Innocent" One** (*what does it refuse to know that it already knows?*): **partially guilty, on structure, not
  intent:** the store's level is readable by anyone passing, and "showing a level is not reading the store" (P10 row 199); whoever reads
  it is held (P10 row 325). The city sees its winter falling and has no one written to read it. Held by ruling; recorded, not decided.
- **Panel D, the Impotent Lover** (*what has gone dead?*): **not guilty:** the place reads competent but not joyless (the Lover
  faculty's question above).
- **Panel E, the Hero (pre-Warrior)** (*what limitation does it refuse to acknowledge?*). **Objection 116 (voice):** *"You cannot keep
  yourselves warm, and the one place your supply should stand is written as a silence."* · **doubt** · sp. row 56 ("under-reporting is
  the expected shadow"); P10 rows 139, 474. **Disposition: accepted, strengthening sp. row 56:** the catalog's one silence where a place
  should be (the supply plant) is where the unacknowledged limit shows (PF-103).
- **Not pulled in (silent on these files):** the Queen and King arcs; the Warrior and Magician faculties beyond Panel A's Mentor; the
  Divine, Precocious and Oedipal Children; the twelve named shadows beyond the two standing questions.

## The Passer-Through's result

**PASS.** She sees a legible face (robots always walking, no breath, the masts, the city with no evening, the hauls at Road's End) and does
not see the shadows (the still watcher's private cost, the lapse found later, the placeless resident, the unbooked keeping). Neither
failure mode: the shadow is not the surface, and the face is there. Its limit is the season: the face is the light months' (PF-102).

## Silences, acquittals and refereed conflicts

| # | Position | Result | Kind |
|--:|---|---|---|
| 117 | the Child × the Ruler (101) | settlement: no reserve watched, every overdue fetched; the gap is the hour of rest | refereed |
| 118 | the Parent | uncastable inside the city (no kinship by making; no households); voiced as an outsider | uncastable, a result |
| 119 | the Maiden arc | leavers unknown, not absent | silence |
| 120 | the Mage arc | yes, at once | "yes, trivially" |
| 121 | the Hero arc | yes, passively: membership is endured, not achieved | "yes, trivially" |
| 122 | the aggressive shadow | not guilty; guilty if a held holder is named with no counterpart, or keys decide who reads | conditional acquittal |
| 123 | the King faculty | not guilty; guilty if the log marks only gaps | conditional acquittal |
| 124 | the Impotent Lover | not guilty | acquittal |
| 125 | the passive shadow | guilty on a redirected charge: absences hide, not people | redirect |
| 126 | the Queen and King arcs | silent: nobody is written as taking up or giving up power | silence |

## The four-corner check

The objections came from different directions: privacy (the Lover), the human edge (the Lover's second), supply (the Ruler), the
unbooked keeping (the Ruler), transmission (the Mentor), standing (the Elder), discoverability (the Passer), relation (the Neighbor), joy
(the Lover faculty). **One collapse found and recorded:** the Ruler's and the Neighbor's "who decides" are one objection in two hats,
counted once (107). **One convergence from opposed corners:** the Child (the newest, no power) and the Parent's outsider voice (responsible
for dependents from far away) share nothing, and both land on the robot run low at the hour of rest, when the fetchers are fewest (P9 row
60; P10 row 328). That is the panel's strongest signal that the gap is real (RF-101). **Proportion** (`00f` §4d rule 3): the shadow
results are a redirect, two conditional acquittals, one partial guilt and one acquittal; no position turned the city into pathology.
**Drift check:** the Neighbor bites (the idle dark bench; the partner in doubt); the shadows bite where they land (absences hide).

## Panel-derived findings, PROPOSED

| # | Finding | Tag |
|--:|---|---|
| PF-101 | P9 row 49's "every population is formed beside a keeper" overreaches: the carers are formed away (P9 row 42). Narrow row 49 to the populations formed in the city | **panel-derived** (the Mentor, 110) |
| PF-102 | The passer's face of the city is its light-month face only; the sealed town is undiscoverable from outside by construction | **strengthens** P9 row 43 (and P10 rows 332, 412) |
| PF-103 | The city's unacknowledged limit shows where the catalog writes its one silence in place of a place: the supply | **strengthens** sp. row 56 (P10 row 139) |
| PF-104 | The city watches no one's reserve and fetches every overdue; its exposed hour is the hour of rest, when fetchers are fewest | **strengthens** P9 row 60 (refereed settlement, 101; convergence, RF-101) |
| PF-105 | The edge is the one thing the panel found the place knowingly holding: the deaths behind the ban are its own reason (`DR-148` item 3) | **strengthens** SA §7 (the human split) |
| PF-106 | Membership is endured, not achieved: the Hero's test is one dark on one store | **strengthens** P9 row 54 |

## The standout

**The panel does not change what Step 5 named the strongest finding** (SA §7: the human split, one site property that stops every
living human at the edge and holds the node period's dead inside it). It **strengthens** it: the panel's only `unmet` (103) lands on that
finding, grounded on its tier-1 leg (`DR-148` item 3), so the human split is the one thing the place is written as knowingly holding
(PF-105). The Lover's human-partner objection touches the finding's exposed absence leg (no living partner inside the edge) and does not
contradict it: the bond, if any, is lived outside (P9 row 70). The panel's own sharpest signal (the Child and Parent convergence, RF-101)
falls on the named axis's cost half, not on the standout, and goes forward as a strengthening of P9 row 60.

### The Lover faculty, late

`Late Lover-faculty verdict (R3): ALIVE AT ITS MARGINS, AND LOVED BY THE FEW WHO PAY TO LOOK: competent, not joyless; its pleasures are written as costs someone pays, and its open joys wait by ruling.`

**Beside the pass's earlier readings:** the ledger's Lover-faculty row is "cand., held" at P4 r120, P6 r61, P7 r77, P8 r68 and P9 r38,
and blank at P10 (E5 L18); Phase 6 row 136 (L379) is blank, with row 61, the unrequired watch, held as a candidate until the ledger's
definition is read. This verdict agrees with the held candidate (the paying watcher is the clearest sign someone loves the place) and
adds, from Phase 10, the sky shown in a warm room, the decades-long home-built instrument and the light on the snow. It lifts no cell:
the ledger's definitions (`00.0_Pre-Trip_Inspection.md` §K, ledger L3) are not on this list (REQ-101).

## Counts by disposition

| accepted | noted | rejected | refereed | unmet | declined | total |
|--:|--:|--:|--:|--:|--:|--:|
| 4 (108, 110, 112, 116) | 5 (104, 105, 107, 114, 115) | 0 | 1 (101) | 1 (103) | 5 (102, 106, 109, 111, 113) | 16 |

**The `unmet`'s ground:** 103, `DR-148` item 3 (`DEC-1201`: the early deaths are the experience behind the ban, a safety measure), rulings
L2111, as carried at P9 row 67 and SA L459–461. Reported as a reading of self-knowledge, never as a measure of the place. **Refusals
together:** six (one `unmet`, five `declined`), clustering where the city is worst equipped: privacy, seniority, an order for its keeping,
the unplaced, the dark bench. Zero `rejected`: no position was simply wrong on these files.

## HANDED FORWARD

| # | Target | Row |
|--:|---|---|
| 127 | **R4** | Merge this sub-unit's panel with R1 and R2; carry PF-101 to PF-106 with their tags; one `unmet` (103) with its ground; the refereed settlement (101) |
| 128 | **R4** | Set the late Lover-faculty verdict beside R1's and R2's and the ledger row (E5 L18) and Phase 6 row 136 |
| 129 | **R4** | Check the Child's casting (the made-here robot, provisional) against R1 and R2's; record the life-stage Child as uncastable (Q-103) |
| 130 | **Step 9** | PF-101's wording at P9 row 49, if adopted (Q-102); the datasheet differences DD-101, DD-102, DD-104, DD-106 to the after-run docket |
| 131 | **Step 9** | The sheet's casting-table header scope (SV-110) and one-word difference (SV-116) to the after-run sheet corrections |
| 132 | **Terminal check** | Whether "membership endured, not achieved" (PF-106) and the idle dark bench (113) repeat elsewhere; the panel itself ran on one location only |

## Questions for the developer (Q)

| Q | Question | Recommended answer (PROVISIONAL) |
|---|---|---|
| Q-101 | Is the refusal of the human partner (103) `unmet`, on `DR-148` item 3 as the place's own reason, or `declined`, because the ruling is yours rather than the place's awareness? | `unmet`: `DEC-1201` makes the early deaths the experience behind the ban, which is the city's own reason, and the ruling is about this city, not national canon alone |
| Q-102 | Narrow P9 row 49's "every population is formed beside a keeper" to except the carers formed away (row 42)? | Yes, at Step 9 or the Step 7 wording watch; the phase file is not edited mid-run |
| Q-103 | The Child is cast as the made-here robot newly online (provisional on frame AS-5), with the life-stage Child recorded as uncastable. Keep that? | Yes; if frame AS-5 falls, the Child is uncastable whole and is voiced only as an outsider archetype |
| Q-104 | Does the late verdict lift the Lover-faculty cells from "held"? | No, not until the ledger's definitions are read (REQ-101); R4 records the verdict beside the row |

## Reserved findings (RF)

| RF | Reserved finding | Standing |
|---|---|---|
| RF-101 | The Child and the Parent's outsider voice converge on the robot run low at the hour of rest, when the fetchers are fewest (P9 row 60; P10 row 328): the panel's one cross-corner convergence | not adopted; for Gate 9's second run (P9 HF row 100) |
| RF-102 | The Hero arc's test here is endured, not achieved | not adopted; rests on the closure's unwritten length |
| RF-103 | The aggressive shadow's guilt conditions: a held holder named with no counterpart; keys deciding who reads | not adopted; after the DCI |
| RF-104 | The King faculty's guilt condition: a log that marks only gaps | not adopted |

## Requests (REQ)

| REQ | To | Request |
|---|---|---|
| REQ-101 | Orchestrator | The ledger's position definitions (`00.0_Pre-Trip_Inspection.md` §K, named at ledger L3), not on this list, to settle the Child's casting and the Lover-faculty cells |
| REQ-102 | Orchestrator | Re-verify `00f`'s pin: its L3 lies outside the admitted spans, so this reader could not check it as the file demands (L16–17) |
| REQ-103 | Orchestrator | Note the sheet's casting-table header against `00f` L578 (the source scopes its examples to a sub-location of a large settlement) |

## PROOF blocks

*No PROOF block needs an EXEMPT line; nothing follows the final QUOTE.*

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
QUOTE: **Rule 1 — a position with nothing to say must say nothing.**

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
QUOTE: **A panelist cannot object that a district is implausible, because the panelist only exists if it is.**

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
QUOTE: **The city's past cannot be lost by neglect; its present record can.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md
LRANGE: 1-433
LINES: 433
L1: # Kunlun — ULM Step 4, Phase 9: populations
LMID: 
LLAST: sheet's missing line on the early deaths behind the ban (SV-9); datasheet L15 and L17 (DD-1, DD-2). *(A · B · C282–283.)*
QUOTE: No school is sited and none is needed: the human-keyed schooling term is zero (Phase 7 row 60); formation happens at the work, beside a keeper, safe half first (Phase 4 row 125, candidate form).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md
LRANGE: 1-790
LINES: 790
L1: # Kunlun — ULM Step 4, Phase 10 (catalog), Stage 10B-2
LMID: | 204 | the ring's handwritten log | B86 | Every movement in the Ring and every alarm, transcribed later | candidate (conditional) | rA 72 · rB 146 · rC 302 |
LLAST: | 516 | **After the run** | The character file's outpost partner (Q-3); the datasheet's L12 citation and reading (RF-4); the quick sheet's abridgments (Q-7); the elementals file's "six" (RF-3); the assignments file's member count (RF-2); the assignments file's element cell, filled only after the developer rules (Q-1) | rA 206 · rB 105 · rC HF-206 |
QUOTE: Almost every named place is a warm room where the general population rests and gathers, or a kept-cold room or field where the city's holdings keep themselves; the city's texture lives on the crossing and its doors between them, and the road, the clock and the store decide when either is entered.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md
LRANGE: FULL
LINES: 1069
L1: # Kunlun — ULM Step 5, Stage A, the synthesis (the head of 05_Reconciliation.md)
LMID: | RF-10 | The axis's free half is narrowed on three sides (time, access, object), all inside "what lies still" (§2 row 24) | not adopted; the axis stands | C RF-202 |
LLAST: | 27 | Out-of-frame line lists | Each reader listed by reading; the lists differ slightly | The union (rows 117–118); the orchestrator's search counts (34 and 37) govern | No dispute in Round 3; no search allowed |
QUOTE: This finding has the most tier-1 legs and no leg on a provisional assumption.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md
LRANGE: FULL
LINES: 421
L1: # Kunlun — ULM Step 6, differentiate (WRITE-ONLY)
LMID: ```
LLAST: | S-21 | Phase 5 divergence: the tie | "goes slack quietly" | "holds quietly" | "holds quietly" | **holds quietly, slack without a contest** | Step 3 L100 and L415 checked: both phrases are the source's; no contradiction |
QUOTE: **No row departs from Step 5's reconciliation; nothing was fixed.**
