# Reader C — T8 Round 1, Kunlun Step 2 amendment, Stage A: G7 profile of unit Kunlun_K08

*Reader C of three. Frozen brief: `Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_Kunlun_K08.md`. Numbering from 201 in every
series. Status: PROPOSED. Nothing here is declared complete or ready; every recommendation is PROVISIONAL until the developer rules.*

## 0 · Reading log
- (started 2026-11-30) brief read in full.
- List file read with Read: 7 entries (a phantom blank 8th display line only). Brief and list agree on all 7 entries and spans.
- Entry 1 (runbook) read: span 2540-2568 (one Read), span 2614-2624 (one Read). Admitted set 29 + 11 = 40 lines. First line 2540 "# Step 2 — Build the spine"; middle position 20 = line 2559 "   > other quarantined them. **Never report..."; last line 2624 "it.**" (checked with sed: no leading spaces).
- Entry 2 (generators) read: four spans, one Read each (106-124, 240-309, 357-424, 571-636). Admitted set 19 + 70 + 68 + 66 = 223 lines. First line 106 "# 2. The generator stack"; middle position 112 = span 3, 23rd line = line 379 "A location's function is what it is *for*..." (sed-checked); last line 636 blank (sed-checked).
- Entry 3 (spine) read whole in two Read pages (1-385, 386-end). Read reports 763, but wc -l = 762 with a trailing newline, and sed shows line 762 = the SP-24 row and line 763 empty: the 763rd is the phantom line. Count 762. First line 1 "# Kunlun — ULM Step 2: the spine..."; middle (762+1)//2 = line 381 "     conditions their work needs.** On the cost-dominant..." (sed-checked, five leading spaces); last line 762 "| SP-24 | **The EXEMPT mark on entry 10's..." .
- SELF-CORRECTION (recording law): while locating the 762/763 discrepancy I ran one `grep -c $'\r'` on entry 3 (a count of carriage returns; result 0). The brief forbids grep on any file. It returned a count only, no content, and nothing in this output rests on it; recorded here and in RF-206 as a breach, not repeated. Thereafter `sed -n 'Np'` and `wc -l` only.
- Entry 4 (unit input) read whole: 11 lines (wc -l 11, trailing newline). First line 1 "# Research unit `Kunlun_K08`: Kunlun, candidate list..."; middle (11+1)//2 = line 6 "- **#42** Harvard College Observatory plate stacks..."; last line 11 "- **#47** Imperial Astronomical Bureau (Qintianjian)...". Six picks, rows #42 to #47.
- Entry 5 (R1) read whole in three Read pages (1-230, 231-450, 451-end): 661 lines (wc -l 661, trailing newline). First line 1 "# Kunlun_K08 — Inspiration place research, Round 1"; middle (661+1)//2 = line 331 "| 15 | Hven after Tycho 1597 1601 Uraniborg demolished..." (sed-checked); last line 661 "- **Self-corrections logged:** pick 42 search count..." (sed-checked). The slang file R1 names is not on the list; not opened.
- Entry 6 (R2) read whole in five Read pages (1-120, 120-249, 250-389, 390-514, 515-end; a first whole-file Read was refused by the tool for size and returned no content): 610 lines (wc -l 610, trailing newline). First line 1 "# Kunlun_K08 — Inspiration place research, Round 2"; middle (610+1)//2 = line 305 "| 24 | Hvens vävstuga Tunaboden Ven vävning..." (sed-checked); last line 610 "- **Self-corrections logged:** the pick 43 search table..." (sed-checked). The R2 slang file is not on the list; not opened.
- Entry 7 (rulings) read: span 2095-2121, one Read. 27 lines. First line 2095 "## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2..." (sed-checked); middle position 14 = line 2108 "| | |" (sed-checked); last line 2121 "| **Files** | `Cities/Research_Logs/DECISIONS_NEEDED..." (sed-checked).
- The graph hook fired on Read calls (worded "may be STALE … prefer `graphify query`") and once on Bash (worded "MANDATORY"); disregarded under `DR-145` item 2 with `DR-6` (REQ-203).
- PROOF fields compared read-only against the sources with `sed -n 'Np'` before handing back (all seven entries).

---

## Canon opened

| Entry | File | Admitted span | Status |
|--:|---|---|---|
| 1 | `Universal_Location_Methodology/00_RUNBOOK.md` | 2540–2568, 2614–2624 (40 lines) | ✅ OPENED, one Read per span |
| 2 | `Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md` | 106–124, 240–309, 357–424, 571–636 (223 lines) | ✅ OPENED, one Read per span |
| 3 | `…/Mirny_Subnet/Kunlun/02_Spine.md` | FULL (762 lines) | ✅ OPENED |
| 4 | `Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K08.md` | FULL (11 lines) | ✅ OPENED |
| 5 | `Cities/Research_Logs/Kunlun_K08_Inspiration_Place_Research_R1.md` | FULL (661 lines) | ✅ OPENED |
| 6 | `Cities/Research_Logs/Kunlun_K08_Inspiration_Place_Research_R2.md` | FULL (610 lines) | ✅ OPENED |
| 7 | `Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md` | 2095–2121 (27 lines) | ✅ OPENED |

- **REFUSED:** none. **n/a:** none. **Brief and list agree** on the seven entries and their spans; nothing to govern.
- **Not opened:** the two slang files the rounds name (not on the list; slang is kept out of place files by rule); the step −1 contract,
  the frame, Step 1, the spec, the industry sheet and its §22, the candidate and official pick lists beyond this unit, every other
  unit's files, the symbol files, `Test_Runs/`, the memory folder, the graph output.
- **Exposure.** The rulings span names the developer's notes, the two collaborating stocks of the early period and another
  location's name in a background clause (read as national canon only; nothing carried; "another location: not used"). The rounds name
  many real-world places, all of them the picks' own sites or real-world comparables; none is carried as a Tepenian location. No
  research line names Kunlun's real-world site.
- **Generators used:** **G7 only** (the Step −1 contract's G7 row, `00.1_Step_MINUS-1_Input_Contract.md` L250, as the spine cites it at
  its L88; the contract itself is not on this list and was not opened). Every quadrant contribution below is a G7 contribution, read
  against the spine's own G2, G3, G4, G5 and G8 rows only as the spine states them.

**A standing caution that governs the whole profile (RF-203, RF-204).** (1) This unit's picks were drafted as parallels to the
function: the input's own heading is "sky catalogs and historic observatories that built them" (entry 4 L1), drafted from general
knowledge (L4). So any contribution that only restates keeping records **counts once with G3** (spine §1.4 list (g); spine L104).
G7's independent signal is in the mechanisms the function lines do not contain: how a function is booked and survives, who drops
out of a record, how a lapse gets a signal, how the slack half of a year is used, who keeps public time. (2) Every pick is an
**institution of tens to a few hundred people** (R1 L36, L161, L276, L553; R2 L34); Kunlun is a **city of 148,497 robots** (spine
L135). A mechanism is carried only as one that bears on the part of the city that holds its function, never as a picture of the
whole city. Treating Kunlun as an observatory is this unit's main transcription risk.

---

## Claims tested

