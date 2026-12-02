# T8 Round 1, reader B: Kunlun, Step 8 (the Review Panel), sub-unit R1

*Status: PROPOSED; not declared complete. Every recommended answer is PROVISIONAL. Items numbered from 101 (reader B). No other location
is named except a relation Kunlun's own lines give (the Mirny subnet; Hwy 37; the one neighbor on that highway; the airport outpost).
The national tower is referred to by its role only. No demonyms. No research was done.*

## 0 · Reading log

- (started 2026-12-02) Output file created first, with Write.
- List file read with Read: 11 entries, matching the brief's count. Entry 1 sits at `Kunlun/Datasheets/Step_8.md` (the brief names it `Step_8.md`; same file).
- Entry 1 `Datasheets/Step_8.md`, whole, 30 lines (wc -l). First "# Kunlun — Datasheet · Step 8"; middle L15 "| D — Faculties (Moore & Gillette)"; last L30 "that's Step 8's own content". DONE.
- Entry 2 `Review_Panel_Full_Text_Quick_Reference.md`, whole, 302 lines (wc -l; the display's L303 is phantom). First "# Review Panel — Full Text"; middle L151 "manifesting.\"* **Applied: never ask"; last L302 "prone to softening". DONE.
- Entry 3 `00_RUNBOOK.md` 2978–3005, 28 lines, one Read. First "# Step 8 — The Review Panel"; middle L2991 (blank, checked with sed); last L3005 (blank, checked with sed). DONE.
- Entry 4 `00f_Review_Panel.md`, spans 1–2, 4–85, 87–834, three Reads; admitted set 2 + 82 + 748 = 832 lines; wc -l 834. First L1 "> # ⚠ ULM COPY"; middle = position 416 = L418 "- **Mama's Boy** — chasing" (sed checked); last L834 "  now.)*" (sed checked). Pin: L16–19 demand re-verification; the pin itself is not on any admitted line (L3 is withheld), so this reader could not re-verify it (REQ-102). DONE.
- Sheet-validation sources: every line the sheet cites (00f L506–521, L638, L744–753, L747–750, L757–764, L779–783; runbook L2980–2999, L2983, L2989–2999, L2999, L3001–3004) falls inside entries 3 and 4 as read above; no extra opening was needed, and no rulings row was opened.
- Entry 5 `00.2_Position_Coverage_Ledger.md`, whole, 20 lines (wc -l). First "# Kunlun — Position-Coverage Ledger (T3)"; middle L10 "| The Child | | r113, r103"; last L20 "**Status:** updated at each phase close". DONE.
- Entry 6 `07_QA_Gates.md` 106–138, 33 lines, one Read. First L106 "## Errata"; middle L122 "| 9 | 3 | P3 L345"; last L138 "*Not an erratum: Gate 1's FAIL". DONE.
- Entry 7 `02_Spine.md` spans 1–23, 89, 95–500, three Reads; admitted set 23 + 1 + 406 = 430. First L1 "# Kunlun — ULM Step 2: the spine"; middle = position 215 = L285 "  thing that can be cut without anything breaking" (sed checked); last L500 (blank, sed checked). DONE.
- Entry 8 `00_Frame.md` 1–578, two consecutive Reads (1–290, 291–578); 578 lines. First L1 "# Kunlun — ULM Step 0: the frame"; middle L289 "- every **capability and hazard** finding" (sed checked); last L578 "population field) against contract L46" (sed checked). DONE.
- Entry 9 `04_Phase_02_Composition_and_Arrival.md` 1–333, two consecutive Reads (1–170, 171–333; the tool's size cap refused one Read); 333 lines. First L1 "# Kunlun — ULM Step 4, Phase 2"; middle L167 "| 59 | **Guard on rows 50 and 58.**"; last L333 "| 126 | **After the run** |". DONE.
- **Process departure (recording law):** the positional check for entry 9 (L167, L333) was run as `sed -n 'Np'` piped to `cut -c1-80`. The dispatch forbids pipes. The output only truncated the display of two in-range lines; nothing outside the admitted range was read, and nothing from it is used beyond the positional check. Later checks use `sed -n` alone.
- Entry 10 `04_Phase_03_Surface_and_Texture.md` 1–397, two consecutive Reads (1–200, 201–397); 397 lines. First L1 "# Kunlun — ULM Step 4, Phase 3"; middle L199 (blank, sed checked); last L397 "| 181 | **After the run** | Reconcile" (sed checked). DONE.
- Entry 11 `04_Phase_04_Ordinary_Life.md` 1–414, three consecutive Reads (1–160, 161–280, 281–414; the size cap refused 161–414 as one); 414 lines. First L1 "# Kunlun — ULM Step 4, Phase 4"; middle L207 "| 89 | **Warmth is a place" (sed checked); last L414 "| 209 | **After the run** | Datasheet Phase_4" (sed checked). DONE.
- One `wc -l` was run on the six pass files of entries 6–11 to confirm each admitted range lies inside its file (438, 762, 770, 482, 545, 538); a count only.
- **Pass files outside the sub-unit: none opened.** The brief allows Phase 6 at row 136. No admitted line gives that file's path, and listing a folder is not allowed, so it was not opened (REQ-101). The ledger (entry 5, L18) gives Phase 6's Lover-faculty reading as "r61 (cand., held)", not row 136. Recorded, not resolved.
- Hook: the graph-tool hook was disregarded under `DR-145` item 2, with `DR-6`.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `…/Kunlun/Datasheets/Step_8.md` | FULL, 1–30 | ✅ OPENED first |
| 2 | `Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md` | FULL, 1–302 | ✅ OPENED second; validated below |
| 3 | `00_RUNBOOK.md` | 2978–3005 | ✅ OPENED |
| 4 | `Disciplines/00f_Review_Panel.md` | 1–2, 4–85, 87–834 | ✅ OPENED, one Read per span; pin NOT re-verified (L3 withheld; REQ-102) |
| 5 | `…/Kunlun/00.2_Position_Coverage_Ledger.md` | FULL, 1–20 | ✅ OPENED |
| 6 | `…/Kunlun/07_QA_Gates.md` | 106–138 | ✅ OPENED (the errata; the panel reads the corrected statements) |
| 7 | `…/Kunlun/02_Spine.md` | 1–23, 89, 95–500 | ✅ OPENED, one Read per span |
| 8 | `…/Kunlun/00_Frame.md` | 1–578 | ✅ OPENED (two Reads, consecutive) |
| 9 | `…/Kunlun/04_Phase_02_Composition_and_Arrival.md` | 1–333 | ✅ OPENED (two Reads, consecutive) |
| 10 | `…/Kunlun/04_Phase_03_Surface_and_Texture.md` | 1–397 | ✅ OPENED (two Reads, consecutive) |
| 11 | `…/Kunlun/04_Phase_04_Ordinary_Life.md` | 1–414 | ✅ OPENED (three Reads, consecutive) |

The brief and the list agree on every path, span and count. **REFUSED:** nothing. **Not opened:** the rulings log, the census, the
Register, the spec, the Phase 5–10 files, the city's culture, robot-culture, personality, megasheet and vision files, the symbol files,
`Test_Runs/`, the memory folder, the graph output. Lines in listed files that name other locations (00f's archived districts; the frame's
and phases' national lines; the origin rows) were read as method or national canon only; nothing about another location is carried here.

**Errata in force for these files** (entry 6; the panel reads the corrected statement): E3 (P4 row 185), E5 (P4 rows 23, 100, 143, 176,
208: the closure's *season* is canon; its length and who closes it are unwritten), E6 (spine L151, L157, L296–299, L329 and others; frame
L322: §22 governs, baseline 30.2%, mandated 26.2%, free 43.6%; the early humans existed), E7 (P4 rows 106, 128, 190, 208: never write
upkeep as the largest sector; about 58 in 100 are not in astronomy), E9 (P2 row 113; P3 rows 77, 152, 172; P4 rows 84, 119: the night
unsettled as one or several), E10 (P2 row 111(a): "her own time"), E11 (P4 rows 131, 142 and the Generators line: one road, Hwy 37,
reaching the city from both ends; the founding launch came through the one neighbor), E12 (P4 row 143: the closure's length unwritten),
E14 (P4 rows 87, 108, 168: "robots do not eat" scoped to the human food layer), E20 (P2 row 50: the station denial struck), E21 (spine
L169–170: the clause and its pointer struck).

### Sheet validation (`Review_Panel_Full_Text_Quick_Reference.md`, as it stands on 2026-12-02; only lines used)

| # | Sheet line used | Cited source and line | Result |
|--:|---|---|---|
| SV-101 | L4: the source is 834 lines | 00f, `wc -l` | **MATCHES** (834) |
| SV-102 | L8–9: placement after Gates 0–9, before the standout | 00f L663–664 (the sheet names the file at L4, no line) | **MATCHES** |
| SV-103 | L9–16: review, not generation; does not check plausibility | 00f L600–608, L785–804 | **MATCHES** (condensed) |
| SV-104 | L23–46: Panel A, the six | 00f L158–200 | **MATCHES, condensed, with omissions recorded:** the sheet drops "whether you could build a life alongside someone or only beside them" (L168), "what it costs to raise someone here" (L175), "whether there is any way down that is not a fall" (L189–190) and "whether expertise is taught or merely absorbed" (L197). The Lover and Elder sections below use the source's fuller notice lists |
| SV-105 | L53–61: Panel B | 00f L210–218 | **MATCHES** verbatim |
| SV-106 | L67–79: Panel C | 00f L234–255 | **MATCHES** |
| SV-107 | L89–115: Panel D | 00f L301–349 | **MATCHES** (condensed; the book's quotations dropped) |
| SV-108 | L123–144: Panel E | 00f L364–446 | **MATCHES** (condensed) |
| SV-109 | L146–163: §4d, headed "verbatim, 00f L506–L521" | 00f L506–521 | **MATCHES** verbatim |
| SV-110 | L167–170: the four-corner check | 00f L561–568 | **MATCHES** (condensed) |
| SV-111 | L177–184: the casting table | 00f L578–585 | **DIFFERS in the header only:** the source's column reads "Cast for a sub-location of a large settlement as"; the sheet's reads "Cast as (example)". The source scopes its examples to a sub-location; the rows match |
| SV-112 | L186–191: the two standpoints | 00f L587–594 | **MATCHES** |
| SV-113 | L195–203: Rules 0–2 | 00f L610–630 | **MATCHES** (condensed) |
| SV-114 | L204–217: Rule 3, peer-free form | runbook L2989–2999, L3001–3004; 00f L638 | **MATCHES.** 00f L638 still carries the district form, as the sheet says |
| SV-115 | L208–209: the self-knowledge test at 00f L744–753 | 00f L744–753 | **MATCHES** |
| SV-116 | L231–236: the runbook's rules since 2026-11-04 | runbook L2983, L2999 | **MATCHES** |
| SV-117 | L244: output block, "the location would not provide this" | 00f L691: "the district would not provide this" | **DIFFERS** (one word, generalized); not used as a quotation |
| SV-118 | L254–270: the six dispositions | 00f L499–501, L674–677, L744–755; runbook L2985, L2999 | **MATCHES**; L270's "00f L747–L750 keeps the sibling wording" **MATCHES** |
| SV-119 | L272–289: two passages, headed verbatim | 00f L757–764, L779–783 | **MATCHES** verbatim |
| SV-120 | L291–302: known limits | 00f L806–834 | **MATCHES** (condensed) |

**Method lines that differ from each other (recorded; the runbook governs ULM numbering):** 00f L30 calls the panel "**Step 7** of that
procedure"; runbook L2978 calls it Step 8. Runbook L2986 cites "`00f` L746" as carrying six dispositions; the live 00f states "There are
now six" at L742, and L746 sits inside the `unmet` bullet (the citation is four lines off; the substance holds).

### Where the datasheet (entry 1) differs from a live source (the live source governs; nothing corrected)

| # | DS line | Live source | Result |
|--:|---|---|---|
| DD-101 | L3–4: the shared pointer text sits mid-sentence | the pointer convention (end of file) | Formatting defect; no fact changed |
| DD-102 | L8–16: the panel index | 00f §2–§4c; sheet L18–144 | **MATCHES** |
| DD-103 | L18–20: six dispositions | runbook L2985, L2999; 00f L744–753 | **MATCHES**; the panel uses the runbook's peer-free test, not L19's "anti-homogenization" shorthand |
| DD-104 | L22: placement after Gates 0–9 | 00f L663 | **MATCHES** the method; **DIFFERS in scope** for this run: the ULM's gate set runs 0–11 plus C, F, I, P, G, and Step 7's errata (entry 6) include Gates 11 and C, so the panel here follows the whole Step 7, not Gates 0–9 |
| DD-105 | L24–27: the Child needs special handling | frame L273 (property 1); P3 row 163, P4 row 194 (the made-here robot, provisional) | **MATCHES**; handled below (item 101; Q-104) |

---

## The panel

**Casting, in one line** (by role, from Kunlun's own lines; no person named): Child = a robot made here, in her first weeks (provisional on
frame AS-5) · Lover = two residents who want a life together · Parent = **cannot be cast** · Ruler = whoever reads the store and
allocates warmth (a role Phase 7 owns) · Elder = a founding-generation robot still resident (reserved, frame RF-4) · Mentor = an old
hand among the keepers · Passer-Through = a robot traveling Hwy 37 in the light months · Neighbor = the one neighbor on the highway, the
launching community.

### Panel A · 1 — The Child

- **Casting.** A child in the life-stage sense **cannot be cast**: no human may be present (frame L273; P2 row 57), the human-keyed
  childcare and schooling term is zero (P4 row 132), and no admitted line gives a robot a childhood. The nearest standpoint with the
  Child's structure (no power, living inside what others built) is **a robot made here, in her first weeks** (P3 rows 113, 163; P4 rows
  132, 194; provisional on frame AS-5). If AS-5 fails, the position cannot be cast at all. Both are results (00f L757–764).
- **101 · Objection, in voice:** *"Nobody tells me what I'm not allowed to do. I can walk out of the door; my body doesn't stop me. Out
  there, if I stand still to look up, the cold takes it out of my charge, and nobody can see how much I have left. So nothing is
  forbidden. Everything just costs, and the bill comes to me alone."* · **Kind:** addition (the Child's question returns no rule, only a
  price) · **Rests on:** spine L139 (row 12), L286–290 (CF-3); P3 L237 (row 92); P4 L209–210 (rows 91–92); P4 L278 (row 132) ·
  **Disposition: accepted**, strengthening spine row 12 and CF-3 from the newest resident's side: *in this city the first thing a made
  robot learns about the outdoors is a meter, not a rule.* Nobody forbids; the cold charges, privately.
- **102 · Objection, in voice:** *"Where can I just be, outside? Every outdoor place is a crossing between warm rooms."* · **Kind:**
  addition (a place to linger or play outdoors) · **Rests on:** P3 L277 (row 115); P4 L209 (row 91), L255 (row 118) · **Disposition:
  declined.** Peer-free test: an outdoor place to linger would replace the city's specific condition (outdoors is crossed, warmth is a
  place, spine row 12; P3 row 89) with something true anywhere. No admitted or ruled line shows the place knowingly holding this; its
  ground is the cold file's national physics, and nobody here would defend the refusal. **Characterization:** *the city has no idea of an
  outdoor place to be idle; a made robot learns the outdoors as a crossing before she can know it as a place.* What games and play are
  waits for the cultural synthesis.

### Panel A · 2 — The Lover (the position)

- **Casting:** two residents who want a life together. Canon: courtship customs differ by city and their meaning does not (frame L419,
  RF-8); kinship runs on shared experience (frame L285). The ledger's Lover row is blank in every phase (entry 5, L11; P3 row 164; P4
  row 195).
- **103 · Objection, in voice:** *"Where would we actually go? Every warm room is a shared room. Outdoors charges us to stand still
  together. If we want a room to ourselves, we pay for its warmth, and that warmth is spent on two instead of on many."* · **Kind:**
  addition · **Rests on:** P4 L207 (row 89, the warm rest room as the commons, candidate), L208 (row 90: "A resident who keeps warm alone
  pays from her own stock"), L255 (row 118); physiology L484–491 as P3 row 89 carries it · **Disposition: accepted, as a panel-derived
  candidate (PROPOSED):** *privacy here is priced in warmth, not in space.* A pair alone pays what the commons spends once for many. No
  layout exists (P4 row 138), so no private room is placed or counted; courtship's custom stays the cultural synthesis's (Q-101).
- **104 · Objection, in voice:** *"And if one of us loves a human, that love can't come here at all."* · **Kind:** addition · **Rests
  on:** P2 L250 (row 92); P4 L244 (row 116); frame RF-11 · **Disposition: noted.** Reserved by the pass (frame RF-11; P2 RF-2); whether
  any resident has a human partner is not written (frame SP-2).

### Panel A · 3 — The Parent

- **Casting: cannot be cast.** There are no children; the human-keyed childcare term is zero; "maker and made does not hold as
  parenthood" (P4 L396, row 196, physiology L418). The Parent's other notice (is the place survivable for someone who cannot give it full
  capacity?) is already covered by P4 rows 146–147 (the robot run low outdoors at the hour of rest; the stranded worker). **No comment**,
  by Rule 1: declining because the ground is covered is correct behavior (00f L622–626). **Result:** the uncastable Parent confirms P4
  row 196's blank from the outside.

### Panel A · 4 — The Ruler

- **Casting:** whoever reads the store and allocates warmth, charge and the reserve (the role P4 row 205 hands to Phase 7).
- **106 · Objection, in voice:** *"Who administers any of this? Who keeps the clock that decides when the charging places are warm? Who
  reads the store? Who orders the booked half of the science, and who could withdraw it? Your pages hand every one of those to a later
  phase. And what happens when the unbooked keepers stop? The relay and the archive lapse, and nothing above us notices."* · **Kind:**
  doubt · **Rests on:** spine L328 (row 47); P3 L392 (row 176); P4 L325 (row 161), L410 (row 205); P4 L239 (row 111) · **Disposition:
  noted.** Government and law wait for the DCI (brief §4 item 12); the forms are already handed to Phase 7. The lapse half strengthens P4
  row 111 and spine row 55 and needs nothing new.
- **107 · Objection, in voice:** *"Everything warm here came up one road in the light months. We send records and contact up and out.
  Who sends us what we burn, and who settles up?"* · **Kind:** addition (imports) · **Rests on:** spine L231 (row 32), L325 (row 44),
  L412 (row 56); P4 L231 (row 108, no price, `DR-3`) · **Disposition: noted.** Already requested (contract REQ-18, REQ-12; spine REQ-5).
  No price or unit may be written (`DR-3`).
- **108 · Objection, in voice:** *"In a lean winter, rest comes first. Cut the instruments' night."* · **Kind:** doubt · **Rests on:** P4
  L224 (row 101); spine L285 (CF-2's third order) · **Disposition: refereed** with item 119 (see *Silences, acquittals and refereed
  conflicts*).

### Panel A · 5 — The Elder

- **Casting:** a founding-generation robot still resident at the height. Robots do not age out; the founders "can still be resident"
  (frame L401–406, RF-4, reserved; P4 row 134, no day written). Cast as a role only; no history is written (`DR-16`).
- **109 · Objection, in voice:** *"You write that this city's authority on its own methods rests on documents, not on elders. I'm here.
  I relearned those methods from the papers. The station's half rests on paper; ours rests on me."* · **Kind:** inconsistency (as the
  Elder stands) · **Rests on:** spine L178 (row 21's third order); am. row 139 as P4 L240 carries it (row 112: the relearning narrowed to
  the station's program) · **Disposition: refereed** with item 111.
- **110 · Objection, in voice:** *"And what am I if I stop keeping, by choice or by damage? Your free share is free only of the mandate.
  Every free worker sits in a sector. A keeper who has stopped has no line."* · **Kind:** addition · **Rests on:** spine L157 (row 19);
  P4 L279 (row 133), L304 (row 148), L327 (row 162) · **Disposition: declined.** Peer-free test: a written place for those who stop (an
  emeritus role, a care route) would replace something specific (a free tier that is wholly sector-allocated; spine row 19's "on
  admitted lines the matter is unspeakable") with something true anywhere. No admitted or ruled line shows the place knowingly holding
  it, and nobody here would defend the refusal. **Characterization:** *the city has no idea of having been a keeper; a resident who stops
  is free on the books and placeless in the city.*

### Panel A · 6 — The Mentor

- **Casting:** an old hand among the keepers, who teaches the crossing and the instruments at the work (P4 row 125; mentor and mentee
  bonds are a canon robot institution, physiology L418 as P4 L262 quotes it).
- **111 · Objection, in voice:** *"Nobody here ever saw the station's work done. The first of us taught ourselves from paper. Everyone
  since learned from someone who learned from paper. Whatever the papers left out, I hand on faithfully, and nobody can catch it where
  only people check."* · **Kind:** doubt · **Rests on:** spine L178 (row 21); P4 L240 (row 112); P4 L262 (row 125) · **Disposition:
  refereed** with item 109.
- **112 · Objection, in voice:** *"How does anyone learn to care for us? Every robot-care technician trains about 5,000 km away, on the
  windows when travel is possible. There's one maintenance worker for about every 80 of us, and none of them learned it here."* ·
  **Kind:** addition · **Rests on:** P4 L215 (row 97), L232 (row 109), L295 (row 144), L307 (row 151) · **Disposition: accepted**,
  strengthening P4 rows 109 and 151: *the city teaches its crossing at the work and cannot teach its own care.* The vacancy in robot care
  that opens in the dark (P4 row 151) is the sharpest form of this, and it stays provisional on the closure's length (E5, E12).

### The Passer-Through

- **Casting:** a robot traveling Hwy 37 in the light months, in a single day (P3 rows 103–110; P4 rows 115, 131). No human can be cast
  (P3 row 114).
- **What she sees:** a town on a rise too slight to see, where the plane is the town; a skyline made entirely by the city; robots in
  coats walking and never standing, with no breath in the cold air; warm, lit rooms; the upkeep season's work; a city that goes quiet at
  an hour the sky does not mark (P3 rows 104–109, 152; P4 rows 84, 193).
- **113 · Objection, in voice:** *"I came up the road from one end and I'll leave by the other. Your pages say every route in runs
  through the one neighbor. Erratum 11 says the road reaches you from both ends. So which end did I come in by, and what did I see
  first?"* · **Kind:** inconsistency · **Rests on:** P2 L204–207 (row 75: "Every written route in runs along Hwy 37: the founding launch
  … and the way in through the one neighbor"); P3 L183 (row 71), L256 (row 104: "There is one way in, through the one neighbor on the
  highway"); spine L227 (row 28: "on Hwy 37 between two direct neighbors"), L231 (row 32); erratum 11 (07 L124) · **Disposition:
  accepted.** The corrected statement governs ("one road, Hwy 37, reaching the city from both ends; the founding launch came through the
  one neighbor"). Erratum 11 lists P4 lines only; P2 row 75 and P3 rows 71 and 104 carry the same wording and are not on its list
  (Q-102). This changes no texture row: the approach across a flat plane holds from either end.

### The Neighbor From Across the Line

- **Casting:** the one neighbor on the highway, the launching community (P2 rows 51, 62; spine row 20), by role, unnamed (contract Q-1
  open). It speaks of relation only.
- **114 · Objection, in voice:** *"We launched you along the highway. Our engineers and yours staffed the outpost together and shipped
  chambers across the region. You call that your oldest working tie. Then, at your height, you write nothing that moves between us. What
  flows now, and which way?"* · **Kind:** addition · **Rests on:** spine L177 (row 20), L227 (row 28), L231 (row 32); P2 L179 (row 62),
  L325 (row 118) · **Disposition: noted.** The volume and contents are already requested (contract REQ-12); relations are Phase 5's.
- **115 · Objection, in voice:** *"Your culture came through us. Our stock was the channel."* · **Kind:** doubt · **Rests on:** P2 L221–222
  (rows 77–78) · **Disposition: rejected.** The pass's own lines say the founders' stock is 3 of 24 rows, the channel is a minority of
  the stock present, and "the culture has to be the city's own" (P2 row 78; spine row 33). Only the launching stock is written as
  launched from the neighbor, as relation, and the neighbor's culture is not read. The Neighbor's bias is the instrument, and here it
  overreaches (Rule 2).
- **116 · Objection, in voice:** *"And you never say how long your founders lived with us before the launch, or how the founding stock
  that didn't come through us reached you at all."* · **Kind:** addition · **Rests on:** P2 L206–207 (row 75), L221 (row 77; P2 RF-7,
  REQ-2) · **Disposition: noted.** Histories wait (`DR-16`); the route is already requested (P2 REQ-2, Q-17).

### The Lover faculty's question — *is this place alive, and could anyone love it?*

- **Where the beauty is, on these files:** the sky with one's own eyes (the noon glow in the shoulder weeks, the moon, the midwinter dark;
  P3 rows 61, 110; P4 row 120); a city with no evening in the light months (P3 row 106); the nightly dream, the one free escape (P4 row
  119, read with E9: the city dreams at the hour its clock sets, one night or several); leisure owed to nobody (P4 row 117); devotion as
  chosen time (P4 row 121, form waiting); work and pastime meeting at the same instrument (P4 row 126, candidate).
- **Could anyone love it?** Yes, and the pass already names who: the one who stands still outside to look up, and pays from her own
  reserve (spine CF-3; P4 rows 110, 120: "The place's most beautiful thing is the one leisure that costs most to take").
- **117 · Objection, in voice:** *"Where is the joy indoors? You've written the warm room as where everyone gathers, and not one thing
  they do there."* · **Kind:** addition · **Rests on:** P4 L248–250 (the CST note), L255 (row 118), L259 (row 122) · **Disposition:
  noted**, a waiting topic: what people do in their free time is the cultural synthesis's (`DR-140` item 2; P4 L248–250). Sent on.

### Outsider archetype (`DR-145` item 6), kept as data about this place only

- **Casting:** a human mourner from outside, who wants to stand at the early humans' graves. She does not live here and cannot. No one is
  named, and no other place is named.
- **118 · Objection, in voice:** *"My people's dead are in your ground. Let me in to stand there once."* · **Kind:** addition · **Rests
  on:** P2 L248 (row 90), L249 (row 91: "the city at its height holds the burial ground of a population it can never admit"); P3 L263
  (row 111) · **Disposition: unmet.** Peer-free test: a visitor route would replace the site's absolute gate (spine row 58: "nowhere at
  all", earned on physics) with a visiting regime that could be true anywhere. **The line that shows the place knowingly holding it:**
  the ban "stays a safety measure, never a memorial or a punishment", with "the early deaths … the experience behind the ban" (`DR-148`
  item 3, `DEC-1201`, as P2 L248 carries them), with physiology L379's "settled protective policy" (frame L322). Both are rulings or
  canon, not the pass's coinage. *The ruling's text was not read at source; it is on no list of mine (REQ-103).* **Characterization:**
  *the city keeps the dead of a people it will never let in, and knows why.*

### Selective panels pulled in

**Panel B, the Life Arcs**
- **119 · The Mage** (*is there anything here worth a life, and how would someone give one?*): **yes, plainly.** It is the unbroken
  record, given in charge spent standing still (spine rows 17, 55; P4 rows 110–111). *In voice:* "The record is worth it. Don't cut the
  night." · **Kind:** doubt (against 108) · **Disposition: refereed** with item 108.
- **The Crone** (*is there a dignified way to stop here?*): **a silence.** No passage out of work is written. Robots do not age out, the
  record "resents" rest (P4 row 149), and the only stops written are running dry (P4 row 107) and death (reserved). Recorded with item
  110.
- **The Maiden** (*can a young person separate here?*): **a silence.** The road opens in the light months, but leavers are unwritten
  (P2 row 97: "Unknown, not absent").
- **The Hero arc and the King arc:** **silent.** No line says what proving oneself is here, and no powerful person is written (spine
  row 47).

**Panel C, the Shadows**
- **120 · The passive shadow** (*where can someone hide, by never acting?*): *"Be free on the books. The free tier is sector-allocated,
  so a resident outside every sector is counted and placed nowhere, and no one asks."* · **Rests on:** P4 L376 (row 191 (e)), L279 (row
  133) · **Disposition: accepted**, strengthening P4 row 191 (e) and spine row 19. A different corner from item 110 reaches the same gap
  (see the four-corner check).
