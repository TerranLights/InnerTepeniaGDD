#!/bin/bash
# usage: make_merge_prompt_b2.sh "<Round 2 header wording>"   writes scratchpad/t8/b2/merge_prompt.txt
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
B="$U/Kunlun_Run_Briefs/step_2_amendment"; r2="$1"; W=$S/b2
sed -e "s#UNIT_NAME#Step 2 amendment, Stage B2, the amendment proper#" -e "s#BRIEF_PATH#$B/T8_brief_02.2_Step2_Amendment.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_02.2_Step2_Amendment.txt#" -e "s#OUTPUT_PATH#$P/02.2_Step2_Amendment.md#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for the amendment (facts from the orchestrator, not new rules):
- This is the Step 2 amendment proper: the "units" the brief speaks of are the six group syntheses (and, through them, the unit profiles). Write the file in the brief's §3 order (Canon opened; whole-list G7 profile by quadrant; convergence across the whole list; proposed amendments to the spine with the shape and axis re-read; the handed rows; the labor figure; the early humans; cautions; HANDED FORWARD; questions consolidated across the six groups, then reserved findings and requests), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 450 to 650 lines; compact tables.
- Standings: keep each contribution's standing exactly as its group gives it; never promote a candidate.
- Convergence counts across groups: where readers counted differently, write the count that claims least and fits the group files' recorded connections, and name the split.
- Questions: each consolidated question names the group questions it merges (for example "G2 Q-14; G5 Q-3") and keeps a recommended answer, PROVISIONAL; then add every Round 3 (c) point as a question.
- The labor figure and the early humans: write only what section 22 and the rulings state at source; invent no mechanism, rite, layout or monument (DR-148, DR-149).
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: the real-world inspiration places are named freely; a real-world place whose name is also a Tepenian location's name is written only as the real-world place, marked "(real-world)". No Tepenian city other than Kunlun is named or compared. American English in all your own text; a quotation carrying a British form is rewritten unquoted.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