| # | Row · place | Claim to test (entry 4) | What the rounds found | Round · lines |
|--:|---|---|---|---|
| CT201 | #42 · Harvard College Observatory plate stacks and the "Harvard Computers" | Half a million glass sky plates cataloged by a hired team, now being digitized (DASCH): the archive as the institution's life (K7, K14). | **CORRECTED (one part); the rest CONFIRMED.** About 500,000–550,000 plates, 1885–1992; the hired team was a large, low-paid day staff reading plates exposed by night observers. Digitizing is **finished**, not ongoing (last scan 28 Mar 2024, final release 29 Dec 2024); over 100,000 plates were never in the scan sample; Round 2 adds about 250,000 untouched plates (UNVERIFIED). "The archive as the institution's life" holds: the stacks survived 1990s pressure because the purpose-built vault was too costly to convert, and the archive still grows. | R1 L20, L25–27, L37, L39, L72, L81–82, L632; R2 L62 |
| CT202 | #43 · Carte du Ciel (from 1887) | A sky atlas split into zones assigned to observatories of many nations; never finished (K1, K9). Care: verify which observatories finished their zones. | **NARROWED.** Two products: the Astrographic Catalogue was **finished** (about 4.6 million stars, complete 1964); the charts were **never finished** (50.4% published, 27.8% photographed but unpublished, 21.8% never photographed; declared "unachieved" in 1970). Care note answered from the 1970 chart table (which zones printed charts, which none) and the reassignments when sites stalled; Round 2 adds the last zone volumes (1963, 1964), one site meeting both commitments in 1964, and one site the first to finish all catalog observations (1895). | R1 L131, L134–139, L144–149, L633; R2 L124, L140, L168 |
| CT203 | #44 · Uraniborg and Stjerneborg, Hven | An island granted for observation, with its own print shop and paper mill and assistants drawn from abroad (K14, K8). | **CONFIRMED in all three parts; NARROWED in framing.** Royal fief of 23 May 1576; press from 1584; paper mill 1590–92; assistants from several countries. The island was not empty: a farming community whose freeholders became tenants owing labor (the main friction, absent from the claim). Round 2: the much-cited imprisoned tenant was a tenant of a prebend estate elsewhere, not an islander. | R1 L254–258; R2 L247 |
| CT204 | #45 · Maragheh Observatory (13th century) | A patron-built observatory and library that recruited scholars from many lands (K8). | **CONFIRMED, NARROWED.** Patronage was a religious endowment administered by the director, credited with carrying the observatory past its founder and director; some recruitment was by conquest (a captured astronomer, an enslaved librarian, seized books); the 400,000-volume library figure cannot fit the excavated building. Round 2: the librarian's release and ten years in post rest on a modern compilation only. | R1 L351–354; R2 L334 |
| CT205 | #46 · Ulugh Beg Observatory, Samarkand | A star catalog made at a purpose-built observatory, which was destroyed after its patron's death (K9). | **CORRECTED (timing).** The catalog (about 1,018 stars, epoch 1437) is confirmed. The observatory was not destroyed at the patron's death (1449): work continued, diminished, and the building was dismantled in the 16th (or 17th) century; it stood "three stories high" in 1497. The "fanatics in 1449" story has no primary source. | R1 L440–444, L634; R2 L407 |
| CT206 | #47 · Imperial Astronomical Bureau (Qintianjian) | A state office of hereditary sky record-keepers that also took in foreign specialists (K14). Care: structure only. | **CORRECTED (in kind).** Hereditary service was a **compulsion** from 1373 (no leaving; descendants could learn nothing else; banishment for refusal), not a custom; in the earlier dynasty posts were not hereditary. Foreign specialists came in three structural forms (a separate bureau, a section, reserved director posts until 1826). Structure only, as the care note asks. | R1 L525, L528–530, L635 |

---

## G7 by pick and quadrant

*Each cell: the contribution to Kunlun, adjusted to Kunlun · research lines · spine bearing (SUPPORTS / ADDS / CONTRADICTS / NARROWS) ·
third order (LAW 0), marked "(inference)" past the point the research carries. "One root with G3" means the cell restates the function
and counts once (list (g)).*

### Pick #42 · Harvard College Observatory plate stacks and the "Harvard Computers"

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G201 · A repetition record, and keeping that costs Kunlun nothing where it cost the pick a building and a budget.** The pick's value is the series: the same sky patches photographed 500 to 3,000 times over a century, the only archive covering both hemispheres. The pick kept it in a two-story vault held at 20 °C in winter and 22 °C in summer, at "roughly US$80K per year" in heat, electricity and building, and the vault survived repurposing only because converting it was "prohibitively expensive". **Divergence stated:** Kunlun's continued sky and ice series are repetition records on a site already proven (row 20), and the keeping that the pick paid for, Kunlun's cold does for nothing (row 1). The record half is one root with G3; the cost divergence is G7's own. | R1 L29, L31, L49, L59, L72; R1 L20 | Row 1 SUPPORTS (by divergence); CF-1 SUPPORTS; row 14 SUPPORTS (one root with G3); named axis SUPPORTS | (1) Keeping costs nothing. (2) So the archive cannot be threatened on cost grounds, as the pick's was in the 1990s (R1 L20, L72). (3) So every threat to Kunlun's record moves onto *continuing* it, not *keeping* it: the spine's "the city's past cannot be lost by neglect; its present record can" (L458) gets a real-world counter-case (inference at step 3). |
| **DEFICIT** | **G202 · A series broken by one decision is a hole, filled only from someone else's record.** A director suspended the observing campaign in 1953, leaving a gap of about 13 years, partly filled for the northern sky from another observatory's plates; later, a storage failure cost 918 days of downtime and a misconfigured run deleted about 90% of the light-curve records before restoration. Adjusted: Kunlun's characteristic failure on reading F is a lapse found afterward (rows 54–55); the pick shows a lapse in a real series and shows its only partial remedy was an **independent** record of the same sky. No Kunlun line names any other record of its sky, so on Kunlun's own lines the gap stays unfillable. | R1 L79, L80 | Row 54 "Recoverable? no" SUPPORTS; NARROWS it to "no, unless an independent record exists"; row 55 SUPPORTS | (1) Suspension leaves a gap. (2) Only an independent record can partly fill it. (3) So a second, independent record is the only remedy a lapse has (ties to G216, G227 and CV201) (inference at step 3). |
| **STANDING COST** | **G203 · Reading costs more than keeping, and the record of how the record was made must be kept with it.** Night observers exposed plates; a large day staff measured and classified them; volunteers are still transcribing over 2,500 logbooks and notebooks; in 2010 there was "no funding for a dedicated full-time staff"; in the 2016 flood the soaked sleeves were photographed before removal because they "contain critical data". Adjusted: Kunlun's row 17 says the archive's keeping is free and only the cataloging costs; the pick shows the cataloging cost recurs (re-reading, re-crediting, re-transcribing) and includes keeping the process record (logbooks, jackets) beside the results. | R1 L39, L49, L50, L74 (the SOURCED flood clause only), L75, L76; R2 L42 | Row 17 ADDS (the catalog of the catalog); row 59 capacity half ADDS | (1) Process records are kept with results. (2) At Kunlun the founding seam lies in the record (row 21), and the inherited logbooks are where the pre-founding practice can be read. (3) So keeping the process record is what makes relearning possible: the standing cost and the remedy for the practice deficit are the same work (inference at steps 2–3; handed to Step 3.6, HF-205). |
| **STANDING COST** | **G204 · The instrument keeper as a named, long-tenured trade.** At the high southern station a local mechanical and electrical engineer maintained the telescopes and weather instruments for 24 years, modified the drives, and ran the station 1918–20 when appointments from the center were cut off by war; his clock-synchronizing contact was adopted elsewhere. Adjusted: row 9 (keeping running parts running in the cold) and list item (e) ask whether that upkeep is a named, visible trade or a distributed one; the pick gives a named, single-person, decades-long trade. | R2 L35 | Row 9 NARROWS toward a named trade (one case); list (e) ADDS | (1) The upkeep is one person's long trade. (2) When the line to the center broke, the maintainer held the station (R2 L35). (3) At Kunlun the keeper of running parts would be the one who holds the place when its tie to the parent goes slack (rows 29, 56) (inference at step 3). |
| **GRUDGING TOLERANCE** | **G205 · The maker drops out of the record.** The day staff was chosen "to work, not to think"; their annotations on the plates were scraped off in pre-scan cleaning until the institution stopped in 2022; the photographs from the southern station were shown without crediting the station or its local staff; the engineer's invention was adopted "sin provecho alguno para su inventor" and is absent from the station director's own history. Adjusted: Kunlun's products are records (row 14) and keeping them unbroken is a named trade's work (row 17). Nobody forbids that work and the city needs it; the record itself keeps the result and sheds the keeper. From inside, that reads as the nature of the work, not a cost of the place: `02` §3.2's stronger answer (entry 2 L412–414). | R1 L39, L76; R2 L35, L62 | Row 42 (grudging tolerance thinnest) ADDS; row 17 ADDS; row 47 (no author for what the city keeps) SUPPORTS | (1) The keeper does not appear in what she keeps. (2) So a keeper whose series held and one whose series lapsed look alike in the record: row 17's "noticed by nobody" runs both ways. (3) So the chosen half of the cost (row 55) runs on a disposition that the record never repays: the keeping is authorless twice, no author above it (row 47) and no author on it (inference at steps 2–3). |
| **GRUDGING TOLERANCE** | **G206 · The instrument that runs unattended moves the paid stillness off the keeper.** The summit weather station was tended by the one team member "who could tolerate the altitude", climbing about weekly; a plan to visit every ten days proved impossible, so a self-recording instrument that ran three months was installed. Adjusted: altitude does not bind Kunlun's keepers (row 3, on the spec's L91 as the spine cites it), so the pick's constraint diverges; but the cold does, as preparation and cost (row 12, provisional on frame Q-5). The pick's answer, an instrument built to need fewer visits, is the form in which a place shifts the cost of standing still from bodies to instruments. | R1 L54; R2 L30 | Row 12 and CF-3 NARROWS: the shadow shrinks where instruments run unattended and stays where observing is done "with her own eyes" (spine L139) | (1) Fewer visits. (2) Less paid stillness outdoors. (3) So the residue of row 12's shadow is exactly the work that cannot be automated: direct watching, repair on site (inference at step 3; layout unwritten, REQ-205). |