- **121 · The aggressive shadow** (*who holds power nobody checks?*): *"Whoever keeps the clock sets when the warmth is spent. Whoever
  reads the store decides what's shed. Nobody wrote who either is."* · **Rests on:** P3 L332 (row 146); P4 L201 (row 83), L224 (row 101),
  L410 (row 205) · **Disposition: noted** (Phase 7; law waits for the DCI). **Conditional:** guilty if one hand keeps both the clock and
  the store (RF-104).

**Panel D, the faculties (the King faculty and the Lover faculty are named as faculties throughout)**
- **122 · The Denying "Innocent" One** (*what does this place refuse to know that it already knows?*), picked as the charge most suited
  to a city that keeps everything. **Redirect:** the city is written as keeping every record, and no line keeps a record of who warms
  it. *"You keep a catalog of the sky and none of your own supply."* · **Rests on:** spine L325 (row 44), L412 (row 56: "under-reporting
  is the expected shadow"); P3 L326 (row 140) · **Disposition: noted, conditional** (RF-102). Guilty only if the later phases find the
  city holds no record of its supply while it records everything else. The pass names the silence as its own, and that is not denial.
- **123 · The Masochist** (*where does this place absorb harm and call it virtue?*): **the literal charge fails.** Nobody here calls the
  cost a virtue. **Redirect:** the cost is absorbed and called *the job* (P3 row 153; P4 row 191 (d): "it reads as the job") ·
  **Disposition: accepted**, strengthening P4 row 191 (d) and P3 row 153.
- **The Detached Manipulator:** **not guilty.** The private reserve is unseen by physics, not withheld by anyone (spine row 12).
  **Conditional:** guilty if a check-in form (Phase 7; P4 row 107) keeps residents' reserve readings with a keeper who does not share them.
- **The Impotent Lover** (*what has gone dead?*): **not guilty.** The city reads as competent, but not as joyless: the sky, the dream
  and chosen time are alive (the Lover faculty's question, above). **Conditional:** guilty if the cultural synthesis writes the warm
  rooms only as charging and economics (RF-103).
- **The King faculty** (*does this place bless anyone?*): **a silence.** No mechanism of recognition is written. Recognized tenure and
  the log stay comparables only (P4 row 14; Step 3 Q-28). "The named trades are visible; the warmth cost under them is not" (P4 row 106).
  Sent on to Phases 6 and 7; not an objection.

**Panel E, the precursors**
- **124 · The Hero** (*what limitation does this place refuse to acknowledge, and what will call it to account?*): **the maturity test,
  run on the pass's own lines.** *Knowing its limitations:* **yes.** In a lean season, rest is protected and the record's work is shed
  first (P4 row 101). *Getting the help it needs:* **not in the dark.** Help comes "overland on a closed road or not at all" (P4 row 153;
  the closure's season canon, E5). That is a limit of geography, not denial. · **Disposition: accepted**, strengthening P4 rows 101 and
  153: *the city knows its limit and cannot call for help through half its year.*

---

## The Passer-Through's result

**PASS.** She sees a legible face: a flat town under an instrument skyline, robots walking in coats with no breath, warm rooms, upkeep,
and a city falling quiet at a clock's hour in daylight (P3 rows 104–109, 152). She does **not** see the shadow. Stillness's cost is
private
(spine row 12), the keepers' cold rooms read as work, the resident outside every sector is invisible, and the dark streets of the polar
night (P3 row 157) fall in the season the road is closed (E5), when she cannot come. Her one objection is an inconsistency of the
writing (item 113), not a failure of discoverability.

## Silences, acquittals and refereed conflicts

**Refereed: the Elder (109) against the Mentor (111).** *The Elder is right* that if founders are resident, the city's own practice has
living elders, so authority does not rest only on documents. *The Elder overreaches* in claiming the station's half: that was relearned
from paper by everyone, the Elder included (am. row 139). *The Mentor is right* that a paper-born method passes mentee to mentee carrying
whatever the papers omitted (P4 row 112). *The Mentor overreaches* in implying no one can catch it: where the sky referees, relearning
holds (Step 3 rows 21–26 as P4 row 112 carries them). **Settlement (PROPOSED, conditional on frame RF-4):** *the station's half of the
city's practice rests on paper and is carried by teaching; the city's own half may rest on living founders. The seam runs through the
teaching, and it shows only where nothing outside the keepers checks the work* (RF-101).

**Refereed: the Ruler (108) against the Mage arc (119).** *The Ruler is right:* rest is protected first, because the imposed cost fails
at once and in bodies (spine row 54; P4 row 101). *The Ruler overreaches* by treating the record's night as costless to cut: a night not
observed is lost for good (spine row 54, "Recoverable? no"). *The Mage is right* that the record is the thing worth a life here (spine
row 55; P4 row 111). *The Mage overreaches* by asking the city to spend rest on it. **Settlement (PROPOSED):** *in a lean winter the city
saves its residents by cutting the one thing its devoted would spend themselves on, so a lean winter is when that devotion is most likely
to go out alone and pay for itself from a private reserve* (spine CF-3; P4 rows 101, 110). The last clause is an inference from those
rows and is held as a candidate.

**Silences recorded:** the Crone, the Maiden, the Hero arc and the King arc (above); the King faculty (above); **the Parent, which could
not be cast** (above). Every silence is "none is sited here", never "none is possible here".

**Acquittals:** the Detached Manipulator (not guilty; conditional, above); the Impotent Lover (not guilty; conditional, RF-103); the
Masochist's literal charge (fails; redirected, item 123).

## The four-corner check

The objections came from distinct directions: **a price in place of a rule** (Child), **privacy as warmth** (Lover), **authorship of
administration** (Ruler), **memory against paper** (Elder), **transmission of care** (Mentor), **the road's two ends** (Passer-Through)
and **relation's flow** (Neighbor). **One real convergence across opposed corners:** the Elder (110: the one who stopped) and the passive
shadow (120: the one who never acted) share nothing in standpoint. One is past contribution, the other is avoidance. Both land on the
same gap: *the free tier is sector-allocated, so a resident outside the function is counted and placed nowhere* (spine row 19; P4 rows
133, 148, 191 (e)). That is the strongest signal this run gives that the gap is real. **One collapse avoided:** the Parent's
survivability question would have repeated P4 rows 146–147 and stayed silent (Rule 1). **Softening check:** the Neighbor (115, rejected)
and the shadows (121, 122) still bite; neither was written toward the pass.

## Panel-derived findings, PROPOSED

| # | Finding | Tag |
|--:|---|---|
| 125 | **Privacy is priced in warmth, not in space:** two residents alone together pay for the warmth the commons spends once for many (item 103) | panel-derived (candidate; rests on P4 rows 89–90, 118; no layout) |
| 126 | **In this city the first thing a made robot learns about the outdoors is a meter, not a rule** (item 101) | strengthens spine row 12 and CF-3; P4 row 92 |
| 127 | **The city teaches its crossing at the work and cannot teach its own care** (item 112) | strengthens P4 rows 109, 151 |
| 128 | **The station's half of the practice rests on paper and is carried by teaching; the city's own half may rest on living founders** (refereed 109/111) | strengthens spine row 21; P4 row 112; conditional on frame RF-4 |
| 129 | **A lean winter cuts the thing the devoted would spend themselves on** (refereed 108/119) | strengthens spine CF-2's third order; P4 rows 101, 110 (last clause a candidate) |
| 130 | **The city knows its limit and cannot call for help through half its year** (item 124) | strengthens P4 rows 101, 153 |
| 131 | **The city keeps the dead of a people it will never let in, and knows why** (item 118, unmet) | strengthens P2 rows 90–91, 103 |
| 132 | **The cost is absorbed and called the job** (item 123); **free on the books, placed nowhere** (item 120) | strengthens P4 row 191 (d), (e); P3 row 153; spine row 19 |
| 133 | **The road reaches the city from both ends** (item 113): the wording of P2 row 75 and P3 rows 71, 104 follows erratum 11 | a wording correction for Step 9, not a finding (Q-102) |

## The standout

**Not checkable on this list:** Step 5's named standout is not on my list, so I cannot say whether the panel changes it (handed to R4).
The nearest admitted statement is the spine's named axis (spine L446: *"The cold keeps what lies still for nothing; the keepers, and
everything that must keep running, cost."*). **On R1's files the panel strengthens that axis and does not move it.** Items 101, 112, 123,
124 and the 108/119 settlement are all the axis's cost side as residents meet it. Item 103, privacy priced in warmth, is the one
panel-derived addition to it.

### The Lover faculty, late

`Late Lover-faculty verdict (R1): alive in its sky and in its nightly dream, and lovable at a price: the place's beauty is the one leisure that costs most to take, paid from the lover's own reserve, and what joy looks like indoors waits for the cultural synthesis.`

**Beside the pass's earlier readings** (ledger L18): Phase 2 not assessed; Phase 3 blank (split: B offered row 110, the sky; C offered
row 92, the one who stands still to look up; P3 row 171, Q-23); Phase 4 row 120, "the resident who goes out in her free hours to watch
the sky … and pays for standing still", **held, not counted** (P4 row 202, Q-19). Phases 6–9 hold candidates (ledger r61, r77, r68,
r38), none opened here. **The late verdict agrees with the Phase 3 C reading and the Phase 4 candidate**, and it adds the nightly dream
(P4 row 119) as the free half. Phase 6 "row 136", named in the brief, was not opened (REQ-101).

## Counts by disposition

| Disposition | Count | Items |
|---|--:|---|
| accepted | 7 | 101, 103, 112, 113, 120, 123, 124 |
| noted | 8 | 104, 106, 107, 114, 116, 117, 121, 122 |
| rejected | 1 | 115 |
| refereed | 4 | 108 with 119; 109 with 111 (two conflicts) |
| unmet | 1 | 118 |
| declined | 2 | 102, 110 |
| **total** | **23** | positions with no comment: the Parent (uncastable); silences: Crone, Maiden, Hero arc, King arc, King faculty |

**The one `unmet`'s ground:** `DR-148` item 3 and `DEC-1201` (the ban stays a safety measure, with the early deaths as the experience
behind it), as P2 L248 carries them, with physiology L379 (frame L322). It is reported with its ground and is **not a measure of the
place.** The two `declined` are grounded only in national physics and in the pass's own lines; nobody here would defend them.

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| 134 | **R4** | Merge items 101–124 with R2 and R3. Check whether R2 or R3 cast the Child, Parent or Elder differently, and whether either finds the outsider archetype's `unmet` ground at source | the panel |
| 135 | **R4** | Compare the panel with Step 5's named standout (not on this list) | The standout |
| 136 | **R4** | Settle the Phase 6 Lover-faculty reading: the brief's "row 136" against the ledger's "r61" | REQ-101 |
| 137 | **Step 9** | Apply erratum 11's corrected wording to P2 row 75 and P3 rows 71, 104 (and spine row 32's "the way in runs through the one neighbor"), which carry the same claim and are not on its source list | item 113; Q-102 |
| 138 | **Step 9** | Apply erratum 7's correction to P2 L324 (row 117, "upkeep as the commonest day") and P3 L388 (row 172, "Upkeep as the commonest work"), which carry the wording erratum 7 corrects and are not on its source list; P3 L344's reading is the one erratum 7 adopts | reading note; Q-103 |
| 139 | **Step 9** | Panel-derived candidate 125 (privacy priced in warmth) to the Lover-position cell, if adopted | Q-101 |
| 140 | **Terminal check** | Whether "privacy priced in warmth" and "a meter, not a rule" are true only here; that is a comparison, so it is run only at the terminal check | items 101, 103 |

