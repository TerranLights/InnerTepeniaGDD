# Reader C — Kunlun, ULM Step 2 amendment, Stage B1, G7 group 2 (K03, K04, K05)

## 0 · Reading log
- Output file created first, with Write. Brief read in full.
- List file read with Read: 7 entries, matching the brief's §0 item 3 (paths and spans agree). Brief and list do not disagree.
- Entry 1 (`00_RUNBOOK.md` :: 2540-2568,2614-2624) read, one Read per span. Admitted set 29 + 11 = 40 lines. First line 2540 "# Step 2 — Build the spine"; middle (20th) = L2559 "   > other quarantined them. **Never report..."; last L2624 "it.**" (checked with sed).
- Entry 2 (`02_Generators_Capability_and_Symbols.md` :: 106-124,240-309,357-424,571-636) read, one Read per span. Admitted set 19 + 70 + 68 + 66 = 223 lines. First L106 "# 2. The generator stack"; middle (112th) = L379 "A location's function is what it is *for*..."; last L636 is BLANK (checked with sed; file is 806 lines).
- Entry 3 (`02_Spine.md`, FULL) read in three Reads (1–260, 261–520, 521–762). `wc -l` = 762, last byte a newline, so 762 lines. First L1 "# Kunlun — ULM Step 2: the spine..."; middle (381st) = L381 "     conditions their work needs.** On the cost-dominant..."; last L762 "| SP-24 | **The EXEMPT mark on entry 10's..." (checked with sed). Spine anchors: G7 rows 24–27; list (a)–(g) at L203–216; shape rows 51–52; named axis row 64; addresses rows 56–61.
- Entry 4 (`02.1_G7_Unit_Kunlun_K03.md` :: 52-329) read in one Read (allow_large). Admitted set 278 lines. First L52 "## Claims tested"; middle (139th) = L190 "| # | Practice | Picks and lines |..." (convergence table header); last L329 "---" (checked with sed). K03 picks: #7, #8, #13, #14, #15, #21. Items 1–103; RF-1–13; REQ-1–7; Q-1–11.
- Entry 5 (`02.1_G7_Unit_Kunlun_K04.md` :: 64-387). **Deviation from standing line 2, stated:** the single span exceeded the Read tool's size limit (two whole-span attempts refused, no content returned), so it was read in three consecutive Reads, 64–173, 174–280, 281–387, all inside the span, nothing outside it. Admitted set 324 lines. First L64 "## Claims tested"; middle (162nd) = L225 "| MV-5 | **List (b), CF-4 and row 13**..."; last L387 "---" (checked with sed). K04 picks: #9, #10, #11, #12, #50, #51. Rows U-1–U-40; CV-1–16; MV-1–16; HF-1–16; RF-1–17; REQ-1–4; Q-1–14.
- Entry 6 (`02.1_G7_Unit_Kunlun_K05.md` :: 63-414). **Same deviation, stated:** after entry 5's refusals, read directly in three consecutive Reads inside the span (63–172, 173–282, 283–414), nothing outside it. Admitted set 352 lines. First L63 "## Claims tested"; middle (176th) = L238 "  `DR-140`) or a prior people. The funerals..."; last L414 "---" (checked with sed). K05 picks: #16, #17, #18, #19, #20, #78. Items 1–115; HF-1–18; RF-1–15; REQ-1–7; Q-1–20.
- Entry 7 (`DEVELOPER_RULINGS_LOG.md` :: 2095-2121) read in one Read. Admitted set 27 lines. First L2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1..."; middle (14th) = L2108 "| | |"; last L2121 "| **Files** | `Cities/Research_Logs/DECISIONS..." (checked with sed).
- No graph-tool hook notice appeared in any tool result in this session; had one appeared, it would have been disregarded under `DR-145` item 2, with `DR-6`.
- Every PROOF field below was compared read-only against the sed output and the Read display before hand-back.

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED |
| 3 | `…/Kunlun/02_Spine.md` | FULL, 1–762 | ✅ OPENED (not rewritten) |
| 4 | `…/Kunlun/02.1_G7_Unit_Kunlun_K03.md` | 52–329 (278 lines) | ✅ OPENED |
| 5 | `…/Kunlun/02.1_G7_Unit_Kunlun_K04.md` | 64–387 (324 lines); three Reads, size limit | ✅ OPENED |
| 6 | `…/Kunlun/02.1_G7_Unit_Kunlun_K05.md` | 63–414 (352 lines); three Reads, size limit | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines; `DR-147` to `DR-149`) | ✅ OPENED |

**Generators used:** **G7** only, the real-world inspiration generator, as the contract's G7 row (`00.1_Step_MINUS-1_Input_Contract.md` L250)
admits it, cited as the spine cites it (spine L88); this piece synthesizes the group's researched G7, it does not re-run G2, G3, G4, G5
or G8, which enter only as the spine's own rows. G1 not opened (`DR-8`).
**Not opened:** the units' provenance tables; the research logs (R1, R2), cited only as the unit rows cite them; the candidate list, the
spec, §22 of the industry sheet, the address axis (`02` L425–556), the physiology file, the culture, megasheet and vision files,
`Test_Runs/`, the memory folder, the graph output. **Exposure:** entry 7 (L2099, L2102) and entry 2 name nations and other locations;
read as canon or method only, nothing carried. The national tower is not named anywhere here.
**Pick key** (real-world places, named once; tables cite the number): #7 Paranal and its Residencia · #8 Cerro Tololo and La Silla ·
#13 Pic du Midi de Bigorre · #14 Lick Observatory · #15 Mount Wilson Observatory · #21 Special Astrophysical Observatory · #9 Sphinx
Observatory, Jungfraujoch · #10 Sonnblick · #11 Ben Nevis Observatory · #12 Mount Washington Observatory · #50 First International
Polar Year, far-north stations · #51 International Geophysical Year and World Data Centers · #16 Roque de los Muchachos and the La Palma
Sky Law · #17 Flagstaff (Lowell Observatory) · #18 Green Bank (Radio Quiet Zone) · #19 Karoo astronomy advantage areas · #20 Sutherland
(SALT) · #78 Aoraki Mackenzie reserve and Mt John.

**How to read the tables.** "Standing" is the unit file's own: *unqualified* (written as a contribution with no qualifier), candidate,
conditional (K05's (i) what is observed, (ii) robot sight and emission, (iii) layout), provisional, UNVERIFIED-leaning, divergence
stated, support only, does not apply. Nothing is promoted. Unit rows are written `K03 row N` (items), `K04 U-N`, `K05 row N`; research
lines are given where the row's claim turns on one. The labor figure throughout is `DR-147` item 1's §22 (26.2% mandated, 43.6% free),
quoted from the ruling and unread at source (REQ-201).

## Group G7 profile by quadrant

### STRENGTH

| # | Contribution to Kunlun (as the unit files write it; merged where the same) | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 201 | **One envelope keeps warmth in and light in:** the boundary that keeps the cold out can keep the city's light off its instruments' sky; inside is free, only spill counts. Humidity half not taken. | K03 row 7 unqualified (size held for a layout); K05 row 54 conditional (i–iii), physical inference | K03 row 7 (R1 L31, L53–54); K05 row 54 (R1 L418) | Row 2, CF-2 ADDS; row 8 SUPPORTS; row 49 ADDS (candidate); CF-1 ADDS; row 6 NARROWS (K03) |
| 202 | **The site's condition is the asset, kept by restraint, not extraction;** many series run in it at once and the instruments, not the keepers, watch. | unqualified; counts once with G2 (row 2) and G3 ("records") | K04 U-1 (R2 L25); K05 row 42 | Rows 2, 14 SUPPORTS; CF-3 ADDS (U-1) |
| 203 | **No outside party contests the ground, the hour or the sky;** on admitted lines the only ground-level interference is the city's own, so its protection is self-discipline, not diplomacy. | K05 row 7 unqualified; rows 21 and 43 narrowed in Round 3; K03 row 15 does not apply as an outward defense (divergence stated) | K05 rows 7, 21, 43; K03 row 15 | Rows 1, 2, 10 ADDS; row 13 SUPPORTS; rows 59, 64 SUPPORTS; list (f) ADDS (K03) |
| 204 | **A height serves sky and signal at once;** a summit becomes a relay node. | unqualified; counts once with G2/G3; bearing on `DR-147` item 2(a) held (K04 Q-2) | K03 row 22; K04 U-3 (R2 L28) | Rows 2, 13, 14, 28 SUPPORTS; row 18 ADDS; row 49 ADDS (corridors, candidate) |
| 205 | **A kept record becomes a service others route their day by;** those at the far end are the ones who notice a lapse at once. | unqualified; counts once with G3 | K04 U-22 | Rows 14, 28 SUPPORTS; row 17 ADDS |
| 206 | **Keepers resident beside the instruments, for long tenures,** carry the site's continuity. | unqualified | K03 row 28 | Row 14 SUPPORTS; row 9 SUPPORTS |
| 207 | **Observing moves indoors or to the instrument; the tending trade stays at it,** so the outdoor cost falls on a named trade, not the observer. | unqualified | K03 row 40 (R1 L552); K04 U-1 (in part) | Row 12, CF-3, list (e) NARROWS (K03); CF-3 ADDS (U-1) |
| 208 | **Practice formed at the instrument, by working beside practitioners, not at a school;** written rules carry the program, training carries the practice. *K05 places its row in DEFICIT (K05 Q-15).* | K03 row 29 unqualified; K04 U-28 narrowed; K05 row 45 unqualified | K03 row 29 (R2 L320); K04 U-28; K05 row 45 (R2 L298) | Row 25 NARROWS (K03) / SUPPORTS (K05); row 59 capacity half weakly SUPPORTS (U-28), NARROWS (K05); list (d) |
| 209 | **A keeping done by disposition is carried through its order's lapse by a body beyond the parent** (an association, volunteers, a board outside the government). *K04 U-14 gives the same mechanism under STANDING COST.* | unqualified, all conditional on §22 (REQ-201); K04 U-23 partly UNVERIFIED | K03 row 34; K04 U-8, U-23; K05 row 62; (K04 U-14) | CF-4 SUPPORTS/ADDS; row 47 ADDS (an author of the keeping); row 55 SUPPORTS (K05), NARROWS (U-23: need not fail); spine row 65 answers part (K03) |
| 210 | **The settlement is the instruments' household:** one account keeps roads, water, snow and instruments. | unqualified; counts once with G3 | K03 row 39; K05 row 33 (R2 L222) | Rows 13, 14, 33 SUPPORTS; row 56 ADDS a candidate "in itself" part for utilities other than power; row 43 ADDS a candidate payer (K05 Q-11) |
| 211 | **The record outlives its station and comes back to a later reader** (values, not practice: see row 237). | unqualified | K04 U-16 (R1 L207) | Rows 20, 21, 37, 55, 64 SUPPORTS; row 59 SUPPORTS (values), NARROWS (practice) |
| 212 | **Copies kept in more than one place guard a record against loss;** an archive answers outward. | candidate (the archive's place in a pair) | K04 U-32 (R1 L398) | Row 13 ADDS (candidate); rows 1, 14, 55, CF-9 SUPPORTS |
| 213 | **Those who work while the city rests keep a shared, dim hour of their own** (mechanism only; no food). | unqualified; one leg UNVERIFIED | K03 row 14 (R1 L161; R1 L154 UNVERIFIED) | Row 18, spine RF-13 ADDS |
| 214 | **A house built for two rhythms:** rest separated, one room shared. | candidate for row 10 | K03 row 33 | Row 10 ADDS; row 17, spine RF-13 SUPPORTS |
| 215 | **A shared interior as the commons:** gathering follows warmth. | unqualified; rests on inference (K03's own note) | K03 row 8 | Row 8 SUPPORTS; row 49 ADDS (candidate) |
| 216 | **An observing program's timetable as the clock; the layout follows the instruments.** | unqualified (placement split in K04's provenance, not on this list) | K04 U-27 (R1 L343, L357) | Row 10 SUPPORTS, ADDS a candidate for who keeps the clock; row 57 SUPPORTS; row 32 ADDS |
| 217 | **The clock-kept night can also carry the dark.** | unqualified | K05 row 23 (R2 L125) | Row 10 ADDS |
| 218 | **A national body pays for the instrument's conditions, not its work.** | a reading to test against §22 | K05 row 8 (R1 L38) | List (b), CF-4 NARROWS (K05 Q-6) |
| 219 | **A keeping can settle into identity, no longer argued over.** | candidate; Phase 6 only; not counted in-run | K05 row 22 | Rows 37, 73 SUPPORTS |
| 220 | **A protection made for research alone;** no visitor economy competes. | unqualified | K05 row 61 | Row 13 SUPPORTS |
| 221 | **One approach is easy to keep dark** (Hwy 37, through the one neighbor on the highway). | unqualified; one leg UNVERIFIED | K05 row 63 | Row 32 ADDS |
| 222 | **Hands for work whose question is set elsewhere.** | provisional (K04 Q-1; Step 1 RF-5 governs) | K04 U-2 | Row 14 ADDS; row 58, CF-9 SUPPORTS |
| 223 | **Under pressure, supply follows the work the authority needs, and the station's own research stops.** | provisional, first order | K04 U-9 (R1 L121) | Row 13 ADDS a pressure case; row 14 SUPPORTS |
| 224 | **No local power also means no local combustion beside the instruments.** | provisional | K04 U-10 (R1 L139) | Row 7 ADDS a both-are-true face |
| 225 | **Contact and quiet can share the site if separated by band and power;** direction cannot separate them (both point up). | conditional (i) | K05 row 34 | Rows 13, 18 ADDS |

*Does not apply (STRENGTH):* K03 row 15 as an outward defense (carried inside row 203). K04, K05: none placed in this quadrant.

### DEFICIT

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 226 | **Everything the site runs on, and help, comes up one line from outside;** the parent's remedy takes a physical form (a tie line); a stock bridges a cut. The local-sun step does not carry through the polar night. | unqualified; the 2017 grid tie UNVERIFIED | K03 row 9 (R1 L33, L37); K04 U-4 (R1 L47; R2 L44) | Rows 7, 15, 30, 32, 38, 44, 56 SUPPORTS; row 15 ADDS (a reason for local repair); spine RF-8 SUPPORTS |
| 227 | **The record breaks where the keepers' material supply breaks,** not where the work or the sky breaks. | unqualified | K04 U-11 (R1 L120) | Row 15 SUPPORTS; CF-2's third order SUPPORTS and NARROWS (not cut by choice); row 56 SUPPORTS |
| 228 | **When energy outran the budget, the research stopped first;** contact with the outside narrowed. | unqualified | K03 row 41 (R1 L569) | Row 55, CF-2, row 56, CF-9 SUPPORTS; row 18 ADDS a risk |
| 229 | **Work its payer does not order can be stopped by the payer's decision,** judged by yield, argued and announced in advance: a decided closure. *K05 row 37 gives the deficit face under STANDING COST.* | K03 row 24 conditional on §22; K03 row 30 to be re-read against §22; K04 U-17 held to astronomy (K04 Q-5); K04 U-33 unqualified | K03 rows 24, 30; K04 U-17 (R1 L206, L235), U-33 (R2 L355) | Rows 54–55 NARROWS (K04); CF-4, list (b) NARROWS; row 13 SUPPORTS; row 56's shadow NARROWS (U-17: reported loudly, refused) |
| 230 | **The city's own light and life use up its instruments' sky:** the nearest populated area is the city itself, and no relocation is open. | K03 row 35 deficit and conflict candidate, address unassigned (K03 Q-9); K05 row 10 conditional (i–iii) | K03 row 35 (R1 L480); K05 row 10 (R1 L26, L57) | Row 2 NARROWS (K05 Q-8); CF-2, row 13 ADDS; list (f) ADDS; a G8-against-G3 conflict candidate (K03) |
| 231 | **No quarter of the city is far from its instruments;** the separation the picks get from height and distance is not given. | conditional (iii); K03 RF-6 reserved | K05 rows 11, 24; K03 RF-6 | Row 49, spine REQ-11 ADDS; CF-3 ADDS |
| 232 | **The overhead sky is beyond any rule the city keeps; and the city's own relay may work against its own observing.** Two objects, both standing. | K05 row 9 candidate; K05 row 44 candidate on an UNVERIFIED source, second object conditional (i) | K05 rows 9, 44 (R2 L318 UNVERIFIED) | A candidate "in the parent" address (K05 Q-7); rows 13, 18, CF-2, spine RF-13 ADDS a G7-against-G3 conflict candidate (K05 Q-14) |
| 233 | **A quiet withholds the call for help:** the still watcher outside is also unheard. | conditional (i, ii) | K05 row 35 (R1 L257) | Row 12, CF-3 ADDS |
| 234 | **The watch is always smaller than the rule;** violations accumulate unseen. | unqualified; caseload UNVERIFIED | K05 row 25 | Rows 47, 55 SUPPORTS; list (e) ADDS |
| 235 | **The first purpose has no constituency beyond the city:** with no visitors, nobody else defends the dark or the record. | K05 row 64 proposed to fold into row 55 (K05 Q-18); K03 row 37 third order, inference | K05 row 64; K03 rows 37, 64 | Row 55 SUPPORTS (lapse without a signal); row 13 SUPPORTS |
| 236 | **A practice keyed to sunrise or sunset has no daily occasion for ~264 days;** it must be ended or keyed by the clock or by the work. | K05 row 65 unqualified; K03 row 18 contrast only (custom not carried, K03 Q-6) | K05 row 65 (R2 L426); K03 row 18 | Row 4 SUPPORTS; row 10 ADDS; row 57 SUPPORTS by contrast |
| 237 | **A record recovers what was measured, not how:** use keeps the practice, the archive keeps the content, and Kunlun has only the archive. | unqualified | K05 row 46 (R2 L302); K04 U-16 (third order) | Row 21 SUPPORTS; row 59 "nowhere at all" firmer; list (d) ADDS |
| 238 | *(pointer)* Practice formed at a training base at the work (K05 row 45) is written once, at row 208. | as row 208 | K05 row 45 | as row 208 |
| 239 | **Kept is not read:** nothing in the place reads what the cold keeps. | unqualified; volume count UNVERIFIED | K04 U-29 (R1 L344) | Rows 40, 47 SUPPORTS, ADDS; row 14 NARROWS; rows 17, 55, CF-9 ADDS; row 64 a gloss |
| 240 | **Renewal is thin, and the trained leave** when conditions fall. | unqualified | K03 row 42 | Rows 35, 40 SUPPORTS |
| 241 | **Local generation near the instruments would itself be restricted,** keeping the supply's address outside the city. | unqualified; one counter-case UNVERIFIED (K05 RF-12) | K05 row 55 (R1 L419) | Row 56, spine RF-8 SUPPORTS |
| 242 | **A summit whose warmth is poor harms its residents slowly** (human-world shape only; no robot mechanism). | human-world corroboration only | K03 row 23 | Row 8 SUPPORTS |
| 243 | **No lower base:** the residents live where the instruments are; rest, observing and keeping share one site. | K05 row 12 divergence stated; K03 row 16 and K04 U-24 does not apply | K05 row 12; K03 row 16; K04 U-24 | Row 3 SUPPORTS; row 32 ADDS a reading (U-24) |

*Does not apply (DEFICIT):* K03 rows 16, 17, 36 (row 18 contrast only); K04 U-12, U-18, U-24 (divergence note), U-34. K05: none placed by
quadrant (its unplaced entries are listed after GRUDGING TOLERANCE).

### STANDING COST

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 244 | **Keeping the city's own light off its instruments' sky:** a task regenerating every dark hour, owed by everyone who lights anything and watched by a small named trade; it lapses without a signal. **A standing cost the spine does not have.** | K03 row 10 kind split (K03 Q-2), stated as the instrument's need only (K03 Q-3); K05 rows 13, 27, 66 unqualified (row 27's duties UNVERIFIED) | K03 row 10 (R1 L54, L71); K05 rows 13 (R1 L44, L50, L56–58), 27, 66 (R2 L426) | Row 55 NARROWS (the chosen half is not paid only by a few) and SUPPORTS (two kinds); row 54 SUPPORTS; row 17 ADDS; row 26, list (e) ADDS (both named and distributed) |
| 245 | **A radio quiet re-won daily against every new device,** by everyone near the instruments. | conditional (i, ii) | K05 row 36 (R1 L250; R2 L215) | Rows 17, 39 ADDS; row 10, spine RF-13 ADDS; row 55 NARROWS |
| 246 | **Every new installation is tested against the instrument; large generation is pushed away or brought in.** | conditional (i, iii) for the radio part | K05 row 47 (R1 L335, L341) | Rows 22, 39 ADDS; row 56 NARROWS (reinforced by the function); list (c) ADDS |
| 247 | **The made night is held twice:** those who keep the watch rest by the city's day, so warm rest is taken at all hours and a second quiet is kept. | unqualified; K05 row 14's room count UNVERIFIED | K03 rows 11, 20; K05 row 14 (R1 L75) | Row 10 ADDS; spine RF-13 SUPPORTS; row 8 ADDS (warmth load spread over the clock, K03 RF-7) |
| 248 | **Someone is always awake; the watch never closes, and when its order lapses those who choose it carry it.** | unqualified | K04 U-19 (R1 L205), U-30 (R1 L350); K03 rows 31(c), 37 | Rows 18, 10 SUPPORTS; row 10 ADDS a standing exception (the night keeper); rows 17, 55, CF-4 SUPPORTS |
| 249 | **Contact kept ready for unscheduled calls.** | provisional (spine REQ-9 open) | K04 U-37 | Row 18 ADDS; spine RF-13 SUPPORTS |
| 250 | **The continuity is paid by a named few who stay, and a keeper's tenure can span the record.** | unqualified; one tenure UNVERIFIED | K03 row 25 (R1 L255); K04 U-35 (R2 L355) | Rows 17, 55 ("paid by a few") SUPPORTS; row 14 (3) SUPPORTS |
| 251 | **A named, visible trade keeps the keeping's house, power and parts,** and can make its own parts on site; one trade or two (record and life support). *Station scale only (K04 Q-3).* | unqualified; chore list UNVERIFIED | K04 U-5 (R2 L24), U-13, U-25 (R2 L230); K03 row 31(e) | Row 9 ADDS; row 17 SUPPORTS; row 8 NARROWS (two objects: the rest and the plant); row 43 ADDS candidate payers; list (e) |
| 252 | **The one line is kept by a named trade, or by its user by agreement with its owner.** | unqualified | K03 row 19; K04 U-19 (roadman), U-25 (road clause) | Row 30 ADDS; row 43 ADDS; row 11 SUPPORTS by contrast |
| 253 | **A store sized to the longest cut;** where it is material, the cold keeps it for nothing and only its renewal costs. | unqualified | K03 row 26 (R2 L224); K04 U-19, U-30 (R2 L301) | Rows 1, 7, 30, 56 SUPPORTS; rows 11, 43 ADDS (clearing as a second duty); row 44 ADDS a question |
| 254 | **The instruments are kept at the outside cold, and tending them is cold work;** keeping the city's warmth off them costs. | unqualified; CF-1 bearing split, recommended a narrowing (K03 Q-11) | K03 row 43 (R1 L552) | Row 9 SUPPORTS; row 12, CF-3 ADDS; row 54 SUPPORTS; CF-1 NARROWS; row 49 ADDS |
| 255 | **In a crisis a caretaker crew keeps the systems and the science stops;** at Kunlun the imposed half has no safe state. | unqualified; 2020 restart date UNVERIFIED | K03 row 12 (R2 L29) | Rows 54–55, CF-2 SUPPORTS (K03 Q-4) |
| 256 | **The inheritance and its houses are a debt that outlasts the work:** a bequest that could not keep it; buildings needing repair; residents' systems kept while the telescopes shut. | unqualified | K03 row 31(a), (b), (d) | Row 22 SUPPORTS; rows 8, 39, 55 SUPPORTS |
| 257 | *(pointer)* A record kept by disposition, paid by a standing body of supporters (K04 U-14) is written once, at row 209. | as row 209 | K04 U-14 | as row 209 |
| 258 | **An upkeep that does not scale with use,** which a per-use accounting would not see. | UNVERIFIED-leaning | K04 U-6 (R1 L24 UNVERIFIED) | Rows 17, 39 SUPPORTS; row 43 ADDS; spine RF-11 bears on it |
| 259 | **Hosting a shared record at the host's own cost is the ordinary arrangement,** not an anomaly. | unqualified; re-read against §22 | K04 U-36 (R1 L398) | CF-4 NARROWS; row 22 SUPPORTS |
| 260 | **The authority relation shows as a recurring threat of withdrawal:** a cost of continual justification, with a deficit face. | candidate placement (K05 Q-12) | K05 row 37 (R2 L222, L245) | Row 26, spine Q-9 SUPPORTS a standing-cost reading; list (b) ADDS |
| 261 | **Protection by doing less saves charge; protection by a narrower kind of light costs it** (both-are-true, two objects). | conditional (ii) | K05 row 26 (R1 L59, L159) | Rows 8, 44, 56, CF-1 ADDS; CF-2 NARROWS |
| 262 | **A dark keyed to the end of each use,** many small nights beside the shared one. | candidate | K05 row 28 | Row 10 ADDS |
| 263 | **The way to the instruments is made dark,** and in the polar night every arrival by Hwy 37 comes in the dark. | K05 row 56 conditional (ii); K05 row 67 provisional, with row 30 | K05 rows 56 (R1 L424), 67 | Row 12, CF-3 ADDS; row 30, CF-2 ADDS |
| 264 | **The hardest season must be stayed through:** the season others leave is the season the first work needs. | divergence stated | K05 row 57 | CF-2 SUPPORTS |
| 265 | **Surface work near the instruments may have to be governed too.** | a Step 3 check; one step only | K05 row 58 | Row 11 ADDS |

*Does not apply (STANDING COST):* none placed in this quadrant by any unit. Partial clauses: K04 U-5 (snow clearing), U-13 (the way-in duty,
rime).

### GRUDGING TOLERANCE

| # | Contribution to Kunlun | Standing | Unit rows | Spine rows, and how |
|--:|---|---|---|---|
| 266 | **The resident the function does not hold is permitted and unprovided:** she drifts away; or is absorbed into the work, and blamed if she stays idle; or bears the place's rules without the work's reasons. *Its "unspeakable" note splits: see row 300 (C2).* | K03 row 21 mechanism only; K03 row 44, K04 U-38, K05 row 50 unqualified | K03 rows 21, 44; K04 U-38 (R2 L357); K05 row 50 (R1 L346) | Row 19 SUPPORTS (all); row 19's note NARROWS (K03 row 44); row 27 ADDS; rows 35, 40, 47 SUPPORTS |
| 267 | **The resident outside the function could be placed in the watch;** no line provides the way in, and the open door runs through the punished act. | K03 row 27 placement open (recommended GT candidate, K03 Q-7); K04 U-40 provisional; Step 3.6 candidates | K03 row 27 (R1 L286); K04 U-40 (R2 L362–363) | Row 19 NARROWS; rows 48, 67 ADDS; CF-3 SUPPORTS; list (d) ADDS |
| 268 | **The city's own life near its instruments is permitted, and its cost lands on the record, unseen by whoever caused it;** correction is by asking. | K04 U-7 provisional candidate (K04 Q-4); K05 rows 16, 29 unqualified | K04 U-7 (R1 L61); K05 rows 16 (R1 L61; R2 L61), 29 (R1 L166) | Row 27, list (a), row 42 ADDS; row 12 ADDS; CF-3 SUPPORTS, NARROWS (residents also disturb); row 47 SUPPORTS |
| 269 | **Private and small emissions: each harmless alone, costly together;** nobody owns the sum. | conditional (i, ii) | K05 rows 39, 48 | Row 42, list (a) ADDS; row 55 SUPPORTS |
| 270 | **Light discipline as etiquette, not rule:** whoever breaks it is punished only by the others. | unqualified | K03 row 45 (R1 L575) | List (a) ADDS; bears on row 244 (keeping the dark) |
| 271 | **Warmth allocated through where one may rest: an exclusion with no rule** (mechanism only, never the category). | unqualified; mechanism only (K03 Q-10) | K03 row 38 (R2 L413, L435) | Row 27, list (a) ADDS; row 47 ADDS; row 8, row 64 SUPPORTS |
| 272 | **Keeping the other clock:** night work costs the worker her share of the shared day, read as the job's nature. | unqualified | K03 row 32 (R2 L314) | Row 27 ADDS; row 10, spine RF-13 SUPPORTS; row 12, CF-3 NARROWS |
| 273 | **The instrument stands away from the warmth, and the keeper crosses and pays in cold;** easing one feeds row 268. | unqualified | K04 U-31 (R1 L352, L357) | Row 12, CF-1, CF-3 SUPPORTS; row 27 ADDS; row 49 ADDS a question |
| 274 | **Going outside is permitted, and its cost stays private only while nothing makes the stay known:** a report or a watched lone worker would narrow the shadow; no admitted line gives Kunlun one. | K03 row 13 unqualified; K05 row 17 counter-mechanism, not adopted; K04 U-15 support only | K03 row 13 (R1 L35–36); K05 row 17 (R1 L77); K04 U-15 | Row 12, CF-3 NARROWS (K03, K05); row 12, CF-3, row 41 SUPPORTS (K04) |
| 275 | **Under a cumulative limit the newcomer pays for everyone before it.** | unqualified | K05 row 15 (R1 L47) | Row 42 ADDS |
| 276 | **Joining the record late is permitted and costly.** | provisional; one source | K04 U-39 (R1 L403) | Rows 19, 35 ADDS |
| 277 | **The elder emitter is tolerated and the instrument adapts.** | candidate (K05 Q-13) | K05 row 38 (R1 L243) | Row 13 ADDS a candidate age order |
| 278 | **Whoever keeps the rule is the one most able to exempt itself.** | unqualified; laser show UNVERIFIED | K05 row 30 (R2 L127–128) | Row 47, list (a) ADDS |
| 279 | **A newly lit part of the place is permitted, and paid for by those who watch.** | unqualified | K05 row 68 (R1 L498) | CF-3, row 12 SUPPORTS; list (a) ADDS |
| 280 | **Calling for help made expensive** (same shape as row 233, found independently). | conditional (i, ii); UNVERIFIED in part | K05 row 49 | Row 12, CF-3 ADDS |
| 281 | **What is set down outside stays, and nobody owns its removal.** | provisional (K04 Q-7) | K04 U-20 (R2 L173) | Row 1's accumulation, rows 11, 43, spine RF-7 ADDS |
| 282 | **A hazard of the place met voluntarily, discouraged, not forbidden.** | UNVERIFIED; low-weight candidate, uncounted (K04 Q-8) | K04 U-26 (R1 L294) | Row 12, CF-3 SUPPORTS (provisional) |

*Does not apply (GRUDGING TOLERANCE):* K03 row 46; K04 U-21; K04 U-15 is support only (in row 274). K05: silent at #20 (its "—" row).
*Unplaced "does not apply" entries (no quadrant in their unit files):* K03 #7 union and family stays, #8 children at Christmas, #13
road-opening festivals, #14 visitor rules; K05 rows 18–20, 31–32, 40–41, 51–53, 59–60, 69.

**Group tally (merged rows; pointers 238, 257 not counted):** STRENGTH 25 (201–225) · DEFICIT 17 (226–237, 239–243) · STANDING COST 21
(244–256, 258–265) · GRUDGING TOLERANCE 17 (266–282). Of these, conditional on K05's (i)–(iii): 201 (in part), 225, 230 (in part), 231,
232 (in part), 233, 245, 246, 261, 263 (in part), 269, 280; provisional, candidate or UNVERIFIED-leaning only: 212, 214, 218, 219, 222–224,
232, 249, 258, 260, 262, 267, 276, 277, 281, 282. **Merged across units (two or more units give it):** 201, 202, 203, 204, 207, 208,
209, 210, 226, 229, 230, 235, 236, 237, 243, 244, 247, 248, 250, 251, 252, 253, 266, 267, 268, 274 (26 rows; row 231 also cites K03's
reserved RF-6, not a contribution, and is not counted as merged). *A plain count of rows, for Stage B; not a
shape reading and not counted under spine Q-12.*

## Convergence across the group

*`DR-141` item 3 (entry 1 L2620): unconnected places, same practice, same reason, each count; a shared root counts once; "connection
must be checked, not assumed". Checked here from what the unit files record only; where the files neither state nor rule out a link,
the conservative count is taken and said.*

| # | Practice, and the shared reason | Places, by unit | Connection checked | Group count |
|--:|---|---|---|---|
| 283 | **Artificial light kept down for the instrument,** because light degrades observing. | K03 conv 47: #7/#8, #13, #21, #14 (UNVERIFIED) · K05 conv 72, 76, 78: #16, #17, #20, #78 | #7/#8 one operator and one lighting law (K03). The designation labels (#8's sanctuary, #13's reserve, #17's city, #78's reserve) may be one designating body; neither file establishes it; designations post-date the curfews where dated (K05) and #13's switch-off is the communes' own (K03), so designation counts once and the lighting practice per place. #16 and #78 share a meeting series and an unexplained 440 nm threshold (K05 RF-15): counted once here. No K03–K05 link recorded. | **6 independent** (#7/#8; #13; #21; #16/#78; #17; #20); #14 UNVERIFIED not counted. **Conservative count taken.** |
| 284 | **The place's own presence disturbs the instrument; habitation is kept apart or cleaned up** (wider form of 283). | K04 CV-3: #9/#10, #50 · plus 283's places | #9/#10 one monitoring network (K04 RF-12). #50 magnetic, 1882. No link to 283's places recorded. | **8** (283's 6 + #9/#10 once + #50); the reason is the same at this wider level only (observer disturbs observed). |
| 285 | **Rest split from the settlement's rest, or kept apart for night work,** because observing and recording run through the night. | K03 conv 48: #15, #7, #8 (Tololo), #14 · K05 conv 75: #16, #20, #78 · K04 CV-4: #10, #11, #12, #50 (night watch) | K03: four operators. K05: no link; #20's leg UNVERIFIED. K04: likely one disciplinary root, counted once by K04. Tololo shares an authority root with #18 (below), not with these places. | **8** (4 + 3 + K04 once); 7 without #20's UNVERIFIED leg. |
| 286 | **When the parent stops paying, a constituency beyond it keeps the site,** because the funding was withdrawn, threatened or short. | K03 conv 51: #13, #15, #14 · K04 CV-2 survival: #10, #51 · K05 row 62: #78 (one place) | Independent in each file. K04 records a foreign donor to #10 who founded "another observatory", not #12, unnamed (R1 L133): it could link #10 to #13, #14 or #15; unchecked. | **6**, or **5** if the donor thread links #10 to a K03 place. **Counted 5, conservatively.** |
| 287 | **A store laid in against the one line's cut,** because the site yields nothing and everything arrives by one route. | K03 conv 54: #7, #13 · K04 CV-6: #10, #11, #50 | No link recorded across or within (#9, linked to #10, is not in the store list). | **5 independent.** |
| 288 | **One supply line** (the shape). | K03 conv 54: 5 places · K04 CV-6: 4 places | K03 counts the shape as independent evidence; K04 holds it forced by physics (G2-like, little independent weight). | **Not pooled:** the two units weigh it differently (conflict C7, row 300). |
| 289 | **A summit becomes a communications node,** because height serves signal reach. | K03 conv 58: #13, #15 (UNVERIFIED) · K04 CV-15: #9/#10, #11, #12 | No link recorded. | **4 independent** (+ #15 UNVERIFIED); restates G3's relay, so **counts once with G3** (list (g)). |
| 290 | **A death in service changes the safety apparatus** (pointer only). | K04 CV-11: #12, #10 · K03 RF-9: #13 | Unconnected in the files. | **3**, pointer to `DR-148` item 3 (`DEC-1201`) only; toward no finding. |
| 291 | **Keeping is a named, visible trade.** | K03 conv 56 (instruments need attendance) · K04 CV-7 (the record cannot keep its house and road) · K05 conv 71 (interference must be found by someone equipped) | Three different stated reasons. | **Not pooled.** The form agrees across all three units on three different objects (instrument, house and road, sky); each counts only in its own unit. |
| 292 | **Warmth, light or iron kept from the instruments** (a finding shared by all three units). | K03 row 43 (#21 thermal) · K04 U-31 (#50 magnetic) · K05 row 54 (#20 light) | Different reasons (fog, iron, light). | **Not counted as evidence;** a convergence of findings, not of practice. |
| 293 | **The payer withdraws or threatens,** as a shape. | K03 conv 52 (four reasons) · K04 CV-2 threat: #11, #51 (judged by yield) · K05 conv 80: #17/#18 (one root) | K03 and K05 decline to count; K04 counts two on its stated reason. | **2** (K04's, on its reason); the rest shape only. The failure-mode proposal is reached in all three units (row 296 (f)). |
| 294 | **Practitioners formed at the instrument.** | K03 conv 61 · K05 conv 82 · K04 MV-7 lines | Reasons differ or are unstated; one K05 leg UNVERIFIED. | **Not counted** (shape for list (d)). |

**Cross-unit shared roots recorded:** #8 (Tololo) is managed by NOIRLab under the NSF and shares official pick 1's root (K03 RF-5); #18
was founded as the national science foundation's observatory, the authority the official picks 1 and 3 carry (K05 row 91); so Tololo and
#18 may share one authority root with each other and with picks 1 and 3. In this group they share no counted practice (Tololo's legs sit
in 285; #18's in K05 conv 70, 71, 73, 74, 77), so no count here changes; Stage B2 checks it against the official picks' group (Q-207).

**Unit-internal convergences carried, with their counts:**
- **K03:** 47 light kept down, 4 + failure case · 48 rhythms apart, 4 (narrower "quiet by day" 2) · 49 night shift's provision, 3 (one
  UNVERIFIED) · 50 caretaker crew in a crisis, 3 · 51 constituency beyond the parent, 3 · 52 parent withdrew, not counted · 53 emergency
  duty folded into staff work, 2 · 54 single line 5, store 2 · 55 observer leaves, technician stays, once (diffused practice) · 56
  instrument-keeping as a named trade, once · 57 population leaves for better pay, 2 · 58 observing and broadcasting share a summit, 2
  (one UNVERIFIED) · 59 beds as the rationed good, 3 · 60 handover at sunset, 2 (nothing carried) · 61 and 62 not counted.
- **K04:** CV-1 record breaks at supply, 2 · CV-2 yearly cost fails a kept record, 2 threat + 2 survival · CV-3 presence spoils the
  measurement, 2 · CV-4 someone awake every night, once · CV-5 records outlive station, 2 · CV-6 one line 4 (physics-forced), stores 3 ·
  CV-7 named trade keeps house and access, 4 · CV-8, CV-9 divergences · CV-10 output serves others' routine, 2 + counter-case · CV-11
  death in service changes safety, 2 · CV-12 the dead counted or marked, not counted · CV-13 station hosts others' work, 2 · CV-14
  fallback for others' emergencies, 2 · CV-15 communications node, 3 · CV-16 keepers given occupation, 4 (pointer).
- **K05:** 70 persuasion before sanction, 3 · 71 named keeper 4 (+1), with distributed restraint · 72 dark set by the clock, 3 · 73 zones
  by distance, 5 · 74 earlier installations tolerated, 3 + counter-case · 75 rest split, 3 (two UNVERIFIED-leaning) · 76 movement kept
  dark, 3 · 77 call against quiet 2, carved exception 4 · 78 lamp color, at most 3, not carried · 79 national body pays for conditions,
  3 · 80 one root, not a convergence · 81 own utilities, candidate · 82 formed at the instrument, weak · 83 public body's events, 2,
  candidate · 84 residents outside the work say so, 2.

## What the group would move in the spine

*A proposal for Stage B2, never a rewrite. "Agree" means every unit of the group that speaks to the item proposes the same move.*

| # | Spine place | The group's proposal | Where units agree / conflict |
|--:|---|---|---|
| 295 | **(a) Grudging tolerance** (rows 27, 42) | **Move row 27 off silent.** Firmest group entries: 266 (four rows, three units), 268 (three rows, two units, with K05 conv 70's three roots), 271, 273, 274. Conditional entries (269, 280) and UNVERIFIED ones (282) held out of any count. | **Agree** on moving row 27 (K03 row 63; K04 MV-4; K05 row 85). **Conflict C3 on row 42** (row 300). |
| 296 | **(b) CF-4 and row 13** | **CF-4's premise has moved** (`DR-147` item 1); read §22 at source first (REQ-201), then test: (1) a decided closure as a third failure mode beside collapse and lapse (229; K04 RF-6); (2) survival through a constituency beyond the parent (209; 286); (3) conditions paid apart from work (218; K05 conv 79); (4) a hosted archive at the host's own cost as ordinary (259); (5) a host's share booked by agreement (K03 row 64; REQ-207); (6) an age order beside the rank order (277). The axis sentence names no mandate and is not reopened (`DR-147` L2101). | **Agree** on §22 first and on the decided-closure mode (K03 row 64 via rows 24, 30; K04 MV-5, MV-11; K05 row 86). **Conflict C1** (row 300). |
| 297 | **(c) Supply's address** (row 56) | **Leave "in the parent" standing,** grounded by real forms (226, 241, 246, 253); the local sun fails through the polar night (K03 RF-2); a candidate "in itself" part for utilities other than power (210); under-reporting is one outcome, not the only one (229, U-17). Supplier stays unwritten (spine REQ-5). | **Agree** (K03 row 65; K04 MV-6; K05 row 87). One UNVERIFIED counter-case (K05 RF-12). |
| 298 | **(d) Rows 21, 25, 59, 61** | Row 59's handed-down form stays "nowhere at all", firmer (237). Row 25: practitioners formed at the instrument, not a school (208). | **Agree** on row 59's handed-down form (K03 row 66; K04 MV-7; K05 row 88) and on row 25 in substance (K03 narrows, K05 supports, K04 leaves standing with B narrowing). **Conflicts C4, C5** (row 300). |
| 299 | **(e) Rows 9 and 26** | **Answer (e): both.** Keeping instruments and their conditions is a named, visible trade (206, 207, 250, 251, 254) and, for the dark and quiet, a distributed cost paid by everyone (244, 245). Station-scale cases inform row 43 only as candidate forms (K04 Q-3). Row 26's authority note: content given (229, 260; K03 row 67), placement open. | **Agree** that the keeping is named (K03 row 67; K04 MV-8; K05 row 89); K03 and K05 add the distributed half; K04 adds a scale caution. **Conflict C11** (row 300). |
| 300 | **Conflicts, both sides** | **C1** — which strand a decided closure exposes: K03 row 24 says astronomy, unpaid from above, is exposed only to the city's own interest and the outside exposure falls on the relay and archive; K04 U-17 and K04 Q-5 hold the closure case to astronomy, the strand least legible to a payer. Turns on §22: whether the mandated share covers astronomy. · **C2** — row 19's "unspeakable" note: K03 row 44 narrows it (in a real science town the lack was spoken); K05 row 50 sharpens it (her grievance has no outside address). Possibly both true on different objects (an insider speaking the lack; the resident's own grievance); not decided here. · **C3** — row 42: K03 row 63, still thinnest but less thin; K05 rows 85, 90, may stop being thinnest on G7's column if unconditional entries count; K04 MV-4 split (B: may not survive a recount; C: may stand). · **C4** — row 59's capacity half: K03 row 66 supported for Step 3.6; K04 MV-7 values supported, practice only weakly (U-28); K05 row 88 narrowed (relearning from records alone not shown). · **C5** — row 61's address: K03 Q-8 stays diffuse, provisional; K04 Q-14 leave standing (B: no remedy at all; C: an archive that also teaches); K05 row 88 and Q-16, a candidate "in itself". · **C6** — address of the city's own light (230): K03 Q-9, none assignable, "in itself" not among the kinds the admitted spine lines name (row 62); K05 row 99, "in itself, the city's own restraint". · **C7** — weight of the one-line shape (288). · **C8** — named-axis gloss (row 302). · **C9** — CF-1: K03 Q-11 a narrowing; K04 U-31 supports CF-1; K05 row 54 adds; all compatible with "the cold is free; keeping warmth off the instruments and working in the cold cost". · **C10** — row 24: K03 row 70 stands, sharpened; K04 MV-1 stands, add beside; K05 row 97 stands, with C's narrowing not adopted. · **C11** — row 26's note: K03 row 67 content, not placement; K04 MV-3 A unplaced, B standing cost; K05 Q-12 standing cost with a deficit face, once #18 is read beside official picks 1 and 3. | — |
| 301 | **(f) The shape** (rows 51–52) | **Reading W untouched** (it withholds the picks). **Reading F likely stays cost-dominant**, more strongly (21 STANDING COST rows); grudging tolerance stops being silent on G7. **Row 55's synthesis needs narrowing:** the chosen half is not "many items paid by a few" for the dark and quiet (244, 245), and a decided closure stands beside collapse and lapse (229); "the chosen half fails by lapse" is narrowed by U-23 (need not fail). Counting is Stage B2's, by spine Q-12. **New conflict candidates for the comparison:** the city's own light against its first purpose (230; G8/G3); the relay against its own observing (232, conditional; G7/G3); the warmth that spoils the record against the cold that charges the tender (268/273; K04 HF-5). | **Agree** on W untouched and F cost-dominant (K03 row 68; K04 MV-9; K05 row 90); row 55 narrowing reached in all three units on different grounds (K03 Q-2; K04 MV-11; K05 row 89). |
| 302 | **The named axis** (row 64) | **Leave standing; no rewording.** Supported at several points (211, 227, 253; K04 U-30). Two glosses offered, neither adopted: "kept is not read" (239; K04 RF-8); the sky's dark and quiet as part of "what lies still", free to keep only while the city does not spend it (K03 RF-3, row 72; K05 row 98 A, C). | **Agree** on no rewording (K03 row 72; K04 MV-12; K05 row 98). **C8:** the dark gloss is reached in K03 and K05 (no shared root recorded); K05's B holds the first half concerns things set down. |
| 303 | **Deficit addresses** (rows 56–62) | Row 56 stays "in the parent" (297). Row 57 stands, supported by contrast (236) with a clock form (216). Row 58 stands: the ban rests on physics and is a safety measure; no instrument or social reason is carried into it (RF-213). Row 59 firmer. Row 60 silent in all three units. Row 61: C5. New candidates offered, none adopted: the city's own light (230; C6); the overhead sky as a third "in the parent" (232; K05 Q-7); the call for help, its remedy a policy (233, Phase 7); no second constituency, folded into row 55 (235; K05 Q-18). The count of six changes only if Stage B2 adopts one. | **Agree** on rows 56–60 (K03 row 73; K04 MV-13; K05 row 99). |
| 304 | **Rows 24–27** (G7, provisional) | Row 24 stands (C10), with the tending trade and the protecting discipline beside it. Row 25 narrowed in substance (208). Row 26: content given, placement open (C11). Row 27 off silent (295). | As above. |
| 305 | **Rows 2, 10, 12, CF-3** | Row 2 narrowed, conditionally: observing does not use the stillness up; living beside it may (230; K05 Q-8). Row 10 gains: a clock that also carries the dark (217), a dark ended by the clock or the work (236, 262), two rest schedules (247), a standing night keeper (248). Row 12 and CF-3: supported from every unit (268, 272, 273, 279), and narrowed: the shadow holds only while no practice makes the outdoor stay known (274). | Agree (K03 rows 13, 72; K04 MV-14; K05 rows 92–94). |
| 306 | **The early humans** (`DR-147` item 2, `DR-148`, `DR-149`) | **Pointers only** (RF-212); no mechanism, rite, layout or monument. Altitude illness at the picks bears on CF-7's re-reading as two objects (the early humans' bodies, not the robots'; K04 MV-15; K05 RF-1). | Agree (K03 row 74; K04 early-humans list; K05 RF-1, RF-11). |

## Cautions carried

| # | Kind | Caution | Unit rows |
|--:|---|---|---|
| 307 | **Transcription** | A summit-station Kunlun: base town and rotation, crews and stints, the company town's school, post and canteen, the humidifying garden, the custodian couple, the visitor and festival economy, the dark-sky legal machinery (offices, sector formulas, zone radii, lumen caps, fines). Take mechanisms only; rules go to Phase 7. | K03 rows 75–78; K04 Cautions (transcriptions); K05 rows 101, 102 |
| 308 | **Transcription** | Human altitude rules (stay caps, exams, acclimatization) do not apply to the residents (L91); they are pointers for the early humans only. | K03 row 76; K04 U-4; K05 row 12, RF-1 |
| 309 | **Vivid detail that does not follow** | The founder buried in the telescope pier (cut); dining customs and food; sunset and the green flash; alcohol; the high-wind deck walk; the ice palace; the refuse gully itself; electromagnetic-hypersensitive settlers turned into a robot condition; "the residents are the interference"; the outpost sited away for the sky; the work-program town; assorted festivals and curiosities. | K03 rows 79–83; K04 Cautions (vivid); K05 rows 103–107 |
| 310 | **Sensitive histories** | Labor, land and segregation histories, deaths of porters, road workers and expedition parties, exclusion of women observers, bloc rivalries, buyouts under threat of expropriation, apartheid-era categories: used only for a mechanism or not at all; no name, category or trait carried. | K03 rows 84–86; K04 Cautions (sensitive); K05 row 108 |
| 311 | **UNVERIFIED lines leaned on** | K05 row 44 rests wholly on R2 L318 (do not adopt without a sourced line); K04 U-6 (subsidy basis), U-23, U-26; K03 row 9 (grid tie), row 14 (night lunch), row 12 (restart date); K05 rows 12, 14, 25, 27, 30, 39, 49, 63, 79, 81, 82; the others as each unit lists. K03 says no contribution rests on an UNVERIFIED line alone; K04 and K05 flag theirs. | K03 row 87; K04 Cautions (UNVERIFIED); K05 row 109 |
| 312 | **Figures whose basis is unstated or constructed** | Kunlun's ~15 km² (and 9,899.8 or 7,071.3 per km²) is the extent row's construction at the band's raw assumed density, no site factor (spine row 63); any light or zone reasoning on it leans on an assumed coefficient. §22's 26.2% and 43.6% are quoted from `DR-147`, basis unread (100 − 26.2 − 43.6 = 30.2, the spine's baseline; checked by hand). ~18 mm a year is design-grade, coefficient basis unwritten. The 14–21% caretaker floor divides counts of different years. Zone areas are circle areas from stated radii, unadjusted. | K03 rows 88, RF-1; K04 Cautions (figures); K05 rows 111, 73 |
| 313 | **Absence of evidence; conditions** | "No fine or prosecution found" is not a finding that none occurred. Every K05 conditional entry holds only if Kunlun observes by radio, or its residents emit, or it lights at all. | K05 rows 110, 113 |
| 314 | **Names and quotations** | One real-world name in the research matches a Tepenian location and is not reproduced (another location: not used). Foreign-language quotations are translated and unquoted. | K04 RF-16; K05 row 114, Q-20 |
| 315 | **Open source conflicts** | Closure dates, family statements, shift lengths, gap lengths, term-day intervals: no contribution turns on them. | K03 row 90; K04 RF-7 |
| 316 | **WANTED documents** | Staff-conditions brochures and living guides; summit histories and oral histories; foundation statutes and the contamination page; yearbooks; the closed summit's books and fund accounts; the third summit's reports; the data-center guide; the drifting station's report; current lighting chapters and council slides; the quiet-zone thesis; the park plan; the household survey; the mining declaration. To the developer, no shell downloads. | K03 row 91, REQ-7; K04 REQ-3; K05 row 115, REQ-6 |

## HANDED FORWARD

| # | Target | Row handed forward | Unit rows |
|--:|---|---|---|
| 317 | **Step 2 amendment** | This group profile, beside the spine and the other groups: its four tables (201–282), its convergences (283–294) and its proposals (295–306). | all; K04 HF-1 |
| 318 | **Step 2 amendment** | Keeping the dark (and, conditionally, the quiet) as a G7 standing cost; the city's own light as a deficit and conflict candidate; row 55 narrowed; their size waiting on a layout and robot sight (Q-201, Q-203, Q-211). | K03 rows 92, 93; K05 HF-3, HF-5 |
| 319 | **Step 2 amendment** | Fill G7's grudging tolerance and re-test row 42, conditional and unconditional entries apart, counted by spine Q-12. | K03 row 94; K04 HF-3; K05 HF-1 |
| 320 | **Step 2 amendment** | CF-4, row 13's third order, row 19's free share and reading F's chosen half, re-read with §22 at source, with this group's figure-independent evidence (296) and conflict C1. | K03 row 95; K04 HF-2, HF-4; K05 HF-4 |
| 321 | **Step 2 amendment** | The overhead sky and the relay as two objects; the both-are-true pair 268/273; the warmth kept off the instruments (254). | K03 row 93; K04 HF-5; K05 HF-2 |
| 322 | **Step 2 amendment** | Shared-root counting across groups: Tololo and #18 with the official picks' authority root; #7/#8; #9/#10; #19/#20; the designation labels; the 440 nm threshold. | K03 row 96, RF-5; K04 MV-10; K05 row 91 |
| 323 | **Step 2 amendment** | The early-human pointers held as a reserved list only (RF-212), read by no phase. | K04 HF-6; K03 RF-9–13; K05 RF-11, RF-14 |
| 324 | **Step 3** | Physics: what the site's conditions favor for observing (light, radio or both), never from the real station's operator (`DR-19`); what a robot city gives off near its instruments; whether instruments sit at ambient cold and how far from the warm interior; rime; any non-solar sky sign through the polar night; whether surface work matters to observing; whether orbital emitters show; whether a local source could be sited without costing the sky; whether the one line has a closed season. | K03 row 97; K04 HF-7; K05 HF-6–HF-9 |
| 325 | **Step 3** | The reserve through a stopped line in the dark season; whether Kunlun's records are also deposited elsewhere; the connections the units left unchecked (count once until checked); real comparables for a population living inside a dark or quiet zone; the rest split as a case for spine RF-13. | K04 HF-8, HF-9, HF-11; K05 HF-10, HF-12; K03 REQ-3 |
| 326 | **Step 3** | Step 3.6, the Unrecognized Instrument: residents outside the function as the watch's reserve (267); practice handed on at the instrument after the founding generation (208); what a record recovers (237); what held a chosen record for generations (209); an archive that also teaches. | K03 row 98; K04 HF-10; K05 HF-11 |
| 327 | **Phase 2** | The inverted year: the dark season as observing season, costliest season and the season of the dark discipline and dark arrivals; the clock-keyed handover; two nights. | K03 row 99; K05 HF-13 |
| 328 | **Phase 3** | Labor after §22: the watch and the dark as named trades; training at the instruments; candidate payers of upkeep; the single line, its store and its keeping; what is offered in a lean year; no visitor economy. | K03 row 100; K04 HF-12; K05 HF-14 |
| 329 | **Phase 4** | What the dark, the quiet and the watch cost an ordinary resident between one hour and the next: light kept in, the power-down, the dark walk, the night keeper without the city's relief, two schedules, the commons where warmth is paid, the unaware interferer and the keeper who must ask; occasions wait (`DR-140`). | K03 row 101; K04 HF-13; K05 HF-15 |
| 330 | **Phase 5** | Relations: the single approach on Hwy 37; the joint agreement's booked share (REQ-207); the height as a communications node; a fallback for others' emergencies along the highway, stopping at the human; the order of purposes on the site. | K03 row 102; K04 HF-14; K05 HF-16 |
| 331 | **Phase 6** | Keeping as identity; records that outlive their keepers; kept is not read; the inherited record as the only reference for what the city has cost its sky. | K04 HF-15; K05 HF-17 |
| 332 | **Phase 7** | Every rule-form: light and emission rules, persuasion before sanction, carved safety exceptions, earlier installations, who sets both ends of the protected dark, who keeps the clock and the watch, who allocates warm rest, report-before-leaving or caps, emergency duty, the archive's outflow; the human ban stays a safety measure (`DR-148` item 3). Law waits for the DCI. | K03 row 103; K04 HF-16; K05 HF-18 |

## Questions, consolidated (every recommended answer PROVISIONAL)

| Q | Question | Merges | Recommended answer (PROVISIONAL) |
|---|---|---|---|
| Q-201 | Do Kunlun's robots need light, and does a resident's body or charging emit anything an instrument would register? | K03 Q-3; K05 Q-3 | Answer nationally, in the physiology file (REQ-203). Meanwhile write the dark only as the instruments' need, no resident as an interference source, and hold the dependent strands conditional. |
| Q-202 | Does Kunlun's astronomy observe by light, by radio or both? | K05 Q-2 | Leave unwritten in-run; Step 3 from the site's physics, never the operator (`DR-19`); light entries rest on the spine's row 2 inference, radio entries stay conditional. |
| Q-203 | Is keeping the dark a narrowing of row 55, a third kind of cost, or new shape entries? | K03 Q-2; K05 Q-9 | A narrowing of row 55 ("paid by a few" does not hold for it), grounding row 55's two-kind structure; not new shape entries; size waits on a layout. |
| Q-204 | Should a decided closure stand as a third failure mode beside collapse and lapse? | K04 Q-6 (with K03 rows 24, 30; K05 row 86) | Hold it as Stage B2's proposal, reached in all three units; test after §22 is read; write it at Kunlun only once Phase 7 shows who could decide. |
| Q-205 | Where does the picks' "under authority" note belong (spine Q-9)? | K05 Q-12 (with K04 MV-3, K03 row 67) | A standing cost of continual justification with a deficit face, placed only after #18 and Tololo are read beside official picks 1 and 3. |
| Q-206 | With §22 governing, which strand does an outside decision expose, and does the mandate fall on conditions or on work? | K04 Q-5; K05 Q-6 | Read §22 at source for both before writing; until then keep C1's two readings side by side. |
| Q-207 | How are shared and unchecked roots counted across units, and G7 entries that restate the function? | K03 Q-5; K04 Q-12, Q-13 | Shared or unchecked roots once until checked (`DR-141` item 3); Tololo once with official pick 1; function-restating entries once with G3. |
| Q-208 | Which entries count in the shape: conditional, UNVERIFIED, or resting on an unwritten Kunlun counterpart? | K05 Q-5; K04 Q-4, Q-8 | Carry all, labeled; count none conditional until REQ-203/REQ-204 are set, none UNVERIFIED until a WANTED document confirms it; unwritten-counterpart entries as provisional candidates. |
| Q-209 | How do real "outside the work" residents map onto row 19, and where does the non-specialist admitted to the work belong? | K03 Q-7; K04 Q-10; K05 Q-17 | GRUDGING TOLERANCE, mechanism only (266, 267); never a class of dependents; K05's #20 reading not written; Step 3.6 candidates. |
| Q-210 | Does on-site formation move row 61's address, and where does the training at the work sit? | K03 Q-8; K04 Q-14; K05 Q-15, Q-16 | Leave row 61 standing (diffuse, provisional); record each unit's alternative beside it (C5); write the training once (208), placement not decided. |
| Q-211 | Is the city's own light (and use of its sky) a new deficit, with what address; is row 2 narrowed; is "no second constituency" its own deficit? | K03 Q-9; K05 Q-8, Q-18 | Offer 230 as a deficit and conflict candidate with no address until the address axis is on Stage B2's list (C6); narrow row 2 conditionally; fold 235 into row 55. |
| Q-212 | Is the overhead question two objects, and is the overhead sky a third "in the parent" address? | K05 Q-7, Q-14 | Two objects, both open candidates; the address held, not added, until a sourced line and every group's evidence. |
| Q-213 | May the height-and-line picks bear in-run on the early communications node, and is the relay its continuation? | K04 Q-2; K05 Q-13 | No in-run reading; do not assume continuation; hold 277 and K05 RF-8 as candidates; that period's history waits (`DR-16`). |
| Q-214 | Is keeping the city's warmth off its instruments a narrowing of CF-1? | K03 Q-11 (with K04 HF-5) | Yes, both halves standing: the cold is free; keeping warmth off the running instruments and working in the cold cost. |
| Q-215 | Where do the picks' rules go, and are the night trades' separation, warmth allocation and the observatory exclusion admissible as tolerances? | K03 Q-10; K05 Q-4 | Rules to Phase 7; only costs and tolerances in the frame; warmth allocation as mechanism only, the exclusion as contrast only, no category named. |
| Q-216 | May station-scale trades, or the observing institution, stand as candidate payers for row 43? | K04 Q-3; K05 Q-11 | As candidate forms only, counted once with G3 where they restate the function; Phases 3–4 decide on Kunlun's own lines. |
| Q-217 | Are the picks' sunset customs carried? | K03 Q-6 | No; contrast only; Phase 2 may ask about the ~101 days with sunrise and sunset. |
| Q-218 | Does the real "safe state" support row 55? | K03 Q-4 | Yes, as G7 support with its divergence stated. |
| Q-219 | May Kunlun's hands tend outside-directed instruments (U-2)? | K04 Q-1 | Provisional candidate only; Step 1 RF-5 governs. |
| Q-220 | Is U-20 (what is set down stays) a tolerance? Is "no off-week below" a deficit? | K04 Q-7, Q-9 | U-20 a provisional tolerance resting on row 1; "no off-week" a divergence note, not a new deficit. |
| Q-221 | Should the early-human, memorial and burial lines appear in the amendment at all? | K04 Q-11 (with K03 RF-9–13, K05 RF-11, RF-14) | Only as a reserved pointer list, read by no phase, never in the profile or the shape. |
| Q-222 | Should the axis carry a gloss for the sky's dark and quiet? | K05 Q-19 (with K03 RF-3) | No rewording; Stage B2 may record the gloss under row 64 if other groups reach it too; two units here did, on no recorded shared root. |
| Q-223 | Unit-local questions with no group counterpart. | K03 Q-1 (verdict words); K05 Q-1 (EXEMPT, to the orchestrator); K05 Q-10 (open day); K05 Q-20 (translations) | As each unit recommends: least-claiming verdict words; EXEMPT harmless, not required for real-world names; the open day waits (`DR-140`); translate and unquote. |

### Reserved findings, consolidated (found, not adopted)

| RF | Finding | Unit rows |
|---|---|---|
| RF-201 | `DR-147` item 1 supersedes the figures under spine rows 13, 19, CF-4 and reading F; §22 basis unread. | K03 RF-1; K04 RF-13; K05 row 86 |
| RF-202 | The dark as a free good the city can spend; the threat to the sky comes from inside. | K03 RF-3, RF-6 |
| RF-203 | A resident could herself be an interference source; a protected condition could be a pull. No robot sensitivity invented. | K05 RF-7, RF-9 |
| RF-204 | The site's height as a communications asset: a relay a technique can retire, communication as the site's oldest claim, the radio divergence. | K04 RF-1; K05 RF-8; K03 RF-8 |
| RF-205 | Supply: the solar remedy fails through the polar night; no local combustion; one self-sufficient counter-case (UNVERIFIED); an industry pushed off the instruments' ground. | K03 RF-2; K04 RF-4; K05 RF-12, RF-5 |
| RF-206 | The record as the ledger of the supply; two schedules spread the warmth load. | K04 RF-5; K03 RF-7 |
| RF-207 | Closure by decision, a third failure form. | K04 RF-6 |
| RF-208 | Kept is not read; funding by subsidy, not use; the free resident's door is the punished act. | K04 RF-8, RF-3, RF-9 |
| RF-209 | Shared roots recorded: Tololo with official pick 1; #9/#10; no root between #12 and the polar year; the 440 nm coincidence. | K03 RF-5; K04 RF-12, RF-14; K05 RF-15 |
| RF-210 | Quiet serves receiving of every kind; the overhead conflict on an UNVERIFIED source; the protection's single original purpose. | K05 RF-6, RF-10, RF-13 |
| RF-211 | Occasions, defining events and summit custom, for the stages after the cultural synthesis. | K05 RF-2, RF-3; K04 RF-15 |
| RF-212 | **Early-human pointers only:** altitude rules and illness at the picks; deaths that became safety customs; the dead counted, listed, marked, buried in a pier or on land given to an instrument; churches and older sacred sites. No mechanism, rite, layout or monument; the robots' standard is their own (`DR-148` item 2); after the DCI (`DR-149`). | K03 RF-4, RF-9, RF-10, RF-12, RF-13; K04 RF-2, RF-10, CV-11, CV-12; K05 RF-1, RF-11, RF-14 |
| RF-213 | Places closed to a category: the picks close ground for an instrument or a social reason; Kunlun's ban rests on physics and is a safety measure, never a memorial or punishment (`DR-148` item 3). Not carried. | K03 RF-11; K04 RF-11; K05 RF-4 |
| RF-214 | Source conflicts left open; a research name matching a Tepenian location; undefined K-codes. | K04 RF-7, RF-16, RF-17; K03 row 90 |

### Requests, consolidated

| REQ | Request | Holds back | Unit rows |
|---|---|---|---|
| REQ-201 | §22 at source, with the basis of its figures. | 209, 218, 229, 259, 260, 266; C1; 296 | K03 REQ-1; K04 REQ-1; K05 REQ-4 |
| REQ-202 | A physical layout: instruments against the warm, lit interior and where residents charge. | 201, 231, 254, 263, 273 | K03 REQ-2; K04 REQ-4; K05 REQ-3 |
| REQ-203 | The physiology file on sight, light and emission. | 244, 245, 268, 269, 280; Q-201 | K03 REQ-4; K04 REQ-4; K05 REQ-2 |
| REQ-204 | What Kunlun's instruments observe. | 225, 232, 233, 245, 246, 269 | K05 REQ-1 |
| REQ-205 | What the relay physically requires (continuity, interval, direction). | 232, 249 | K05 REQ-5 |
| REQ-206 | Kunlun's reserve standard against a cut. | 226, 253 | K03 REQ-3 |
| REQ-207 | The joint agreement's terms: what it books, to whom. | 296 (5); 330 | K03 REQ-6 |
| REQ-208 | The official picks' group profile, for the cross-group root check. | 322; Q-207 | K03 REQ-5 |
| REQ-209 | The WANTED documents (316), through the developer. | rows flagged UNVERIFIED | K03 REQ-7; K04 REQ-3; K05 REQ-6 |
| REQ-210 | The K-code key; and, to the orchestrator, the graph-hook record (no notice in this session). | nothing here | K04 REQ-2; K05 REQ-7 |

*PROOF blocks follow. No positional line below carries a name this brief forbids, so no EXEMPT line is needed and nothing follows the final
QUOTE.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: Connection must be checked, not assumed.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 106-124,240-309,357-424,571-636
LINES: 223
L1: # 2. The generator stack
LMID: A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and
LLAST: 
QUOTE: The second answer is the stronger one, and it is the shadow.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: ***The cold keeps what lies still for nothing; the keepers, and everything that must keep running, cost.***

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K03.md
LRANGE: 52-329
LINES: 278
L1: ## Claims tested
LMID: | # | Practice | Picks and lines | Same reason? | Connection checked | Counts | Readers |
LLAST: ---
QUOTE: **A standing cost the spine does not have.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K04.md
LRANGE: 64-387
LINES: 324
L1: ## Claims tested
LMID: | MV-5 | **List (b), CF-4 and row 13**, re-read under `DR-147` item 1 | **Does not settle CF-4; moves the frame of the question.** Under §22 (26.2% mandated, as the ruling states it) "no order at all" is withdrawn; the spine's rows 13 and 19, CF-4 and reading F rest on superseded figures (RF-13). For whatever part of the keeping is not mandated, the unit offers: survival forms (a body that exists for the keeping, U-8, U-14; a keeper's insistence, U-33, U-35; CV-2), failure forms (judged by yield and ended by decision, U-17, U-33), the ordinary form of a hosted archive (host's own cost, U-36, which narrows CF-4), and supply following the authority's need under pressure (U-9). The surviving stations serve someone's routine now (CV-10): Kunlun's relay and archive stand in that position; its first-ranked astronomy stands in the closed summit station's (Q-5). The spine's Q-5 posture ("the city's own choice that serves the nation") is the posture U-17 shows ending a record: Stage B should weigh it against §22. The subsidy-not-use funding of pick #9 (U-6, UNVERIFIED) bears on spine RF-11 (the model may count production owed, not services). | R1 L24, L121, L135–136, L206, L235, L398; R2 L355, L358; entry 7 L2100–2101 | A MV-6 · B MV-102 · C item 2 |
LLAST: ---
QUOTE: All three readers reached it independently.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02.1_G7_Unit_Kunlun_K05.md
LRANGE: 63-414
LINES: 352
L1: ## Claims tested
LMID:   `DR-140`) or a prior people. The funerals at a much-visited church are a pointer only (RF-14). *(A 46 · B 133, B 135)*
LLAST: ---
QUOTE: **Answers it: both.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: Until it is answered, the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form, and invents no mechanism, rite, place layout or monument.