### Pick #43 · Carte du Ciel (from 1887)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G207 · An outward commitment holds a chosen function, and a record's value grows with its age.** "The international commitment to finish the program was one of the reasons that allowed astronomical activity to be maintained for many decades in a good number of observatories"; a single standard (identical instruments, plates, grid, exposures) let each site's work fit the whole; one site kept its commitment through a budget crisis on the argument that withdrawing would waste what was spent and push its work onto the others; decades later the catalog was re-reduced and fed a modern catalog: "The value of documents always increases the further one moves from the time they were produced." Adjusted: Kunlun's relay and archive answer a national need (row 13, contract L246 as the spine carries it); the pick shows a third booking form, beside an order and a disposition: **a commitment owed outward**, which kept work going without an order. And Kunlun's oldest records being older than the city (row 20) is, on this pick, a strength that grows. | R1 L153, L156, L199, L201; R2 L165 | CF-4 NARROWS (a third booking form); row 20 SUPPORTS; row 55 SUPPORTS | (1) Work owed outward. (2) Quitting reads as wasting what was spent and dumping the work on others (R2 L165). (3) At Kunlun an unbroken series is its own argument for continuing: each year kept raises the cost of a gap, so the series binds its keepers harder the longer it runs (inference at step 3). |
| **DEFICIT** | **G208 · Capture outruns reduction, and free keeping removes the pressure to reduce.** The catalog was finished but the chart never: 27.8% of the sky was photographed and never published; measurement was "the real brake on the project"; planned for 10–15 years, the program ran 1887–1970 and was overtaken by a newer survey before its product was done, yet the unreduced plates later gained value. Adjusted: row 1's other face (accumulation; Q-3) applies to Kunlun's own record: continuous capture through the polar night (row 2, CF-2) accumulates unreduced record, and **what is kept is not thereby read**. | R1 L131, L172, L200, L201, L205 | Row 1's other face ADDS (accumulation of the unread record; no separate deficit, per Q-3 and SP-7); row 17 ADDS | (1) A backlog grows. (2) It is a failure as a product and a store as an epoch (R1 L200–201): both are true, on two objects. (3) At Kunlun the cold holds the backlog for nothing (row 1), so nothing forces anyone to reduce it: the keeping strength removes the urgency that would make the reading happen (inference at step 3). |
| **STANDING COST** | **G209 · Paired inspection and per-operator calibration: keepers calibrated like instruments.** Each plate went to two measurers, direct and reversed images, swapping about every 30 minutes; star positions were called by one and written by the other; sample star groups were re-measured by several people and "a standard error assigned to each woman 'just as you do for a machine,'" carried into the digital catalog; the old machines' wires "needed frequent calibration." Adjusted: in a robot city keepers and instruments can be calibrated by one method; each keeper's error term rides in the record; keeping both calibrated regenerates as soon as it is done (`02` §3.1). **Divergence stated:** the pick's workforce "was never continuous" because women had to leave on marrying; Kunlun's founding generation can still be resident at the height (row 14(3), frame RF-4, reserved), so that turnover cost does not apply here. | R1 L171; R2 L122, L134, L135 | Row 9 ADDS (keepers as calibrated instruments); row 17 ADDS; row 14(3) SUPPORTS (by divergence) | (1) Each keeper's error is measured and carried. (2) So a keeper is in the record as a correction, not as an author (G205). (3) Over a centuries-long life a keeper's own drift is a series to be kept (inference at step 3; frame RF-4 reserved). |
| **STANDING COST** | **G210 (PROVISIONAL) · Keeping the dark.** Three program sites left their hills because their cities' light brightened the sky: one moved its telescopes away in 1951 (ending any chance of second-epoch plates), one left its capital in the early 1930s, one moved research off its hill because city lights made faint objects impossible. Adjusted: Kunlun's chief resource is the condition of its air and its unbroken dark (row 2), and the site is the instrument, so the remedy those sites took (leaving) is not open to it. **A city of 148,497 at its own observing site must keep its own glow off its sky, or stand its instruments apart.** No admitted line gives the city's lighting or layout. | R2 L124, L152 | Row 2 ADDS (a cost of the strength); row 49 (the inside of the city) and spine REQ-11 bear on it | (1) The city's presence degrades its instrument. (2) Leaving is not available. (3) So darkness becomes a standing discipline or a distance between instruments and the warm interior (row 12's cost grows with that distance) (inference at steps 2–3; Step 3, HF-207). |
| **GRUDGING TOLERANCE** | **G211 · The long program starves other work, including the forming of new hands.** At one site the program took most scarce research resources, "hindering astrophysics, the training of new researchers and modernization"; at another it occupied "an important part of the staff … for nearly fifty years"; critics said it tied up energy, money and staff too long. Adjusted: Kunlun ranks first the work nobody above it asks for (row 13) and its series must stay unbroken (row 17); other lines of work, including forming new practitioners (rows 21, 25), are permitted and made expensive by the series' claim on attention. | R1 L193, L205; R2 L165 | Row 42 ADDS; row 40 (every non-physical deficit concerns renewal) SUPPORTS; rows 25 and 61 ADDS | (1) The series comes first. (2) Training and new methods are squeezed (R1 L193). (3) So the city renews least the practice it most depends on, and the cost reads as dedication, not neglect: `02` §3.2's stronger answer (inference at step 3). |

### Pick #44 · Uraniborg and Stjerneborg, Hven

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G212 · A record-making establishment that made its own media and instruments, and whose record plant also fed the household.** Paper shortages delayed the books, so a water-powered mill was built (1590–92) that also ground grain and prepared hides; it needed a dam and about sixty ponds, which fed the household's fish diet; workshops built the instruments; the press printed for gifts, not sale. Adjusted: Kunlun's engineering capacity is written at the outpost, and its products (chambers) left the city (row 14); its work makes nothing it runs on (row 15). **Divergence stated:** the pick shows record-supply production crossing into upkeep; Kunlun's lines show no such crossing. One root with G3 for the engineering half. | R1 L270, L271, L272, L273, L301 | Row 14 SUPPORTS (one root with G3); row 15 NARROWS (the crossing is possible in the parallel; absent on Kunlun's lines) | (1) Shortage of record media. (2) An in-house plant. (3) The plant becomes household infrastructure (R1 L301). At Kunlun, a plant making the record's own media on site would be where function and upkeep meet; none is written (Step 3, HF-208). |
| **DEFICIT** | **G213 · DOES NOT APPLY HERE** (the sunken observatory against wind): Stjerneborg was dug into the ground because wind shook the tower instruments. Kunlun's site is at a wind minimum, 3–5 m/s (row 2, on the spec's L103 as the spine cites it), so the constraint that drove the pick underground is absent: divergence stated. | R1 L263, L300 | Row 2 SUPPORTS (by divergence) | — |
| **DEFICIT** | **G214 · An establishment built on a patron's grant ends with the grant.** The Crown paid about 1% of the state budget; when the new king refused a permanent endowment in 1597 the establishment left with its instruments and about twenty people; demolition was ordered in 1601 and the islanders took its stone. Adjusted: Kunlun's self-sufficiency is bounded and its supply's address is in the parent (rows 15, 56, provisional); the pick shows the failure that dependence carries in a real case. | R1 L283, L288, L303 | Rows 15 and 56 SUPPORTS | (1) Grant-dependent. (2) Withdrawal, and departure with the instruments (R1 L288). (3) The site, unkept, became material (R1 L288, L303; CV204). |
| **DEFICIT** | **G215 · Membership across a gap: friction attaches to the link; with no link there is nothing to attach to.** The island, its own municipality until 1959, now holds under 1% of its municipality's people; the report calls this an "asymmetry" that "contributes to a perceived disconnect", and whether the island is a net cost is "a key issue"; the dispute is audible over the ferry, its one link ("Upplev Skåne, men upplev inte Ven"). Adjusted: Kunlun's subnet membership has no road (row 29). **Divergence stated:** the pick's tie is contested because a link exists to fund; Kunlun's has none, so its tie can go slack without a voice. | R2 L234, L267 | Row 29 and row 60 (under-reporting) SUPPORTS by divergence; spine HF row 65's "a real case of membership without a road" NARROWS (this is membership with a costly link, not without) | (1) Link contested. (2) Contest is visible. (3) Without a link Kunlun's slack tie produces no contest, which is row 60's under-reporting in a real-world mirror (inference at step 3). |
| **STANDING COST** | **G216 · Two records kept apart so each can check the other.** At the mural quadrant one observer sighted, one entered the reading, a third watched two clocks; the sunken observatory's notes were kept separate from the main one's "so the two sets could check each other"; assistants kept a daily weather diary for about fifteen years. Adjusted: Kunlun's row 17 says a lapsed catalog is noticed by nobody; a second, independent record is what turns an error or a gap into a visible disagreement. Keeping two is a standing cost. | R1 L279 | Row 17 ADDS; rows 54–55 ("who is told: nobody") NARROWS | (1) Two records. (2) Errors and gaps show as disagreement. (3) A lapse acquires a signal: the cost buys the one thing reading F lacks (CV201) (inference at step 3). |
| **GRUDGING TOLERANCE** | **G217 · DOES NOT APPLY HERE** (the islanders' labor and the terms of leaving): the fief let the holder demand the islanders' labor; senior observers got what he chose to give and some "had trouble leaving the island after refusing his terms." The mechanism rests on feudal rights over a prior population (R1 L286), which Kunlun lacks (its practice-holders are never a prior population, spine row 59), and no Kunlun line writes a cost on leaving (spine SP-11). | R1 L278, L286 | Row 19 untouched; SP-11 SUPPORTS | — |

### Pick #45 · Maragheh Observatory (13th century)

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G218 · A standing allocation, administered by the keepers, outlives the founder.** Patronage took the form of a religious endowment run by the director, also the realm's minister of endowments; it is credited with letting the observatory outlive founder (1265) and director (1274), "the first observatory to outlive its founder", active for more than fifty years; one tenth of the endowments' revenues is said to have gone to the observatory "to cover the expenses of the residents and the equipment" (UNVERIFIED). Adjusted: with `DR-147` item 1 (§22 governs: 26.2% mandated, 43.6% free), Kunlun's function is at least partly booked; whose booking it is waits for §22 at its source (spine REQ-7; REQ-201). The pick gives a candidate shape for spine Q-5's "the city mandates itself": a self-administered standing allocation. | R1 L352, L358, L389; R2 L357 (UNVERIFIED) | CF-4 NARROWS (a fourth booking form); row 13's third order NARROWS | (1) The allocation outlives the patron. (2) It is bound to its administrator and his line (R1 L358, L389). (3) It faded within about a generation after them (inactive by the early 14th century, ruined by about 1340): a booking delays a lapse, it does not remove it. At Kunlun, with long-lived keepers (frame RF-4, reserved), administrator and keeper may be the same lives for centuries (inference at step 3). |
| **DEFICIT** | **G219 · The tables survived; the practice left with its practitioners.** The director left in 1274 "with a group of students"; the librarian's biographical dictionary of astronomers is lost; the site was ruined by about 1340; the tables (the *Zīj*) survived. Adjusted: Kunlun's founding condition is exactly this situation, seen from the receiving end: the records and equipment without anyone who had done the work (row 21; `DR-25`). | R1 L358, L364; R2 L334 | Row 21 SUPPORTS; CF-5 SUPPORTS | (1) Practitioners leave. (2) The result survives, the practice does not. (3) The next users hold the tables without a teacher, "the papers without the practice" (spine row 21): G7 confirms the spine's deficit is a real historical shape, not a construction. |
| **STANDING COST** | **G220 · Forming practitioners inside the observing establishment.** The curriculum ran from Euclid to Ptolemy in the director's own editions; stipends went to teachers and students; the excavated site held a teaching school with library and classrooms, a library building and a metalsmith's casting workshop; the next ruler kept funding students. Adjusted: pick 4's note in the official list leaves out the university setting (spine row 25); this pick shows formation carried **inside** the observing establishment, at a recurring cost, not by a university. | R1 L371, L376 | Rows 25 and 61 NARROWS; list (d) ADDS; row 59 (capacity half) ADDS | (1) Teaching on site. (2) The establishment renews its own practice. (3) Kunlun's remedy for row 21 would lie inside the city, at a recurring cost, which G211 shows the series' own claims squeeze: a conflict for Stage B (inference at step 3). |
| **GRUDGING TOLERANCE** | **Silent in the research** for a permitted-but-punished practice at the observatory: "Everyday rules (K6): none found specific to the observatory, beyond stipends set by the director and the reported reluctance to teach foreigners." The reported reluctance is a nation claim (care: not carried). **G221 · DOES NOT APPLY HERE** (recruitment by conquest): a captured astronomer spared for his expertise, an enslaved librarian, seized libraries. Kunlun's arrivals were drawn by the function (spine row 19, on the spec's L179 as the spine cites it) and no admitted line writes compulsion. | R1 L353, L390, L399 | Row 19 untouched | — |

