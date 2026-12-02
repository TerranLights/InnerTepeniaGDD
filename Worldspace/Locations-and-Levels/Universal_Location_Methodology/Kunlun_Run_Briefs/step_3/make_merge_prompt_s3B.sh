#!/bin/bash
# usage: make_merge_prompt_s3B.sh "<Round 2 header wording>"   (Kunlun Step 3, Stage 3B; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
r2="$1"; W=$S/s3B; B="$U/Kunlun_Run_Briefs/step_3"
sed -e "s#UNIT_NAME#Step 3, Stage 3B (Step 3 proper)#" -e "s#BRIEF_PATH#$B/T8_brief_03_Step3.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_03_Step3.txt#" -e "s#OUTPUT_PATH#$P/03_Research.md#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for Step 3 proper (facts from the orchestrator, not new rules):
- This piece runs no search and no fetch, and neither do you. Write the file in the brief's §3 order (Canon opened; 3.1 the deficits; 3.2 substitute institutions; 3.3 prioritization; 3.4 the source is not a specification, with convergence across the bundles; 3.5 the failure modes; 3.6 the Unrecognized Instrument; cross-bundle reconciliation; proposed amendments to the spine and the Step 2 amendment; 3.7 the research log; HANDED FORWARD; questions consolidated across the bundles, then reserved findings and requests), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 500 to 800 lines; compact tables.
- Standings: keep each finding's standing exactly as its bundle file gives it; never raise one. Where two bundles give one fact different standings, write both and keep the narrower until a source settles it.
- Convergence counts across bundles: where readers counted differently, write the count that claims least and name the split.
- Questions: each consolidated question names the bundle questions it merges (for example "B2 Q-4; B5 Q-1") and keeps a recommended answer, PROVISIONAL; then add every Round 3 (c) point as a question.
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: real-world places, stations and institutions are named freely as real-world facts; a real-world place whose name is also a Tepenian location's name is written only as the real-world place, marked "(real-world)". No Tepenian city other than Kunlun is named or compared. American English in all your own text; a quotation carrying a British form is rewritten unquoted.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
