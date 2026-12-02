# Kunlun — Step 8 (the Review Panel): T8 round records

Three sub-units by files (R1: the frame, the spine, Phases 2–4; R2: Phases 5–8; R3: Phases 9–10, Steps 5–6), each writing `08.1_Step8_Panel_RN.md`, then a synthesis (R4) writing `08_Review_Panel.md`. Step 7's errata are facts for every sub-unit. All PROPOSED; not declared complete. Run mode WARM; no graph tool (`DR-145` item 2).


## Step 8, sub-unit R1 (2026-12-02)

**Writes:** `08.1_Step8_Panel_R1.md` (580 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_8/T8_brief_08_Step8_R1.md` (sha256[:16] 76220ef61334e8c2, frozen at dispatch). **List:** `.t8_required_08_Step8_R1.txt` (11 entries). **Readers (opus):** A `aa0dbdec9d2f9c329` · B `a4a8cabc3464dd38f` · C `a39694df7a0087c30`. **Merge writer:** `a5a0950765cbe8512`.

### Round 1
Output lines: A 438 · B 530 · C 459. Every MANIFEST 11 of 11. Departures, self-reported: each reader piped one or two `sed -n` positional checks through `cut` (read-only, in range); A read four files in split contiguous Reads (size cap). Requests for `00f`'s pin, the `unmet` ground at source and the Pre-Trip's §K answered by orchestrator facts between Rounds 1 and 3 (KL-36).

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 11
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md ===
  agent1   ⛔ LMID  MISMATCH  claimed='**Applied: never ask whether a district has a shadow. Ask ho'  actual='manifesting."* **Applied: never ask whether a district has a'
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2978-3005] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md  [range 1-2,4-85,87-834] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.2_Position_Coverage_Ledger.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07_QA_Gates.md  [range 106-138] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md  [range 1-578] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md  [range 1-333] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md  [range 1-397] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
⛔ NOT UNANIMOUS - DO NOT WRITE. Log which agent/file failed and why.
```
Second run, after a field repair (`DR-117` item 2), raw output whole:
```
required files: 11
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2978-3005] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md  [range 1-2,4-85,87-834] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.2_Position_Coverage_Ledger.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07_QA_Gates.md  [range 106-138] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00_Frame.md  [range 1-578] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_02_Composition_and_Arrival.md  [range 1-333] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_03_Surface_and_Texture.md  [range 1-397] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_04_Ordinary_Life.md  [range 1-414] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's sheet checks, errata, casting and line citations all agree with the 11 listed files at the lines I read, and B flags its departures (the `cut` pipe, the Phase 6 row 136 path, the `00f` pin). · VERDICT C: CONSISTENT — C's citations and PROOF fields match the same sources at the same lines; C caught two things I missed (a wording difference in the sheet, and the uncorrected "one way in" lines), and both hold at source. |
| B | VERDICT A: CONSISTENT — A's positional lines, line citations and errata readings match the same eleven entries I read; its additions (the spine L466 pointer gap, the uncastable subnet-coast Neighbor) hold at the cited lines. · VERDICT C: CONSISTENT — C's citations and errata readings match my sources line for line; it found two things I missed (sheet L104–105 against `00f` L327, and erratum 11's reach to P2 L308), and both hold at source. |
| C | VERDICT A: CONSISTENT — A's reading log, PROOF fields, errata and cited lines match what I read in the same 11 entries. Its panel works from the same rows, and I found no claim that contradicts a source. · VERDICT B: CONSISTENT — B's reading log, PROOF fields, errata and cited lines match what I read. Its additions (erratum 7's reach, the runbook's "00f L746" pointer, the gate-scope note) are each confirmed at source. |

Round 2 run 1 failed on reader A's LMID for the Review Panel quick-reference sheet; A repaired that one field (`DR-117` item 2); run 2 UNANIMOUS (33 ticks). Round 3: six of six CONSISTENT. Unit notes and the orchestrator's verified facts appended and checked present. Written before fact 5 (KL-34, the figures' mixed basis) existed: its basis wording for the workforce shares is carried to the synthesis for correction.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 96 not found: 49
  MISS: A PF-1
  MISS: `00f` L746
  MISS: What am I not allowed to do here? Nothing. Nobody forbids me to stand still outside, or to go out alone. The cold doesn't say no; it just takes, and nobody can 
  MISS: Is there anywhere to play, or just to be, outside? Outside costs me to stand in, every outdoor place is a crossing between warm rooms, and inside is where every
  MISS: Every line about a partner here is about a human who can't come. Nobody wrote whether two of us get a room. The warm room is a commons; we rest where everyone r
  MISS: And if one of us loved a human, there is no room in the whole city we could share with her. Not one.
  MISS: ). The uncastable Parent confirms P4 row 196's blank from outside. None is sited here, never 
  MISS: Everything warm here came up one road in the light months. A hundred and forty-eight thousand bodies must charge warm every rest, through a dark the road is shu
  MISS: Who administers any of this? Who keeps the clock that decides when the charging places are warm? Who reads the store and says it is too low? A quarter of the wo
  MISS: Your spine still hands forward 'the city that ranks first the work nobody above it asks for'. Section 22 asks for half of it.
  MISS: In a lean winter, rest comes first. Cut the instruments' night.
  MISS: You say the city's authority on its own methods rests on documents, not on elders. The station's methods, yes: nobody carried those, and they rest on paper. But
  MISS: And under the place we came to lie the humans who joined us in the very first days and died here. You hold them. You write 'reserved'.
  MISS: And what am I if I stop keeping, by choice or by damage? Your free share is free only of the mandate. Every free worker sits in a sector. A keeper who has stopp
  MISS: I can teach her the crossing: keep moving, turn back early, choose the glove for the job. I can't teach her the number. Her turn-back point is her own reserve a
  MISS: Nobody here ever saw the station's work done. The first of us taught ourselves from paper. Everyone since learned from someone who learned from paper. Whatever 
  MISS: How does anyone learn to care for us? Every robot-care technician trains about 5,000 km away, on the windows when travel is possible. There's one maintenance wo
  MISS: None of them learned it here
  MISS: You've written one teacher: a keeper, showing a newcomer the crossing, the glove's trade and the instruments. That's the headline again. Fifty-eight in a hundre
  MISS: And what becomes of the ones who can't? The robot made for the relay who doesn't take to it, the one outside every sector. You say nothing stops her and nothing
  MISS: I came in at noon under a sun that never set, and an hour later the whole place went quiet as if someone had turned it off. Nobody asked me anything. I needed a
  MISS: Your lines say there's one way in, through the one neighbor on the highway. Erratum 11 says the road reaches you from both ends. I came in from the other end of
  MISS: We launched you along the highway. Our engineers and yours staffed the outpost together and shipped chambers across the region. You send contact up, records out
  MISS: Our stock launched you. Whatever you call your culture, it came up our road.
  MISS: And you never say how long your founders lived with us before the launch, or how the founding stock that didn't come through us reached you at all.
  MISS: Everything beautiful here costs warmth. You wrote the sky as a debt paid from her own reserve, and the dream as the one free escape. The only pleasure that cost
  MISS: Where is the joy indoors? You've written the warm room as where everyone gathers, and not one thing they do there.
  MISS: The record is worth it. Don't cut the night.
  MISS: Let her stand and look; the sky is the one beautiful thing here.
  MISS: standing still out there is what frightens me
  MISS: Your keepers are lost in a record that can't be recovered. A night not observed is gone, so every stop feels like a loss.
  MISS: Whoever keeps the clock sets when the charging places are warm. Whoever reads the store decides what's shed. That is power over every body in the city, and nobo
  MISS: Be free on the books. The free tier is sector-allocated, so a resident outside every sector is counted and placed nowhere, and no one asks.
  MISS: Nobody calls the cold a virtue. It's just the job.
  MISS: yes, trivially: the first dark
  MISS: yes, trivially, in the light
  MISS: nothing forbidden
  MISS: nothing taught
  MISS: `00f` L746
  MISS: privacy paid in warmth
  MISS: a meter, not a rule
  MISS: privacy is paid in warmth, not in space
  MISS: a real refereed pair
  MISS: adds something I missed
  MISS: was I let in?
  MISS: a missed objection
  MISS: additions, not conflicts
  MISS: `00f` L746
  MISS: Two forms only
08.1_Step8_Panel_R1.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 20, 34, 38, 39, 40, 41, 42, 43, 44, 207, 551], 'Mirny': [21]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8445   chars: 167,850,852
files audited: 08.1_Step8_Panel_R1.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 30
NOT FOUND in corpus: 24
  of those, in TABLE CELLS : 23
  of those, in PROSE       : 1

  [08.1_Step8_Panel_R1.md:84]  [CELL]  runbook l2978; 00f l30 matches the runbook; 00f l30 calls the panel
  [08.1_Step8_Panel_R1.md:147]  [CELL]  is there anywhere to play, or just to be, outside outside costs me to stand in, every outdoor place is a crossing between warm roo
  [08.1_Step8_Panel_R1.md:161]  [CELL]  and if one of us loved a human, there is no room in the whole city we could share with her. not one
  [08.1_Step8_Panel_R1.md:170]           ). the uncastable parent confirms p4 row 196's blank from outside. none is sited here, never
  [08.1_Step8_Panel_R1.md:181]  [CELL]  your spine still hands forward 'the city that ranks first the work nobody above it asks for'. section 22 asks for half of it
  [08.1_Step8_Panel_R1.md:182]  [CELL]  in a lean winter, rest comes first. cut the instruments' night
  [08.1_Step8_Panel_R1.md:195]  [CELL]  and under the place we came to lie the humans who joined us in the very first days and died here. you hold them. you write 'reserv
  [08.1_Step8_Panel_R1.md:196]  [CELL]  and what am i if i stop keeping, by choice or by damage your free share is free only of the mandate. every free worker sits in a s
  [08.1_Step8_Panel_R1.md:207]  [CELL]  how does anyone learn to care for us every robot-care technician trains about 5,000 km away, on the windows when travel is possibl
  [08.1_Step8_Panel_R1.md:209]  [CELL]  and what becomes of the ones who can't the robot made for the relay who doesn't take to it, the one outside every sector. you say 
  [08.1_Step8_Panel_R1.md:220]  [CELL]  your lines say there's one way in, through the one neighbor on the highway. erratum 11 says the road reaches you from both ends. i
  [08.1_Step8_Panel_R1.md:240]  [CELL]  our stock launched you. whatever you call your culture, it came up our road
  [08.1_Step8_Panel_R1.md:241]  [CELL]  and you never say how long your founders lived with us before the launch, or how the founding stock that didn't come through us re
  [08.1_Step8_Panel_R1.md:256]  [CELL]  where is the joy indoors you've written the warm room as where everyone gathers, and not one thing they do there
  [08.1_Step8_Panel_R1.md:263]  [CELL]  let her stand and look; the sky is the one beautiful thing here
  [08.1_Step8_Panel_R1.md:263]  [CELL]  standing still out there is what frightens me
  [08.1_Step8_Panel_R1.md:264]  [CELL]  your keepers are lost in a record that can't be recovered. a night not observed is gone, so every stop feels like a loss
  [08.1_Step8_Panel_R1.md:265]  [CELL]  whoever keeps the clock sets when the charging places are warm. whoever reads the store decides what's shed. that is power over ev
  [08.1_Step8_Panel_R1.md:266]  [CELL]  be free on the books. the free tier is sector-allocated, so a resident outside every sector is counted and placed nowhere, and no 
  [08.1_Step8_Panel_R1.md:267]  [CELL]  nobody calls the cold a virtue. it's just the job
  [08.1_Step8_Panel_R1.md:461]  [CELL]  against the runbook's step 8 (q-5); the sheet's casting-table header (sv-13, q-4); sheet l104-105
  [08.1_Step8_Panel_R1.md:461]  [CELL]  against 00f l327 (sv-8); the sheet's step 6
  [08.1_Step8_Panel_R1.md:461]  [CELL]  against 00f l674-677's four (sv-17); the four dropped phrases (sv-5); runbook l2986's
  [08.1_Step8_Panel_R1.md:577]  [CELL]  (pf-12) not raised a wider beauty list the place is alive in two forms only the two live forms written most plainly, with b's list

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

The quotation pre-check's misses are the panel's own in-voice objections (each position speaks in its own words, `00f` Rule 2) and quoted wordings from the Round 3 replies; neither is a quotation of a source. No orchestrator edit.


## Step 8, sub-unit R3 (2026-12-02)

**Writes:** `08.1_Step8_Panel_R3.md` (531 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_8/T8_brief_08_Step8_R3.md` (sha256[:16] 6a87cf3300d46df3, frozen at dispatch). **List:** `.t8_required_08_Step8_R3.txt` (11 entries). **Readers (opus):** A `a4f4ef230a8622e48` · B `af2318fc19da685fe` · C `a24194cbb7465110c`. **Merge writer:** `ad70f0eb0d3853a47`.

### Round 1
Output lines: A 429 · B 489 · C 431. Every MANIFEST 11 of 11. Off-sub-unit reads logged under the brief's allowance: Phase 6 L379 (row 136) and L383–403 (A), L362–382 (B), L376–403 (C). No pipe reported. Requests for `00f`'s pin, the `unmet` ground at source and the Pre-Trip's §K answered by orchestrator facts between Rounds 1 and 3 (KL-36).

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 11
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2978-3005] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md  [range 1-2,4-85,87-834] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.2_Position_Coverage_Ledger.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07_QA_Gates.md  [range 106-138] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_09_Populations.md  [range 1-433] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_10_Catalog.md  [range 1-790] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/05_Reconciliation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — Reader B's spans, positional lines, counts and sheet checks match my own reading line for line, and each claim I checked holds at its cited line, apart from two small overreaches noted below. · VERDICT C: CONSISTENT — Reader C's reading log, PROOF fields and cited rows match the files as I read them, and its one finding beyond mine (leftover "commonest" lines in Phase 9) is real at the lines it names. |
| B | VERDICT A: CONSISTENT. A's reading log, positional fields, errata list and line citations match what I read (for example, the same Phase 6 row 136 at L379 and the same casting of the Ruler as the stores keeper who never reads or decides the store), and none of A's claims contradicts a source. · VERDICT C: CONSISTENT. C's reading log, positional fields and line-numbered citations match the sources I read; C found three leftover "commonest" lines that I missed, and the only fault is one citation pointed at the wrong file. |
| C | VERDICT A: CONSISTENT — A's output matches the sources I read (positional lines, errata, Phase 6 row 136 at L379, the panel's lines), and none of its claims contradicts a source line I checked. · VERDICT B: CONSISTENT — B's output matches the sources I read (sheet abridgments, the P9 row 49 against row 42 wording, the `unmet` ground at P9 row 67 and `05` L459–461), and none of its claims contradicts a source line I checked. |