### Pick #46 · Ulugh Beg Observatory, Samarkand

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G222 · Precision from a large fixed instrument, and a product used for four centuries.** A meridian sextant of about 40 m radius, partly in an underground slit, read solar positions to about 5″; the tables were used into the 19th century. Adjusted: Kunlun's precision rests on still air (row 2) and its products are records (row 14); one root with G3. **Silent in the research and the spine:** the pick's instrument stood on a rocky hill; Kunlun's ground is old ice (row 1); whether ice carries a fixed monumental instrument is not on any line read. | R1 L447, L448, L461 | Rows 2 and 14 SUPPORTS (one root with G3) | (1) Fixity gives precision. (2) Fixity needs a foundation. (3) Whether Kunlun's ground gives one is a Step 3 question (HF-209). |
| **DEFICIT** | **G223 · A personal patron's institution fades; it does not fall.** The ruler tested teachers, made appointments and attended lectures himself; after he was killed (1449) the staff dispersed and activity "gradually diminished"; the building still stood "three stories high" in 1497 and was dismantled a century or more later. Adjusted: no Kunlun line names a patron; its function runs by the city's own disposition, now partly booked (`DR-147` item 1). The pick is the far end of disposition, held by one person, and its failure is the spine's reading-F failure: **lapse, not collapse**. | R1 L442, L443, L455, L464, L477, L478; R2 L407 | Rows 54–55 (lapse) SUPPORTS; CF-4 NARROWS (disposition held by one is fragile; held by many, the research is silent) | (1) The patron goes. (2) The work thins over decades. (3) The thinning is later remembered as a single destruction event with no primary source (R1 L444; R2 L407): a lapse has no author, and a story needs one (inference at step 3; Phase 6, HF-212). |
| **STANDING COST** | **G224 · An examination gate and required attendance as the recurring cost of in-house formation.** Teaching and observing were "one program"; teaching staff were tested before they could teach; on set days "all teachers and scholars had to be present." Adjusted: as G220, formation inside the establishment (list (d)), here with an explicit gate. Shares a root with #45 (the patron is said to have visited the earlier observatory's remains as a child), so it counts once with G220. | R1 L391, L450, L451, L455 | Rows 25 and 61 NARROWS (once with G220) | (1) A gate on who teaches. (2) A recurring cost in the master's time. (3) At Kunlun, where the founders had no teacher (row 21), the first gatekeepers would have learned from paper themselves (inference). |
| **GRUDGING TOLERANCE** | **Silent in the research.** No permitted-but-punished practice at the observatory is reported; the modern city's material (bazaar, wedding rules, festivals, a 2025 demolition) is the pick's site, not the observatory, and does not bear on Kunlun (cautions CA203, CA204). | R1 L486, L490; R2 L417, L439 | — | — |

