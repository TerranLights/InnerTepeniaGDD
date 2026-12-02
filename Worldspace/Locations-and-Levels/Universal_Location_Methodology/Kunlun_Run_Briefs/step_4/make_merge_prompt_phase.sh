#!/bin/bash
# usage: make_merge_prompt_phase.sh <phase number> <output file name> "<Round 2 header wording>"   (Kunlun Step 4 phases; 2026-12-01, from step_3)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; OUT="$2"; r2="$3"; NN=$(printf %02d $n); W=$S/p$n; B="$U/Kunlun_Run_Briefs/step_4"
sed -e "s#UNIT_NAME#Step 4, Phase $n#" -e "s#BRIEF_PATH#$B/T8_brief_04_Phase_$NN.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_04_Phase_$NN.txt#" -e "s#OUTPUT_PATH#$P/$OUT#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for this phase (facts from the orchestrator, not new rules):
- No search and no fetch. Write the file in the brief's §3 order (Canon opened, with the MUST OPEN receipt, the Generators used line and the handoff sweep table; the phase's sections; the T4 shed line; HANDED FORWARD; questions, reserved findings, requests), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 450 to 750 lines; compact tables.
- The handoff sweep: every inbound row is answered; where readers took a row up differently, write the reading that claims least and name the split.
- Questions: every Round 3 (c) point becomes a question with a recommended answer, PROVISIONAL.
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: no Tepenian city other than Kunlun is named or compared, except a relation from Kunlun's own lines; no demonyms for nations or places in your own text. American English in all your own text; a quotation carrying a British form is rewritten unquoted. The national tower is referred to by its role only.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
