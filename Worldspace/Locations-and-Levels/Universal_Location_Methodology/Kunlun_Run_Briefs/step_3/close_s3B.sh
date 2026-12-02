#!/bin/bash
# usage: close_s3B.sh  (Kunlun Step 3, Stage 3B; 2026-12-01, from close_s3.sh)  copies reader outputs, Round 2, Round 3 replies and the merge prompt into the pass folder, runs the close checks
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
W=$S/s3B; E="$P/.t8_Step3_readers"; mkdir -p "$E"
for x in A B C; do cp "$W/$x/reader_$x.md" "$E/"; cp "$W/r3_reply_$x.md" "$P/.t8_Step3_round3_reader$x.md"; done
cp "$W/round2_run1.txt" "$W/merge_prompt.txt" "$E/"; for f in round2_run2.txt; do [ -f "$W/$f" ] && cp "$W/$f" "$E/"; done
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "03_Research.md" ".t8_required_03_Step3.txt" "$U/Kunlun_Run_Briefs/step_3/T8_brief_03_Step3.md" ".t8_Step3_readers" run1
echo "lines: merged $(wc -l < "$P/03_Research.md") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