### Pick #47 · Imperial Astronomical Bureau (Qintianjian) — structure only

| Quadrant | Contribution to Kunlun, adjusted to Kunlun | Research lines | Spine bearing | Third order |
|---|---|---|---|---|
| **STRENGTH** | **G225 · A continuous watch held for centuries by an external duty.** "A small team of officials was on duty at the observatory at all times"; a code sub-statute required student astronomers to watch "分班昼夜" (in shifts, day and night) and report anomalies at once, with 60 strokes for failure to observe and report; one platform observed from the 1440s to 1929. Adjusted: Kunlun's row 17 makes continuity a cost of the function; the pick shows continuity of this length held by law and penalty, an outside enforcer of the kind reading F lacks (row 54 "what enforces it: nothing at the national scale"). The enforcement form is law and waits for the DCI (brief §4 item 12); G7 contributes the contrast only. | R1 L534, L562, L568; R2 L496 | CF-4 NARROWS (an order with a penalty as the first booking form); row 54 SUPPORTS (by contrast) | (1) Duty with penalty. (2) Continuity for centuries. (3) Kunlun's continuity has no such enforcer on its admitted lines; whether §22's mandate supplies one is open (REQ-201). |
| **STRENGTH** | **G226 · The sky-watching office keeps the city's public time.** A water-clock team of twelve, on rotation, operated the clock and announced the time to the city; the drum and bell towers struck the night watches; after 1912 the successor observatory marked noon with a gun from the city wall. **Divergence stated:** the office read the city's time from the sun ("local apparent solar time"); Kunlun has no sun for about 131 days and no sunrise or sunset for about 264 (row 4), so its kept time is a convention for much of the year. | R1 L562; R2 L498, L499 | Row 10 (making a night) ADDS (a candidate keeper); row 4 SUPPORTS by divergence | (1) The observing institution holds the time standard. (2) At Kunlun that time cannot be checked against the sky for a third of the year. (3) So whoever keeps the clock sets the city's night, and with it the schedule of warmth and charge (rows 8, 10): an Order question (Phase 7, HF-213) (inference at steps 2–3). |
| **DEFICIT** | **G227 · Renewal by enclosure: method fixed to persons.** From 1373 service was compulsory and hereditary (no leaving; descendants could learn nothing else); far more students were kept than needed in order to feed compelled families; family networks stayed the main recruitment channel and, as one researcher argues (UNVERIFIED as phrased), contributed to stagnation; and because posts were structural, "a change of method meant a change of personnel." Adjusted: Kunlun's keepers do not descend, and compulsion is a policy (Phase 7, `02` §3.3); but a long-lived population can keep the same keepers over the whole record (row 14(3), frame RF-4 reserved), which is Kunlun's analogue of an enclosed circle. Carried as a **risk, provisional**. | R1 L529, L552, L573, L574 | Row 21 ADDS (a second failure beside the misread technique: the method that cannot change); row 40 SUPPORTS | (1) A closed circle of keepers. (2) Method bound to persons (R1 L574). (3) At Kunlun, where the keepers are the same lives, a change of method has to happen inside those lives or not at all (inference at step 3; leans on an UNVERIFIED claim, CA206). |
| **STANDING COST** | **G228 · Night reports cross-checked; accountability for error.** In an earlier dynasty the night reports of two separate offices were cross-checked "to prevent falsification"; a director's salary was docked for a failed eclipse prediction; daily attendance registers were kept; the emperor scolded late reports. Adjusted: as G216, a second independent record is a standing cost that gives errors and gaps a signal (row 17). Independent of #44 (CV201). | R1 L559, L562 | Row 17 ADDS; rows 54–55 NARROWS | (1) Two offices. (2) Disagreement exposes error or falsehood. (3) As G216 (CV201). |
| **GRUDGING TOLERANCE** | **G229 · The cold watch nobody comes forward for.** In 1655 the director complained that the monthly stipend "is not enough for sustaining a living, nobody has come forward to take this job… this winter is fiercely cold, there are only four student astronomers available to take turns for going up to the observatory." Adjusted: at Kunlun every monthly mean is below −34 °C (row 1), so the watch done in person outdoors is the post the place makes expensive without forbidding it (row 12, provisional on frame Q-5). The pick is a real case of the spine's shadow: the in-person cold watch, permitted, short of hands, its cost read as the post's own hardship. No temperature or mechanism for any effect on a robot is written (write rule, spine L20). | R1 L557 | Row 12 and CF-3 SUPPORTS (G7's grudging-tolerance column stops being silent) | (1) The watch is permitted and unrewarded. (2) Few take it. (3) The cost reads as the post's own hardship, not the place's shape: `02` §3.2's stronger answer. |

*G7 by quadrant for this unit:* STRENGTH G201, G207, G212, G218, G222, G225, G226 (7) · DEFICIT G202, G208, G214, G215, G219, G223,
G227 (7; plus G213 does not apply) · STANDING COST G203, G204, G209, G210, G216, G220, G224, G228 (8) · GRUDGING TOLERANCE G205,
G206, G211, G229 (4; plus G217 and G221 do not apply; #45 and #46 otherwise silent).

---

## Convergence inside this unit

*Connection checked from the research only (`DR-141` item 3: places that share a root count once; same practice for a different reason is
recorded, not counted).*

| # | Practice shared, for the same reason | Picks and lines | Connection checked | Counts as |
|--:|---|---|---|---|
| CV201 | **Two independent records kept to check each other** (a record cannot check itself; disagreement exposes error) | #44 separate notes "so the two sets could check each other" (R1 L279); #47 two offices' night reports cross-checked "to prevent falsification" (R1 L559); #43 two measurers per plate, direct and reversed (R1 L171; R2 L122) | No connection in the research among a 1580s island household, an earlier-dynasty state office and the 1890s measuring bureaus. Reasons: #44 accuracy, #47 honesty (a variant, Q-205); #43's reason is not stated | **Evidence: two independent places for the same reason** (#44, #47), and one practice without a stated reason (#43). Bears on rows 17, 54–55 (G216, G228) |
| CV202 | **The funder of the work also pays the keeping of those who do it** (the work cannot fund its own upkeep) | #44 Crown funding of the whole household, with basement stores of food, salt and fuel (R1 L269, L283); #42 about half of plate-care heat and electricity from an endowed fund (R1 L49), and the director's house counted as pay (R2 L22); #45 one tenth of endowment revenues "to cover the expenses of the residents and the equipment" (R2 L357, UNVERIFIED) | Independent (no connection in the research) | **Evidence: two SOURCED places** (#44, #42), one UNVERIFIED (#45). Bears on row 56's provisional address "in the parent" and list (c) |
| CV203 | **The program's slack season is filled with other work, to keep people and the place in use** | #42 summer school founded so the observatory "would not become dormant" (R2 L48); #43 a gardener "who measured plates during the winter" (R2 L138); #44 (the modern island, not the observatory) distilling begun "to keep staff busy in the quiet season" (R2 L242, UNVERIFIED) | Independent. #42's reason is stated; #43's is implied by the season; #44's is UNVERIFIED and off-subject | **Evidence: two places** (#42, #43). Bears on CF-2: Kunlun's light months (midnight sun) are the slack half of an observing-by-light year (HF-202) |
| CV204 | **After its keepers go, the instrument building becomes material** — with one counter-case | #44 islanders took stone (R1 L288, L303); #45 "deliberate salvage by local people after abandonment" (R1 L381, L392); #46 dismantled for bricks (R1 L443). Counter-case #42: survived because conversion was "prohibitively expensive" (R1 L72) | #45 and #46 share a model link (the later patron said to have visited the earlier site, R1 L391), but the salvage at each is local and independent. Outcome convergence, not a transmitted practice | **Evidence, weighed as an outcome** (three places). Both-are-true with #42: what is kept is kept either because it is worth nothing else or because someone keeps it. Bears on row 22 (the inheritance holds only while kept up) and RF-205 |
| CV205 | **The observatory keeps the public time** (it holds the time standard) | #47 water-clock crew, drum and bell watches, noon gun (R1 L562; R2 L498–499); #43 one participating observatory ran a time ball at the port and a public clock from 1888 (R2 L216) | Independent | **Evidence, reason stated for #47 only**; Stage B to weigh. Bears on row 10 (G226) |
| CV206 | **A long program ends by fading, found afterward** | #45 inactive by the early 14th century, ruined about 1340 (R1 L358); #46 "gradually diminished" (R1 L442; R2 L407); #43 chart declared unachieved after 83 years (R1 L131, L205) | #45 and #46 share a model link; #43 independent. An outcome, not a practice | **Evidence, weighed as an outcome.** Bears on rows 54–55 (lapse, not collapse) |
| CV207 | **The maker drops out of the record** | #42 annotations scraped, local staff uncredited, engineer uncredited (R1 L76; R2 L35, L62); #43 the four sisters' names "recovered from the archives" (R1 L164) | #42 and #43 share an era and a labor model (low-cost reduction staff, R1 L39, L160), though the programs were separate (R1 L205): a **shared root**. #45's lost dictionary of astronomers (R2 L334) is a loss, a different reason, not counted | **Counts once.** Bears on G205 |
| — | *Recorded, not counted:* **teaching inside the observing establishment** | #45 (R1 L371, L376), #46 (R1 L451, L455) share a root; #47 trained inside compelled families with exams (R1 L556, L558, L565) for a **different reason** (monopoly and secrecy); #43 a supervisor trained others (R2 L131); #42 summer school (R2 L48) | Same practice, reasons differ | Not a same-reason convergence; the practice itself bears on list (d) (G220, G224) |

---

## What the unit could move in the spine

*Proposals for Stage B; nothing here rewrites the spine.*

- **MV201 · (a) The grudging-tolerance quadrant.** G7's column (row 27, "silent at names-only") would carry four entries: the maker
  drops out of the record (G205), the unattended instrument narrows the stillness shadow (G206), the long program starves other work
  (G211), and the cold watch nobody comes forward for (G229, a real case of row 12). Shared silence row 42 ("grudging tolerance is
  the thinnest quadrant … G4 and G7 are silent") would narrow to G4 alone. *Grounds:* R1 L39, L54, L76, L193, L557; R2 L30, L35, L62, L165.
- **MV202 · (b) CF-4 and row 13's divergence.** With `DR-147` item 1 (§22 governs: 26.2% mandated, 43.6% free), CF-4's "no national
  mandate" is re-read in any case. This unit gives Stage B **four real booking forms** to place §22's mandate in, once §22 is read at
  its source (REQ-201): an order with a penalty (#47, G225); a self-administered standing allocation (#45, G218); a commitment owed
  outward (#43, G207); and a personal disposition (#46, G223). The research shows each one's failure: the order stagnates (G227),
  the allocation delays a lapse but does not prevent it (G218), the commitment crowds out renewal (G211), the disposition fades with
  its holder (G223). *No form is adopted here.* Separately, **row 13's split is the ordinary shape of a patronized observatory:** the
  patron's need (foreknowledge for one ruler, R1 L372; calendar, omens and dates as "instruments of rule", R1 L535) paid for work the
  staff valued for itself, and when an endowment's purpose was judged "no longer as important," a program lost its booking and its
  rooms (R2 L63). Third order (inference): if Kunlun's relay and archive need were ever met elsewhere, astronomy, which has no admitted
  parent need (row 13), would lose its carrier.
- **MV203 · (c) The supply's address (row 56).** CV202 (two SOURCED places) shows the funder of the work paying the keepers' upkeep,
  which is consistent with row 56's provisional "in the parent"; it does not name Kunlun's source. **Row 56 stands; the unit is silent
  on where Kunlun's warmth and charge come from.** On **row 26 / spine Q-9** (the "under authority" note), one case only: the national
  science agency's grants paid for the finite digitizing project (R1 L50) while the standing care fell on an endowment (R1 L49), so in
  this parallel the authority relation is a project relation, not a standing cost. Weak, one pick, not the official picks the note
  belongs to.
- **MV204 · (d) Row 21's remedy and row 25 / row 61's address.** Formation inside the observing establishment, not by a university:
  G220 (#45), G224 (#46), with a supervisor training newcomers (R2 L131) and in-house exams (R1 L558). This **narrows row 25**: the
  parallel's missing university setting does not mean missing formation. Row 61's "diffuse" address may move toward an address inside
  the city's own institution; the address axis (`02` §4.1) is not on this list, so the kind is not named here; Stage B names it. Row 59 (the handed-down form, "nowhere at all") **stands**; its capacity half gains G203 (the process record kept with
  the results is where a practice can be relearned) for Step 3.6.
- **MV205 · (e) Rows 9 and 26.** Keeping instruments in a hard place, from real cases: a named, decades-long maintenance trade (G204);
  calibration that regenerates for keepers and instruments alike (G209); unattended instruments that cut visits (G206). Row 9 gains
  two objects (keeper calibration; the named trade); whether Kunlun's upkeep is named or distributed stays open.
- **MV206 · (f) The shape (rows 51–52).** Reading F would gain G7 standing costs (G203, G209, G210, G216/G228 counted once by CV201)
  and grudging tolerances (MV201); strengths here mostly count once with G3. **Cost-dominant likely stands** on spine Q-12's counting
  rule, and **grudging tolerance stops being the near-empty quadrant**. Not recounted here; Stage B counts across all units.
- **MV207 · (g) The shared-root check.** This unit's picks were chosen as function parallels (entry 4 L1), so its record-keeping
  strengths count once with G3 (RF-203). Inside the unit, #45 and #46 share a root (R1 L391); #42 and #43 share an era and labor model
  (R1 L39, L160, L205); the earlier separate bureau for foreign astronomers in #47 sat in the same scholarly world as #45 (R1 L366,
  L530), so #45 and #47 are not wholly independent either.
- **MV208 · CF-2, the inverted year.** CV203 adds a second half to CF-2: if observing by light belongs to the dark months, the light
  months are the slack half, and the real cases fill a slack season with teaching, reduction and other work (R2 L48, L138). Third
  order (inference): capture in the costliest season; reduction, formation and upkeep in the cheapest; so the renewal deficit (row 40)
  has a season. CF-2 itself is an inference (spine L280–281), so this stays provisional (Q-203).
- **MV209 · Row 10 (making a night).** G226 and CV205 give a candidate keeper for the clock-kept night (the institution that already
  holds the time standard), and the divergence that at Kunlun the clock cannot be checked against the sun for much of the year.
  "Who keeps the clock" stays an Order question (spine row 10; Phase 7).
- **MV210 · Rows 17, 54 and 55 (lapse without a signal).** CV201 gives the one mechanism that gives a lapse a signal: a second,
  independent record (G216, G228), and G202 shows it is also the only partial remedy for a gap. This **narrows** row 54's "who is told:
  nobody" to "nobody, unless the city keeps two records". G223 and CV206 **support** "lapse, not collapse", with the added finding
  that a lapse tends to be remembered afterward as an event (Phase 6).
- **MV211 · The named axis (row 64).** **Leave standing.** The unit supports it: the pick that paid for a climate-held vault (G201) and
  the free keeping that removes the pressure to read (G208) are both "the cold keeps what lies still for nothing; the keepers … cost."
  G208 adds a facet for the plain statement: *kept is not read.*
- **MV212 · Deficit addresses.** Row 56 stands (MV203). Row 59 stands, capacity half fed (MV204). Row 60 is supported by divergence
  (G215: a contested link is audible; no link is silent, so the tie goes slack without a voice). Row 61 may move (MV204). Rows 57 and
  58 untouched. **G7 cannot move G2's physics** (spine L216): G213 and G222 only state divergence from the site.

---

## Cautions

- **CA201 · Transcription: Kunlun as an observatory.** Every pick is an institution of tens to hundreds; Kunlun is a city of 148,497
  (spine L135) with 43.6% free time on the governing figure (`DR-147` item 1). No pick's whole life (a household, a court, a bureau) is
  to be carried onto the city (RF-204).
- **CA202 · Vivid details that do not follow** (not carried; each would have to be earned): the 2016 flood and sub-freezing rescue (R1
  L80; Kunlun's air is "essentially devoid of moisture," spine row 6); the plate-breakage confession signed on the cover (R2 L60); the
  1914 complaint about talking answered with output (R2 L133); Christmas Eve without observing (R1 L280; faith and holidays wait,
  `DR-140`); lawn games, teas, a staff orchestra, a satirical play (R1 L65; R2 L47, L53, L55; leisure, music and games wait for the
  cultural synthesis); the coffeehouse as a hiring hall and the bazaar's mutual aid (R2 L323, L331; no market economy is written for
  Kunlun); island tourism, ferry and reserve rules (R2 L236–237, L256–258); the observatory's astrological purpose as anything but a
  booking fact (R1 L372).
- **CA203 · Sensitive histories, as the rounds report them** (none carried): labor drafted from a government and communal land
  fenced at the high southern station (R1 L53–54); the fief's seizure of islanders' labor and a tenant held in irons (R1 L286; R2
  L247); recruitment by conquest and enslavement (R1 L353); the 1664–69 calendar case executions (R1 L575); a director removed under
  racial laws (R1 L191; R2 L159); a station's end under an international boycott (R2 L64); the 2025 demolition of a neighborhood
  of over 1,200 residents, mostly one local community, against a heritage moratorium (R2 L417); language and minority questions in the modern city (R1 L483; R2
  L415–416); pay set by statute, marriage bars and the exclusion of women from night work (R1 L169; R2 L129, L134).
- **CA204 · Nation note (#47) and the GPS law.** Structure only: the bureau's ranks, rules and rhythms are used, never a national
  character; the bannermen's overseeing role (R2 L503) and any claim that a people "did not permit astronomy to be taught to
  foreigners" (R1 L373) are not carried. No pick is a real station at Kunlun's site.
- **CA205 · Prohibitions kept out of the capability frame** (`02` §3.3, entry 2 L418–421): the bureau's ban on private astronomy and
  its conscription of skilled offenders (R2 L517), the calendar monopoly with a death penalty for piracy (R1 L565), and compulsory
  heredity (R1 L529) are policy; handed to Phase 7 as outside examples only (HF-214). Law waits for the DCI.
- **CA206 · UNVERIFIED facts a contribution leans on:** the stagnation claim (R1 L573; G227); one tenth of endowment revenues (R2
  L357; G218, CV202); the off-season distilling reason (R2 L242; CV203); the logbooks as the "source of truth" (R1 L74, first clause;
  G203 uses only the SOURCED flood clause); about 250,000 untouched plates (R2 L62; CT201); the excavator buried at the observatory
  site (R1 L468; RF-201); the mountain station's lower base and staff village (R2 L412; not used).
- **CA207 · WANTED documents that would change a contribution** (from R1 L640–655 and R2 L589–604): Christianson and Thoren on the
  island's assistants and labor terms (R1 item 3; would test G217); Bigg on the labor history of the program (R1 item 4; G209, G205);
  Stevenson on the measuring women (R1 item 5; R2 item 6; G209); Schechner and Sliski on plate annotations (R2 item 1; G205); Williams
  and Saladyga, ch. 11, on the endowment's redirection (R2 item 4; MV202); the dissertation holding the one-tenth passage (R2 item 10;
  G218); Chang 2022 on the bureau's 19th-century reforms (R2 item 14; G227); Bagheri on the court's scientific life (R1 item 11; G223).
- **CA208 · Self-correction.** One forbidden `grep -c` was run on entry 3 (reading log; RF-206).

---

## HANDED FORWARD

| # | Target | Row handed forward | From |
|--:|---|---|---|
| HF-201 | **Step 2 amendment** | Place the four booking forms (MV202) against §22 at its source, once read (REQ-201): which form Kunlun's 26.2% is; re-read CF-4, row 13's third order and row 19 accordingly. | G207, G218, G223, G225, G227; `DR-147` item 1 |
| HF-202 | **Step 2 amendment** | G7's grudging-tolerance entries (G205, G206, G211, G229) for the comparison table and shared silence row 42; the slack season (CV203) as a second half of CF-2, provisional. | MV201, MV208 |
| HF-203 | **Step 2 amendment** | Rows 54–55: a second independent record as the one signal a lapse can have (CV201); the unread backlog as row 1's other face (G208). | G202, G208, G216, G228 |
| HF-204 | **Step 2 amendment** | `DR-147` item 2 (the early humans): the high stations of #42 show human altitude tolerance and hauled supply setting the limits of a remote observing post (R1 L53, L54; R2 L30); a pointer for G4's "under what constraint" and "without what" and for CF-7 read as two objects. Pointer only; no detail of Kunlun's early period is drawn from it. | RF-202 |
| HF-205 | **Step 3** | Step 3.6 (the Unrecognized Instrument) on row 59's capacity half: do Kunlun's inherited process records (logbooks, metadata) hold the practice the founders could not inherit? | G203, G219, MV204 |
| HF-206 | **Step 3** | A real case of relearning a practice **from records alone**: this unit's cases (a lost paper-making method rebuilt over about ten years, R1 L473, R2 L421; an older thatch finish revived by a volunteer camp, R2 L244) do not say what the relearning rested on: NOT SETTLED. | spine HF row 65; G219 |
| HF-207 | **Step 3** | Whether Kunlun's own light and heat would degrade its sky and seeing, and how far instruments stand from the warm interior (with spine REQ-11). | G210, G206 |
| HF-208 | **Step 3** | Whether any record media or instruments are made on site (where function and upkeep would meet). | G212 |
| HF-209 | **Step 3** | Whether Kunlun's ice carries a large fixed instrument (the pick's stood on rock). | G222 |
| HF-210 | **Step 3** | Verify the observing season behind CF-2 (dark-season observing is the spine's inference, L280–281) before MV208 is used. | MV208, Q-203 |
| HF-211 | **Phase 3** | The booking of the function and the patron-borne upkeep (CV202), after REQ-201 and the spine's REQ-7. | MV202, MV203 |
| HF-212 | **Phase 6** | A lapse remembered as an event (G223); the maker absent from what is kept (G205); a record whose value grows with its age (G207); kept is not read (G208). | G205, G207, G208, G223 |
| HF-213 | **Phase 7** | Who keeps the clock: the time-keeping institution as a candidate keeper of the made night (G226, CV205); the relay and the observers against the shared night (spine RF-13). | G226, MV209 |
| HF-214 | **Phase 7** | Outside examples only: an archive's or record's outflow and monopoly (R1 L565; R2 L517–518) against spine Step 1 REQ-6; closures of a workplace to a category of people framed as safety (R2 L129), a pointer beside row 5 and `DR-148`'s safety framing of the human ban. Law waits for the DCI. | CA205 |
| HF-215 | **Phase 4** | The in-person cold watch as the post few take (G229); the two halves of the year (MV208), provisional. | G229, MV208 |

---

## Reserved findings, requests and questions

### Reserved findings (RF)

- **RF-201 · Pointers for the reserved question of how these robots handle death** (`DR-148`, `DR-149`; contract row 34): **no
  mechanism, rite, layout or monument is drawn from them.** (i) A continuous-watch office cut its officials' mourning leave to three
  months against the regular three years (R2 L502): the watch and mourning in tension. (ii) The same office selected dates for
  burials and assessed tomb sites (R1 L533), and two of its staff were spared in a purge for past service building imperial tombs (R1
  L575). (iii) An excavator is said to be buried at the observatory site at his own wish (R1 L468, UNVERIFIED). (iv) A patron's burial
  was examined five centuries later and found done in his faith's form (R1 L465). (v) A churchyard built by the island's fishers and
  farmers, recorded as fact only by the round (R2 L262). These bear on `DR-147` item 2(d) and `DR-148` item 2 (the post-mortem
  apparatus, by the robots' own standard) as pointers for the work after the DCI, never as answers. **Not adopted.**
- **RF-202 · The early humans' constraint in real cases.** Food and water hauled from 4,000 ft lower; a site abandoned to fog; a
  summit station tended only by the one who could tolerate the altitude; a visiting plan that proved impossible (R1 L53, L54; R2 L30).
  Bears on `DR-147` item 2(c) (altitude sickness, lack of supplies) and CF-7. **Not adopted;** HF-204.
- **RF-203 · This unit shares G3's root by selection** (entry 4 L1, L4). Any G7 strength here that only restates keeping records
  counts once with G3. **Recorded for list (g).**
- **RF-204 · Scale divergence** (institution against city). CA201.
- **RF-205 · A seed archive in a city that eats nothing** (inference from CV204 and spine row 7, "warmth, not food or space"): if the
  archive has no other use to its residents, it is kept partly because nothing converts it, as the pick's vault was (R1 L72). **Not
  adopted;** a reading for Stage B only.
- **RF-206 · Brief breach, self-reported.** One `grep -c` on entry 3 (count only, result 0, nothing rests on it). Reading log.

### Requests (REQ)

- **REQ-201 · §22 of the industry sheet at its source, and `04` §3** (carries spine REQ-7; `DR-147` item 1 says §22 is read at its
  source before the amendment writes from it). *Holds back:* MV202, HF-201, G218's reading. *Sensitivity:* high.
- **REQ-202 · The WANTED documents in CA207**, for the developer's list only (the rounds' rule: not fetched by other routes).
  *Sensitivity:* moderate (G205, G209, G217, G218, G227).
- **REQ-203 · To the orchestrator: the graph hook.** It fired on Read calls ("may be STALE … prefer `graphify query`") and once on
  Bash ("MANDATORY"); disregarded under `DR-145` item 2 with `DR-6`. Recorded so the carve-out stays visible.
- **REQ-204 · The observing season at Kunlun** (what is observed in the dark months and what in the light), for MV208 and CF-2.
  *Sensitivity:* moderate.
- **REQ-205 · A physical layout** (carries spine REQ-11). *Holds back:* G206's residue and G210. *Sensitivity:* moderate.

### Questions for the developer (Q)

*Every recommended answer is PROVISIONAL until the developer rules.*

- **Q-201 · Is "the maker drops out of the record" (G205) a grudging tolerance of Kunlun's, or a Phase 6 meaning item?**
  **Recommended answer (PROVISIONAL):** a grudging-tolerance candidate: it is unforbidden, paid, and read as the nature of the work
  (`02` §3.2); Stage B to check that it does not restate row 19 (the resident the function does not hold), which is a different object
  (the resident outside the work, against the keeper inside it).
- **Q-202 · Should Stage B read CF-4 against four booking forms (order with penalty, standing allocation, outward commitment,
  disposition)?** **Recommended answer (PROVISIONAL):** yes, as a reading frame only, after §22 is read at its source (REQ-201);
  adopt no form until then.
- **Q-203 · May the slack-season reading (MV208) stand at Step 2 while CF-2 is itself an inference?** **Recommended answer
  (PROVISIONAL):** hold it provisional, written as a candidate; Step 3 verifies the observing season first (HF-210).
- **Q-204 · May a pick's public-timekeeping practice name a candidate keeper of Kunlun's made night before Phase 7?** **Recommended
  answer (PROVISIONAL):** record it as a G7 signal only (MV209); who keeps the clock stays an Order question.
- **Q-205 · For CV201, do "accuracy" and "preventing falsification" count as the same reason under `DR-141` item 3?** **Recommended
  answer (PROVISIONAL):** yes, at the level "a record cannot check itself", with the variant named; Stage B to rule.
- **Q-206 · Three sites of one pick moving off their hills because of city light (G210): independent evidence, or one pick's
  finding?** **Recommended answer (PROVISIONAL):** independent places, so evidence under `DR-141` item 3, but reported as one pick's
  finding in this unit's terms; cross-unit weight is Stage B's.

---

### PROOF blocks

*No positional line below carries a forbidden name, so no EXEMPT line is needed.*

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md
LRANGE: 2540-2568,2614-2624
LINES: 40
L1: # Step 2 — Build the spine
LMID:    > other quarantined them. **Never report a shape without reporting the inputs that produced it**, and where
LLAST: it.**
QUOTE: **Divergence stated is stronger than resemblance implied.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/02_Generators_Capability_and_Symbols.md
LRANGE: 106-124,240-309,357-424,571-636
LINES: 223
L1: # 2. The generator stack
LMID: A location's function is what it is *for*. Its standing cost is what it must pay *regardless of function*, and
LLAST: 
QUOTE: **Ask:** what can a person do here that nobody forbids and everybody pays for?

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md
LRANGE: FULL
LINES: 762
L1: # Kunlun — ULM Step 2: the spine (Phase 1, constraint and capability)
LMID:      conditions their work needs.** On the cost-dominant question: its work *is* a continuity (an unbroken sky record, an unbroken
LLAST: | SP-24 | **The EXEMPT mark on entry 10's last PROOF line** | marked | not marked | not marked | **Not applicable here: PROOF blocks are not copied** (Q-18) | A question for the orchestrator |
QUOTE: **The city's past cannot be lost by neglect; its present record can.**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Reference/Real-World/Inspiration_Place_Research/inputs/Kunlun_K08.md
LRANGE: FULL
LINES: 11
L1: # Research unit `Kunlun_K08`: Kunlun, candidate list (sky catalogs and historic observatories that built them)
LMID: - **#42** Harvard College Observatory plate stacks and the "Harvard Computers" // claim to test: Half a million glass sky plates cataloged by a hired team, now being digitized (DASCH): the archive as the institution's life (K7, K14). // care: none
LLAST: - **#47** Imperial Astronomical Bureau (Qintianjian) // claim to test: A state office of hereditary sky record-keepers that also took in foreign specialists (K14). // care: Nation note: structure only.
QUOTE: Tiers are the developer's; do not judge them.

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K08_Inspiration_Place_Research_R1.md
LRANGE: FULL
LINES: 661
L1: # Kunlun_K08 — Inspiration place research, Round 1
LMID: | 15 | Hven after Tycho 1597 1601 Uraniborg demolished islanders tore down Karen Andersdatter fief given Contubernal Rundetaarn | std | partial |
LLAST: - **Self-corrections logged:** pick 42 search count (28 → 27); the 戴进贤/Kögler identification marked UNVERIFIED; collective labels moved out of the place file into the slang file.
QUOTE: **"The international commitment to finish the program was one of the reasons that allowed astronomical activity to be maintained for many decades in a good number of observatories"**

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/Kunlun_K08_Inspiration_Place_Research_R2.md
LRANGE: FULL
LINES: 610
L1: # Kunlun_K08 — Inspiration place research, Round 2
LMID: | 24 | Hvens vävstuga Tunaboden Ven vävning förening hantverk Creativum Hven konstnärer på Ven bor året runt konstnärsgården Marielund historia | std | dead at query |
LLAST: - **Self-corrections logged:** the pick 43 search table was first drafted with a stray placeholder line and wrong cross-references, then corrected to the 30 calls actually made; pick 44, 45, 46 and 47 cross-references in their F sections were re-numbered to match their tables; pick 46's table briefly carried a placeholder row 26, removed (25 calls); one phrase in pick 45 ("a white-beard") was replaced with "a respected elder" and the term moved to the slang file; a quoted custom name in pick 47 was removed from the place file and logged in the slang file.
QUOTE: **Each measurer had a personal error figure:** sample star groups were measured by several people and re-measured, a standard error assigned to each woman "just as you do for a machine," and those errors were carried into the digital catalog (podcast, SOURCED).

### PROOF: /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/DEVELOPER_RULINGS_LOG.md
LRANGE: 2095-2121
LINES: 27
L1: ## `DR-147` · ✅ **KUNLUN'S STEP −1 TO STEP 2 AND BACK-CHECK QUESTIONS (`DEC-1110` TO `DEC-1196`) AS RECOMMENDED, EXCEPT TWO: THE LABOR FIGURE IS THE INDUSTRY SHEET'S §22 (26.2% MANDATED, 43.6% FREE); AND HUMANS JOINED THE ROBOTS IN THE EARLY PERIOD, MANY OF THEM DIED, AND THEY ARE BURIED AT WHAT BECAME KUNLUN** *(2026-11-29)*
LMID: | | |
LLAST: | **Files** | `Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md` (`DEC-1203` marked answered); this log; `RUN_PROGRESS_Kunlun.md`. Nothing committed. Recorded 2026-11-29 17:08. |
QUOTE: **In-run:** the pass writes the early humans' burial at the site and that the city holds a post-mortem apparatus for them, around its form; it invents no mechanism, rite, layout or monument (contract row 34 stands).