## Questions for the developer (PROVISIONAL)

- **Q-101.** Adopt "privacy is priced in warmth, not in space" (item 103) as a panel-derived candidate for the Lover position?
  *Recommended:* yes, at candidate standing, conditional on the warm-room commons (a candidate) and on no layout; courtship's custom
  stays the cultural synthesis's.
- **Q-102.** Extend erratum 11's corrected wording to P2 row 75, P3 rows 71 and 104, and spine row 32? *Recommended:* yes, at Step 9.
- **Q-103.** Extend erratum 7's correction to P2 row 117 (L324) and P3 row 172 (L388)? *Recommended:* yes, at Step 9, keeping P3 L344's
  wording ("the commonest working texture") as the model.
- **Q-104.** Record the Child as uncastable in the life-stage sense and cast its structure as a made robot's first weeks (provisional on
  AS-5)? *Recommended:* yes. If AS-5 is overturned, the Child is uncastable outright, and that is a result.
- **Q-105.** Record the Parent as uncastable rather than voicing it as an outsider archetype? *Recommended:* yes. A forced outsider
  Parent would speak for no dependent this place has.

**Reserved findings**
- **RF-101.** If the founding generation is resident (frame RF-4), the city's own practice has living elders and only the station's
  half rests on paper (settlement 109/111). Reserved with frame RF-4; histories wait (`DR-16`).