Round 2 UNANIMOUS on the first run (33 ticks). Round 3: six of six CONSISTENT. Unit notes and the orchestrator's verified facts appended and checked present. Written before fact 5 (KL-34, the figures' mixed basis) existed: its basis wording for the workforce shares is carried to the synthesis for correction.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 78 not found: 12
  MISS: BOOKKEEPING ONLY. Never write toward a blank cell (`00f` Rule 3)
  MISS: Past contribution
  MISS: the methods
  MISS: How every population formed in the city is formed: beside a keeper (the carers are formed away, row 42)
  MISS: the light months are the only season
  MISS: , with Phase 10 blank. Phase 6 row 136 (P6 L379) wrote the cell **blank**, 
  MISS: membership endured, not achieved
  MISS: How every population formed in the city is formed: beside a keeper (the carers are formed away, row 42)
  MISS: my strengthening overclaims
  MISS: no passer crosses in the deep polar night
  MISS: `06` L719–720
  MISS: carry held rules
08.1_Step8_Panel_R3.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 5, 18, 28, 32, 33, 34, 35, 36, 37, 38, 39, 56, 115, 158, 176, 275, 437]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8445   chars: 167,856,892
files audited: 08.1_Step8_Panel_R3.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 21
NOT FOUND in corpus: 8
  of those, in TABLE CELLS : 7
  of those, in PROSE       : 1

  [08.1_Step8_Panel_R3.md:133]  [CELL]  ), 353, 379; sp. row 12 (l139) accepted , strengthening p9 row 35: on the city's lines the one taught
  [08.1_Step8_Panel_R3.md:200]  [CELL]  how every population formed in the city is formed: beside a keeper (the carers are formed away, row 42)
  [08.1_Step8_Panel_R3.md:266]  [CELL]  one what does it refuse to know that it already knows partially guilty, on structure and effect, not intent
  [08.1_Step8_Panel_R3.md:385]           with phase 10 blank. phase 6 row 136 (p6 l379) wrote the cell blank
  [08.1_Step8_Panel_R3.md:438]  [CELL]  how every population formed in the city is formed: beside a keeper (the carers are formed away, row 42)
  [08.1_Step8_Panel_R3.md:514]  [CELL]  one) accepted (strengthens sp. row 56) noted, conditional noted (row 30) the silence is the pass's, not a line where the city deni
  [08.1_Step8_Panel_R3.md:515]  [CELL]  (row 21; pf-12) erratum 12: the closure's length is unwritten; p10 row 485 says only
  [08.1_Step8_Panel_R3.md:530]  [CELL]  build at p9 row 45; the passage at 04 phase 10 catalog.md l719-720; only row 149 (the clean field)

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

