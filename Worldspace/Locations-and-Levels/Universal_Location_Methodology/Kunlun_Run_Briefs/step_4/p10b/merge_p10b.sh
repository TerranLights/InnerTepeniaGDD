#!/bin/bash
# usage: merge_p10b.sh <10B part 1|A|2> "<Round 2 header wording>"   (Kunlun Phase 10, Stage 10B; 2026-12-02 from the 10A script; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; r2="$2"; case "$n" in 1) OUT=04.10B1_Catalog_Consolidation.md;; A) OUT=04.10BA_Process_A_Catalog.md;; *) OUT=04_Phase_10_Catalog.md;; esac; W=$S/p10b$n; B="$U/Kunlun_Run_Briefs/step_4/p10b"
sed -e "s#UNIT_NAME#Phase 10, Stage 10B-$n#" -e "s#BRIEF_PATH#$B/T8_brief_04_Phase_10B$n.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_04_Phase_10B$n.txt#" -e "s#OUTPUT_PATH#$P/$OUT#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for this unit (facts from the orchestrator, not new rules):
- No search and no fetch. Write the file in the brief's §3 order, every section the brief names, then the "Found by / confirmed by" and "Splits settled" tables. Compact tables, one line per row.
- A row one reader found is kept (union), credited; where readers contradict, the narrowest reading; where readers merged or split rows differently, keep the finer split unless the brief's own rule makes them one form.
- Questions: every Round 3 (c) point becomes a question with a recommended answer, PROVISIONAL.
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: no Tepenian city other than Kunlun is named or compared, except a relation from Kunlun's own lines; no demonyms for nations or places in your own text. American English in all your own text; a quotation carrying a British form is rewritten unquoted. The national tower is referred to by its role only.
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