- **RF-102.** The Denying "Innocent" One's redirect: the city keeps every record but none of its own supply. Guilty only if later phases
  confirm it (item 122).
- **RF-103.** The Impotent Lover's condition: guilty if the cultural synthesis writes the warm rooms only as charging and economics.
- **RF-104.** The aggressive shadow's condition: one hand on both the clock and the store would be unchecked power (Phase 7; DCI).

**Requests**
- **REQ-101.** The path and line of Phase 6's Lover-faculty reading. The brief says row 136 and the ledger says r61; no admitted line
  gives the file's path, so it was not opened.
- **REQ-102.** Re-verify 00f's pin. Its own L16–19 demand it, and the pin is not on an admitted line (L3 is withheld).
- **REQ-103.** Check item 118's `unmet` ground at source: `DR-148` item 3 and `DEC-1201`, which reach this reader only as P2 L248 carries
  them.

---

*Note on the PROOF blocks:* entry 9's middle line names two origin nations, so its block is placed first and is followed by the EXEMPT
line. The other ten blocks follow in list order, and nothing follows the last QUOTE line.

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
QUOTE: **Placement:** after Gates 0–9, before the standout is finalized.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md
LRANGE: FULL
LINES: 302
L1: # Review Panel — Full Text Quick Reference (Step 8 / Gate 10)
LMID: manifesting."* **Applied: never ask whether a district has a shadow. Ask how this district's shadow manifests.**
LLAST:   prone to softening, since both are written to be unwelcome; check periodically that they still bite.
QUOTE: **Rule 0 — a negative result is a result**, not a discard.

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
QUOTE: **Rule 1 — A position with nothing to say must say nothing.**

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
QUOTE: **A robot-only city, with human presence forbidden by settled protective policy.**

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
QUOTE: A resident who keeps warm alone pays from her own stock
