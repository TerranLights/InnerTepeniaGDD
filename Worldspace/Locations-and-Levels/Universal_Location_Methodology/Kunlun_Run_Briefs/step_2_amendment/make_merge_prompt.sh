#!/bin/bash
# usage: make_merge_prompt.sh <unit>   writes scratchpad/t8/g7_<unit>/merge_prompt.txt from the Kunlun merge template plus the Stage A unit notes
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
B="$U/Kunlun_Run_Briefs/step_2_amendment"; u="$1"
sed -e "s#UNIT_NAME#Step 2 amendment, Stage A, the G7 profile of research unit $u#" -e "s#BRIEF_PATH#$B/T8_brief_02.1_G7_$u.md#" -e "s#READER_A#$S/g7_$u/A/reader_A.md#" -e "s#READER_B#$S/g7_$u/B/reader_B.md#" -e "s#READER_C#$S/g7_$u/C/reader_C.md#" -e "s#R3_A#$S/g7_$u/r3_reply_A.md#" -e "s#R3_B#$S/g7_$u/r3_reply_B.md#" -e "s#R3_C#$S/g7_$u/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_02.1_G7_$u.txt#" -e "s#OUTPUT_PATH#$P/02.1_G7_Unit_$u.md#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $S/g7_$u/merge_prompt.txt
cat >> $S/g7_$u/merge_prompt.txt <<'EON'

Notes for this unit (facts from the orchestrator, not new rules):
- Names: as the brief's §3 says, the real-world inspiration places, their people and institutions are named freely (they are the picks). A real-world place whose name is also a Tepenian location's name is written only as the real-world place, marked "(real-world)". No Tepenian city other than Kunlun is named or compared.
- A positional line or a pick name that carries a nation's adjective or a demonym: in your own sentences, refer to the institution or people by role or a neutral short form where you can (brief §2). Readers' PROOF blocks are not copied.
- Write the header's Round 2 line as "UNANIMOUS on the first run" and its Round 3 line as "six CONSISTENT".
- Keep the file a profile for Stage B: per-pick quadrant tables, convergence inside the unit, what the unit could move in the spine, cautions, handed-forward rows, RF/REQ/Q. Every contribution keeps its research-line citations. Correct any citation slip or over-claim that Round 3 named, at its source line.
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $S/g7_$u/merge_prompt.txt
