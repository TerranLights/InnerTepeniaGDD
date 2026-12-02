#!/bin/bash
# usage: merge_p10a.sh <10A unit 1-9> "<Round 2 header wording>"   (Kunlun Phase 10, Stage 10A; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; r2="$2"; OUT="04.10A_Catalog_Unit_$n.md"; W=$S/p10a$n; B="$U/Kunlun_Run_Briefs/step_4/p10a"
sed -e "s#UNIT_NAME#Phase 10, Stage 10A, catalog unit $n#" -e "s#BRIEF_PATH#$B/T8_brief_04_Phase_10A_$n.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_04_Phase_10A_$n.txt#" -e "s#OUTPUT_PATH#$P/$OUT#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for this unit (facts from the orchestrator, not new rules):
- No search and no fetch. Write the file in the brief's §3 order (Canon opened; Rows, every pick row of the unit; Catalog candidates under the four headings; Nulls; Searches run, the readers' search strings listed whole; HANDED FORWARD; questions, reserved findings, requests), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 350 to 600 lines; compact tables.
- Every pick row of the unit appears in Rows once, with each reader's result credited; a candidate one reader found is kept (union), credited; where readers adapted a pick differently, write each adaptation as a candidate (Stage 10B decides) unless they contradict, then the narrowest.
- Questions: every Round 3 (c) point becomes a question with a recommended answer, PROVISIONAL.
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: no Tepenian city other than Kunlun is named or compared, except a relation from Kunlun's own lines; no demonyms for nations or places in your own text. American English in all your own text; a quotation carrying a British form is rewritten unquoted. The national tower is referred to by its role only.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