The quotation pre-check's misses are the panel's own in-voice objections (`00f` Rule 2) and quoted wordings from the Round 3 replies, not quotations of a source. No orchestrator edit.


## Step 8, sub-unit R2 (2026-12-02)

**Writes:** `08.1_Step8_Panel_R2.md` (605 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_8/T8_brief_08_Step8_R2.md` (sha256[:16] fabe99b23086200e, frozen at dispatch). **List:** `.t8_required_08_Step8_R2.txt` (11 entries). **Readers (opus):** A `acc717131c7f21cfa` · B `a73b2f3748f188660` · C `ac95fc1f8c4cd9804`. **Merge writer:** `af992f23d5e89b9f6`.

### Round 1
Output lines: A 458 · B 400 · C 349. Every MANIFEST 11 of 11. Departures, self-reported: A piped one `sed -n` through `cut` (read-only, in span); C ran two commands in one shell call (no pipe). Requests for `00f`'s pin, the `unmet` ground at source and the Pre-Trip's §K answered by orchestrator facts between Rounds 1 and 3 (KL-36).

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 11
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Corpus_Reference_Sheets/Review_Panel_Full_Text_Quick_Reference.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2978-3005] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md  [range 1-2,4-85,87-834] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/00.2_Position_Coverage_Ledger.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/07_QA_Gates.md  [range 106-138] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/02_Spine.md  [range 1-23,89,95-500] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_05_Relation_and_Geometry.md  [range 1-381] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_06_Meaning.md  [range 1-403] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_07_Order.md  [range 1-455] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/04_Phase_08_Making.md  [range 1-425] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B's reading log, positional lines, errata, sheet checks and every row I tested match the files I read, and its few disagreements with me are judgment calls, not misreadings. · VERDICT C: CONSISTENT — C's spans, positional lines, errata and line citations all check out against my own reading, and its extra findings point to passages that exist where it says. |
| B | VERDICT A: CONSISTENT — A read the same eleven entries at the same spans; every positional line and nearly every cited row I checked matches what I read, and A's differences from me are differences of judgment, not of source. · VERDICT C: CONSISTENT — C read the same eleven entries at the same spans; its citations, including several I had missed, are in the files at the lines it gives, and nothing it wrote contradicts a source. |
| C | VERDICT A: CONSISTENT. A's reading log, PROOF fields, errata list and line-cited checks match the same admitted material I read. Its one source slip is minor and does not suggest a different reading. · VERDICT B: CONSISTENT. B's PROOF fields, errata, datasheet and sheet checks match the same admitted material, and two of its checks catch differences I missed. |

Round 2 UNANIMOUS on the first run (33 ticks). Round 3: six of six CONSISTENT; readers A and B independently found the baseline carries the city's own factor 2.70 (KL-34), given to the merge writer as the figures' mixed basis. Unit notes and verified facts appended and checked present.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 131 not found: 48
  MISS: frame RF-n
  MISS: frame AS-n
  MISS: frame SP-n
  MISS: What am I not allowed to do? Nobody told me; the cold did. But I was made for a need, and part of me was left to chance by law. If I don't take to the need, whe
  MISS: Nobody here tells me no. The cold does. Nobody can see how low I'm running, not even the keeper I walk behind, and the only thing anyone does about it is come a
  MISS: Who told me the rules? You write that nobody explains them, because the cold enforces each one. Then you write that I learned the crossing and the glove before 
  MISS: Is there anywhere to play? Outside I can only run, in short bouts; inside, the warm room is everyone's, and anything bigger costs warmth for every head. I'd wan
  MISS: Where do we go? Every rest is in the shared warm rooms. Warmth shared is warmth spent once, so to be warm and alone we burn our own siligel. Outside we can't ev
  MISS: My partner is human. The nation was founded on whom we loved, and here I can't bring her past the airfield: not to stay, not to visit, not even to pass along th
  MISS: the early deaths are the experience behind the ban on human presence, which stays a safety measure, not a memorial or a punishment; its legal form waits for the
  MISS: And how does anyone court here?
  MISS: Where is she right now, and who has her? At the hour of rest every warm room is full and nobody walks outside, so the one who ran low out there is the one nobod
  MISS: And my own trade, care, the one skill that keeps everyone's mind whole: you can't make one of me here. It's taught about 5,000 km away, intake only when the roa
  MISS: Where does my warmth come from, and who settles up? One file says heat is a national service, delivered and interruptible; the pass's own reading is a store lai
  MISS: Who pays for the line to orbit and the seed archive? The nation names both as needs and books neither. Nobody orders them, so nobody can stop them and nobody pa
  MISS: Your words outrun your books. You count 62,213 in astronomy (41.9%) and 44,809 keeping the city running (30.2%), then write 'Upkeep as the commonest craft' and 
  MISS: And who holds the store in the dark, by what right, and who comes after?
  MISS: I run that road and I can't make a call on it in time. I close it for the dark, and nobody from the city is on any line I keep. The store they live on through t
  MISS: You write that this city's authority on its own methods rests on documents, not on elders. That was true of the station's methods. It isn't true of ours. What I
  MISS: And what am I now, if I can't do it any more? Charging cold does permanent damage, and my trade charges alone at a higher price, or cold and slow. After enough 
  MISS: Was the city ever quiet together? You write that it falls quiet together at an hour the sky does not mark, that it goes quiet together at the agreed hour, quiet
  MISS: A city whose every product is a record. Who keeps the record of the humans buried here? And when one of us dies here?
  MISS: Nothing tests my apprentice before she goes out alone. No rank, no certificate. The cold tells us after, and then someone has to go and fetch her.
  MISS: You say the clock is the one custom I must teach rather than leave to the cold. Then who keeps it? I can teach an hour; I can't teach an hour nobody sets.
  MISS: I showed her the safe half first: the crossing and the glove before the instrument. Don't write that nobody explains.
  MISS: Nobody has ever made me hand over, because nobody here dies of age. What I know is the least written-down thing in a city whose every product is a record. The l
  MISS: I came through in the light and nobody stopped me or asked where I was going. If I'd come a few weeks later the road would have shut behind me and I'd be one of
  MISS: Where do I stop? There's nothing for me at the city. The only stop on the whole road was back at the airfield.
  MISS: Your city sits on the national road, and I can't pass it. The road runs through the city and no human may be there, so I leave the road short of it, and on the 
  MISS: We launched you, once. Since then we staff the outpost with you, and equipment, reagents and modeling go both ways. The chambers went out from a bench we both s
  MISS: No line says who decided which city got the chambers, or who decided at all. We made them together and the deciding is nobody's. And I have met your people only
  MISS: Our devotees travel to you over a long devotional life. What they come for, what they find, you have not said.
  MISS: Devotees travel this road both ways between us. Your pass writes you a city of science that happens to have devotees. From our end of the tie, what flows along 
  MISS: Your signal reaches the country through our vaults. If your people think it is their own, that's a belief nobody wrote.
  MISS: The one act here that is plainly love, standing still outside to look at the sky with her own eyes, is the act the place charges most. You let her; you make her
  MISS: I see the fetch, the carry through the dark, a dispute ending in a warm room, a dream that costs nothing, and one robot standing still to look at the sky. Every
  MISS: You count nothing. Every phase holds the unrequired watch as a candidate until the ledger's definition is read, and the ledger carries no definition. Meanwhile 
  MISS: Who is seen here? No standard of worth, no test, no rank on any line; the record keeps no maker's name; the log that would show who kept the series is only a ca
  MISS: What does this place refuse to know that it already knows? That it lives on a supply it never names: its warmth, named least for this city and mattering most. I
  MISS: The keeper who will not stop pays from her own reserve; the still watcher's cost reads as her choice; the out-of-step trades pay most for warmth and read it as 
  MISS: Outside every sector: carried warm, fetched when overdue, never placed, never noticed, because nobody's job is to notice. And the visitor who always leaves befo
  MISS: No idleness hides here: the free share is chosen work, every free worker in a sector. What hides is a lapse, inside a lean winter's legitimate shedding: a broke
  MISS: Lost in pleasure? No: lost in continuity. The keeper who will not stop keeps the record through the lean dark on her own reserve, and nobody forbids it.
  MISS: Who holds power nobody checks? In the dark, whoever reads the store and keeps the clock: the nation can only speak. And who withholds what people need to know?
  MISS: the city blesses by provision, not by recognition
  MISS: the chambers are a joint flow out of a shared place
  MISS: blesses by provision
  MISS: blesses by provision
08.1_Step8_Panel_R2.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 21, 159, 483], 'Mirny': [22]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8445   chars: 167,862,496
files audited: 08.1_Step8_Panel_R2.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 48
NOT FOUND in corpus: 32
  of those, in TABLE CELLS : 28
  of those, in PROSE       : 4

  [08.1_Step8_Panel_R2.md:20]           is the position-coverage ledger. a label written
  [08.1_Step8_Panel_R2.md:91]  [CELL]  00f l572-585 differs in the heading: the source reads
  [08.1_Step8_Panel_R2.md:98]  [CELL]  00f l674-677, l744-755; runbook l2985, l2989-2999 matches ( 00f l749
  [08.1_Step8_Panel_R2.md:117]  [CELL]  p5 row 53; p7 rows 52, 111 ( dr-148 item 3); p7 q-14 differs in standing
  [08.1_Step8_Panel_R2.md:117]  [CELL]  claims a settled legal form; the pass holds the ban's legal form and its author (p7 q-14)
  [08.1_Step8_Panel_R2.md:143]  [CELL]  is there anywhere to play outside i can only run, in short bouts; inside, the warm room is everyone's, and anything bigger costs w
  [08.1_Step8_Panel_R2.md:192]  [CELL]  who pays for the line to orbit and the seed archive the nation names both as needs and books neither. nobody orders them, so nobod
  [08.1_Step8_Panel_R2.md:194]  [CELL]  and who holds the store in the dark, by what right, and who comes after
  [08.1_Step8_Panel_R2.md:205]  [CELL]  inconsistency spine row 21 (l178); p7 rows 63-64; p8 row 50 accepted, as a wording note on spine row 21's unscoped last clause
  [08.1_Step8_Panel_R2.md:208]  [CELL]  a city whose every product is a record. who keeps the record of the humans buried here and when one of us dies here
  [08.1_Step8_Panel_R2.md:221]  [CELL]  nothing tests my apprentice before she goes out alone. no rank, no certificate. the cold tells us after, and then someone has to g
  [08.1_Step8_Panel_R2.md:222]  [CELL]  you say the clock is the one custom i must teach rather than leave to the cold. then who keeps it i can teach an hour; i can't tea
  [08.1_Step8_Panel_R2.md:223]  [CELL]  i showed her the safe half first: the crossing and the glove before the instrument. don't write that nobody explains
  [08.1_Step8_Panel_R2.md:224]  [CELL]  nobody has ever made me hand over, because nobody here dies of age. what i know is the least written-down thing in a city whose ev
  [08.1_Step8_Panel_R2.md:248]  [CELL]  i came through in the light and nobody stopped me or asked where i was going. if i'd come a few weeks later the road would have sh
  [08.1_Step8_Panel_R2.md:249]  [CELL]  where do i stop there's nothing for me at the city. the only stop on the whole road was back at the airfield
  [08.1_Step8_Panel_R2.md:250]  [CELL]  your city sits on the national road, and i can't pass it. the road runs through the city and no human may be there, so i leave the
  [08.1_Step8_Panel_R2.md:262]  [CELL]  no line says who decided which city got the chambers, or who decided at all. we made them together and the deciding is nobody's. a
  [08.1_Step8_Panel_R2.md:263]  [CELL]  our devotees travel to you over a long devotional life. what they come for, what they find, you have not said
  [08.1_Step8_Panel_R2.md:264]  [CELL]  devotees travel this road both ways between us. your pass writes you a city of science that happens to have devotees. from our end
  [08.1_Step8_Panel_R2.md:265]  [CELL]  your signal reaches the country through our vaults. if your people think it is their own, that's a belief nobody wrote
  [08.1_Step8_Panel_R2.md:284]  [CELL]  the one act here that is plainly love, standing still outside to look at the sky with her own eyes, is the act the place charges m
  [08.1_Step8_Panel_R2.md:293]  [CELL]  one, with e's hero (pre-warrior) on the same object
  [08.1_Step8_Panel_R2.md:295]  [CELL]  outside every sector: carried warm, fetched when overdue, never placed, never noticed, because nobody's job is to notice. and the 
  [08.1_Step8_Panel_R2.md:296]  [CELL]  no idleness hides here: the free share is chosen work, every free worker in a sector. what hides is a lapse, inside a lean winter'
  [08.1_Step8_Panel_R2.md:297]  [CELL]  lost in pleasure no: lost in continuity. the keeper who will not stop keeps the record through the lean dark on her own reserve, a
  [08.1_Step8_Panel_R2.md:298]  [CELL]  who holds power nobody checks in the dark, whoever reads the store and keeps the clock: the nation can only speak. and who withhol
  [08.1_Step8_Panel_R2.md:412]           the city blesses by provision, not by recognition
  [08.1_Step8_Panel_R2.md:413]           the chambers are a joint flow out of a shared place
  [08.1_Step8_Panel_R2.md:522]  [CELL]  (sv-12); panel a's condensation omits clauses this run used ( 00f l168, l175, l182, l190, l197-198; sv-5); l105
  [08.1_Step8_Panel_R2.md:523]  [CELL]  dated (dd-2); the disposition note dated and incomplete (dd-4)
  [08.1_Step8_Panel_R2.md:532]           names the readers who confirmed it at source in round 3, or

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

The quotation pre-check's misses are the panel's own in-voice objections (`00f` Rule 2) and quoted wordings from the Round 3 replies, not quotations of a source. No orchestrator edit.


## Step 8, the synthesis (2026-12-02)

**Writes:** `08_Review_Panel.md` (583 lines). **Brief:** `Universal_Location_Methodology/Kunlun_Run_Briefs/step_8/T8_brief_08_Step8_R4.md` (sha256[:16] b6539e4220e210c2, frozen at dispatch). **List:** `.t8_required_08_Step8_R4.txt` (8 entries). **Readers (opus):** A `a9a17d37588e3a836` · B `a0756934f1f59481a` · C `a8436e40ed85ffdd4`. **Merge writer:** `a9957d1eb2db8e63d`.

### Round 1
Output lines: A 479 · B 471 · C 515. Every MANIFEST 8 of 8 (the list carries `.t8_Step8_orchestrator_facts.md`, facts 1–5). Off-list reads under the brief's allowance, logged: P10 L765–780 (A), L769–777 (C). No pipe reported. Facts 6 and 7 (row locations; Step 5's standout and P7 row 57 at source) answered the readers' requests between Rounds 1 and 3.

**Web calls:** none (no web research at this step).

### Round 2 — `Tools/triple_read_verify.py` (last commit 2026-11-03 8777bb5f), raw output whole
```
required files: 8
agents: agent1, agent2, agent3

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/Datasheets/Step_8.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/00_RUNBOOK.md  [range 2978-3005] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology/Disciplines/00f_Review_Panel.md  [range 1-2,4-85,87-834] ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/06_Differentiation.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/08.1_Step8_Panel_R1.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/08.1_Step8_Panel_R2.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/08.1_Step8_Panel_R3.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== /home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun/.t8_Step8_orchestrator_facts.md ===
  agent1   ✅ all fields match ground truth
  agent2   ✅ all fields match ground truth
  agent3   ✅ all fields match ground truth

=== VERDICT ===
UNANIMOUS - CLEARED TO WRITE
```

### Round 3 — six cross-verdicts (first two VERDICT lines of each saved reply, verbatim)
| Reader | Verdict lines |
|---|---|
| A | VERDICT B: CONSISTENT — B read the same eight entries at the same spans, its positional lines and figures match mine, and every difference from my output is a merge or disposition choice, not a misreading. · VERDICT C: CONSISTENT — C read the same eight entries and the same off-list lines I opened (P10 L769–777), and its only factual slip is a minor claim about the Read tool's line numbering that has no effect on its findings. |
| B | VERDICT A: CONSISTENT — Reader A's casting, merges, dispositions, figures and standout all trace to the eight listed files, and the one off-list span it opened (P10 L765–780) is allowed by brief §3 and agrees with R3 L183 and fact 6. · VERDICT C: CONSISTENT — Reader C's output traces to the same eight files plus an allowed 9-line span (P10 L769–777); the only error I found is one misattributed withdrawal (D-205), which does not change any disposition. |
| C | VERDICT A: CONSISTENT — Reader A read the same eight entries and the same nine lines of Phase 10, and every claim of A's that I checked matches its source or the sub-unit file it cites. · VERDICT B: CONSISTENT — Reader B read the same eight entries, quotes `06` and the sub-unit files accurately, and differs from me only in how it merges rows and in how narrow it reads a few points, never on a fact. |

Round 2 UNANIMOUS on the first run (24 ticks). Round 3: six of six CONSISTENT; the merges of 99 sub-unit rows (A 61, B 57, C 61) settled row by row in the unit notes. Unit notes and facts 6–7 appended and checked present.

### Checks on the merged file (raw output whole)
`checks.py` (pre-check, spelling, names):
```
quoted strings checked: 131 not found: 63
  MISS: R1 PF-2
  MISS: fact n
  MISS: Nobody tells me no; the cold does. Who taught me the crossing, and can anyone teach me my number? Nobody can see how low I'm running, not even the keeper I walk
  MISS: The first time I go out, who is watching me *before* I run down? The only thing anyone does is come and get me after.
  MISS: I was made for a need. If I don't take to it, where do I go? Warm, carried and unplaced is a waiting room with no door marked on it.
  MISS: Where do we go? Every warm room is a commons, because warmth there is already paid. A room of our own is warmth paid alone, rare and dear. Outside we can't stan
  MISS: The one I love is human. There is no room in the whole city we could share: not to stay, not to visit, not even at the graves. Wherever we build our life, it is
  MISS: Your dependents aren't children; they're whoever runs low out there and can't come back alone. Where is she right now, and who has her? At the hour you all rest
  MISS: Where does the warmth come from, and who settles up? One file says heat is a national service, delivered and interruptible; the pass reads a store laid in by ro
  MISS: Who administers any of this? Who reads the store, closes the road, orders the mandate? A rule nobody is named to give is a rule nobody can be held to.
  MISS: Who pays for the line upward, the relay and the archive? The nation names them and books none of them. Nobody orders them, so nobody can stop them, and I find o
  MISS: Your words outrun your books: 62,213 in astronomy and 44,809 keeping the city running, then 'the commonest work is upkeep'. You write the city's kitchen. You wr
  MISS: In a lean winter rest comes first. Cut the instruments' night.
  MISS: And what am I if I stop, by choice or by damage? Charging cold wears my hands. Free on the books and placeless in the city, beside the one who never found her t
  MISS: You wrote no seat for me and no standing.
  MISS: You say authority on this city's methods rests on documents, not on elders. The station's methods, yes: nobody carried those. But the city's own practices began
  MISS: Under the place lie the humans who joined us in the first days and died here. You write 'reserved'. Who keeps their record, and ours when one of us dies?
  MISS: Nobody ever made me hand over, because nobody here dies of age. What I know is the least written-down thing in a city whose every product is a record. It goes a
  MISS: We were not empty-handed. We had our own era's skills; what we lacked was the station's practice.
  MISS: Was the city ever quiet together? One night or several was never settled, and your rows still say 'together'.
  MISS: I showed her the crossing and the glove before the instrument; don't write that nobody explains. I can teach the habit. I can't teach her the number: it's her o
  MISS: Nobody here ever saw the station's work done; the first of us taught ourselves from paper. Whatever the papers left out, I hand on faithfully, and nobody catche
  MISS: I can't teach care. The carer is formed about 5,000 km away, intake only when travel allows; nobody wrote whether she comes back, and a vacancy that opens in th
  MISS: You've written one teacher, the keeper with the instruments. About 58 in 100 residents aren't in astronomy. Who teaches the frost-clearer and the re-leveler?
  MISS: And the one who can't take to the trade she was made for? No school, no second trade. She is rescued, never sent away; she just isn't anywhere. Give her a place
  MISS: The clock is the one custom I must teach. Who keeps it? I can't teach an hour nobody sets.
  MISS: You write that every population is formed beside a keeper. Not the carers: they go away.
  MISS: Beside me, from paper, and away: only the first is ours. The city teaches its crossing at the work and cannot form its own carers.
  MISS: I needed a warm charge before the road. Your warm places are infrastructure, not hospitality. Was I let in?
  MISS: Your lines say one way in, through the one neighbor. Erratum 11 says the road reaches you from both ends. Which end did I come in by?
  MISS: Where do I stop? There's nothing for me at the city; the only stop on the whole road was back at the airfield.
  MISS: The road runs through your city and no human may be there. Where is the way around?
  MISS: I came through at the hour the city rests, under a sun that doesn't set, and took it for abandoned.
  MISS: We launched you; our staff and yours share the outpost bench; equipment and reagents go both ways. What comes back our way, and which side lends when one side's
  MISS: You never say how long your founders lived with us before the launch, or how the rest of your founding stock reached you.
  MISS: The chambers went out from a bench we both staffed. You call them your one non-thematic export. Half of that is ours.
  MISS: Who decided which side got the chambers? And whether we come on into your city is not written.
  MISS: From our end of the tie, what flows along the road is devotion. You write a city of science that happens to have devotees.
  MISS: Then your road shuts, and for the whole deep dark your side of the bench is empty. Nothing moves from you to us until the light.
  MISS: Your own records argue whether we were your partner at that bench at all.
  MISS: Your oldest tie is with us, and all you'll say of us is a relation. Say who we are.
  MISS: The one act here that is plainly love, standing still outside to look at the sky, is the act the place charges most. You let her; you make her pay from her own 
  MISS: Every pleasure here costs warmth or reserve; the only one that costs nothing happens asleep. Where is the joy awake, indoors, for nothing? No song, no dish, no 
  MISS: You count nothing. Every phase holds the unrequired watch until a ledger definition is read, and the ledger carries none. The carry through the dark was never p
  MISS: The record is worth it. Don't cut the night; last night's sky cannot be observed again.
  MISS: Lost in continuity: the keeper who will not stop keeps the record through the lean dark on her own reserve.
  MISS: Whoever keeps the clock and reads the store holds power over every body in the city in the dark, and nobody wrote who either is.
  MISS: Be free on the books: outside every sector, counted, carried warm, fetched when overdue, placed nowhere, and nobody's job is to notice.
  MISS: No idleness hides here; what hides is a lapse inside a lean winter's legitimate shedding, and a missed night found afterward.
  MISS: You can't keep yourselves warm, and the one place your supply should stand is a silence. Reaching for help means saying so, and nothing on your lines says you e
  MISS: Who is seen here? No standard of worth, no test, no rank; a keeper's best year leaves no mark, and she is noticed only for what is missing.
  MISS: The keeper's name on the signed log, the second reader, the sky-shower are seen. The city's story of itself is the specialists'; the upkeep majority keeps the w
  MISS: who can say yes
  MISS:  **Its named leg** (L484–485): 
  MISS: present, candidate, never a stronger standing
  MISS: present, candidate, never a stronger standing
  MISS: written once, thinly
  MISS: the one who could love it is written only as the watcher who pays to look (a candidate)
  MISS: present, candidate, never a stronger standing
  MISS: the one who could love it is written only as the watcher who pays to look (a candidate)
  MISS: its written love is the sky watched…
  MISS: loved … by the few who stand still to look
  MISS: R2's reader B
08_Review_Panel.md British-form hits: []
other-location name scan (names: line numbers): {'Kunlun': [1, 5, 20, 26, 29, 30, 31, 32, 33, 34, 62, 174, 319, 451, 471]}
tower-name count: 0
```
`Tools/quotation_audit.py --own-pass` (last commit 2026-11-02 5a63e074):
```
pass audited : Kunlun
corpus mode  : default (own pass excluded)
corpus files : 8446   chars: 167,886,480
files audited: 08_Review_Panel.md
own-pass mode: a quotation may also be found in this pass's OTHER files (never in its own file)

=== POSITIVE CONTROLS ===
  [easy                      ] FOUND     a terminus is nobody's midpoint
  [HARD - blockquote wrap    ] FOUND     A pass may not proceed to Step 5 with a NEVER CITED row
  [HARD - outside Worldspace ] FOUND     Paste raw QA scan output into the QA block. Never summa
  [HARD - case mismatch      ] FOUND     YOU GO TO ESPERANZA AND YOU DO NOT COME HOME FOR FOUR Y
  [HARD - long wrapped       ] FOUND     Different content is not differentiation; a different q

  INSTRUMENT VALID: YES
  NEGATIVE CONTROL (must be absent): PASS - absent

=== QUOTATION AUDIT ===
fragments tested (single-line, ellipsis-split, >=7 words): 66
NOT FOUND in corpus: 51
  of those, in TABLE CELLS : 50
  of those, in PROSE       : 1

  [08_Review_Panel.md:47]  [CELL]  the file itself; the sheet calls itself condensed (r2 dd-2, r3 ds-2) differs in form; no fact changed; the
  [08_Review_Panel.md:92]  [CELL]  nobody tells me no; the cold does. who taught me the crossing, and can anyone teach me my number nobody can see how low i'm runnin
  [08_Review_Panel.md:93]  [CELL]  the first time i go out, who is watching me before i run down the only thing anyone does is come and get me after
  [08_Review_Panel.md:94]  [CELL]  i was made for a need. if i don't take to it, where do i go warm, carried and unplaced is a waiting room with no door marked on it
  [08_Review_Panel.md:97]           answers itself: almost nothing; the one prohibition binds humans
  [08_Review_Panel.md:105]  [CELL]  the one i love is human. there is no room in the whole city we could share: not to stay, not to visit, not even at the graves. whe
  [08_Review_Panel.md:122]  [CELL]  who administers any of this who reads the store, closes the road, orders the mandate a rule nobody is named to give is a rule nobo
  [08_Review_Panel.md:122]  [CELL]  r1 r6 r2 r13, r14 r3 r9 noted (all three): government, justice and law wait for the dci ( dr-137 item 11), a waiting topic, never 
  [08_Review_Panel.md:123]  [CELL]  who pays for the line upward, the relay and the archive the nation names them and books none of them. nobody orders them, so nobod
  [08_Review_Panel.md:125]  [CELL]  your words outrun your books: 62,213 in astronomy and 44,809 keeping the city running, then 'the commonest work is upkeep'. you wr
  [08_Review_Panel.md:126]  [CELL]  in a lean winter rest comes first. cut the instruments' night
  [08_Review_Panel.md:137]  [CELL]  and what am i if i stop, by choice or by damage charging cold wears my hands. free on the books and placeless in the city, beside 
  [08_Review_Panel.md:139]  [CELL]  you say authority on this city's methods rests on documents, not on elders. the station's methods, yes: nobody carried those. but 
  [08_Review_Panel.md:140]  [CELL]  under the place lie the humans who joined us in the first days and died here. you write 'reserved'. who keeps their record, and ou
  [08_Review_Panel.md:141]  [CELL]  nobody ever made me hand over, because nobody here dies of age. what i know is the least written-down thing in a city whose every 
  [08_Review_Panel.md:142]  [CELL]  we were not empty-handed. we had our own era's skills; what we lacked was the station's practice
  [08_Review_Panel.md:143]  [CELL]  was the city ever quiet together one night or several was never settled, and your rows still say 'together'
  [08_Review_Panel.md:149]  [CELL]  i showed her the crossing and the glove before the instrument; don't write that nobody explains. i can teach the habit. i can't te
  [08_Review_Panel.md:150]  [CELL]  nobody here ever saw the station's work done; the first of us taught ourselves from paper. whatever the papers left out, i hand on
  [08_Review_Panel.md:151]  [CELL]  i can't teach care. the carer is formed about 5,000 km away, intake only when travel allows; nobody wrote whether she comes back, 
  [08_Review_Panel.md:152]  [CELL]  you've written one teacher, the keeper with the instruments. about 58 in 100 residents aren't in astronomy. who teaches the frost-
  [08_Review_Panel.md:153]  [CELL]  and the one who can't take to the trade she was made for no school, no second trade. she is rescued, never sent away; she just isn
  [08_Review_Panel.md:155]  [CELL]  the clock is the one custom i must teach. who keeps it i can't teach an hour nobody sets
  [08_Review_Panel.md:156]  [CELL]  you write that every population is formed beside a keeper. not the carers: they go away
  [08_Review_Panel.md:157]  [CELL]  beside me, from paper, and away: only the first is ours. the city teaches its crossing at the work and cannot form its own carers
  [08_Review_Panel.md:163]  [CELL]  i needed a warm charge before the road. your warm places are infrastructure, not hospitality. was i let in
  [08_Review_Panel.md:164]  [CELL]  your lines say one way in, through the one neighbor. erratum 11 says the road reaches you from both ends. which end did i come in 
  [08_Review_Panel.md:166]  [CELL]  where do i stop there's nothing for me at the city; the only stop on the whole road was back at the airfield
  [08_Review_Panel.md:167]  [CELL]  the road runs through your city and no human may be there. where is the way around
  [08_Review_Panel.md:169]  [CELL]  i came through at the hour the city rests, under a sun that doesn't set, and took it for abandoned
  [08_Review_Panel.md:179]  [CELL]  we launched you; our staff and yours share the outpost bench; equipment and reagents go both ways. what comes back our way, and wh
  [08_Review_Panel.md:181]  [CELL]  you never say how long your founders lived with us before the launch, or how the rest of your founding stock reached you
  [08_Review_Panel.md:182]  [CELL]  the chambers went out from a bench we both staffed. you call them your one non-thematic export. half of that is ours
  [08_Review_Panel.md:183]  [CELL]  who decided which side got the chambers and whether we come on into your city is not written
  [08_Review_Panel.md:185]  [CELL]  from our end of the tie, what flows along the road is devotion. you write a city of science that happens to have devotees
  [08_Review_Panel.md:187]  [CELL]  then your road shuts, and for the whole deep dark your side of the bench is empty. nothing moves from you to us until the light
  [08_Review_Panel.md:189]  [CELL]  your oldest tie is with us, and all you'll say of us is a relation. say who we are
  [08_Review_Panel.md:201]  [CELL]  the one act here that is plainly love, standing still outside to look at the sky, is the act the place charges most. you let her; 
  [08_Review_Panel.md:202]  [CELL]  every pleasure here costs warmth or reserve; the only one that costs nothing happens asleep. where is the joy awake, indoors, for 
  [08_Review_Panel.md:203]  [CELL]  you count nothing. every phase holds the unrequired watch until a ledger definition is read, and the ledger carries none. the carr
  [08_Review_Panel.md:209]  [CELL]  the record is worth it. don't cut the night; last night's sky cannot be observed again
  [08_Review_Panel.md:211]  [CELL]  lost in continuity: the keeper who will not stop keeps the record through the lean dark on her own reserve
  [08_Review_Panel.md:212]  [CELL]  whoever keeps the clock and reads the store holds power over every body in the city in the dark, and nobody wrote who either is
  [08_Review_Panel.md:213]  [CELL]  be free on the books: outside every sector, counted, carried warm, fetched when overdue, placed nowhere, and nobody's job is to no
  [08_Review_Panel.md:214]  [CELL]  no idleness hides here; what hides is a lapse inside a lean winter's legitimate shedding, and a missed night found afterward
  [08_Review_Panel.md:216]  [CELL]  you can't keep yourselves warm, and the one place your supply should stand is a silence. reaching for help means saying so, and no
  [08_Review_Panel.md:217]  [CELL]  who is seen here no standard of worth, no test, no rank; a keeper's best year leaves no mark, and she is noticed only for what is 
  [08_Review_Panel.md:218]  [CELL]  the keeper's name on the signed log, the second reader, the sky-shower are seen. the city's story of itself is the specialists'; t
  [08_Review_Panel.md:488]  [CELL]  (it states the one line that exists); the weakling
  [08_Review_Panel.md:552]  [CELL]  the one who could love it is written only as the watcher who pays to look (a candidate)
  [08_Review_Panel.md:578]  [CELL]  the one who could love it is written only as the watcher who pays to look (a candidate)

⚠ TRIAGE BY HAND. A miss is not yet a defect: the pass quoting ITSELF, and
  connective prose captured between two adjacent quotations, both show here.
  Confirm each at source before calling it a defect.
```

The quotation pre-check's misses are the panel's own in-voice objections (`00f` Rule 2) and quoted wordings from the Round 3 replies, not quotations of a source. No orchestrator edit.

