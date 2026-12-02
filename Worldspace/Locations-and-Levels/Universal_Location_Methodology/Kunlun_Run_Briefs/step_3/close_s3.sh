#!/bin/bash
# usage: close_s3.sh <bundle number>  (Kunlun Step 3, Stage 3A; 2026-12-01)  copies reader outputs, Round 2, Round 3 replies and the merge prompt into the pass folder, runs the close checks
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; W=$S/s3b$n; E="$P/.t8_Step3_Bundle${n}_readers"; mkdir -p "$E"
for x in A B C; do cp "$W/$x/reader_$x.md" "$E/"; cp "$W/r3_reply_$x.md" "$P/.t8_Step3_Bundle${n}_round3_reader$x.md"; done
cp "$W/round2_run1.txt" "$W/merge_prompt.txt" "$E/"; for f in round2_run2.txt; do [ -f "$W/$f" ] && cp "$W/$f" "$E/"; done
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "03.1_Step3_Bundle_$n.md" ".t8_required_03.1_Bundle_$n.txt" "$U/Kunlun_Run_Briefs/step_3/T8_brief_03.1_Step3_Bundle_$n.md" ".t8_Step3_Bundle${n}_readers" run1
echo "lines: merged $(wc -l < "$P/03.1_Step3_Bundle_$n.md") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
