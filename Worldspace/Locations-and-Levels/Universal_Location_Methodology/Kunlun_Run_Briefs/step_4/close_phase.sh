#!/bin/bash
# usage: close_phase.sh <phase number> <output file name>  (Kunlun Step 4 phases; 2026-12-01, from step_3/close_s3B.sh)  copies reader outputs, Round 2, Round 3 replies and the merge prompt into the pass folder, runs the close checks
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; OUT="$2"; NN=$(printf %02d $n); W=$S/p$n; E="$P/.t8_Phase${NN}_readers"; mkdir -p "$E"
for x in A B C; do cp "$W/$x/reader_$x.md" "$E/"; cp "$W/r3_reply_$x.md" "$P/.t8_Phase${NN}_round3_reader$x.md"; done
cp "$W/round2_run1.txt" "$W/merge_prompt.txt" "$E/"; for f in round2_run2.txt; do [ -f "$W/$f" ] && cp "$W/$f" "$E/"; done
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "$OUT" ".t8_required_04_Phase_$NN.txt" "$U/Kunlun_Run_Briefs/step_4/T8_brief_04_Phase_$NN.md" ".t8_Phase${NN}_readers" run1
echo "lines: merged $(wc -l < "$P/$OUT") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
