#!/bin/bash
# usage: make_merge_prompt_b1.sh <group> "<Round 2 header wording>"   writes scratchpad/t8/b1_group<g>/merge_prompt.txt (Stage B1 group synthesis)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
B="$U/Kunlun_Run_Briefs/step_2_amendment"; g="$1"; r2="$2"; W=$S/b1_group$g
sed -e "s#UNIT_NAME#Step 2 amendment, Stage B1, the G7 synthesis of group $g#" -e "s#BRIEF_PATH#$B/T8_brief_02.2_G7_Group$g.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_02.2_G7_Group$g.txt#" -e "s#OUTPUT_PATH#$P/02.2_G7_Group_$g.md#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for this group (facts from the orchestrator, not new rules):
- This is a group synthesis: the "units" the brief speaks of are the group's Stage A unit profiles (list entries 4 onward). Write the file in the brief's §3 order (Canon opened; group G7 profile by quadrant; convergence across the group; what the group would move in the spine; cautions carried; HANDED FORWARD; questions, then reserved findings and requests, consolidated), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 300 to 450 lines; compact tables.
- Standings: keep each contribution's standing exactly as its unit file gives it (finding, candidate, conditional, provisional, does not apply). Round 3 named places where a reader relabeled a standing or counted a pointer; write the unit's own standing.
- Convergence counts across units: where readers counted differently, write the count that claims least and fits the unit files' recorded connections, and name the split.
- Questions: each consolidated question names the unit questions it merges (for example "K03 Q-4; K05 Q-2") and keeps a recommended answer, PROVISIONAL; then add every Round 3 (c) point as a question.
- Reader files and replies are long tables: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures (split Reads, display pipes) are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: the real-world inspiration places, their people and institutions are named freely. A real-world place whose name is also a Tepenian location's name is written only as the real-world place, marked "(real-world)". No Tepenian city other than Kunlun is named or compared.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
