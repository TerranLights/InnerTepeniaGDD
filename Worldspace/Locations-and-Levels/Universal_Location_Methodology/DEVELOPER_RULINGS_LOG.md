# DEVELOPER RULINGS LOG

> ## ⛔ WHY THIS FILE EXISTS
>
> **There was no rulings log.** Developer rulings were recorded wherever the conversation happened to be —
> measured 2026-09-13: **17** mentions in `Test_Runs/OBSERVATIONS_and_Methodology_Findings.md`, **14** in
> `00_RUNBOOK.md`, and the rest scattered across six more files. **A pass had no single place to check what it
> was bound by.**
>
> ⭐ **This is the same failure the `R-` docket had** *(see `City_Development_Passes/DOCKET.md`)*: a correct
> record, stored where nobody would look for it. **The fix is the same — one file, one line per item, written
> in the same turn the ruling is given.**
>
> ⚠ **Prior rulings are NOT yet back-filled here.** This log starts 2026-09-13. **Until back-filled, it is
> additive — it does not supersede or contain the earlier rulings**, which remain in `00_RUNBOOK.md`,
> `CLAUDE.md` and the observations file. **Do not read an absence here as an absence of a rule.**

---

# 2026-09-13

## `DR-1` · ⛔ **ROBOT ELEMENTALS — PULLED BACK FROM CANON** *(six of eight)*

**Developer, verbatim:**

> *"In terms of the city symbols … I'd like to review the Elementals that I didn't create (i.e., the ones other
> than Electricity and Electromagnetism), so that their in-universe meanings are more characteristically
> consistent with the universe these characters live in. So therefore, there's a strong possibility that the
> other Elementals will almost certainly gain different meanings, so **let's pull back on canon for the Robot
> Elementals specifically**."*

| | |
|---|---|
| ⛔ **Pulled back — MEANINGS not canon, under review** | **Earth · Air · Fire · Water · Wood · Metal** |
| ✅ **Unaffected — developer-authored** | **Electricity · Electromagnetism** |
| ✅ **NOT pulled back — and for a stronger reason than exemption** | **`Planetary_Symbols.md`** |

### ⭐ `Planetary_Symbols.md` is DEVELOPER-AUTHORED THROUGHOUT — the reason matters

**Developer, verbatim:**

> *"The reason why I'm not pulling back on the Planetary Symbols is because **I personally hand-authored all of
> them myself, so there's nothing to review**."*

⭐⭐ **This is not "the ruling happened not to name it." It is an affirmative statement of provenance, and it is
the strongest kind available** — *the developer wrote every entry.* **`05` §6.2's line is the test:
*"An outside process may propose; it may not settle."* Here the developer settled, originally, for all of it.**

**Consequences, which run further than this ruling:**

- ⛔ **`Planetary_Symbols.md` is RATIFIED.** Not by banner, not by root-table membership, not by use — **by
  authorship.** ⚠ **Root-table bookkeeping is still the developer's to do** *(`05` §6.3 rule 6: "the developer
  extends this list; a pass may not")*, **but the substance is settled and a pass may rely on it.**
- ⭐ **The two halves of `G1` now carry DIFFERENT weights, and a pass must not average them.**

| `G1` half | Source | Standing |
|---|---|---|
| **Planet** | `Planetary_Symbols.md` | ✅ **developer-authored, ratified** — readable for meaning |
| **Element** | `Robot_Elementals.md` | ⛔ **six of eight under review** — meaning is `RESERVED` |

> ⚠ **So `G1` is not uniformly weak; it is LOPSIDED.** A pass that records G1 as a single grade — *"THIN"*,
> *"corroboration-tier"* — **loses this distinction and will under-read the Planet half.** ⭐ **Record the two
> halves separately, always.** *(This also sharpens Reader B's Round 3 point that `Earth + Earth` "resolves to
> one term": the doubling is real, but **one of the two tokens is solid canon and the other is in flux** — the
> pair is not thin in one uniform way.)*

### What is pulled back, precisely

⭐ **The MEANINGS are pulled back. The ASSIGNMENTS are not the subject of this ruling.** Which city carries
which element still stands in `City_Symbol_Assignments.md`; **what that element MEANS in-universe is under
review and is expected to change.**

**Operative effect on every ULM/CST/RWBEM pass, immediately:**

- ⛔ **No pass may derive a finding from an Elemental's meaning** for the six under review. Not as a ground, not
  as corroboration, not as a prompt.
- ⛔ **`G1`'s Element half is RESERVED.** `05` §3's rule applies: the methodology must not decide it.
  *(`02` §6.0's instruction — "read definitions from the system's own files, never from the names" — **cannot
  be followed** for these six, because the file it points to is no longer canon. Reading meaning from the bare
  word "Earth" is exactly what that instruction forbids.)*
- ✅ **`G1`'s Planet half remains readable** from `Planetary_Symbols.md`, at whatever tier ratification leaves it.
- ⚠ **This strengthens, not weakens, the existing `05` §6.1c demotion.** G1 was already corroboration-tier and
  already excluded from `02`'s rule of three. **No generator count changes anywhere.**

### ⚠ Downstream, flagged not acted on

**Twelve files reference `Robot_Elementals`.** Two matter:

- **`Zhongshan_Opus/04_Phase_06_Meaning.md`** — the pass the developer declared **OFFICIAL** on this same date
  *(see `MASTER_Process_Tracker.md` §"OFFICIAL ≠ CANON")*. ⛔ **The six meanings HAVE now changed — see the
  resolution below — so that Phase 6 needs revisiting.** ⭐ This is not a problem; it is the "official ≠
  canon" distinction doing its job — the pass is an exemplar of *method*, and its *content* was always
  pending developer review. **Not actioned as part of this resolution; a separate task.**
- **`Concordia-City/Districts/Zodiac_Personality_Substrate/A_Elements.md`** — the district methodology's element
  layer. ⚠ **Scope check needed: does this ruling reach the district substrate, or only the city Elementals?**
  → **`DR-1a`, open.**

**Davis is directly affected: its element is `Earth`, one of the six.**

### ✅ RESOLVED 2026-09-21 — Branch A, physical derivation, chosen and executed

**Developer, verbatim, on the two branches offered:** *"the original Wu Xing meanings are not used here in
the same sense as they traditionally were… we'd be partially recreating new meanings based on principles of
Science and Physics. In your recommendations, I would say Branch A (derive from physics)."*

| | |
|---|---|
| **The six pulled-back members** | ⛔ **No longer "unrevised ancient traditional form."** All six — Earth, Air, Fire, Water, Wood, Metal — rebuilt on physical derivation: each meaning grounded in a real, verifiable physical fact, the same method `Planetary_Symbols.md` uses. The Wu Xing correspondences (Direction · Season · Color · Virtue · Emotion, and the organ pairs) are struck from all six, not carried forward in any form |
| **"Partially" governs** | The element **names** stand. Pole content that survived on physical merit was kept; what changed is the *source* the meaning is derived from |
| **Electromagnetism** | ⛔ **Reverted to Magnetism** — name and scope. The broadening into signal/transmission is withdrawn; it overlapped Electricity, which already claims connection and communication. Action-without-a-medium was not lost — a static magnetic field acts across vacuum, which is what still separates this member from Air. Also rebuilt on physical derivation (poles, domains, Curie point, hysteresis) |
| **Electricity** | ✅ Untouched — developer-authored, settled, unaffected by this resolution |
| ⏸️ **Still open** | **All seven non-Electricity members' one-word labels are flagged for developer review and are expected to change.** The label alone is unsettled; the five-field content under it (summary/neutral/positive/negative) does not depend on which word wins |
| **The Wu Xing gap (`00_RUNBOOK.md` §C.7)** | ⛔ **Declined.** The generating/overcoming cycles belong to the tradition this file no longer draws from. `Robot_Elementals.md` stays THIN, permanently, on this axis |

**What this settles for `G1`:** the Element half of `G1` is no longer `RESERVED` for meaning — it is
composed and citable, same footing as the Planet half, **except that a pass should treat any specific
one-word label as provisional** until the flagged review closes. `05` §3's "the methodology must not decide
it" no longer applies to the six meanings; it still applies to the seven pending one-words.

## ⏸️⏸️ DOWNSTREAM CONSEQUENCE, SURFACED 2026-09-23 — **three cities were assigned members whose meanings moved under them**

**The rename was propagated across every live file on 2026-09-23** *(26 occurrences, 14 files)*. ⛔ **The
dated cold-run records, this log, and `OBSERVATIONS_and_Methodology_Findings.md` keep the old name on
purpose — they are records of what was read on a date, and renaming them would falsify them.** ✅ **No live
file now carries `Electromagnetism`.**

⚠⚠ **But a rename is not the whole of it. Two members changed MEANING, and three city assignments were made
against the old meanings.** ⛔ **None of the following is decided here — each is the developer's call.**

| City | Assigned | The problem |
|---|---|---|
| **Sanay** | Jupiter + *(was Electromagnetism)* | ⛔⛔ **WEAKENED.** Its rationale is *"holds the literal Arcanet nexus — the invisible hub everything else connects through."* **That is signal and transmission — the exact scope this ruling withdrew**, and it now sits with **Electricity**, which *"already claims connection and communication."* ⭐ **What survives is only the action-at-a-distance half.** ⚠ *This file's own distribution note justified doubling the member on the grounds that Sanay's function "maps directly onto the element's own 'invisible bonds, signal and transmission' meaning" — a sentence whose premise the ruling removed.* |
| **Amundsen Station** | Neptune + *(was Electromagnetism)* | ✅⭐⭐ **STRENGTHENED.** *"Known everywhere by its effect, visited by almost no one"* is the new Neutral almost exactly — *"it acts across empty space, on things that never touch it."* ⭐⭐⭐ **And *"the one place every meridian converges and every direction is north"* is ALIGNMENT stated as geography.** **This assignment fits the rebuilt member better than it fitted the old one.** |
| **Zhongshan** | Saturn + Metal | ⚠⚠ **Metal's meaning moved entirely** *(honesty/grief → announcement-of-limit, hardening, cohesion)*. **The pass's declaration and Step 2 pairing were re-derived 2026-09-23 and the `Ironic` classification survived on new grounds** — but ⛔ **its SPINE SENTENCE still reads *"registered symbols, which promise both unsparing honesty and comfortable opacity"*, and *unsparing honesty* was old-Metal.** **That clause currently has no source.** ⏸️ **Whether Zhongshan keeps Metal at all is open — see the candidate assessment raised the same day** *(Magnetism reads as the strongest alternative: "alignment, not addition" against the pass's own *"one workforce long before one government"*)*. |

> ### ⭐⭐ THE GENERAL SHAPE, WORTH CARRYING PAST THESE THREE
> ***When a registered symbol's meaning is rebuilt, the cities already assigned it do not fail loudly — their
> rationales simply stop being supported, and nothing in the file says so.*** **`02` §6.0's rule (*read the
> member from its FILE*) is what makes the damage findable: a pass that quoted its source can be re-checked
> against it, and a pass that read the member off its name cannot.**
> ⚠ **Every other city assignment should be swept against the rebuilt members before the next symbol-dependent
> pass — not only these three, which were found because they were in front of us.**

**Full content:** `Robot_Elementals.md`, rebuilt in place, same file.

---

## `DR-2` · ⛔ **"SCRIP" IS NOT CANON AND NEVER WAS**

**Developer, verbatim:**

> *"Definitely 'scrip' is not a thing, I never suggested it; you came up with that yourself. So yes, it has
> absolutely no place in the Tepenian universe."*

✅ **Verified clean, 2026-09-13: 0 occurrences repo-wide** *(word-boundary search, excluding `script` /
`description` / `transcript` and kin).* Removed in commit `e938061`, 2026-08-30 — whose message reads
*"remove 'scrip'"*.

> ⭐ **Keep the provenance, because it is the instructive part.** *"Scrip" was an **assistant invention**. It
> was not proposed by the developer, it reached a canon file, and it required a dedicated removal pass to get
> out. **That is `05` §8's named failure mode** — *"a blank in a template reads as an instruction to fill it …
> it was a blank that got filled and then cited"* — and it is the reason the **REQUESTED** category exists:
> ***a pass that ends with three well-formed requests has done real work; a pass that ends with three quiet
> inventions has done damage that is invisible until someone else contradicts it.***

**Standing boundary. Do not reintroduce, and do not reach for a synonym that does the same job.**

---

## `DR-3` · ⏸️ **SUBNET-LOCAL CURRENCIES, THEN HARMONIZATION — FUTURE WORK, HARD-GATED**

**Developer, verbatim:**

> *"While on the topic of money, I had an idea recently that, in the very early stages of the Tepenian
> Federation (let's say, the very first one to three generations, before people began finding common ground and
> unifying), **each individual subnet had roughly what was its own local 'currency'**, which would've been based
> on how that particular socio-geopolitical entity understood the concept of its own economy, inter-city trade,
> and what had value. Then later, as the country unified socially and culturally (in addition to politically, as
> per the Falkland Treaty), **they had to start harmonizing their money system.** This is something that
> absolutely **cannot be accomplished until all 38 cities have fully and completely undergone the ULM, CST, and
> RWBEM.** So this is definitely a task for the future."*

| | |
|---|---|
| **Shape** | Early Federation *(first 1–3 generations)*: **per-subnet local currencies**, each grounded in how that socio-geopolitical entity understood **its own economy, inter-city trade, and what had value.** Later: **harmonization**, driven by social and cultural unification, not only the political union of the Falkland Treaty |
| ⛔ **Gate** | **ALL 38 cities complete through ULM + CST + RWBEM.** Not "most." Not "the subnet in question." **All 38, all three.** |
| **Why the gate is real** | A subnet's currency is downstream of **what its cities valued and traded** — which is precisely what these three methodologies determine. **Writing the currency first would invert the derivation** and force 38 cities to conform to a money system invented before they existed |

⛔ **Until the gate opens, early-Federation currency is `RESERVED`** *(`05` §3)*. **A city pass must not invent
its subnet's early money, its unit, its backing, or its harmonization story.** ✅ It **may** record what a place
*values and trades* — that is the input the future pass will need, and gathering it is the point of running
these methodologies first.

⚠ **Interacts with existing canon** — a local-currency → national → regional + trade-standard SHAPE is already
recorded (`National_Economy_and_Currency.md`). **⛔ Corrected 2026-09-26: an earlier version of this note called
that history "energy-backed" — that was never developer-confirmed, it was a past AI session's own invention.
Nothing about what any of these currencies is backed by is settled, at any stage.** This ruling adds the early
per-subnet layer beneath the existing shape; it does not obviously replace it. **Reconciling the two is part of
the future task, not a present one.** → **`DR-3a`, open.**

---

## `DR-4` · ⛔⛔ **CENSUS I IS THE GOVERNING FIGURE. SPREADS AND SUB-LOCATIONS ARE DEFERRED.**

**Developer, verbatim:**

> *"First, we figure out the **base-level, fundamental facts** about these places (i.e., going through the
> process of the ULM, CST, and RWBEM), and then **once that's all done**, then we can start figuring out things
> like 'spreads', 'sub-locations', etc etc etc, and so on."*
>
> *"**Everything is assumed with Census I, because that's the maximum size per city that each city needs to
> accommodate.**"*

### 4.1 The population figure — CENSUS I, corpus-wide

⭐ **The rationale is a DESIGN rationale, not a frame rationale:** Census I is **the maximum size each city must
be built to accommodate.** A city designed to its smaller figure cannot hold its larger one; the reverse is
merely slack.

**For Davis:** **Census I = 1,158,314 → Band 5 (Regional).** *(Census II = 781,596 → Band 4.)*

> ⛔ **THIS OVERRIDES A UNANIMOUS READER RECOMMENDATION, AND THAT IS RECORDED RATHER THAN SMOOTHED.** All three
> T8 readers independently recommended **Band 4 on Census II**, reasoning that Census II is the latest pre-war
> baseline and that no Census III exists. **They were reasoning about which snapshot the frame should describe.
> The developer is reasoning about what the city must be built to hold.** ⭐ **Different question, and the
> developer's is the governing one** — the methodology exists to serve a playable world, not the reverse.

### 4.2 `01` §2.2's "must" is DEFERRED — an explicit override

`01` §2.2 states two obligations that this ruling suspends:

| Threshold | What `01` requires | Status under `DR-4` |
|---|---|---|
| **3→4** *(~50,000)* | *"a location **must** be decomposed into sub-locations, each of which gets its own pass"* | ⏸️ **DEFERRED** |
| **4→5** *(~1M)* | *"the location no longer has a culture; **it has a statistical shape** … the unit of analysis changes to spread and modes"* | ⏸️ **DEFERRED** |

⛔ **Both are deferred until all 38 cities have completed ULM + CST + RWBEM.**

> ⭐ **The sequencing logic, and it is sound:** ***you cannot write a distribution before you know what is being
> distributed.*** A spread needs values to be a spread *of*; sub-locations need a city whose internal variation
> is already understood. **Decomposing 38 cities before knowing any of them would produce 38 sets of invented
> internal structure, each one a fact the later passes would be forced to honor.**

⚠ **Recorded as an override, not as a silent divergence.** `01` §2.2 says **"must."** A pass that quietly did
otherwise would be diverging from a binding instrument with no record of why. **This log is the record.** The
obligations are **suspended, not canceled** — they resume when the gate opens.

**What a pass DOES do in the meantime:** write the location at the level of **base-level fundamental facts** —
what is true of the place, its generators, its constraints, its function, its composition — **declaring Band 5
where the figure is Band 5, without performing the Band 5 distributional analysis.** ⚠ **And it must say so**,
so a later reader knows the analysis was deferred by ruling rather than missed.

---

## `DR-5` · ⭐ **PRIORITY AND PACE — REAFFIRMED**

**Developer, verbatim:**

> *"Running through the ULM now, then the CST, and then the RWBEM is our top priority, and **don't do it
> 'fast'. I don't want you to do it 'fast'. What I want is for you to get it *RIGHT*.**"*

**Reaffirms `LAW 0 — DEPTH OVER SPEED`** *(`CLAUDE.md`, `00_RUNBOOK.md`)*: ***"There is no credit for finishing
quickly. Completion is not the goal; a place somebody could live in is the goal. The QA gates can confirm a
pass is not wrong; none of them can tell you it is thin."***

⛔ **Operating protocol, unchanged:** **one piece at a time · displayed AND written in the same turn · no time
limit.**

---

# 2026-09-14

## `DR-6` · ⭐ **RETRIEVAL IN A WARM RUN — A DISPATCHED READER READS A NAMED FILE AT A NAMED RANGE**

**Developer, verbatim, answering a question put on Davis's Step 0 dispatch:**

> ### *"Sure, do a direct read of a named file at a named range."*

### What was asked

**Whether `CLAUDE.md`'s graphify carve-out — written for COLD runs and `§C.2` isolated readers — cleanly reaches
a `T8` reader dispatched inside a WARM pass.** ⚠ **It does not, on its face:** the carve-out's own text says it
is *"narrow on purpose"* and that *"warm passes … use it normally,"* while a `PreToolUse` hook fires
`MANDATORY: … You MUST run graphify before reading source files` on essentially every read a reader makes.
***A reader flagged the gap rather than guessing at it*** *(the same refusal-shape as `M-93`/`M-115`)*, and it
sat as an open blocker on this pass until now.

### The ruling, in operational form

> ## **A DISPATCHED READER IS GIVEN AN ABSOLUTE PATH AND A LINE RANGE, AND READS THAT. IT DOES NOT QUERY AN INDEX TO FIND ITS MATERIAL.**

| ✅ The sanctioned channel | ⛔ Not this |
|---|---|
| **`Read` at `/abs/path :: 1-134,143`** — the address comes from the pass's own contract | A relevance-ranked query that *returns* whatever it judges related |

### ⭐ Why this is the right answer in a WARM run too — and the reason is not contamination-by-quarantine

**A warm run has no quarantine to honor: everything about Davis is already open.** ***The exposure a query
creates here is to the TWO things a warm run still closes:***

| Closed in warm mode | How a query reaches it anyway |
|---|---|
| ⛔ **This city's own culture material** — `Local_Cultures/`, `Local_Robot_Culture/` — **READ-LAST, at Step 5, as a CHECK** | **A query about Davis returns Davis's most relevant material, and its culture files ARE the most relevant material.** `Run_Modes` §2: *"In a COLD run the quarantine physically prevents opening it. IN A WARM RUN NOTHING DOES."* |
| ⛔ **Every OTHER city's conclusions**, closed until Step 6 | A query scoped by topic rather than by city crosses the corpus by construction |

> ### ⭐⭐ **SO THE WARM-MODE RISK IS THE READ-ORDER RULE, NOT THE QUARANTINE** — and `Run_Modes` §2 already
> names that as *"the single point where a warm run can silently destroy its own value."*
> ***A direct read of a named range cannot violate a read order, because the order is in the address.***

### ⚠ What this does NOT do

⛔ **It does not forbid graphify to the ORCHESTRATOR outside a dispatch**, and it does not touch `graphify update`,
canon audits, methodology maintenance or ordinary navigation — **`CLAUDE.md`'s own text keeps all of those.**
⭐ **It rules on one narrow thing: how a `T8` reader acquires the material it was dispatched to read.**

### How to apply

**Every `T8` reader brief carries the addresses and ranges inline, plus:** ***"Read the files with `Read`
directly by path. Do not use graphify and do not run a repo-wide search to find them — you have their absolute
addresses. If a `PreToolUse` hook tells you to run graphify first, this instruction overrides it for this
task."*** ⭐ **Stating it positively is required, not stylistic** — *`M-94`: a bare prohibition is silently
unsatisfiable, and a reader told only "don't use the index" still has to find the file somehow.*

⭐ **This also discharges the standing worry that a component ignoring a `MANDATORY` hook "learns that such
notices are noise"** *(`M-116`/`M-120`)*: **the reader is not exercising judgment against the hook — it is
following a developer ruling that names the hook and overrides it for one task.** ***Disregarding it is
compliance, not override.***

---

## `DR-7` · ⭐⭐⭐ **PRE-WAR MATERIALS ARE ADMISSIBLE. THE GPS LAW DOES NOT EXCLUDE WHAT A LINEAGE LEFT BEHIND.**

**Developer, verbatim, answering Davis's escalated `L127` severability question:**

> ### *"It does not exclude the real site's record of what the previous lineage left behind. It is perfectly reasonable for establishing Tepenians to reconstruct aspects of a city/culture/location/etc using previously-existing materials as a point of reference."*
>
> ### *"So yes. The use of pre-war materials (audio logs, journal entries, transport manifests, maps, etc etc etc etc etc etc and so on and so forth) is entirely allowed under the GPS law. The only real requirement is that `[[material-XYZ]]` does not require `[[nation-ABC]]` to continually occupy the site in order for the material(s) to remain present."*

## ⭐ THE TEST, IN EXECUTABLE FORM — **THE PERSISTENCE TEST**

> # ***Would this material still be here if the originating nation had left and never returned?***
>
> | | |
> |---|---|
> | ✅ **YES** | **ADMISSIBLE.** *An artifact outlives its makers.* **Audio logs · journal entries · transport manifests · maps · records · orientation manuals · structures and objects left behind** |
> | ⛔ **NO** | **INADMISSIBLE.** ***It is not a material; it is an ONGOING NATIONAL PRESENCE wearing a material's clothing.*** *A staffed facility, a maintained supply line, an operating institution, anything whose continued existence requires the nation to keep it running* |

## ⛔ WHAT THIS DOES AND DOES NOT CHANGE

| | |
|---|---|
| ⛔ **UNCHANGED — the law itself** | **A site's builders, flag, nationality, lineage and fate are still GPS-only** — *a coordinate, never a cause, an identity, or a history.* **A city is still characterized by WHO LIVES THERE, not by whose station it occupies** |
| ✅ **CLARIFIED** | ***The RECORD is severable from the OCCUPANCY that produced it*** — **and the persistence test is what severs them.** *Reconstruction from inherited material is a legitimate founding activity, not a GPS breach* |
| ⚠ **STILL FORBIDDEN** | **Inferring the character, temperament or culture of the founding population FROM the operator nationality.** ⭐ *`DR-7` admits the MATERIALS. It admits nothing about WHO MADE THEM* |

> ### ⭐⭐ THE RULING IS ALREADY LEGIBLE IN THE LINE THAT PROMPTED IT
> **`Specs/Davis.md` `L127`:** *"No living environmental **knowledge** survived that chain of handoffs — **but**
> preserved journals, logs, and orientation manuals left behind across the centuries gave the exiles a real
> documentary starting point."*
> ⭐ ***The LIVING institution did not survive — it required occupation. The WRITTEN RECORD did — it does not.***
> **The line was already drawing the distinction this ruling draws**, which is why three independent readers
> could each sense a defect and none could name it.

> ### ⛔⛔ WORKED PRECEDENT EXISTS AND IS **DELIBERATELY NOT ENUMERATED HERE**
> **The developer named several other cities where inherited pre-war material is already load-bearing in canon,
> and instructed that they NOT be written into the subject city's documents** — ***"each city is supposed to be
> developed by its own merit and on its own terms."***
> ⛔ **They are omitted from this log for a second, stronger reason: this file is read by EVERY city pass.**
> ***Enumerating cross-city worked instances in a universally-read rules file is leak-register row 1, and it
> would rebuild exactly the surface the ONE LOCATION law exists to remove.*** ⭐ **The RULE generalizes. The
> INSTANCES do not travel.**
> ✅ **Recorded here only as: precedent exists, in more than one city, and predates this ruling.**

## How a pass applies it

1. **Name the material.** *A journal, a manifest, a map, an audio log, a structure.*
2. **Run the persistence test on it**, in one line, in the text.
3. ✅ **Admissible → use it as an ordinary `G4` founding input**, with no GPS tag and no conditional grading.
4. ⛔ **Fails → it is not inherited material at all.** *Do not down-weight it; exclude it.*
5. ⚠ **Never let the material's ORIGIN do characterizing work.** *The manifest is admissible; the nationality of whoever wrote it remains a coordinate.*

---

# 2026-09-16

## `DR-8` · ⛔⛔ **SYMBOL APPLICATION FOR CITIES IS DEFERRED — apply once the place is known, not before**

**Developer, verbatim:**

> *"Something I'd like to make an adjustment on is to postpone the usage of symbols (Planetary Symbols and
> Robot Elementals) until later, because when the results arise from the ULM, it might turn out that they
> contradict whichever symbols they already have. So, we'll apply the symbols after we know what the places
> are actually like."*

| | |
|---|---|
| ⛔ **Deferred — not opened, not cited, not corroboration** | `City_Symbol_Assignments.md` (Planet + Element), `Planetary_Symbols.md`, `Robot_Elementals.md` — for any city pass, at any generator tier |
| ✅ **Reconciled, once, after the fact** | Only once that city's own Phases 1–9 are written — confirmed, revised, or left explicitly open against what the pass actually found |
| ✅ **WHERE — settled `DR-8a`, same day** | **Step 4, Phase 10 (Catalog).** Not Step 5 — Phase 10 already has the full Phase 1–9 profile in hand by the time it's written, so nothing structural forces the determination later. Step 5 remains the backstop: if its own reconciliation pass surfaces a genuine contradiction, the Phase 10 symbol gets revised there like any other finding — but it does not make the primary call |
| ✅ **Unaffected** | The Zodiac Lens's non-assignment interrogation use (`03` Phase 10 §B2); district-scale Zodiac Personality Substrate work |
| ⚠ **A datasheet may still transcribe** | An assignment surfacing incidentally in another already-open source (e.g. inside `16_Per_City_Three_Tier_Run.md`'s own Notes) — flagged PROVISIONAL, never presented as the pass's own settled symbol |

**Relation to `DR-1`:** a different axis of the same instrument. `DR-1` pulled back six of eight Robot
Elemental *meanings* as under revision; `DR-8` governs *when in a pass* any of these systems — meanings
settled or not — may be read and used at all. Both hold simultaneously.

**Why:** the existing 34-of-35 city assignments in `City_Symbol_Assignments.md` are provenance-downstream of
an earlier, shallower personality read than the full 11-phase ULM produces. Using them as input, or even as
corroboration, risks a pass writing quietly toward an answer a fuller read would have contradicted.

**Full statement and mechanism:** `00_RUNBOOK.md` §C.7 · `02_Generators_Capability_and_Symbols.md` G1 ·
`Mechanical_Extraction_Field_Guide.md` Phase 10.

**Already applied:** Kunlun's and Vostok's own 19-file datasheet sets (`City_Development_Passes/Mirny_Subnet/
{Kunlun,Vostok}/Datasheets/`) — Kunlun's `16`-sourced Air-Element citations in `Phase_6.md`/`Phase_7.md`/
`Phase_10.md` were flagged PROVISIONAL in the same turn as this ruling.

---

# 2026-09-28 — *given at the close of Mirny's Step −1 (`City_Development_Passes/Mirny_Subnet/Mirny/00.1_Step_MINUS-1_Input_Contract.md`)*

## `DR-9` · ✅ **MIRNY'S FOUNDERS: EXILES FROM RUSSIA, CHINA AND AUSTRALIA**

**Developer, verbatim:** *"Exiles from a combination of Russia, China, and Australia."*

**What it settled:** the spec contradicted itself — "Primarily Russian exiles" (`Specs/Mirny.md` L174), Russia at
"the same non-founding status it holds here at Mirny" (L229), and Australia as a "founding wave" (L21). **The
founding population is all three.**

| | |
|---|---|
| ✅ **Now canon** | G4 "who" for Mirny: exiles from Russia, China and Australia |
| ⚠ **Spec lines now contradicted** | L152 "*Primarily* Russian" and L229's "non-founding status … here at Mirny" → **proposed-correction docket, never applied** (`00_RUNBOOK.md` L2859–2864) |
| ⛔ **Unchanged** | **The GPS law.** L152's reasoning — "Russia's Antarctic presence had always been significant; the exile city … reflected that weight" — stays excluded. **The Russian founders come from this ruling, not from the station operator's nationality** |
| ⏸️ **Not touched** | The deferred rename (`TODO.md` "Mirny Rename") |

## `DR-10` · ⛔ **"DEVELOPER VISION" NOTES ARE POST-ULM — NOT AN INPUT AT ANY STEP**

**Developer, verbatim:** *"That's for later. The 'developer vision' notes only happen after the entire ULM is
completely finished, so that's not something to worry about now."*

**Operative effect for Mirny:** `Specs/Mirny.md` L190 (*"Developer vision, established 2026-07-05"*) is **not an
input at any step of the pass, Step 5 included.** It belongs to the post-ULM annotation stage (see
`MASTER_Process_Tracker.md` §"SEQUENCING DECISION", item 1).
⚠ **Read as corpus-wide by its wording** ("only happen after the entire ULM is completely finished") — every
spec's developer-vision paragraph waits for the post-ULM stage. **Confirm if narrower.** → `DR-10a`.

## `DR-11` · ✅ **ROBOTS CARRY A NATIONAL ORIGIN — LEARNED BY IMMERSION AFTER COMING ONLINE**

**Developer, verbatim:** *"The robots definitely do carry a national origin, because in the process of learning and
developing their consciousness after they've come online, they learn the cultures that they're immersed in (very
similarly to humans). Robots just simply don't have equivalents to a 'childhood' or 'teenage years' or anything
like that, but they certainly do learn and absorb cultures."*

| | |
|---|---|
| ✅ **Resolves** | `00_RUNBOOK.md` §C.9b constraint 2 (L2119–2121): *"whether robots carry a national origin AT ALL is an open reserved question in this project."* **It is no longer open. They do.** |
| ⭐ **The mechanism, as stated** | **Learned, not built in:** a robot absorbs the cultures she is immersed in while her consciousness develops after coming online — as humans do, **without a childhood or adolescence** |
| ✅ **Consequence** | The composition tables' robot columns (which apply the human national-origin proportions) are **not** demoted on a "reserved question" ground. They carry the same standing as the human columns — see `DR-12` |
| ⚠ **Consistent with, not replacing,** | §C.9b's point that culture reaches robots "through the local culture the founding population built" (L2116–2120) and `Robot_Universals` Ch. 13's city-locality — **immersion is that mechanism** |
| ⏸️ **Follow-ons** | → `DR-11a` |

## `DR-12` · ✅ **COMPOSITION FIGURES: WEIGHTING FOR DERIVATION; WITHIN-TIER VALUES RANDOMIZED FOR REALISM**

**Developer, verbatim:** *"For the purposes of establishing the details of a location, it is indeed weighting, yes
… (even though, in terms of a census, they are in fact used as a head count)."* · *"The numbers were indeed
randomly adjusted so that they didn't all just read something like, '128,000', '256,000', '8,000' … I wanted the
numbers to feel realistic, so I asked [a previous session] to randomly adjust them for the sake of realism."*

| | |
|---|---|
| **For a location pass** | Per-nation figures are **weighting.** ✅ **The tiers and the city totals are the information.** ⛔ **No finding may rest on a within-tier difference** (e.g. one Significant nation outnumbering another) — those differences were randomized for realism and carry no meaning |
| **In-world** | The census *is* a headcount. Stating a figure as a population in-fiction is fine; **deriving a characterization from a within-tier gap is not** |
| **Disposition** | Per-nation table rows: **ADMITTED-DEMOTED** (readable; cannot ground a within-tier finding) — for humans and robots alike (`DR-11`) |
| **Scope** | Corpus-wide — every spec's per-nation table was built the same way (`Specs/<City>.md`'s own de-stacking note) |

## `DR-13` · ✅ **"AUSTRALIAN" (THE MIRNY SUBNET'S NICKNAME) IS GEOGRAPHIC ONLY**

**Developer, verbatim:** *"That's just a nickname, because of its geographical placement."* Admitted as a name; no
GPS-law question; it does no characterizing work.

---

# 2026-09-29 — rulings given during Mirny's Step 0 (Frame)

## `DR-14` · ⛔ **CST AND RWBEM ARE NOT PART OF THE ULM PASS**

**Developer, verbatim:** *"the CST and RWBEM are for later. Later!!! Not now!! Later!!!"* · *"We're not doing the CST
or the RWBEM now. Those need to wait until after the ULM is fully complete. Remove those from the ULM reading lists."*

| | |
|---|---|
| **Rule** | `Cultural_Synthesis_Techniques.md` and `Real-World_Basis_Extrapolation_Method.md` (and their `Disciplines/` copies) are **not read, not applied, and not cited as instruments** in any ULM pass. They run corpus-wide after all 38 cities' ULM (the 2026-09-28 breadth-first ruling, `MASTER_Process_Tracker.md` "SEQUENCING DECISION") |
| **Why it needed saying** | `00_RUNBOOK.md` Step 0.2 still listed both files among the `Disciplines/` reads; the 2026-09-28 ruling never reached it. Followed literally on Mirny's Step 0.2, and stopped by the developer |
| **Applied 2026-09-29** | Removed from the ULM reading lists: `00_RUNBOOK.md` Step 0.2, the vector-1 scan list (§A item 3), the REQUIRED-READ-WITH-SKIPS row and the `Disciplines/` table row · `PRE-TRIP_INSPECTION_RECIPE_TRIAL.md` Step 3's `T8` list · Mirny's `00.0_Pre-Trip_Inspection.md` Step 3 `T8` list |
| **Same day — Step 0's `T8` scope** | Developer's choice, *"Split it"*: the readers read the frame's sources; the orchestrator reads `Disciplines/` `00b` · `00d` · `00f` itself |

## `DR-15` · ✅ **REAL-WORLD COMPARABLES STAY IN THE ULM — FOR WHAT IS KNOWN TO EXIST; RWBEM LATER ADDS WHAT PROBABLY ALSO EXISTS**

**Developer, verbatim:** *"Definitely continue applying real-world comparables, for sure. In the ULM, they can
inspire things that we know for a fact exist in some particular Tepenian city. Later, during the RWBEM, they can
inspire *other things* that would *probably, very likely* additionally exist in that same particular Tepenian city."*

| | |
|---|---|
| **In the ULM** | `01` §5.3a substitute (3), real-world comparables, **is in-run** — supplied by the ULM's **own Step 3 research**, not by the RWBEM file. It grounds what is **known to exist** in the place |
| **In the RWBEM (later)** | The same comparables extend to what would **probably, very likely** also exist there |
| **Follow-on** | `01` L500 still defines the substitute as running *"via `Real-World_Basis_Extrapolation_Method.md`"* → **`DR-15a`** |

## `DR-16` · ⏸️ **HISTORIES COME AFTER THE ULM — THE ULM WORKS AT FULL CENSUS I**

**Developer, verbatim:** *"That's for later, once we begin building actual histories, and we can't build histories
until we have a very, very good idea of what sorts of places these are to begin with. For the purposes of the ULM,
just consider the full Census I numbers."* · On city founding dates: *"That's to-be-determined later. It'll depend on
a wide variety of worldbuilding factors, and is not something that can be known for any of the cities at this stage.
Only after the ULM is finished. The one exception to this rule is Palmer City, which was definitely established in
2564."* · On the census subnet totals: *"We'll wait until after the ULM is finished for all the cities. The raw,
specific numbers aren't really that important for right now."*

| | |
|---|---|
| **In the ULM** | A location is characterized **at its full Census I figure.** The Census I → II out-migration is **not** an in-run defining-event (G6) input; it is history, and histories are built **after** the ULM |
| **Founding dates** | **Not knowable at this stage for any city** — set after the ULM. ⭐ **Sole exception: Palmer City, established 2564** |
| **Census subnet totals** | Recomputation waits until all 38 cities' ULM is finished |

## `DR-17` · ✅ **SEVEN SUBNETS; THE TREATY'S REGIONAL FRAMEWORK IS A COMBINATION**

**Developer, verbatim:** *"Just for the sake of completion, let's say seven (counting Amundsen-Scott Station as
separate, even though it's technically a nexus, and not a subnet)."* · On `Falkland_Treaty/Scaffold.md` L49 (subnets
semi-autonomous because the treaty structured them) vs `Falkland_Treaty_Draft_v1.md` L62 (settlements may associate
at their own initiative): *"Something of a combination of the two. That's something we can go over after the ULM is
finished."*

## `DR-18` · ✅ **{{Bunger Hills City}} IS PART OF THE MIRNY SUBNET**

**Developer, verbatim:** *"it's part of the Mirny subnet, yes."* *(Placeholder name.)*

## `DR-19` · ✅ **THE ±3 WINDOW GATES NOTABLE ONLY; A FOUNDING NATION STANDS ON GEOGRAPHY, NEVER ON THE STATION**

**Developer, verbatim (2026-09-30):** on the ±3 solar-UTC window in `Upper_Earth_Immigration_Composition.md`:
*"Notable only, as written."* · On founding nations: *"in cities where the founding nation of the actual real-world
station it's based on is also geographically close to the location of the city, it does make sense that that same
nation could realistically play a central role in establishing the city. Some notable examples of this are the cities
of Marambio, Esperanza, and Belgrano being established by Argentina (because Argentina is almost immediately
accessible, on geographical scales)."* · *"Another notable example of this phenomenon is Australia playing a central
role in the establishment of the cities of Casey, Davis, and Mawson, since (in geographical terms) Australia is
extremely close to those locations and has (comparatively) easy access to the locations (relatively speaking)"*

| | |
|---|---|
| **The window** | Gates the **Notable** tier only. Large pools reach any city by size |
| **Founding nations** | Legitimate on **geography and access**. A real station's operator is a GPS coordinate only and is **never** a reason, at any tier, in any file |
| **Confirmed** | Argentina → Marambio · Esperanza · Belgrano. Australia → Casey · Davis · Mawson |

## `DR-20` · ⛔ **FOUNDING POPULATIONS RULED FOR EIGHT CITIES — EACH OVERTURNS ITS SPEC**

**Developer, verbatim (2026-09-30):**

| City | Ruling |
|---|---|
| **Dumont d'Urville** | *"The city of Dumont d'Urville would not have been established by France. The time zones are much too far away from each other. That city needs to be revisited"* |
| **Sejong** | *"Sejong formed as a primarily Anglo-Latin society by immigrants from North, Central, and South America. We'll need to look at in detail in order to figure out who first established it."* |
| **Juan Carlos** | *"Juan Carlos is essentially the same situation as Sejong."* |
| **Sayowa** | *"Sayowa, we'll need to look at in detail regarding time-zone proximities to get a better idea of who established it."* |
| **Dome Fuji** | *"Dome Fuji was established by devout religious disciples, and not associated with any particular country."* |
| **Rothera** | *"Rothera was primarily, most notably established by industrial workers from North America and Argentina, though with other nations being represented."* |
| **Fort McMurdo** | *"Fort McMurdo was established, first by miners from all over the country (looking to take advantage of harvesting raw materials from Mt. Erebus) and then later further-organized by clerics, bureaucrats, etc (also from all over the country, who were needed to organize the shipping, overseening, management, and logistics coordinators to ensure that raw materials made it to every city that needed it, and the de-facto capitol took shape there as a result."* · "The country" = *"Tepenia. Conclusively."* |
| **Zukelli** | Italy has no geographic proximity to Zukelli; flagged for census review — *"a problem for later, not now"* |

| | |
|---|---|
| **Status** | None of the eight had started the ULM; no pass work is lost. Each spec's `Founding population` line still contradicts its ruling until that city is revisited |
| **Open** | **`DR-20a`** — Sejong, Juan Carlos and Sayowa need a detailed look before any founder is written |

## `DR-21` · ✅ **FORT McMURDO'S CAPITAL STATUS AND ZHONGSHAN'S CHINESE FOUNDING, CONFIRMED**

**Developer, verbatim (2026-09-30):** *"I officially give you confirmation on both Fort McMurdo and Zhongshan. Now, at
the time of the Falkland Treaty, it's not called "China" anymore; it's The Sinian Federation. However, the people of
the Sinian Federation are, in fact, Chinese, so it is still perfectly accurate to say that Zhongshan is a
Chinese-founded, Chinese-established city; that's still true even though the country is called something else"*

| | |
|---|---|
| **Fort McMurdo** | Its de facto capital status rests on its `DR-20` founding: Mt. Erebus miners from all over Tepenia, then the clerics, bureaucrats and logistics coordinators who got raw materials to every city. Never on the real station's status. Written into `National_Capital_Candidates.md` |
| **Zhongshan** | Chinese-founded and Chinese-established, confirmed. Reaffirmed 2026-10-01: *"due to the immediate timezone proximity and geographical accessibility, it's perfectly reasonable that in the 2500s, it would still be the Chinese who would have control over Zhongshan Station… It's a similar instance as is the case with Marambio and Esperanza being established by Argentina"* |
| **Naming** | At the Treaty (2564) the state is **the Sinian Federation**, not "China". Its people are Chinese, so "Chinese-founded" is accurate. Name the **state** as the Sinian Federation where the period calls for it |

## `DR-22` · ✅ **FOUNDING ROLES ON TIME-ZONE PROXIMITY: ARGENTINA, UK AT HALLEY, NORWAY AT TROLL; PRINCESS ELISABETH AND SAYOWA OPEN**

**Developer, verbatim (2026-10-01):** *"Everything in terms of Argentina being a founding/establishing nation is
correct, because the only cities where Argentina is listed as a founder are Belgrano, Marambio, and Esperanza, all of
which are directly (or closely, in the case of Belgrano) geographically accessible by Argentina"* · *"In the case of
Halley, it makes geographical sense that the UK would have a central role in the establishment of the city of Halley,
because they're only maybe two, maybe three time-zones apart, which is allowed under the timezone-proximity rule."* ·
*"same applies in the case of Troll, as it's within near-perfect timezone alignment with Norway."* · *"Princess
Elisabeth and Sayowa, we'll need to figure out, because those are nowhere near geographically proximal."*

| City | Ruling |
|---|---|
| **Belgrano · Marambio · Esperanza** | Argentina's founding role confirmed, on geographic access. These are the only cities where Argentina is a founder |
| **Halley** | The UK has a **central founding role**, on time-zone proximity (two to three zones). This settles the UK's role. The file conflict over South Africa's founding wave is still open |
| **Troll** | Norway's founding role confirmed, on near-perfect time-zone alignment |
| **Princess Elisabeth** | **Not founded by Belgium.** *"along the timeline, in 2564, Belgium no longer exists. It got split and absorbed into France and the Netherlands in the early 2100s. That means that the city was established by somebody else."* **Founder ruled the same day:** *"`{{ Princess Elisabeth }}` realistically could be set up as a joint venture among the nations of the Scandinavian Trade Union."* It is a **joint STU founding** (on the developer's maps the STU is Norway, Sweden, Finland, Denmark, Iceland and the Faroes, with Greenland as an honorary member; ≈ UTC−2…+2 against Princess Elisabeth's ≈ UTC+2). The city **will be renamed** (placeholder `{{ Princess Elisabeth }}`), and the developer wants to **keep its clean-energy theme**, grounded in-world rather than in the real station's zero-emissions design. **Developer direction (same day):** *"especially in the early generations of the Second Interwar Period, `{{ Princess Elisabeth }}`… would've played a major, major core role in helping other cities set up their infrastructure around geothermal energy (whichever cities actually have access to it)."* Consequence: Belgium cannot appear as a nation anywhere in the 2564 census or composition |
| **Sayowa** | Open, as in `DR-20a`: not geographically proximal. *Ruled the same day: `DR-30`* |
| **Abowasa** | *"We've actually been looking for a founding nation for Abowasa. That one can be a joint venture (jointly-founded/jointly-established) between Italy and the Confederacy of Intermarium Nations (CIN)… the CIN is basically Eastern Europe, pretty much."* Abowasa ≈ UTC−1; Italy UTC+1; the CIN ≈ UTC+1 to +2. **Overturns** the spec's "Finnish and Swedish exiles, jointly" (`Specs/Halley subnet/Abowasa.md` L133). Also: *"that means that Italy would've been a founding nation for a city in the Halley subnet"*. Italy's founding role belongs here, not at Zukelli |
| **African founders** | *"there are no African countries that establish Tepenian cities"*, corrected the same day: *"South Africa does remain as the founder of Sanay, so that stays as-is"* (2026-10-01). **Sanay stays South African-founded.** **Signy** was partially founded by South Africa: *"Signy was also partially founded by South Africa. I'm thinking that at least one other country was involved in establishing the city, but South Africa definitely was, for sure."* Its co-founder(s) are open. South Africa's founding wave at **Halley** is still an open question. Reference for post-war nations: the developer's map files, `/home/kuroskalacs/Documents/Doll-Fi/media/y-files/Map Files/` (latest iteration per region; Africa unfinished) |
| **Janbogo** | *"in that case, it stays. The city of Janbogo is Korean-established"* — Korea's founding role confirmed on time-zone proximity (Janbogo ≈ UTC+11; Korea UTC+9 official, ≈ UTC+8 solar: two to three zones) |

## `DR-23` · ⏸️ **PRE-WAR NATIONS STAY IN THE CENSUS FOR NOW — POST-WAR FOUNDERS ARE A CST TASK**

**Developer, verbatim (2026-10-01):** *"so far as America, Canada, Italy, etc etc etc, we'll figure all that stuff out
later. For now, for the current time being, it's perfectly okay if the census and composition files are built on
pre-war nations, because once we get to establishing the Tepenian local city/municipal cultures (i.e., the CST), we'll
go back and identify founding nations and adjust the spec files anyway, so it's not necessary right now."*

| | |
|---|---|
| **Census and composition** | May stay built on **pre-war nations** (USA, Canada, Italy, Russia, Belgium…) until the CST |
| **At the CST** | Identify founding nations in **post-war** terms (the developer's map files; summary in `Post-War_Nations_Founder_Reference.md`) and adjust the spec files |
| **Not a license for heritage** | `DR-19` still binds: a founding nation stands on geography and access, never on the station |
| **Census: hands off until the ULM is done** | *"for now, don't worry about adjusting the census. That's a problem for later, after all of the cities have completely gone through the ULM. After that's done, *then* we'll take another look at the census"* (2026-10-01). No census or composition edits, including heritage tags and the "tells", until all 38 cities have finished the ULM |

## `DR-24` · ✅ **INFRASTRUCTURE CAN OUTLAST THE STATION'S FOUNDERS — `Settled:` LINES MAY NAME THE OPERATOR**

**Developer, verbatim (2026-10-01), on the Rothera and Mirny `Settled:` lines:** *"those are fine, because
infrastructure (provided it's maintained, or at least not-degraded) can perfectly reasonably outlast its real-world
station founders, so those can stay"*

| | |
|---|---|
| **Allowed** | Naming the real station, the nation or program that ran it, and its start year, as a statement about the **physical infrastructure** the exiles inherited (e.g. *"The BAS had operated at Rothera since 1975. The exile settlement inherited one of the most developed and well-maintained station sites"*) |
| **Still not allowed** (`DR-19`) | Using that operator as the reason for the city's **founders, identity, culture or ties**: e.g. "X exiles built on X's station… continuous X presence", "X's presence in Tepenia", "a statement of continuity" |

## `DR-25` · ✅ **A STATION CAN'T HAND DOWN A TRADITION — ONLY RECORDS**

**Developer, verbatim (2026-10-01):** *"in the case of "traditions" specifically, change those to
"records/logs/journals/manifests/maps/etc", because a "tradition" is personally passed down from one group of people to
another, which is not possible here. What the incoming Tepenians would've inherited was the records, logs, journals,
manifests, maps, etc."* Also: *"those "inherited `[xyz]` institution/tradition/etc" citations, those are fine"* apart
from the tradition wording; the Division of Industry run, research-topics list and Neo-Races method notes otherwise stay
as they are.

| | |
|---|---|
| **Can be inherited from a real station** | Its **records, logs, journals, manifests, maps** (and its physical infrastructure, `DR-24`) |
| **Cannot** | A **tradition**: that passes person to person, and no one carried it across the gap. A city's own tradition is fine when it starts with the city ("kept since the city's founding") |
| **Applied** | `Division_of_Industry/16_Per_City_Three_Tier_Run.md` (5 lines), Sinheung megasheet (2), DLC 5 Halley Candidate 21 (1) |
| **Records can draw people** (Sejong, same day) | *"since Sejong likely would've had logs, records, manifests, etc, in Korean (from its original station) and Spanish (from newcomers), just that right there could realistically brought about an internationally-represented community, as they possibly could've invited people who spoke either of those languages to translate, who could then have invited others from other countries, possibly producing something roughly, approximately akin to the Dutch foundings of New Amsterdam eventually producing New York City (although on a much, much, much, much, much smaller scale)."* Recorded in `Founding_Register.md` (Sejong) |
| **Research, equipment, techniques, results** (`DR-26`) | Also inheritable — see `DR-26` |
| **A discipline can be rediscovered** (Belgrano, same day) | *"that is true, that "discipline" cannot be passed down across a gap. However, it can be rediscovered by other people. Make a note to identify nation-cultures within up to 3 timezones (either before or after) from Belgrano who have strong discipline-based cultures, and could serve as prospective newcomers who would diligently revive the old ways."* Noted in `Station_Heritage_Removal_Tracker.md` R-2 |

# 2026-10-01 — rulings on the ULM files audit (`Cities/ULM_Files_Mistake_Audit.md`)

## `DR-26` · ✅ **NEWCOMERS CAN INHERIT A STATION'S RESEARCH, EQUIPMENT, TECHNIQUES AND RESULTS**

**Developer, verbatim:** *"it's perfectly possible for newcomers to inherit the research, equipment, techniques,
results, etc. That doesn't need to get thrown away"*

| | |
|---|---|
| **Inheritable** | Alongside records (`DR-25`) and infrastructure (`DR-24`): the station's **research** (data, results, ongoing datasets), its **equipment**, and its **techniques**. A city may take up research it found in the station's records and equipment and carry it on as its own |
| **Still not inheritable** | A **tradition** passed person to person (`DR-25`), and the station's operator or nation as a reason for the city's **founders, identity, culture or ties** (`DR-19`) |
| **Writing it** | *"inherited the station's research results, equipment and techniques"*, never *"the research heritage is continuous from the founding station"* |
| **Zhongshan** | The audit's D1 question. The habitation continuity stands, as already stated in `No_National_Stereotypes.md` L17 and `DR-21`. The station's research, equipment and techniques are inherited under this ruling. What is struck: "organic", "research heritage", CHINARE heritage, "administration", and every Zhongshan-versus-Sinheung/Shirayuki contrast (rule of one location) |

## `DR-27` · ✅ **RAW RECORDS GO TO AN ARCHIVE, NOT THE BIN**

**Developer, verbatim:** *"store all that stuff in an archive folder, because we might still be able to use it for
something, even if it's not directly relevant to the establishing of a city"*

| | |
|---|---|
| **What moves** | Raw verification and run records: `T8` reader files, `T8` round records, superseded single-reader files, per-city `_archive_`/`_Archive` folders, and the `Test_Runs/` run folders and preps |
| **Where** | `Archive/ULM_Records/` at the repo root, mirroring the original paths |
| **Status** | Not canon and **not an input** to any ULM, CST or RWBEM pass. Kept for possible later use. Excluded from the heritage check script and (at its rebuild) from the knowledge graph |
| **What stays in place and gets fixed** | Live pass outputs, methodology files, `COLD_RUN_CHECKLIST.md`, `RESUME_HERE.md`, `OBSERVATIONS_and_Methodology_Findings.md`, `RUN_LOG.md`, and the worked-example files the runbook points to |

## `DR-28` · ✅ **AUDIT RECOMMENDATIONS ADOPTED (D2–D4, D6–D8)**

**Developer, verbatim:** *"everything else, your recommendations should work fine."*

| | Ruling |
|---|---|
| **D2 Namesakes and real-site history** | A Saint already canon in `National_Holidays.md` stays as **Federation-wide** veneration. A city's identity, core value, founding logic or name-meaning is **never** derived from its namesake or the real site's history. Keeping a station's name is a naming fact only |
| **D3 Station life as a comparable** | General polar-station practice anywhere is an ordinary real-world comparable (`DR-15`). Anything about the station at the city's **own** coordinates (its operators' joint management, incidents, resupply, bans) is that site's history and not an input. Physical facts stay |
| **D4 `Resettled` / `Installation`** | A real station's occupancy is never a prior population. No city is typed `Installation` because a station stood at its coordinates. Inherited records, research and equipment stay admissible as such |
| **D6 Census-tier ties** | Ties resting on census tiers wait for the post-ULM census review (`DR-23`). Only station-based wording is struck; the tie itself is never deleted |
| **D7 Unruled founders** | Station-derived founder lines for unruled cities read "UNRULED (Founding Register)" in ULM and datasheet files; the spec lines join the revisit list |
| **D8 "Inherited institution/capacity"** | Kept, per `DR-25`. Only the words "tradition" and "heritage" are struck. A guild "continuing the founding station's scientific mission" becomes a city that took up the station's research from its records and equipment (`DR-26`) |

## `DR-29` · ✅ **DAVIS AND SHIRAYUKI STAY; SEJONG AND LAZAR TO BE REVISITED**

**Developer, verbatim:** *"in terms of your findings for Davis and Shirayuki, Davis can stay as is, because (due to
geographical proximity), it's perfectly reasonable that Davis actually would've been founded and established by
Australians, so that works just fine. Shirayuki also has a Japanese founding population, so that can stay, too.
However, Sejong and Lazar will both need to be revisited."*

| | |
|---|---|
| **Davis** | Australian founding stands on geographic proximity. The spec's Australian founding-wave lines and the ties they draw to Casey and Mirny **stay as written** (audit Part C, Davis rows withdrawn) |
| **Shirayuki** | The Japanese founding population stands. The spec stays; its lines about **Sejong** and **Lazar** are handled by those two cities' revisits |
| **Sejong** | Revisit (already ruled not Korean, `DR-20`) |
| **Lazar** | **Revisit, new.** Its founders are unruled, and the spec's "founding Russian demographic" and its "coalescing with the… Russian Novolazarevskaya station" story come from the station |

## `DR-30` · ✅ **SAYOWA: FIRST ESTABLISHED BY THE CIN OR KAZAKHSTAN, INDUSTRIALIZED BY KAZAKH INDUSTRIALISTS**

**Developer, verbatim (2026-10-01):** *"the actual, real-world "Syowa/Showa" Station is nowhere near Japan. Not even
close. However, I did notice that, in near-perfect alignment with that particular GPS location were the Confederacy
of Intermarium Nations (the CIN), Russia, and Kazakhstan; three cultures that I personally have lived through and
known to have cultures of hardworking men who are capable of facing brutal conditions and achieving incredible
results. We already have the currently-yet-unnamed city of `{{ Abowasa }}` as being founded and established via a
joint venture by the CIN and Italy, so for `{{ Syowa/Showa }}`, I was thinking to have that city first established by
either the CIN or Kazakhstan, and then become industrialized primarily, most notably, by Kazakh industrialists, and it
later became the city that it is during the Second Interwar Period. It still gets its status as a heavily industrial
city, with all its shipping/freighter activity; it's just a "change in flag"."*

| | |
|---|---|
| **Founders** | **First established by the CIN or by Kazakhstan** — which of the two is still open. Then **industrialized primarily by Kazakh industrialists** |
| **Basis** | Time-zone proximity: Sayowa ≈ solar UTC+3; the CIN ≈ +1…+2; Kazakhstan ≈ +3…+6 (`Post-War_Nations_Founder_Reference.md`). Not Japan. Russia aligns too but was not named as a founder |
| **What stays** | Its status as a **heavily industrial city with its shipping and freighter activity**. The change is the founders ("a change in flag"), not the city's function |
| **Closes** | The Sayowa half of `DR-20a` and `DR-22`'s "Sayowa: open". **Still open:** CIN or Kazakhstan as the first establisher; whether the name changes (the developer wrote it as a placeholder, `{{ Syowa/Showa }}`) |
| **Still to do** | Sayowa stays on the revisit list: its spec, culture, catalog and datasheet text still carry the Japanese founding. The census is untouched until the full ULM is done (`DR-23`) |

## `DR-31` · ✅ **THE LAW FILE, `CLAUDE.md` AND THE HOOK — APPROVED CHANGES; THE ACTS ARE A HAZY RANGE**

**Developer, 2026-10-01, item by item on the proposed changes to `No_National_Stereotypes.md`:** "station-builder
nation" wherever the station's builder is meant · L30 rewritten · *"we use the founding register file to determine
who the founders are"* · the worked case becomes Argentina (*"if only one, I think Argentina is the better example"*) ·
Zhongshan's exception rests on access · *"Records, research, results, equipment, and techniques can also be inherited
as well"* · "ex-program exiles" replaced · "identities" → "stories" · on naming: *"If no historical figure, fact, etc
is immediately apparent, don't force one. It's better to input nothing, than to create something wrong as being
'fact'"*.

| | |
|---|---|
| **The Acts** | *"it's more of a hazy range. The exact dates are better-left for after the new vignettes are finished, and we figure out what order they go in and roughly how far apart they're spaced along a timeline."* The "first 18%" / "~40–50 years" / "about 200 of 248 years" figures are gone from the law file, the era README, the runbook, the reference sheets, the Neo-Races framework and the pass files; Act 1 is "2564 → somewhere in the 2600s, a hazy range" |
| **`World_History_Reference.md`** | *"position/location, not 'possession'"* — the stations' positions are the source of city geography, coordinates only |
| **`CLAUDE.md`** | Rule (1) now says founders come only from the Founding Register, on geography and access |
| **The search hook** | Stays OFF: *"while it was turned on, it ended up causing infinitely more problems than it solved"* |
| **Applied 2026-10-01** | `No_National_Stereotypes.md` (both repos' references follow it: the ULM quick-reference sheet and `Human_Universals_Culture_Framework.md` §1) |

## `DR-32` · ✅ **NAMESAKES ARE NEVER A BASIS FOR DATA · SAYOWA WILL BE RENAMED · MAWSON/KAZAKHSTAN NOTED**

**Developer, verbatim (2026-10-01):** *"namesakes are never a basis for data. Those are strictly just neat, interesting
in-world details"* · on Sayowa's placeholder name: *"`{{ Syowa/Showa }}` is guaranteed to be renamed. At the moment, I
currently have no idea what, but it will definitely get a new name for sure"* · on Mawson: *"Mawson is actually
directly underneath Kazakhstan, so that could very well be a valid option for a founding nation"*

| | |
|---|---|
| **Namesakes** | A city's namesake (a person the real station or the city is named for) is **flavor only**: a neat in-world detail, never an input, a tie, a reason or data. Applies to the Davis↔Mawson connection: the Aurora relief voyage may appear as an in-world detail but grounds no tie. The two cities' tie, if any, stands on the Register and the map |
| **Sayowa** | **Will be renamed** (new name not yet chosen; add to the rename list `R-17`). `{{ Syowa/Showa }}` stays a placeholder until then |
| **Mawson** | **~~An option noted, not a ruling.~~ ✅ RULED in `DR-33`, 2026-10-03: Australia and Kazakhstan are co-founders.** Kazakhstan (≈ +3…+6; Mawson ≈ +4). Mongolia was a mis-sighting on the map |

---

## `DR-33` · ✅ **MAWSON: CO-FOUNDED BY AUSTRALIA AND KAZAKHSTAN · SIGNY'S SOUTH AFRICAN ROLE CONFIRMED · FOUNDING-NATION AUDIT AND PROPOSALS ARE ANY-HOUR WORK**

**Developer, verbatim (2026-10-03):** on Signy: *"it is perfectly geographically feasible for it to have been established partially in part by South Africa."* · on Mawson: *"let's write Mawson as having co-founder nations between Australia and Kazakhstan."* · on hours: *"this task can run outside of designated hours, because it's really me who's doing the majority of the thinking."*

| | |
|---|---|
| **Mawson** | **Founders: Australia and Kazakhstan, jointly.** Australia stands on `DR-19` (geography and access; its nearest zone is +8 against Mawson's +4, a gap of 4, a ruled exception to the "two, maybe three" test); Kazakhstan stands on geography (Mawson lies directly south of it; zone gap 0). Closes `R-23`. **Supersedes** the *"option noted, not a ruling"* row of `DR-32` |
| **Signy** | South Africa's **partial** founding is **confirmed** as geographically feasible (gap 4 on the zone test; the Cape Town–South Orkney crossing). The co-founder(s) remain open |
| **Hours** | The **Founding Register audit and proposals** are not restricted to the 05:00–14:59 window (the developer makes the decisions; the session does the arithmetic and assembly). **Scope: this task only.** Proposals are candidates the developer rules, never canon |
| **Follow-on** | `Mawson.md`'s `Founding population` line is a spec revisit item (it names Australia alone): add to the revisit queue; **no spec edited now**. `Sayowa` (`DR-30`) already names Kazakhstan as an industrializer; the two rulings are independent and neither is justified by the other |

---

## `DR-34` · ✅ **SIX FOUNDING ROWS RULED FROM THE PROPOSALS · SEJONG, NEUMAYER, VOSTOK DIRECTION · "RUSSIA" IS THE CORE STATE**

**Developer, verbatim (2026-10-03):** *"cities that I actually really, really like your 'proposed founder(s)' suggestions for: Port Lockroy, Juan Carlos, Lazar, Kunlun, `{{ Bunger Hills City }}` (yet-to-be-named), and Scott. We can confirm those on the founding roster file as canon."*

| | |
|---|---|
| **Port Lockroy** | **Chile** |
| **Juan Carlos** | A primarily Anglo-Latin society of immigrants from the Americas (`DR-20`); **first founders: Uruguay** |
| **Lazar** | **Russia (the core state) and the CIN, as two communities that coalesced**; the spec's Indian half is replaced (no South Asian population, `NNS` L44) |
| **Kunlun** | **The founding stock of Vostok (the launching community, via Highway 37), plus the Sinian Federation (China)**; a robot-only city, so *founding nation* is the robots' learned origin (`DR-11`). **Depends on Vostok's final ruling** |
| **{{Bunger Hills City}}** | **Indonesia and Malaysia, jointly**. The city is yet to be named |
| **Scott** | **New Zealand** |

**Direction given, then ruled in `DR-35`** (same day):
- **Sejong:** *"Chile first, then English-speaking arrivals"*, **then** they *"would invite people first from Palmer City (which has representation from every country) and then later from Korea, to help translate the records, logs, manifests"* of the inherited setting.
- **Neumayer:** *"the Netherlands and Austro-Bavaria (since they'd be able to make the quickest re-upstart of the setting)."*
- **Vostok:** *"Mongolia definitely"*, but **not Russia**: *"it would be one of the resulting countries, in all likelihood probably either Siberia or Kunnarantaiga"* (the Russia map series, `/media/y-files/Map Files/Russia/`).

**⭐ "Russia" is the core state, not the old whole.** In the authoritative series (`02 reorganization/09 follow-up`) **Russia** is the Moscow-area core (zones +2…+3); Buryatia, Irkutsk and Chita belong to **Künnarantaiga**; **Siberia** is the west-Siberian band (Novosibirsk, Omsk, Tomsk, Tyumen, Krasnoyarsk). Wherever a pool or a founder says "Russia", read the **core state** unless a successor is named. **Consequence for later:** `DR-9` names *Russia* for Mirny in pre-war terms; the CST recast will need a successor state (Mirny's zone is +6).

| | |
|---|---|
| **Follow-on** | The six specs' `Founding population` lines contradict their rows until revisited (a post-ULM revisit item; **no spec edited now**). Gateway statements in the rows are **general knowledge, not researched** (`LAW 0-R`) |
| **Hours** | Founding-Register work stays any-hour (`DR-33`) |

---

## `DR-35` · ✅ **VOSTOK, SEJONG AND NEUMAYER RULED**

**Developer, verbatim (2026-10-03):** *"Go with Künnarantaiga for Vostok (as a joint-establishment with Mongolia), confirm Sejong (with Palmer City, then Korea, etc), and confirm Neumayer (with The Netherlands and Austro-Bavaria)."*

| City | Ruling |
|---|---|
| **Vostok** | **Künnarantaiga and Mongolia, jointly.** Künnarantaiga is a successor of the old Russia in the developer's maps; **not Russia itself** (Siberia and Tuva were the other zone-aligned successors and are not chosen) |
| **Sejong** | A primarily Anglo-Latin society of immigrants from the Americas: **first founders Chile; then English-speaking arrivals; then people invited from Palmer City** (canon: representation from every country) **and later from Korea**, to translate the inherited records, logs and manifests. Korea's later role is as translators, not founders |
| **Neumayer** | **The Netherlands and Austro-Bavaria, jointly** |
| **Kunlun (follow-on)** | Its stock follows Vostok: **Künnarantaiga and Mongolia, plus the Sinian Federation** (`DR-34`) |
| **Closes** | `DR-20a` (who first established Sejong and Juan Carlos): Sejong **Chile**, Juan Carlos **Uruguay** (`DR-34`). The *"Direction given, not yet ruled"* paragraph of `DR-34` is now ruled |

---

## `DR-36` · ✅ **`{{ Abowasa }}` IS RENAMED SANTA LUCE**

**Developer, verbatim (2026-10-03):** *"just from the possibilities alone, I can already confirm that `{{ Abowasa }}` officially gets renamed to Santa Luce, and this is for a few reasons. Not only due to the similarity to "Santa Maria", but also, "Luce" meaning "light" (and therefore, not committing an act of blasphemy), plus, to native Polish-speakers, the pronunciation of the word "Luce" would be identical across both Intermarians and Italians"*

| | |
|---|---|
| **Ruling** | The city formerly `{{ Abowasa }}` is named **Santa Luce**. Italian *santa* "saint" + *luce* "light". Closes `R-16`. Chosen from the candidate set in `Cities/City_Renaming_Candidates_2026-10-03.md` (§2) |
| **Developer's stated reasons** | (1) it follows the "Santa Maria" line (`R-16`); (2) *luce* is "light", so no blasphemy; (3) the developer's belief that the pronunciation is the same for Italians and Intermarians (see the correction below) |
| **Founders unchanged** | Italy and the CIN, jointly (`DR-22`). The new name is *not* a reason for any founding fact (`DR-32`: names are flavor, never data) |
| **Real-world note** | Santa Luce is also a real Tuscan comune (pop. ~1,600, Pisa province), an altered form of Santa Lucia. A coincidence of name, not an input |
| **⚠ Pronunciation: a correction to reason (3), recorded, not ruled** | In Italian *luce* is /ˈlu.tʃe/ ("LOO-cheh"). Polish, Czech, Slovak, Hungarian, Slovene and Serbo-Croatian write the sound /ts/ as ⟨c⟩, so a speaker reading the spelling *Luce* says "LOO-tseh", **not** the Italian sound. Romanian and Moldovan read ⟨ce⟩ as /tʃe/, the same as Italian. So the shared-pronunciation premise holds for the Romanian-speaking Intermarians only. **Awaiting the developer:** the divergence can stand as in-world texture (two spoken forms of one written name), and Phase 8 could use it; or the premise is dropped. Neither is written into canon yet |
| **Still to do** | The rename sweep (about 179 files plus 29 Background-Lore files that are **never** edited): needs the developer's OK on the plan. Until then the old text still reads *Abowasa* and `{{ Abowasa }}` stays the working designation in files; the **Tepenia maps already use Santa Luce** |

---

## `DR-37` · ✅ **`{{ Sayowa }}` IS RENAMED TEMIRÖTKEL (темірөткел)**

**Developer, verbatim (2026-10-03):** *"for `{{ Sayowa }}`, how about "темірөткел" ("Iron Crossing/Passage")?"* → *"Excellent. Temirotkel (темірөткел) is confirmed as official for `{{ Sayowa }}`"*

**Developer, verbatim (2026-10-03), romanization:** *"and the romanization would be "Temirötkel" for темірөткел"*

| | |
|---|---|
| **Ruling** | The city formerly `{{ Syowa/Showa }}` / `Sayowa` is named **Temirötkel** (Kazakh **темірөткел**). **The official romanization is `Temirötkel`, with the ö, by developer ruling.** *(Wiktionary's Latin for the parts is* temır *and* ötkel*; the developer's form uses a plain* i*. A diacritic-free variant "Temirotkel" is not ruled either way.)* Kazakh *темір* "iron" + *өткел* "crossing, passage; ford": "Iron Crossing". Closes the Sayowa half of `R-17` and `DR-32`'s "Sayowa will be renamed" |
| **Research basis** | *өткел* verified in two sources (Wiktionary; Kazakh Wikipedia, which uses it for a ford, a pedestrian or military crossing, a mountain pass and the Northwest Passage). *темір* verified in Wiktionary. **The compound is a coinage**: zero hits for "Темірөткел" or "темір өткел" on Kazakh Wikipedia, built on the real one-word pattern of *теміржол* and *Темиртау*. Search was unavailable (budget spent); a second dictionary for *темір* is still owed |
| **Founders unchanged** | First established by the CIN **or** Kazakhstan (still open), then industrialized primarily by Kazakh industrialists (`DR-30`). The name does **not** decide the first establisher; it reads naturally as the industrialists' name for the city. The name is flavor, not data (`DR-32`) |
| **Open, not ruled** | (a) which of the CIN or Kazakhstan first established it; (b) the in-game pronunciation and stress (Kazakh stress falls on the last syllable: "teh-meer-ot-KEL"); (c) whether the English gloss "Iron Crossing" is shown anywhere (it echoes "Iron Cross") |
| **Still to do** | The single rename sweep, **held by the developer until all four names are settled**. Until then the old name stays as the working designation in files |

---

## `DR-38` · ✅ **`{{ Princess Elisabeth }}` IS RENAMED UTSTEIN (native form UTSTEINEN)**

**Developer, verbatim (2026-10-03):** *"For `{{ Princess Elisabeth }}`, yeah, I would say that "Utstein" ("Utsteinen") works the best."* · on which form is the city's name: *"Utstein is the English (national) name, and Utsteinen is the "native" name (similar to the way that Göteborg is noted as "Gothenburg" in English/International"*

| | |
|---|---|
| **Ruling** | The city formerly `{{ Princess Elisabeth }}` is named **Utstein** (the English / national form) and **Utsteinen** (the native Norwegian form). Same pattern as Göteborg / Gothenburg: one place, a native name and an English one. Closes the Princess Elisabeth half of `R-17`. Chosen from the candidate set in `Cities/City_Renaming_Candidates_2026-10-03.md` (§4, candidate 1) |
| **Meaning** | Norwegian *ut* "out" + *stein* "stone": **"the outer stone"** (*Utsteinen* with the definite ending: "the Outer Stone"). The Norwegian Polar Institute place-name API records it as the real nunatak's own name (origin: Norwegian, proposed by "Sør-Rondane 1957"), named for its position north of the Viking Heights. The city takes its mountain's name; the princess and the station are not in it |
| **Founders unchanged** | The Scandinavian Trade Union nations, jointly (`DR-22`). The name is flavor, never data (`DR-32`) |
| **Which form where** | Per the developer: **Utstein** in English / national text; **Utsteinen** as the native form. Exactly which in-game contexts use which is not ruled (a Phase 8 / catalog question) |
| **Real-world note** | Utstein Abbey and Utstein Church (near Stavanger), the "Utstein Style" cardiac-arrest guidelines and a submarine class share the root. A coincidence of name, not an input. The pronunciation guide "OOT-stine" is the researcher's approximation and is UNVERIFIED |
| **Still to do** | The single rename sweep, **held by the developer until all four names are settled** (three are now ruled; Bunger Hills City remains). Until then the old name stays the working designation in files |

---

## `DR-39` · ✅ **`{{ Bunger Hills City }}` IS RENAMED RELUNG PANEN**

**Developer, verbatim (2026-10-03):** *"I think we can go with "Relung Panen""* · after the question *"would it make grammatical sense to call a place "Relung Panen"?"*

| | |
|---|---|
| **Ruling** | The city formerly `{{ Bunger Hills City }}` is named **Relung Panen**. Indonesian *relung* + *panen*. Closes the last open name of the four (`DR-36` Santa Luce, `DR-37` Temirötkel, `DR-38` Utstein, `DR-39` Relung Panen) and `DRQ-05c` (the name). The Casey spur is now "the Relung Panen Spur" |
| **Meaning** | *Relung* (KBBI, noun): "a hollow or depression in earth or mountainside; a niche in a temple or building for placing statues". *Panen* (KBBI, noun): "harvesting crops from fields or gardens". Head noun first, modifier second: "the harvest hollow / the hollow of the harvest" (compare *relung hati*, *relung ekologi*). **The oasis is a hollow walled in by ice and its job is the harvest**: the name states both |
| **Founders unchanged** | Indonesia and Malaysia, jointly (`DR-34`). The name is flavor, never data (`DR-32`) |
| **Research basis** | Both words verified in KBBI (`kbbi.kemendikdasmen.go.id`); the phrase "relung panen" has **zero hits** on Indonesian Wikipedia: **a coinage** on a standard construction. Web search was unavailable (budget spent) |
| **Open, not ruled** | (a) Kamus Dewan labels *panen* **Javanese** (Malaysians would say *tuaian*), so a Malay-natural form "Relung Tuaian" exists and was not verified; (b) pronunciation ("ruh-LUNG PAH-nen" is the researchers' respelling, unverified); (c) whether it is ever shortened to "Relung" |
| **Still to do** | The single rename sweep the developer ordered: *"Wait until all four names are settled, then just do one single sweep."* All four are now settled |

---

## `DR-40` · ✅ **PORT LOCKROY IS RENAMED PUERTO ABRIGO**
**Developer, verbatim (2026-10-03):** *"Port Lockroy --> Puerto Abrigo [conclusive]"*

| | |
|---|---|
| **Ruling** | Port Lockroy is named **Puerto Abrigo**. Spanish *puerto* "port" + *abrigo* "a coastal spot where ships shelter from wind, waves and currents" (nautical sense; also "overcoat", "protection"). Chosen from `City_Renaming_Candidates_Batch2_2026-10-03.md` §1. Founders unchanged: Chile (`DR-34`) |
| **Basis** | The harbor's defining fact is its natural shelter behind Goudier Island. Verified on es.wiktionary, en.wiktionary and WordReference's DLE text; the RAE itself was unreachable (403). No town or port of this exact name was found; the idiom *de abrigo* ("troublesome") exists only inside that phrase |
| **Still to do** | The batch-2 sweep, **held until all four batch-2 names are settled** (Sejong is still open), and the Mirny-pass inputs held as before |

## `DR-41` · ✅ **JUAN CARLOS IS RENAMED PERGAMINO**
**Developer, verbatim (2026-10-03):** *"Juan Carlos --> Pergamino // (as it means "Parchment") [conclusive]"*

| | |
|---|---|
| **Ruling** | Juan Carlos is named **Pergamino**. Spanish *pergamino* "parchment": animal skin prepared for writing, hence a written title or document (es.wiktionary; from Greek *pergamēnḗ*, "of Pérgamo"). It fits the city's canonical function (Tepenia's first bureaucratic archive). Founders unchanged: Uruguay first (`DR-34`) |
| **⚠ Collision, recorded for the developer** | **Pergamino is also a real city in Buenos Aires Province, Argentina** (the seat of the Pergamino partido; es.wikipedia disambiguation), on the Río de la Plata side of the Uruguay-first founders' own region. A coincidence of name, not an input (`DR-32`); not a reason to change the ruling |
| **Not checked** | Rioplatense and Chilean slang (no regional label on es.wiktionary; no lunfardo source reachable) |
| **Still to do** | The batch-2 sweep, held as above |

## `DR-42` · ✅ **VOSTOK IS RENAMED ARIUN NUUR (Ариун Нуур); THE CENTRAL SCIENTIFIC DISTRICT KEEPS "VOSTOK"**
**Developer, verbatim (2026-10-03):** *"Vostok --> Ariun Nuur (Ариун Нуур) [conclusive]"* · earlier the same day: *"…with the central scientific district still being called "Vostok" out of a sense of honoring and respect for history and the past scientists who dedicated (and possibly even sacrificed) their lives so that Tepenians could have a city of scientific research"*

| | |
|---|---|
| **Ruling** | The city is named **Ariun Nuur** (Mongolian **Ариун Нуур**). *Ариун* "pure, clear, clean; holy" (en.wiktionary; ru.wiktionary gives "sacred") + *нуур* "lake": "the pure lake", for the subglacial Lake Vostok beneath it. **The central scientific district keeps the name "Vostok"**, as a deliberate honor to the past scientists. Founders unchanged: Künnarantaiga and Mongolia (`DR-35`) |
| **Basis** | Mongolian words, verified once or twice on Wiktionary (*ариун* PARTLY: the two Wiktionaries differ on "pure" vs "sacred"); *нуур* confirmed. The two-word phrase "Ариун Нуур" returned no Wikipedia hit, so it is a plain adjective-plus-noun phrase, not an attested place name |
| **Open** | the district's boundaries and exactly what "Vostok" names inside Ariun Nuur are not set; whether the name is written "Ariun Nuur" or "Ariun-Nuur" in Tepenian text |
| **Still to do** | The batch-2 sweep, held as above |

---

## `DR-43` · ✅ **SEJONG IS RENAMED CONTRAPUNTO — ALL FOUR BATCH-2 NAMES SETTLED**
**Developer, verbatim (2026-10-03):** *"I'm especially liking "Contrapunto""* → *confirmed as final* (answer to "Is Contrapunto your final pick for Sejong?": **"Final: record it as DR-43"**)

| | |
|---|---|
| **Ruling** | Sejong is named **Contrapunto**. Spanish *contrapunto*: the technique of independent melodies heard together; **in Chile, Argentina and Uruguay also a verse duel between two improvising poets, each answering the other** (es.wiktionary; DAMER). The name from the Chilean first founders, in Spanish (developer's earlier answer). Founders unchanged: Chile first, then English-speaking arrivals, then Palmer City, then Korea as translators (`DR-35`) |
| **Chosen from** | `City_Renaming_Candidates_Batch2_2026-10-03.md` §3c (the "meeting place / melting pot" round) |
| **Known costs** | four syllables; Aldous Huxley's *Point Counter Point* appeared in Spanish as *Contrapunto*; a Caracas news portal and a Peruvian TV show; no Chilean or Argentine place found. Chilean slang could not be checked (no corpus reachable), so a Chilean reader should confirm |
| **Batch 2 is now complete** | Port Lockroy → **Puerto Abrigo** (`DR-40`) · Juan Carlos → **Pergamino** (`DR-41`) · Sejong → **Contrapunto** (`DR-43`) · Vostok → **Ariun Nuur** (`DR-42`; the central scientific district keeps "Vostok"). Mirny remains "eventually" |
| **Sweep ruling (developer, same day)** | **Sweep the non-held files now; the 6 held Mirny-pass inputs later** (after the Mirny pass finishes), when the held-file tool will cover both batches |

---

## `DR-44` · ✅ **THE REMAINING FOUNDING ROWS RULED: ALL 38 CITIES NOW HAVE A RULED FOUNDING (HALLEY'S "CENTRAL ROLE" AND TEMIRÖTKEL'S FIRST ESTABLISHER STAY PARTIAL)**

**Developer, verbatim (2026-10-03):** *"At the moment, Australia is rather heavily overrepresented in founding nations. I'm not saying that Zukelli shouldn't be Australian-founded. Just that maybe one of the other Australian-founded cities can be founded by someone else. Not a requirement; just a thought for consideration."* · *"Dumont d'Urville can definitely have been founded by Japan. That makes excellent sense."* · *"Byrd was rather less founded by any Upper-Earth country, and more by a joint team of first-wave Tepenians from the Peninsula and the Halley coast."* · *"For Signy, yeah, that works."* · *"Everything else looks fine."* · *"for Shirayuki and Sinheung … I would change that to geography being an additional factor, on top of the agreement at the Court of Jeju-Do"* · *"all of the 'Ruled founders' listings are right"* (for Rothera, Santa Luce, Utstein, Dome Fuji, Fort McMurdo)

| Row | Ruling |
|---|---|
| **Dumont d'Urville** | **Japan** (zone gap 0; Adélie Land at 140°01′E lies on almost the same meridian as Tokyo). Not France |
| **Byrd** | **A joint team of first-wave Tepenians from the Peninsula (the Palmer subnet) and the Halley coast (the Halley subnet).** Not founded by any Upper-Earth country; the zone test does not apply. Supersedes the spec's "American exiles" |
| **Signy** | **South Africa (partly) and Brazil.** Brazil: zone gap 0 |
| **Zukelli** | **Australia** (zone gap 1), from the developer's shortlist. Not Italy |
| **Denison** | **Australia** (zone gap 0; Commonwealth Bay is almost due south of Tasmania) |
| **Cape Adare** | **Mixed; no single dominant national community**: an empty slot by ruling (the empty-slot law), not a gap |
| **Palmer City · Amundsen Station · Concordia** | **Not nation-based.** Palmer City: three groups united by their relationship to robots (`DR-16`). Amundsen Station: rotating multi-subnet technical crews. Concordia: robots and human partners who went inland, then waves of coastal refugees; the French/Italian station is not a reason (`DR-19`) |
| **Shirayuki · Sinheung** | Japan and Korea stay, **by the Jeju-do court's diplomatic allocation, with geography (zone gap 3 to the Prydz Bay coast) as an ADDITIONAL factor** on top of it. Not a rewrite of the basis. Closes `FQ-13c` |
| **Rothera · Santa Luce · Utstein · Dome Fuji · Fort McMurdo** | Re-statused ⛔ → ✅: the register's founders were right, the **specs** still contradict them (revisit items). **Consequence for Rothera:** Argentina stays a founder alongside North America, so `DR-22`'s "only Belgrano, Marambio and Esperanza" described the specs as they then stood; Argentina founds **four** cities. Closes `FQ-13b` *(inferred from "all the ruled founders listings are right"; confirm if wrong)* |

**Open thought (not a requirement), `FQ-20`:** Australia was a founder of six cities (Mawson with Kazakhstan, Mirny, Casey, Davis, Denison, Zukelli; Mawson was then removed, `DR-45`). The developer asks whether **one of the other Australian-founded cities** could be founded by someone else, while stressing that Zukelli itself may well stay Australian-founded. **No row changed.** The register's own measured pools: Denison could be Papua New Guinea or Künnarantaiga (zone gap 0), New Zealand, Korea or Indonesia (gap 1), or a joint founding; Casey and Davis (`DR-19`) are already ruled.

**Still not researched:** the gateway statements (`FQ-15`). **Still to do:** the spec revisits for every row whose spec contradicts the register (the check script lists them).

---

## `DR-45` · ✅ **MAWSON: AUSTRALIA REMOVED AS A FOUNDER; KAZAKHSTAN STAYS, JOINTLY WITH A CO-FOUNDER TO BE CHOSEN**

> ⚠ **REVERSED 2026-10-04 by `DR-53`: Australia is restored as a Mawson founder** (alongside Kazakhstan and Russia). The record below stands as history.

**Developer, verbatim (2026-10-03):** *"in that case, we can remove Australia from the founding of Mawson, though Kazakhstan would still jointly establish the city with somebody else"* (answering the list of six Australian-founded cities: Mawson, Mirny, Casey, Davis, Denison, Zukelli)

| | |
|---|---|
| **Ruling** | Mawson is **no longer** founded by Australia (`DR-33` amended). **Kazakhstan** remains a founder (zone gap 0: Mawson lies directly south of it), **jointly with a second founder not yet chosen** (`FQ-21`) |
| **Why** | `FQ-20`: Australia was a founder of six cities. It is now five (Mirny as one of three exile groups; Casey, Davis, Denison, Zukelli) |
| **Spec revisit** | `Specs/Mawson subnet/Mawson.md`'s `Founding population:` line says *"Australian exiles"* and must be rewritten once the co-founder is chosen |

---

## `DR-46` · ✅ **MAWSON: KAZAKHSTAN AND RUSSIA · MIRNY: FOUNDED BY IDELSK-URALIA, WITH RUSSIA, AUSTRALIA AND THE SINIAN FEDERATION AS EXILE GROUPS**

**Developer, verbatim (2026-10-03):** *"so far as Mawson's co-founder, I think a good option is Russia, and for Mirny, instead of being founded by Russia, it's Idelsk-Uralia (since they're slightly more closely timezone-aligned, and they'd have a reasonably strong-enough economy to support doing so), though Russia is still present along with Australia and the Sinian Federation as exile groups"*

| City | Ruling |
|---|---|
| **Mawson** | **Kazakhstan and Russia (the core state), jointly.** Closes `FQ-21`. Russia's core (+2…+3) is zone gap 1 to Mawson's +4 |
| **Mirny** | **Founded by Idelsk-Uralia**, which takes the founding-nation role Russia held; **Russia, Australia and the Sinian Federation are present as exile groups.** Idelsk-Uralia (+2…+5) is zone gap 1 to Mirny's +6, Russia's core gap 3. **Amends `DR-9`** (*"exiles from Russia, China and Australia"*): the three exile groups stand; what is new is the founding nation |
| **Australia's share** | five cities: Mirny (as an exile group), Casey, Davis, Denison, Zukelli |

⚠ **Mirny's ULM pass is live (Phase 5 is next).** Its frame, spine and Phases 2–4 were written on `DR-9`'s wording. **No pass file was touched** (frozen records and inputs). The founders line in `Specs/Mirny subnet/Mirny.md` (*"Primarily Russian exiles"*) and the pass's treatment of Russia need a deliberate in-window read when the pass reaches a step that uses the founders; whether Idelsk-Uralia is **also** one of the exile groups, or only the sponsoring founding nation, is read here as the latter (*confirm if wrong*).

**Spec revisits:** `Specs/Mawson subnet/Mawson.md` (*"Australian exiles"*) and `Specs/Mirny subnet/Mirny.md`.

---

## `DR-47` · ✅ **THE MIRNY SUBNET'S COLLOQUIAL NAME "THE AUSTRALIAN SUBNET" HAS AN IN-WORLD BASIS**

**Developer, verbatim (2026-10-03):** *"there is now a sufficiently solid case for the common people colloquially referring to that particular subnet as 'the Australian subnet', since Australia dominates the founding of the entire area"*

| | |
|---|---|
| **Ruling** | The nickname **"Australian"** (already in the specs: `Mirny ("Australian")`) is grounded in who founded the subnet: **common people call the Mirny subnet "the Australian subnet" because Australia is its leading founder** |
| **Register count (for the record)** | Australia founds **three of the subnet's nine cities**: **Casey** and **Davis** (sole founder) and **Mirny** (one of the exile groups, `DR-46`). The other six: Zhongshan (China), Shirayuki (Japan), Sinheung (Korea), Ariun Nuur (Künnarantaiga and Mongolia), Kunlun (that stock plus the Sinian Federation), Relung Panen (Indonesia and Malaysia). A plurality, not a majority; the colloquial name is the developer's call and stands |
| **Changed** | Nothing in canon files (the nickname is already used everywhere). Mawson and Janbogo still have no nickname (`project_subnet_nicknames`) |

---

## `DR-48` · ✅ **PRIMARY PORTS: USHUAIA (PENINSULA AND SCOTIA SEA SITES) AND HOBART (ADÉLIE, COMMONWEALTH BAY AND BUNGER HILLS SITES)**

**Developer, verbatim (2026-10-03):** *"So far as the 'Peninsula and Scotia Sea' sites, write all of those possibilities to file (so that we can refer to them in the future if we need to), and set Ushuaia as the main/primary port. For the 'Adélie and Queen Mary Land' sites, write all of those possibilities to file … and set Hobart as the main/primary port. So far as your combined results, from among your 'Proposed wording' prospects, write all of those possibilities to file … We'll take a look later and see which results are the best ones."*

| | |
|---|---|
| **Ushuaia** | **Primary port** for Pergamino, Puerto Abrigo, Contrapunto and Signy. Every other candidate is a recorded possibility: `Gateway_Ports_Peninsula_and_Scotia_Sea_2026-10-03.md` |
| **Hobart** | **Primary port** for Dumont d'Urville, Denison and Relung Panen. Every other candidate is a recorded possibility: `Gateway_Ports_Adelie_and_Queen_Mary_Land_2026-10-03.md` |
| **Basis wordings** | **Not chosen.** All options are recorded, several per row: `Founding_Basis_Wording_Options_2026-10-03.md`. The Register's Basis column is unchanged |
| **Not done** | `Locations/Infrastructure/Ports.md` (existing canon) is **not** updated; it names neither port. The post-war nation holding Ushuaia is unchecked (`DR-23`). A port does not change any founder |
| **Evidence** | First pass: `Research_Logs/Founding_Gateway_Research_A_…`, `B_…`, `C_…` (zero web searches possible). **RERUN the same day with working search** (the developer raised the limit): `…A2_…`, `…B2_…`, `…C2_…` (about 250 searches). The two ports files were corrected to the RERUN's figures and Round 2 wordings were appended to the wording-options file (developer: *"do all three"*); **`Bunger Hills` is on the Knox Coast of Wilkes Land**, corrected in the Relung Panen spec, dossier, composition file and input-status file |

---

## `DR-49` · ✅ **THE THREE MAINLAND AUSTRALIAN TERMINALS CARRY THE BULK FREIGHT; HOBART IS THE PRIMARY GATEWAY**

**Developer, verbatim (2026-10-03):** *"the three carry the bulk freight. Do some additional research to see if you can identify any particular applications of the port at Hobart, since it's on an island, rather than on the mainland"* (answering `FQ-23`)

| | |
|---|---|
| **Ruling** | The three new mainland terminals (**Bunbury** for Perth, **Outer Harbor** for Adelaide, **Jan Juc / Torquay / Flinders** for Melbourne, established 2026-09-26 in the CurrentNovelDocs repo; about 10 to 11 days each way) **carry the bulk freight** (iron ore, bulk building materials, surplus food). **Hobart** remains the primary port (`DR-48`) and the Antarctic gateway |
| **Follow-up requested** | Research **particular applications of the port at Hobart, because Tasmania is an island** rather than mainland. Results: `Research_Logs/Hobart_Island_Port_Research_*_2026-10-03.md` and `Ports.md` §3c |
| **Closes** | `FQ-23` (Hobart's relation to the three terminals). Fremantle's place next to Bunbury remains open |

---

## `DR-50` · ✅ **HOBART AND USHUAIA ARE THE PORTS OF TRANSFER FOR PEOPLE LEAVING UPPER EARTH**

**Developer, verbatim (2026-10-03):** *"the way it sounds to me: Hobart would be the actual port-of-transfer for people (both humans and robots) coming from the Asian span of the Eastern Hemisphere who are making their way out of Upper Earth on route to Antarctica, similar to Ushuaia serving as a port-of-transfer for people on their way to what eventually becomes Palmer City (and surrounding cities)."*

| | |
|---|---|
| **Reading recorded** | **Hobart**: the port of transfer for people (humans and robots) from the Asian span of the Eastern Hemisphere on their way to Antarctica. **Ushuaia**: the same role for people bound for Palmer City and the surrounding cities. **The three mainland terminals** still carry the bulk freight (`DR-49`) |
| **Matches** | `Upper_Earth_Immigration_Composition.md` "Real-world Antarctic access gateways" (Ushuaia/Punta Arenas → the Peninsula; Hobart/Fremantle → the East Antarctic coast, for Australia, Japan, Indonesia/SE Asia, China, South Korea) and `Airports.md` (Machu Picchu Airport, the only international airport, connects to Ushuaia; Palmer City reached by water only) |
| **Early stage (developer, same day)** | ***"In the early stages, it's kind of moot, because at the time of the signing of the Falkland Treaty, none of those airports have been built yet."*** At the Falkland Treaty (2564-06-21) there is no Machu Picchu Airport and no Tepenian airstrip, so **every early arrival comes by sea**; the processing question applies to **later eras** only |
| **Open** | (Later eras) where Hobart arrivals are formally processed once Machu Picchu exists as the only international airport; which Tepenian ports receive people from Hobart; whether robots are handled differently; whether the role continues in the Second Interwar Period; when the airports were built. See `Ports.md` §3d |

---

## `DR-51` · ⏸️ **THREE INTERNATIONAL AIRPORTS, NOT ONE: RECORDED AND DEFERRED**

**Developer, verbatim (2026-10-03):** *"this actually implies that there really need to be three international airports, and not just one. In the beginning, there would only be Marambio Airport and that's it. Later, there may be people immigrating, who are not coming from the Americas / Western Hemisphere. This is something to sort out later, once the country and the worldbuilding has been better-determined"*

| | |
|---|---|
| **Recorded** | Tepenia needs **three** international airports, not one; **early on, Marambio Airport is the only airport**; later immigration from outside the Americas / Western Hemisphere is what requires the others |
| **Status** | ⏸️ **DEFERRED ON PURPOSE.** *"Sort out later, once the country and the worldbuilding has been better-determined."* **Do not close it quietly** |
| **Not decided** | which three; where the other two stand; when each was built; whether the early-era airport is Marambio (`Airports.md` lists **Marambio Airport as domestic** and **Machu Picchu as the only international airport**; both statements describe one era each) |
| **Changed** | **nothing.** `Airports.md` is untouched; the conflict is recorded in `Ports.md` §3d and `follow-up_questions.md` (`FQ-24`) |

---

## `DR-52` · 💡 **THE TOWNS IDEA: REAL STATIONS ON STABLE GROUND, NOT ALREADY CITIES, BECOME TEPENIAN TOWNS** *(recorded 2026-10-03; idea, not yet a method)*

**Developer, verbatim (2026-10-03):** *"Now, something that I've come up with an idea for: once the cities themselves are complete, go through real-world data and look for actual Antarctican Stations that exist in steady, non-shifting locations, and whatever hasn't already been listed as currently-declared cities, those become towns. This way, we accomplish a few objectives: the country is essentially fully populated · in the DLCs, there are places to meet people and explore the in-world story and environment between major cities · in the WebTV show ("Southern Lights"), the in-world country feels that much more full. This is especially useful in regards to making the trek from the coast to either Ariun Nuur (Vostok), Kunlun, and/or Dome Fuji (which will get another name), since there should be some sort of a path that naturally guides the player to {{ Dome Fuji }} (even if it is very much side-content). This is actually something we can do in parallel to the ULM, since: the nature and character of their existence is independent of the cities · it doesn't actually matter what country established them, though we can realistically keep some of their names · whatever it is that each "town" (i.e., not-yet-established station) is dedicated to, that can be part of the basis of what the Tepenian town is oriented around · because they're towns, and not full-sized cities, they don't really need to be all that particularly developed"*

| | |
|---|---|
| **The idea** | After the 38 cities, take **real Antarctic stations at stable, non-shifting locations** that are **not already a declared city**; each becomes a **town** |
| **Purposes** | (1) the country is essentially fully populated; (2) **DLC** places to meet people and explore story and environment **between** major cities; (3) the WebTV show *Southern Lights* feels fuller; and especially (4) **a natural path from the coast to Ariun Nuur, Kunlun and Dome Fuji** (Hwy 37, the Mountain Cut Throughway: Dome Fuji → Kunlun → Ariun Nuur → Concordia), guiding the player to Dome Fuji even as side-content |
| **Developer's terms** | **Parallel to the ULM** (the towns' character is independent of the cities); **the establishing country does not matter**, though **some real names may be kept**; **what each station is dedicated to may be part of the basis of its town's orientation**; **towns are lightly developed**, not full cities |
| **Status** | 💡 **Idea recorded.** Not started. No inventory, no criteria, no list yet |

### ⚠ Open (flagged, none decided)

1. ✅ **RESOLVED (developer, 2026-10-03): the station-history law is NOT in tension; no exception is needed.** **Developer, verbatim:** *"remember that it is possible for newcoming Tepenians to inherit research notes, records, audio logs, maps, etc etc, and are able to incorporate them into how they develop their city. There are already precedents for this: Belgrano, Neumayer, Kunlun, Vostok, etc"* **This is the inheritance regime already ruled:** `DR-24` (infrastructure outlasts founders), `DR-25` (a station hands down **records**, not a tradition), `DR-26` (newcomers inherit **research, equipment, techniques and results**), `DR-28` D4/D8 (*"inherited records, research and equipment stay admissible as such"*). **So a town may take up what its station was dedicated to the same way a city does: as research, equipment and records it inherited and carried on, never as a continuous "heritage" or tradition, and never as the operator or nation being a reason for the town's founders, identity, culture or ties** (`DR-19`). *Precedents in the specs: Belgrano (recovered maps); Neumayer (the elevated-on-legs design inherited and extended into a city); Kunlun (the deep seed archive and scientific cataloging); Ariun Nuur (the accumulated research archive).* **Wording rule for towns:** *"took up the station's research, equipment and records"*, not *"the research heritage continues"* (`DR-26`).
2. ✅ **RESOLVED (developer, 2026-10-03): hours.** ***"Establishing each town's personality, character, etc, that's something to do during the productive hours. Collecting data that's relevant to those towns can be done any time."*** **So: DATA COLLECTION any hour; TOWN CHARACTER (personality, orientation, culture) only 05:00 to 14:59.**
3. ⏸️ **The census:** *"we'll figure that out later."* Census II's total is fixed and hands-off until all 38 cities finish the ULM (`DR-23`); where town populations come from is **deferred on purpose**.
4. ✅ **RESOLVED (developer, 2026-10-03): what counts as "steady".** ***"Basically, ice that's not moving at a speed to the point where the city itself needs to be moved. Ideally having bedrock at some distance below the ice."*** **Criterion:** the site's ice must move **slowly enough that the settlement never has to be relocated** (Halley's 400 to 700 m a year is the counter-example), **ideally with bedrock some distance below the ice.** *Bare rock sites qualify by definition.*
5. ✅ **RESOLVED (developer, 2026-10-03): scope for the data pass.** ***"For now, don't know. Just collect every usable station location, and we'll figure out the rest as we go."*** **Collect EVERY usable station location (all types and statuses, tagged); decide scale, names and which to keep later.** **Data lives in** `Locations/Towns/`.
6. **Which cities each town hangs off** (the coast-to-Dome-Fuji path, the Weddell and Ross coasts).

---

## `DR-53` · ✅ **MAWSON: AUSTRALIA RESTORED AS A FOUNDER (REVERSES `DR-45`); FOUNDERS ARE KAZAKHSTAN, RUSSIA AND AUSTRALIA, JOINTLY**

**Developer, verbatim (2026-10-04):** *"actually, go ahead and re-add Australia to Mawson, since 1.) they would have a vested interest in reopening/reusing an older location 2.) it would justify the city continuing to be called Mawson, which, itself, would also: 3.) justify the subnet being called Mawson, 4.) further establish Australian culture as a presence in the Mirny subnet"*

*Context of the ruling:* it followed a discussion of the national radio-comms network (`Locations/Towns/Open_Research_Topics.md` §1, `Towns_Data_Pass_Findings_and_Handoff_2026-10-04.md` §9), in which the developer holds that the people running East Antarctica's comms posts would largely be Australian-stock and would carry Australian practice. That discussion is **not** a stated reason in the ruling and grounds nothing here.

| | |
|---|---|
| **Ruling** | Mawson is founded by **Kazakhstan, Russia (the core state) and Australia, jointly.** `DR-45` (Australia removed) is **reversed**; `DR-46` (Kazakhstan and Russia) **stands**. *Read as adding Australia to the `DR-46` pair, not as replacing Russia (`DR-33`'s original pair was Australia and Kazakhstan); confirm if wrong.* |
| **Legal basis (what the Register's Basis cell cites)** | **`DR-19`, geography and access only.** `DR-19` already names Australia → Mawson in the developer's own words (2026-09-30: *"Australia playing a central role in the establishment of the cities of Casey, Davis, and Mawson, since (in geographical terms) Australia is extremely close to those locations and has (comparatively) easy access"*); `DR-33` ruled it with Australia's nearest zone +8 against Mawson's +4, **a gap of 4, a ruled exception** to the "two, maybe three" test |
| **Reason 1 ("vested interest in reopening/reusing an older location")** | Recorded as the developer's reason. ⚠ **It is not, and cannot be written as, the BASIS for the founders:** a real station's operator or history is never a reason for founders, identity, culture or ties (`DR-19`, `DR-24`, `DR-25`). It stays admissible as what `DR-24` already allows: a statement about the physical infrastructure (and `DR-26`'s inherited records and equipment) that a later community took up |
| **Reasons 2 and 3 (the name "Mawson" for the city and the subnet)** | Recorded as the developer's reasons: the name now follows from a founder nation, in-world. ⚠ The real namesake himself stays **flavor only, never data or a tie** (`DR-32`). The subnet was already named Mawson; nothing renamed |
| **Reason 4 (Australian culture in "the Mirny subnet")** | ⚠ **The Register places the city Mawson in the MAWSON subnet, not the Mirny subnet** (Mawson, Temirötkel, Dome Fuji). Australian presence in the Mirny subnet already stands (Casey and Davis as sole founder, Mirny as an exile group; `DR-47`). **What this ruling adds is Australian presence in the Mawson subnet.** *If the developer meant something about the Mirny subnet specifically, say so.* |
| **Australia's share (`FQ-20`)** | Back to **six cities**: Mawson, Mirny (exile group), Casey, Davis, Denison, Zukelli. `DR-45`'s stated reason (*"to ease Australia's share"*) is superseded by this ruling. `FQ-20` stays optional; **default: no further change** |
| **Changed** | `Founding_Register.md` (Mawson row, change log); `FQ-20`; `MASTER_Process_Tracker.md` `R-23`; `DR-45` carries a reversal mark |
| **Not changed (flagged)** | `Specs/Mawson subnet/Mawson.md`'s `Founding population:` line (*"Australian exiles"*) and every file that restated `DR-45`/`DR-46`'s two-nation wording: **spec revisit** to the three-founder row, in-window, no spec edited now. The Mawson subnet still has no colloquial nickname (`DR-47` concerns the Mirny subnet only) |
| **Hours** | Recording a developer's founding ruling is not restricted to 05:00–14:59 (same reasoning as `DR-33`: the developer makes the decision; this is assembly) |

---

## `DR-54` · ✅ **MIRNY: IDELSK-URALIA IS THE OFFICIAL ESTABLISHING COUNTRY** *(confirms `DR-46`; recorded 2026-10-12)*

**Developer, verbatim (2026-10-12, while reviewing the Step 5 results of the Mirny ULM pass):** *"I would say we can go ahead and assign Idelsk-Uralia as the official establishing country of the city"* — said in reply to the Step 5 contradiction C-1 (the older culture sheets name Russia as the founder).

| | |
|---|---|
| **Ruling** | **Idelsk-Uralia is Mirny's official establishing country.** This confirms the existing Register row (`Founded by Idelsk-Uralia`, status ✅, `DR-9`, `DR-46`); nothing in the Register changes. |
| **Unchanged** | The exile groups stay **Russia, Australia and the Sinian Federation** (`DR-46`). The legal basis stays **geography and access** (`DR-19`); the real station, its operator and the namesake remain infrastructure facts and flavor only (`DR-24`, `DR-28`, `DR-32`). |
| **What it settles** | The ground of the Step 5 contradiction **C-1** and docket rows **D-1** and **D-3** (`05_Reconciliation.md`): the culture sheets' single-stock Russian founding is wrong against a developer-confirmed Tier 1 row, not only against the Register's text. The docket rows stay **proposals**; no culture sheet was edited. |
| **What it does NOT settle** | Whether the establishing country contributes any people or stock to the population (`PA-21`, `PA-55`, `Q-44` in the Mirny pass): the ruling names a country, not a population, and nothing was inferred. Those stay open. |
| **Assumption** | "the city" is Mirny (the city under review when the ruling was given). |
| **Changed** | This log only. `Founding_Register.md` already held the row; no pass file, spec, census or culture sheet was edited. |
| **Not changed (flagged)** | The Mirny spec's `Founding population:` line and the culture sheets' Russia-as-founder wording: revisit in-window, as with `DR-53` (not now). |
| **Hours** | Recording a developer's founding ruling is not restricted to 05:00–14:59 (same reasoning as `DR-33` and `DR-53`: the developer decides; this is assembly). |

---

## `DR-55` · ✅ **MIRNY PHASE 7 AND 8 CLARIFICATIONS (Q-63, Q-66, Q-77), PLUS THREE DEFERRALS** *(recorded 2026-10-12)*

**Context:** the developer went through the open questions of Mirny's Phases 7 and 8 while reviewing the unattended run's results. Only what they ruled is recorded; nothing was inferred, and no pass file was edited.

| Item | Developer, verbatim | What it settles |
|---|---|---|
| **Q-63** (Phase 7: what *mandated* means for a person) | *"There would always be some sort of consequences somehow. Not necessarily negative. People won't be punished for 'not pursuing' particular jobs. Simply that every choice has outcomes."* | Declining a mandated line of work carries no punishment, but every choice has outcomes (not necessarily negative). Bears on P7-10, RF-2, PA-39. |
| **Q-66** (Phase 7: does Mirny hold a fabrication chamber?) | *"Every city has an entire array of fabrication chambers (not just one), since it's possible for robots to be from every city. The one-and-only exception to this is Dome Fuji ... since nobody is actually from that city."* | Mirny has an array of fabrication chambers, not one; Dome Fuji is the only city without any. Bears on P7-6, RF-4, PA-40 (the pass assumed a chamber by default). |
| **Q-77** (Phase 8: the language of the inherited records) | *"they would be in the language of whoever owned the station at the time of the Falkland Treaty (which is not necessarily the same as the country that runs the station in our own timeline)"* | The record's language follows the station's in-world owner at the Treaty. **That owner has not been identified for Mirny**, and it is not assumed to be the real station's operator; the language stays undetermined until it is. Nothing inferred (`DR-19`, `DR-24`: the real operator is never a cause). |
| **Q-71, Q-72, Q-73** (Phase 7: criminal-justice registry conflicts; the nineteenth industry slot) | *"That will need to wait until we can gather research on cultures in the countries/societies where the establishing peoples of Mirny come from. Whatever they would understand as 'normal', 'to-be-expected' punishment for criminal activities, that would contribute towards determining what kind of criminal justice system a city has"* | **Deferred** to research on the establishing societies. Principle recorded: a city's criminal-justice system is informed by what its establishing peoples would take as normal punishment. |
| **Q-82** (Phase 8: windbreak/turbine architecture cited by the catalog) | *"that needs to be researched, when the time comes"* | **Deferred** to research. |
| **Dome Fuji** | *"which I'm considering renaming to some sort of actual proper name, and would be colloquially known as 'The Temple'"* | **Not a ruling:** a rename under consideration. No rename sweep, no alias-table entry. |

**Not yet answered** (explained to the developer 2026-10-12, answers pending): Q-64, Q-65, Q-67, Q-68, Q-69, Q-70 (Phase 7); Q-74, Q-75, Q-76, Q-78, Q-79, Q-80, Q-81 (Phase 8); E3 and Q-122 (Step 7).
**Finding while explaining Q-80:** the Phase 8 reading list did not include `Division_of_Industry/12_Terraforming_and_the_Outdoor_Tier.md`, whose SITING table lists a Bunger Hills outdoor-food belt of about 400 km² serving Mirny among other cities. Q-80 is partly a missing-input question, not only a developer question. Not yet applied to Phase 8.
**Changed:** this log only. **Hours:** recording a developer's ruling is not restricted to 05:00-14:59 (same reasoning as `DR-33`, `DR-53`, `DR-54`).

---

## `DR-56` · ✅ **MIRNY: THE WORD "COMPACT" BECOMES "SOCIAL CONTRACT"; THE WIND IS LEARNED ONCE, THEN TAUGHT; DUTY WITHOUT COMPULSION** *(recorded 2026-10-12; edits to the pass files are scheduled for 2026-10-13, in hours)*

**Developer, verbatim (2026-10-12, reviewing Steps 5-9):**
1. *"wherever there's a mention of 'Compact', replace that with 'Social Contract', because otherwise, I won't know what it means. Who even calls it a 'Compact'? That's not a valid term I've ever heard anywhere"*
2. *"in Mirny's case specifically, the issue of 're-learning the wind' is technically true, but very ambiguously worded, and can cause problems later. What it should say is that, upon arrival/colonization/settlement, nobody knew about the wind, and had to learn on their own, but once they knew, then they were able to teach each other. The way it's worded now makes it sound as though each person throughout all 250-ish years of Tepenia's existence had to learn about the wind on her/his own. In the first generation or so of settlement, they're still learning how to deal with the wind. Once they have it figured out, they teach each other, set up signifiers with a weather report/relay system, and the people learned how to live and to communicate dangers to each other"*
3. On Q-69: *"nobody is officially required to hand off posts, go outside to restore the relay, etc; that is true. However, there's a strong sense of community and tribe among Tepenians, to where people (both robots and humans) feel a sense of duty and obligation to where, if a person (either human or robot) is at a foremost position to contribute towards the society, not going out to restore the relay is a cause for deep and immense personal guilt. So, it's something people would do simply because it's the right thing to do, and not as a result of any sort of 'legal obligation'."*
4. On Q-76: *"no, that's part of the chemistry. Any sort of material, compound, etc, that would supply a metal/cybernetic/electronic organism with energy would surely be lethal to Carbon-based cellular biological life. It's not about being a 'two-tier food system' or anything. Humans don't eat siligel for the same reason that humans nowadays don't drink battery juice. It's deadly and is only fit as food for specific types of entities."*
5. On Q-81: *"of course. A human child would learn the dominant language of the society he/she grows up in. The difference is that, if the child's parent(s) speak(s) a different language, then the child would learn both. This is the same way it works anywhere."*
6. On Q-70: *"that's something that we can figure out later"*. And: *"any questions that you already have suggestions for, go with those suggestions. All the rest, just leave as open questions for later."*

| | |
|---|---|
| **Term** | **Correction recorded 2026-10-13:** my first note said "Compact" was my own coinage and used nowhere else. That was wrong. The word appears as a generic category in the **no-forced-fit law** (`CLAUDE.md`: "a stake, a compact, a debt, a standard of worth"), in `03_The_Phase_Spine.md` L791 and L809 ("a compact (what it agreed to and never wrote down)") and once in `00_RUNBOOK.md`; Mirny's Phase 6 applied that category to its strongest finding and named it "the Compact". **Replace it with "Social Contract" in the Mirny pass**, as the developer asked. **The methodology files and `CLAUDE.md` were NOT changed**; whether the generic category word should also change there is open (see the handoff). Heads-up: the phrase "social contract" already appears, with meanings not checked here, in `TODO.md`, the Concordia Second-Interwar sheet and several Background-Lore (not canon) files for other cities; none was read (law of one location). |
| **The wind** | Learned once, then taught: in the first generation or so the settlers had to learn the wind on their own; once they had it figured out they taught each other, set up signifiers with a weather report/relay system, and the people learned to live and communicate dangers. This **settles `RC-1`/`PF-4`/`E4` for the developer's side (tacit judgment does pass person to person)**, answers **`Q-134`** in part (the founding cohort and their successors teach), and **answers `E3`/`Q-122`**: a weather report/relay signal system exists, so the strong form of leg 4 (nothing ever posted) does not hold. |
| **Consequence to carry (flagged, not yet applied)** | This is more than a rewording. Parts of the pass's strongest finding rested on *no living teacher, nothing posted, nothing taught* as a standing condition (`P6` P6-3, P6-13, P6-17, P6-18; `P7` P7-18, P7-27; `P9` P9-5; `P10` P10-8; `SPN` G4 as applied past the first generation; Step 5 leg 4; Step 6 §3.1 and S6-RF-1 to RF-3; Step 7 E3/E4; Step 8 PF-4, PF-9, PF-11). Those need an amendment register and a re-derivation of what remains distinctive, scheduled for 2026-10-13 in hours. The Act 1 condition (nobody knew the wind; a record and no teacher) stays true for the first generation. |
| **Interpretation to confirm** | "a weather report/relay system" is read as a communication system for warnings that rides the relay or the subnet network. Its form, who runs it, and whether it is public are **not** specified and nothing was assumed. |
| **Duty without compulsion** | Q-69 answered: no one is legally required to hand off a post or go out to restore the relay; people of both bodies do it from a strong community duty, and not doing so when one is best placed brings deep personal guilt. Bears on `P7` P7-17, CAND-1, `PA-42`, and the keepers' debt (`P6` P6-6). |
| **Chemistry** | Q-76 answered: siligel, and any compound that energizes a metal/cybernetic/electronic organism, is lethal to carbon-based life. Part of the chemistry, not a food-tier rule. Bears on `P8` P8-4, RF-4, `PA-51`. |
| **Language** | Q-81 answered: a human child learns the dominant language of the society they grow up in, and both languages if the parents speak another. Bears on `P8` P8-24, RF-14, R-105. |
| **Suggestions adopted** (per the developer's instruction) | **Q-64:** confirm 23.6 % for Mirny; annotate `D16` L275 later. **Q-65:** ruling C stands as the developer's ruling, with the spec's economy text (`SPEC` L174, L176) as its admitted ground. **Q-67:** the harbor watch's call is public and binding on ships and offload by practice, with no legal compulsion over a person. **Q-80:** add `Division_of_Industry/12` (the outdoor-food siting table) to Phase 8's revisit list. |
| **Superseded** | **Q-74** and `Q-135` (is a word or a taught picture an instrument that changes the contract?): the developer's account has signifiers and a weather system as part of life, so the question as asked no longer applies. **E3/Q-122** answered above. |
| **Left open** | Q-68, Q-70, Q-75, Q-78, Q-79 and the deferred Q-71 to Q-73 and Q-82 (`DR-55`). |
| **Changed** | This log only. **Hours:** recording is unrestricted (`DR-33`, `DR-53` to `DR-55`); applying the term change and the rewording to the pass files is an edit to worldbuilding synthesis and waits for 05:00-14:59. |

---

## `DR-57` · ✅ **MIRNY: THE WEATHER PROTOCOL AND ITS ORGANIZATION; ELEMENT AIR; THE SOCIAL CONTRACT RENAME EVERYWHERE; CASEY IS NEXT, IN NOVEMBER** *(recorded 2026-10-13)*

**Developer, verbatim (2026-10-13):**
1. On the weather system: *"even though I'd never written any 'Keepers' organization (you came up with that), I think that the basic, fundamental principle behind something like 'The Keepers' is the right one"* · *"There's some sort of an organization of people (both robots and humans) who manage and curate the protocol for the weather"* · *"that system is public knowledge that can be learned by anyone who wants to"* · on whether it rides the relay: *"that, I'm not sure yet"*.
2. Symbols: Element, *"Sure, Air is fine"*; Planet, *"we might need to hold off on this for later"*.
3. Wording: *"definitely 'nobody ever taught anyone about the wind' and 'nothing is ever posted' need to be reworded, because right now, it makes it sound as though everybody's just dumb and blind. It was actually the first generation of incomers that had to learn the setting from scratch, and then re-developed the knowledge system that everyone after them learned and used"*.
4. Naming: *"now, the word 'Vostok' refers to the district, and the name of the full city is Ariun Nuur"*.
5. The word: *"Yes. It's 'the Social Contract'. Otherwise, I won't have any idea what you're referring to. The word 'Compact' is not a thing and doesn't exist anywhere on Earth."*
6. Sequencing: *"Technically, the next city that runs is Casey. However, that will need to wait until November, once I've paid for the Max20x plan, because even with Max5x, I keep burning my entire weekly model allotment by Tuesday afternoon (along with burning every 5-hour window within the first 1-to-2 hours), and this is completely unsustainable"*.
7. *"All the default stuff can stay default"*; the lessons-into-rules question: *"that's something we need to review"*; the 19 methodology proposals and the pre-seeded folders: no decision yet.

| | |
|---|---|
| **Weather protocol** | An organization of people of both bodies manages and curates the weather protocol for Mirny; the protocol is public knowledge any resident may learn. Whether it rides the relay is **undecided**. The pass's name *keepers* (the people who keep the relay up) was **the pass author's coinage**, not canon; the principle behind it is endorsed, the label and its duties are not. Any place the pass leans on *the keepers' debt* is to be re-read in that light. |
| **Element** | **Air accepted** for Mirny. The registry row (`City_Symbol_Assignments.md`) was **not edited** (not opened; it carries other cities). |
| **Planet** | **Held for later**; Saturn stays provisional, Neptune contested. |
| **Wording** | Applied 2026-10-13: an amendment notice at the top of Phases 2-10 and Steps 5-8; in-place corrections of the clearest statements (`P6` L57, L88, P6-2(c), P6 L162, `P7` P7-26 row and P7-27 3rd order, `P9` P9-5 3rd order, `P5`-leg-4, Step 6 §3.1 and others); headings of the dependent findings tagged **[SUPERSEDED IN PART]** with re-derivation pending. The derivations that rested on the old premise were **not** rewritten. |
| **Naming** | `Q-145` answered: **Vostok is the district; the city is Ariun Nuur.** The index lines that say Vostok for the city predate this. |
| **Rename of the generic word** | Done 2026-10-13 in `CLAUDE.md`, `03_The_Phase_Spine.md`, `00_RUNBOOK.md`, `ULM_Piece_Index.md`, `ULM_At_A_Glance.md`: *compact* becomes *social contract* in the category list (lower case, generic). The Mirny finding is the **Social Contract**. Unchanged: the district methodology's own uses (not reviewed), other cities' files, and adjective uses (e.g. "compact vs extensive"). |
| **Next city** | **Casey**, not before **November**, after the Max20x plan is in place. No other city's ULM until then. |

---

## `DR-58` · ✅ **THE FOUNDERS CLEANUP, THE NAMES, FACTIONS DEFERRED, AND THE MIRNY HANDOFF DECISIONS** *(2026-10-18 to 2026-10-21)*

| | |
|---|---|
| **Founders cleanup** | Done 2026-10-13/18: 20 specs' founding lines and their affected narrative passages were brought into line with `Founding_Register.md`; culture sheets carry a correction note; the reference-data files were updated. The megasheets were not touched (they will be rebuilt and the originals archived). |
| **Names** | **Dumont d'Urville** and **Zukelli** will each get a new name in line with their founders (Japan and Australia); names not chosen; no sweep unprompted. **Byrd keeps its name** (the settlers learned of it from records under that name). **Dome Fuji** is called "The Temple" until Modern Hawaiian is synthesized (its proper name will be a Modern Hawaiian vocabulary term). |
| **Factions** | Creating or finalizing factions waits until the whole ULM/CST/RWBEM process is finished for the country and then for all Concordia districts; then factions are created together from the data. |
| **Amundsen Station** | The official census governs its population. |
| **Plan and schedule** | Max 20x from 2026-10-29; the November run is prepared through `Dev-Road-Map/November_To-Do.md`; scanning and reading every city-related file in the repo belongs in the preparation phase so a pass can read the reference files directly. |
| **Mirny handoff decisions** | **8:** the founders-check script reads only a chosen city's own files and shared files. **13:** groups A to C of the 19 methodology proposals approved and implemented (tools repaired, `T8_Standing_Brief_Lines.md`, runbook Step 9 items 2, 3 and 5, spine Phase 6 must-open list); the per-line hash and the cross-reference item set aside. **2:** the three firm Phase 9 amendments ratified (Aries, Virgo, Capricorn). **9 to 11:** the Phase 10 Catalog section and a Phase-axis column (Meaning, Order, Making) added to the city differentiation table; every default accepted for Steps 6, 7 and 8 (including the household and the child's crossing left unmarked, and `declined` for a refusal on national canon). **4 to 7:** the 23 proposed corrections to the culture sheets are applied to nothing now and fold into the post-ULM rewrite; the vision-dated material and the personality read stay out of frame until the annotation stage; the robot sheet's vignette-grounded findings are withdrawn or re-grounded in the rewrite; the six sector shares are retagged corroboration-class (applied as a note on Phase 7's third finding, sizes unchanged). **1:** the ledger; the developer confirmed the marks for Phases 8 to 10 (entered in `00.2`; the Lover faculty row stays blank). |

---

# OPEN, ARISING FROM THESE RULINGS

| | Question | Owner |
|---|---|---|
| **`DR-1a`** | Does the Elementals pullback reach the **district** substrate (`Zodiac_Personality_Substrate/A_Elements.md`), or only the city Elementals? | ⏸️ developer |
| **`DR-3a`** | How does the early per-subnet currency layer reconcile with the existing local → national → regional + trade-standard SHAPE (backing unsettled at every stage — not "energy-backed")? | ⏸️ **future — gated behind all 38 × 3** |
| — | Back-fill prior developer rulings into this log from `00_RUNBOOK.md`, `CLAUDE.md`, and the observations file | ⏸️ **not mid-pass** |
| **`DR-10a`** | Is `DR-10` corpus-wide, as its wording reads? And `00_RUNBOOK.md` L2787 still lists "vision session" material as a Tier 2, primary input at Step 5 — does that row need amending to match? | ⏸️ developer |
| **`DR-11a`** | `00_RUNBOOK.md` §C.9b constraint 2 (L2119–2121) still calls robot national origin "an open reserved question" — amend in place. And is this a universe-level **Who** fact that belongs upstream in `TepenianUniverseTimeline/Reference/Robot_Universals/` (`00_RUNBOOK.md` §A; §E question 3)? | ⏸️ **awaits OK** — a change to existing files |
| **`DR-15a`** | `01_Frame_Typology_and_Inheritance.md` L500 routes substitute (3) *"via `Real-World_Basis_Extrapolation_Method.md`"*; under `DR-15` it runs via the ULM's own Step 3 research. `Run_Modes_Warm_and_Cold.md` L124–126 also still says to run all **four** substitutes, including (2), which `00_RUNBOOK.md` L445 excludes | ✅ **Done 2026-10-01** (audit fixes): `01` routes substitute (3) through the ULM's own Step 3 research; `Run_Modes` now runs only the peer-free substitutes |
| **`DR-17a`** | Where to register a city pass's provisional assumptions about its unwritten parent subnet (`01` L440–441) | ⏸️ **developer + assistant, together** |
| **`DR-20a`** | Who first established Sejong and Juan Carlos | ✅ **RULED 2026-10-03** (`DR-34`, `DR-35`): Sejong **Chile** first; Juan Carlos **Uruguay** first |

> ✅ `DR-8a` — **SETTLED, 2026-09-16.** Step 4, Phase 10. Folded into `DR-8` above; no longer open.

> ⚠ **`DR-1` × `DR-8` interaction, flagged and clarified same day.** `DR-8`'s §B3 means every city's Phase 10
> will, soon, actually need to open the symbol-substrate files and apply a member's meaning. **Only one of the
> two systems has content work outstanding:**
>
> | System | Status, developer-confirmed 2026-09-16 |
> |---|---|
> | **Planetary Symbols** (9 planets + the Asteroid Belt, 10 members) | ✅ **ALL 10 OFFICIAL — no work needed on the existing set.** *"I wrote all of them myself."* Matches the count already on record at `00_RUNBOOK.md` §C.7. ⏸️ **Possible 11th member under consideration: the Sun** — *"since the Asteroid Belt already is [a non-planet member] as well."* Not yet decided; existing 10 stand regardless |
> | **Robot Elementals** (8 members) | ⛔ **Only Electricity is settled outright.** Electromagnetism, the second previously-"developer-authored" member, is now itself **under reconsideration** — *"somewhat considering redoing back to just 'Magnetism,' though I'm not sure about that."* **Earth · Air · Fire · Water · Wood · Metal remain in unrevised "ancient traditional" form** and need attention, per `DR-1` |
>
> **So the real gap is narrower than "six of eight" now reads in `DR-1` above** — it may be **seven** pending
> the Electromagnetism/Magnetism decision, and Planetary Symbols drop out of scope entirely. **Developer,
> same-day note prompting this:** *"very soon, I'll need to figure out the actual exact meanings of the
> currently-unsettled Elementals."*
>
> ✅ **RESOLVED 2026-09-21 — see `DR-1`'s own resolution above.** Electromagnetism reverted to Magnetism;
> all six pulled-back members rebuilt on physical derivation. The row above is the state as of 2026-09-16 and
> is superseded.
>
> ⏸️ **Owner: developer.** Not blocking Phases 1–9 of any city by the mechanism itself — only Phase 10 §B3 for
> a city whose profile points at one of the unsettled Elemental members. **Sequenced as a pre-requisite
> anyway, developer decision 2026-09-16: settle it before starting the ULM on the next city**, rather than
> risk hitting it as a mid-pass interruption partway through an otherwise-continuous 11-phase run.

## `DR-59` · ✅ **NOVEMBER DECISIONS D-2/D-3/D-7 AND THE MIRNY PHASE 7 AND 8 QUESTIONS** *(2026-10-21)*

| | |
|---|---|
| **Foreign-named cities** | The audit of Rothera, Signy, Neumayer, Scott and Mawson (do their names fit their founders?) is **deferred**: *"I'll need to figure those out later."* Dumont d'Urville and Zukelli still need new names. |
| **Founders for the three renamed cities** | Found already ruled in the Register (Contrapunto, Pergamino, Temirötkel). One residual line: Temirötkel was first established by the CIN or by Kazakhstan; which of the two stays open. |
| **CST and RWBEM timing** | **Strictly after** the ULM wave on all cities in scope and its vignette round: ULM, then CST, then RWBEM, with a vignette round after each. No overlap. |
| **Mirny: Lover faculty row** | **Stays blank.** *"It's not always necessary to have an answer. If no answer naturally appears, then don't force an answer where nothing should be."* (The no-forced-fit law, applied to a ledger cell.) |
| **Mirny Q-68 (harbor watch and extraction crews)** | *"They're basically essential."* Read as: the work that carries the one inward lifeline is **essential, not free-tier**. Which essential tier (baseline or mandated) was not stated. |
| **Mirny Q-70 (quarry's two claims)** | *"It's possible that they may draw upon overlapping shares."* The two claims may draw on overlapping portions of the output. |
| **Mirny Q-74 (Borrowed Form trigger)** | **Held until later.** |
| **Mirny Q-75 (dress)** | Robots and humans **may dress similarly; it is not obligatory** that they dress the same (they can if they want to). |
| **Mirny Q-78, Q-79** | Developer has no answer (siligel's behavior below freezing; Mirny's place on the glitch-coolant axis). **Left open**; a derivation from existing robot-biology canon may be proposed later, but nothing is ruled. |
| **Mirny Phases 7 and 8** | **Ratified** as the working record (developer: "sure, yes"), with the wind-related passages still awaiting the rewrite after `DR-56`/`DR-57`. A ratification notice was added at the top of each file; no text was changed. |
| **Mirny Step 10 review** | **Accepted** (developer: "sure, yes to both"); the four cold-run-only fires are parked until a cold run. **Runbook Step 10 item 7 amended**: scaffolding (Pre-Trip, ledger, README, datasheets) may be pre-seeded; a city's output files may not; a cold run still delegates the listing (`M-299`). Mirny is still **not** declared complete. |
| **Not yet done** | The Planet symbol and Q-74 (held), Q-78 and Q-79 (open). |

---

## `DR-60` · ✅ **SANTA LUCE: WHICH ITALY, AND WHAT EACH PART DOES** *(2026-10-23)*

| | |
|---|---|
| **The question** | After the 2083 reorganization Italy is two countries (Border B, the developer's map files): **Magna Lombardia** (north, ~33.6M, ~€42,300 per head; Bologna political capital, Milano economic) and **Meridia** (south, ~23.8M without Sardinia, ~€28,000 per head; Rome and the Vatican inside; Sicilia an Autonomous Zone). `DR-22`'s "Italy" for Santa Luce had to be resolved. |
| **Why proximity could not settle it** | Both fall in the same longitude band, so the time-zone rule cannot separate them. |
| **Economic capacity (the basis)** | Population × GDP per head, from the developer's Italy table (2023, pre-war): Magna Lombardia ~€1.42T, Meridia ~€0.67T, so Magna Lombardia carries about 2.1 times the weight. Pro rata that illustrates roughly 18M to 9M of Italy's ~27M effective pool; **illustrative, not a ruled ratio.** Meridia is not incapable of sending exiles. |
| **Ruling** | *"The population comes from both (proportionally, not necessarily equally), but the oversight, coordination, management, and logistics is determined by Magna Lombardia."* |
| **Recorded as** | Population: **both successor states, proportional** (exact ratio open). Oversight, coordination, management and logistics: **Magna Lombardia**. |
| **Read, not stated** | The CIN's role is **unchanged** (`DR-22`: Italy and the CIN, jointly); the ruling concerns only the Italian side. If the developer meant otherwise, correct here and in the Register. |
| **Not changed** | The census and composition files keep pre-war "Italy" (`DR-23`: no census edits until all 38 ULM runs finish). Zukelli's "Italian" heritage tag and its Notable-tier rows are a separate follow-up. |
| **Follow-up** | Santa Luce's Local Cultures, Enneagram, Vision Notes and Neo-Races catalog still rest on the superseded Finnish-Swedish founding and need the revisit before the robot-culture sheet is written. Planet and Element symbols are still unassigned. |

---

## `DR-61` · ✅ **RELUNG PANEN: FOUNDING ROLES AND RELATED ANSWERS** *(2026-10-24 to 2026-10-26)*

| | |
|---|---|
| **Who led** | **Indonesia, as a state, led the founding; Malaysia supported.** (Founders themselves are unchanged: Indonesia and Malaysia, `DR-34`.) Developer, 2026-10-26: *"Indonesia."* |
| **When** | Some time shortly after the signing of the Falkland Treaty (2564). |
| **With what** | Seed stock, livestock and equipment primarily from Southeast Asia, and to a lesser extent from Australia. |
| **Without what** | **No pre-existing farmland or soil; the founders had to establish their own.** |
| **Why** | *"That develops naturally"*: not stated; it comes out of the city's own pass. |
| **Ice cover and extent** | **All cities can be built on rock or on ice; ice cover is not a restricting factor. What matters is the area's physical and geological makeup.** The research figure for the oasis's ice-free land (395 km²) against the spec's 450 km² is not a blocking conflict. |
| **Division of Industry** | The city's per-city row may now be written; the specs can start being filled in. Not started. |
| **Port** | **Open.** Research done 2026-10-25 (six files in `Cities/Research_Logs/`); to be ruled after the developer reviews the soil results. |
| **Airport(s)** | **Open.** Developer direction: its own airport, likely international, possibly a passenger airport plus a cargo-only one; to be gone over 2026-10-26. Conflicts to settle: `Airports.md` says the Palmer subnet hosts Tepenia's only international airport. |
| **Inspiration picks** | **Open.** To be gone over 2026-10-26. |
| **Census narrative entry and tier table** | On hold until the population numbers are worked out. The census listing itself was renamed from the placeholder to Relung Panen on 2026-10-24 (15 lines). |

---

## `DR-62` · ✅ **TEMIRÖTKEL: THE FIRST ESTABLISHER IS KAZAKHSTAN, WITH A LATER CIN JOINT VENTURE** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"I'd say that Temirötkel was founded and established by Kazakhstan, and was later assisted in a joint venture with the CIN providing follow-up support."* |
| **Recorded as** | **Founded and established by Kazakhstan.** Later assisted in a joint venture, with **the CIN providing follow-up support**. Then **industrialized primarily by Kazakh industrialists** (`DR-30`, unchanged). |
| **Closes** | The open question left by `DR-30`: CIN or Kazakhstan as the first establisher. |
| **Not ruled** | When "later" was; what the joint venture covered. Not invented. |
| **Files updated the same day** | `Founding_Register.md` (row and change log), `Specs/Mawson subnet/Temirotkel.md` (`Founding population:`), and the Temirötkel datasheets `Step_1_and_2.md` and `Phase_2.md`. **Not touched:** `Local_Robot_Culture/Mawson_Subnet/Temirotkel.md` (withheld; still carries the open wording, for the post-ULM rewrite) and the historical records that quote the old wording. |


---

## `DR-63` · ✅ **THE RASTRA: THE LATER-ERA WORKING SPEED IS 45 KM/H** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"I think that 'Advanced tracked/hybrid' (45 km/h) is a reasonably good metric to establish as a base-of-reference. Let's go with that, as being official for later-era Rastras (i.e., once Tepenians have gotten the hang of actually building them)."* |
| **Recorded as** | **A later-era Rastra (the mature design, after Tepenians had learned to build them) cruises at about 45 km/h: the "advanced tracked or hybrid" tier.** It is the base of reference for overland travel times. |
| **Why that number** | Real-world anchors (general research, 2026-10-28): the Kharkovchanka cruises at 30 km/h (56 max) with about 1,500 km of fuel range; common tracked Antarctic vehicles run about 15 km/h; Ivan the Terra Bus topped out near 40 km/h; Arctic Trucks AT44s averaged about 21 km/h over a 2,308 km run to the Pole; China's Snow Leopard 6x6 does 28 to 42 km/h on snow and 65 km/h on solid ice (about 700 km range). 45 km/h is better than the old design without making a 3,000 km trip a day-and-a-half drive. |
| **Not ruled** | The early Arrastradoras and first-generation Rastras (slower; the Kharkovchanka-class 30 km/h figure is only a stand-in); range and fuel; passenger or cargo capacity; whether 45 km/h is a cruise or an all-in average (the working assumption is cruise, with a 10 to 15% allowance for stops, which is not ruled). `City_Logistics.md` still lists "full Rastra fleet details" as open. |
| **Derived travel times (road lengths estimated, not canon)** | From Amundsen Station at 45 km/h, 20 h/day driving: Byrd (Hwy 22, ~1,277 km) ~28 h / 1.4 days; Janbogo or Zukelli (Hwy 175, ~1,960 km) ~44 h / 2.2 days; Concordia (Hwy 175 then Hwy 183, ~3,306 km) ~73 h / 3.7 days. Saved in `Population_Scenario_Santa_Luce_Redistribution_2026-10-28.md`, section 6. |
| **Files changed** | Only this log and the scenario file. No spec, logistics file or megasheet was edited. |

---

## `DR-64` · ✅ **SPACE WORKERS ON LEAVE: A NATIONAL CUSTOM OF WELCOME, AND WHERE THEY REST** *(2026-10-28)*

| | |
|---|---|
| **Developer, in substance** | Workers on leave from outer space generally take trips to **Byrd, Concordia, or Janbogo/Zukelli** and rest there. In those four cities **a culture of welcoming space workers exists**. **That culture exists throughout the entire country**; space workers usually take leave in those four only because they are the fastest cities to reach from Amundsen Station. They often stay with friends and family there. |
| **Recorded as** | **A national custom: space workers on leave are welcomed everywhere in Tepenia.** In practice most go to **Byrd, Concordia, Janbogo or Zukelli** (the nearest by road from Amundsen Station) and often stay with friends and family. Guests, not residents: they stay counted in the space-workforce group, not in the city they visit. |
| **Amundsen Station's role** | It keeps **hostel- or barracks-style infrastructure, not homes**, only for the **share of workers on leave who have no friends or family to go to**. That keeps the station's scientists, engineers, cooks, chefs and other staff a **solid majority** of its population at any time. |
| **Not ruled** | Why the custom exists or what it is called; its form (meals, hospitality, honors); whether it applies to the maritime fleet (their shore leave is already ruled as staying with friends and family in their home cities, in the scenario file); the exact destination split (the scenario file's inverse-travel-time split is illustrative). |
| **Files updated the same day** | This log; `Population_Scenario_Santa_Luce_Redistribution_2026-10-28.md` (section 7). **Not touched:** `Specs/Amundsen_Station.md`, the Byrd, Janbogo, Zukelli and Concordia specs, `Local_Cultures`, `Local_Robot_Culture`, megasheets, the census. The custom is not yet in any city's culture file. |

## `DR-65` · ✅ **THE WORKING SHARE OF SPACE WORKERS ON LEAVE WHO STAY AT AMUNDSEN STATION IS 20%** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"I would say the 20% staying share should be the working number, indeed."* |
| **Recorded as** | **A working number, not a final figure:** about **20%** of space workers on leave stay in Amundsen Station's hostel. |
| **What it gives (scenario file, section 7)** | With the scenario's assumptions (30-day break at 12.5% resting, 45 km/h): about **287 hostel beds** in Census I (about 330 with a 15% surge allowance) and about **198** in Census II (about 228 with surge). About 4% of Amundsen Station's 6,857 (Census I) or 4,891 (Census II) residents. |
| **Depends on assumptions not ruled** | The space/sea split (50/50 assumed), the resting share (12.5%), the break length, and the surge allowance. If any change, the bed count changes with it. |
| **Files updated the same day** | This log and the scenario file only. |

## `DR-66` · ✅ **BYRD'S SHARE OF SPACE WORKERS ON LEAVE IS HELD NEAR THE OTHERS'; THE OVERFLOW GOES TO OTHER CITIES** *(2026-10-28)*

| | |
|---|---|
| **Developer, in substance** | Keep Byrd's number down to roughly the same range as the others (Janbogo, Zukelli, Concordia). Whatever overflow that produces, those workers spend their resting periods in **other cities throughout the country**. |
| **Recorded as** | Space workers on leave at Byrd at any moment stay in the same range as at each of Janbogo, Zukelli and Concordia (about 155 in Census I, about 107 in Census II). The rest of what would have gone to Byrd rests in **other cities across the country**, under the national welcoming custom (`DR-64`). |
| **Numbers (scenario file, section 8; working assumptions)** | Census I: Byrd about 156 at once (was about 505); overflow about 390 workers on leave, about 300 at destinations and about 90 on the road at any moment, about 9 per city across the other 33. Census II: Byrd about 107 (was about 348); overflow about 269, about 207 at destinations, about 62 on the road, about 6 per city. |
| **Not ruled** | Which other cities receive them or in what proportions (the scenario spreads them evenly over 33, which is only an illustration); the overflow's travel times (an average 7-day round trip assumed); robot-only Kunlun and Dome Fuji cannot host humans, so human space workers cannot rest there. |
| **Files updated the same day** | This log and the scenario file (section 8). |

---

## `DR-67` · ✅ **SANTA LUCE: THE SCENARIO POPULATION, A "SMALL, COMMUNITY-SCALED" CITY; ITS SIX OLD-FOUNDING CULTURE INPUTS ARE WITHHELD FOR NOVEMBER** *(2026-10-28)*

| | |
|---|---|
| **Developer, in substance** | **(1)** Use the scenario population for Santa Luce. There is no need to change the national census over it: **change only Santa Luce's row**, and **the rest of the numbers get their own new category**. It keeps Santa Luce down at a "small," "community-scaled" level. **(2)** Withhold the culture inputs that rest on the old founding for November. |
| **Recorded as (1)** | Santa Luce takes **the scenario population**: **437,614** in Census I (the 40% it keeps, 413,697, plus its even share of 22,983 and its 934 of the redirected Kunlun and Dome Fuji humans) and **258,821** in Census II (242,976 kept plus its even share of 15,845), as in `Population_Scenario_Santa_Luce_Redistribution_2026-10-28.md`. **The removed 60% is distributed as that scenario worked out:** an even split across the 27 non-island cities (Santa Luce included), with robot-only Kunlun's and Dome Fuji's human shares redirected to the other 24 continental cities; **Amundsen Station's share goes to two new categories, the space workforce (11,492 Census I / 7,923 Census II) and the maritime fleet (11,490 / 7,922)**. **National totals are unchanged.** |
| **Recorded as (2)** | For the November run, Santa Luce's **Local Cultures, Enneagram, Vision Notes, Neo-Races catalog, inspiration picks and planet/element symbols** (all resting on the superseded Finnish-Swedish founding) are **withheld** and revisited afterward. |
| **Not ruled** | Whether the other cities' census rows are edited (the developer said the national census needs no change over this; the scenario shows the per-city additions as arithmetic only). The space/sea split (50/50 assumed). **When any census row is actually edited.** |
| **Files changed** | This log only. **Not edited yet:** the census, Santa Luce's spec and datasheets, the Division of Industry rows. |

**`DR-67` correction, same day.** An earlier version of this entry (and a hostel table in the working chat) treated the whole removed 60% as going into the space workforce and maritime fleet. **That was a misreading.** The developer: *"we already worked out that almost all of those numbers go to other cities in the country."* The two new categories hold only Amundsen Station's share, so the hostel, leave and travel figures in `DR-64` to `DR-66` stand as computed. The new categories are **"space workforce"** and **"maritime fleet"** (developer).

---

## `DR-68` · ✅ **THE SANTA LUCE POPULATION SCENARIO IS ADOPTED AS THE PLAN; HOW THE SPACE AND SEA GROUPS ARE KEPT** *(2026-10-28)*

| | |
|---|---|
| **Developer, in substance** | **"We use the scenario numbers."** The census rows for the other cities **become edited**. The space workforce and the maritime fleet: **at any particular moment the split can be any division, and over time it works out to a rough average of 50-50**, which keeps the math easy for accounting and world-building. The overflow of space workers on leave across other cities: **keep the scenario figures, which are mostly negligible.** The maritime fleet's rotation lengths **can be worked out later**. The early-era Rastra's speed, range and capacity **will have to be worked out later and need not be finished now.** |
| **Recorded as** | **The adopted plan is `Population_Scenario_Santa_Luce_Redistribution_2026-10-28.md`**: Santa Luce 437,614 (Census I) and 258,821 (Census II); the 24 recipient cities, Kunlun, Dome Fuji and Amundsen Station as in its section 2; the space workforce (11,492 / 7,923) and maritime fleet (11,490 / 7,922) as two new non-city groups; national totals unchanged. **The nominal split between the two groups is 50-50 on average** (any division at a given moment); that is the number used for accounting. Leave, hostel and overflow figures are the scenario's (`DR-64` to `DR-66`), kept as working figures. |
| **Not ruled** | **When the census rows are actually edited.** `DR-23` says census edits wait until all ULM runs finish, and the census rework for Relung Panen is still owed; nothing in the census has been touched. The maritime fleet's rotation lengths. The early-era Rastra speed, range, fuel and capacity. |
| **Files changed** | This log; the scenario file's status note. **Not edited:** the census, Santa Luce's spec and datasheets, the other cities' rows, the Division of Industry rows. |

---

## `DR-69` · ✅ **THE SCENARIO IS APPLIED TO THE CENSUS; THE SPACE WORKFORCE EXISTS ONLY IN CENSUS II** *(2026-10-28)*

| | |
|---|---|
| **Developer, in substance** | **Option A.** Work on orbital infrastructure has been under way since before Tepenia was a country. This update adds **temporary workers who live and work in orbit in shifts, following the completion of Amundsen Tower**, in addition to the people who already live in orbit full-time (and so are not counted in the terrestrial population). The census rows for the other cities **are edited now** ("we can make the edits to the census rows now"). |
| **Recorded as** | **Census I** (before Amundsen Tower and orbital colonization): Amundsen Station's share of the redistribution (11,205 humans + 11,777 robots = 22,982) is the **maritime fleet** alone; **there is no space workforce in Census I.** **Census II**: the share (8,107 + 7,738 = 15,845) splits 50-50 on average into the **space workforce** (7,923) and the **maritime fleet** (7,922). Both are non-city rows. The space workforce is a surface-counted shift-labor group, **distinct from the permanent orbital residents** in the Orbital Population table, whose figure is unchanged (the Surface total is unchanged). |
| **Applied 2026-10-28** | `Official_Population_Census.md`: 26 Census I rows and 22 Census II rows changed; three new non-city rows; subnet totals recomputed from the city rows (this also pays the subnet-total debt the §D-OVERFLOW ledger marked STILL OWED since 2026-09-05); national totals unchanged (32,026,600 and 21,921,636). Rank columns not re-sorted. **The Census I National Origin table was rebuilt the same day** as the direct sum of the 38 Specs files (43 nations; the 11,205 maritime-fleet humans on their own unassigned row; table total 15,623,538 against the 15,623,523 national human total, a +15 rounding residue in the specs' de-stacked tables). |
| **Synced the same day** | The Census I and II lines and per-nation tables in the specs of the 22 changed cities that have them (shares unchanged, columns rescaled to sum exactly); the census rows, computed shares and retention rows in their datasheets; the Pre-Trip and ledger citations to shifted census lines; `09` section 2 and `16` Half B rows in Division of Industry (workforce, base%, MAND%, FREE%; the mandate shares and difficulty held); the datasheet quotes of those rows. Santa Luce moves from Band 5 (Regional) to **Band 4 (Urban)** under the frame's scale bands. |
| **Not done (named)** | Division of Industry files `04` and `13` (national food balance) and the per-city determinations further down `16`; `08` section 5.2 and the Extent table in `Extent_and_Density_Per_City.md` (a few datasheet rows quote them and still show the old figures, faithfully); megasheets (never edited); Local Cultures and other prose files that cite the old figures; the per-city "Rank" order. |
| **Files changed** | This log; the census; specs and datasheets of the changed cities; the two Division of Industry files. |

---

## `DR-70` · ✅ **CAPE ADARE'S CLIMATE PROXY IS THE POSSESSION ISLAND AWS** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"For Cape Adare, I would say, Possession Island AWS."* (Also: the 17.8 MB Utstein AWS download is to be kept in the repo for possible reuse.) |
| **Recorded as** | Cape Adare has no station of its own. Its **Mean** column is the **BAS READER 1991–2025 normal of the Possession Island AWS** (71.88 °S, 171.20 °E, 30 m, about 75 km SE; 23 to 34 years per month): annual mean **−11.4 °C**. Adare Hallett (1957–73, annual −15.5 °C) and Cape Ross were considered and not adopted; Hallett stays as the cold-winter sensitivity case in `Climate_Trio_Findings_2026-10-28.md`. |
| **Not ruled / not measured** | Avg High and Avg Low for Cape Adare: the Possession Island record has daily maxima and minima for only 2025–26, so these two columns stay the earlier derived figures, flagged. Record extremes unchanged (they already use Possession Island and Hallett). A modern record for the cape itself was not found (the 1899 Southern Cross winter observations exist only as archive catalog entries). |
| **Files** | `Specs/Janbogo subnet/Cape_Adare.md`, `READER/Cape_Adare.md`, the Cape Adare datasheets and the findings file. The 17.8 MB IMAU AWS16 file is now at `to-be-integrated/climate data CURL/pangaea/` with a README. |

---

## `DR-71` · ✅ **RELUNG PANEN'S FOOD-PRODUCTION ROLE IS "STRONG" (25%)** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"We'll say that Relung Panen's food-production role can be set to Strong (25%)."* |
| **Recorded as** | Relung Panen devotes **25% of its distinctive tier** (the workforce left after its baseline needs are covered) to agricultural production beyond its own needs. With the current populations and a provisional difficulty D = 1.25 that is **about 108,149 workers (14.7% of its workforce)**, feeding about **746,680 people beyond itself**; about 24.6% of all its workers are in food once its own food growing is counted. It supplies about 22.8% of national export supply (second-method counting) and leaves Davis, with the larger agricultural workforce, as "the city that grows more than anyone." National slack rises to about **12.1% (older counting) or 10.1% (current counting)**. Figures in `Division_of_Industry/17_National_Balance_Refresh_2026-10-28.md` sections 3b and 4. |
| **Not ruled / not derived** | Relung Panen's difficulty D (the 1.25 is a placeholder); its other mandated roles; the free-tier budget that remains (about 44% of its workforce before any other mandate); the Division of Industry row itself; whether to use the differentiation table; which counting convention the nation adopts for Davis's and Esperanza's farmers (still open). |
| **Still stale and not edited** | The census row and founding note for Relung Panen that cite a "26.0% national food deficit" and "not optional"; the superseded sizing of about 765,007. |
| **Files** | This log; `17_National_Balance_Refresh_2026-10-28.md`. |

---

## `DR-72` · ✅ **RELUNG PANEN: DIFFICULTY D = 1.43; FIRST MANDATED ROLES; THE REST DEFERRED** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"Agreed, let's say Option D (1.43)."* · *"Agricultural research, the city can probably share in a joint-venture ongoing research project with Davis, Ariun Nuur, and Zhongshan. seed breeding, phosphorus and soil recovery, can all be registered as official. Plus, in terms of cold-chain logistics, I'm thinking yes, but that'll get done once we figure out the port and airport question."* · On the free tier: *"As you've suggested"* (derive it after D and the mandates). On the port, airport and founding "how and why": *"we'll do further research first."* On the inspiration picks entry: *"we'll take care of that tomorrow."* |
| **Recorded as** | **D = 1.43** (weather 15 + site access 5 + logistics minor 10 = 30% loss; 1 ÷ 0.70). Baseline 43.9% of the 733,228 workforce; distinctive tier 56.1% (about 411,031); the Strong 25% food role is then **about 102,758 workers (14.0% of the workforce)**, replacing the 108,149 that used the placeholder 1.25 (`DR-71`). **Official mandated roles, no percentages yet:** agricultural research (as a joint-venture ongoing research project shared with Davis, Ariun Nuur and Zhongshan), seed breeding, phosphorus and soil recovery. **Cold-chain logistics: yes in principle, to be registered once the port and airport question is settled.** |
| **Not ruled / not derived** | The percentage of the distinctive tier for each new mandate; the free tier; the Division of Industry row itself; the port, airport and founding story (more research first); the census tier table is unaffected. The differentiation table is to be read before any industry is written. |
| **Files** | This log; the arithmetic is in the session record (Relung Panen workforce 733,228; Census I 477,285 humans / 494,585 robots). |

---

## `DR-73` · ✅ **THE DENOMINATOR: A MANDATED-ROLE PERCENTAGE IS A SHARE OF THE DISTINCTIVE TIER (convention B)** *(2026-10-28)*

| | |
|---|---|
| **Developer, verbatim** | *"sure, let's go with Option B"* |
| **Recorded as** | Every national-role percentage (agriculture, education, medicine, logistics and the rest) is taken of the city's **distinctive tier** (workforce minus baseline, under the three-tier method), not of the whole workforce and not of the 2026-09-01 tier. This is the convention `16` already uses, so no finished determination changes. Davis agriculture 35% = **185,433** farmers; Esperanza 15% = **128,335**. National slack, before Relung Panen: **5.3%**. With Relung Panen's food role at D = 1.43 (about 102,758 workers, feeding about 709,000 beyond itself): export supply 468,126, balance about +91%, slack about **9.9%**; Relung Panen 22.0% of export supply, Davis 39.6%, Davis and Esperanza together 67.0%. |
| **Not changed** | `13` §15 (written under convention A), `04` §3 and `National_Medical_and_Care_Institutes.md` (whole-workforce) are **not rewritten**; they state their own conventions and are superseded on this point by this ruling. The register item in `16` is still marked open and has not been annotated. |
| **Files** | This log; `Division_of_Industry/17_National_Balance_Refresh_2026-10-28.md` section 5. |

---

## `DR-74` · ✅ **MIRNY AMENDMENT RE-DERIVATION: RUN AS SUBAGENT PIECES; PIECES 2 ONWARD USE TRIMMED READING LISTS** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"set up some subagents to do go back and do whatever re-analysis is necessary on Mirny, and we'll work on the Relung Panen items in parallel"* · *"if the other data from Phase 6 is mostly the same, then is it really necessary to re-do the entire thing, or can it be appended with the new Phase 6 edits?"* · *"sure, go ahead and use trimmed lists for pieces 2 onward"* |
| **Recorded as** | The Mirny re-derivation of findings that rested on the old wind wording (`DR-56`, `DR-57`; November file section 3, "Mirny's leftovers", item 1) runs as a series of pieces, one per phase or step, each with three Opus readers and the usual rounds, in hours. Each piece's output is an **amendment file that is appended beside the pass, never a rewrite**; the pass files stay as they are. **Piece 1 (Phase 6) runs at the full original reading list** (38 entries, about 7,830 lines per reader) as the pattern-setter. **Pieces 2 onward use trimmed lists**: the clarified Phase 6 result, the phase or step's own file, the register rows for it, the rulings, and only the earlier files it directly cites. Readers per piece, rounds and the one-piece-at-a-time clarification loop are unchanged. |
| **Scope of the trimming** | This applies to the Mirny amendment pieces only. It is **not** a change to the November city runs, where the standing ruling (three Opus readers, full lists, nothing cut to save cost) stands. |
| **Order** | This block was started before Casey (which the November plan put first); the developer asked for it directly. Casey's cost measurement is therefore no longer clean of Mirny work; note this when Casey's cost is reported. |
| **Files** | `Mirny_Subnet/Mirny/.t8_amend_P6_CHECKPOINT.md` (live state); this log. |

---

## `DR-75` · ✅ **RELUNG PANEN: SHARES FOR THE FIRST THREE NEW MANDATED ROLES; PHOSPHORUS AND SEED ARE NATIONAL** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"if all that's the case (so far as reasoning, etc), then yeah, I'd say your table of figures is a good one."* · On whether phosphorus and soil recovery is national: *"I imagine that the phosphorus and soil recovery will probably be national. I can't really see any reason why it wouldn't be"* · On whether seed goes to other cities: *"to other cities, yes. That makes the most sense"* |
| **Recorded as** | Shares of Relung Panen's distinctive tier (411,031 workers at D = 1.43, `DR-72`): **agricultural research 4%** (16,441; a partner's stake in the joint research project with Davis, Ariun Nuur and Zhongshan), **seed breeding 3%** (12,331; **supplies seed to other cities**), **phosphorus and soil recovery 6%** (24,662; **a national role**, also serving other cities' waste streams). New mandates **13% = 53,434 workers (7.3% of the 733,228 workforce)**. With the Strong 25% food role (102,758) the mandate is 38% of the distinctive tier (156,192 workers). **Free tier 254,839 workers (34.8% of the workforce)**, before any cold-chain logistics share. |
| **Not ruled** | Cold-chain logistics (yes in principle; waits for the port and airport question; each point of the distinctive tier is about 4,110 workers, 0.56% of the workforce). The shares are judgment calls with no sourced staffing ratio behind them; real ratios for seed breeding and nutrient recovery would be a research task. |
| **Files** | This log; `Division_of_Industry/18_Relung_Panen_Determination_2026-10-29.md`; `Division_of_Industry/02_Cross_City_Industry_Differentiation_Table.md` (the city's column added as a separate subsection). `09` §2's placeholder row and `16` Half B were **not** edited. |

---

## `DR-76` · ✅ **MIRNY: THE WEATHER WARNINGS TRAVEL ON THE RELAY; "BEST PLACED" MEANS STRATEGICALLY ABLE; THE REGISTER IS REWRITTEN** *(2026-10-29, Piece 1 clarifications)*

| | |
|---|---|
| **Developer, verbatim** | **Weather system rides the relay:** *"I've thought about it, and it makes sense that it does. The people would have to communicate hazards to each other"* · **What the warning looks like and who runs it:** *"don't know yet"* · **The signifiers:** *"we'll need to look into actual real-world research for that"* · **Whether residents feel a debt to the first generation:** *"that can depend on a person-by-person basis"* · **Who is "best placed":** *"whoever's most strategically able to address a weather hazard"* · **The register:** *"no, rewrite the register. We can't take the risk of lingering false data corrupting the repo"* · **Axis (a question, not yet a ruling):** *"how would it work as, 'Learned once; those who can, answer'"* |
| **Recorded as** | (1) **The weather warnings travel on the relay** (read as: the relay or subnet network that carries Mirny's communication, the reading `DR-56` left to confirm). This answers request AR-4. The earlier statement in the single-reader register that the warning system rides the relay was undecided when it was written and is ruled now. (2) **The form of the warning and who runs it: not known yet** (AR-1, AR-2 stay open). (3) **The signifiers: to be researched in real-world sources** (AR-3 becomes a research task, later; nothing is invented meanwhile). (4) **Whether residents feel a debt to the first generation varies from person to person**: it is not a uniform trait of the city; written as a spread, never as a rule (AR-12 answered in form, the debt stays a candidate per person). (5) **"Best placed" = whoever is most strategically able to address a weather hazard** (answers AR-8): capability and position for the hazard at hand, not nearness; applies to either body. (6) **The `DR-56` amendment register is rewritten** (see `Mirny/DR-56_Amendment_Register_2026-10-13.md`); Phase 6 rows replaced by the three-reader verified result; rows for later phases kept but marked unverified until their pieces run. |
| **Not ruled** | The axis wording (the question was asked; assessment given 2026-10-29); the strongest-finding form; the organization's name; AR-5 to AR-7, AR-9 to AR-11, AR-13 to AR-16. |
| **Files** | This log; `Mirny/Amendment_Rederivation_P06_Meaning_2026-10-29.md` (clarifications section added); `Mirny/DR-56_Amendment_Register_2026-10-13.md` (rewritten). |

---

## `DR-77` · ✅ **MIRNY MEANING: THE AXIS IS "LEARNED ONCE; THOSE WHO CAN, RESPOND"** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"how about, 'Learned once; those who can, respond'? How would that work?"* (asked as a proposal, after the assistant's assessment of *"Learned once; those who can, answer"*) · on being told it would be adopted as written if confirmed: *"Awesome. Do that, and then continue with Phase 7"* |
| **Recorded as** | The Mirny Phase 6 (Meaning) axis, replacing *"The medium holds; the person answers."* (`P6` L57), is **"Learned once; those who can, respond."** Reading: *learned once* = the first generation learned the wind alone and paid for it, and everyone after is taught (Act 1 limit kept); *those who can, respond* = the duty falls on whoever is most strategically able to address a weather hazard (`DR-76`), uncompelled, either body, in response to a hazard or a failure; **not** answering *for* a loss. Peer-free: half of it is national; what passes is the pairing at Mirny's own values. |
| **Not changed** | `04_Phase_06_Meaning.md` itself (the old axis stays in the file with its amendment notice; the replacement lives in `Amendment_Rederivation_P06_Meaning_2026-10-29.md`). The strongest-finding form recommended in that file (updated for `DR-76`) is not yet explicitly ruled. |
| **Files** | This log; the amendment file §7 (axis marked CHOSEN). |

---

## `DR-78` · ✅ **RELUNG PANEN: THE 28-PICK ENTRY, ITS TIERS, AND THE 71 FURTHER CANDIDATES QUEUED FOR RESEARCH** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | On the draft entry: *"oh actually, yeah, these are really good results"* · tiers, via the three questions asked 2026-10-29: the seven research-based changes **accepted**; the PRIMARY tier **kept at two**; the entry **to be added** to the live picks file once the tiers are settled · on the further candidates: *"dispatch separate subagents to research batches of those 71 candidates"* |
| **Recorded as** | The Relung Panen picks entry (**28 lines**, 26 researched candidates with #2 and #12 each split in two) is in `Inspirational-Influences.md` under the Mirny subnet: **2 PRIMARY** (the Dutch polders and their water boards; the Westland greenhouse cluster), **17 SECONDARY**, **9 SUPPORTING**. Tier changes from the first pass accepted: Turpan and Al-Ahsa PRIMARY to SECONDARY; the Negev SECONDARY to SUPPORTING; Rehovot (split from Wageningen) SUPPORTING; Baracoa, Greenland and Lüderitz up to SECONDARY. The **71 further candidates (#27 to #97)** are queued for two research rounds as units `Relung_Panen_B01` to `B12` (`Inspiration_Place_Research/_TRACKER.md`); tiers for them are not set and are the developer's after the research. |
| **Held, not ruled** | Whether the slang and nicknames the second research round wrote into the place logs are moved out to the separate slang file (the logs are untouched). |
| **Files** | This log; `Cities/Inspirational-Influences.md`; `Reference/Real-World/Inspiration_Place_Research/outputs/Relung_Panen_Picks_Entry_DRAFT_2026-10-29.md`, `inputs/Relung_Panen_B01.md` to `B12.md`, `_TRACKER.md`, `_RESUME_HERE.md`. |

---

## `DR-79` · ✅ **MIRNY ORDER (PHASE 7): THE AXIS IS THE SAME LINE, "LEARNED ONCE; THOSE WHO CAN, RESPOND"** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"yeah, \"Learned once; those who can, respond.\" I thought we had that settled"* (answering the question of which axis Phase 7 should carry) |
| **Recorded as** | Mirny's Phase 7 (Order) axis is **"Learned once; those who can, respond."**, the same wording as Phase 6 (`DR-77`); no separate Order wording is written. The earlier Phase 7 axis ("Claims without an arbiter" / "calls by position") is not replaced by a new phrase. Read this way by the assistant: the developer's reply was taken as choosing the existing line for Phase 7, not as a mistake about which phase was asked. |
| **Kept as a finding, not the axis** | That the admitted lines name no decider between the claims Mirny's work owes outward (contact, eastern roads, chamber chain, sea supply, the quarry) stays a finding in `Amendment_Rederivation_P07_Order_2026-10-29.md`. |
| **Not ruled** | The other Phase 7 questions (AQ-11 to AQ-16), the strongest-finding form. |
| **Files** | This log; `Mirny/Amendment_Rederivation_P07_Order_2026-10-29.md` (§7 and AQ-10 marked). |

---

## `DR-80` · ✅ **MIRNY PHASE 7: GUILT OUTSIDE THE SANCTION CHECK; THE STALE-STATEMENT DOCKET; THE REGISTER'S PHASE 7 ROWS; THE NON-WIND RULINGS** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"yes, go ahead on all four."* (answering the four items offered after `DR-79`) |
| **Recorded as** | (1) **Guilt is not a sanction** under the proportionality check; no court, penalty, rota or rule follows (AQ-11). (2) **A docket of stale statements** is written in the Phase 7 amendment file (section 11); **nothing in any pass file was marked or changed** (AQ-12). (3) **The register's Phase 7 rows are replaced** by the verified result, and its Phase 6 axis row now carries the ruled wording (AQ-13). (4) **The non-wind rulings** (`DR-55` Q-66; `DR-59` Q-68, Q-70) are applied in the amendment layer, labeled non-wind (AQ-14). |
| **Not ruled** | AQ-15 (the highway rule "whoever is there" never read onto the relay or a weather hazard) and AQ-16 (Phase 7's description of Q-72 against `DR-55`'s); the strongest-finding form; the requests AR-17 to AR-27. |
| **Files** | This log; `Mirny/Amendment_Rederivation_P07_Order_2026-10-29.md` (section 11 added, AQ-11 to AQ-14 marked); `Mirny/DR-56_Amendment_Register_2026-10-13.md` (section 2b added, old Phase 7 rows removed, axis row corrected, status lines updated). |

---

## `DR-81` · ✅ **RELUNG PANEN HOSTS TWO AIRPORTS: ONE PASSENGER (DOMESTIC), ONE CARGO (INTERNATIONAL FREIGHT)** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"yes, go with your suggestion on the airports (one passenger and one cargo). This means that the file and the map both need to be updated."* (the suggestion: two airports, the passenger airport domestic, the cargo airport international and freight-only; people keep arriving through Casey) |
| **Recorded as** | Relung Panen hosts **two airports**: a **passenger airport (domestic)** and a **cargo airport (international, freight only)**, both within the Bunger Hills. It is added to the **Confirmed Airports** list of `Infrastructure/Airports.md` (12 hosts; the three lists now total 38). The cargo airport carries no passengers, so the city's "exactly one door, through Casey" composition reasoning is unchanged. Siting within the oasis, customs presence for the freight airport, its relation to the still-unruled ice-front landing for ships, and the cold-chain logistics share are **not ruled**. |
| **Not decided** | `DR-51` (three international airports, deferred on purpose) is **not** closed: `Airports.md` says Machu Picchu is the only international airport that carries passengers *on the maps as they stand* and leaves the later-era count open. The port itself. |
| **Files** | This log; `Infrastructure/Airports.md` (two rows, header, counts, wording); new map copies `Reference/Images/Maps/Tepenian airport and flight map - with Relung Panen.jpeg` and `… - highway overlay - with Relung Panen.jpeg` (a copy of the overlay is also in `Infrastructure/`, as with the original); the developer's two original images are untouched. Positions of the two markers are illustrative. |
| **Other files that still say Machu Picchu is the only international airport, not edited** | `Infrastructure/Ports.md` (§3d, the `DR-51` block), `Per-Subnet_Overview_Reference_Data.md` (Palmer subnet row, and the Mirny subnet row lists two airports), `Cities/City_Development_Passes/follow-up_questions.md`, Marambio's `Datasheets/Phase_5.md`. |


## `DR-82` · ✅ **THE AUSTRALIAN-SIDE INTERNATIONAL INTAKE: A SEASONAL SEA GATEWAY IN SUMMER, AN AIR-ONLY ISOLATED COASTAL AIRPORT IN WINTER, ONWARD FLIGHTS TO MIRNY** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"what could happen is that during the summer, immigration (and supply-shipping from/via Australia) happens via a combination of a seasonal gateway that goes to the arrivals, and during winter, there's only immigration (since supply-shipping is near-impossible) to a separate, coastal airport in a location that's fully and entirely isolated, and can only be accessed via air. Customs/immigration intake happens there, incomers get processed, and then continue on via air to either Mirny or Casey."* Then, after the feasibility read: *"excellent. Let's go with that."* and: *"1.) summer supply ship can in fact stock the airport for winter, yes 2.) oh, in that case, the onward-flight access should be to Mirny, then"* |
| **Recorded as** | (1) **Summer:** international immigration **and** supply shipping from or via Australia run through a **seasonal sea gateway that goes out to meet the arrivals** (a mobile gateway, not a fixed floating city; the fixed floating city was not adopted after the ocean research found no year-round moored precedent in drifting pack). (2) **Winter:** **immigration only** (supply shipping is near-impossible), by air, to a **separate coastal airport that is fully isolated and reachable only by air** (no ground route to any city). **Customs and immigration processing happen at that airport.** (3) Processed arrivals **fly on to Mirny** (not Casey; Casey keeps its no-air-access status). (4) The **summer supply ship stocks the winter airport** (fuel, food) for the winter; "only by air" means no ground link, and does not forbid that summer sea delivery. |
| **Not decided** | The winter airport's **site** and **name**; its runway type (ice, snow, rock or sea ice) and the exact months it operates; the gateway's form (station at the ice edge, shuttle through the pack, clearance in transit, or a mix), its name and where summer arrivals are landed; passenger numbers and who arrives; how the Mirny onward airfield relates to Mirny's existing airport marker (`DR-51`'s deferral of in-frame existence is not closed); whether Relung Panen's people door (through Casey, `DR-81`) changes; the cold-chain share. Research dispatched 2026-10-29 (brief `Research_Logs/Relung_Panen_Intake_Gateway_Research_BRIEF_2026-10-29.md`). |
| **Files** | This log; **`Infrastructure/Airports.md`** (header, Mirny row note, Machu Picchu and Byrd wording, new **Winter Intake Airport** row as a non-city outpost like Mountain Pass, marker count 13, city count unchanged at 38) and **`Infrastructure/Ports.md`** (new **§3e**, notes in §3c and §3d) — edited at the developer's direction the same day (*"go ahead and write the necessary edits to the `Airports.md` and `Ports.md` files and the airport maps"*); the map copies `Reference/Images/Maps/Tepenian airport and flight map - with Relung Panen.jpeg` and `… - highway overlay - with Relung Panen.jpeg` (and the overlay copy in `Infrastructure/`) gained one marker on the coast between Davis and Mirny, off the highway network, **a placeholder position**; the developer's originals are untouched. **Also edited the same day, at the developer's direction** (*"yes, go ahead and edit those other files too"*): `Per-Subnet_Overview_Reference_Data.md` (Palmer and Mirny airport rows), `Cities/City_Development_Passes/follow-up_questions.md` (FQ-24 update note), and a dated note at the top of Marambio's `Datasheets/Phase_5.md` (no row edited; its `Airports.md`/`Ports.md` line numbers have shifted and need `Tools/remap_line_citations.py`). **Still to do:** an amendment note for Mirny's finished pass (its Phase 5 arrival types, air row and R-57), never an edit, deferred to the next 05:00-14:59 window; the line-number drift in the other cities' datasheets that cite `Airports.md` or `Ports.md` (33 cities' datasheet folders cite them by line). Inputs: `Research_Logs/Relung_Panen_Ocean_Research_2026-10-29.md`, `…_items3-8.md`, `Casey_Mirny_Airport_*_2026-10-29.md`. |

## `DR-83` · ✅ **SANTA LUCE'S COMPOSITION NAMES MAGNA LOMBARDIA AND MERIDIA, NOT "ITALY"** *(2026-10-29)*

| | |
|---|---|
| **Developer, verbatim** | *"in that case, eventually, there will need to be a folder with files gradually working out the historical record of the First Interwar Period. In that case, just take Magna Lombardia and Meridia and use those"* (after: *"there's a file full of national (and hopefully soon, historical) data on the countries of post-war Earth. Italy has split into Magna Lombardia and Meridia"*) |
| **Recorded as** | Santa Luce's per-nation composition lists the two post-war states, **Magna Lombardia** and **Meridia**, as separate rows; the single pre-split "Italy" is not used for this city. **Method (standard weights, `Upper_Earth_Immigration_Composition.md`):** Magna Lombardia **Significant** (weight 3), Meridia **Notable** (weight 1); every other nation keeps its existing de-stacked share, scaled by 43/47 so the column still sums exactly. **Illustrative effective pools** (about 18M and 9M, from the `DR-60` basis of population × GDP per head at about 2.1:1 on a pre-split figure of about 27M) set the tiers; they are **not ruled figures** and are to be replaced when the post-war national data exists. |
| **Not decided** | The real post-war pool figures for the two states; where Sardinia and Sicilia fall; the same treatment for other cities and for Russia's split (separate, later reorganization); the cities that still list "Italy" are untouched, so the census national-origin table carries "Italy" (other cities) and the two states (Santa Luce) side by side until that reorganization. |
| **Deferred, recorded** | A folder of files that gradually works out the **historical record of the First Interwar Period (2083 to 2564)**, including per-nation data for post-war Earth. Not started. |
| **Files** | `Specs/Halley subnet/Santa_Luce.md` (tier table; per-nation table now 28 rows, every column re-summed exactly, shares normalized to 100.00; all later spec lines moved +2); `Upper_Earth_Immigration_Composition.md` (Santa Luce section, edited in place); `Official_Population_Census.md` (Section A entry; the national-origin table rebuilt as a direct sum of the specs, 45 nations, total unchanged at 15,623,538; line numbers after the table unchanged); Santa Luce's datasheets (39 spec citations moved, composition rows updated) and Pre-Trip (2 references). Verifier 0 failures. **Not changed:** every other city's composition. |

## `DR-84` · ✅ **A PENDING NEW NAME DOES NOT HOLD UP A CITY'S ULM, CST OR RWBEM RUN; THE NAMING COMES LATER** *(2026-11-01)*

| | |
|---|---|
| **Developer, verbatim** | *"The cities that need to be renamed, we can still do the ULM/CST/RWBEM runs and all of the data synthesis for those cities. The naming can come later. i.e, Dumont d'Urville, Zukelli, Dome Fuji, etc, all those cities can be done during the ULM runs."* |
| **Recorded as** | A city whose name is still to be decided runs through the ULM, CST and RWBEM, and all of its data synthesis, under its current name; the new name is set later. Named: **Dumont d'Urville, Zukelli, Dome Fuji** ("The Temple" until the language exists). Read as covering the rest of the pending-name list too ("etc."): Cape Adare (a possible rename), Mirny's deferred rename, and the deferred name audit of Rothera, Signy, Neumayer, Scott and Mawson. |
| **Supersedes** | November To-Do `D-2`'s "needed by: before their runs, ideally before datasheets are built", and `City_Input_Gaps_2026-10-27.md`'s note that the Dumont d'Urville and Zukelli datasheets are "to be rebuilt at the rename" as a step before their runs. The sheets stand as built until the rename. |
| **Not decided** | The names themselves and when they come; how pass files written under the old name are handled at the rename (the earlier Vostok → Ariun Nuur rename used dated notes in the sheets rather than a mass rewrite, and finished pass files are never edited). |
| **Files** | This log; Weekly To-Do (the tomorrow list of 2026-11-01). |

## `DR-85` · ✅ **THE POPULATION REWORK: EVERY COUNTRY IN ITS LATEST-PERIOD FORM, SPLIT BY HEADCOUNT; THE SINIAN FEDERATION'S SHARE REDUCED AND REFILLED; FOUNDER SHARES MOVED; KUNLUN'S OPTION A** *(2026-11-01 to 2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | **Headcount:** *"Back when we synthesized the national population, we had already counted by GINI metrics and economic reference. So that part should already be taken care of. It means that we can just go right ahead and go by headcount."* **Pool shares of the split countries:** *"in proportion to its share of the old country. It's a numerical method that works perfectly fine"*. **Borders:** *"At the time of the latest period along the timeline."* **Kunlun:** *"China should clearly lead in Kunlun, like Zhongshan, due to the fact that Kunlun was set up in part through a joint agreement by the Sinian Federation."* and, on the options, *"alrighty, so let's go with Option A"*; Mongolia and Künnarantaiga in its middle tier: *"Works for me."* **Founder moves:** two random shares of 3.5 to 5% off Japan to Mongolia and Künnarantaiga at Ariun Nuur (the higher to Mongolia; *"redraw Ariun Nuur with a new seed, because it only makes sense that Mongolia would have a higher share than Künnarantaiga"*), and from Japan to Iceland (0.5 to 1%) and Norway, Sweden, Finland and Denmark (1.5 to 3.5% each) at Utstein. **Japan and Korea as large communities:** the Tepenian language is, *"down at its foundational level core, a Pidgin between English and Japanese"*, so they stay as they are. **Neutral Scientific Territory:** *"Nobody's actually from the Neutral Scientific Territory, as it's purely scientific in nature, so its representation in Tepenia is irrelevant."* **Applying it (2026-11-02):** *"go ahead and apply the population fixes to the files. Because it appears as though, number one, the population numbers are actually supported and realistic. And number two, it does happen to solve a lot of problems that had previously presented themselves."* **Neumayer:** *"Sure, that works. Handle Neumeyer like Ariun Nuur, as you recommend."* **Jeju-do:** *"Nobody would actually come from Jeju-Do, because it's a legal federal government district that is actually also neutral ground. So those numbers would come from Korea."* **Tier labels:** *"Sure, that works."* (a mechanical relabeling) |
| **Recorded as** | (1) **Every country is written in its latest-period form** (the author's world atlas, `numbering.csv`): successor states and renamed countries (USA, Canada, Mexico, Russia, Argentina, Italy, Germany with Austria, Belgium, South Korea with North Korea, the UK with Northern Ireland, Czechia, Spain, Brazil with Amazonia, Indonesia with Aceh and West Papua, Thailand with Patani, Romania and Hungary, Ukraine, Chile with Araucanía-Patagonia), **split by headcount**, splits first. (2) **China's row is the Sinian Federation** (nine Han states with Hong Kong and Macau); Manchuria, Mongolia (with Inner Mongolia), East Turkestan and Tibet are placed only inside their time-zone windows; Taiwan is a separate nation; places never counted before (Taiwan, Hong Kong, Macau, today's Mongolia, North Korea, Luxembourg, Kosovo, Austria, Petén) were added by time-zone window, their pools estimated from the three nearest existing nations on GDP per person and Gini. (3) **The Sinian Federation's share was multiplied by a random 0.55 to 0.65 per city and the gap refilled in proportion to size** by rows at 4.5% or more outside the top tier; Zhongshan and Kunlun exempt. (4) **Founder shares moved** at Ariun Nuur, Utstein and, new on 2026-11-02, **Neumayer** (from France to the Netherlands and Austro-Bavaria, random 1.5 to 3.5 points each, seed 2026110209: Netherlands 1.85, Austro-Bavaria 3.22; the range is the Nordic range because these founders already held about 3%). (5) **Kunlun, Option A:** the Sinian Federation alone in the top tier; the USA and Russia in the middle tier; Mongolia and Künnarantaiga added as the founding wave. (6) **Jeju-do's people count as Korea's.** (7) **Tiers were relabeled** from the final shares by the composition file's own rule (largest ratio gaps; Primary never more than six rows; no row at 4.5% or more is Notable). (8) **Every table now sums exactly to its spec header** in all four census columns (the old tables carried up to 18 persons of rounding drift; `Contrapunto` the most). Nationally no origin is above 6.4% (Sinian Federation 6.38%); 24 of 38 cities have a leader at most 1.14 times the runner-up. |
| **Not decided** | The Demilitarized Zone (kept as its own row, 117,931 humans nationally); Zukelli's Italian share (to whom part goes); Kazakhstan (Temirötkel, Mawson), Uruguay (Pergamino) and Malaysia (Relung Panen) as founders; **which successor carries each of Kunlun's space-program heritage rows** (they keep the old names); **whether China's four pieces and Taiwan decline too** (not applied); Kherson's left-bank share (34.04% used, probably higher) and Jeju-do's population (unverified); the downstream culture, megasheet and research files that still quote old shares (listed in `Sinian_Federation_Split_Scratch_2026-11-01/14_Downstream_Mentions.md`; not edited). |
| **Files** | `Specs/` (all 38: tier rows, per-nation table, notes; Kunlun, Janbogo, Contrapunto, Temirötkel, Shirayuki and Denison also got dated prose corrections); `Official_Population_Census.md` (Section A tier rows and Relung Panen's missing entry, Section B national totals rebuilt, new Section E name key, three notes); `Upper_Earth_Immigration_Composition.md` (banner and a final-composition line in 33 sections); city datasheets (`Phase_2`, `Step_1_and_2`, `Step_-1` rows; line citations remapped with `Tools/remap_line_citations.py` base `593510ab` in the pass folders, the Research Logs, the Division of Industry folder, the Manual Input Audit folder and four single files; Pre-Trip line numbers refreshed against `build_pretrip.py`'s live scan); this log. Scripts and every run: `Cities/Sinian_Federation_Split_Scratch_2026-11-01/`. |

## `DR-86` · ✅ **THE EIGHT SHEET DECISIONS: THE FOUNDING REGISTER IN PHASE 2, POINTER ROWS LEFT, PRECIPITATION LABELS, "ROW" FOR A CITY, AND BYRD'S CLIMATE TABLE REBUILT FROM THE STATION (OPTION A)** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"For item number 8 (i.e. for Byrd), I would say go with Option A, yes, because that is data that we actually have and we can know for sure. Everything else, go ahead and do all as recommended"* (the eight items and recommendations were put to the developer in the same session) |
| **Recorded as** | (1) **Founding Register row added to Phase 2:** each city's Register row (founders, basis, ruling, ruled-out nations, with its line) is now a row in its Phase 2 datasheet (34 sheets) and in its Pre-Trip's Phase 2 table (32 Pre-Trips; the `T8` count rose by one; the open row "Founding Register not in the Phase 2 table" is closed); Davis and Mirny, finished passes in the older format, were not changed. (2) **The 79 `Phase_3` rows that cite spec prose by range, and the 30 `Step_3` overlap rows, stay as pointers** (the spec is read in full at Step −1; the sections can carry comparisons and later-era wording; all numeric climate data is already in the sheets). (3) **Precipitation:** in Santa Luce, Halley, Cape Adare, Mawson, Temirötkel and Rothera the monthly Precip column is labeled design-grade in the spec's column-provenance note, with both figures kept (sums 126 / 346 / 289 / 268 / 282 / 634 mm against the text's ranges); **Dumont d'Urville's column was re-derived** to the same 657 mm column Denison's spec carries (it summed to 404 mm against about 655 mm in the text). (4) **Comparison sentences in specs:** replace each rank with the city's own figure; the list (55 lines in four families) is in `Research_Logs/Spec_Comparison_Sentences_Proposal_2026-11-02.md` and is to be shown before saving: **NOT APPLIED**. (5) **"Row" for a city:** seven spots in `ULM_Piece_Index`, `ULM_At_A_Glance`, `01`, `03`, `04` (four lines) and the Pre-Trip trial recipe now say "row" (a city's differentiation entry), as the runbook and the Step 6 card already did. (6) **"(founding wave)" means "Register founder"** (recommended and approved) but the change list is to be shown first; checking showed 16 cities, not 5, carry a tag the Register does not support: `Research_Logs/Founding_Wave_Tag_Proposal_2026-11-02.md`: **NOT APPLIED**. (7) **Industry shares (SH-013):** checked and already in place: all twelve cities where Half B differs from the city's own determination (Dumont d'Urville, Denison, Cape Adare, Janbogo, Scott, Zukelli, Mawson, Temirötkel, Palmer City, Marambio, Esperanza, Byrd) already quote both in their sheets and say which governs; nothing to add. (8) **Byrd, Option A:** the spec's Mean, Avg High, Avg Low, Rec High and Rec Low columns are now the station's measured values (NCEI AYW00068201, manned years 1957–1969 for the means; whole file 1957–1988 for the records), the day/night columns are relabeled measured, the spec text lines that quoted the old figures were corrected (coldest months August/September −36.7 °C, warmest December −14.9 °C, record low −63.3 °C in July 1958), the sheets (`Phase_3`, `Step_1_and_2`) carry the values; **precipitation stays 30 mm, labeled design-grade, with the station gauge (about 58 mm) and the glaciological accumulation (67–156 mm water equivalent) recorded beside it.** |
| **Not decided** | The comparison-sentence rewrite (family D lines marked "your call" and "keep"); the tag scope (16 cities) and whether one tag or two; Rothera's "North America"; the Byrd local-culture and other downstream files that may quote the old Byrd figures (not checked); Davis's and Mirny's Pre-Trip Phase 2 rows. |
| **Files** | `Specs/` (Byrd, Dumont d'Urville, and six more for the labels); city datasheets (`Phase_2` all, Byrd `Phase_3` and `Step_1_and_2`); 32 Pre-Trips; the six method files above; this log. |

## `DR-87` · ✅ **PUERTO ABRIGO'S POST OFFICE WAS A GENUINE, ACTIVE CIVIC COURIER INSTITUTION: THE "TBD" LINES ARE CLOSED** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | Put on the developer's list for 2026-11-02 as *"Puerto Abrigo's 'TBD' post office"* and taken up in order (*"continue to go through that list in order"*). The resolution itself was already recorded in `Division_of_Industry/16_Per_City_Three_Tier_Run.md` (register item 13: *"Both the Vision Notes and the Calethina courier lore (Specs L105) settle it as a genuine, active civic institution"*) and in the spec's own unmarked background lore. |
| **Recorded as** | The three lines that still said "TBD" now say it is settled that the post office was a genuine, active civic institution, the city's courier network node (the same one that handled the shipping behind Calethina); the real station's heritage-museum post office is a physical fact of the site only; **what stays open is the post office's state in the present-day DLC 3 landscape.** Edited in place, no line added: `Specs/Palmer subnet/Puerto_Abrigo.md` (Notable Locations and Open Questions) and `Local_Cultures/Palmer_Subnet/Puerto_Abrigo.md`. |
| **Not decided** | The present-day state of the building; the "intelligence base" versus "territorial-claim mission" wording (left as is, ledger PA-S06). |
| **Files** | The two files above; this log. |

## `DR-88` · ✅ **THE THREE PROPOSALS APPLIED: COMPARISON SENTENCES NEUTRALIZED, THE "(FOUNDING WAVE)" TAG MEANS "REGISTER FOUNDER", AND THE ZUKELLI AND SCOTT GATEWAY LABELS WRITTEN** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"Go ahead with all three as proposed. After that's done, we'll get to work on Santa Luce's robot-culture sheet"* (the three proposals: `Research_Logs/Spec_Comparison_Sentences_Proposal_2026-11-02.md`, `Research_Logs/Founding_Wave_Tag_Proposal_2026-11-02.md`, `Research_Logs/Register_Gateway_Labels_Proposal_2026-11-02.md`) |
| **Recorded as** | (1) **Comparison sentences:** 22 rank clauses ("N of the 37 cities are colder") and two "#N coldest" clauses replaced by the city's own figure or deleted; 7 "19 of the 37 cities now carry measured values" parentheses deleted; 15 other superlatives and named comparisons rewritten in place (no line added or removed). **Left as they were, marked "keep" or "your call" in the proposal:** Byrd's, Scott's and Palmer City's in-story lines, and Fort McMurdo's two "largest city" claims. (2) **"(founding wave)" now means a nation named as a founder in the Founding Register, and nothing else.** Tags removed in 17 cities and added where a Register founder was untagged (Halley: United Kingdom; Dumont d'Urville: Japan; Janbogo and Sinheung: Korea; Zhongshan: Sinian Federation; Relung Panen: Indonesia and Malaysia; Mirny: Idelsk-Uralia). Rothera keeps Argentina only; its other founder, "North America", is **not** tagged because the developer has not said which successor states it means. Pergamino carries no tag until Uruguay is back in its table. Done in the specs (tier rows and nation cells), the census Section A rows and the Phase 2 datasheets (tier lists and annotation rows); no share or count changed. (3) **Founding Register:** the Basis cells of Zukelli and Scott now carry the researched gateway wording instead of "(Gateway claim not yet researched.)"; founders unchanged (Australia, New Zealand); the datasheet copies of the two cells were updated. |
| **Not decided** | Rothera's "North America"; the seven other Register rows that still say "(Gateway claim not yet researched.)" although their research exists (Pergamino, Puerto Abrigo, Contrapunto, Signy, Dumont d'Urville, Denison, Relung Panen); whether Fort McMurdo's "largest city" claims stay. |
| **Files** | `Specs/` (about 40 files touched by the sentence and tag edits), `Official_Population_Census.md`, `Founding_Register.md`, the Phase 2 and Step 1 and 2 datasheets of the affected cities, this log. |

## `DR-89` · ✅ **SANTA LUCE'S ANSWERS (CENSUS II GOVERNS; SEPARATE NEIGHBORHOODS; THE LIFESPAN BRIDGE; LANGUAGE; CIN SHARE; FABRICATION CHAMBERS) AND PUERTO ABRIGO'S ROWS REFRESHED** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | **Language:** *"For all of the locations, the dominant language is always Hawaiian, which later becomes Tepenian. The next dominant language after that is whoever holds the majority."* **CIN share:** *"All of them according to their particular respective populations."* **Robots versus humans:** *"let's go with your suggestion of Census II"* (the pre-war snapshot governs the culture the sheet describes). **Italian–CIN coexistence:** *"some mixed/shared, but overall generally separate neighborhoods."* **Lifespan bridge ("community-scaled"):** *"Sure, that works."* **Fabrication chambers:** *"Every city in the entire country has an entire series of fabrication chambers (since there are robots from every city) and the one and only exception to this is Dome Fuji, since nobody is actually from Dome Fuji."* **Troll's faction line:** *"we can address that issue during the evenings, after the ULM has been running on other cities during the morning."* **Puerto Abrigo:** *"yes, refresh the Puerto Abrigo rows"*. |
| **Recorded as** | Santa Luce's sheet, spec (Gameplay Notes) and the language rule (saved to memory for every city) now carry these answers. **Puerto Abrigo:** Division of Industry `09` L77 (457 H, 929 residents, required 249, workforce 701), `16` Half B (workforce 701), `16` §14 (counts 287 / 21 / 393 on a 701-worker city, distinctive tier 414), `16` L184, `05` L259, its `Local_Cultures` L9 and L152, and the datasheet rows that quote them. |
| **Not decided** | Troll's "Competence Without Commentary" faction line for Santa Luce (deferred to the evening work and to the factions work); Palmer City's Census II retention (108.9%; recommended: keep and document; the developer did not rule). |
| **Files** | The Santa Luce sheet and spec; the Puerto Abrigo files above; this log. |

---

## `DR-90` · ✅ **ESPERANZA IS REDUCED TO 1,200,000 AND THE DIFFERENCE IS DIVIDED ACROSS THE OTHER NON-ISLAND CITIES (OPTION D)** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"go with 1,200,000 for Esperanza"* (Option D, 2026-11-01: a smaller Esperanza on Hope Bay, Tabarin Peninsula and ice, with some relocation of population). |
| **Recorded as** | **Esperanza: 1,200,000 in Census I** (was 1,902,205) and **753,159 in Census II** (the same factor, 0.63085). **Method: the Santa Luce scenario's (`DR-68`, `DR-69`):** the 702,205 are divided evenly across the 26 other non-island cities; Kunlun and Dome Fuji take robots only (their human shares go to the 23 other continental cities); Amundsen Station's share goes to the maritime fleet (Census I) and half to the space workforce and half to the maritime fleet (Census II); every recipient keeps all its shares. **Arithmetic, NOT a migration.** National totals unchanged. Esperanza's required ground at 7,000–10,000 per km² is 120–171 km². Full table and method: `Population_Scenario_Esperanza_Relocation_2026-11-02.md`. Applied the same day to the specs of the 26 cities, the census (rows, subnet totals, group rows, national-origin table), the datasheets and Pre-Trips of the changed cities (including recomputed retention rows), Division of Industry `09` and `16` (Esperanza's §11 counts refreshed), the held education lines (NMCI L173–L177, Division of Industry README L189, the Esperanza `Phase_4` row), Marambio's spec, the extent file and Santa Luce's sheet. |
| **Not decided / not done** | **The national food balance** (`04`, `13`, `17`) must be re-run: Esperanza was the breadbasket and its farm workforce falls from about 126,700 to about 80,900. The extent itself (Tabarin and ice; ice speed not found; the Ulu Peninsula's role). The 25 recipients' own `16` determinations, `09` Required and % WF, `08` §5.2, and the culture files that quote the old populations. |
| **Files** | `Population_Scenario_Esperanza_Relocation_2026-11-02.md`; the files above; this log. |

## `DR-91` · ✅ **THE NATIONAL FOOD BALANCE IS RE-RUN AFTER ESPERANZA'S RELOCATION; PALMER CITY'S CENSUS II IS KEPT AND NOTED** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"First, address the national food balance."* / *"Let's go with your recommendation to keep the numbers and add a note"* (Palmer City) / *"Make whatever edits need to be made with Esperanza's data"* |
| **Recorded as** | **Food balance:** `Division_of_Industry/19_National_Balance_Refresh_2026-11-02.md` re-runs `17` under convention B (`DR-73`) on the current populations. Result: export supply 468,126 → **427,642**; balance +91% → **+69%** (without Relung Panen +49% → +27%); **slack 9.9% → 7.7%** of national humans (without Relung Panen 5.3% → **3.0%**); Davis 44.3% of supply, Relung Panen 24.7%, **Esperanza 18.9%** (it was 27.4%). The country still feeds itself with room to spare, but without Relung Panen the margin is thin. Pointers were added to the titles of `04`, `13` and `17`. **Palmer City:** the numbers stay (total held at its island cap, 332,808 → 332,170); a note in its spec (L15), the census row and its datasheet rows says the Census II split is a bookkeeping outcome, not an event, and nobody moved. **Esperanza:** a final sweep found its figures already updated everywhere that is not history; what is left are statements in other files that now overstate it (see below). |
| **Not done / flagged** | Conventions A and C of `17` (retained as records); the `16` determinations for the recipients; `Upper_Earth_Immigration_Composition.md` L1259 ("the largest surviving city is Esperanza, at approximately 2.1 million"), `City_Master_Reference/Palmer_Subnet_Reference.md` L114 and the Esperanza megasheets (old populations and a "breadbasket" framing; not edited); Relung Panen's census founding note still says "26.0% deficit". |
| **Files** | `19_National_Balance_Refresh_2026-11-02.md`; titles of `04`, `13`, `17`; Palmer City's spec L15, the census row, two datasheet rows; this log. |

## `DR-92` · ✅ **THE SEVEN REMAINING FOUNDING REGISTER GATEWAY LABELS ARE WRITTEN** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"Yes, go ahead with all seven as proposed"* (`Research_Logs/Register_Gateway_Labels_Proposal_Part2_2026-11-02.md`). |
| **Recorded as** | The Basis cells of **Pergamino, Puerto Abrigo, Contrapunto, Signy, Dumont d'Urville, Denison and Relung Panen** in `Founding_Register.md` now carry the researched geography instead of "(Gateway claim not yet researched.)"; no founder changed and no line moved. **Three wordings corrected the Register, with the developer's approval:** Puerto Abrigo no longer says Chile's Magallanes coast is "the nearest populous gateway" (Puerto Williams, in Chile, is the nearest settlement; Ushuaia, in Argentina, the nearest town; Punta Arenas, in Chile, the farthest); Signy no longer says Brazil is "the nearest large populous Atlantic coast" (Argentina, Uruguay and the Falklands are nearer, and no Brazilian, South African or Uruguayan operational link to the South Orkneys was found); Pergamino now says the Río de la Plata is "a logistics node", not "the gateway". The datasheet copies of the seven cells (Phase 2, Step 1 and 2) were updated. **All nine gateway labels (with Zukelli and Scott, `DR-88`) are now written; none says "not yet researched".** |
| **Not decided** | Whether Brazil's and South Africa's founding at Signy needs another basis now that "nearest" is withdrawn (they remain founders by the developer's ruling and the stated zone gap and Cape Town crossing); the Register's dated log has no line for this (adding one would shift later lines). |
| **Files** | `Founding_Register.md` (seven cells, in place); the seven cities' Phase 2 and Step 1 and 2 datasheets; this log. |

## `DR-93` · ✅ **KAZAKHSTAN ENTERS THE POOL; THE FOUNDERS OF TEMIRÖTKEL, MAWSON AND PERGAMINO ARE GIVEN THEIR SHARES; RELUNG PANEN'S MALAYSIA STAYS** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"excellent, yes please"* (to the proposal for Kazakhstan, Uruguay and Malaysia, put after: *"Let's go through the currently-open items, in order, starting with addressing the founders for Kazakhstan, Uruguay and Malaysia"*). |
| **Recorded as** | **Kazakhstan** (never in the 43-nation roster) is a pool of 4.13 million (World Bank, 2025: 20,843,754 people; $14,692 GDP per person; Gini 29.2 in 2021; three nearest nations on income and inequality Romania, Serbia and Russia; humans 2% of the pool = **82,544**; **110,627** nationally once the founder boosts are counted), placed by the time-zone rule (Kazakhstan about UTC+5, within three zones) at **1.4538%** in 13 cities: Utstein, Temirötkel, Dome Fuji, Mawson, Davis, Shirayuki, Sinheung, Mirny, Casey, Ariun Nuur, Relung Panen, Concordia and Amundsen Station (Zhongshan and Kunlun exempt). **Founder boosts**, taken from each city's leader before the boosts, random draws with seed 2026110214 fixed before any draw was seen: Temirötkel, Kazakhstan the main founder, **+3.6735** points from the Sinian Federation (Kazakhstan now 5.13%); Mawson, Kazakhstan **+3.3461** and Russia (the core state) **+2.9991** from the United Kingdom, co-founders with Australia (Kazakhstan 4.80%, Russia 3.35%); Pergamino, Uruguay, the first founder, a new row of **+4.5253** from the United Kingdom (4.53%). The founders carry "(founding wave)". **Malaysia at Relung Panen stays at 3.16%**: the Register says Indonesia led and Malaysia was in support (Indonesia 12.78%). Applied to the specs of the 14 changed cities (tier rows and nation tables), the census (Section A, the national-origin table, Section E), the composition file's final-composition lines, and the datasheets and Pre-Trips; line citations remapped against the previous commit. National totals unchanged. |
| **Not decided** | Whether other nations should be added to the pool the same way (the roster of 43 was built before the successor-state rework; Kazakhstan was the one a Register founder required). |
| **Files** | `Specs/` (14), `Official_Population_Census.md`, `Upper_Earth_Immigration_Composition.md`, the datasheets and Pre-Trips of the changed cities, `Sinian_Federation_Split_Scratch_2026-11-01/` (`founders_*.py`, the remap report `13b`), this log. |

## `DR-94` · ✅ **ZUKELLI'S ITALY STAYS; KUNLUN'S HERITAGE ROWS GET TODAY'S NAMES; MANCHURIA DECLINES; TROLL'S FACTION LINE IS PARKED** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"Insofar as Germany, do some research and see if it's realistically consistent for Austro-Bavaria to be represented on that sheet. For everything else, yes, go ahead with all four as recommended"* (after: *"We can save the Demilitarized Zone for later development. For now, let's piece through Items #2 through #5"*). |
| **Item 2, Zukelli's Italian share** | **Left as it is.** The Italian split (Magna Lombardia 3.40%, Meridia 2.09%, Sicilia 0.48%) already removed the single 7.6% Italy row; the biggest successor is the tenth row. No further redistribution. |
| **Item 3, Kunlun's heritage rows** | Renamed, shares and counts unchanged: USA is CSA; Russia is Russia (core state); Canada is Quebec; UK is the United Kingdom; South Korea is Korea; Argentina is Argentina (without Patagonia); Italy is split equally between Meridia (the space agency is in Rome) and Magna Lombardia (industry in Turin and Milan), 4,202 robots each; **Germany is split 70% Germany (3,725) and 30% Austro-Bavaria (1,596)**, both in the middle tier. Intermarium/Intermaria unchanged. Kunlun now has 24 rows. **Research behind Austro-Bavaria (the developer asked whether it is realistically consistent):** it is. The atlas gives Germany "without Bavaria" and Austro-Bavaria "Austria plus Bavaria". Kunlun's rows are chosen by space, astronomy and communications heritage. Bavaria holds the German Space Operations Center and the Columbus Control Centre at Oberpfaffenhofen (the operations center of Europe's ISS module, in service since the module's attachment in February 2008; the DLR site there has about 2,000 staff), the headquarters of the European Southern Observatory at Garching (an astronomy credential), and Airbus's Ottobrunn/Taufkirchen satellite works. Bavaria has about 38,000 of roughly 130,000 German aerospace jobs, near 30% (the developer's own arithmetic from two sources, aerospace-wide and not space-only; no clean space-only state split exists). Germany without Bavaria keeps the DLR headquarters and the European Astronaut Centre in Cologne, the German Space Agency in Bonn, the module builders in Bremen, and Baden-Württemberg's engine test site. Austria adds the Space Research Institute in Graz (the only Austrian builder of flight instruments at scale; MMS, Rosetta and Solar Orbiter roles), Austromir 1991 and membership of the European Space Agency since 1987. **The 70/30 split is a judgment rounded from that jobs figure.** Sources: DLR site pages (Oberpfaffenhofen, Cologne), ESA/DLR on the Columbus Control Centre, ESO's Garching address, FFG and IWF Graz pages, the BDLI and Börsen-Zeitung figures. |
| **Item 4, China's four pieces and Taiwan** | **Manchuria declines like the Sinian Federation; Mongolia, East Turkestan, Tibet and Taiwan do not.** In each of its 15 cities Manchuria's share is multiplied by a draw from 0.55 to 0.65 (seed **2026110215**, fixed before any draw was seen; draws in file order: Amundsen Station 0.6372; Cape Adare 0.6329; Concordia 0.5778; Denison 0.6207; Dumont d'Urville 0.5878; Fort McMurdo 0.5969; Janbogo 0.5888; Scott 0.5589; Zukelli 0.6212; Casey 0.5509; Davis 0.5855; Mirny 0.5913; Relung Panen 0.6228; Shirayuki 0.5721; Sinheung 0.5504) and the freed points go in proportion to size to the rows at 4.5% or more outside the top tier (the same fallback as the Sinian rule). Totals in every city are unchanged. Tiers were relabeled by the largest-gap rule, which moved other rows in four cities as a side effect: Cape Adare and Scott (CSA, and Korea in Scott, from Primary to Significant), Denison (CSA and Japan from Primary to Significant; New England, Cascadia, New Zealand, Vietnam, the Philippines, Taiwan, Malaysia, the Midwest Republic, Thailand and Colorado from Significant to Notable), Mirny (Japan and Australia from Significant to Primary). |
| **Item 5, Troll's faction line** | **Parked.** Nothing written. The phrase "Competence Without Commentary" comes from the Background-Lore files, which are not canon; faction creation waits for the end of the ULM/CST/RWBEM (rules defined, lists left open), and Santa Luce's section says "none is sited here" until then. |
| **Files** | `Specs/` (16: 15 Manchuria cities and Kunlun), `Official_Population_Census.md` (Section A tier rows for those 16, the national table, Section E), `Upper_Earth_Immigration_Composition.md` (final-composition lines), the datasheets of the changed cities (89 tier cells in 21 files, 5 figure rows, the Zukelli and Davis cells by hand), Kunlun's citations remapped (41 numbers in 9 files), `Sinian_Federation_Split_Scratch_2026-11-01/` (`items25_*.py`, `final_tables_before_items25.json`, `15_Kunlun_Heritage_Rows_Draft_For_Approval.md` now applied), this log. |
| **Not decided** | The Demilitarized Zone; whether the 70/30 German split should be tuned; the downstream files that still quote old shares (`14_Downstream_Mentions.md`). |

## `DR-95` · ✅ **RELUNG PANEN'S OPEN ITEMS: THE EIGHT PROPOSALS ARE APPROVED, AND ROUND 2 OF RESEARCH IS ORDERED WHERE THE DATA IS THIN** *(2026-11-02)*

| | |
|---|---|
| **Developer, verbatim** | *"let's go with your proposals, and then do real research wherever the current data is thin"* (the proposals: `Cities/Research_Logs/Relung_Panen_Open_Items_Proposals_For_Approval_2026-11-02.md`). |
| **Recorded as** | **(1)** Cargo airport (international freight) on **Transcription Gulf's lake ice**; passenger airport (domestic) on the **Apfel Glacier blue-ice strip**. **(2)** The winter intake airport (isolated, air-only, onward flights to Mirny) on **Drygalski Island**, designed as weather-gated; the same island takes the summer supply landing. **(3)** The summer sea gateway is **a pair of ice-class ships**: a reception ship (immigration, customs, quarantine, holding) and a working ship (stores, fuel for the winter airport, helicopters); people go ashore by helicopter or by gangway onto fast ice. **(4)** **No conventional port at Relung Panen:** bulk goods leave and arrive by the road spur to Casey and through Casey's port; the under-shelf route stays as lore, not a working port. **(5)** Founding sequence: arrival by air onto the gulf; the road spur to Casey comes later; soil is made on site; Davis is the science partner and Casey the physical door; **no first-wave number is ruled.** **(6)** Power: a grid line along the road spur from Casey, with local generation as backup only. **(7)** Cold-chain logistics: **4% of the distinctive tier (16,886 workers on the current population)**, a judgment call. **(8)** Tiers for the 71 further inspiration candidates are proposed in the next 05:00–14:59 window. |
| **Research ordered** | Five units, brief `Research_Logs/Relung_Panen_Research_Round2_BRIEF_2026-11-02.md`: R1 power; R2 Drygalski and Mill Islands; R3 the oasis runways; R4 winter operations and the weather-gated intake; R5 the sea gateway, the haul to Casey and the cold chain. |
| **Not applied yet (held on purpose)** | The edits to `Infrastructure/Airports.md`, `Infrastructure/Ports.md`, the airport-map notes, the spec's airport, maritime and founding wording, and the 4% cold-chain re-run of `18`, `16` Half B and the Relung sheets. They wait for the round-2 research, so the diffs can be shown with the facts that confirm or change them. If the research contradicts a proposal (for example, if Drygalski Island proves unusable), that proposal comes back to the developer as an amendment, not as a silent change. |
| **Files** | This log; the proposals file; the round-2 brief and its five output files. |

## `DR-96` · ✅ **RELUNG PANEN'S ROUND-2 DECISIONS, CONTRAPUNTO'S LANGUAGE TIER, AND MAWSON'S RETIRED IDENTITY** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | On Contrapunto's language: *"Remember that the de-facto national language is Hawaiian, and later becomes Tepenian. But at the time of the signing of the Falkland Treaty, it's Hawaiian. And so, it would be Hawaiian with both Spanish and English as 'supporting-tier' languages."* The Relung Panen, cold-chain and Mawson rulings were given as selections from the written options in `Research_Logs/Relung_Panen_Round2_Findings_and_Amendments_For_Approval_2026-11-02.md` and `Research_Logs/Downstream_Culture_Edit_Sheet_For_Morning_2026-11-02.md` (the options named below). |
| **Recorded as** | **(1) Relung Panen, passenger airport:** on **Transcription Gulf** too (cargo and passenger both); the Apfel strip stays only as an unproven survey candidate. **(2) Winter-intake island:** rule the **properties only** (an ice-cap island on the Davis/Shackleton coast, isolated, reached only by air in winter, stocked by the summer ship); the island is named later; Drygalski and Mill are the two listed candidates with their data gaps. **(3) Port and haul scale:** canon-scale transport stands as fiction (the road to Casey and Casey's port carry what the economy needs), with **air for perishables** from the gulf; wording changes only, no new infrastructure ruling. **(4) Power:** **canon's model governs** (`Division_of_Industry/13`: all indoor food lit, a mature 10 kWh per kg, the 400 km² outdoor belt the only sunlit part), which puts Relung's export food at about 0.5 GW average; the plant is sized from that share; the route (Casey line or a local plant) stays open and follows the fission-first direction (`Tepenia_Nuclear_History_Proposal_2026-11-02.md` section 9, not itself a ruling). **(5) Cold chain:** **1% of the distinctive tier (4,221 workers)**, not 4% (16,886). **(6)** The founding-sequence wording and the pair-of-ships wording go in as proposed, with the corrected information-sharing reading of the IMO text and the processing function ruled invented, not copied. **(7) Contrapunto's languages:** **Hawaiian is the civic default** (the de facto national language at the Falkland Treaty, later Tepenian); **English and Spanish are its supporting-tier languages**. The earlier "English as civic default, from the USA's sole-Primary 21.65%" is superseded (the USA is split into successor regions since `DR-85`). **(8) Mawson:** the identity **"The Name That Outlasted the Founders" is retired**; it rested on Australia being buried behind China, which `DR-85` removed (Australia 9.38%, Sinian Federation 8.94%). Mawson's identity is left to its own pass. |
| **Applied 2026-11-03** | Contrapunto's culture, robot-culture and vision files (language, figures); the plain number swaps of the edit sheet in 12 culture, vision-note and Concordia-sheet files; Mawson's vision note; Casey's Phase 5 datasheet (the stale heritage flag resolved). |
| **Held, diffs for review** | The Relung edits (`Airports.md`, `Ports.md`, map notes, spec wording, the cold-chain re-run of `18`, `16` Half B, `09` and the Relung sheets); the Mawson retirement in its other files; drafts for Temirötkel's and Mirny's culture files; the Casey and recipient recompute. All in `Cities/Research_Logs/` with 2026-11-03 file names. |
| **Files** | This log; `Research_Logs/Relung_Panen_Round2_Findings_and_Amendments_For_Approval_2026-11-02.md`; `Research_Logs/Downstream_Culture_Edit_Sheet_For_Morning_2026-11-02.md`. |

## `DR-97` · ✅ **THE ROBOT-KEYED REQUIREMENT JOINS THE DIVISION OF INDUSTRY MODEL IN `16`; ABOWASA IS RECOUNTED; THE LEFTOVERS ARE CLEARED** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | *"go with your recommendations, do them all. For the robot term, the omission was probably an accident. Include the robot maintenance sector"* (answering the four open items listed after `DR-96` was applied: Abowasa's held section, the robot term, the Temirötkel and Mirny leftovers, Casey's downstream lines). |
| **Recorded as** | **(1)** The robot-keyed requirement (B3 robot maintenance, 12.5 per 1,000 robots, and B4 robot sustenance, 3.25 per 1,000, as defined in `09` section 3.6) is **part of `16`'s formula**; its absence was an accident. Both B3 and B4 are in, matching `09`'s complete model. **Developer confirmation, same day: *"that's right, robot maintenance and robot sustenance are both right"*.** **(2)** Abowasa's `16` section is **recounted** on the current workforce (351,435); the "held at current value" status ends. **(3)** Temirötkél's and Mirny's remaining founder and cross-city passages are fixed. **(4)** Casey's (and the other recipients') downstream quotations of changed figures are updated. |
| **Files** | `Division_of_Industry/16`, `09`, `18`; `Research_Logs/Robot_Term_Added_To_16_Before_After_2026-11-03.md`; `Research_Logs/Temirotkel_Mirny_Leftovers_Applied_2026-11-03.md`. |

## `DR-98` · ✅ **AMUNDSEN STATION'S PEOPLE ARE A COMPOSITE OF ALL OF TEPENIA** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | *"Amundsen Station would actually be more of a composite of all of Tepenia, since there are people living & working there for periodic stays coming from all over the country"* (said of the station's composition; the choices below were selections from the written options in `Research_Logs/Amundsen_Station_Review_Pack_2026-11-03.md`). |
| **Recorded as** | **(1)** The station's composition is the **national composite**, taken from the National Census Section B totals (the only truly national basis; the cities' weighted sums gave the same language blocs). **(2)** The spec prints **all 83 nations**. **(3)** Robots are apportioned in the **same proportions as the humans** (no robot-side translation invented). **(4)** Tiers by the spec's own rule: **Primary** = Korea, Sinian Federation, Japan, Australia, CSA, United Kingdom (break after the UK, 5.02% | Indonesia 4.26%); **Significant** ends at New England 2.52% | Austro-Bavaria 1.50% (the table's largest gap). **(5)** The "skeleton crew" and "never primarily a population center" wording is replaced by the ruled town wording (minimal diffs). **(6)** The population does not change (6,857 Census I; 4,891 Census II). **(7)** The 34 proposed inspiration picks are accepted as a draft at the suggested tiers (5 PRIMARY, 15 SECONDARY, 14 SUPPORTING); they are NOT in `Inspirational-Influences.md` yet, and the Byrd–Amundsen pair check runs first. |
| **Not decided** | The supporting-tier language for the station (left open); the town design itself; the pair check with Byrd. |
| **Files** | This log; `Research_Logs/Amundsen_Station_Review_Pack_2026-11-03.md`; `Research_Logs/Amundsen_Station_Composite_Language_Blocs_2026-11-03.md`; the spec and the census (edits logged in `Research_Logs/Amundsen_Station_Spec_Composite_Applied_2026-11-03.md`). |

## `DR-99` · ✅ **MIRNY: IDELSK-URALIA IS ALSO AN EXILE GROUP; THE "(FOUNDING WAVE)" TAG IS NARROWED; THE REGISTER'S NAMES MAP ONE-TO-ONE** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | Given as selections from the written options of the Phase 2 composition piece (`Amendment_Rederivation_P2c_Composition_2026-11-03.md`, questions AQ-17, AQ-19, AQ-18): *"Also an exile group"* · *"Narrow it to the Register's meaning"* · *"Yes, one-to-one"*. |
| **Recorded as** | **(1)** Idelsk-Uralia, the establishing country, **also sent people**: it is an exile group at Mirny as well as the founder. The founding share to carry is **23.24 %** (22 of 100 by the retired weights); founders remain a minority. This settles `DR-46`'s open "confirm if wrong". **(2)** The census tag "(founding wave)" means the establishing country named in the Register, not people who arrived in a wave. **(3)** The Register's founder names map one-to-one onto the table's rows: Russia = Russia (core state), China = Sinian Federation, Australia = Australia. |
| **Applied** | 2026-11-03 (night), at the developer's word: the Founding Register's Mirny row lists Idelsk-Uralia as an exile group (`Founding_Register.md` L57); census L33 says the "(founding wave)" tag means the Register's founder; the relationship database's Mirny line lists Idelsk-Uralia among the exile groups. |
| **Files** | `Amendment_Rederivation_P2c_Composition_2026-11-03.md` section 9; this log. |

## `DR-100` · ✅ **THE LANGUAGE RULE: HAWAIIAN IS DOMINANT; A CITY'S SUPPORTING TIER IS EVERY GROUP WITHIN 12 POINTS OF ITS LARGEST** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | *"A plurality counts."* (answering whether the second-language slot needs a majority; recorded in the tracker, `Research_Logs/TEPENIA_Research_Tracker_and_Handoff.md` L353 and L355). The cutoff, the set rule and Mawson's choice were given in conversation the same evening; **the developer's exact words for them are not captured in any file**, so they are recorded as stated in `Research_Logs/Language_Sets_By_City_Reference_2026-11-03.md` (L75–L77) and the handoff section 3. |
| **Recorded as** | **(1)** Hawaiian (later Tepenian) is the dominant language everywhere (`DR-96` records it for Contrapunto; this makes it general). **(2)** A **supporting tier** is a language that is not dominant but widely enough understood that business, social talk and general dealings can be done in it and people can be assumed to follow (the developer's examples: German in Hungary, Russian in Lithuania, Spanish in Brazil, Norwegian in Denmark). **(3)** A city's supporting tier is **every language group within 12 percentage points of its largest group** (mid-points of the ranges; nations sharing a language are summed); the set can have several members. **(4)** **Mawson is a special case:** its set is **English, Mandarin, Indonesian and Japanese** (option A); Contrapunto's English and Spanish is the developer's own ruling (`DR-96`). **(5)** The shares are national-origin shares, not speaker counts, and the mapping of nations to languages is recalled knowledge, not verified (`Research_Logs/Language_Blocs_By_City_2026-11-03.md`). |
| **Not applied yet** | Most culture files (Mirny, Temirötkel, Mawson and Santa Luce still say "second slot open"), Casey's held Step −1, and how the rule enters a finished pass. The language row is in the Step 0 datasheet of 34 cities. |
| **Files** | `Research_Logs/Language_Sets_By_City_Reference_2026-11-03.md`, `Language_Blocs_By_City_2026-11-03.md`, `Amundsen_Station_Composite_Language_Blocs_2026-11-03.md`; the datasheets' Step 0 language rows; this log. |

## `DR-101` · ✅ **THE OCTOBER 30 WALK-THROUGH OF THE FINISHED CITIES: PASS FILES ARE NEVER EDITED; THE NOTES CARRY THE CHANGES** *(2026-10-30; filed 2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | *"yup, all as recommended"* (and, for Shirayuki, Sinheung and Zhongshan, *"all as recommended"*), given at the manual-input-audit walk-through of Davis, Shirayuki, Sinheung and both Zhongshan folders. The recommendations are in `Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md` and `FIX_LEDGER.md`. |
| **Recorded as** | **(1)** A finished pass's files are not edited; changes in its sources are recorded in its amendment note. **(2)** Davis: the sheets keep the figures the pass used, labeled "as recorded at the pass", with the current figure beside them (`DV-011`); the conclusions written inside the sheets are kept as a record and must be stripped before the sheets are reused for a new run (`DV-020`); Davis's own ruling (mandate 28.2%, free 31.1%, Option B) governs over the first-pass split in `16` Half B (`DV-S01`). **(3)** Zhongshan: the Extent-file rows are left in place (`ZSO-S01`) and `16` section 18 governs over the Half B row (`ZSO-S02`). **(4)** Shirayuki and Sinheung: the source corrections and left-in-place items in `SRY-S01` to `SRY-S03` and `SNH-S01` to `SNH-S04`. **(5)** The finished cities are to be re-analyzed later, and their missing Pre-Trips and datasheets created first (tracker and Weekly To-Do; the developer's exact words are not in any file). |
| **Files** | The five `Amendment_Notes_2026-10-30_Manual_Input_Audit.md` files (rewritten 2026-11-03 under `DR-102`); `Manual_Input_Audit_2026-10-29/Walkthrough_Decisions.md`, `FIX_LEDGER.md`; this log. |

## `DR-102` · ✅ **AMENDMENT NOTES STATE WHAT IS TRUE NOW, NOT WHAT THE TEXT USED TO SAY** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | *"don't write down what it used to say, just write what it is"* (confirming the rewrite with: *"sure, do that"*). |
| **Recorded as** | **(1)** An amendment note points to the place in a pass where the text does not match the sources (file and line, with a neutral description of the topic) and states the **current fact with its source address**. It does not record earlier values, earlier labels or the history of a change. **(2)** Standing developer decisions in a note are written as present-tense rules with their dated verbatim quotation. **(3)** Entry IDs are kept stable, because other files cite them. **(4)** The history stays in git and in the drift reviews (`Research_Logs/Drift_Review_*_2026-11-03.md`). **(5)** This applies to amendment notes; the pass files themselves are still never edited (`DR-101`). **(6)** Applied to the notes of Davis, Shirayuki, Sinheung and both Zhongshan folders on 2026-11-03. Mirny's amendment files are tied to the held amendment pieces and were not rewritten. |
| **Files** | The five notes above; `Research_Logs/Drift_Review_SUMMARY_Finished_Passes_2026-11-03.md`; this log. |

## `DR-103` · ✅ **THE FIVE COUNT DECISIONS: DAVIS'S SPLIT, SINHEUNG'S MANDATE, DAVIS'S RETENTION, THE EXTENT TABLE, DAVIS'S POLAR-NIGHT DAYS** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: *"The rule's result today: 27.6% / 30.5%"* · *"Section 17, the city's own determination"* · *"Change '~45%' to '~38%'"* · *"Yes, refresh every row now"*; and on the culture file: *"If the number of days for polar night is just a plain numerical value, then we can do it now."* The counts behind them come from `Research_Logs/Unanimous_Count_Audit_2026-11-03.md` (36 independent counters, all unanimous). |
| **Recorded as** | **(1) Davis's split** is the result of the Option B rule (agriculture 35% plus half of technical/scientific 12.5%, of the distinctive tier = 47.5%) on the current population: **27.6% mandated, 30.5% free** (252,606 and 279,197 workers of 915,098). The percentages quoted in the ruling of 2026-09-16 (28.2% and 31.1%) are the same rule's result on the earlier workforce. Applied in `16` (section 19 text, register row 14) and the Davis datasheets. **(2) Sinheung** is `16` section 17, its own determination: **41.8% baseline, 27.6% mandated (fabrication plus the Institute's half of education/other), 30.5% free**; the first-pass Half B row (fabrication only, 26.2% / 32.0%) is not cited as Sinheung's. **(3) Davis spec L109** states about **38%** retention (28 ÷ 72.8 = 38.46%). **(4) The extent table** (`Extent_and_Density_Per_City.md` rows L605–L629) is refreshed, replacing the decision of 2026-10-30 to leave those rows as a dated record (`DR-101` item 3 and the Extent entries in the finished cities' notes) to today's Census I for all 25 rows, with areas at 10,000 and 7,000 per km², the totals line, the Tri-Cities sum and Davis's density (2,952 per km² on 410 km²). **(5) Davis's culture file L53** states about **37 days of polar night and 54 days of midnight sun** (counted at 68°35′S). |
| **Not applied** | Whether Davis is an ice-free oasis (the spec, L107) or a katabatic margin (`Precipitation_Falls_vs_Lands.md` L163) still disagrees between those two files; the spec's 28 mm is not changed. The Sinheung Half B row (`16` L257) is left in place. |
| **Files** | `Division_of_Industry/16`; `Specs/Mirny subnet/Davis.md`; `Local_Cultures/Mirny_Subnet/Davis.md`; `Universal_Location_Methodology/Extent_and_Density_Per_City.md`; the Davis datasheets (`Step_1_and_2`, `Phase_4`, `Phase_7`); the Davis and Sinheung amendment notes; this log. |

## `DR-104` · ✅ **DAVIS: THE BAR ON COMPARING NATIONS STAYS; ALL 45 ROWS ARE ORIGINS; THE PASS PLAN; THE CLIMATE CLASS STAYS OPEN** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: *"Keep the bar, re-ground it"* · *"Yes, all 45 are origins; reason by headcount, no cutoff"* · *"Note now; test each item; re-derive only what flips"* · *"Leave it open for now"*. |
| **Recorded as** | **(1)** `DR-12` stands for Davis on its first ground: per-nation figures are weights for deriving a location (headcounts in the world), and no finding rests on a gap between two nations of the same tier; the "randomized for realism" ground now applies only to the Sinian Federation and Manchuria rows. **(2)** All 45 rows of Davis's composition are origins; Phase 2 reasons by headcount, with no cutoff. **(3)** Davis's pass is carried by its amendment note; in a morning window one reader per item in the note's section F checks whether the conclusion changes; only items that change are re-derived; the language rule enters through the note. **(4)** Whether Davis is an ice-free oasis (spec L107) or a katabatic margin (`Precipitation_Falls_vs_Lands.md` L163) stays open; the numbers in use are 28 mm staying and 38%. |
| **Not decided** | Davis's symbol pair (blank until Davis's Phase 10, by `DR-8`/`DR-8a`) and the character draft sited in Davis (its README cites the earlier composition) were put to the developer as recommendations and not answered. |
| **Files** | `City_Development_Passes/Mirny_Subnet/Davis/Amendment_Notes_2026-10-30_Manual_Input_Audit.md` (DV-S03 to DV-S05); this log. |

## `DR-105` · ✅ **THE NIGHT OF 2026-11-03: CASEY'S STEP −1 ANSWERS, THE HELD RESULTS ACCEPTED, MIRNY'S EDITS AND PIECES, THE FINISHED CITIES' SMALL QUESTIONS, ESPERANZA'S EXTENT** *(2026-11-03)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options, 2026-11-03 night: Casey: *"Yes: exclude it, and DR-10 applies to every city"* · *"Line 7 governs: Hwy 2 begins at Casey"* · *"Accept it, and fix the tool first"* · *"Yes, at reduced standing"*. Mirny and the held results: *"Yes, make all three now"* · *"Accept all three and lift the hold"* · *"Yes, add both to Mirny's list"*. Finished cities: *"Answer the small questions now"*, then *"Divide by Census I share, labeled as arithmetic"* · *"The site: Shirayuki is rock-founded"* · *"Separate origins, as with every row"* · *"Korea, Japan and the Sinian Federation: 47.85%"* · *"As arithmetic of the census"* · *"Yes, Zhongshan is a partner"* · *"Yes, correct both in place"* · *"Yes: a re-derivation uses the rulings as they stand"* · *"Opus is canonical; Sonnet stays as a trial"* · *"Same plan as Davis, scheduled after the new runs"*. Davis: *"Yes, blank until Davis's Phase 10"* · *"Yes, update just those two figures/phrases"*. Esperanza: *"Hope Bay head plus the Tabarin ice; no speed ceiling, record each part's speed"* · *"A second site for part of the population"*. |
| **Recorded as** | **(1) Casey's Step −1:** the Splinters entry (spec L203) is excluded at every step and `DR-10` applies to every city's spec (`DR-10a` settled); spec L7 governs (Hwy 2 begins at Casey); Round 2 stands and the verifier is fixed (`CONTINUATION_STOP` ends a field at `EXEMPT:`; re-run UNANIMOUS); Casey's three picks (Flagstaff, Memphis, Reno) count as its G7 designation at reduced standing; Casey's supporting tier is English alone (`DR-100`). **(2) The hold on three results** (Casey's Step −1, Mirny's composition piece P2c, Mirny's Phase 8 piece) is lifted; this waives the hours rule for these finished results only, not for any future run. **(3) Mirny:** the three source edits of `DR-99` are applied; two pieces are added to Mirny's remaining list (the Idelsk-Uralia exile-group ruling in Phases 5, 6, 7, 9 and 10; the robot-keyed requirement against Phase 7). **(4) Finished cities:** the Larsemann oasis rock (about 40 km² for the three cities) is divided by Census I share, stated as arithmetic; Shirayuki is rock-founded (the site sets the difficulty coefficient); the Russian-named rows are separate origins in every city; Sinheung's East Asian cluster is Korea, Japan and the Sinian Federation (47.85%); Zhongshan's retention rates are arithmetic of the census; Zhongshan is a partner in the joint agricultural research project (`DR-72`, `DR-75`); Zhongshan's spec L165 and L180 are corrected; a re-derivation of Sinheung uses `DR-24` to `DR-26`; **Zhongshan_Opus is canonical** and Zhongshan_Sonnet stays as a trial; Shirayuki, Sinheung and Zhongshan follow Davis's plan (`DR-104`), scheduled after the new runs. **(5) Davis:** the symbol pair stays blank until Davis's Phase 10 (`DR-8`, `DR-8a`); the two quotations in the README of the character sited at Davis (STP-06) are brought to today's facts. **(6) Esperanza:** the extent is Hope Bay's head plus the Tabarin ice (428 km² of grounded ice), with no speed ceiling; each part's speed and thickness are recorded as facts of the place (`Research_Logs/Esperanza_Extent_Research_2026-11-03.md`); **the Ulu Peninsula is a second site for part of the population.** |
| **Noted, not a new ruling** | `DR-4` already makes Census I the governing figure for a city's band, so Shirayuki (1,112,600) and Sinheung (1,014,533) are Band 5. |
| **Not decided** | How many of Esperanza's 1,200,000 live at the Ulu Peninsula, and the crossing of Prince Gustav Channel; Davis's climate class (`DR-104`). |
| **Files** | Casey: `00.1_Step_MINUS-1_Input_Contract.md` (§5, §10A), `00.1b_T8_Rounds_Step_MINUS-1.md`; `Tools/triple_read_verify.py`; Mirny: `Founding_Register.md` L57, `Official_Population_Census.md` L33, `City_Relationship_Database.md`, the P2c and P08 pieces; `Specs/Mirny subnet/Zhongshan.md`; the character README; `Extent_and_Density_Per_City.md`; the amendment notes; this log. |

> 📎 **Derivation Mechanisms (line added 2026-10-29, path corrected 2026-11-26; nothing was moved).** This is a **tracking or results file: it belongs in this repo.** A snapshot copy taken 2026-10-29 sits in the universe-wide methods repo `DerivationMechanisms` at `/home/kuroskalacs/Documents/Doll-Fi/media/Reference/DerivationMechanisms/Environment/ULM [Universal Location Methodology]/DEVELOPER_RULINGS_LOG.md`; that snapshot is not kept current and is to be cleaned out later. **If you arrived here from a line reference: the pointer sits at the very END on purpose, because inserting it mid-file would have shifted every cited line.**

## `DR-106` · ✅ **THE FINISHED CITIES ARE REVIEWED FIRST, BEFORE THE NEW RUNS; CONCORDIA IS LATER** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | *"Alrighty, very well then. So, in that case, add those cities to the tracker list and we'll go through them first. The exception to this is Concordia, because that gets done later."* (answering the assistant's account that every finished pass needs review against its changed data: Davis, Sinheung, Shirayuki, Zhongshan, and Concordia's districts). |
| **Recorded as** | **(1)** Davis, Sinheung, Shirayuki and Zhongshan (Opus) are reviewed **before** the new runs; this moves the "after the new runs" timing of `DR-105` ("Same plan as Davis, scheduled after the new runs"). **(2)** Concordia's 13 districts are reviewed later, by the district method. **(3)** The plan for each is `DR-104` item 3 (one reader per item in the amendment note; re-derive only what flips). **(4)** The order Davis, Sinheung, Shirayuki, Zhongshan is the assistant's proposal from the 2026-11-03 drift review; the developer did not state an order. |
| **Not decided** | The order; whether the Zhongshan Sonnet trial is reviewed at all; the date of the first review. |
| **Files** | `MASTER_Process_Tracker.md` (`📍 RESUME HERE`, first block); `Dev-Road-Map/Weekly_To-Do_-_Current.md` (section "Finished cities"); this log. |

## `DR-107` · ✅ **THE MIRNY REPASS: EXTEND IT TO THE UNCOVERED FILES; DEPENDENT WORK RUNS IN ORDER; THE RE-RUN TIMING** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Early files: *"Yes, extend it (Recommended)"*. Parallel running: *"If there's anything that needs the results from a previous thing in order to run, don't run the next thing until the previous thing is confirmed. So if `[B]` requires `[A]` to be able to run and `[A]` is not complete, then finish `[A]` first and then start doing `[B]`."* Re-run timing: *"Live-source checks now, the rest once (Recommended)"*. Asked back about "complete": *"Is daily life part of the ULM, or is it part of a separate process?"* |
| **Recorded as** | **(1)** The Mirny repass is extended to the files no piece covered (Steps -1 to 3, Phase 3, the wind lines of Phases 4 and 5): run after the other open decisions are answered, finished before the readiness check is re-run. **(2) Standing process rule, all runs:** a piece that needs the result of another piece does not start until that result is complete and confirmed. **(3)** Checks that read live sources (population arithmetic, source and anchor sweep, relation check, list and band checks, the name scan of new prose) may run now as separate labeled blocks; every other re-run (QA gates, line-reference sweep, readiness check) happens once, after the corrections are applied on the developer's word. |
| **Not decided** | Whether the parallel-run pieces (Phase 10 through Step 10) are redone or folded in order; what "complete" means for the everyday life ("the lived middle"): the developer's question was whether daily life belongs to the ULM or to a separate process; what "the cold half of Step 10 item 10" meant. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-100, DEC-101, DEC-060, DEC-102, DEC-121, DEC-120); `City_Development_Passes/Mirny_Subnet/Mirny/REPASS_QUEUE_AND_PROGRESS.md`; this log. |

## `DR-108` · ✅ **MIRNY: THE LIVED MIDDLE GOES TO THE CST; IDELSK-URALIA'S PEOPLE ARE A STOCK INSIDE THE FOUNDING GROUPS; THE FRAME WORDING; THE THREE SPEC LINES** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Daily life: *"Hand it to the CST"* (after asking *"Is daily life part of the ULM, or is it part of a separate process?"* and being told that by the stage order of 2026-11-03 food, music and everyday life are built at the CST, while the ULM's closing test still asks for a lived life). Idelsk-Uralia: *"One stock inside the founding groups (Recommended)"*. Frame wording: *"Yes, use that wording (Recommended)"*. Spec lines: *"Yes, correct the three lines (Recommended)"*. |
| **Recorded as** | **(1)** The Mirny ULM pass may close with the everyday-life texture ("the lived middle") explicitly handed to the CST; the record says "deferred to the CST", never "done". **(2)** Idelsk-Uralia's people at Mirny are written as one stock inside the four founding exile groups, with no population of their own in Phase 9. **(3)** The Frame's "founded" sentence is held, as a working wording in the amendment layer, as: "an Idelsk-Uralia-founded Tepenian city, settled by exiles from Idelsk-Uralia, Russia, Australia and the Sinian Federation (China), a minority (23.24 %) of a long-run composition of 36 stocks with no majority. People: Tepenian. Local culture: its own."; the Frame file is not edited. **(4)** The Mirny spec's lines L174, L251 and L252 are corrected to follow the Founding Register, in a 05:00-14:59 window, each change shown to the developer before it is applied. |
| **Not decided** | Whether the held Planet still blocks calling the ULM complete (DEC-120 (b)); the order of the corrections; the other open decisions. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-005, DEC-006, DEC-008, DEC-120); this log. |

## `DR-109` · ✅ **MIRNY: THE ZODIAC REWORDING, THE FLAT ROBOT TERM, THE TWO TIER NAMES** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Zodiac wording: *"Reword as proposed (Recommended)"*. Robot term: *"Yes, leave it as ruled (Recommended)"*. "Freedom margin": *"Two separate names (Recommended)"*. On the language tier he asked back instead of answering: *"Are you sure that Mirny's support to your language is English? With all of the various post-war countries resulting from Russia, it should be Russian."* |
| **Recorded as** | **(1)** The three Phase 9 person-shaped additions (Aries, Virgo, Capricorn) are reworded as proposed, without "keeper", as a proposal in the amendment layer. **(2)** The robot term in `16` stays flat (no site factor); the asymmetry is recorded. **(3)** Two names: "the free tier (the character budget)" for 34.7 % and "the distinctive tier" for 57.8 % of Mirny's workforce units. |
| **Not decided** | Mirny's supporting tier (DEC-011): the developer proposed Russian; the arithmetic of `Language_Blocs_By_City_2026-11-03.md` gives Russian 4.29 to 9.73 % against English 25.23 to 34.38 %. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-009, DEC-010, DEC-011, DEC-012); this log. |

## `DR-110` · ✅ **MIRNY WILL GET A NEW NAME (THE DEFERRED RENAME IS CONFIRMED); NO NAME CHOSEN, NO SWEEP** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | *"If all of this is the case then that means that Mirny actually will need to get a new name as well, similarly to the way that several of the other cities have."* (after the speaker calculation for Mirny's languages: `Research_Logs/Mirny_Language_Speakers_2026-11-04/06_Result_Speaker_Shares_Mirny.md`) |
| **Recorded as** | **(1)** Mirny will get a new name. This confirms the rename that was deferred on 2026-10-03 ("eventually") and listed in `DR-84`. **(2)** The stated basis is the language and composition result: Russian is 9.4 % of Mirny's people by actual speakers (4.3 to 9.7 % by national origin) against English at 32.8 %. **(3)** By `DR-84` the ULM, CST and RWBEM runs and the amendment layer continue under "Mirny"; the pass files are never edited; the six held files are swept once, after the Mirny pass, with the other renames (`feedback_rename_one_sweep_after_all_names`). |
| **Not decided** | The new name, and what it is built from (the principle recorded so far is a name in line with the city's founders, who are Idelsk-Uralia per the Register, a Russian-speaking successor state, while the exile groups are Idelsk-Uralia, Russia (core state), Australia and the Sinian Federation); whether "Mirny" survives as the name of a district, harbor or the original station (as "Vostok" does at Ariun Nuur); when the naming happens. |
| **Files** | `Research_Logs/Mirny_Language_Speakers_2026-11-04/`; this log; memory `project_city_rename_batch2`. |

## `DR-111` · ✅ **MIRNY: THE SUPPORTING TIER IS ENGLISH AND RUSSIAN BY RULING; THE WEATHER ORGANIZATION AS A CANDIDATE ROLE; THE TEACHER AND THE BUILDERS STAY OPEN** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Supporting tier: *"English and Russian, as a special ruling"* (after the speaker calculation). Weather organization: *"A candidate role, no place (Recommended)"*. Who teaches: *"Leave it open for now (Recommended)"*. Who built the ring, core and relay hardware: *"Leave it unstated (Recommended)"*. |
| **Recorded as** | **(1)** Mirny's supporting tier is **English and Russian**, set by the developer as a Mirny special case (as the language ruling did for Mawson and for Contrapunto), not by the 12-point rule, which by actual speakers gives English alone. Hawaiian (later Tepenian) remains dominant. **(2)** The curating organization of the weather protocol may be cataloged as a candidate role described by function only, with no place cataloged. **(3)** "A teacher of the wind" stays a candidate role conditional on whether everyone teaches; the ring, core and relay hardware stay "of unstated making". |
| **Not decided** | The wording of Mirny's language rows in the pieces already written on "English alone" (to be carried as a docket note); whether the new name affects any of this. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-011, DEC-013, DEC-014, DEC-016); this log. `Research_Logs/Mirny_Language_Speakers_2026-11-04/06_Result_Speaker_Shares_Mirny.md`. |

## `DR-112` · ✅ **MIRNY: THE CULTURE-FILE DOCKET IS HELD EXCEPT THE FACTUAL ROWS; THE DIFFERENTIATION ROW IS ADOPTED AS A PROPOSAL; WHO GOES OUT STAYS OPEN** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Culture file: *"Hold most, apply the factual ones (Recommended)"*. Differentiation row: *"Adopt it, ten sections, repeat the axis (Recommended)"*. Who goes out: *"Answer later (Recommended)"*. On the strongest finding he did not choose an option: *"let's sort this out in greater detail"*. |
| **Recorded as** | **(1)** The 39 culture-file corrections are held for the post-ULM rewrite except the high-confidence factual rows; nothing applied. **(2)** The corrected differentiation row (ten sections, Catalog line held, the Order cell repeats the shared axis) is adopted as a proposal; the shared table is written only on the developer's word. **(3)** Who decides who goes out is deferred. |
| **Not decided** | The restated strongest finding (to be worked through in detail with the developer); where the culture file states the wind account; the date any correction is applied. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-021, DEC-040, DEC-042); this log. |

## `DR-113` · ✅ **MIRNY'S STRONGEST FINDING IS BUILT AROUND THE KNOWLEDGE THE FIRST GENERATION MADE** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Core idea: *"The knowledge the first generation made"*. "Assigned": *"Keep it out of the core (Recommended)"*. "Warnings go dark": *"A conditional add-on outside the core (Recommended)"*. Rite after a loss: *"Leave it as an empty slot (Recommended)"*. (After first answering *"let's sort this out in greater detail"*.) |
| **Recorded as** | **(1)** Mirny's strongest finding is built around the knowledge the first generation made and everyone after them is taught (public, curated by an organization of both bodies); the relay duty and the warnings' route are consequences, not part of the core. This changes the core wording proposed in the Step 5 piece (A5-1), which joined both; the Step 5, 6, 7 and 8 pieces cite the joined form and need an addendum (a docket note, not an edit). **(2)** "Assigned" stays out of the core (kept in the Composition layer, tagged as resting on the unratified treaty draft). **(3)** "The warnings go dark exactly when they are needed" is a conditional add-on outside the core. **(4)** The absence of a rite or marker after a storm loss is an empty slot: "none sited here", never "none possible here"; rites come after the CST. |
| **Not decided** | The exact new wording of the core (to be drafted for the developer's approval); whether the treaty draft is ratified. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-020); this log. |

## `DR-114` · ✅ **MIRNY: THE RUSSIAN TIE STAYS UNMAPPED; TWO PANEL REFUSALS STAY OPEN; SYMBOLS DEPEND ON THE LOCATION ITSELF** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Second relay path: *"need to figure that out later"*. Compulsion refusals: *"haven't figured that out yet"*. Symbol status: *"The symbols depend on the location itself, not on other locations."* Russian tie: *"Leave it unmapped (Recommended)"*. |
| **Recorded as** | **(1)** The tie to "Mirny's own Russian-descended community" stays unmapped and unplaced. **(2)** Whether Mirny's people knowingly do not ask for a second relay path, and whether the refusals of a compulsion rule are "unmet" or "declined", are not decided; both stay recorded as "declined", provisional. **(3)** Clarification on symbols: they depend on the location itself, not on other locations (read as: determined after that location's own synthesis; the earlier stage-order wording "after the locations get synthesized" does not mean after all cities). |
| **Not decided** | The symbol status wording (DEC-015) and what "synthesized" means for Mirny (its ULM, CST and RWBEM, or one of them); the two panel questions. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-080, DEC-081, DEC-007, DEC-015); this log. |

## `DR-115` · ✅ **MIRNY: SYMBOLS ARE DETERMINED WITHIN MIRNY'S OWN ULM; THE HELD PLANET BLOCKS 'COMPLETE'; A FRESH PANEL LATER; THE SHARED AXIS IS HIS CHOICE** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Symbol timing: *"After Mirny's ULM only; correct the status"*. Shared axis: *"Yes, your deliberate choice (Recommended)"*. Fresh panel: *"Yes, later (Recommended)"*. Held Planet: *"It still blocks"*. |
| **Recorded as** | **(1)** Mirny's symbols (the Element, the Planet and the rest) are determined within Mirny's own ULM, not after other cities and not after its CST and RWBEM; the status lines in Phase 10 and Step 5 are corrected, as a proposal, to "Element Air accepted; Planet held, Saturn provisional". **(2)** The held Planet blocks calling Mirny's ULM pass complete: the Planet is to be decided inside the ULM (by the symbol rules, `DR-8`/`DR-8a`, at Phase 10 and its Step 5 backstop). **(3)** A fresh Review Panel is run once the amendments are applied. **(4)** Mirny's Meaning and Order layers share one axis by the developer's deliberate choice, set outside the author-habit test. This refines the earlier stage-order wording ("the symbols get determined after the locations get synthesized"): it does not mean after all cities. |
| **Not decided** | When and how the Planet is decided (it needs Phase 10's symbol work); the Observance timing axis (recommended: keep). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-015, DEC-041, DEC-082, DEC-120); this log. Carried into the queue as a ULM step for Mirny. |

## `DR-116` · ✅ **STEP 10 ITEM 10 IS LIVE; THE RECORD UPDATES GET A POINTER LINE; THE LOVER CHECK RUNS WITH THE FRESH PANEL; THE LESSONS GO INTO THE RULES** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Cold half of item 10: *"Treat all of item 10 as live (Recommended)"*. Record updates: *"Separate file plus a pointer line (Recommended)"*. Lover check: *"Owed, done with the fresh panel (Recommended)"*. Lessons into rules: *"Put them into the rules now"*. |
| **Recorded as** | **(1)** All of Step 10 item 10 is treated as live. **(2)** The Step 9/9.5 updates live in the separate piece file plus one pointer line at the end of each old file (applied only when the dockets are applied; it is a pass-file edit, so `DR-101` is to be reconciled then). **(3)** The Lover-faculty late check runs with the fresh Review Panel. **(4)** The proposed lessons from the Mirny runs (Step 10's R-183, the Steps 9/9.5 piece's proposed observation entries, the tool-behavior lessons) are written into the methodology rules; the draft is shown to the developer before the runbook is edited. |
| **Not decided** | Which lessons exactly, and their rule text (draft to be shown); the date the pointer lines are applied. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-121, DEC-103, DEC-104, DEC-122); this log. |

## `DR-117` · ✅ **'CONFIRMED' MEANS WRITTEN TO FILE; A SAME-READER FIELD REPAIR IS ALLOWED; AMENDMENT-LAYER RULES GET A SEPARATE FILE; EDITS AND CONFIRMATIONS RUN AT ANY HOUR** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | *"1.) if it's \"confirmed\", then it gets written to file"* · *"2.) sure"* · *"3.) a separate file, definitely"* · *"4.) Any sort of edits and confirmations can run at any time. The idea behind this is that during the day, I just get you to work automatically starting from 5 a.m. and go through every step and every phase individually on your own. Then, at the end of the day, then we'll go through the results together. And you get whatever, if there's anything that you need my confirmation and or decision with, then we'll go through those together."* |
| **Recorded as** | **(1)** In the dependency rule (`DR-107`), a prior unit is "confirmed" when its result is written to file; the next unit then may start. **(2)** A reader may repair a single failed PROOF field in its own output (re-check, correct that field only, log it), as happened in several pieces; this resolves the open question of M-260. **(3)** The amendment-layer rules (M-302, M-303, OBS-4, OBS-5, OBS-13 and the like) go in a separate file beside the runbook, not in a new runbook section. **(4)** Edits to the rule files, and confirmation or decision sessions with the developer, may happen at any hour. The hours law stays on the worldbuilding derivation itself (a step, phase or gate of the ULM, CST or RWBEM): 05:00–14:59, run by the assistant on its own, each step and phase individually; at the end of the day the results are reviewed together, and anything needing the developer's confirmation or decision is taken together then. |
| **Not decided** | Row-by-row approval of the 45 rows needing rule text. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-122); this log. |

## `DR-118` · ✅ **THE LESSONS ARE WRITTEN INTO THE RULES (43 ROWS); THE AMENDMENT-LAYER RULES HAVE THEIR OWN FILE** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Approval: *"Approve all except the low-confidence ones"*. Apply: *"Apply as previewed"*. Location in the new file's tags: *"Strip Mirny from the tags"*. |
| **Recorded as** | **(1)** 43 rows of the draft (`Research_Logs/Lessons_Into_Rules_Draft_2026-11-04.md`) are applied, as previewed in `Research_Logs/Lessons_Into_Rules_Edits_Preview_2026-11-04.md`: M-281, OBS-4 (struck) and OBS-14 (not for the rules) are not. Eight files edited (`T8_Standing_Brief_Lines.md`, `PRE-TRIP_INSPECTION_RECIPE_TRIAL.md`, `03_The_Phase_Spine.md`, `04_QA_Gates_and_Differentiation.md`, the differentiation quick reference, `Mechanical_Extraction_Field_Guide.md`, `00_RUNBOOK.md`, the observations log). **(2)** New file `Universal_Location_Methodology/Amendment_Layer_Rules.md` holds the amendment-layer rules (four rules); the runbook has a one-line pointer; its tags name no location. **(3)** Observation entries M-305 to M-319 appended, including one recording this change. **(4)** The same-reader repair covers a single failed PROOF field and, one field at a time, several (the preview's reading; narrowed on request). **(5)** Applied with the hash-checked script; no git command run; nothing committed. |
| **Not decided** | Commit (on the developer's word); the stale runbook-line citations in other files (listed in the preview, section 8); the Derivation Mechanisms copies (that repo's commit needs his OK). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (DEC-122); this log. |

## `DR-119` · ✅ **WHICH RULINGS MOVE TO DERIVATION MECHANISMS: SHARED-TABLE RULES YES, REAL-SITE TESTS YES, HOURS NO, OCCASION NAMES BY BARE POINTER** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | On the classification (`Research_Logs/Rulings_Classification_Draft_2026-11-04.md`): rules about the shared data tables: *"Yes, move them to Derivation Mechanisms"*. Real-site tests: *"The tests go in the Derivations repo for sure, but I need you to go over the law with me."* Hours rulings: *"Working practice, keep them here (Recommended)"*. Occasion names: *"A bare pointer to the log line (Recommended)"*. |
| **Recorded as** | **(1)** The rulings about the shared data tables (the language rule, the census and population method, the Division of Industry conventions, the founder basis) are mechanism rulings and move to the Derivation Mechanisms repo (against the classifier's recommendation to keep them as data rules). **(2)** The real-site tests (the persistence test, infrastructure, records not traditions, inheritable classes, namesakes, the operator clause) go to the Derivation Mechanisms repo; the developer wants to go over the law itself (`No_National_Stereotypes.md`, Timeline repo) with the assistant first. **(3)** The operating-hours rulings stay in the GDD and in memory as working practice. **(4)** In the extracted mechanism rulings file, each occasion is a bare pointer to the log line, not a city name (the layering law's form). |
| **Not decided** | The classification's other questions (project-scope gates, the symbol systems' status, universe canon inside city rulings, replacing the stale snapshot); the walk-through of the law; the date of the extraction. Nothing is moved yet. |
| **Files** | `Research_Logs/Rulings_Classification_Draft_2026-11-04.md`; this log. |

## `DR-120` · ✅ **THE NO-NATIONAL-STEREOTYPES LAW STANDS AS WRITTEN; ITS TEXT MOVES TO DERIVATION MECHANISMS (POINTER LEFT IN THE TIMELINE); ITS WORKED EXAMPLES GO IN A COMPANION FILE** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | After a plain-language walk-through of `Reference/No_National_Stereotypes.md` (Timeline repo): content: *"Yes, as written"*; home: *"Derivation Mechanisms, with a pointer left in the Timeline (Recommended)"*; examples: *"Move examples to a separate examples file (Recommended)"*. |
| **Recorded as** | **(1)** The law's content is unchanged: the station-builder nation is a map coordinate only; founders come only from the Founding Register on geography and access (`DR-19`); composition first, then origin ethnicity and culture are in scope; the divergence principle; the two Acts (about 2564 to the 2600s, then Tepenian; the Amundsen Tower completes about 2688 as a decisive moment in a gradient). **(2)** The law's text lives in the Derivation Mechanisms repo; the Timeline repo keeps a short pointer so citations of it keep working. **(3)** The law is written setting-free there, and its worked examples (named cities, the case study, the Argentine-founded cities) go into a separate companion examples file, each rule pointing to its case; cold runs treat the companion as withheld. |
| **Not decided** | The date of the move; the update of every citation of the law's path (the global instructions, the project instructions, the runbook and many other files); the Timeline repo's commit. Nothing is moved yet. |
| **Files** | `Reference/No_National_Stereotypes.md` (Timeline repo); `Research_Logs/Rulings_Classification_Draft_2026-11-04.md`; this log. |

## `DR-121` · ✅ **THE EXTRACTION OF MECHANISM RULINGS: PROJECT GATES MARKED, SYMBOL STATUS BESIDE THE SYMBOL FILES, UNIVERSE CANON LEFT WHERE IT IS FOR NOW, THE OLD LOG COPY ARCHIVED** *(2026-11-04)*

| | |
|---|---|
| **Developer, verbatim** | Project gates: *"Copy verbatim, mark the gate (Recommended)"*. Symbol status: *"A status note beside the symbol files (Recommended)"*. Universe canon: *"Eventually, at some point, all of them will eventually be moved to the official Timeline repo. I just need to figure out the actual exact details as to when and how, and involving who, everything happened. Once all that stuff gets figured out, those things will be moved to the Timeline repo. So, for now, for the current time being, we'll just leave them where they are."* Old log copy: *"Archive it and fix the pointer (Recommended)"*. |
| **Recorded as** | **(1)** Mechanism rulings are copied to Derivation Mechanisms verbatim; a gate that carries this project's scope (for example "all 38 cities") gets a mark "(project scope: InnerTepeniaGDD)". **(2)** The status of the symbol systems (which Robot Elementals were pulled back and rebuilt; the Planetary Symbols ratified by the developer's authorship) goes in a status note beside the symbol files in Derivation Mechanisms; the three city assignments stay in the GDD log. **(3)** Universe-wide canon found inside city rulings (robots carry a national origin; siligel; the Tepenian language as a pidgin of English and Japanese; the Sinian Federation at 2564; Belgium; orbital shift labor; "scrip") stays where it is for now; eventually all of it moves to the Timeline repo, once the exact details (when, how, who) are figured out. `DR-11a`'s question about `DR-11` is therefore also held. **(4)** Once the mechanism rulings file exists, the old copy of the whole log in Derivation Mechanisms is archived (to the shared archive, with the developer\'s confirmation at that moment) and the GDD log\'s end pointer is corrected. |
| **Not decided** | When the universe canon moves; the archive confirmation. |
| **Files** | `Research_Logs/Rulings_Classification_Draft_2026-11-04.md`; this log. |

## `DR-122` · ✅ **MIRNY'S SYMBOLS DECIDED (AIR, NEPTUNE, PROVISIONAL); THE PLANET HOLD LIFTED; POINTERS AND DATASHEET CORRECTIONS APPROVED; THREE WORDING CALLS** *(2026-11-08)*

| | |
|---|---|
| **Developer, verbatim** | Answers chosen from the recommended options in the decisions file: DEC-200 *"Neptune (Recommended)"*; DEC-201 *"Keep Air, confirmed (Recommended)"*; DEC-202 *"Yes (Recommended)"*; DEC-204 *"Accept (Recommended)"*; DEC-140/160/180/203 *"Yes, all four (Recommended)"*; DEC-141/163/182 *"Correct in place, show first (Recommended)"*; DEC-142 *"Dedicated session soon (Recommended)"*; DEC-183 *"Yes (Recommended)"*; DEC-161 *"No label, describe the work"*; DEC-162 *"Keep both uses"*; DEC-181 *"Keep four (Recommended)"*. Also: "This has gone on long enough." |
| **Recorded as** | **(1)** Mirny's Element is Air (confirmed on re-test, label provisional; Wood reserved) and Mirny's Planet is Neptune, provisional, decided within Mirny's own ULM (`DR-115`); Uranus reserved; Saturn recorded as not confirmed. The Planet hold is lifted. The Planet and Element cells in the registry are applied only with the dockets, after a second reader checks Mirny's registry row. **(2)** End-of-file pointers are approved for the five early step files, Phase 3, Phases 4 and 5, and Phase 10 and Step 5; applied only when the dockets are applied, each read by a second reader first. **(3)** Datasheet figures and live rows are corrected in place, each change shown first. **(4)** The weather-signs research runs as a dedicated session in the 05:00-14:59 window before the readiness check is re-run. **(5)** A single location's run takes a relation only from its own lines. **(6)** Phase 3's "keepers" line is described by the work, with no label; "the warning" keeps both uses; Band 5 keeps four common items. |
| **Not decided** | The older open decisions (DEC-001 to 004, DEC-041 part b, the relay questions, the new name, the date the corrections are applied); U15; the fresh Review Panel; the Step 10 re-run. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; `Amendment_Rederivation_ST16_Symbols_2026-11-05.md`; this log. |

## `DR-123` · ✅ **MIRNY 2026-11-08: THE CORRECTIONS ARE APPLIED IN THREE BATCHES; U15 HELD; THE NAME LATER; THE QA RE-RUN, THE FRESH PANEL AND STEP 10 RUN NOW, OUTSIDE THE USUAL HOURS** *(2026-11-08)*

| | |
|---|---|
| **Developer, verbatim** | Apply: *"Start now, show me each batch (Recommended)"*. Batch 1 (the eleven end-of-file pointers): *"Apply all 11 (Recommended)"*; early-file pointer to add the relay and the extent: *"Add the sentence (Recommended)"*. Planet cell: *"Neptune, provisional (Recommended)"*. Batch 2 (datasheets): *"Apply (Recommended)"*. Batch 3: facts *"Apply all 8 (Recommended)"*; marks *"Add the marks (Recommended)"*; wind account *"Yes, end of the climate line L53 (Recommended)"*. Spec L252: *"Show me the text first"*, then *"Apply it (Recommended)"*. U15: *"Hold it"*. New name: *"I'll name it later"*. Fresh panel and Step 10 re-run: *"Yes, next window (Recommended)"*, then *"Start now (Recommended)"*. Then, after the orchestrator said they would start the next morning: *"do those three items now"*. |
| **Recorded as** | **(1)** The corrections were applied on 2026-11-08 after each batch passed a second reader: eleven end-of-file pointers (the early-step ones also carry the relay and the live extent), 24 datasheet rows corrected and 8 added, the culture file's five factual rows, the seven held-for-the-CST marks, the wind account at the end of L53, the spec's three founding lines and its L252 composition clause, and Mirny's registry row (Neptune provisional; Air confirmed, label provisional). Records: `Application_Batch_1`, `_2` and `_3` files in the Mirny folder. **(2)** U15 stays held. **(3)** The new name is left for the developer; no name is chosen. **(4)** The order is: the Step 7 QA re-run, then the fresh Review Panel, then the Step 10 re-run (each written to file before the next starts, `DR-107`). **(5)** The developer's instruction "do those three items now" overrides the derivation-hours rule (05:00-14:59) for this run only. |
| **Not decided** | When Mirny is declared complete; the weather-signs research session date; the stale-citation refresh; what the panel and Step 10 find. |
| **Files** | `Mirny/Application_Batch_1_Pointers_2026-11-08.md`, `_2_Datasheets_`, `_3_CultureFile_and_Spec_`; `Mirny/REPASS_QUEUE_AND_PROGRESS.md`; `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; this log. |

## `DR-124` · ✅ **DAVIS CROSS-CHECK, FIRST WALKTHROUGH: THE EXPORT HEADCOUNT, THE COMPOSITION BAR, THE PORT AND THE LOCAL IDENTITY, RECORDS DRAW PEOPLE, ROBOT SPEECH, THE CHARACTER DRAFT, CREDIT KINSHIP, THREE CHECK-FILE LINES, THE TOOL AND THE RULE ROWS** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: export headcount *"Confirm, with the dated 44.2% (Recommended)"* · people-fed figure *"Not yet (Recommended)"* · character draft *"Documentation note, status left to you (Recommended)"* · credit kinship *"Hold until Chapter 11 is read (Recommended)"* · composition bar *"Confirm this reading (Recommended)"* · records can draw people *"General mechanism"* · robot speech *"Yes (Recommended)"* · tool and rules *"(1) Fix the reader-list tool, (2) Write the six lessons into the rules, (3) Numbered reading lists name their frame"* · dockets *"Prepare Davis's pointer-line batch now"*. In his own words: on the 2026-09-16 port ruling, *"1.) 'Vladivostok-style' is indeed my phrase, yes 2.) I would say that the specs as written can be considered correct, though it may be possibly open to possible further additions on top of what's already written in the files. 3.) 'principal import port' was not my wording, no"*; *"Also, go ahead and correct the three lines (61, 45, 47)"*; on the port and the city: *"indeed; the port is part of (though not the entirety of) the local identity"* and *"the port is indeed one sector, and not whe full city, because a substantial portion of the city's activity is food research and food production. The port would be in addition to that, not replacing it"*; on the Phase 5 group: *"Everything else looks fine. Whatever's currently blank now, we can review later"*. On the other questions he said *"we might need to go over these"*. |
| **Recorded as** | **(1) Export.** Davis's export headcount is its whole agriculture sector, 186,131 workers at Census I, written with its formula beside it, with the dated 44.2% of national export-supply headcount (2026-11-03) beside it as a flow into a national total, never a rank and never a share of the nation's food; the word is "export" only with "to the rest of the Federation", or "national supply"; no count of persons is stated until the formula's source file is read. No people-fed figure and no difficulty factor yet. **(2) The bar** on composition statements is read as the Davis review kept it: barred, a gap between two rows of one tier (including which of the top two is larger and the founder's row against another row) and any difference in who left; free, the tiers, the totals and one row's own headcount stated flatly; cross-tier statements allowed as headcounts at tier precision; city-wide statistics stay barred until the Census I band deferral lifts. **(3) The port.** "Vladivostok-style" is the developer's phrase; "principal import port" was not his wording; the Davis spec as written stands, open to further additions. **The port is part of Davis's local identity, though not the whole of it** (this overrides the review's recommendation to write it only as a national function sited at Davis). The port is one sector; a substantial portion of the city's activity is food research and food production, and the port is in addition to that, not replacing it. Phase 5's central argument is to be worded on that reading when the Phase 5 amendment is applied (the Phase 5 piece's candidate and its caution that the port is one sector are the starting point); any re-test of the spine's "both vocations" claim goes to the piece that holds Step 2. **(4) Records can draw people** (the station-inheritance ruling's row) is a GENERAL mechanism, which Davis may use (this differs from the review's recommendation that it is specific to the location it names). **(5) Robot speech.** A Davis-built robot's vernacular is Hawaiian (later Tepenian) plus the language of whoever had her built, the builders' language left open wherever the building community is not specified; "local" in the Module's rule is the city; the dominant language is written "Hawaiian (later Tepenian)", undated; no origin language is written as delivered by the Module itself; robots are not written as lacking the supporting-tier languages; any Davis accent is marked "not written". **(6) The character draft** (roster entry STP-06) is a documentation note, not a notable-figure entry: referred to by roster ID only, "not yet named"; status wording "developer-sourced character draft, in development; its siting is developer-sourced; its status is the developer's to state"; present-day residence only until a line says otherwise; the dependency runs from city to character only; the "zero characters sited" statement is reworded, not broken. **(7) Credit kinship** is out of frame as a convergence; the mechanism is not carried through the robot-biology canon (Chapter 11) until Chapter 11 is read and the developer rules; the old note's text stays unedited and the amendment records its provenance. **(8) Three check-file lines corrected on 2026-11-09** in `Local_Cultures/Mirny_Subnet/Davis.md` (L45 the name as a naming fact only; L47 the founding nation Australia on the Register's ground of geography and access; L61 the spec's light-cycle dates, with both counts stated), 309 lines before and after; the other 24 check-file corrections, and every source fix, wait. **(9) Tool and rules.** `Tools/make_t8_required_list.py` is fixed (skips Pre-Trip rows marked forbidden; before-and-after check on Davis); the six process lessons and the rule that a numeric read spec names its numbering frame are approved in principle and drafted in `Research_Logs/Lessons_Into_Rules_Draft_2026-11-09.md`, to be applied only on his word on the wording; the mandatory character-folder sweep in Phase 10 was not selected and is not drafted. **(10) The pointer-line batch** for Davis is prepared (`Davis/Amendment_Pointer_Lines_Batch_2026-11-09.md`) and not applied. **(11) The Phase 5 group** of the Davis questions (DEC-313 to DEC-328) is approved as recommended except where (3) overrides it. **(12)** Everything else stays PROVISIONAL and open for a later review. **(13)** These sessions ran outside the derivation window; edits and decision sessions may run at any hour (`DR-117` item 4). |
| **Not decided** | Whether the rule rows are applied as drafted; the pointer lines; the source fixes and the remaining check-file corrections; the Davis questions still open (DEC-282 to DEC-288, DEC-290, DEC-293 to DEC-300, DEC-303 to DEC-306, DEC-308 to DEC-312, DEC-330, DEC-334, DEC-336 to DEC-338, DEC-340, DEC-341, DEC-343, DEC-344, DEC-346, DEC-348, DEC-350 to DEC-353, DEC-356, DEC-360 to DEC-362, DEC-364, DEC-365, DEC-370 to DEC-372, DEC-374, DEC-375, DEC-281 and DEC-289 are answered, and their rule rows are applied only on his word on the wording); Davis's climate class (still open under `DR-104`); the symbol pair (Davis's own Phase 10). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; `Local_Cultures/Mirny_Subnet/Davis.md`; `Tools/make_t8_required_list.py`; `Research_Logs/Lessons_Into_Rules_Draft_2026-11-09.md`; `Davis/Amendment_Pointer_Lines_Batch_2026-11-09.md`; `Davis/Amendment_Log_2026-11-09.md`; this log. |

## `DR-125` · ✅ **SINHEUNG CROSS-CHECK, FIRST WALKTHROUGH: THE ZONE RULE, THE CLUSTER'S NAME, THE CENSUS READING, "TIME THAT IS YOUR OWN" DEFINED, THE EXILE MEASURE, THE BAND RULING, THE LANGUAGE (HAWAIIAN IS A PIDGIN THAT BECAME TEPENIAN), THE STATION'S INHERITANCE, THE HUBS** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: distance convention *"Register governs founders; leave the rest open (Recommended)"* · real-world comparables *"Keep as labeled real-world evidence (Recommended)"* · Census I to II *"Net counts; migration only as a labeled convention (Recommended)"* · the exile measure *"Attach it to no tier figure until you rule (Recommended)"* · the spec's census parentheticals *"A new label: arithmetic redistribution"* · the band ruling *"Only the two named obligations (Recommended)"* · robots and Korean *"Leave the mechanism open (Recommended)"* · plant facts *"Categories only; real facts as comparables (Recommended)"* · the spec's "against" clause *"Strike the clause, add nothing (Recommended)"* · hub era *"In force by the 2780s; start left open (Recommended)"* · hub landing *"Directly at the fjord (Recommended)"* · "time that is your own" *"Yes, write it exactly so (Recommended)"*. In his own words: on the cluster's name, *"I would say, both A.) keep the "East-Asian cluster" designation, and also, B.) list them individually as members"*; on "time that is your own", *"specify what it actually means, in clear terms, so that future runs don't misinterpret it"*; on the language, *""Hawaiian" is a Pidgin between a primary base of English and Japanese, with a supporting base of Korean, Tagalog, Ilocano, and Mexican Spanish. Later in the future, further influence from a wide variety of languages) resulted in Hawaiian later becoming Tepenian"*; on the national question about the hubs, *"we'll likely need to look at this in detail"*. |
| **Recorded as** | **(1) Founders and the cluster.** The Founding Register's figure governs every Sinheung founding sentence; which convention the composition file uses to score a nation's distance (legal or solar zones) is left open. The ruled label "East Asian cluster" stays and its members (Korea, Japan, the Sinian Federation) are listed each time; the pass's word "core" is dropped. Real-world comparables that involve South Asian-origin populations may be kept as labeled real-world evidence. **(2) The census.** The Census I to II change is written as net counts ("remained in the count"); the migration reading is only a labeled convention; the rule's "not loss" is not glossed. The spec's two census parentheticals are labeled "arithmetic redistribution" (the spec itself is not edited; the wording goes on the source-fix list). **(3) "Time that is your own" is DEFINED, so future runs read it one way:** it means canon's leisure and nothing else. For robots, leisure is a fact of life and is owed to nobody: hours that belong to nobody, so that a robot's freedom is real rather than granted, and a condition of staying sane. For everyone, human and robot, there is the shared night, when all stop at the same time for different reasons. It does NOT mean the free tier (the 30.5% headcount of workers in work the city chose), it does NOT mean any share of a person's life is free, and it says nothing about human leisure beyond the night, which canon does not state. **(4) The exile measure.** Canon's line that a measure "measures the thing the exile was for" is attached to no tier figure until the developer rules. **(5) The band ruling.** The interim permission of the Census I ruling covers only its two named obligations; the amendment states the deferral, marks point statements, and claims no further cover. **(6) Language, new canon.** Hawaiian is a pidgin with a primary base of English and Japanese and a supporting base of Korean, Tagalog, Ilocano and Mexican Spanish; later, influence from a wide variety of languages made Hawaiian become Tepenian (so they are one language over time). Reviewer's reading, not the developer's words: the national-vocabulary caution therefore covers words of English and Japanese origin and of the supporting bases. The mechanism by which a robot built in Sinheung gets Korean stays open. **(7) The station.** The amendment states only the admitted categories of what the exiles inherited (plant, records, research, equipment, techniques) and uses the real-world plant facts as comparables; the spec's clause "against Russia's purely physical, non-diplomatic presence at the original station" is struck in the amendment and goes on the source-fix list. **(8) The hubs.** The neutral transshipment arrangement is in force by the 2780s within the default Second Interwar frame, with its start date and survival after the war left open; the cluster's share lands directly at the fjord, in its one window and through its queue, conditional until the arrangement's form is ruled. **(9)** The national question of how the no-direct-relationship condition sits beside the Register's record of Australia's role stays open for a detailed discussion. **(10)** Everything else in the Sinheung list stays PROVISIONAL and open for a later review. **(11)** Held outside the derivation window; decision sessions may run at any hour (`DR-117` item 4). |
| **Not decided** | The Sinheung questions still open: DEC-376, DEC-379 to DEC-391, DEC-393, DEC-395 to DEC-400, DEC-403, DEC-405 to DEC-408, DEC-410 to DEC-413, DEC-415, DEC-417 to DEC-421, DEC-423, DEC-425 to DEC-428, DEC-431 to DEC-435; the year the hub arrangement begins and whether it precedes the legal merger of the cluster; the sheet builders; the source fixes; whether Sinheung is complete (the developer's alone). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; `Sinheung/Amendment_Notes_2026-11-09_Cross_Check.md`; `Sinheung/Amendment_Log_2026-11-09.md`; this log. |

## `DR-126` · ✅ **THE LESSON ROWS ARE APPLIED; THE DAVIS AND SINHEUNG ANSWERS ARE RECORDED AGAINST THE PIECES** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | *"first, apply the decisions I've made. After that, what still needs attention for Davis and Sinheung?"* |
| **Recorded as** | **(1)** Read as: apply what was decided and approved but not yet done. **Applied:** the seven rule rows approved in `DR-124` item 9, as drafted: lines 21 to 25 of `T8_Standing_Brief_Lines.md` part B, rules 5 and 6 of `Amendment_Layer_Rules.md`, and the observation entry `M-320`. Two departures from the draft are recorded in `M-320` (the numbering-frame rule is in the amendment-layer file, not the runbook's Step −1 section; the character-folder sweep rule was not approved and was not written). **(2)** The places where a developer answer differs from what a piece proceeded on are recorded in `Davis/Amendment_Answers_Applied_2026-11-09.md` and `Sinheung/Amendment_Answers_Applied_2026-11-09.md`; the pieces are left as written. **(3) Not applied, because not decided:** the Davis pointer lines (prepared, not reviewed), the source fixes, the other 24 Davis check-file corrections, any edit to a pass file, spec or source, and every open question in both lists. |
| **Not decided** | The items in (3); the copies of the changed rule files in the Derivation Mechanisms repo (that repo's commit needs the developer's word); whether either city is complete. |
| **Files** | `T8_Standing_Brief_Lines.md`; `Amendment_Layer_Rules.md`; `Test_Runs/OBSERVATIONS_and_Methodology_Findings.md`; the two answers records; this log. Nothing committed. |

## `DR-127` · ✅ **DAVIS PHASE 2 WALKTHROUGH: THE ESTABLISHING COUNTRY STAYS OPEN; HUMANS COULD KEEP ARRIVING AFTER THE SIGNING; ROBOT ORIGINS STAY OPEN** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: the establishing country *"Leave it open (Recommended)"* · robots and a row's origin practices *"Leave it open; size carriers on humans (Recommended)"* · the other thirteen Phase 2 questions *"Leave all 13 provisional"*. In his own words, on whether robots kept arriving after 2564: *"humans could continue arriving into Tepenia after the signing. They just weren't allowed back to Upper Earth if they did"*. |
| **Recorded as** | **(1)** Davis's establishing country (Australia, on the Founding Register) carries no in-world role or standing in the amendment; the slot is "none is sited here". **(2) NEW CANON: humans could continue arriving into Tepenia after the signing of the Falkland Treaty; they were not allowed back to Upper Earth if they did.** This replaces the reading that the human channel closed at the signing (the Davis Phase 2 piece's restatement and its recommended answer rested on that reading of article II.2.3; the article fixes who may accompany the robot population without being prevented, namely humans who had settled among robots before the signing, and does not itself bar later human arrival). The robot half (whether robots kept coming into being and arriving) was not answered; it stays as recorded: the robot channel is open in law, and no later arrival is recorded. **(3)** A row's practices are sized on its human count; the total including robots is shown only as a conditional upper figure; whether a robot made in Tepenia has a national origin stays open. **(4)** Thirteen Davis Phase 2 questions (wording and method points) stay PROVISIONAL. |
| **Not decided** | The thirteen questions in (4); the Davis Phase 2 question on what a human exile's origin row records (nationality or residence at departure); how much of the piece's "no later arrival is recorded" and "closed at signing" wording changes (a re-read, in `Davis/Amendment_Answers_Applied_2026-11-09.md`). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; `Davis/Amendment_Answers_Applied_2026-11-09.md`; this log. |

## `DR-128` · ✅ **THE ORIGIN ROW COVERS HUMANS AND ROBOTS; SINHEUNG'S PHASE 2 WORKING RULES** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options: Sinheung's 47.85% *"Yes, as a working rule (Recommended)"* · the no-bloc verdict *"Yes, conditional on the rock allocation (Recommended)"* · successor rows *"Carry the parent's admission (Recommended)"*. In his own words, on a human exile's origin row: *"the "origin" row applies to both humans and robots, just at whatever percent makes sense for them"*. |
| **Recorded as** | **(1) An origin row applies to both humans and robots, each at its own percentage.** The question whether it records nationality or residence at departure was not addressed; the Davis amendment keeps the human half of the exile statement conditional on residence at departure. This settles in part the "does a robot made in Tepenia have a national origin" point left open in `DR-127` item (3): robots are in the origin rows. Whether a row's robots carry its origin practices is still the earlier answer (practices are sized on the human count; the total with robots is a conditional upper figure). **(2) Sinheung:** the East Asian cluster's 47.85% is stated as arithmetic of the ruled cluster, a plurality, and no in-world claim of imposing or of a bloc rests on which side of 50% a pooled share falls; the "no bloc" verdict is stated as conditional on the rock allocation; a successor row of a split country carries its parent's admission by headcount, with a note recording the distance. |
| **Not decided** | The remaining open questions of both cities (Davis 47, Sinheung 43). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md`; this log. |

## `DR-129` · ✅ **AFTER THE FINISHED-CITY REVIEWS: NEW ULM RUNS IN THE MORNING AND DAYTIME, THE DEVELOPER'S QUESTIONS IN THE AFTERNOON AND EVENING** *(2026-11-09)*

| | |
|---|---|
| **Developer, verbatim** | *"alrighty, after all the already-run cities are double-checked, we'll start doing actual ULM runs on yet-undone cities during the morning/day, and go over the questions you need me to answer in the afternoons/evenings"* (after the startup file for the Shirayuki and Zhongshan cross-checks was written, 2026-11-09, 23:24 by the clock reading). |
| **Recorded as** | **(1)** When the four finished cities (Davis, Sinheung, Shirayuki, Zhongshan) have been cross-checked, the 05:00-14:59 window goes to ULM runs on cities not yet run. **(2)** The developer's open questions are walked through in the afternoons and evenings, outside the derivation window (decision sessions may run at any hour, `DR-117` item 4). **(3)** This restates the plan of 2026-11-01 (mornings and daytimes to city ULM runs once the pre-planning is done) and adds the afternoon and evening question sessions. |
| **Not decided** | Which city runs first and in what order (the tracker's November plan names Casey, the next piece after its input contract); whether the open Davis and Sinheung questions are finished before the first new run; each new run still starts on the developer's word. |
| **Files** | `MASTER_Process_Tracker.md` (`📍 RESUME HERE`, the finished-city block); this log. Nothing committed. |

## `DR-130` · ✅ **ZHONGSHAN (OPUS) CROSS-CHECK ANSWERED: LATER ARRIVALS LEFT UNSIZED; THE ROCK SHARE IS ARITHMETIC ONLY; FREIGHT BY ALL THREE ROUTES; THE TIER RULE'S REACH (ALL CITIES); THE LANGUAGES NAMED** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options, 2026-11-10 (the questions `DEC-460` to `DEC-473` and the open item of `DR-1`): *"Leave the size open (Recommended)"* · *"Keep it, labeled (Recommended)"* · *"Copied figures stand (Recommended)"* · *"Paper amount only (Recommended)"* · *"Free quarter of tech sector (Recommended)"* · *"All three routes"* · *"Rows stated flatly, no gaps (Recommended)"* · *"Accept as proposed (Recommended)"* (the roster) · *"Accept as proposed (Recommended)"* (the language) · *"Admit, use at next pass (Recommended)"* · *"Restate with no count (Recommended)"* · *"Yes, correct all three (Recommended)"* · *"Hand lists now, extend later (Recommended)"* · *"Accept as a batch (Recommended)"* · *"Leave open for now (Recommended)"* (the Element). |
| **Recorded as** | **(1) Later arrivals:** keep "the door only opened one way"; drop "no new arrivals" and "a closed system"; no size for the later inflow until the population history is designed. **(2) The census inversion:** the crossing is a headcount fact; the higher robot departure rate is kept, labeled as a reading of the census arithmetic. **(3) Robot rows:** Zhongshan's copied robot shares stand as the robots' own weighting until robot percentages are set for any city. **(4) The oasis rock:** the Census I division sets amounts on paper only (Zhongshan 14.45 km²); who divided the rock in the world, or whether anyone did, stays open (`DRQ-11`, second half). **(5) The research partnership:** Zhongshan's part is agricultural research only, booked in the technical and scientific sector's free part (45,733 workers). **(6) Freight:** by the neutral transshipment hubs, by direct sailing from the staging ports, and along the subnet's coastal supply line (differs from the recommendation; the order piece's import wording is revisited). **(7) The tier rule, for every city (`DR-12`'s reach):** a row's own figure may be stated flatly and rows may be counted; no characterization may rest on a gap between two rows of one tier. **(8) The roster:** the composition piece's tier-based restatements are accepted. **(9) Language:** Hawaiian dominant and Mandarin the sole supporting tier, both named; the two-branch speech marker is kept in Zhongshan's Mandarin. **(10) The inspiration research rounds** of 2026-10-26 are admitted material, their open threads carried forward, the fusion step at Zhongshan's next full pass. **(11) Geothermal:** the pass's count line is restated as a relation with no count. **(12) The culture file** is corrected in three places (tier table, sole-public-language line, the founding-wave tag on Australia) in a morning window; this also answers `DEC-004`. **(13) Sheets:** hand-built lists for finished-city reviews; the builders are extended to Zhongshan before its own pass is run again. **(14)** The 109 smaller choices are accepted as a batch. **(15) The Element:** whether Zhongshan keeps Metal stays open, to be decided inside its own next pass. |
| **Not decided** | The size and timing of any later arrivals; who divided the oasis rock in the world; whether robots kept arriving after the signing; the robot percentages; where the research share's work is done. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-004`, `DEC-460` to `DEC-473`, marked ANSWERED); `Zhongshan_Opus/Amendment_Log_2026-11-10.md` (Z-24). To apply: the order piece's import wording (6); the culture file (12); pointer lines into the pass files, with a second reader (`DR-101`, `DR-116` item 2). Nothing committed. |

## `DR-131` · ✅ **SHIRAYUKI CROSS-CHECK ANSWERED: BOTH OLD QUEUE QUESTIONS CLOSED; A CITY'S OWN LINES DEFINED (ALL CITIES); DRAWN TIERS STAND (ALL CITIES); THE ROCK QUESTION SPLIT; THE ICE MEASURED FIRST; THE TOOLS EXTENDED** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options, 2026-11-10 (the questions `DEC-440` to `DEC-451` and `DEC-003`): *"Both closed (Recommended)"* · *"Ancestry; copied shares stand (Recommended)"* · *"Own files + shared things it's in (Recommended)"* · *"Not yet; cite as a proposal (Recommended)"* · *"Narrow and split it (Recommended)"* · *"Measure the ice first (Recommended)"* · *"Tiers stand as relabeled (Recommended)"* · *"None sited; both open (Recommended)"* · *"Accept the three readings (Recommended)"* · *"Accept each reading (Recommended)"* · *"Extend the tools (entry's recommendation)"* · *"Accept as a batch (Recommended)"* · *"Decide for all cities later (Recommended)"*. |
| **Recorded as** | **(1) The old queue questions:** `DRQ-10` (the band) is closed by `DR-4` (Shirayuki is Band 5 on Census I) and `DRQ-13` (difficulty) by `DR-105` item 4 (the rock site sets the coefficient). **(2) Robot rows:** a later-era robot's row records the origin stock of the community she came online in, as ancestry; the copied shares stand for now, with one rule for every city later; rows are weighting for derivation and a headcount in-world. **(3) A city's own lines, for every city (`DR-122` item 5):** its own files and entries, plus lines about shared things it is named in (its port, airport, road, cluster), excluding any clause grounded only in another city's lines. **(4) The harbor-merger mechanism** is not adopted until a cluster pass or a ruling adopts it; Shirayuki's pass cites it as a proposal. **(5) The oasis rock:** "stated as arithmetic" is presentation only; the open question splits into who divided the rock among the three cities and who holds the rock inside Shirayuki (the pass's provisional "nobody" stays for the inside). **(6) Ice:** the site's ice is researched first; any ice term is added later as a separate footprint term in a Division of Industry sweep, never inside a city pass; the site label also sets the food term; the robot term's coefficient goes to Division of Industry; what 1.25 prices is looked up. **(7) Drawn tiers, for every city:** tiers reached after the random draw stand as relabeled; the dividing rule stays the composition file's own (no row at 4.5% or more is Notable). **(8) Later arrivals and records:** neither is sited at Shirayuki; both slots stay open. **(9) Band 5:** Census II is canon in the later-era description only, never the base of a derived figure; the caution against "people here do X" stays with no headcount; the gap is stated as figures only. **(10) Language:** the piece's six readings are accepted ("Hawaiian (later Tepenian)" until the change is dated; Japanese as the supporting tier in both Acts). **(11) Sheets:** the builders are extended to make reference sheets for a finished city, in a maintenance session (tool work; `DR-117` item 4). **(12)** The 88 smaller choices are accepted as a batch. **(13) `DEC-003`** (which source folders may ground a finding) is deferred, to be settled once for every city when the first new run needs it. |
| **Not decided** | Who divided the rock among the three cities, and who holds it inside Shirayuki; the site's ice measurements; the date Hawaiian becomes Tepenian; `DEC-003`. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-440` to `DEC-451` marked ANSWERED; `DEC-003` marked deferred); `Shirayuki/Amendment_Log_2026-11-10.md` (L-71). To apply: the queue entries `DRQ-10`, `DRQ-11` and `DRQ-13`; the tool extension (maintenance session); pointer lines into the pass files, with a second reader (`DR-101`, `DR-116` item 2). No piece differs from its recommendation. Nothing committed. |

## `DR-132` · ✅ **POINTER LINES FOR THE FINISHED-CITY REVIEWS: CHECKED, THEN HELD UNTIL THE CORRECTIONS ARE APPLIED; TWO-PART WORDING; THE CLOSING CLAUSE** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | *"Approve; check then apply (Recommended)"* (the drafted pointer lines, 23 for Zhongshan and 21 for Shirayuki, after a second reader's check). After the check, on the 2026-11-04 rule (`DR-116` item 2), first *"what is the "2026-11-04 rule"?"*, then *"Hold them (Recommended)"*. On the wording: *"Two-part wording (Recommended)"* · *"Use the checker's wording (Recommended)"*. |
| **Recorded as** | **(1)** The pointer lines for Shirayuki's and Zhongshan's passes are checked by a second reader and then **held**, ready, in each city's `Pointer_Lines_DRAFT_2026-11-10.md`, until the proposed corrections are applied to the passes (`DR-116` item 2 stands as written). **(2)** Each line lists in two parts the pieces that re-derive conclusions on lines of that file and the pieces that name it only as a place for a later note. **(3)** Each line closes: "The amendment changes none of this file's existing text (`DR-101`); this line was added at the end (`DR-116` item 2) so that no cited line moves." |
| **Not decided** | The date the corrections and the pointer lines are applied; whether a pass's run log (`09.5_Log.md`) takes a pointer line at all (the Shirayuki check's question). |
| **Files** | `Shirayuki/Pointer_Lines_DRAFT_2026-11-10.md` (22 lines, rebuilt from the check; the check is `.ptr_check_2026-11-10.md` beside it); `Zhongshan_Opus/Pointer_Lines_DRAFT_2026-11-10.md` (to be rebuilt and checked the same way); both cities' logs. Nothing committed. |

## `DR-133` · ✅ **ZHONGSHAN'S FREIGHT FOLLOW-UPS: THE LARSEMANN CLUSTER IS A FOURTH AUSTRALIAN RECEIVING NODE (THE 2026-10-03 THREE-NODE REMINDER SUPERSEDED); THE COASTAL LINE ARRIVES BY HIGHWAY; THE SEA LEG TO BE RESEARCHED** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | Selections and words, 2026-11-10 (`DEC-474`): on whether Australia's list of receiving nodes names the cluster, *"Add the cluster"*; then, told that this makes Australia a four-node partner against the reminder of 2026-10-03, *"Four nodes; supersede 10-03"*. On how the coastal supply line reaches Zhongshan: *"Definitely highway, for sure. Whether by sea is also year-round, or seasonal, needs to be researched"*. On what divides cargo between direct sailing and the hubs: *"Leave open for now (Recommended)"*. On the further terminals: *"Leave open (Recommended)"*. On extending Zhongshan's lines: *"Yes, extend both (Recommended)"*. |
| **Recorded as** | **(1)** Australia is a **four-node** partner: Dumont d'Urville, Mirny, Mawson and the Larsemann cluster's shared harbor (the Tri-Cities Port, Nella Fjord). The developer reminder of 2026-10-03 recorded in `Ports.md` ("a THREE-NODE partner") is superseded. This bears on the cluster's other two cities as well. **(2)** The subnet's coastal supply line reaches Zhongshan by the coastal highway, certainly; whether it also comes by sea, and if so year-round or seasonally, is to be researched (real-world sea-ice and shipping facts), then decided. **(3)** What divides cargo between direct sailing and the neutral hubs stays open. **(4)** Whether the further-terminals block in `Ports.md` is canon stays open. **(5)** `Ports.md`'s cluster row and `City_Relationship_Database.md`'s Zhongshan entry are extended to name the three routes, with dated notes. **(6)** The imports re-derivation's "not a gateway" reading falls with (1); the imports wording is revisited. |
| **Not decided** | The sea leg of the coastal line (pending research); the cargo split; the further terminals; the Nella Fjord port's tier. |
| **Files** | `Locations/Infrastructure/Ports.md` (L129, L188-189, L202, L386, in place); `Cities/City_Relationship_Database.md` (L495, in place); `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-474`); the Zhongshan log. Nothing committed. |

## `DR-134` · ✅ **ZHONGSHAN'S COASTAL SEA LEG IS SEASONAL, AS IN REALITY** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | After the research asked for in `DR-133` item 2: *"Seasonal, as in reality (Recommended)"*. |
| **Recorded as** | The subnet's coastal supply line reaches Zhongshan by the coastal highway all year, and by sea only in the summer window, as in reality: about late November to mid-March; ships stand offshore and cargo is landed by air or over the fast ice (`Research_Logs/Zhongshan_Sea_Access_Research_2026-11-10.md`: fast ice from March, 1.2 to 1.8 m, out to 60 to 100 km; no recorded midwinter voyage in Prydz Bay). Winter freight comes by highway alone. |
| **Not decided** | Nothing further on the sea leg. Still open from `DR-133`: the cargo split between direct sailing and the hubs; the further terminals; the Nella Fjord port's tier. |
| **Files** | `Locations/Infrastructure/Ports.md` L202 and `Cities/City_Relationship_Database.md` L495 (in place); the research file; the Zhongshan log and note. Nothing committed. |

## `DR-135` · ✅ **ZHONGSHAN KEEPS METAL: SATURN + METAL STANDS** *(2026-11-10)*

| | |
|---|---|
| **Developer, verbatim** | Shown each Element's spec (`Robot_Elementals.md` Metal and Magnetism) and the arguments for and against each in terms of Zhongshan's own findings: *"from among these options, I would say Metal, yeah"*. |
| **Recorded as** | **(1)** Zhongshan's Element is **Metal**, with **Saturn** as its Planet; the question left open in `DR-1` (L134, 2026-09-23) and deferred in `DR-130` item 15 is closed. **(2)** The one-word label stays provisional while the seven Elemental labels are under review (`DR-1`). **(3)** No re-derivation follows: the pass's Saturn + Metal readings (the Spine's §2.7 pairing, Phase 6's reading) stand as written; no check of the pass's earlier uses of the symbol is scheduled. |
| **Not decided** | The Elemental one-word labels (`DR-1`). |
| **Files** | `City_Symbolic_Substrate/City_Symbol_Assignments.md` (Zhongshan's row, in place); the Zhongshan note (H.2) and log; this log. |

## `DR-136` · ✅ **CASEY'S TWELVE QUESTIONS ANSWERED (`DEC-510` TO `DEC-521`): THE LANGUAGE DEFINITION IS NATIONAL; POINTERS ONLY; THE SUBNET IS A SHARED THING; THE PICKS AND THE INFRASTRUCTURE AND RELATIONSHIP FILES ARE USABLE; A PASS CAPTURES A PLACE AT ITS HEIGHT; A ROBOT RAISED IN A PREDOMINANTLY X POPULATION IS X** *(2026-11-15)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options, 2026-11-14/15: `DEC-510` *"(a) Yes, national (Recommended)"* · `DEC-511` *"(c) Pointer only (Recommended)"* · `DEC-512` *"(a) Yes (Recommended)"* · `DEC-513` follow-up *"Yes, confirm both"* · `DEC-516` *"(d) Hold it out of every finding (Recommended)"* · `DEC-517` *"(a) National definition (Recommended)"* · `DEC-518` *"(a) After Casey's run (Recommended)"* · `DEC-519` *"(a) At the end of Casey's run (Recommended)"* · `DEC-521` *"(a) Yes, at draft standing (Recommended)"*. In his own words: `DEC-513`, *"sure, we can use the inspiration-picks"*; `DEC-514`, *"I never actually said anything about cautioning English- or Japanese-derivative words, so I'm not really sure what you're asking"*; `DEC-515`, *"we're identifying the details of each location at its height, because then, we'll be able to figure out: A.) How it got there, and, B.) how it declined"*, then *"I would say Option (A), yes"*, then, on whether that meant no earlier-state comparison inside the pass, *"essentially, yes"*; `DEC-520`, *"I would say a combination of a, b, & d"*, then, on the reading offered, *"basically, pretty much. If a robot develops her/his culture within a predominantly `[X]` population, then that robot can reliably be considered `[X]`. There may not consistently be times when this is the case, and people (both robots and humans alike) make draw their influences from multiple cultures, depending on the situation"* (his "make" is read as "may"). |
| **Recorded as** | **(1) The language definition is national (`DEC-510`):** `DR-125` item 6 applies to every city, Casey included. **(2) Other passes' lines (`DEC-511`):** a line in another city's pass may only point to the shared thing's own record; the relation is taken from that record, at the city's lines in it. **(3) The subnet (`DEC-512`):** a city's parent subnet is a shared thing it is in, so lines about the subnet count as the city's own lines under `DR-131` item 3, less any clause grounded only in another city's lines; the subnet's regional framework stays reserved and its nickname stays a name only (`DR-13`). **(4) Evidence folders (`DEC-513`):** the inspiration picks, the `Infrastructure/` files and the city-relationship files are usable as evidence for Casey; `DEC-003` itself stays deferred for every other folder and city. **(5) The vocabulary note (`DEC-514`):** the "reviewer's reading" recorded under `DR-125` that the national-vocabulary caution covers English- and Japanese-origin words is **not the developer's** and is not adopted; no such caution is applied in Casey's naming. **(6) A pass captures a place at its height (`DEC-515`):** no earlier-state or Act 1 against Act 2 comparison runs inside a pass; how a place got there and how it declined is worked out afterward. Casey runs with no dated history. **(7) Casey's port line (`DEC-516`):** the relationship-database line at L170 stays out of every finding until the national question of `DR-125` item 9 is decided or the condition's own text is admitted to a Casey brief. **(8) Languages outside a city's supporting tier (`DEC-517`):** a national definition, to be stated by the developer once; each city then writes only its own form; not yet stated, and Casey runs provisionally, asking only what lies outside the tier at Casey. **(9) Sheets and index (`DEC-518`, `DEC-519`):** Casey's datasheets and Pre-Trip are corrected in one pass after its run; its research-log row goes into the log index at the end of the run, with the final counts. **(10) Robot ancestry (`DEC-520`):** a robot who develops her or his culture within a predominantly X population can reliably be considered X; this does not always hold, and both robots and humans may draw on several cultures depending on the situation, so a row states the predominant one and is not a claim of purity. For Casey, where no community holds a majority, a robot built there records the city's own distribution (the spec's copied human proportions); exile-era robots stand on `DR-11`; no other ancestry is stated until the national rule is recorded. **(11) The treaty draft (`DEC-521`):** Casey's arrival findings may rest on the Falkland Treaty draft's articles at draft standing, each dependent finding tagged [treaty draft] and listed. |
| **Not decided** | The national definition of the standing of languages outside a supporting tier (`DEC-517`); the national rule for robot ancestry (this ruling's item 10 is the principle, not the rule); the national question of `DR-125` item 9; `DEC-003` for every folder other than those named in item 4; whether the draft treaty is ever locked. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-510` to `DEC-521` marked ANSWERED 2026-11-15); `RUN_PROGRESS_Mirny_Review_then_Casey.md`; this log. Casey's pass files are not edited by this ruling: its Phase 2 already rests on the same figures and tags, and later phases read the entries. Nothing committed. |

## `DR-137` · ✅ **CASEY'S PHASE 3-10 QUESTIONS ANSWERED (`DEC-522` TO `DEC-544`): THE ASTEROID BELT + AIR; ROBOT SENSES VARY AND LEAN TO PLACE; A CHARGING ROBOT DREAMS; SILIGEL IS MINED, PROCESSED AND GIVES HEAT; GOVERNMENT AND JUSTICE WAIT FOR THE DCI; THE PEAK FIRST, THEN THE ROAD UP AND DOWN** *(2026-11-15)*

| | |
|---|---|
| **Developer, verbatim** | Walk-through of 2026-11-15, afternoon. `DEC-539`: *"We can go with the Asteroid Belt as settled, and insofar as the Robot Elemental, see if you can think of arguments both for- and against-, each for Air and Fire"*, then *"for Casey's Robot Elemental, I would say Air, yeah."* `DEC-523`: *"I think that might actually depend on the robot; it might not be fully uniform"*, then *"much like patterns in body dimensions, a robot's sensory specifications also derive in part and are partially influenced by needs and requirements of a particular community and location. [...] the particular requirements and needs of a particular culture and setting will influence what sorts of sensory specifications a robot will have."* `DEC-526`: *"that question is actually answered in the notes for the "Streetside Harmonies" novel [...] A robot can be in "flight mode", wherein she/he is aware of her/his surroundings, but in much "slower motion". Just as well, while a robot is charging, she/he is "dreaming" during that time."* `DEC-532`: *"to the extent that cold could cause such a degradation in structural integrity of a robot's gel brain and/or energy cell (i.e., heart), yes. We might need to do further research into what sort of science/physics is involved. My leaning is "probably"."* `DEC-536`: *"Siligel needs to be synthesized from raw minerals that are acquired via mining operations, so only a few cities have the geographical proximity to sources [...] they can be shipped to cities with processing infrastructure (purification, etc) to be able to turn those raw materials into siligel, and those cities with processing infrastructure perhaps may not necessarily be everywhere"*, then *"the robot's internal processing of siligel is exothermic."* `DEC-537`: *"The robot just needs to be able to have access to somebody who understands how to work on robots to achieve those longer lifespans. [...] It doesn't always have to be with the same person, although it certainly can be."* `DEC-538`: *"She certainly can carry the whole mix, but if a robot develops her personality and understanding within the context of a particular ethnic and/or cultural group, then she would be from that particular identity."* `DEC-530`: *"I wouldn't necessarily say "banned"; rather, just in the sense that we calculate, synthesize, and derive what a society is like at its peak. That way we can extrapolate how it got there, and then how it later declined. Also, it is additionally possible that a particular location may theoretically have multiple peaks, in which case, what we're doing is synthesizing an overall average, and then we'll work out the details later."* `DEC-533`: *"the governmental/justice-oriented sections will need to wait until after the DCI is fully complete, because these cities are populated by people from real cultures. [...] Different parts of the Tepenian Federation understand, approach, and handle concepts such as Justice, Law, Law Enforcement, etc. in different ways, depending on where their progenitor cultures come from"*, then *"once their regional approaches to Law Enforcement, Government, and so on have been established, then that will form the basis of how the entire nation, the entire Tepenian Federation, approaches a national framework of law, government, and justice."* `DEC-527`, after the maps were read against the traced highway data: *"That looks right, yes."* Every other question: *"everything else as you've recommended"* / *"go ahead and write as you've recommended."* The five follow-on edits: *"yes, go ahead with all five"*. |
| **Recorded as** | **(1) Casey's symbols (`DEC-539`):** **the Asteroid Belt + Air.** Mars (the earlier entry; not confirmed by Casey's Phase 10, `M-268`) and Fire (an earlier draft's) are superseded; Air read as the shelter of shared stillness inside, not as the wind. **(2) Robot senses (`DEC-523`):** the direction of a robot's wider hearing, whether she feels cold as discomfort, and whether her air sensing is smell **vary by robot**, and are **statistically weighted by the needs of her home community and setting**, the same rule as body type (Build): a tendency, not one sense per city, not an identity marker. Which way a place's robots lean is that place's own finding. **(3) Recharge (`DEC-526`):** a charging robot **dreams**; separately, **flight mode** is a low-energy state, aware of her surroundings in much slower motion, used to save siligel (the *Streetside Harmonies* notes, set on Earth in 2149, applied to robots generally on the developer's word). **(4) Cold death (`DEC-532`), in part:** cold kills a robot where it degrades her gel brain or energy cell past recovery; the developer's leaning is that it probably can; the science needs research, so no pass writes how or at what temperature. Running dry short of that is a rescue, not a death. **(5) Siligel (`DEC-536`):** raw minerals are **mined** (few cities lie near sources), shipped to cities with **processing** infrastructure (not everywhere), and finished siligel is shipped on to the rest; processing siligel is **exothermic**, so warmth costs siligel. **(6) The long-life tier (`DEC-537`):** it needs ongoing access to someone skilled in robot upkeep, not one particular person; several engineers over time, or one. **(7) Robot ancestry, individual (`DEC-538`):** a Casey-built robot can carry the city's whole mix; a robot who develops her personality and understanding inside one ethnic or cultural group is of that group (the individual form of `DR-136` item 10). **(8) The ULM writes the day's structure (`DEC-524`):** what the day is organized around, what it costs, when time is free, whom the rhythm fails; what people do in it, and human leisure, are written per city at the CST. **(9) The workforce convention (`DEC-525`):** counting every robot as workforce is the industry model's basis only. **(10) Phase 5's own-eras sub-question 5b (`DEC-530`):** not run inside a pass, as a matter of **order**, not prohibition: the pass derives the peak, and the road up and the decline are extrapolated from it later; **where a place may have had several peaks, the pass writes an overall average of its height, and the details come later.** Amended in `03_The_Phase_Spine.md` (the 5b heading line) and `00_RUNBOOK.md` (the comparison-instruments table, 5b row), in place, no line added. **(11) Government and justice (`DEC-533`, `DEC-535`):** **no pass writes a city's government form or its justice, law or law enforcement until the DCI is fully complete;** these differ by region according to how the progenitor cultures understood them; the order is the DCI's regional data, then each region's approach, then the Federation's national framework built on those. Until then a pass writes only where decisions fall and who is present. The industry file's justice reasoning has no standing as justice canon. **(12) "Dispatcher" (`DEC-544`):** write the function, never the title. **(13) Hwy 110 at Casey (`DEC-527`):** it runs **west** toward Mirny (true bearing about 260°) and passes the Denman Glacier **inland**, about 200 km south of the coast, per the developer's sketch as traced (`Reference/Images/Maps/working-stash/data/highway_geometry.csv`, about ±20 km); the coast west of Casey carries only the Relung Panen spur. Casey's spec L7 corrected from "NE" to "W". **(14) Casey's catalog and setting, as recommended:** wildlife present conditionally, never counted (`DEC-522`); air at the height "none sited here" (`DEC-528`); the intake's era open (`DEC-529`); a robot's death at Casey answered with the reserved mortuary question after the CST (`DEC-531`); the winter store's form open to Step 5 (`DEC-534`); descriptive working names kept as flagged placeholders (`DEC-540`); the held-things room admitted as a Casey place and role, its keeping left to Step 5, the berth house a candidate (`DEC-541`); the ice foot and tide crack conditional (`DEC-542`); the building links conditional as drift sites (`DEC-543`). |
| **Not decided** | How cold damages a gel brain and an energy cell, and at what point (research needed); siligel's three proposed classes and its composition; coolant and electric charge as separate inputs (shown in the novel notes, not separately ruled); which cities mine or process siligel; everything under item 11 until the DCI is complete; Casey spec L7's "SW → Concordia" (the true bearing is about 160°, south-southeast; not corrected, as only the "NE" was put to the developer); the straight-line segments in the map series (a later topography study, not started). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-522` to `DEC-544` marked ANSWERED, `DEC-532` ANSWERED IN PART); `City_Symbolic_Substrate/City_Symbol_Assignments.md` (Casey's row and the Mars and count lines, in place); `Worldspace/Robot_Biology_and_Culture/Robot_Physiology_and_Cultural_Practices.md` (one-line pointers in place; a new end section, "Rulings of 2026-11-15", so no cited line moves); `03_The_Phase_Spine.md` and `00_RUNBOOK.md` (one line each, in place); `Specs/Mirny subnet/Casey.md` L7 (in place); this log. Casey's pass files are not edited by this ruling; Step 5 carries the held-things room's admission and the siligel-heat consequence for the robot majority's winter. Nothing committed. |

> **`DR-137` follow-on, 2026-11-15, evening** — the developer approved the three offered edits (*"yes, go ahead with all three"*): Casey spec L7 "SW → Concordia" corrected in place to "SSE, true bearing about 160°"; `Siligel_Composition_Research.md` open question 6 marked answered in place (mined, then synthesized); `Corpus_Reference_Sheets/Robot_Physiology_Quick_Reference.md` given one-line pointers in place and a new end section, "Rulings of 2026-11-15". The "Not decided" row's spec L7 item above is therefore closed.

## `DR-138` · ✅ **RELUNG PANEN'S THIRTY QUESTIONS ANSWERED (`DEC-564` TO `DEC-593`): THE PICKS, `Infrastructure/` AND RELATIONSHIP FILES ARE EVIDENCE FOR EVERY CITY; THE PICKS ARE A FULL GENERATOR FOR EVERY CITY; THE HEIGHT IN THE CENSUS I ERA, NEARER ACT 1; THE GRID REACHES THE CITY; A ROBOT'S CHARGE DRAWS ON THE ELECTRIC SUPPLY (ASSUMED, TO BE RESEARCHED)** *(2026-11-16)*

| | |
|---|---|
| **Developer, verbatim** | Selections from written options, 2026-11-16 afternoon (the walk-through of `DEC-564` to `DEC-593`). In his own words: on the inspiration picks' role, *"the inspiration picks are usable as a full generator for every city. Some (possibly most) things may need to be adjusted for the local geology/geography/culture/practical-application/etc, some things might not be applicable at all, but all of the inspiration picks can be drawn upon for inspiration for each given Tepenian city. This is more applicable during the RWBEM stage (since that process is for figuring out what sorts of *other things* not previously mentioned/extrapolated/derived are also in a given city), but they can all be looked at during the ULM and the CST"*; on a robot's recharging, *"My assumption is that it's "Yes, nationally/universally", because of the Law of Conservation of Energy. This may require some research to settle conclusively"*; on the continental grid, *"yes it does, and the mechanisms may require further research"*. |
| **Recorded as** | **(1) Evidence folders, every city (`DEC-564`, `DEC-573`; settles `DEC-003` for these three folders):** the inspiration picks, the `Infrastructure/` files and the city-relationship files may ground findings in **every** city's pass; every other folder named under `DEC-003` stays deferred. A finding resting on them no longer needs a `[DEC-003 provisional]` tag; it cites the file and line. **(2) The picks are a full generator (`G7`) for every city (`DEC-589`):** all of a city's picks may be drawn on, each adjusted to the place's own geology, geography, culture and practical use, and some may not apply at all; they are used most in the RWBEM, and may be looked at in the ULM and the CST. **(3) The treaty draft (`DEC-565`):** Relung Panen's findings may rest on the Falkland Treaty draft's articles at draft standing, each tagged `[treaty draft]` and listed. **(4) Stale sheets (`DEC-566`):** corrected once, after Relung Panen's run; no `--write` rebuild; the run reads the live sources. **(5) Closed as settled by the run's own findings (`DEC-567` to `DEC-570`):** the held `DR-95`/`DR-96` edits were applied on 2026-11-03 (commit `612fdc4c`); the power figure has its source line (spec L260); the 71 further picks were tiered on 2026-11-03 (commit `48fb475f`); the Founding Register row (L65) governs the founders' wording. **(6) General, every city:** `DR-125` item 3's definition of "time that is your own" (`DEC-571`); `DR-131` item 6, no ice footprint term inside any city pass, added later in a Division of Industry sweep (`DEC-572`); `DR-125` item 4, the exile measure attached to no tier figure until the developer rules (`DEC-584`); the shape's narrower reading leaves out every built or ruled particular and institution and the industry-model lines, so the place itself is read against the place with its institutions (`DEC-590`). **(7) Relung Panen:** the population band is written **at the 4/5 line, both named** (`DEC-574`); both climate records are carried, each with its station, siting open (`DEC-575`); the live per-nation table governs the composition, the proximity-first method is not used, and any recompute waits for the post-ULM census review (`DEC-576`); **the founding "why" waits for the history stage and is not derived in the pass** (`DEC-577`); mixed spec lines keep the fact with the named clause struck (`DEC-578`); the read-spec's folding rule stands (`DEC-579`); extent is stated as figures with Band 5 only as a labeled reading (`DEC-580`); per-category labels are written as deferred by `DR-4` §4.2 (`DEC-581`); **the supporting tier is held open until the nation-to-language mapping is verified** (`DEC-582`); **the height is placed in the Census I era, nearer Act 1** (`DEC-583`); the outdoor belt is held out of every finding, and the siting is brought back to the developer after the terraforming and food files are read at their siting lines (`DEC-585`); the gulf airports' melt season is researched first, with no closure written (`DEC-586`); **what the one-door reasoning counts stays open** (`DEC-587`); a robot built here carries the general ancestry principle and its individual form only, no city-wide default (`DEC-588`); animals at the height are researched at Step 3 (`DEC-593`). **(8) Robots and power, national, PROVISIONAL pending research:** a robot's charge draws on the electric supply, on the developer's assumption from the conservation of energy (`DEC-591`). **(9) The grid:** the continental grid reaches Relung Panen at its height; the mechanisms need research (`DEC-592`). How this fits the height's placement in the Census I era, with Amundsen Tower completing around 2688, is left to that research. |
| **Consequence for the run** | Step 2 (`02_Spine.md`) was written with the picks aiming research only; before Step 3, a three-reader amendment piece profiles the picks as a generator and re-reads the shape, appended beside the spine, which is not rewritten (developer's choice, `DEC-589` follow-up). Steps 0 to 2 were written on recommended answers that this ruling changes in five places (the band, the founding why, the supporting tier, the Act placement, the one door); each later step carries this ruling, and the changes are listed in the run log (`Relung_Panen/09.5_Log.md`, RL-17). |
| **Not decided** | Where the outdoor belt lies; whether robots draw on the grid (research); the grid's mechanism and its fit with the height's era; the airports' operating months; the supporting-tier membership; the one-door question; whether animals are kept at the height; the national robot-ancestry rule for a city with no majority row. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-564` to `DEC-593` marked ANSWERED); `RUN_PROGRESS_Relung_Panen.md`; this log. No pass file is edited. Nothing committed. |

## `DR-139` · ✅ **RELUNG PANEN'S PLANET IS EARTH, SETTLED (`DEC-622`, IN PART); THE ROBOT ELEMENT, AIR OR WATER, STILL OPEN** *(2026-11-17)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-17 afternoon, in the walk-through of the run's questions: *"first, write Relung Panen's Planetary Symbol as the Planet Earth as being settled. Then, in terms of the Robot Elemental, between Air and Water, see if you can identify arguments both for and against, in terms of each"*. |
| **Recorded as** | **(1) Relung Panen's Planet is Earth, settled** (`DEC-622` option (e), its planet half; all three Phase 10 readers' determination, `04_Phase_10_Catalog.md` P10-35). It is no longer PROVISIONAL. **(2) The Robot Element stays open** between Air and Water (`DEC-622`, its element half; P10-36); the developer asked for the arguments for and against each before choosing. |
| **Consequence for the run** | Step 5's backstop (`DR-8a`; HF10-2) confirms the Planet as ruled and carries the Element as open until it is answered. No pass file is edited; Phase 10 stands as written. |
| **Not decided** | The Robot Element. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-622` marked answered in part); `RUN_PROGRESS_Relung_Panen.md`; this log. `City_Symbol_Assignments.md` is **not** edited during the run (its subnet tables hold other cities' pairs, which a one-location run does not open); Relung Panen's row is added once the Element is ruled, after the run. Nothing committed. |

## `DR-140` · ✅ **RELUNG PANEN'S WALK-THROUGH (`DEC-598` TO `DEC-623`): THE ELEMENT IS WATER (EARTH + WATER); FAITH, HOLIDAYS, FOOD, MUSIC AND EVERYDAY LIFE WAIT FOR THE CULTURAL SYNTHESIS IN EVERY CITY; THERE IS NO NATIONAL MUSIC FORM, MUSIC IS REGIONAL AND DERIVED AFTER THE DCI; THE LIT GROWING ROOMS ARE GLAZED; THE OUTDOOR BELT IS RE-SIZED AT THIS OASIS; A TEPENIAN-BORN HUMAN MAY BE RECOGNIZED AS HUMAN BUT NOT AS A PERSON** *(2026-11-17)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-17 afternoon, answering the walk-through by section. On the Element: *"I would say Water (unless you're able to suggest further arguments against)"* (the orchestrator offered two minor ones: one reader's move to Water was partly to avoid the other location's pair, which is no merit argument; and Water's "nothing is borne alone" sits slightly against kind dividing at the table, the night and the death; neither was judged to outweigh the choice). On `DEC-607`: *"This can be an interesting gray area, where a human can be, where upper earth can officially recognize such a person as being legitimately human and therefore having human rights, yet still not be recognized as a person."* On `DEC-609`: *"I would say glazed, definitely, and the city would be visible (unless you're able to think of reasons or specific contexts or specific situations where they would be windowless)"*. On `DEC-612`/`DEC-613`: *"Both of these, I think, require further study, research, discussion, and design & development for a decision"*. On `DEC-617`: *"No, absolutely not a national form first. Each one of these regions generally identified as subnets (although a subnet is an internet infrastructure, and the geographical locations are cultural regions). Still, even though they're robots, they are robots *who come from very different parts of the world* and would have different understandings of music, and those regional musical cultures and traditions would have to be derived after the DCI. - The music of the Mirny subnet would derive most heavily from Australian and Central Asian, most especially Mongolian, as well as Japanese and Korean traditions. - The music of the Mawson subnet would derive most heavily from Central Asian and West Asian, especially Western Russian traditions. - The music of the Halley subnet would derive most heavily from mainland European, Scandinavian, and to an extent, to a lesser extent, some Argentinian traditions. - The music of the Palmer subnet would derive most heavily from North- and Latin American traditions. - and so on and so forth. All of the various geographical regions are homes to cultures which derive from wildly different origins, and so they would have their own understandings of music and culture. So, there is absolutely ***NOT*** any one single national music style. It is possible that one might naturally emerge later on in the progression of the Second Interwar Period, but in pure terms, there is no national music form."* On `DEC-598`'s third point: *"the airport's "annual open schedule" depends on what makes the most in-world sense, given the actual climate"*. On `DEC-614`: *"This is an interesting idea and will require further research, design & development."* On `DEC-618`: *"agreed; this is a topic for the CST, and not the ULM"*. On `DEC-620`: *"that actually does make a lot of sense. I think we can use that"*. On `DEC-615`: *"first, record the gap, and then we'll need to do further research"*. On `DEC-594` to `DEC-597` and `DEC-605`: *"I need you to explain the situation with this to me."* |
| **Recorded as** | **(1) Relung Panen's Robot Element is Water** (`DEC-622`; with `DR-139`'s Planet: **Earth + Water**). **(2) Every city, the cultural synthesis first:** a city pass's own faith and holidays wait for the stage after the cultural synthesis (`DEC-610` (a)); its dishes, music, dress styles, games and slang wait for the cultural synthesis, the pass writing only what the place's conditions require and allow, function first (`DEC-611` (a)); a city's place on the glitch-coolant axis is the CST's, not the ULM's (`DEC-618` (a)). **(3) ⭐ No national music form** (`DEC-617`; neither recommended option): music, robots' included, is **regional**, by the cultural regions now called subnets, and is **derived after the DCI**; the developer's named sources (verbatim above) are its starting points; a national form may emerge later in the Second Interwar but none exists as such. **(4) Robots and power, national** (`DEC-604` (a)): a robot's charge is electric charge from the supply, and warming a cold cell to charge it also draws on the supply; **no rate or temperature written.** **(5) Robots after the signing** (`DEC-606` (a)): left open. **(6) A Tepenian-born human under the treaty** (`DEC-607`, a new reading): Upper Earth may officially recognize her as legitimately human, with human rights, and still not recognize her as a person; a gray area, its fit with the draft's articles left to the treaty work. **(7) The lit growing rooms are glazed, and the city is visible** (`DEC-609`); the orchestrator's contexts for windowless rooms are put back to the developer as a refinement, not a reversal. **(8) Relung Panen's facts:** the outdoor belt: this oasis's allocation is re-sized to what its rock can carry beside the city and lakes, the remainder redistributed among the regions or made ground (a national table edit after the run); who works it stays open, this city working the sections here an option (`DEC-603` (b) with (c); (iii) with (i)); the gulf airports: wait for the gulf's own record, December to February the working risk window, and the annual open schedule set by what makes the most in-world sense given the actual climate (`DEC-598`); animals: small, fully housed animals on the growing rooms' residues, insects and land-based fish beside the racks, wild birds at the margins (`DEC-602` (b) with (d)); the grid: a continental grid before the Tower, its regulation later; the city at the end of one long line with standby generation (`DEC-601` (a) with (c)); Algae Lake: the measured figures, no superlative (`DEC-600` (a)); the supporting tier: a national rule first on whether a co-official or widely spoken language counts, then the eight groups (`DEC-599` (a) then (b); the national rule itself still to be ruled); the kept year counts for more than kind (`DEC-619` (a)); robot hearing leans toward vibration through ice, rock and machinery, as a tendency (`DEC-620` (a)); no ordinary non-food export on the lines: the gap is recorded, then researched (`DEC-615` (a), then (f)); unsited places carry descriptive working labels, flagged (`DEC-623` (a)). |
| **Consequence for the run** | Step 5 carries every answer. Findings written on a recommended answer now confirmed stand. **Changed from what the run wrote:** Phase 2's silence on a Tepenian-born human (now the gray area); Phase 3's open night-sky and arrival sight (now glazed and visible); Phase 8's national request for a robot music file (now regional, after the DCI); the outdoor belt (re-sized here, still unsized); the Element (Water). Listed in the run log (`Relung_Panen/09.5_Log.md`, RL-43). |
| **Not decided** | Whether the lit racks go dark at the shared night (`DEC-608`: research); the shared stop's clock hour and whether anyone is awake through it (`DEC-612`, `DEC-613`: study, research, design); robot sustenance at cities that do not process siligel (`DEC-616`: research); a national holiday read against a city's own sky (`DEC-614`: research, design); whether the robot half is mostly built here (`DEC-621`: further investigation); the supporting tier's national counting rule (`DEC-599`); the airports' annual schedule (research, given the climate); `DEC-594` to `DEC-597` and `DEC-605` (explanation requested first). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (each entry marked); `RUN_PROGRESS_Relung_Panen.md`; `Relung_Panen/09.5_Log.md` (RL-43); this log. No pass file is edited. `City_Symbol_Assignments.md`: Relung Panen's row (Earth + Water) is added after the run. Nothing committed. |

## `DR-141` · ✅ **RELUNG PANEN'S LAST FIVE (`DEC-594` TO `DEC-597`, `DEC-605`) AS RECOMMENDED; THE GLAZED ROOMS REFINED (WINDOWLESS WHERE IT MAKES SENSE); A CITY-SCOPED RESEARCH SUPPLEMENT BEFORE STEP 5; ⭐ INDEPENDENT CONVERGENCE AMONG UNCONNECTED INSPIRATION PLACES IS EVIDENCE** *(2026-11-17)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-17 evening: *"I would say that all of the reasonings you have for windowless rooms are definitely applied in contexts and situations where it makes sense for them to be there, so we can write that as settled. Now, to address the Section 4 points, I would say agreed on all counts. Additionally, we can also write it as you recommend. Also, I think that if multiple places (with no connection to each other) do the same thing for the same reason, it would be a decent argument for that thing being something that happens in a city that gets inspiration from them."* |
| **Recorded as** | **(1) The lit growing rooms, refining `DR-140` item 7 (`DEC-609`):** glazed houses take the summer's unbroken sun; insulating screens are drawn across the glass on winter nights (heat loss, and the glow dimmed with it); stacked racks and the seed store are windowless, as are other rooms where the same reasons apply (the Antarctic indoor-growing precedent; stacked racks cannot use a window). **The city is visible, its glow seasonal:** brightest in the spring and autumn twilight, dimmed by screens in deep winter. **(2) As recommended:** `DEC-594` (a), every generator entry counted, with distinct facts shown beside the entries so that a shared root does not pass as weight; `DEC-595` (a), "Hawaiian dominant" held out of both counts until the supporting tier is verified; `DEC-596` (a), spare ground stays held until the national table gives the belt's re-sized figure here (`DR-140`); `DEC-597` (a), physical-site facts in the evidence files admitted in the bare reading, sentences about a built door left out; `DEC-605` (a) with (c), targeted research, and **a three-researcher supplement on this city's own open threads, run before Step 5** (the airports' yearly schedule given the actual climate, the gulf's own ice record, the missing ordinary export, the animals' details, and the other city-scoped threads left by Step 3 and Phase 10); national questions are researched outside the run. **(3) ⭐ Independent convergence, a method rule for every location:** when several inspiration places **with no connection to each other** do the same thing **for the same reason**, that is a decent argument that the thing happens in a city drawing on them. This sits beside item (2)'s `DEC-594`: places that share a root (one source, one diffused practice, one connection) count once; places that reached the same practice independently, for the same reason, each count as evidence. Connection must be checked, not assumed. |
| **Consequence for the run** | The supplement is the first piece of the 11-18 window, before Step 5; Step 5 then carries `DR-139` to `DR-141`. Item (3) is applied from the supplement on; the ULM runbook and the generator method record it at Step 9 (method changes are written there, with the run's other findings), so that no input file changes mid-run. |
| **Not decided** | The supplement's call cap (the orchestrator plans about 80 per researcher, within what remains of the session's limit). |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-594` to `DEC-597`, `DEC-605` marked; `DEC-609` refined); `RUN_PROGRESS_Relung_Panen.md`; `Relung_Panen/09.5_Log.md` (RL-44); this log. No pass file is edited. Nothing committed. |

## `DR-142` · ✅ **THE INPUT-VALIDATION QUESTIONS (`DEC-660` TO `DEC-672`) AS RECOMMENDED, EXCEPT `DEC-666` (SOURCE ERRORS FIXED NOW): 1,000 SEARCHES PER SESSION, SHARED; NO EARLIER-STATES CHECK INSIDE A PASS; THE TREATY CITED AT DRAFT STANDING FOR EVERY CITY; `19`'S NATIONAL FOOD FIGURES CITABLE AS NATIONAL CONTEXT**

| | |
|---|---|
| **Developer, verbatim** | 2026-11-18, *"in that case, let's go through your follow-up questions"*, then each answer chosen from the options put (recommended, except `DEC-666`: *"Fix now"*). |
| **Recorded as** | **General, every city:** **(1) `DEC-661`: the web-search budget is 1,000 calls per session, shared by every agent in it**; the sheets that say 200 are corrected. **(2) `DEC-669`, as corrected the same day: inside a pass, the differentiation check runs substitutes 3 and 4 only (real-world comparables; the generator-conflict method); substitute 1, "its own earlier states", is recorded as deferred to after the pass; substitute 2, "the nearest analogous location at another scale", reads another location and is not run in a pass (`Run_Modes_Warm_and_Cold.md` L127; it belongs to the terminal differentiation check)** *(corrected 2026-11-18 at the developer's word, "Only 3 and 4": the question as first put said "substitutes 2 to 4", the orchestrator's error, caught by the checker of the method edits)* (a pass captures a place at its height, `DR-136` item 6, `DR-137` item 10); fixed at its source (`04` III.4, Gate 6, the runbook's matching line) in one change, and the two shared sheets re-copied. **(3) `DEC-670`: every city may rest findings on the Falkland Treaty draft's articles, each tagged `[treaty draft]` and listed** (generalizing `DR-136` item 11 and `DR-138` item 3). **(4) `DEC-671`: the treaty sheet's pointer into one city's pass file is dropped**; the sheet keeps its own statement. **(5) `DEC-672`: `19`'s national food figures (§5, 2026-11-03) are citable as national context only; a city's own export or "feeds N" headcount stays not citable.** **(6) `DEC-667`: each city's README lists the Step −1 input contract and the round-record files**, applied to each city as its validation comes up. **Mawson:** **(7) `DEC-668`:** Phase 10 carries only the Calethina README L58 Mawson clause; `Formative_History.md` L5 is marked the superseded account, its post-war clauses cut. **Ariun Nuur:** **(8) `DEC-660`:** Step 2 reads `16` §23 L2349–2358 beside the first-pass row, saying which governs. **(9) `DEC-662`:** spec L219's bullet is excluded whole as DLC and gameplay scoping. **(10) `DEC-663`:** Step_0 L21's quotation is kept, flagged stale in its source and not an input. **(11) `DEC-664`:** Phase 5's flagged rows become the city's own citable lines, excluding clauses grounded only in another city's lines. **(12) `DEC-665`:** Phase 7's quotations kept, the headcount marked not citable, the 3.5× marked stale (≈ 3.8× live). **(13) `DEC-666`: the source-file errors are corrected now, before the run**, each recorded. |
| **Consequence for the run** | Ariun Nuur's run starts from sheets with these applied. Items (1) to (6) apply to every later city's validation and run. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-660` to `DEC-672` marked); `INPUT_VALIDATION_LOG_2026-11.md`; the files each item names. Nothing committed. Recorded 2026-11-18 12:32. |

## `DR-143` · ✅ **ARIUN NUUR'S STEP −1 AND STEP 0 QUESTIONS (`DEC-680` TO `DEC-707`) AS RECOMMENDED, EXCEPT TWO: THE DISTRICT'S SCIENTISTS ARE BOTH THE REAL STATION'S AND THE CITY'S OWN; THE COLD-RECORD MARKER MAY HONOR THE 1983 MEASUREMENT AS A RECORD THE SETTLERS FOUND AT THE STATION** *(2026-11-18)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-18, *"also, let's address the follow-up questions that you have for me"*, then each answer chosen from the options put: eight asked one by one (seven as recommended; `DEC-684`: *"Both"*), and the other twenty put as one list, answered *"#2 might be relevant, because it's possible that records may have been found at the station at the time that Tepenians settled the location. Other than that, everything else exactly as you recommend"* (#2 is `DEC-682`). |
| **Recorded as** | **Ariun Nuur:** **(1) `DEC-684`, the central district's name honors BOTH the real station's scientists and the city's own.** The city's own half is an act of the city's own and may ground findings (`DR-25`); the real station's half stays a naming fact only (`DR-28` D2), and nothing about identity follows from it. **(2) `DEC-682`, the cold-record marker:** its form is still produced at Phase 10, marked Proposed and rooted in the city's own lines; **the 1983 measurement is admissible as a record the settlers may have found at the station when they settled it** (inherited station logs, `DR-25`), so the marker may honor it as part of what the city inherited. *Orchestrator's reading, not the developer's words:* `DR-28` D2–D3 still bind, so the measurement is not the city's identity, core value or founding logic. **(3) `DEC-698`:** the height stays undated in the pass; the governing census figure dates to before ~2688 (±~20); the developer places the height. **(4) `DEC-700`, every city:** the national tower's name is a location name; readers and merge writers refer to it by its role, and copied source lines that carry it are marked EXEMPT. **(5) `DEC-703`:** enclosure is settled at Phase 1 from the spec's physical lines, assumed neither way. **(6) `DEC-697`:** the companion cold box's capacity and materials figures are cited qualitatively only, never as numbers, and the city's mean is never set against a figure. **(7) `DEC-681`:** the geneticist is not an input until her canon entry is read. **(8) `DEC-688`:** Census I governs; a small, specialized founding wave grew by later arrivals; the "cannot sustain" reason is struck as stale. **(9) `DEC-705`:** the city's power source is a gap, researched at Phases 1 and 5 before any energy finding. **(10) the rest, as recommended:** `DEC-680`, `DEC-683`, `DEC-685` to `DEC-687`, `DEC-689` to `DEC-696`, `DEC-699`, `DEC-701`, `DEC-702`, `DEC-704`, `DEC-706`, `DEC-707`, each as its entry in the decisions file states. |
| **Consequence for the run** | The pass proceeds as before on every item except (1) and (2), which widen what Phase 10 and the naming findings may use. Edits these answers approve, applied at the start of the next window and before Step 1's brief is frozen: the datasheet's missing exclusion rows (`DEC-692`) and in-place corrections (`DEC-704`); the step numbers in `Run_Modes_Warm_and_Cold.md` (`DEC-695`); the re-pin of `Disciplines/00b_General_Population_Discipline.md` (`DEC-707`). The file split (`DEC-690`) and the scan widening (`DEC-699`) are method changes for after the run. Step 1's readers carry this ruling. |
| **Files** | `Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-680` to `DEC-707` marked); `RUN_PROGRESS_Ariun_Nuur.md`. Nothing committed. Recorded 2026-11-18 15:54. |

## `DR-144` · ✅ **LAW 0-P — EVERY ITEM ON A LOCATION'S INSPIRATION-PICKS LIST IS RESEARCHED AND INCORPORATED, NOT ONLY THE TOP TIERS; TIERS SET THE ORDER AND THE WEIGHT, NEVER THE SCOPE** *(2026-11-19)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-19, during the Ariun Nuur ULM run: *"for inspirational picks, use the primary and secondary as well as supporting tiers for the fundamental core search and development. But still, check all of the materials because there tends to be some really valuable treasures in those listings that are not rated as high of priority. This is a lot more important in the RWBEM methodology rather than the ULM, but it is still applicable to the ULM."* Then: *"Codify as a law to incorporate the entire inspiration picks list items into the research. That's the whole reason why those items are on the list. I wouldn't have made that list if the results didn't matter."* On the runbook's copy: *"It's just a standing Law. Period."* |
| **Recorded as** | **Every location, every method (the ULM, the CST, the RWBEM):** (1) "The list" is the whole list: the official picks (`Cities/Inspirational-Influences.md`) and every row of the location's candidate list (`Reference/Real-World/Inspiration_Place_Research/candidates/<Location>.md`), developer additions included, whatever its tier and whether or not a tier was ever set. "Never adopted" or "low tier" is never a reason to leave a row out. (2) The primary, secondary and supporting tiers are the core of the search and development; they set the order and the weight, never the scope; every other row is still researched and its findings incorporated. (3) It binds every research step that reads the picks (ULM Step 3 and Phase 10 process B; the RWBEM, where it weighs most; the CST). A reading list that gives a reader only part of the pick list is a defect in the brief. (4) A full candidate list is about 80 items or more: give it its own research unit(s) with their own web budget, not a phase reader whose list already fills its context. **Recorded beside it (developer, 2026-11-19, not verbatim here):** solo road-travel music, the subnet-wide developer-added row, is not researched per city; it becomes its own topic of study after the CST, because it depends on people's cultures (`_LAW_0-P_COVERAGE_TRACKER.md`). |
| **Consequence for the run** | Supersedes `DEC-885`. In the Ariun Nuur run, Phase 10 added a no-web reading check of the 85 candidate rows (Phase 10C) and then web research on every row in three sub-units (Phase 10R2, `DEC-888`); the catalog's pick-incorporation sections give every row a disposition (`04_Phase_10_Catalog.md`). **Known consequence (developer, 2026-11-19):** the Mirny subnet's other passes were researched on the official picks only and are to be re-run; their scope and schedule are the developer's (`_LAW_0-P_COVERAGE_TRACKER.md`). |
| **Files** | Project `CLAUDE.md` (LAW 0-P, 2026-11-19); `00_RUNBOOK.md` (its own section at the end, 2026-11-19; a pointer at Step 3 §3.3, 2026-11-20); `03_The_Phase_Spine.md` Phase 10 process B; `Cities/Research_Logs/README.md`; `Real-World_Basis_Extrapolation_Method.md`; memory `feedback_inspiration_picks_core_tiers_check_all.md`. Nothing committed. Recorded 2026-11-20. |

## `DR-145` · ✅ **LAW 0-P AMENDED: EVERY ULM RUN RESEARCHES EVERY PICK FULLY; TIERS DECIDE ONLY HOW PROMINENTLY A PICK FIGURES IN THE PLACE. THE ULM NEVER USES THE GRAPH TOOL. ARIUN NUUR'S CLOSING QUESTIONS (`DEC-1057`, `DEC-1080`, `DEC-1097`, `DEC-1098`, `DEC-1102`, `DEC-1105`) AND ITS 95 ERRATA** *(2026-11-20)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-20, after the Ariun Nuur run's Step 10, answering the orchestrator's closing list. On the method changes before the next run (`DEC-1102`): *"Definitely update `DEC-1102` so that every single ULM run fully and thoroughly researches all of the inspirations picks (***all*** of them). I don't want to have to go through this again."* On the unbanded memory files (`DEC-1097`): *"Make a note of that so that we can address it when the time comes."* On the graph tool (`DEC-1098`): *"Agreed. Edit the instructions so that the ULM never uses the graph tool, so that we don't have to decide this every time."* On retiring the run's memory-index band notice (`DEC-1105`): *"Agreed."* On LAW 0-P: *"Edit `LAW 0-P` so that every single ULM run fully and thoroughly researches all of the inspirations picks (***all*** of them). The "tiers" only determine how prevalent they appear in a place, but the data-topics themselves should still be thoroughly researched."* On applying Step 7's 95 errata: *"Sure, go ahead."* On whether a Review Panel position that cannot be cast may still be voiced (`DEC-1057`): *"Sure. It's always possible for archetypes to have opinions and observations about some particular place without actually having to live there."* On the pointer line beside the MASTER tracker's older lines (`DEC-1080`): *"Sure, go ahead."* On the panel's "lovable, not yet shown": *"That's fine. We'll address that when the time comes."* |
| **Recorded as** | **(1) LAW 0-P amended (amends `DR-144` item 2):** every ULM run fully and thoroughly researches every pick on the whole list (the official picks and every candidate row). **The tiers decide only how prominently a pick figures in the place, never how thoroughly it is researched**; a low tier means a smaller presence in the place, never a thinner search. This is also the answer to `DEC-1102` as the developer framed it. The specific drafted method changes that `DEC-1102`'s recommendation listed (`M-417`, `M-418`, `M-419`, `M-421`, `M-425`, `M-433`, `M-439`, `M-442`, `M-443`, `M-445`, `M-450`) were not ruled on one by one and stay proposed. **(2) The ULM never uses the graph tool (graphify), warm or cold** (answers `DEC-1098`; for the ULM it supersedes the warm-run allowance in project `CLAUDE.md` and `DR-6`'s framing). Other methods' warm passes are unchanged. **(3) `DEC-1097` deferred by the developer:** the memory files that name the next run's subject without a band are to be addressed before that run (week of 2026-11-29). **(4) `DEC-1105`:** the Ariun Nuur band notice is retired from the memory index. **(5) Step 7's errata (`07_QA_Gates.md` §3, ERR-1 to ERR-95) are approved for application.** Several offer alternatives ("or …") and cite lines that other records cite, so they are applied as their own unit, not in this record. **(6) `DEC-1057`, against the recommendation:** a Review Panel position that cannot be cast in the place may still be voiced, as an archetype with opinions and observations about the place without living there. Ariun Nuur's objection count is therefore **49** (`09_Record.md` gives it under both answers). Its copy into `00f` waits for the methodology commit. **(7) `DEC-1080`:** one dated pointer line is appended to the MASTER tracker after its latest status line; no older line is rewritten. **(8)** The panel's "lovable, not yet shown" is left for the CST. |
| **Why item (6) (developer, verbatim, 2026-11-20)** | *"Part of the reason for archetypes having opinions about places they don't live in is that in the game, it could theoretically apply to characters having opinions about cities that they don't live in, and perhaps why they would like to live there or why they would refuse to live there. Another possibility is that it could help seed the formative process of particular places having opinions about other particular places, in the sense of stereotypes that may exist about particular communities of people. Another possibility, even still, is that it could inform people from one particular region where an archetype is commonly present may interact with people of another region where no such archetype exists. I'm sure that there may be all sorts of still-other additional possibilities and/or possible applications that I simply haven't thought of."* **Recorded as (orchestrator's reading, confirmed by the developer the same day: *"Oh no, cross-city material is definitely a task for much later. We're not doing that now."*):** an outsider archetype's voice is kept as data about **this** place: why someone would want to live here or refuse to, and how a person shaped by that archetype would meet the people here. Inside a city's run it names no other city (the ONE LOCATION law). Using these voices to seed what places think of each other, including stereotypes between communities, is a cross-city use, so it belongs to the later terminal stage, not to a per-city pass. |
| **Files** | Project `CLAUDE.md` (LAW 0-P's tier bullet; the graphify exception); `00_RUNBOOK.md` (the Step 3 pointer, L2615; the run-modes row, L3189; the LAW 0-P section at the end); `03_The_Phase_Spine.md` L1154; `Cities/Research_Logs/README.md` L40; `Real-World_Basis_Extrapolation_Method.md` L73; `_LAW_0-P_COVERAGE_TRACKER.md`; `HANDOFF_Casey_Full_Pick_Research_2026-11-20.md`; memory `feedback_inspiration_picks_core_tiers_check_all.md` and `MEMORY.md`; `MASTER_Process_Tracker.md`; `DECISIONS_NEEDED_FROM_DEVELOPER.md` (the six entries' headers). Each edit to a cited line was made in place on that line. |

## `DR-146` · ✅ **ALL OF THE INSPIRATION PICKS, NOT ONLY THE ONES WITH TIER LABELS; AND ANY ULM RUN, FOR ANY CITY, MAY TAKE MORE THAN ONE SESSION FOR THE WEB-SEARCH ALLOTMENT TO RESET. RIGHT OVER QUICK** *(2026-11-25)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-25, on the Kunlun handoff: *"Remember, research \*all\* of the inspirational picks, not just "the ones that have labels". \*\*\*ALL\*\*\* of them. Also, it's perfectly okay if \*any\* ULM run for \*any\* city requires more than one session in order to reset the web search allotment. I don't want these results "quickly". What I want is for you to get it \*right\*. If that ends up taking longer, then that's fine."* |
| **Recorded as** | **Every city, every ULM run (restating LAW 0-P, `DR-144`, `DR-145` item 1, with the developer's emphasis):** (1) **every** row of the location's pick list is researched: the official picks and every candidate row, **including rows with no tier set, rows in an unreviewed batch, and rows whose subject also appears on another location's list** (researched on this location's own terms; the other location's name is never carried into an input). Tier labels, review status and "never adopted" never shrink the list. The only rows not researched are those the developer has ruled out by name (today: the subnet-wide solo road-travel music row, its own study after the CST, rulings of 2026-11-19 and 2026-11-20). (2) **A ULM run may take as many sessions as the web-search allotment requires.** When the budget runs short, the run stops at a unit boundary, records where it stopped, and continues in a fresh session; **it never thins, skips, merges or shortens a unit, a round or a list to fit a session.** (3) **Length is not a cost to manage:** getting it right governs (LAW 0, LAW 0-R). |
| **Consequence for the run** | Kunlun (from 2026-11-29): all 93 unresearched rows (#5 to #97) researched in the run at full depth, across as many sessions as needed; `HANDOFF_Kunlun_ULM_2026-11-29.md` updated the same evening. Applies equally to Casey's and the other Mirny cities' whole-list research. |
| **Files** | `HANDOFF_Kunlun_ULM_2026-11-29.md`; this log; memory `feedback_inspiration_picks_core_tiers_check_all.md` and a new `feedback_ulm_runs_may_span_sessions.md`. Nothing committed. Recorded 2026-11-25 17:51. |


## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-29, session 4 of the Kunlun run, answering the re-displayed questions: *"- For Item A.1: use the industry sheet's §22 (26.2% mandated, 43.6% free., etc.)"* · *"- For Item B.2 (Were there ever humans at the founding): I actually had an idea about this earlier today while I was thinking about the processes. I jotted down some rough, rudimentary notes about the formative shape of this idea at in the `/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/unorganized_ideas.md`. Once you've checked that, I'll add that in that early time period, there were humans who joined the robots in establishing the comms location at Kunlun, and many of the humans died (due to various causes, mostly altitude sickness, but also lack of supplies, etc.). Those humans were later buried at what eventually became Kunlun, and there may even be a monument to them commemorating their sacrifice for the good of the country."* · *"Everything else, you can go ahead and write exactly as you've recommended."* **The note the developer pointed to** (`Cities/unorganized_ideas.md` L1, written 2026-11-29, verbatim): *"In the very early beginning stages, at the early beginning period of the country, Kunlun was initially re-identified, found and located, and used as a comms node via collaboration between Australians and Sinians (i.e., Chinese), due to its extreme high altitude and positioning for radio and other communications."* |
| **Recorded as** | **Kunlun only.** **(1) The labor figure** (`DEC-1167`, `DEC-1192`): **§22 of the industry sheet (`16`) governs: 26.2% mandated, 43.6% free**, with the national Half B figures (mandate 0.0%, free 69.8%) quoted beside it as the national accounting only. §22 is read at its source (back-check REQ-7) before the Step 2 amendment writes from it; no phase writes the city's function as unordered or its free share as 69.8%. `DEC-1192` is answered as recommended; `DEC-1167` against its recommendation. **(2) Humans in the early period** (`DEC-1118`, against its recommendation "robots only, from the founding"; it also changes `DEC-1120`): (a) in the country's very early period, Kunlun's site was found again and used as a communications node, for its extreme altitude and its position for radio and other communications, through a collaboration between Australians and Sinians; (b) humans joined the robots in establishing the communications location there; (c) many of those humans died, mostly of altitude sickness, and also of a lack of supplies and other causes; (d) they were later buried at what became Kunlun; (e) **possibly** a monument commemorates their sacrifice for the good of the country (the developer's "may even be": recorded as possible, not settled; `DEC-1199`). **Unchanged:** the city at its height is robot-only, 0 humans at Census I, by settled protective policy; human presence there is forbidden as a protective safety measure; the Founding Register alone names founders (`DR-19`), and whether the note's Australians change Kunlun's Register row is asked, not assumed (`DEC-1197`). **(3) Every other Kunlun question, `DEC-1110` to `DEC-1196`, is answered as recommended**, including the corrections to canon files that the recommendations place after the run. |
| **Consequence for the run** | **The Step 2 amendment** (before Step 3, once the 93 pick rows are done) takes up both exceptions, beside the back-check's seven handed rows. **From (1):** CF-4 (a national need with no national mandate), row 13's third order, row 19's free share, reading F's "chosen" half, the plain statement under the named axis and the Phase 3 handoff are re-read against §22 at its source; the axis sentence itself names no mandate and is not reopened by this item. **From (2):** G4 gains admitted lines for "under what constraint" (the altitude, for the humans) and "without what" (supplies); CF-7 (altitude as the founders' constraint against "a robot is unaffected") is re-read as two objects, the early humans and the robots; spec L91's "no human population has survived" and L179's constraint sentence are re-read as statements about the early humans rather than conflicts; the human burial ground is a place in the city at its height; the protective ban gains a history behind it. **Dates, numbers, names and the detailed history still wait for after the ULM (`DR-16`)**; the robots' own disposal of the dead stays reserved (contract row 34). **After the run:** the approved corrections (census text, the spec's nation count, climate notes and wind wording, the datasheets, the climate data period, the robot and treaty sheet notes, the runbook's file count, the industry sheet's status header) are applied once the run ends; no spec, census, datasheet or sheet is edited mid-run. The spec's human-founding passages are revised to match (2) at the same time. |
| **Background the developer pointed to** | 2026-11-29, the same evening: *"for additional background as to why I came up with the idea for the early rudimentary comms node at Kunlun, have a look at"* map 13 (`Reference/Images/Maps/working-stash/out/13_Comms_Meta_Nodes.png`), and the earlier comms-network research (`Locations/Towns/Open_Research_Topics.md`, 2026-10-04). Its topic 1 is the developer's idea that the weather-station comms posts along 52–144°E were renovated first mostly by Australians, then Sinians and Kazakhs, with the national network starting from Australian radio practice ("Not a ruling" there); three of the 36 posts have Kunlun as their nearest city. Summarized, with a physics point for Step 3 to check (the site's geomagnetic position and what "positioning for radio" rested on), in `Cities/Research_Logs/Kunlun_Research_Log.md` Entry 2. Background only: it adds no ruling beyond items 1–3. |
| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1110` to `DEC-1196` marked answered; follow-up questions `DEC-1197` to `DEC-1202` filed, PROVISIONAL); this log; `RUN_PROGRESS_Kunlun.md`. `Cities/unorganized_ideas.md` left as the developer wrote it. Nothing committed. Recorded 2026-11-29 16:51. |


## `DR-148` · ✅ **KUNLUN'S FOLLOW-UPS ON THE EARLY HUMANS (`DEC-1197` TO `DEC-1202`) AS RECOMMENDED, EXCEPT TWO: THE MONUMENT'S DETAILS WAIT UNTIL WE KNOW HOW THE ROBOTS HANDLE DEATH; AND THE PASS'S SUBJECT IS THE "POST-MORTEM APPARATUS", INCLUDING HOW THE ROBOTS GIVE THE HUMANS WHAT THEY THEMSELVES CONSIDER A PROPER, DIGNIFIED, RESPECTFUL BURIAL** *(2026-11-29)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-29, session 4 of the Kunlun run, answering the six follow-ups to `DR-147`: *"- for Item 3, I think perhaps it might be better if we hold off on the exact details until we've identified exactly how it is that these particular cultures of people (really, robots, to be more accurate) would handle death."* · *"- for Item 4, I would say more the "post-mortem apparatus", because that would include whatever possible means the robots would actually give the humans what, from their own perspective, they would consider a "proper, dignified, respectful burial"."* · *"Everything else, you can go ahead and write exactly as you've recommended."* (Item 3 was `DEC-1199`, the monument; item 4 was `DEC-1200`, how much of the early humans goes into the pass.) |
| **Recorded as** | **Kunlun only.** **(1) The monument** (`DEC-1199`, against its recommendation): its existence, form and details are **held** until it is identified how these robots' cultures handle death. Nothing is written about a monument meanwhile. **(2) The pass's subject** (`DEC-1200`, refining its recommendation): the "post-mortem apparatus", the whole of what the city's robots do for the dead early humans, **including whatever means they use to give those humans what the robots, from their own perspective, consider a "proper, dignified, respectful burial"**. The standard is the robots' own, not one taken from a human culture. Its specifics rest on the same identification as (1). The burial of the early humans at what became Kunlun stands (`DR-147` item 2); numbers, dates, names and the detailed course of events still wait for the histories (`DR-16`). **(3) As recommended:** `DEC-1197` (the communications-node period came before the city's founding; Kunlun's Founding Register row stands unchanged); `DEC-1198` (the humans who died were of the two collaborating stocks, Australian and Sinian, written as ancestry only, never as a national trait; no one named); `DEC-1201` (the early deaths are the experience behind the ban on human presence, which stays a safety measure, not a memorial or a punishment; its legal form waits for the DCI); `DEC-1202` (spec L215's "altitude medical infrastructure" still not used in-run; revised after the run to match `DR-147`). |
| **Consequence for the run** | How the robots handle death was reserved at Step −1 (contract row 34: "write around it; do not invent the mechanism"), and the national question of how the dead are handled is open in the robot physiology file (frame G0-18, AS-12). **Where and when that is identified is asked, not assumed (`DEC-1203`).** Until it is answered, the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form, and invents no mechanism, rite, place layout or monument. The Step 2 amendment and the phases carry (2) as the frame for anything written about the early humans' dead. |
| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1197` to `DEC-1202` marked answered; `DEC-1203` filed, PROVISIONAL); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:06. |

## `DR-149` · ✅ **HOW KUNLUN'S ROBOTS HANDLE DEATH (AND SO THE EARLY HUMANS' POST-MORTEM APPARATUS AND ANY MONUMENT) IS SOLVED LATER: AFTER THE DCI IS FULLY COMPLETE, FOR THE HUMANS AND FOR ITS HUMAN-TO-ROBOT TRANSLATION** *(2026-11-29)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-29, session 4 of the Kunlun run, answering `DEC-1203`: *"Definitely Option (a). This is a problem to solve later, after the DCI has been fully completed, not only for the humans, but also the human-to-robot translation DCI results."* |
| **Recorded as** | **`DEC-1203` option (a), with the timing set by the developer.** How these robots handle death is **kept reserved in this run** and **solved later, only once the DCI is fully complete, both its human results and its human-to-robot translation results.** That timing governs where option (a)'s own text said "after the cultural synthesis, with faith and holidays": the work waits for both DCI results. Nationally first (the open question in the robot physiology file), then for Kunlun on its own terms. **What waits on it:** the post-mortem apparatus for the early humans (`DR-148` item 2) and any monument (`DR-148` item 1). **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands). *Scope as stated: the problem itself; this entry records no rule for other cities' passes.* |
| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |

## `DR-150` · ✅ **KUNLUN'S `Kunlun_K11` GETS ONE GAP-FILL RESEARCH ROUND (`DEC-1204` (a)), RUN BEFORE ITS STAGE A PIECE** *(2026-11-30)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-30, session 4 of the Kunlun run, answering `DEC-1204` through the question dialog: *"Run the gap-fill (Recommended)"* (the option described as one more research round on K11's six picks, aimed at the open items with new angles, other languages and archived copies of pages that refused). |
| **Recorded as** | **`DEC-1204` option (a).** One gap-fill round for `Kunlun_K11` (rows #58, #59, #60, #67, #96, #97), logged as `Kunlun_K11` R3, briefed with both earlier rounds' NOT FOUND lists, open threads, dead ends and refused pages, and told to use new angles and languages; it is folded into `Kunlun_K11`'s Stage A piece (`build_stageA.py` adds an R3 file when present). **One part of the option's text is not applied:** "archived copies of the refused pages". The orchestrator wrote that phrase into the option, and it conflicts with the standing research rule (refusals are page-level; a refused page is never requested again by any route, and is listed as WANTED instead). The round's prompt therefore forbids archive copies and asks for the refused pages to be listed under WANTED. *Flagged to the developer in the same session; if the developer wants archived copies used, that is a change to the standing research rule and is asked separately.* |
| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1204` marked answered); this log; `RUN_PROGRESS_Kunlun.md`; `Kunlun_Run_Briefs/pick_research/Kunlun_K11_R3_prompt.md`. Nothing committed. Recorded 2026-11-30 11:28. |

## `DR-151` · ✅ **KUNLUN'S STEP 2 AMENDMENT IN TWO STAGES (`DEC-1205` (a) WITH ITS ADDENDUM) IS CONFIRMED AS RUN** *(2026-11-30)*

| | |
|---|---|
| **Developer, verbatim** | 2026-11-30, session 4 of the Kunlun run, after the amendment was written: *"1.) sure, that works"* (answering the orchestrator's request to confirm `DEC-1205` option (a), as run). |
| **Recorded as** | **`DEC-1205` option (a), with its addendum, confirmed after the fact.** The whole-list G7 amendment ran in two stages: *Stage A*, one three-reader piece per research unit (17 unit profiles, `02.1_G7_Unit_<unit>.md`); *Stage B*, in two levels: *B1*, six three-reader group syntheses (`02.2_G7_Group_<n>.md`), and *B2*, the amendment proper (`02.2_Step2_Amendment.md`). Every reader read whole files; nothing was thinned to fit. **The cost estimate is corrected by measurement:** a Stage A piece ran about 1.4 M agent tokens; the amendment as a whole was most of day 2's about 42.3 M logged agent tokens (`TOKEN_LOG_Kunlun.md`). *Scope as stated: Kunlun's run; whether later runs use the same design is not ruled here.* |
| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1205` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Recorded 2026-11-30 14:06. |

## `DR-152` · ⭐ **THE WEEKLY ALLOTMENT BUDGET: A ULM CITY RUN USES ABOUT 60% OF A WEEK (UP TO ABOUT 65%); THE OVERPROCESSES TOGETHER ABOUT TWO-THIRDS** *(2026-12-02)*

| | |
|---|---|
| **Developer, verbatim** | 2026-12-02, after Kunlun's day 4 (meter 93%): *"I'd like to set up the long-term schedule so that during any ULM process on a particular specific city (as in an actual proper ULM run), that ULM process uses up approximately roughly 60% of any particular given week's weekly model allotment meter. If it goes over by a little bit (for example, let's say 5%), that's perfectly fine. I would just like to keep it around 60%. The reason for this is that there are actually a multitude of other processes that we need to be able to run while the main Overprocesses are in progress."* … *"So I'd like the Overprocesses to use approximately two-thirds of the total weekly model so that there's enough remaining space to do the rest of the processes comfortably."* (The other processes: the daily Long-Term Progress pieces, the Overprocesses in the ArchiveVault catalog plus IEST, and the vignettes, which run on Fable.) |
| **Recorded as** | **A pacing rule, binding on every ULM city run from now on.** (1) A run's share of each allotment week is about 60%, up to about 65%. (2) The Overprocesses together take about two-thirds; the remaining third is kept for everything else. (3) The budget is per week and a run is not: a run pauses at the next piece boundary once the week's share reaches about 60% and resumes after the reset; runs may span weeks (`DR-146`). (4) **The budget never thins a run**: LAW 0, 0-R and 0-P stand; it changes when the work runs, not how much of it is done. (5) Measured by the run's token log at the measured rate (about 1.5 M logged agent tokens per point, orchestrator not included), checked against the developer's meter readings; ask for a reading at about 85 M logged agent tokens in a week. *Orchestrator's projection, not ruled:* Kunlun used 93% of one week through Step 8, so a run of its size spans about 1.6 weeks, and about 33 remaining cities would take about a year at this pace. |
| **Files** | `Dev-Road-Map/Long_Range_Schedule.md` (new section "The weekly allotment budget"); this log; `RUN_PROGRESS_Kunlun.md`; memory. Nothing committed. Recorded 2026-12-02 11:35. |
