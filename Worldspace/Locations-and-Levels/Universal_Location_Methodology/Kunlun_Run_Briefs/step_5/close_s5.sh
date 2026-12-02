#!/bin/bash
# usage: close_s5.sh <Step 5 unit A1|A2|A3|A4|B>   (Kunlun Step 5; 2026-12-02 from the 10B script; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; case "$n" in A1) OUT=05.1_Step5_Bundle_1.md;; A2) OUT=05.1_Step5_Bundle_2.md;; A3) OUT=05.1_Step5_Bundle_3.md;; A4) OUT=05_Reconciliation.md;; B) OUT=05.2_Step5_StageB_ReadLast_Check.md;; esac; W=$S/s5$n; E="$P/.t8_Step5_${n}_readers"; mkdir -p "$E"
for x in A B C; do cp "$W/$x/reader_$x.md" "$E/"; cp "$W/r3_reply_$x.md" "$P/.t8_Step5_${n}_round3_reader$x.md"; done
cp "$W/round2_run1.txt" "$W/merge_prompt.txt" "$E/"; for f in round2_run2.txt; do [ -f "$W/$f" ] && cp "$W/$f" "$E/"; done
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "$OUT" ".t8_required_05_Step5_$n.txt" "$U/Kunlun_Run_Briefs/step_5/T8_brief_05_Step5_$n.md" ".t8_Step5_${n}_readers" run1
echo "lines: merged $(wc -l < "$P/$OUT") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
